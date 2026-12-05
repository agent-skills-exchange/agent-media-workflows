"""Pure window-only portal negotiation checks; never opens a portal or capture."""
def selection_options(available_sources,available_cursors,*,persist_mode=0):
    if type(available_sources) is not int or available_sources&2!=2:
        raise ValueError('Portal does not advertise window capture')
    if type(available_cursors) is not int or available_cursors&1!=1:
        raise ValueError('Portal cannot hide cursor for the selected test')
    if type(persist_mode) is not int or persist_mode not in [0,2]:
        raise ValueError('Persistence must be explicitly off or approved until revoked')
    return {'types':2,'multiple':False,'cursor_mode':1,'persist_mode':persist_mode}

def selected_window(response,results):
    if type(response) is not int or response!=0:
        raise ValueError('Portal cancelled or failed; do not retry or widen target')
    streams=results.get('streams',[])
    if not isinstance(streams,(list,tuple)) or len(streams)!=1:
        raise ValueError('Expected exactly one selected source')
    node,props=streams[0]
    if type(node) is not int or node<=0 or props.get('source_type')!=2:
        raise ValueError('Selected source is not a confirmed window')
    return node

def crop_rgb_window(raw,width,height,*,stride,offset=0,crop=None):
    """Copy only a validated window rectangle from a packed RGB frame.

    Crop is compositor metadata (x,y,width,height), never caller-guessed bounds.
    Missing metadata means the entire frame; identity checks still apply next.
    Invalid metadata fails closed rather than falling back to the full buffer.
    """
    if any(type(n) is not int for n in [width,height,stride,offset]) or width<=0 or height<=0 or stride<width*3 or offset<0:
        raise ValueError('Invalid RGB frame layout')
    if len(raw)<offset+(height-1)*stride+width*3:
        raise ValueError('Truncated RGB frame')
    if crop is None:crop=(0,0,width,height)
    if not isinstance(crop,(tuple,list)) or len(crop)!=4 or any(type(n) is not int for n in crop):
        raise ValueError('Invalid window crop metadata')
    x,y,w,h=crop
    if x<0 or y<0 or w<=0 or h<=0 or x+w>width or y+h>height:
        raise ValueError('Window crop lies outside the frame')
    rgb=b''.join(raw[offset+(y+row)*stride+x*3:offset+(y+row)*stride+(x+w)*3] for row in range(h))
    return rgb,w,h

def fixture_diagnostics(rgb,width,height,*,witness):
    """Non-retaining observations only. Never substitutes for fixture_pixels.

    Sample normalized marker positions to distinguish unexpected scaling from
    absent fixture content. Return booleans, never source pixels or text.
    """
    if type(width) is not int or type(height) is not int or width<=0 or height<=0 or len(rgb)!=width*height*3:
        raise ValueError('Invalid diagnostic sample layout')
    if not isinstance(witness,str) or len(witness)!=32 or set(witness)-{'0','1'}:
        raise ValueError('Invalid diagnostic witness')
    def pixel(x,y):
        offset=(min(height-1,int(y*height/320))*width+min(width-1,int(x*width/480)))*3
        return rgb[offset:offset+3]
    edges=all(r>230 and g<25 and b<25 for r,g,b in [pixel(x,y) for x,y in [(2,2),(477,2),(2,317),(477,317)]])
    witness_matches=True
    for i,bit in enumerate(witness):
        r,g,b=pixel(28+i*10,292)
        witness_matches &= r>230 and ((bit=='1' and g>230 and b<25) or (bit=='0' and g<25 and b>230))
    return {'same_aspect_ratio':width*320==height*480,
            'integer_fixture_scale':width%480==0 and height%320==0 and width//480==height//320,
            'normalized_four_edges':edges,'normalized_unique_witness':bool(witness_matches)}

def fixture_pixels(rgb,width,height,*,witness=None):
    """Reject non-fixture samples before retention; no general window identity claim."""
    if type(width) is not int or type(height) is not int or width<=0 or height<=0:
        raise ValueError('Invalid sample geometry')
    if width%480 or height%320 or width//480!=height//320:
        raise ValueError('Unexpected fixture raster or aspect ratio')
    if len(rgb)!=width*height*3:
        raise ValueError('Unexpected padded/truncated sample')
    for x,y in [(2,2),(width-3,2),(2,height-3),(width-3,height-3)]:
        r,g,b=rgb[(y*width+x)*3:(y*width+x)*3+3]
        if not (r>230 and g<25 and b<25):
            raise ValueError('Wrong/cropped target: fixture boundary absent')
    scale=width//480;row=rgb[80*scale*width*3:(80*scale+1)*width*3]
    green=[x for x in range(width) if row[x*3+1]>230 and row[x*3]<25 and row[x*3+2]<25]
    if not green:
        raise ValueError('Wrong target: synthetic moving marker absent')
    if witness is not None:
        if not isinstance(witness,str) or len(witness)!=32 or set(witness)-{'0','1'}:
            raise ValueError('Invalid synthetic source witness')
        for i,bit in enumerate(witness):
            x=(28+i*10)*scale;y=292*scale
            r,g,b=rgb[(y*width+x)*3:(y*width+x)*3+3]
            if not (r>230 and ((bit=='1' and g>230 and b<25) or (bit=='0' and g<25 and b>230))):
                raise ValueError('Wrong target: per-fixture witness absent')
    return sum(green)/len(green)
