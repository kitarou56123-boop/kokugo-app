import asyncio,sys,re
from playwright.async_api import async_playwright
async def main():
  v=sys.argv[1]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
    await c.route(re.compile("^https://"),lambda r:r.abort()); g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:120]))
    await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(3000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.wait_for_timeout(4000)
    cd=await c.new_cdp_session(g); r=await g.evaluate("(()=>{pad.scrollIntoView({block:'center'});const r=pad.getBoundingClientRect(),u=undo.getBoundingClientRect(),w=document.querySelector('.padrow').getBoundingClientRect();return [r.x,r.y,r.width,r.height,u.x,w.x,w.y,w.width,w.height,document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).id]})()"); print(v,'枠',[x if isinstance(x,str) else round(x) for x in r]); X,Y,W,H=r[:4]
    async def T(ty,P): await cd.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[{'id':i,'x':X+x*W,'y':Y+y*H} for i,x,y in P]})
    async def clr():
      nonlocal X,Y,W,H
      await g.evaluate("(()=>{clearTimeout(recTimer);strokes=[];cur=null;if(window.INK)INK.clear();redraw();wmeta.textContent='';wres.innerHTML='';pad.scrollIntoView({block:'center'})})()"); await g.wait_for_timeout(350); X,Y,W,H=await g.evaluate("(()=>{const r=pad.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
    async def rep(n):
      s=await g.evaluate("strokes.map(s=>[s.length,+Math.hypot(...[0,1].map(k=>Math.max(...s.map(p=>p[k]))-Math.min(...s.map(p=>p[k])))).toFixed(2)])"); sc=await g.evaluate("scrollY"); print('  ',n,'→ 画数',len(s),'[点の数, 長さ]',s,'画面',round(sc),flush=True); await clr()
    async def line(a,b,n=10,dt=.012,i=0):
      await T('touchStart',[(i,*a)])
      for k in range(1,n+1): t=k/n; await T('touchMove',[(i,a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)]); await asyncio.sleep(dt)
      await T('touchEnd',[])
    if len(sys.argv)>2: pass
    await g.evaluate("window.__ev=[];for(const n of ['pointerdown','pointermove','pointerup','pointercancel'])addEventListener(n,e=>__ev.push(n.slice(7)+e.pointerId),true)")
    await clr(); await line((.2,.5),(.8,.5)); await rep('ふつうの1画'); await g.evaluate('__ev.length=0')
    # 手のひら・別の指が先に触れている
    await T('touchStart',[(5,.95,.95)]); await asyncio.sleep(.2); await T('touchStart',[(5,.95,.95),(1,.2,.3)])
    for k in range(1,6): await T('touchMove',[(5,.95,.95),(1,.2+.06*k,.3)]); await asyncio.sleep(.012)
    await T('touchMove',[(1,.5,.3)])
    for k in range(6,11): await T('touchMove',[(1,.2+.06*k,.3)]); await asyncio.sleep(.012)
    await T('touchEnd',[]); print('   ',' '.join(await g.evaluate('__ev.splice(0)'))); await rep('手のひらが触れたまま書き、途中で離れた')
    # 前の指が離れきる前に次の画
    await T('touchStart',[(1,.2,.3)])
    for k in range(1,8): await T('touchMove',[(1,.2+.08*k,.3)]); await asyncio.sleep(.012)
    await T('touchStart',[(1,.76,.3),(2,.2,.6)]); await T('touchMove',[(1,.77,.3),(2,.25,.6)]); await T('touchMove',[(2,.25,.6)])
    for k in range(1,8): await T('touchMove',[(2,.25+.07*k,.6)]); await asyncio.sleep(.012)
    await T('touchEnd',[]); await rep('前の画を離しきる前に次の画')
    for nm,a in (('左の外から',(-.03,.5)),('上の外から',(.5,-.04)),('下の外から',(.5,1.03))):
      await line(a,(.5,.5) if nm[0]!='左' else (.6,.5)); await rep('枠のすぐ外('+nm+')書き始め')
    # 画面が忙しい時に曲がった線を速く
    await g.evaluate("setTimeout(()=>{const t=performance.now();while(performance.now()-t<400);},30)"); await asyncio.sleep(.05)
    P=[(.2,.2),(.35,.2),(.5,.2),(.65,.2),(.8,.2),(.8,.35),(.8,.5),(.8,.65),(.8,.8)]
    fs=[asyncio.ensure_future(T('touchStart',[(0,*P[0])]))]
    for q in P[1:]: await asyncio.sleep(.012); fs.append(asyncio.ensure_future(T('touchMove',[(0,*q)])))
    fs.append(asyncio.ensure_future(T('touchEnd',[]))); await asyncio.gather(*fs)
    s=await g.evaluate("strokes.map(s=>Math.min(...s.map(p=>Math.hypot(p[0]-.8,p[1]-.2))).toFixed(2))"); print('   角までの距離(0が正しい)',s); await rep('忙しい時に角のある線')
    # 手のひらを後から置く
    await T('touchStart',[(1,.2,.3)])
    for k in range(1,11):
      P=[(1,.2+.06*k,.3)]+([(7,.95,.95)] if k>4 else [])
      await T('touchStart' if k==5 else 'touchMove',P); await asyncio.sleep(.012)
    await T('touchMove',[(7,.95,.95)]); await asyncio.sleep(.05); await T('touchEnd',[]); await rep('書いている途中で手のひらが触れた')
    # ボタンが今まで通り押せる
    await line((.2,.3),(.8,.3)); await line((.2,.6),(.8,.6)); await g.tap('#undo'); print('   1画戻す後',await g.evaluate('strokes.length')); await g.tap('#clear'); print('   消す後',await g.evaluate('strokes.length')); await clr()
    # 動きが届く前に離した
    await T('touchStart',[(0,.3,.3)]); await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]}); await rep('点')
    await b.close()
asyncio.run(main())
