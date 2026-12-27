# 勉強の試験：全部の種類・むずかしさを10問ずつ解く（書く問題は KanjiVG の線をなぞる）
import sys
src=open('te3.py').read(); a=src.index("  out=[]\n  for k in K:"); b=src.index("async def main"); 
setup=src[:a].replace("async def run(b,v,mode):","async def run(b,v,mode):\n  SH=[]")
DR=src[src.index('r=await g.evaluate("""')+len('r=await g.evaluate("""'):src.index("const n0=strokes.length;")]
DR=DR.replace("document.getElementById('clear').click(); await S(20);","")+" return strokes.length; }"
body='''
  bad=[]; tot={}; mxb=[]
  for L in LS:
   for kd in KS:
    await g.evaluate("([L,k])=>{ _gbSt.ST.lv=L; _gbSt.ST.kd=k; _gbSt.ST.miss={}; showTab('study'); }",[L,kd]); await g.wait_for_timeout(150)
    if (L,kd)==(LS[0],KS[0]): await g.screenshot(path='st_menu.png')
    await g.click('#stGo'); await g.wait_for_function("document.querySelector('#stA,#stPad')",timeout=60000)
    ok=0; t0=0
    for i in range(10):
      q=await g.evaluate("(()=>{const r=_gbSt.run,q=r.Q[r.i];return {K:q.K,w:q.w,p:q.p,r:q.r,a:q.a,d:q.d,m:q.m,c:[...q.w][q.p]}})()")
      if await g.query_selector('#stA'):
        A=q['r']; o=await g.evaluate("[...document.querySelectorAll('#stA .stb')].map(b=>b.firstChild.textContent)")
        if len(o)!=4 or len(set(o))!=4: bad.append(('択',L,kd,q['w'],o))
        await g.wait_for_timeout(60)
        if i==1 and L==LS[-1]: await g.screenshot(path=f'st_{kd}q.png')
        n=o.index(A); 
        if i==9: n=(n+1)%len(o)
        await g.click(f'#stA .stb:nth-child({n+1})')
      else:
        s=await g.evaluate("""DRAW""",[q['c'],'normal'])
        await g.wait_for_timeout(60)
        if i==1: await g.screenshot(path=f'st_{kd}{L}w.png')
        if q['K'] in 'trp' and kd=='k': await g.screenshot(path=f"st_K{q['K']}.png")
        bt=await g.evaluate("document.getElementById('stChk').getBoundingClientRect().bottom"); mxb.append((round(bt),L,q['w']))
        if i==9: await g.click('#stNo')
        else:
          await g.click('#stChk'); await g.wait_for_function("document.querySelector('#stNx,#stY')",timeout=30000)
          if await g.query_selector('#stY'): bad.append(('読取',L,q['w'],q['c'],s,await g.inner_text('#stR .stm'))); 
          if await g.query_selector('#stY'):
            if len(bad)<3: await g.screenshot(path='st_near.png')
            await g.click('#stY')
      await g.wait_for_selector('#stNx'); 
      if i==1: await g.wait_for_timeout(500); await g.screenshot(path=f'st_{kd}{L}a.png')
      tx=await g.inner_text('#stR .stm'); ok+='正解' in tx
      box=await g.evaluate("[document.documentElement.scrollWidth,innerWidth,document.documentElement.scrollHeight]")
      if box[0]>box[1]+1: bad.append(('横はみ',L,kd,q['w'],box))
      await g.click('#stNx')
    await g.wait_for_selector('#stMr'); tot[L,kd]=ok; 
    if L==LS[-1]: await g.wait_for_timeout(200); await g.screenshot(path=f'st_{kd}r.png')
    print(L,kd,ok,await g.evaluate('[..._gbSt.run.Q].length'),await g.evaluate("Object.keys(_gbSt.ST.miss).length"),flush=True)
  for x in bad: print(x)
  print('ボタンの下はし',sorted(mxb,reverse=True)[:4])
  # まちがえた問題だけ → 戻る → 手で書く が今まで通り動くか
  await g.click('#stAg'); await g.wait_for_timeout(500); print('まちがい',await g.evaluate("_gbSt.run.Q.length"))
  await g.evaluate("history.back()"); await g.wait_for_timeout(500); print('戻る',await g.evaluate("[curTabN,!!document.getElementById('stGo'),document.querySelector('.tabs').className,document.getElementById('t-more').textContent]"))
  await g.evaluate("history.back()"); await g.wait_for_timeout(500); print('もう1度戻る',await g.evaluate("[curTabN,pad.parentElement.parentElement.id,document.getElementById('hint').textContent]"))
  print('手で書く',await g.evaluate("""DRAW""",['森','normal'])); await g.wait_for_timeout(1500); print(await g.evaluate("[...wres.querySelectorAll('button.cand')].map(b=>b.textContent).slice(0,3)")); await g.screenshot(path='st_write.png')
  await c.close()
LS=sys.argv[1].split(',') ; KS=sys.argv[2]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); await run(b,'pv','normal'); await b.close()
asyncio.run(main())
'''.replace("DRAW",DR)
exec(setup+body)
