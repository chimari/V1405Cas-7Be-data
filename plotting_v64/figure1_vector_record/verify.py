"""Independent aggregation and vector-PDF checks; no measurements or model fit."""
from pathlib import Path
import csv,math,statistics,json,hashlib,subprocess,fitz
r=Path(__file__).resolve().parent
raw=list(csv.DictReader((r/'photometry.csv').open()));groups={}
for q in raw:
 phase=float(q['jd'])-2459291.9236
 if q['is_limit'].lower()=='true' or not 0<=phase<=1050 or q['band']!='Johnson V':continue
 groups.setdefault((math.floor(phase),q['observer']),[]).append((phase,float(q['mag'])))
byday={}
for (day,observer),rows in groups.items():byday.setdefault(day,[]).append((statistics.median(x[0] for x in rows),statistics.median(x[1] for x in rows)))
daily={int(q['day']):(float(q['phase']),float(q['mag'])) for q in csv.DictReader((r/'daily_V.csv').open())}
assert daily.keys()==byday.keys()
err=0.
for day,rows in byday.items():
 expected=(statistics.median(x[0] for x in rows),statistics.median(x[1] for x in rows))
 err=max(err,*[abs(a-b) for a,b in zip(expected,daily[day])])
assert err<1e-10
near=[q for q in raw if q['is_limit'].lower()!='true' and 97.5<=float(q['jd'])-2459291.9236<=105 and q['transformed'].lower() in ['true','false']]
export=list(csv.DictReader((r/'close_optical.csv').open()));assert len(near)==len(export)==255
for a,b in zip(near,export):
 for col in ['#','band','observer','transformed']:assert a[col]==b[col],(col,a[col],b[col])
 for col in ['jd','mag']:assert abs(float(a[col])-float(b[col]))<1e-10
# Preserve the photometric normalization quoted in the manuscript.
from datetime import datetime,timezone
j0=datetime(2021,6,26,10,13,30,tzinfo=timezone.utc).timestamp()/86400+2440587.5
j1=datetime(2021,6,26,10,18,30,tzinfo=timezone.utc).timestamp()/86400+2440587.5
fjq=[float(q['mag']) for q in raw if q['observer']=='FJQ' and q['band']=='Johnson V' and q['transformed'].lower()=='true' and j0<=float(q['jd'])<=j1]
assert len(fjq)==9 and abs(statistics.median(fjq)-7.293)<1e-12
p=r.parent/'fig/V1405Cas_AAVSO_lightcurve.pdf'
with fitz.open(p) as d:
 assert len(d)==1
 assert d[0].rect.width==298.79998779296875 and d[0].rect.height==369.8399963378906
 assert not d[0].get_image_info()
 fonts=[{'name':f[3],'type':f[2],'embedded':bool(d.extract_font(f[0])[3])} for f in d[0].get_fonts()]
 assert all(f['embedded'] and f['type']!='Type3' for f in fonts)
 text=d[0].get_text();assert all(x in text for x in ['Apr 23','Jun 26','Aug 13','Nov 29','Swift UVW1','HDS'])
 ext=[]
 for b in d[0].get_text('blocks'):
  if b[0]<-1 or b[1]<-1 or b[2]>d[0].rect.width+1 or b[3]>d[0].rect.height+1:ext.append(b[:4])
 assert not ext,ext
q=subprocess.run(['pdfimages','-list',str(p)],capture_output=True,text=True);assert q.returncode==0 and not q.stderr
out={'independent_daily_V_max_abs_difference':err,'daily_V_days':len(daily),'same_255_close_optical_points':True,'unchanged_FJQ_V_median':statistics.median(fjq),'FJQ_points':len(fjq),'raster_images':0,'fonts':fonts,'pdf_parser_errors':False,'all_epoch_labels_present':True,'size_points':[298.79998779296875,369.8399963378906],'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'new_fit_or_measurement':False}
(r/'validation.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
