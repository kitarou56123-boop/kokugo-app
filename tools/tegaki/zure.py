import asyncio,sys,re,os
exec(open('t.py').read().split('async def main')[0])
async def main():
  v=sys.argv[1]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"])
    for mode in ('画と画の間に手のひら','触れたままの手のひら','ふつうに書く','書いた後に画面を動かす'):
     for sy in (0,60):
      c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
      async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
      await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn); await c.route("https://huggingface.co/LT8/**",lambda r:r.fulfill(path="/home/claude/hand/"+r.request.url.split('/')[-1],headers={"Access-Control-Allow-Origin":"*"}))
      g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:80])); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(3000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.evaluate("Promise.all([loadKVG(),loadHandModel()]).then(()=>0)")
      await g.evaluate(f"scrollTo(0,{sy})"); await g.wait_for_timeout(300)
      S=await g.evaluate("KVG.get('馬').split('|').map(s=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',s);const n=p.getTotalLength();return [...Array(9)].map((_,i)=>{const q=p.getPointAtLength(n*i/8);return [.08+q.x/109*.84,.08+q.y/109*.84]})})")
      cd=await c.new_cdp_session(g); R=await g.evaluate("(()=>{const r=cv.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()"); Y0=await g.evaluate("scrollY")
      async def T(ty,P): await cd.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[{'id':i,'x':x,'y':y} for i,x,y in P]})
      py=min(655,R[1]+R[3]+45); k=0; Ys=[]
      for s in S:
        palm=False; q=[(R[0]+x*R[2],R[1]+y*R[3]) for x,y in s]; P0=[(9,250,py)]
        if mode=='触れたままの手のひら' and k==0: k=1; hold=[py]; await T('touchStart',[(9,250,py)]); await asyncio.sleep(.05)
        if mode=='画と画の間に手のひら' and s is not S[0]:
          await T('touchStart',[(9,250,py)])
          for i in range(1,7): await T('touchMove',[(9,250,py-5*i)]); await asyncio.sleep(.014)
          await T('touchEnd',[]); await asyncio.sleep(.03)
        if mode=='触れたままの手のひら':
          H=lambda:[(9,250,hold[0])]
          await T('touchStart',H()+[(1,*q[0])])
          for pt in q[1:]: await T('touchMove',H()+[(1,*pt)]); await asyncio.sleep(.014)
          for i in range(6): hold[0]-=4; await T('touchMove',H()); await asyncio.sleep(.014)
          await asyncio.sleep(.1); Ys.append(round(await g.evaluate("scrollY"))); continue
        if palm and '先' in mode: await T('touchStart',P0); await asyncio.sleep(.03)
        await T('touchStart',(P0 if palm and '先' in mode else [])+[(1,*q[0])])
        if palm and '後' in mode: await T('touchStart',[(1,*q[0]),*P0])
        for i,pt in enumerate(q[1:]):
          await T('touchMove',([(9,250,py-6*(i+1))] if palm else [])+[(1,*pt)]); await asyncio.sleep(.014)
        await T('touchEnd',[]); await asyncio.sleep(.16); Ys.append(round(await g.evaluate("scrollY")))
      await T('touchEnd',[]) if mode=='触れたままの手のひら' else None
      await g.wait_for_timeout(1800); y1=round(await g.evaluate("scrollY")); res=await g.evaluate("[strokes.length,[...wres.querySelectorAll('.cand')].slice(0,3).map(b=>[...b.textContent][0]).join('')]")
      ex=''
      if '後に' in mode:
        await T('touchStart',[(1,180,640)]); 
        for i in range(1,12): await T('touchMove',[(1,180,640-12*i)]); await asyncio.sleep(.016)
        await T('touchEnd',[]); await g.wait_for_timeout(500); ex=' → 動かした後 '+str(round(await g.evaluate("scrollY")))
      print(v,mode,'始め',round(Y0),'1画ごと',Ys,'終わり',y1,res,ex,flush=True)
      if sy==0: await g.screenshot(path=f"zure_{v}_{'abcd'[('画と画の間に手のひら','触れたままの手のひら','ふつうに書く','書いた後に画面を動かす').index(mode)]}.png")
      await c.close()
    await b.close()
asyncio.run(main())
