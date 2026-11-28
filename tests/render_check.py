from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import mimetypes,json,io,sys,re,base64
root=Path(__file__).resolve().parents[1]
output=Path(sys.argv[1]) if len(sys.argv)>1 else root/'tests'; output.mkdir(exist_ok=True,parents=True)
reports=[]
def uri(path):
 f=root/path
 return 'data:'+str(mimetypes.guess_type(f.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(f.read_bytes()).decode()
html=(root/'index.html').read_text()
css=re.sub(r"url\(['\"]?([^'\")]+)['\"]?\)",lambda m:'url("'+uri(m[1])+'")',(root/'styles.css').read_text())
html=re.sub(r'<link[^>]*href="styles.css"[^>]*>',lambda m:'<style>'+css+'</style>',html)
scripts=[]
html=re.sub(r'<script[^>]*src="([^" ]+\.js)"[^>]*></script>',lambda m:scripts.append('<script>'+ (root/m[1]).read_text()+'</script>') or '',html)
html=html.replace('</body>',''.join(scripts)+'</body>')
html=re.sub(r'(src|href)="(assets/[^" ]+)"',lambda m:m[1]+'="'+uri(m[2])+'"',html)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w,h,js in [(1920,1080,True),(1440,900,True),(820,1180,True),(390,844,True),(1440,900,False)]:
  page=b.new_page(viewport={'width':w,'height':h},java_script_enabled=js,reduced_motion='no-preference' if w==1920 else 'reduce'); errors=[]; failed=[]; blocked=[]
  page.on('pageerror',lambda e: errors.append(str(e))); page.on('requestfailed',lambda r:failed.append(r.url))
  def route(r):
   path=r.request.url.split('https://80fee.test/',1)[-1].split('?',1)[0] or 'index.html'
   if 'history_torn_mask.svg' in path:blocked.append(path);r.abort();return
   f=root/path
   if f.is_file():r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
   else:r.fulfill(status=404,body='missing')
  page.set_content(html,wait_until='load')
  history=page.locator('#history');history.scroll_into_view_if_needed();page.wait_for_timeout(1150)
  for loc in ['#history-title','.timeline .year','.timeline h3']:
   assert all(x.is_visible() for x in page.locator(loc).all()),loc
  info=history.evaluate('e=>({mask:getComputedStyle(e).maskImage,clip:getComputedStyle(e).clipPath,background:getComputedStyle(e.querySelector(".history-artwork")).backgroundColor,height:e.offsetHeight,overflow:document.documentElement.scrollWidth>innerWidth})')
  assert info['mask']=='none' and info['clip']=='none' and not info['overflow'],info
  # Screenshot-pixel assertion rather than just DOM visibility. A transparent section would be navy.
  raw=history.screenshot(animations='disabled'); im=Image.open(io.BytesIO(raw)).convert('RGB'); sample=im.crop((int(im.width*.25),int(im.height*.15),int(im.width*.75),int(im.height*.85))); pixels=list(sample.getdata()); fraction=sum(r>150 and g>100 and r>b+15 for r,g,b in pixels)/len(pixels); assert fraction>.55,(w,fraction)
  if js:
   for section in ['home','origin','history','tokenomics','community']:
    page.locator('#'+section).evaluate('(e)=>e.scrollIntoView({block:"start",behavior:"instant"})'); page.wait_for_timeout(350)
    assert page.locator('#nav-links [aria-current="location"]').get_attribute('href')=='#'+section,(section,page.locator('#nav-links [aria-current="location"]').get_attribute('href'),page.evaluate('scrollY'))
   page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(350)
  if js and w in (1440,390,1920):
   im.save(output/f'80FEE_history_{w}.png')
   if w in (1440,390):page.screenshot(path=str(output/f'80FEE_final_{w}.png'),full_page=True,animations='disabled')
  assert not errors and not failed and not blocked,(errors,failed,blocked)
  reports.append({'viewport':[w,h],'javascript':js,'motion':'normal' if w==1920 else 'reduced','history_paper_pixel_fraction':round(fraction,3),'mask':info['mask'],'history_height':info['height'],'overflow':info['overflow'],'errors':errors,'failed_requests':failed,'external_history_mask_requests':blocked})
  page.close()
 b.close()
(root/'tests/browser-report.json').write_text(json.dumps(reports,indent=2));print(json.dumps(reports,indent=2))
