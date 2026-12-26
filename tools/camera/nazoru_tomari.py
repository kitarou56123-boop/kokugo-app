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
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.set_input_files('#picIn','/home/claude/waku/big.jpg')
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
    for i in range(400):
      await g.wait_for_timeout(300)
      if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けました'): break
    await g.wait_for_timeout(3000); await cd.send('Emulation.setCPUThrottlingRate',{'rate':R})
    await g.evaluate("zoomCenter(2);photoEl.scrollLeft=0;photoEl.scrollTop=0"); await g.wait_for_timeout(800)
    if len(sys.argv)>3: await g.evaluate(open('gi.js').read())
    TR=[]; done=asyncio.Event()
    cd.on('Tracing.dataCollected',lambda e:TR.extend(e['value'])); cd.on('Tracing.tracingComplete',lambda e:done.set())
    await cd.send('Tracing.start',{'categories':'devtools.timeline,v8.execute,toplevel,disabled-by-default-devtools.timeline,disabled-by-default-v8.cpu_profiler','transferMode':'ReportEvents'}); await g.wait_for_timeout(1500)
    for ln in (1,2,3):
      q=await g.evaluate("([x0,x1,y])=>{const r=pc.getBoundingClientRect(),s=r.width/3024;return [r.x+x0*s,r.x+x1*s,r.y+y*s]}",[190+88*0,190+88*6,120+ln*172+64]); await g.evaluate("window.__fr.length=0; wordInfo.innerHTML=''; camRes.innerHTML=''; window.__t9=0")
      await T('touchStart',[(q[0],q[2])]); n=45
      for i in range(1,n+1): await T('touchMove',[(q[0]+(q[1]-q[0])*i/n,q[2])]); await asyncio.sleep(.016)
      await st('なぞる'); await g.evaluate("window.__t9=performance.now()"); await T('touchEnd',[])
      await g.evaluate("new Promise(r=>{ const f=()=>{ if(camRes.querySelector('.furi,ruby')) window.__a=performance.now()-window.__t9; if(wordInfo.querySelector('.word')||performance.now()-window.__t9>9000) r(); else setTimeout(f,10); if(window.__a&&!window.__b0){window.__b0=window.__a;} }; window.__a=0;window.__b0=0; f(); })")
      print('  離してから 読み',round(await g.evaluate("window.__b0")),'意味',round(await g.evaluate("performance.now()-window.__t9")),await g.evaluate("camRes.innerText.replace(/\\s+/g,' ').slice(0,40)")); await g.wait_for_timeout(1500)
    await cd.send('Tracing.end'); await done.wait(); json.dump(TR,open('tr.json','w'))
    if len(sys.argv)>3: print(*sorted((await g.evaluate('Object.entries(window.__gi).map(([k,v])=>[Math.round(v[1]),v[0],k,v[2]])')),reverse=True)[:22],sep='\n')
    await b.close()
asyncio.run(main())
