"""Verify the distribution, reassemble split ZIPs and extract to a new folder.
Run: python3 reassemble_verify.py --output reproduced_v64
No Cloudy process or numerical fit is started.
"""
from pathlib import Path
import argparse,hashlib,json,zipfile
r=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,default=Path('reproduced_v64'));p.add_argument('--verify-only',action='store_true');a=p.parse_args()
m=json.loads((r/'DISTRIBUTION.json').read_text())
for name,d in m['files'].items():
 f=r/name;assert f.is_file(),f'Missing {name}';assert f.stat().st_size==d['bytes'],f'Wrong size: {name}';assert hashlib.sha256(f.read_bytes()).hexdigest()==d['sha256'],f'Hash mismatch: {name}'
print('Distribution checksums verified.')
for name,d in m['split_archives'].items():
 f=r/name
 with f.open('wb') as out:
  for part in d['parts']:out.write((r/part).read_bytes())
 assert hashlib.sha256(f.read_bytes()).hexdigest()==d['sha256'],f'Hash mismatch: {name}'
 with zipfile.ZipFile(f) as z:assert z.testzip() is None
print('Split ZIPs reassembled and verified.')
if a.verify_only:raise SystemExit(0)
a.output.mkdir(parents=True,exist_ok=False)
for name in ['scientific_inputs.zip','model_controls.zip','V1405Cas_v64_full_readthrough_source_20261219.zip']:
 with zipfile.ZipFile(r/name) as z:
  for i in z.infolist():
   dest=(a.output/i.filename).resolve();assert dest.is_relative_to(a.output.resolve()),'Unsafe archive member'
  z.extractall(a.output)
for d in json.loads((r/'FILE_MANIFEST.json').read_text()):
 f=a.output/d['path'];assert f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==d['sha256'],f"Extracted hash mismatch: {d['path']}"
print('All scientific-input and selected-output file hashes verified.')
print('Extracted to',a.output.resolve())
