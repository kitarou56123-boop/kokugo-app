# 勉強の試験：全部の種類・むずかしさを10問ずつ解く（書く問題は KanjiVG の線をなぞる）
import sys
src=open('te3.py').read(); a=src.index("  out=[]\n  for k in K:"); b=src.index("async def main"); 
setup=src[:a].replace("async def run(b,v,mode):","async def run(b,v,mode):\n  SH=[]")
DR=src[src.index('r=await g.evaluate("""')+len('r=await g.evaluate("""'):src.index("const n0=strokes.length;")]
DR=DR.replace("document.getElementById('clear').click(); await S(20);","")+" return strokes.length; }"
body='''
  await g.evaluate("_gbSt.load().then(()=>0)")
  S=[[[155,360],[240,400],[330,425]],[[245,655],[160,755]],[[530,130],[470,280],[375,435]],[[510,220],[550,290],[600,345]],[[345,540],[450,480],[545,450]],[[395,655],[500,610],[620,570],[670,590],[650,640],[575,675]],[[460,505],[490,690],[520,880]]]
  OK=S[:6]+[[[500,612],[510,700],[520,880]]]
  for nm,L in (('つき出し',S),('正しい',OK),('1本足りない',S[:4]+S[5:6]+OK[6:])):
    await g.evaluate("()=>{ showTab('study'); const b=_gbSt.BK.find(x=>x.k==='r'&&x.w==='冷静'); _gbSt.start([Object.assign({K:'r',p:0},b)]); }"); await g.wait_for_selector('#stPad'); await g.wait_for_timeout(300)
    n=await g.evaluate("""async L=>{ const S=ms=>new Promise(r=>setTimeout(r,ms)); Element.prototype.setPointerCapture=()=>{}; const R=cv.getBoundingClientRect(); let id=10; const E=(t,id,x,y)=>cv.dispatchEvent(new PointerEvent('pointer'+t,{pointerId:id,clientX:R.left+R.width*.2+x*.2,clientY:R.top+60+y*.2,bubbles:true,cancelable:true,pointerType:'touch'}));
      for(const s of L){ const P=[]; for(let i=1;i<s.length;i++) for(let k=0;k<6;k++) P.push([s[i-1][0]+(s[i][0]-s[i-1][0])*k/6,s[i-1][1]+(s[i][1]-s[i-1][1])*k/6]); P.push(s[s.length-1]); const me=id++; E('down',me,...P[0]); for(const p of P.slice(1)) E('move',me,...p); E('up',me,...P[P.length-1]); await S(10); } return strokes.length; }""",L)
    await g.click('#stChk'); await g.wait_for_function("document.querySelector('#stNx,#stY')",timeout=30000); await g.wait_for_timeout(300)
    print(nm,n,(await g.inner_text('#stR .stm')).replace(chr(10),'／')[:90])
    if nm=='つき出し': await g.screenshot(path='rei1.png')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); await run(b,'rel','normal'); await b.close()
asyncio.run(main())
'''.replace("DRAW",DR)
exec(setup+body)
