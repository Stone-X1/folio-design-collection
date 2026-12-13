"""Exercise what a maintainer and a reader actually do with the source snapshot."""
import hashlib,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parents[1]
def run(*args):
    return subprocess.run([sys.executable,'-B',str(ROOT/'tools/folio.py'),*map(str,args)],capture_output=True,text=True)
class Handoff(unittest.TestCase):
    def test_locked_packages(self):
        x=run('check'); self.assertEqual(x.returncode,0,x.stderr); self.assertIn('23 packages',x.stdout)
    def test_graphite_split_location_source_gate(self):
        source=(ROOT/'src/apple/source/graphite-mechanism.css').read_text()
        gate=source.split('In a split editor the current group remains identifiable',1)[1]
        self.assertIn('@media screen and (forced-colors:none) and (prefers-contrast:no-preference)',gate)
        self.assertIn('body.theme-light.mod-macos:not(.is-mobile,.is-focused)',gate)
        self.assertIn('body.theme-light.mod-macos.is-focused:not(.is-mobile)',gate)
        self.assertEqual(gate.count('.workspace-tabs.mod-active:not(.mod-stacked)'),2)
        self.assertEqual(gate.count('0 -1px var(--graphite-edge)'),2)
        self.assertIn('inset 0 2px #828286',gate)
        self.assertIn('inset 0 2px var(--graphite-secondary)',gate)
    def test_demo(self):
        cat={x['name']:x for x in json.loads((ROOT/'catalogue.json').read_text())}
        with tempfile.TemporaryDirectory() as t:
            vault=Path(t)/'fiction'; name='Folio Absolute - Aperture'
            x=run('demo','--edition',name,'--out',vault); self.assertEqual(x.returncode,0,x.stderr)
            a=json.loads((vault/'.obsidian/appearance.json').read_text()); self.assertEqual(a,{'cssTheme':name,'theme':'obsidian'})
            theme=vault/'.obsidian/themes'/name
            self.assertEqual(hashlib.sha256((theme/'theme.css').read_bytes()).hexdigest(),cat[name]['cssSHA'])
            self.assertEqual((theme/'LICENSE.txt').read_bytes(),(ROOT/'LICENSE').read_bytes())
            self.assertEqual(sorted(p.name for p in vault.glob('*.md')),['Start Here.md','The folded sheet.md'])
            self.assertEqual(ElementTree.parse(vault/'Plates/Margin study.svg').getroot().tag,'{http://www.w3.org/2000/svg}svg')
            self.assertIn('[[The folded sheet]]',(vault/'Start Here.md').read_text())
            self.assertIn('[[Start Here|',(vault/'The folded sheet.md').read_text())
            self.assertNotEqual(run('demo','--out',vault).returncode,0)
            invalid=Path(t)/'invalid'; self.assertNotEqual(run('demo','--out',invalid,'--edition','not-a-theme').returncode,0);self.assertFalse(invalid.exists())
if __name__=='__main__':unittest.main()
