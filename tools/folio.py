#!/usr/bin/env python3
"""Build installable Obsidian themes from public-tree inputs using only Python 3."""
import argparse,hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_STORED
root=Path(__file__).resolve().parent.parent;sha=lambda b:hashlib.sha256(b).hexdigest()
def build(out, relock=None):
 catalogue=json.loads((root/'catalogue.json').read_text())
 with tempfile.TemporaryDirectory() as t:
  src=Path(t)/'src';shutil.copytree(root/'src',src)
  for script in ['apple/build.py','pure/build.py','painted/source/build.py']:
   subprocess.run([sys.executable,'-B',str(src/script)],check=True)
  byname={}
  for e in catalogue:
   n=e['name']
   if e['kind']=='overlay':
    css=(src/'standalone'/'Folio Gazette — Evening Edition'/'theme.css').read_bytes()+b'\n'+(src/'ink/measure.css').read_bytes()
    pair={'theme.css':css,'manifest.json':(src/'ink/column-measure.json').read_bytes()}
   else:
    d=(src/'standalone' if e['kind']=='standalone' else src/e['family']/'editions')/n
    pair={f:(d/f).read_bytes() for f in ['manifest.json','theme.css']}
   m=json.loads(pair['manifest.json'])
   if relock==n:
    if m['name']!=n:raise ValueError('A rename requires an explicit catalogue migration')
    e.update(cssSHA=sha(pair['theme.css']),manifestSHA=sha(pair['manifest.json']),version=m['version'])
   elif relock is None and (sha(pair['theme.css']),sha(pair['manifest.json']),m['name'],m['version'])!=(e['cssSHA'],e['manifestSHA'],n,e['version']): raise ValueError('Edition lock mismatch: '+n+'; review your change before deliberately updating catalogue.json.')
   pair['LICENSE.txt']=(root/'LICENSE').read_bytes()
   byname[n]=pair
  if relock is not None:
   if relock not in byname:raise ValueError('Unknown edition: '+relock)
   (root/'catalogue.json').write_text(json.dumps(catalogue,ensure_ascii=False,indent=2)+'\n')
   return
  out.mkdir(parents=True,exist_ok=True)
  for n,pair in byname.items():
   dest=out/(n+'.zip')
   with ZipFile(dest,'w') as z:
    for f in sorted(pair):
     i=ZipInfo(n+'/'+f,date_time=(2000,1,1,0,0,0));i.compress_type=ZIP_STORED;i.create_system=3;i.external_attr=0o100644<<16;z.writestr(i,pair[f])
   with ZipFile(dest) as z:
    assert z.testzip() is None and sorted(z.namelist())==sorted(n+'/'+f for f in pair)
    for f,b in pair.items():assert z.read(n+'/'+f)==b
  return {n+'.zip':sha((out/(n+'.zip')).read_bytes()) for n in sorted(byname)}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=['build','check','demo','relock']);ap.add_argument('--out',type=Path,default=root/'dist');ap.add_argument('--edition',default='Folio Aqua Millennium II');args=ap.parse_args()
 if args.action=='relock':
  build(None,relock=args.edition);print('Review catalogue.json diff for: '+args.edition)
 elif args.action=='check':
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);a=build(p/'first');b=build(p/'second');assert a==b
  print(f'{len(a)} packages reproduced twice; every source lock and archive read-back passed.')
 elif args.action=='demo':
  if args.out==root/'dist' or args.out.exists():ap.error('Use --out with a new destination (it must not exist).')
  with tempfile.TemporaryDirectory() as t:
   zdir=Path(t); allz=build(zdir); selected=args.edition+'.zip'
   if selected not in allz:ap.error('Unknown edition; see catalogue.json')
   shutil.copytree(root/'demo'/'Folio Sample',args.out)
   conf=args.out/'.obsidian';d=conf/'themes'/args.edition;d.mkdir(parents=True)
   with ZipFile(zdir/selected) as z:
    for n in ['manifest.json','theme.css','LICENSE.txt']:(d/n).write_bytes(z.read(args.edition+'/'+n))
   dark=args.edition=='Folio Absolute - Aperture'
   (conf/'appearance.json').write_text(json.dumps({'cssTheme':args.edition,'theme':'obsidian' if dark else 'moonstone'},ensure_ascii=False)+'\n')
  print('New synthetic demo vault created. Open that folder as a vault; no existing vault was changed.')
 else:
  digests=build(args.out);(args.out/'SHA256SUMS').write_text(''.join(h+'  '+k+'\n' for k,h in digests.items()));print(f'{len(digests)} installable packages built.')
if __name__=='__main__':main()
