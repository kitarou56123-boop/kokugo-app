import asyncio,re,sys,os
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
    print('医',await g.evaluate("loadMed().then(()=>[MED.length,MEDJA.size,MEDEN.size,JSON.stringify([...MEDJA].slice(5000,5003)).slice(0,120),chHash(JSON.stringify([...MEDEN.keys()])),chHash(JSON.stringify([...MEDJA].map(([k,v])=>k+v.map(e=>e.g).join())))])"))
    for i in range(300):
      await g.wait_for_timeout(300)
      if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けました'): break
    await pin(40,110,0,0); await g.wait_for_timeout(1500)
    POS="(()=>{const r=pc.getBoundingClientRect(),p=photoEl.getBoundingClientRect();return [r.x-p.x,r.y-p.y,r.width,p.height].map(v=>+v.toFixed(1))})()"
    await g.evaluate("window.__p=[];(()=>{const f=t=>{const r=pc.getBoundingClientRect(),p=photoEl.getBoundingClientRect();window.__p.push([Math.round(t),+(r.x-p.x).toFixed(1),+(r.y-p.y).toFixed(1),+r.width.toFixed(1),PZT?1:0]);requestAnimationFrame(f)};requestAnimationFrame(f)})()")
    async def show(nm):
      P=await g.evaluate("window.__p.splice(0)"); k=max([n for n,q in enumerate(P) if q[4]] or [0]); d=[abs(P[n][2]-P[n-1][2]) for n in range(1,len(P))]
      print(nm,'コマ',len(P),'最後の位置',P[-1][1:4],'終わりの前後',P[k-1:k+3],'1コマの最大',max(d)); return P
    await pin(80,80,-50,-160,20); await g.wait_for_timeout(1500); P=await show('滑る'); print([q[2] for q in P[::4]][:40])
    await pin(80,80,60,120,20); await asyncio.sleep(.05); await T('touchStart',[(150,by)]); a=await g.evaluate(POS); await asyncio.sleep(.3); q=await g.evaluate(POS); print('触れて止まる',a,q,a==q); await T('touchEnd',[]); await g.wait_for_timeout(500); await show('後')
    # ゆっくり止めてから離す
    cx,cy=180,by; await T('touchStart',[(cx-80,cy)]); await T('touchStart',[(cx-80,cy),(cx+80,cy)])
    for n in range(10): await T('touchMove',[(cx-80,cy-5*n),(cx+80,cy-5*n)]); await asyncio.sleep(.016)
    await asyncio.sleep(.25); a=await g.evaluate(POS); await T('touchEnd',[]); await g.wait_for_timeout(400); print('止めて離す',a,await g.evaluate(POS))
    await pin(80,80,0,900,12); await g.wait_for_timeout(900); print('はし',await g.evaluate(POS),await g.evaluate("[pz,photoEl.scrollTop,!!PZT]"))
    await pin(80,80,-40,-200,15); await asyncio.sleep(.03); await g.evaluate("zoomCenter(2)"); await g.wait_for_timeout(300); print('途中でボタン',await g.evaluate(POS),await g.evaluate("[pz,!!PZT]"))
    w=await g.evaluate("(()=>{const w=FU.words.find(w=>w.t.includes('相談'));return JSON.stringify(w).slice(0,200)})()"); print(w)
    await b.close()
asyncio.run(main())
