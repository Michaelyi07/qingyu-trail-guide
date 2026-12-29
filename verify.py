import sys,os,subprocess,time,json,datetime,platform,math,importlib.metadata as md
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
sys.stdout.reconfigure(encoding='utf8')
R=Path(__file__).resolve().parent
out=Path(sys.argv[1]);out.mkdir(exist_ok=False,parents=True)
def check(name,value,expected):
 print(name,repr(value),'target',repr(expected),flush=True)
 assert value==expected,name
def test(pg,ctx,url):
 pg.set_viewport_size(dict(width=1280,height=800));pg.goto(url)
 spec=json.loads((R/'inputs/survey.json').read_text(encoding='utf8'))
 z={p[0]:p[-1] for p in spec['points']}
 edges={a[0]:a for a in spec['segments']}
 def state(id,ids):
  path=[edges[k] for k in ids]
  m=sum(e[3] for e in path)
  grade=('%+.1f%%'%((z[id]-z[path[-1][1]])*100/path[-1][3])) if path else '—'
  a=pg.evaluate("""()=>[...['which','height','distance','grade'].map(k=>document.getElementById(k).textContent),Array.from(document.querySelectorAll('.lit'),p=>p.id),document.querySelector('[aria-pressed=true]').id,document.querySelectorAll('.lit.barred').length,Array.from(document.querySelectorAll('li'),e=>e.innerText)]""")
  check('M '+id,a,[id+'　'+next(p[1] for p in spec['points'] if p[0]==id),str(z[id])+' m',str(m)+' m',grade,ids,'node'+id,0,[e[5]+'　'+str(e[3])+' m' for e in path]])
  check('access flag',pg.inner_text('#accessInfo'),'全程无障碍通行' if all(e[4] for e in path) else '含台阶 · 不适合轮椅')
 def shot(n):
  for _ in range(50):
   if pg.evaluate("Array.from(document.querySelectorAll('.lit')).every(e=>parseFloat(e.style.strokeDashoffset)===0)"):break
   pg.wait_for_timeout(80)
  print('dash end',pg.eval_on_selector_all('.lit','es=>es.map(e=>e.style.strokeDashoffset)'))
  check('trace completed',pg.evaluate("Array.from(document.querySelectorAll('.lit')).every(e=>+e.style.strokeDashoffset===0)"),True)
  pg.screenshot(path=out/(n+'.png'),full_page=True)
 def readable():
  labels=pg.evaluate("""()=>Array.from(document.querySelectorAll('.tag'),e=>{
    let r=e.getBoundingClientRect(),w=document.querySelector('#viewport').getBoundingClientRect()
    return [e.textContent,r.height,r.left>=w.left&&r.right<=w.right&&r.top>=w.top&&r.bottom<=w.bottom]
  })""")
  print('labels',labels)
  check('selected label visible',all(x[1]>=14 for x in labels) and next(x[2] for x in labels if x[0] in pg.inner_text('#which')),True)
 state('C',['pine','ridge']);shot('normal')
 pg.click('#closure');state('C',['pine','bend'])
 check('ridge closed',pg.locator('#ridge.barred').count(),1)
 shot('detour')
 if '--wrong' in sys.argv:check('intentional wrong detour',pg.inner_text('#distance'),'951 m')
 for id,a,b,length,ac,name,d in spec['segments']:
  check('source d '+id,pg.locator('#'+id).get_attribute('d'),d)
 for id,name,x,y,height in spec['points']:
  check('position '+id,pg.locator('#node'+id).get_attribute('transform'),'translate('+str(x)+' '+str(y)+')')
 pg.click('#reset')
 pg.locator('#viewport').focus()
 for id,ids in zip('ABCD',[[],['pine'],['pine','ridge'],['pine','bird']]):
  pg.keyboard.press('Tab');check('keyboard',pg.evaluate('document.activeElement.id'),'node'+id)
  state(id,ids);readable()
 pg.keyboard.press('ArrowLeft');pg.keyboard.press('Enter');state('C',['pine','ridge'])
 pg.click('#access');state('C',['pine','bend'])
 pg.click('#closure');state('C',['pine','bend'])
 check('both restrictions on',pg.locator('[aria-checked=true]').count(),2)
 pg.click('#access');state('C',['pine','bend'])
 pg.click('#access');pg.click('#closure');state('C',['pine','bend'])
 pg.click('#access');state('C',['pine','ridge'])
 pg.click('#closure')
 pg.wait_for_timeout(90)
 pg.evaluate("()=>{const b=document.querySelector('#closure');b.click();b.click()}")
 pg.wait_for_timeout(800)
 state('C',['pine','bend'])
 check('no stale trace',pg.evaluate("['pine','bend'].every(id=>document.getElementById(id).style.strokeDashoffset==='0')&&document.getElementById('ridge').style.strokeDashoffset===''"),True)
 pg.click('#nodeD');state('D',['pine','bird'])
 pg.click('#nodeC');state('C',['pine','bend'])
 pg.click('#plus');pg.click('#plus');pg.click('#plus')
 check('zoom',pg.inner_text('#factor'),'160%');readable();shot('zoom')
 pg.click('#minus');check('zoom out',pg.inner_text('#factor'),'140%')
 pg.click('#reset');state('C',['pine','ridge'])
 check('reset',pg.evaluate("[document.getElementById('factor').innerText,document.querySelectorAll('[aria-checked=true],.barred').length]"),['100%',0])
 pg.set_viewport_size(dict(width=390,height=844));pg.wait_for_timeout(300)
 for id in 'ABCD':
  pg.locator('#node'+id).focus();readable()
 pg.keyboard.press('ArrowLeft');pg.click('#closure');state('C',['pine','bend']);shot('mobile')
 pg.emulate_media(reduced_motion='reduce')
 pg.click('#reset');check('no motion',pg.locator('#ridge').evaluate('e=>e.style.strokeDashoffset'),'0')
 pg.click('#closure');pg.click('#closure');pg.click('#closure')
 state('C',['pine','bend'])
 check('correct distance',pg.inner_text('#distance'),'950 m')

