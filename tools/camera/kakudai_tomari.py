import json,asyncio,re,sys,os
exec(open('t.py').read().split('async def main')[0])
R=int(sys.argv[2]) if len(sys.argv)>2 else 6
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
    async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:150])); await g.goto(f'http://localhost:8765/{sys.argv[1]}/index.html'); await g.wait_for_timeout(3000)
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.set_input_files('#picIn',sys.argv[3])
    cd=await c.new_cdp_session(g)
    await g.evaluate("""()=>{ window.__fr=[]; let l=0; const f=t=>{ if(l) window.__fr.push(t-l); l=t; requestAnimationFrame(f); }; requestAnimationFrame(f); }""")
    async def T(ty,pts): await cd.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(pts)]})
    async def st(name):
        v=await g.evaluate("window.__fr.splice(0)"); v.sort(); n=len(v)
        if n: print(name,'コマ',n,'中央',round(v[n//2]),'9割',round(v[int(n*.9)]),'最長',round(v[-1]),flush=True)
    async def pin(a0,a1,dx,dy,n=50):
        await g.evaluate("window.__fr.length=0")
        cx,cy=180,by; 
        await T('touchStart',[(cx-a0,cy)]); await T('touchStart',[(cx-a0,cy),(cx+a0,cy)])
        for i in range(1,n+1):
            t=i/n; a=a0+(a1-a0)*t; await T('touchMove',[(cx-a+dx*t,cy+dy*t),(cx+a+dx*t,cy+dy*t)]); await asyncio.sleep(.016)
        await T('touchEnd',[])
    await g.wait_for_timeout(1500); r=await g.evaluate("(()=>{const r=photoEl.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()"); by=r[1]+r[3]/2
    await cd.send('Emulation.setCPUThrottlingRate',{'rate':R})
    await g.evaluate("window.__tz=performance.now(); 0")
    print('ANIM',await g.evaluate("document.getAnimations().filter(a=>a.playState=='running').map(a=>(a.animationName||'')+' '+(a.effect&&a.effect.target?a.effect.target.tagName+'.'+a.effect.target.className+'#'+a.effect.target.id+(a.effect.target.checkVisibility()?' 見':' 隠'):''))"))
    TR=[]; done=asyncio.Event()
    cd.on('Tracing.dataCollected',lambda e:TR.extend(e['value'])); cd.on('Tracing.tracingComplete',lambda e:done.set())
    await cd.send('Tracing.start',{'categories':'devtools.timeline,toplevel,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'})
    for k in range(3):
      await pin(40,110,0,0); await st('拡大'); await pin(80,82,60,50); await st('移動'); await pin(110,40,0,0); await st('縮小')
    await cd.send('Tracing.end'); await done.wait(); json.dump(TR,open('tr.json','w')); print(await g.evaluate("FU.msg"))
    await b.close()
asyncio.run(main())
