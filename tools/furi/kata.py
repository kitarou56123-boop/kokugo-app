# カタカナと漢字の見分けの試験（kataFix）。正しい文をそのまま＋1字ずつ入れ替えて元に戻るか。
# python3 kata.py [出口の番号=8765]   ガリ勉を localhost に出しておく。写真は使わない（1分ほど）
import asyncio,sys,json,re,os,glob
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"; PORT=sys.argv[1] if len(sys.argv)>1 else "8765"; H=os.path.dirname(os.path.abspath(__file__))
P="工エ口ロ力カ夕タ卜ト八ハ二ニ才オ千チ一ー"; PR={}
for i in range(0,len(P),2): PR[P[i]]=P[i+1]; PR[P[i+1]]=P[i]
L=[l for l in open(H+'/kata.txt',encoding='utf-8').read().split('\n') if l and not l.startswith('# ')]
k=L.index('ロ径'); BAD={'カ所','カを抜く','工の字形の鋼材','ロの中を見せて','エ事中','タ刊を読む','カ士','ニ人三脚','## 後'}
W=[x for x in L[:k] if x not in BAD]
for f in sorted(glob.glob(H+'/cases*.txt')): W+=[l.split('|')[1].replace('/','') for l in open(f,encoding='utf-8').read().split('\n') if l and l[0]!='#']
W=list(dict.fromkeys(W)); X=[(w[:i]+PR[c]+w[i+1:],w) for w in W for i,c in enumerate(w) if c in PR]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); ctx=await b.new_context(service_workers="block")
    async def cdn(r):
      u=r.request.url
      if "/npm/" in u:
        pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        if os.path.exists(lp): return await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*"})
      await r.abort()
    await ctx.route("https://cdn.jsdelivr.net/**",cdn)
    for q in ["https://huggingface.co/**","https://unpkg.com/**","https://fonts.googleapis.com/**"]: await ctx.route(q,lambda r:r.abort())
    pg=await ctx.new_page(); pg.on('pageerror',lambda e:print("ERR",str(e)[:200])); await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(2500)
    f="""async ws=>{ await loadKuromoji(); await loadYomi(); try{await loadChimei();}catch(e){} const t0=performance.now(), o=[]; for(const w of ws) o.push(await kataFix(w)); return [o,(performance.now()-t0)/ws.length]; }"""
    r,ms=await pg.evaluate(f,W); br=[(a,c) for a,c in zip(W,r) if a!=c]; print(f'正しい文 {len(W)} 壊した {len(br)} 1文{ms:.1f}ミリ秒',' ｜ '.join(a+'→'+c for a,c in br))
    r,_=await pg.evaluate(f,[x[0] for x in X]); ng=[(x[0],c) for x,c in zip(X,r) if x[1]!=c]; print(f'1字入れ替え 元に戻った {len(X)-len(ng)}/{len(X)}'); print(' ｜ '.join(a+'→'+c for a,c in ng[:40]))
    M=[x for x in L[k:]]; r,_=await pg.evaluate(f,M); print(' ｜ '.join(a+'→'+c for a,c in zip(M,r)))
    await b.close()
asyncio.run(main())
