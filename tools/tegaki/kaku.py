import asyncio,sys,re,json,os
exec(open('t.py').read().split('async def main')[0])
K="山川田町森林花鳥風月病院医者薬学校先生電車駅道橋海空雨雪春夏秋冬朝昼夜東西南北鯛鮪鯵鰯嚥褥瘡鬱齋邊髙曜難議警護観覧顔験響競露躍"
async def run(b,v,mode):
  c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
  async def cdn(r):
    u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
    await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
  await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
  await c.route("https://huggingface.co/LT8/**",lambda r:r.fulfill(path="/home/claude/hand/"+r.request.url.split('/')[-1],headers={"Access-Control-Allow-Origin":"*"}))
  g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:100])); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(3000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.evaluate("Promise.all([loadKVG(),loadHandModel()]).then(()=>0)")
  out=[]
  for k in K:
    r=await g.evaluate("""async([k,mode])=>{ Element.prototype.setPointerCapture=()=>{}; const S=ms=>new Promise(r=>setTimeout(r,ms)); document.getElementById('clear').click(); await S(20); const R=cv.getBoundingClientRect(); const d=KVG.get(k); if(!d) return null; const L=(Array.isArray(d)?d:String(d).split(/[|;]/)).map(x=>x.d||x).filter(x=>/^M/i.test(x));
      const E=(t,id,x,y)=>cv.dispatchEvent(new PointerEvent('pointer'+t,{pointerId:id,clientX:R.left+(.08+x/109*.84)*R.width,clientY:R.top+(.08+y/109*.84)*R.height,bubbles:true,cancelable:true,pointerType:'touch'}));
      let id=10, prev=null; if(mode==='palm') { E('down',5,108,108); await S(130); }
      for(const s of L){ const p=document.createElementNS('http://www.w3.org/2000/svg','path'); p.setAttribute('d',s); const n=p.getTotalLength(), P=[]; for(let i=0;i<=12;i++){ const q=p.getPointAtLength(n*i/12); P.push([q.x,q.y]); }
        const me=id++; E('down',me,...P[0]); E('move',me,...P[1]); if(prev){ E('up',prev.id,...prev.p); prev=null; } for(let i=2;i<12;i++) E('move',me,...P[i]); if(mode==='over') { E('move',me,...P[12]); prev={id:me,p:P[12]}; } else E('up',me,...P[12]); if(mode==='palm') await S(8); }
      if(prev) E('up',prev.id,...prev.p); if(mode==='palm') E('up',5,108,108); const n0=strokes.length;
      for(let i=0;i<150;i++){ await S(40); const c=[...wres.querySelectorAll('button.cand')].map(b=>b.textContent[0]?[...b.textContent][0]:''); if(c.length) return [k,L.length,n0,c.slice(0,8)]; } return [k,L.length,n0,[]]; }""",[k,mode]); 
    if r: out.append(r)
  await c.close(); return out
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); D={}
    for mode in ('normal','over','palm'):
      for v in ('rel','pv'):
        o=D[v,mode]=await run(b,v,mode); print(mode,v,'字',len(o),'1番に出た',sum(r[3][:1]==[r[0]] for r in o),'8つの中',sum(r[0] in r[3] for r in o),'画数が合う',sum(r[1]==r[2] for r in o),flush=True)
    a,c=D['rel','normal'],D['pv','normal']; print('ふつうに書いた時の候補が違う',[(x,y) for x,y in zip(a,c) if x[3]!=y[3]][:6])
    await b.close()
asyncio.run(main())
