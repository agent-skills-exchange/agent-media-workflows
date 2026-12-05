"""Read GstVideoCropMeta without capturing, writing or changing any buffer.

PyGObject exposes this native metadata as base Gst.Meta, losing the crop fields.
Its boxed-object hash is the native pointer. This small, version-checked ABI
bridge reads the public GstMeta/GstVideoCropMeta structs while their owner buffer
remains referenced. Fail closed on a different API or unexpected struct identity.
"""
import ctypes
import gi
gi.require_version('Gst','1.0')
gi.require_version('GstVideo','1.0')
from gi.repository import Gst,GstVideo

class _CropMeta(ctypes.Structure):
    _fields_=[('flags',ctypes.c_uint),('info',ctypes.c_void_p),
              ('x',ctypes.c_uint),('y',ctypes.c_uint),
              ('width',ctypes.c_uint),('height',ctypes.c_uint)]

def window_crop(buffer):
    if Gst.version()[0]!=1:
        raise RuntimeError('Unsupported GStreamer metadata ABI')
    meta=buffer.get_meta(GstVideo.video_crop_meta_api_get_type())
    if meta is None:return None
    if meta.info.api!=GstVideo.video_crop_meta_api_get_type():
        raise RuntimeError('Unexpected crop metadata API')
    native=_CropMeta.from_address(hash(meta))
    if native.info!=hash(meta.info):
        raise RuntimeError('Unexpected crop metadata struct identity')
    return (native.x,native.y,native.width,native.height)
