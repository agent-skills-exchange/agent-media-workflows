"""Synthetic pixels/native buffers only; no desktop, portal or devices."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills'/'screen-capture'/'scripts'))
from portal_capture_contract import crop_rgb_window

class CropTests(unittest.TestCase):
    def test_padded_rows_offset_and_nonzero_crop_origin(self):
        raw=b'HEADER'+b'abcdefghijkL'+b'0123456789AB'+b'uvwxyzMNOPQR'
        rgb,w,h=crop_rgb_window(raw,3,3,stride=12,offset=6,crop=(1,1,2,2))
        self.assertEqual((rgb,w,h),(b'345678xyzMNO',2,2))
    def test_missing_crop_preserves_tightly_packed_frame(self):
        self.assertEqual(crop_rgb_window(b'abcdef',2,1,stride=6),(b'abcdef',2,1))
    def test_invalid_crop_never_falls_back_to_full_frame(self):
        for crop in [(0,0,0,1),(0,0,1,0),(-1,0,1,1),(0,-1,1,1),(1,0,2,1),(0,1,1,1),(True,0,1,1),(0,0,1),{},'full']:
            with self.subTest(crop=crop),self.assertRaises(ValueError):
                crop_rgb_window(b'abcdef',2,1,stride=6,crop=crop)
    def test_invalid_layout_refused(self):
        for raw,w,h,stride,offset in [(b'abc',2,1,6,0),(b'abcdef',2,1,5,0),(b'abcdef',2,1,6,-1),(b'abcdef',True,1,6,0)]:
            with self.assertRaises(ValueError):crop_rgb_window(raw,w,h,stride=stride,offset=offset)

if __name__=='__main__':unittest.main()
