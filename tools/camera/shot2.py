import asyncio,json,os,re,time,sys,base64
from playwright.async_api import async_playwright
src=open('/home/claude/kokugo-app/tools/furi/run.py').read()
NM="/tmp/ortweb/node_modules/"; L=json.load(open('L.json'))
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
B='http://localhost:8791/'
INIT='''navigator.mediaDevices.getUserMedia=async()=>{const im=new Image();im.src="/t_frame.png";await im.decode();const c=document.createElement("canvas");c.width=1080;c.height=1920;const g=c.getContext("2d");window.__iv=setInterval(()=>g.drawImage(im,0,0),33);g.drawImage(im,0,0);return c.captureStream(30)};
window.ImageCapture=class{constructor(t){} async getPhotoCapabilities(){return{imageWidth:{max:3120}}} async takePhoto(){const m=window.__mode; if(m=="fail")throw 1; await new Promise(r=>setTimeout(r,m=="slow"?4000:600)); return (await fetch("/t_"+(m=="slow"||m=="zoom"?"good":m)+".jpg")).blob()}};'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); 
    for mode in sys.argv[1:]:
      ctx=await b.new_context(service_workers="block",viewport={'width':390,'height':844},device_scale_factor=2)
      async def cdn(r):
        u=r.request.url; fn=u.split('/')[-1].split('?')[0]
        if "/npm/" in u:
          pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
          if os.path.exists(lp): return await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(fn),"Cross-Origin-Resource-Policy":"cross-origin"})
        await r.abort()
      await ctx.route(re.compile(r"^https://"),lambda r:r.abort()); await ctx.route("https://cdn.jsdelivr.net/**",cdn)
      await ctx.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
      await ctx.route("**/t_*",lambda r:r.fulfill(path=r.request.url.split('/t_')[1]))
      await ctx.add_init_script('try{ if(!sessionStorage.x&&"'+mode+'"=="good-k"){sessionStorage.x=1;localStorage.setItem("gariben-shot","1")} }catch(e){}'); await ctx.add_init_script(INIT+f'window.__mode="{mode.split("-")[0]}";window.__noFine={"true" if "-" in mode else "false"};')
      g=await ctx.new_page(); g.set_default_timeout(60000); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
      await g.goto(B+'index.html',wait_until='domcontentloaded'); await g.wait_for_timeout(3500); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()")
      await g.click('#t-cam'); await g.wait_for_timeout(500); await g.click('#camGo'); await g.wait_for_timeout(1500)
      if 'zoom' in mode: await g.evaluate("lcSetZoom(2)")
      await g.evaluate("window.__fuLog=[];FU.msg=null;window.__t0=performance.now();const o=loadPhoto;loadPhoto=async(...a)=>{await o(...a);window.__t1=performance.now()}")
      T0=time.time(); await g.click('#lcS')
      for i in range(500):
        await g.wait_for_timeout(300); m=await g.evaluate("FU.msg||''")
        if m.startswith('ふりがなを付けました') or '見つかりません' in m: break
      r=await g.evaluate("({last:LCHI.last,ph:[photo.width,photo.height],hi:photoHi&&[photoHi.W,photoHi.H],ms:Math.round(window.__t1-window.__t0),open:lcEl.classList.contains('open'),fade:document.getElementById('lcFade').style.display,log:window.__fuLog})")
      T9=time.time(); lg=r.pop('log'); s='|'.join(x['t'] for x in lg); ok=sum(t in s for t in L)
      if mode=='good': json.dump(s,open('log.json','w'),ensure_ascii=False)
      await g.screenshot(path=f's_{mode}.png'); await g.wait_for_timeout(4000)
      print(mode,'かかった秒',round(T9-T0,1),'正しい行',ok,'/',len(L),r,await g.evaluate("[localStorage.getItem('gariben-shot'),localStorage.getItem('gariben-nohi')]"),s[:200] if False else '',flush=True); await ctx.close()
asyncio.run(main())
