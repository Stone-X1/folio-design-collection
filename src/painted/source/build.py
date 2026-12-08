"""Regenerate the six installable candidates from sources. No app, Vault or network access."""
import json
from pathlib import Path
here=Path(__file__).resolve().parent
shared=(here/'common.css').read_text()
fonts={'serif':'Georgia,"Songti SC","Noto Serif CJK SC",serif','sans-serif':'-apple-system,BlinkMacSystemFont,"PingFang SC","Noto Sans CJK SC",sans-serif'}
for title,d in json.loads((here/'palettes.json').read_text()).items():
 name='Folio '+title
 path=here.parent/'editions'/name;path.mkdir(exist_ok=True,parents=True)
 style='/* @settings\nname: '+name+'\nid: folio-pp-'+d['slug']+'\nsettings:\n  -\n    id: pp-painted-grain\n    title: Fine grain across the workspace\n    description: Optional fine paper texture; off by default.\n    type: class-toggle\n    default: false\n*/\n'
 tokens='body:is(.theme-light,.theme-dark){\n'+'\n'.join(' --p-'+k+':'+(fonts[v] if k=='type' else v)+';' for k,v in d.items() if k not in ('slug','mode'))+'\n}\n'
 (path/'theme.css').write_text(style+tokens+shared+'\n'+(here/(d['slug']+'.css')).read_text())
 (path/'manifest.json').write_text(json.dumps({'name':name,'version':('0.2.2' if d['slug']=='broadcast' else '0.2.1'),'minAppVersion':'1.7.0','author':'Folio'},indent=2)+'\n')
