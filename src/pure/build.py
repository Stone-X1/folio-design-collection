"""Assemble autonomous Absolute packets. Klein is maintained separately."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
for source,name,mode in [('interval','Folio Absolute - Interval','light'),('nocturne','Folio Absolute - Aperture','dark'),('register','Folio Absolute - Value Scale','light')]:
    folder=ROOT/'editions'/name
    folder.mkdir(exist_ok=True,parents=True)
    core=(ROOT/'src'/'native.css').read_text()
    art=(ROOT/'src'/f'{source}.css').read_text()
    (folder/'theme.css').write_text((core+'\n'+art).replace('SCOPE',f'.theme-{mode}'))
    (folder/'manifest.json').write_text(json.dumps({'name':name,'version':('0.2.1' if source=='register' else '0.2.0'),'minAppVersion':'1.10.0','author':'PALE Folio Lab'},indent=2)+'\n')
