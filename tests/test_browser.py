import shutil,tempfile,threading,unittest
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass
class BrowserTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.temp=tempfile.TemporaryDirectory(); cls.serve=Path(cls.temp.name); shutil.copytree(ROOT,cls.serve/'circuitforge')
  cls.server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(cls.serve)))
  threading.Thread(target=cls.server.serve_forever,daemon=True).start(); cls.url=f'http://127.0.0.1:{cls.server.server_port}/'
 @classmethod
 def tearDownClass(cls): cls.server.shutdown(); cls.server.server_close(); cls.temp.cleanup()
 def test_chromium_subpath_responsive_zoom_and_network(self):
  errors=[]; external=[]; bad_status=[]
  with sync_playwright() as p:
   browser=p.chromium.launch(headless=True)
   for width,height in [(1920,1080),(1366,768),(844,390),(390,844)]:
    page=browser.new_page(viewport={'width':width,'height':height})
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if not r.url.startswith('http://127.0.0.1:') else None)
    page.goto(self.url+'circuitforge/',wait_until='networkidle')
    self.assertIn('CircuitForge',page.title()); self.assertEqual(page.locator('.zoom img').count(),1)
    self.assertTrue(page.locator('.zoom img').evaluate('(i)=>i.complete&&i.naturalWidth>0'))
    self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    page.locator('.zoom').click(); self.assertEqual(page.locator('#preview[open]').count(),1)
    page.locator('.close').click(); self.assertEqual(page.locator('#preview[open]').count(),0)
    if width==390: page.screenshot(path=str(ROOT.parents[1]/'captures/circuitforge-mobile-390x844.png'),full_page=True)
    if width==1366: page.screenshot(path=str(ROOT.parents[1]/'captures/circuitforge-desktop-1366x768.png'),full_page=True)
    page.close()
   browser.close()
  self.assertEqual(errors,[]); self.assertEqual(external,[]); self.assertEqual(bad_status,[])
if __name__=='__main__': unittest.main()


