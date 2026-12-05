"""Pure argument planning for exact-window capture; never launches a process.

Caller owns live authority, fresh XID/geometry/ownership checks, visible status,
STOP, deadlines, output custody and post-capture acceptance. This is not a
protected admission adapter, remote transport or recorder-release waiver.
"""
import math
from pathlib import Path
import re

def positive_int(value, field):
    if type(value) is not int or value <= 0:
        raise ValueError(f'{field} must be a positive integer')
    return value

def pixel_size(info):
    """Use xwininfo physical pixels, never guessed logical geometry."""
    values=[]
    for field in ['Width','Height']:
        found=re.findall(r'^\s*'+field+r':\s*(\d+)\s*$',info,re.M)
        if len(found)!=1:
            raise ValueError(f'Expected exactly one {field}')
        values.append(positive_int(int(found[0]),field))
    return tuple(values)

def require_exact_cap_window(target):
    """A portal chooser placeholder cannot establish a selected source."""
    if str(target.get('id'))=='0' or target.get('ownerName')=='Wayland Portal':
        raise ValueError('Interactive portal selection is not an exact window witness')
    if not target.get('id'):
        raise ValueError('Missing window ID')
    return target['id']

def plan(*, window_id, root_id, width, height, display, output, media, seconds=None, fps=10):
    for value,field in [(window_id,'window_id'),(root_id,'root_id'),(width,'width'),(height,'height'),(fps,'fps')]:
        positive_int(value,field)
    if window_id==root_id or window_id>0xffffffff or root_id>0xffffffff:
        raise ValueError('Not a valid non-root XID')
    if not isinstance(display,str) or not re.fullmatch(r':[0-9]+(?:\.[0-9]+)?',display):
        raise ValueError('Only an explicitly selected local X display is supported')
    p=Path(output)
    if not p.is_absolute() or p.exists() or p.is_symlink():
        raise ValueError('Output must be a new absolute path, not an existing file or symlink')
    if media=='still':
        if p.suffix.lower()!='.png' or seconds is not None:
            raise ValueError('Still output must be PNG without duration')
        tail=['-frames:v','1',str(p)]
    elif media=='video':
        if p.suffix.lower()!='.mkv' or isinstance(seconds,bool) or not isinstance(seconds,(int,float)) or not math.isfinite(seconds) or seconds<=0:
            raise ValueError('Video requires Matroska output and a positive finite duration')
        tail=['-t',str(seconds),'-c:v','libx264','-preset','ultrafast','-crf','0','-pix_fmt','yuv444p',str(p)]
    else:
        raise ValueError('Unsupported capture media type')
    return ['/usr/bin/ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-progress','pipe:1','-f','x11grab','-draw_mouse','0','-window_id',str(window_id),'-video_size',f'{width}x{height}','-framerate',str(fps),'-i',display,'-an',*tail]
