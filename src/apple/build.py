"""Build Masterworks Apple candidates from tagged R4 inputs and independent art overlays."""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def baseline(path):
 return (HERE/'base'/path).read_bytes()
def build(path,name,extra):
 out=HERE/'editions'/name;out.mkdir(parents=True,exist_ok=True)
 manifest=json.loads(baseline(path+'/manifest.json'));manifest.update(name=name,version='0.2.3' if name=='Folio Graphite II' else '0.2.1')
 (out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (out/'theme.css').write_bytes(baseline(path+'/theme.css')+b'\n'+extra.encode())
def src(p):return (HERE/'source'/p).read_text()
build('themes/01/Folio — Aqua Millennium','Folio Aqua Millennium II',src('aqua-optics.css'))
spec=json.loads(src('chromac-specs.json'))
for name,v in spec.items():
 keys='sheet milk seam edge well belly inkshadow flare ink capink night nightmilk nightedge pale lens-size lamp lens-fall tilt knee wall foot radius tabcap'.split()
 vals=v['light']+v['dark']+v['geometry']
 assert len(keys)==len(vals)
 declarations='\n'.join('  --cm-'+k+':'+val+';' for k,val in zip(keys,vals))
 # 'inkshadow' is the denser edge behind the ribbon, not the text colour.
 css='/* '+v['brief']+' */\nbody {\n'+declarations+'\n}\n'+src('chromac-structure.css')
 css+='\nbody:not(.is-mobile) .workspace-ribbon.mod-left {border-inline-end-color:var(--cm-inkshadow);}\n'
 build('themes/03/Chromac - '+name,'Folio Chromac II - '+name,css)
gp=HERE/'source/graphite-mechanism.css'
if gp.exists():build('themes/02/Folio — Graphite Register','Folio Graphite II',gp.read_text())
