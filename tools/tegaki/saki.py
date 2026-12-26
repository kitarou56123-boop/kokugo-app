# 指の本当の場所と、画面に出ている線の先との離れ（枠の幅360前後のうち何ドット）
import asyncio,sys,re,math,statistics as st,time
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"])
    c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
    await c.route(re.compile("^https://"),lambda r:r.abort()); g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8765/pv/index.html'); await g.wait_for_timeout(9000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()")
    await g.evaluate("""()=>{ window.__R=[];window.__N=0; const lt=CanvasRenderingContext2D.prototype.lineTo; let last=null; CanvasRenderingContext2D.prototype.lineTo=function(x,y){ if(this===ctT) last=[x*inkR.width/cv.width,y*inkR.height/cv.height]; return lt.call(this,x,y); };
      padrow.addEventListener('pointermove',e=>{ window.__N+=e.getPredictedEvents().length; const r=inkR, t=last; last=null; const o={ts:e.timeStamp,p:[e.clientX-r.left,e.clientY-r.top],t}; __R.push(o); requestAnimationFrame(()=>{const m=new MessageChannel(); m.port1.onmessage=()=>o.show=performance.now(); m.port2.postMessage(0);}); }); }""")
    cd=await c.new_cdp_session(g); r=await g.evaluate("(()=>{const r=cv.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
    paths={'まっすぐ':lambda u:(.1+.8*u,.5),'角（コの字）':lambda u:(.2+.6*min(1,u*2),.2+.6*max(0,u*2-1)),'丸':lambda u:(.5+.3*math.cos(6.28*u),.5+.3*math.sin(6.28*u))}
    for DD in (.35,.8):
     for n,f in paths.items():
      A=[];B=[];OV=[]
      for rep in range(6):
        await g.evaluate("__R.length=0;clearTimeout(recTimer);strokes=[];redraw()")
        async def T(ty,u,dt): x,y=f(u); await cd.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[] if ty=='touchEnd' else [{'id':1,'x':r[0]+x*r[2],'y':r[1]+y*r[3]}]})
        t0=time.perf_counter(); await T('touchStart',0,0); D=DD; TS=[]
        while (u:=(time.perf_counter()-t0)/D)<1: TS.append(asyncio.ensure_future(T("touchMove",u,0))); await asyncio.sleep(.008)
        await asyncio.gather(*TS); await T("touchEnd",1,0); await g.wait_for_timeout(120)
        R=await g.evaluate("__R"); 
        def at(t):
          for a,b2 in zip(R,R[1:]):
            if a['ts']<=t<=b2['ts']: k=(t-a['ts'])/max(1e-6,b2['ts']-a['ts']); return [a['p'][i]+(b2['p'][i]-a['p'][i])*k for i in (0,1)]
        for q in R[3:]:
          if not q.get('show'): continue
          z=at(q['show']); 
          if not z: continue
          A.append(math.dist(z,q['p'])); B.append(math.dist(z,q['t'] or q['p']))
          if q['t']: OV.append(min(math.dist(q['t'],[f(i/200)[0]*r[2],f(i/200)[1]*r[3]]) for i in range(201)))
      print(DD,"秒で1画",n,len(A),'離れの平均 前',round(st.mean(A),1),'→後',round(st.mean(B),1),'／本当の道からのはみ出し 最大',round(max(OV or [0]),1),'平均',round(st.mean(OV or [0]),2),'先読み',await g.evaluate('__N'))
      print('  消えたか',await g.evaluate("(()=>{const d=ctT.getImageData(0,0,cvT.width||1,cvT.height||1).data;return d.every(v=>!v)})()"))
asyncio.run(main())
