"""Host-private single-use portal consent custody, not execution authority.

Never log or stringify token values. Hold the transaction across portal use;
claim retires the previous token BEFORE use, and only qualified capture may
commit its replacement. An interrupted claim fails closed until explicit reset.
This does not defend against a compromised kernel or another same-UID process.
"""
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import stat
import uuid

class ConsentError(RuntimeError):
    pass

def secure_stat(info,mode,directory=False):
    kind=stat.S_ISDIR if directory else stat.S_ISREG
    if not kind(info.st_mode) or info.st_uid!=os.getuid() or stat.S_IMODE(info.st_mode)!=mode or (not directory and info.st_nlink!=1):
        raise ConsentError('Unsafe consent ownership, permissions or file type')

class ConsentStore:
    def __init__(self,directory,binding):
        self.directory=Path(directory)
        if not self.directory.is_absolute() or self.directory.resolve()!=self.directory:
            raise ConsentError('Consent directory must be canonical, absolute and not symlinked')
        if not isinstance(binding,dict) or not binding:
            raise ConsentError('Missing host/project/source binding')
        self.binding=dict(binding)

    @contextmanager
    def transaction(self):
        # Caller selects a private allowed root. Never chmod existing paths.
        missing=[];parent=self.directory
        while not parent.exists():missing.append(parent);parent=parent.parent
        if parent.resolve()!=parent:raise ConsentError('Symlinked consent ancestry')
        for path in reversed(missing):path.mkdir(mode=0o700)
        directory=os.open(self.directory,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        lock=None
        try:
            secure_stat(os.fstat(directory),0o700,directory=True)
            lock=os.open('lock',os.O_RDWR|os.O_CREAT|os.O_NOFOLLOW,0o600,dir_fd=directory)
            secure_stat(os.fstat(lock),0o600)
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:raise ConsentError('Consent is already in use') from None
            yield Transaction(directory,self.binding)
        finally:
            if lock is not None:os.close(lock)
            os.close(directory)

class Transaction:
    def __init__(self,directory,binding):
        self.directory=directory;self.binding=binding;self.claimed=False

    def _read(self):
        try:fd=os.open('restore.json',os.O_RDONLY|os.O_NOFOLLOW,dir_fd=self.directory)
        except FileNotFoundError:return None
        except OSError:raise ConsentError('Unsafe consent file') from None
        try:
            secure_stat(os.fstat(fd),0o600)
            with os.fdopen(fd,'r',encoding='utf-8',closefd=False) as stream:
                try:data=json.load(stream)
                except (ValueError,UnicodeError):raise ConsentError('Malformed consent state') from None
            if not isinstance(data,dict) or data.get('schema')!=1 or data.get('binding')!=self.binding:
                raise ConsentError('Consent belongs to a different host, project or source')
            return data
        finally:os.close(fd)

    def _write(self,data):
        # Validate any existing target before replacing this store's own file.
        self._read()
        name='next-'+uuid.uuid4().hex;fd=None
        try:
            fd=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=self.directory)
            with os.fdopen(fd,'w',encoding='utf-8',closefd=False) as stream:
                json.dump(data,stream);stream.flush();os.fsync(fd)
            os.close(fd);fd=None
            os.replace(name,'restore.json',src_dir_fd=self.directory,dst_dir_fd=self.directory)
            os.fsync(self.directory)
        finally:
            if fd is not None:os.close(fd)
            try:os.unlink(name,dir_fd=self.directory)
            except FileNotFoundError:pass

    def claim(self):
        if self.claimed:raise ConsentError('This transaction already consumed its token')
        data=self._read()
        if data is not None and data.get('status')!='ready':
            raise ConsentError('Previous consent use is unresolved; explicit reselection is required')
        token=None if data is None else data.get('token')
        if data is not None and (not isinstance(token,str) or not token):
            raise ConsentError('Malformed consent token')
        self._write({'schema':1,'binding':self.binding,'status':'inflight'})
        self.claimed=True
        return token

    def commit_qualified(self,token):
        if not self.claimed:raise ConsentError('No claimed consent transaction')
        data=self._read()
        if data is None or data.get('status')!='inflight':raise ConsentError('Consent lifecycle changed unexpectedly')
        if not isinstance(token,str) or not token:raise ConsentError('Portal did not return replacement consent')
        self._write({'schema':1,'binding':self.binding,'status':'ready','token':token})
        self.claimed=False

    def forget(self):
        # Explicit source-scoped local rollback, not portal revocation proof.
        data=self._read()
        if data is not None:os.unlink('restore.json',dir_fd=self.directory);os.fsync(self.directory)
        self.claimed=False
