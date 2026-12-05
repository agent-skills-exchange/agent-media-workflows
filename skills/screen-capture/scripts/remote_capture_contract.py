"""Pure receiver evidence checks; not SSH, authority or a capture executor."""
import re

def bind_receipt(source,*,hostname,uid,session):
    if source.get('status')!='technical-pixel-checks-passed':
        raise ValueError('Only a completed technically accepted capture can transfer as accepted media')
    if (source.get('hostname'),source.get('uid'),source.get('session'))!=(hostname,uid,session):
        raise ValueError('Wrong source host/account/session')
    if source.get('audio') is not False or source.get('camera') is not False:
        raise ValueError('Unexpected audio/camera selection')
    xid,root=source.get('window_id'),source.get('root_id')
    if type(xid) is not int or type(root) is not int or min(xid,root)<=0 or xid==root:
        raise ValueError('Missing exact non-root source-window identity')
    scale=source.get('scale_factor')
    geom=source.get('logical_geometry');pixels=source.get('pixel_size');controls=source.get('controls')
    if type(scale) is not int or scale<=0 or not isinstance(geom,list) or len(geom)!=4 or not isinstance(pixels,list) or len(pixels)!=2 or not isinstance(controls,list) or len(controls)!=4:
        raise ValueError('Missing source geometry')
    if any(type(x) is not int for x in [*geom,*pixels,*controls]) or min(*geom[2:],*pixels,*controls[2:])<=0:
        raise ValueError('Invalid source geometry')
    if pixels!=[geom[2]*scale,geom[3]*scale]:
        raise ValueError('Clipped or unexplained pixel scaling')
    x,y,w,h=geom;cx,cy,cw,ch=controls
    if source.get('control_outside_target') is not True or not (cx>=x+w or x>=cx+cw or cy>=y+h or y>=cy+ch):
        raise ValueError('STOP/status controls overlap captured source')
    checks=source.get('checks',{})
    if set(checks)!={'still.png','motion.mkv'}:
        raise ValueError('Unexpected source artifact set; never select receiver paths from a receipt')
    for name,item in checks.items():
        digest=item.get('sha256')
        if not isinstance(digest,str) or not re.fullmatch('[0-9a-f]{64}',digest):
            raise ValueError('Invalid source digest')
        if [item.get('width'),item.get('height')]!=pixels or item.get('audio_streams')!=0 or item.get('four_edge_markers')!='pass':
            raise ValueError('Source pixel/stream acceptance missing')
    return checks

def verify_transfer(source,received,*,hostname,uid,session):
    checks=bind_receipt(source,hostname=hostname,uid=uid,session=session)
    if set(received)!={'still.png','motion.mkv'}:
        raise ValueError('Missing or unexpected received artifact')
    for name,local in received.items():
        expected=checks[name]
        if local.get('sha256')!=expected['sha256'] or local.get('source_destination_hash_match') is not True:
            raise ValueError('Transferred bytes do not match source')
        if [local.get('width'),local.get('height')]!=source['pixel_size'] or local.get('audio_streams')!=0:
            raise ValueError('Received streams do not match accepted source')
        frames=local.get('locally_decoded_frames');unique=local.get('distinct_frame_hashes')
        if type(frames) is not int or type(unique) is not int or frames<=0 or unique<=0 or unique>frames:
            raise ValueError('Missing actual local decode evidence')
        if name=='still.png' and (frames,unique)!=(1,1):
            raise ValueError('Not a single decoded still')
        if name=='motion.mkv' and (frames!=expected.get('frames') or unique<2):
            raise ValueError('Short, incomplete or frozen received video')
    return True
