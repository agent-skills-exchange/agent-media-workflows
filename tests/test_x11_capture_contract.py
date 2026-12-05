"""Offline-only regression coverage. No display, devices or subprocesses."""
import sys
from pathlib import Path
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills'/'screen-capture'/'scripts'))
from x11_capture_contract import plan, pixel_size, require_exact_cap_window

class ContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.kw=dict(window_id=123,root_id=1,width=1280,height=960,display=':0',output=str(Path(self.tmp.name)/'new.png'),media='still')

    def test_physical_not_logical_size(self):
        self.assertEqual(pixel_size('  Width: 1280\n  Height: 960\n'),(1280,960))
        cmd=plan(**self.kw)
        self.assertEqual(cmd[cmd.index('-video_size')+1],'1280x960')

    def test_missing_duplicate_zero_geometry_rejected(self):
        for info in ['', 'Width: 0\nHeight: 960', 'Width: 640\nWidth: 1280\nHeight: 960']:
            with self.subTest(info=info),self.assertRaises(ValueError): pixel_size(info)

    def test_root_zero_bool_and_invalid_xids_rejected(self):
        for xid in [0,-1,True,1,2**32,'123']:
            with self.subTest(xid=xid),self.assertRaises(ValueError): plan(**dict(self.kw,window_id=xid))

    def test_invalid_dimensions_rejected(self):
        for field in ['width','height','fps']:
            for value in [0,-1,True,1.5,'100']:
                with self.subTest(field=field,value=value),self.assertRaises(ValueError): plan(**dict(self.kw,**{field:value}))

    def test_no_remote_or_shell_display(self):
        for display in ['host:0',':0;sh','',None,':0\n']:
            with self.subTest(display=display),self.assertRaises(ValueError): plan(**dict(self.kw,display=display))

    def test_output_must_be_new_and_absolute(self):
        for output in ['relative.png',self.tmp.name]:
            with self.subTest(output=output),self.assertRaises(ValueError): plan(**dict(self.kw,output=output))
        p=Path(self.tmp.name)/'dangling.png';p.symlink_to('absent')
        with self.assertRaises(ValueError):plan(**dict(self.kw,output=str(p)))

    def test_still_is_silent_nonoverwrite_single_frame(self):
        cmd=plan(**self.kw)
        self.assertIn('-an',cmd);self.assertIn('-n',cmd)
        self.assertEqual(cmd[cmd.index('-frames:v')+1],'1')
        self.assertNotIn('-y',cmd)

    def test_duration_and_container_required(self):
        for seconds in [None,True,0,-1,float('inf'),float('nan'),'3']:
            with self.subTest(seconds=seconds),self.assertRaises(ValueError):
                plan(**dict(self.kw,media='video',output=str(Path(self.tmp.name)/'new.mkv'),seconds=seconds))
        cmd=plan(**dict(self.kw,media='video',output=str(Path(self.tmp.name)/'new.mkv'),seconds=3))
        self.assertEqual(cmd[cmd.index('-t')+1],'3')

    def test_wrong_media_or_suffix_rejected(self):
        for override in [{'media':'remote'},{'media':'video','seconds':3},{'seconds':3},{'output':str(Path(self.tmp.name)/'new.jpg')}]:
            with self.subTest(override=override),self.assertRaises(ValueError):plan(**dict(self.kw,**override))

    def test_portal_placeholder_not_a_selected_window(self):
        for target in [{'id':'0'},{'id':'25','ownerName':'Wayland Portal'},{}]:
            with self.subTest(target=target),self.assertRaises(ValueError):require_exact_cap_window(target)
        self.assertEqual(require_exact_cap_window({'id':'25','ownerName':'Test'}),'25')

if __name__=='__main__':unittest.main()
