"""Optional synthetic native buffers only; no display, portal or devices."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"skills"/"screen-capture"/"scripts"))
class NativeMetaTests(unittest.TestCase):
    def test_native_meta_bridge(self):
        from gstreamer_crop import window_crop,_CropMeta,Gst,GstVideo
        Gst.init(None)
        buffer=Gst.Buffer.new_allocate(None,48,None)
        self.assertIsNone(window_crop(buffer))
        meta=buffer.add_meta(GstVideo.video_crop_meta_get_info(),None)
        native=_CropMeta.from_address(hash(meta))
        native.x=1;native.y=2;native.width=3;native.height=4
        self.assertEqual(window_crop(buffer),(1,2,3,4))

    def test_metadata_survives_actual_rgb_conversion_pipeline(self):
        from gstreamer_crop import window_crop,_CropMeta,Gst,GstVideo
        Gst.init(None)
        pipeline=Gst.parse_launch('appsrc name=source format=time caps="video/x-raw,format=RGBx,width=8,height=6,framerate=10/1" ! videoconvert ! videorate ! video/x-raw,format=RGB,framerate=10/1 ! appsink name=frames sync=false')
        try:
            pipeline.set_state(Gst.State.PLAYING)
            source=pipeline.get_by_name('source')
            for i in range(2):
                buffer=Gst.Buffer.new_allocate(None,8*6*4,None)
                buffer.memset(0,0,buffer.get_size());buffer.pts=i*Gst.SECOND//10;buffer.duration=Gst.SECOND//10
                meta=buffer.add_meta(GstVideo.video_crop_meta_get_info(),None)
                native=_CropMeta.from_address(hash(meta))
                native.x=2;native.y=1;native.width=4;native.height=3
                self.assertEqual(source.emit('push-buffer',buffer),Gst.FlowReturn.OK)
            source.emit('end-of-stream')
            sample=pipeline.get_by_name('frames').emit('try-pull-sample',2*Gst.SECOND)
            self.assertIsNotNone(sample)
            self.assertEqual(window_crop(sample.get_buffer()),(2,1,4,3))
        finally:pipeline.set_state(Gst.State.NULL)

if __name__=='__main__':unittest.main()
