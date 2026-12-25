# アプリのまま、文の試験の絵を読む：前後の字と、直った・壊れた
import asyncio,json,sys
sys.path.insert(0,'..'); from playwright.async_api import async_playwright
from ev import mk
src=open('col.py').read(); JS=src.split('JS="""')[1].split('"""')[0].replace("window.__reg=null; const x=await v5Line(c); o.push([w,x.t,+x.p.toFixed(3),window.__reg]);","const run=async()=>{ const x=await v5Line(c); let t=x.t; try{ const d=await v5DictFix({text:t,lines:[{t,c:x.p}],conf:x.p}); t=await fixLine(d.text,window.__tk); }catch(e){} return t; }; window.__noctx=1; const A=await run(); window.__noctx=0; const t0=performance.now(); const B=await run(); o.push([w,A,B,performance.now()-t0]);")
CF={'m':['Noto Sans CJK JP',22,1.3],'s':['Noto Serif CJK JP',22,1.1],'t':['Noto Sans CJK JP',15,0.7],'i':['IPAGothic',18,0.8],'c':['Noto Serif CJK JP',26,0.4]}
PORT,sr,out,a,b=sys.argv[1:6]; ks=sys.argv[6] if len(sys.argv)>6 else 'msitc'; W=json.load(open(sr))[int(a)::int(b)]
async def main():
  async with async_playwright() as p:
    br,pg=await mk(p,PORT); await pg.evaluate("async()=>{ window.__tk=await loadKuromoji(); await loadV5(); const f=v5Ctx; v5Ctx=async function(s,...a){ return window.__noctx?s:f(s,...a); }; window.__cxLog=[]; }")
    R={}
    for k in ks:
      R[k]=[]
      for i in range(0,len(W),50): R[k]+=await pg.evaluate(JS,[W[i:i+50],CF[k],i+7])
      json.dump(R,open(out,'w'),ensure_ascii=False)
    print([x for x in await pg.evaluate("window.__cxLog") if x[0]=='ERR'][:2]); await br.close()
asyncio.run(main())
