"""Synthetic offline receiver rejection tests; no connections or media capture."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills'/'screen-capture'/'scripts'))
from remote_capture_contract import bind_receipt,verify_transfer

class RemoteContractTests(unittest.TestCase):
    def setUp(self):
        self.identity=dict(hostname='synthetic-host',uid=42,session='test-session')
        self.source=dict(status='technical-pixel-checks-passed',hostname='synthetic-host',uid=42,session='test-session',audio=False,camera=False,window_id=20,root_id=1,scale_factor=3,logical_geometry=[0,0,480,320],pixel_size=[1440,960],controls=[560,0,300,100],control_outside_target=True,checks={})
        self.local={}
        for name,frames in [('still.png',1),('motion.mkv',30)]:
            self.source['checks'][name]=dict(sha256='a'*64,width=1440,height=960,audio_streams=0,four_edge_markers='pass',frames=frames)
            self.local[name]=dict(sha256='a'*64,source_destination_hash_match=True,width=1440,height=960,audio_streams=0,locally_decoded_frames=frames,distinct_frame_hashes=frames)

    def test_completed_received_media_passes(self):
        self.assertTrue(verify_transfer(self.source,self.local,**self.identity))

    def test_wrong_host_uid_session_rejected(self):
        for key,value in [('hostname','other'),('uid',99),('session','other')]:
            s=deepcopy(self.source);s[key]=value
            with self.subTest(key=key),self.assertRaises(ValueError):bind_receipt(s,**self.identity)

    def test_partial_cancelled_unverified_camera_audio_rejected(self):
        for key,value in [('status','cancellation-stopped-owned-process'),('audio',True),('camera',True),('audio',None)]:
            s=deepcopy(self.source);s[key]=value
            with self.subTest(key=key,value=value),self.assertRaises(ValueError):bind_receipt(s,**self.identity)

    def test_root_and_missing_identity_rejected(self):
        for xid in [0,1,True,None]:
            s=deepcopy(self.source);s['window_id']=xid
            with self.subTest(xid=xid),self.assertRaises(ValueError):bind_receipt(s,**self.identity)

    def test_clipping_and_controls_overlap_rejected(self):
        for key,value in [('pixel_size',[480,320]),('controls',[10,10,300,100]),('control_outside_target',False),('scale_factor',True)]:
            s=deepcopy(self.source);s[key]=value
            with self.subTest(key=key),self.assertRaises(ValueError):bind_receipt(s,**self.identity)

    def test_missing_extra_artifacts_or_invalid_digest_rejected(self):
        for mode in ['missing','extra','digest']:
            s=deepcopy(self.source)
            if mode=='missing':del s['checks']['motion.mkv']
            if mode=='extra':s['checks']['../unrelated']=s['checks']['still.png']
            if mode=='digest':s['checks']['still.png']['sha256']='bad'
            with self.subTest(mode=mode),self.assertRaises(ValueError):bind_receipt(s,**self.identity)

    def test_corruption_wrong_streams_and_freeze_rejected(self):
        for key,value in [('sha256','b'*64),('source_destination_hash_match',False),('width',480),('audio_streams',1),('locally_decoded_frames',1),('distinct_frame_hashes',1)]:
            local=deepcopy(self.local);local['motion.mkv'][key]=value
            with self.subTest(key=key),self.assertRaises(ValueError):verify_transfer(self.source,local,**self.identity)

if __name__=='__main__':unittest.main()
