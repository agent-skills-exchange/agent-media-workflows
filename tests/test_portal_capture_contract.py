"""Offline negotiation tests: no portal, pipewire connection or display."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills'/'screen-capture'/'scripts'))
from portal_capture_contract import selection_options,selected_window,fixture_pixels,fixture_diagnostics

class PortalTests(unittest.TestCase):
    def test_only_window_no_persistence_no_multiple(self):
        self.assertEqual(selection_options(7,7),{'types':2,'multiple':False,'cursor_mode':1,'persist_mode':0})
    def test_unavailable_window_or_cursor_mode_refused(self):
        for sources,cursors in [(1,7),(0,7),(7,0),(7,2),(True,7)]:
            with self.subTest(sources=sources,cursors=cursors),self.assertRaises(ValueError):selection_options(sources,cursors)
    def test_one_window_selected(self):
        self.assertEqual(selected_window(0,{'streams':[(42,{'source_type':2})]}),42)
    def test_persistence_only_when_explicit(self):
        self.assertEqual(selection_options(7,7,persist_mode=2)['persist_mode'],2)
        for mode in [True,1,3,'2']:
            with self.subTest(mode=mode),self.assertRaises(ValueError):selection_options(7,7,persist_mode=mode)
    def test_cancel_failure_and_unknown_source_refused(self):
        for response,streams in [(1,[]),(2,[]),(True,[]),(0,[]),(0,[(42,{'source_type':1})]),(0,[(42,{})]),(0,[(0,{'source_type':2})]),(0,[(42,{'source_type':2}),(43,{'source_type':2})])]:
            with self.subTest(response=response,streams=streams),self.assertRaises(ValueError):selected_window(response,{'streams':streams})
    def test_fixture_identity_and_geometry(self):
        w,h=480,320;red=b'\xff\0\0';blue=b'\0\0\xff';green=b'\0\xff\0'
        pixels=bytearray(red*w*10+(red*10+blue*(w-20)+red*10)*(h-20)+red*w*10)
        for y in range(50,140):pixels[(y*w+24)*3:(y*w+48)*3]=green*24
        self.assertGreater(fixture_pixels(bytes(pixels),w,h),24)
        for data,width,height in [(bytes(pixels[:-3]),w,h),(bytes(len(pixels)),w,h),(bytes(pixels),640,320)]:
            with self.subTest(width=width,height=height),self.assertRaises(ValueError):fixture_pixels(data,width,height)
        witness='01'*16
        for i,bit in enumerate(witness):
            color=b'\xff\xff\0' if bit=='1' else b'\xff\0\xff'
            for y in range(285,300):pixels[(y*w+24+i*10)*3:(y*w+32+i*10)*3]=color*8
        self.assertGreater(fixture_pixels(bytes(pixels),w,h,witness=witness),24)
        with self.assertRaises(ValueError):fixture_pixels(bytes(pixels),w,h,witness='10'*16)
        result=fixture_diagnostics(bytes(pixels),w,h,witness=witness)
        self.assertTrue(all(result.values()))
        self.assertFalse(fixture_diagnostics(bytes(pixels),w,h,witness='10'*16)['normalized_unique_witness'])

    def test_fractional_diagnostic_does_not_qualify_capture(self):
        w,h=1803,1202;witness='01'*16
        pixels=bytearray(w*h*3)
        for i,bit in enumerate(witness):
            offset=(int(292*h/320)*w+int((28+i*10)*w/480))*3
            pixels[offset:offset+3]=b'\xff\xff\0' if bit=='1' else b'\xff\0\xff'
        result=fixture_diagnostics(bytes(pixels),w,h,witness=witness)
        self.assertTrue(result['same_aspect_ratio'])
        self.assertTrue(result['normalized_unique_witness'])
        self.assertFalse(result['integer_fixture_scale'])
        self.assertFalse(result['normalized_four_edges'])
        with self.assertRaises(ValueError):fixture_pixels(bytes(pixels),w,h,witness=witness)

    def test_diagnostic_rejects_bad_layout_and_witness(self):
        for rgb,w,h,witness in [(b'',480,320,'01'*16),(b'\0'*3,True,1,'01'*16),(b'\0'*3,1,1,'bad')]:
            with self.assertRaises(ValueError):fixture_diagnostics(rgb,w,h,witness=witness)

if __name__=='__main__':unittest.main()
