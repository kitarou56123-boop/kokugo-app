import asyncio,re,os,subprocess,sys
from playwright.async_api import async_playwright
ROOT,LOW,THR=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1
NM="/tmp/ortweb/node_modules/"; EV={k:v for k,v in os.environ.items() if 'proxy' not in k.lower()}
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
def rss():
  m=0
  for d in os.listdir('/proc'):
    if d.isdigit():
      try:
        if b'--type=renderer' in open(f'/proc/{d}/cmdline','rb').read():
          t=open(f'/proc/{d}/status').read(); m=max(m,int(re.search(r'RssAnon:\s+(\d+)',t)[1])//1024)
      except Exception: pass
  return m
sv=subprocess.Popen(['python3','-m','http.server','8795','-d',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox","--js-flags=--expose-gc"],env=EV); c=await b.new_context(service_workers="block",viewport={'width':360,'height':690},device_scale_factor=2)
    async def cdn(r):
      u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
      if os.path.exists(lp): await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"})
      else: await r.abort()
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/LT8/**",lambda r:r.fulfill(path="/home/claude/wik/cdn/"+os.path.basename(r.request.url.split('?')[0]),headers={"Access-Control-Allow-Origin":"*"}))
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    await c.add_init_script("Object.defineProperty(Navigator.prototype,'deviceMemory',{get:()=>4});localStorage.setItem('gariben-prefetch','13');localStorage.setItem('gariben-fonts','1');"+("localStorage.setItem('gariben-low',String(Date.now()));" if LOW=='1' else ""))
    g=await c.new_page(); g.on('crash',lambda *_:print('★落ちた')); await g.goto('http://localhost:8795/index.html'); cd=await c.new_cdp_session(g)
    if THR>1: await cd.send('Emulation.setCPUThrottlingRate',{'rate':THR})
    async def heap():
      m=await cd.send('Runtime.getHeapUsage'); return f"JS {m['usedSize']//1048576}/{m['totalSize']//1048576}"
    await g.wait_for_timeout(12000); print('開いた後',rss(),await heap())
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.wait_for_timeout(4000); print('カメラの画面',rss())
    F=['/mnt/user-data/uploads/54399d05-image.png','/mnt/user-data/uploads/3ee85219-image.png','/mnt/user-data/uploads/3418d687-image.png','/home/claude/kyu/tb/t00.png','/home/claude/kyu/tb/t01.png']
    for f in F:
      await g.evaluate("FU.msg=null"); await g.set_input_files('#picIn',f); m=0; h=0
      for i in range(1500):
        await g.wait_for_timeout(100); m=max(m,rss())
        if i%10==0: h=max(h,(await cd.send('Runtime.getHeapUsage'))['usedSize']//1048576)
        if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けました') and i>15: break
      print(os.path.basename(f),'山',m,'終わり',rss(),'JSの山',h,await heap(),f'{i/10}秒',flush=True); await g.wait_for_timeout(1000)
    await b.close()
try: asyncio.run(main())
finally: sv.kill()
