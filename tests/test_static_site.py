from pathlib import Path
import csv,re,unittest
ROOT=Path(__file__).resolve().parents[1]
class StaticTests(unittest.TestCase):
 def test_files_and_relative_resources(self):
  for f in ['index.html','styles/site.css','scripts/site.js','assets/favicon.svg','assets/synthetic-led-schematic.png','README.md','README.pt-BR.md','LICENSE','THIRD_PARTY_NOTICES.md']: self.assertTrue((ROOT/f).is_file(),f)
  h=(ROOT/'index.html').read_text(encoding='utf-8-sig')
  for u in re.findall(r'(?:src|href)="([^"]+)"',h):
   self.assertFalse(u.startswith(('http://','https://','//','/')),u)
   if not u.startswith('#'): self.assertTrue((ROOT/u).is_file(),u)
 def test_excludes_private_toolchain(self):
  self.assertFalse({'package-lock.json','package.json','node_modules','index.tsx','tscircuit.config.json'} & {p.name for p in ROOT.rglob('*')})
 def test_rights_matrix_matches_images(self):
  with (ROOT/'docs/render_rights_matrix.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
  allowed={r['file'] for r in rows if r['decision']=='INCLUDE'}
  actual={p.relative_to(ROOT).as_posix() for p in (ROOT/'assets').glob('*') if p.suffix.lower() in {'.png','.jpg','.jpeg','.svg'}}
  self.assertEqual(allowed,actual); self.assertTrue(all(r['evidence'] for r in rows))
 def test_visible_safety_notice(self):
  h=(ROOT/'index.html').read_text(encoding='utf-8-sig'); self.assertIn('Not electrically validated',h); self.assertIn('Not intended for PCB manufacturing or installation in a vehicle',h)
if __name__=='__main__': unittest.main()