def run():
 print(datetime.datetime.now().astimezone().isoformat(),platform.system(),platform.release(),platform.version(),sys.version.split()[0],md.version('playwright'),md.version('Pillow'))
 print('node serve.mjs',subprocess.check_output(['node','-v'],text=True).strip())
 srv=subprocess.Popen(['node','serve.mjs'],cwd=R/'reference',stdout=subprocess.PIPE,text=True)
 try:
  url=srv.stdout.readline().strip()
  assert url.startswith('http://127.0.0.1:')
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--disable-background-networking','--disable-gpu','--renderer-process-limit=2','--num-raster-threads=1','--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
   print('Chromium',browser.version,'external DNS disabled / loopback and local files only')
   ctx=browser.new_context(service_workers='block',device_scale_factor=1)
   errors=[]
   def route(rt):
    u=rt.request.url
    if u.startswith(url) or u.startswith(('file:','data:')):return rt.continue_()
    errors.append('external request');rt.abort()
   ctx.route('**/*',route)
   ctx.on('page',lambda p:(p.on('pageerror',lambda e:errors.append(str(e))),p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)))
   ctx.on('response',lambda r:errors.append(str(r.status)) if r.status>=400 else None)
   pg=ctx.new_page();pg.set_default_timeout(5000)
   try:test(pg,ctx,url);check('network / runtime errors',errors,[])
   except Exception:
    pg.screenshot(path=out/'failure.png');raise
   finally:browser.close()
 finally:
  srv.terminate();srv.wait(timeout=6)
 print('PASS')
try:run()
except AssertionError as exc:
 if '--wrong' in sys.argv and str(exc).startswith('intentional wrong'):
  print('NEGATIVE DETECTED',str(exc))
  sys.exit(1)
 raise
