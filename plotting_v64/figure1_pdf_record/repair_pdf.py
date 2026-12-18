"""Supply the missing phase operand in four existing PDF annotation streams."""
from pathlib import Path
import re,json,hashlib,fitz,numpy as np
r=Path(__file__).resolve().parent;p=r/'published_1db338f_lightcurve.pdf';before=fitz.open(p);d=fitz.open(p);changed=[]
for x in d[0].get_contents():
 a=d.xref_stream(x);b=re.sub(rb'(\[2 2\])\s+d\b',rb'\1 0 d',a)
 if a!=b:d.update_stream(x,b);changed.append(x)
assert len(changed)==4
out=r.parent/'fig/V1405Cas_AAVSO_lightcurve.pdf';d.save(out,garbage=4,deflate=True);after=fitz.open(out)
clip=fitz.Rect(0,195,298.7999878,369.8399963)
a=before[0].get_pixmap(matrix=fitz.Matrix(3,3),clip=clip).samples;b=after[0].get_pixmap(matrix=fitz.Matrix(3,3),clip=clip).samples
assert a==b,'Lower panel changed'
assert before[0].get_text()==after[0].get_text()
# Main images, including their native resolution, are untouched.
assert [(x['width'],x['height'],x['digest']) for x in before[0].get_image_info(hashes=True)]==[(x['width'],x['height'],x['digest']) for x in after[0].get_image_info(hashes=True)]
(r/'validation.json').write_text(json.dumps({'annotation_streams_fixed':len(changed),'lower_panel_pixel_identical':True,'all_text_identical':True,'native_image_data_unchanged':True,'before_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'after_sha256':hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))
print('Fixed four dash commands; text, native image and lower-panel pixels unchanged.')
