import asyncio,sys,re,os,json
exec(open('t.py').read().split('async def main')[0])
from collections import defaultdict
async def one(b,v,R,trace=False):
  c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
  async def cdn(r):
    u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
    await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
  await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn); await c.route("https://huggingface.co/LT8/**",lambda r:r.fulfill(path="/home/claude/hand/"+r.request.url.split('/')[-1],headers={"Access-Control-Allow-Origin":"*"}))
  g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:80])); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(3000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.evaluate("Promise.all([loadKVG(),loadHandModel()]).then(()=>0)"); await g.wait_for_timeout(6000)
  S=await g.evaluate("KVG.get('駅').split('|').map(s=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',s);const n=p.getTotalLength();return [...Array(13)].map((_,i)=>{const q=p.getPointAtLength(n*i/12);return [.08+q.x/109*.84,.08+q.y/109*.84]})})")
  await g.evaluate("""()=>{ window.__D=[];window.__M=[];window.__L=[]; const st=CanvasRenderingContext2D.prototype.stroke; let wait=null;
    CanvasRenderingContext2D.prototype.stroke=function(){ const r=st.apply(this,arguments); if(wait&&this.canvas.closest&&this.canvas.closest('#pad')){ const t=performance.now(); window[wait[1]].push([t-wait[0],0]); const w=window[wait[1]][window[wait[1]].length-1], t0=wait[0]; wait=null; requestAnimationFrame(()=>{ const ch=new MessageChannel(); ch.port1.onmessage=()=>{ w[1]=performance.now()-t0; }; ch.port2.postMessage(0); }); } return r; };
    for(const [n,k] of [['pointerdown','__D'],['pointermove','__M']]) addEventListener(n,e=>{ wait=[e.timeStamp,k]; },true);
    new PerformanceObserver(l=>{ for(const e of l.getEntries()) window.__L.push(Math.round(e.duration)); }).observe({entryTypes:['longtask']}); }""")
  cd=await c.new_cdp_session(g); r=await g.evaluate("(()=>{const r=cv.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()"); await cd.send('Emulation.setCPUThrottlingRate',{'rate':R})
  TR=[]; done=asyncio.Event()
  if trace:
    cd.on('Tracing.dataCollected',lambda e:TR.extend(e['value'])); cd.on('Tracing.tracingComplete',lambda e:done.set())
    await cd.send('Tracing.start',{'categories':'devtools.timeline,v8.execute,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'})
  async def T(ty,P): await cd.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[{'id':1,'x':r[0]+x*r[2],'y':r[1]+y*r[3]} for x,y in P]})
  for rep in range(2):
    for s in S:
      await T('touchStart',[s[0]])
      for q in s[1:]: await T('touchMove',[q]); await asyncio.sleep(.016)
      await T('touchEnd',[]); await asyncio.sleep(.22)
    await g.wait_for_timeout(1500); await g.evaluate("document.getElementById('clear').click()"); await g.wait_for_timeout(300)
  if trace: await cd.send('Tracing.end'); await done.wait(); json.dump(TR,open('tr.json','w'))
  D,M,L=await g.evaluate("[__D,__M,__L]"); f=lambda a,k:(lambda s:(round(s[len(s)//2]),round(s[int(len(s)*.9)]),round(s[-1])) if s else None)(sorted(x[k] for x in a if x[k]))
  print(v,'書き始め：描くまで(中央,9割,最長)',f(D,0),'画面へ',f(D,1),'｜動き：',f(M,0),'画面へ',f(M,1),'｜50ミリ秒超の止まり',len(L),sorted(L)[-6:],flush=True); await c.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"])
    for v in sys.argv[2:]: await one(b,v,float(sys.argv[1]),len(sys.argv)==3)
    await b.close()
asyncio.run(main())
