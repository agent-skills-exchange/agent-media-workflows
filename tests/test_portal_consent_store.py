"""Synthetic tokens only; no real portal, desktop, network or credentials."""
import json,os,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills'/'screen-capture'/'scripts'))
from portal_consent_store import ConsentStore,ConsentError

class ConsentTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'consent'
        self.binding={'host':'synthetic-host','uid':os.getuid(),'project':'test','source':'synthetic-window'}
        self.store=ConsentStore(self.path,self.binding)

    def seed(self):
        with self.store.transaction() as tx:self.assertIsNone(tx.claim());tx.commit_qualified('synthetic-token-one')

    def test_select_once_and_rotate(self):
        self.seed()
        with self.store.transaction() as tx:self.assertEqual(tx.claim(),'synthetic-token-one');tx.commit_qualified('synthetic-token-two')
        with self.store.transaction() as tx:self.assertEqual(tx.claim(),'synthetic-token-two')

    def test_private_modes(self):
        self.seed()
        self.assertEqual(self.path.stat().st_mode&0o777,0o700)
        self.assertEqual((self.path/'restore.json').stat().st_mode&0o777,0o600)

    def test_wrong_file_owner_refused(self):
        self.seed();inode=(self.path/'restore.json').stat().st_ino;actual_fstat=os.fstat
        def wrong_token_owner(fd):
            info=actual_fstat(fd)
            if info.st_ino==inode:
                fields=list(info);fields[4]=os.getuid()+1
                return os.stat_result(fields)
            return info
        with patch('portal_consent_store.os.fstat',side_effect=wrong_token_owner):
            with self.assertRaises(ConsentError):
                with self.store.transaction() as tx:tx.claim()

    def test_wrong_host_uid_project_source_rejected(self):
        self.seed()
        for field in self.binding:
            binding=dict(self.binding,**{field:'different'})
            with self.subTest(field=field),self.assertRaises(ConsentError):
                with ConsentStore(self.path,binding).transaction() as tx:tx.claim()

    def test_interrupted_claim_not_replayed(self):
        self.seed()
        with self.store.transaction() as tx:tx.claim()
        with self.assertRaises(ConsentError):
            with self.store.transaction() as tx:tx.claim()
        self.assertNotIn('token',json.loads((self.path/'restore.json').read_text()))

    def test_double_claim_and_unclaimed_commit_rejected(self):
        with self.store.transaction() as tx:
            with self.assertRaises(ConsentError):tx.commit_qualified('synthetic-token')
            tx.claim()
            with self.assertRaises(ConsentError):tx.claim()

    def test_missing_replacement_after_claim_refused(self):
        with self.store.transaction() as tx:
            tx.claim()
            for value in [None,'']:
                with self.assertRaises(ConsentError):tx.commit_qualified(value)
        state=json.loads((self.path/'restore.json').read_text())
        self.assertEqual(state['status'],'inflight');self.assertNotIn('token',state)

    def test_concurrent_use_refused(self):
        with self.store.transaction():
            with self.assertRaises(ConsentError):
                with self.store.transaction():pass

    def test_unsafe_permissions_refused(self):
        self.seed();(self.path/'restore.json').chmod(0o644)
        with self.assertRaises(ConsentError):
            with self.store.transaction() as tx:tx.claim()
        (self.path/'restore.json').chmod(0o600);self.path.chmod(0o755)
        with self.assertRaises(ConsentError):
            with self.store.transaction():pass

    def test_symlink_and_hardlink_refused(self):
        self.seed();target=self.path/'restore.json';target.rename(self.path/'original')
        target.symlink_to('original')
        with self.assertRaises(ConsentError):
            with self.store.transaction() as tx:tx.claim()
        target.unlink();os.link(self.path/'original',target)
        with self.assertRaises(ConsentError):
            with self.store.transaction() as tx:tx.claim()

    def test_symlink_directory_refused(self):
        self.path.mkdir(mode=0o700);link=Path(self.tmp.name)/'link';link.symlink_to(self.path)
        with self.assertRaises(ConsentError):ConsentStore(link,self.binding)

    def test_malformed_state_and_missing_replacement_refused(self):
        self.seed();(self.path/'restore.json').write_text('not json')
        with self.assertRaises(ConsentError):
            with self.store.transaction() as tx:tx.claim()
        (self.path/'restore.json').write_text(json.dumps({'schema':1,'binding':self.binding,'status':'ready','token':''}))
        with self.assertRaises(ConsentError):
            with self.store.transaction() as tx:tx.claim()

    def test_failed_rotation_keeps_no_replayable_token(self):
        self.seed()
        with self.store.transaction() as tx:
            tx.claim()
            with patch('portal_consent_store.os.replace',side_effect=OSError('synthetic failure')):
                with self.assertRaises(OSError):tx.commit_qualified('synthetic-token-two')
        data=json.loads((self.path/'restore.json').read_text());self.assertEqual(data['status'],'inflight');self.assertNotIn('token',data)
        self.assertFalse(list(self.path.glob('next-*')))

    def test_forget_is_local_only_and_source_bound(self):
        self.seed()
        wrong=ConsentStore(self.path,dict(self.binding,source='another-source'))
        with self.assertRaises(ConsentError):
            with wrong.transaction() as tx:tx.forget()
        with self.store.transaction() as tx:tx.forget();self.assertIsNone(tx.claim())

if __name__=='__main__':unittest.main()
