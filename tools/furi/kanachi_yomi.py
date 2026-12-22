# 地名の辞書のカタカナ入りの地名を全部、文字のまま読みの試験
import asyncio,json,sys,re,os,gzip,collections,unicodedata
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"; PORT=sys.argv[1]; src=sys.argv[2]; out=sys.argv[3]
W=json.load(open(src)); T=['{}','{}の病院','{}に行く','住所は{}です']
hira=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
N=lambda s:re.sub(r'\s','',hira(unicodedata.normalize('NFKC',s))).lower()
P=[('',''),('','のびょういん'),('','にいく'),('じゅうしょは','です')]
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
    pg=await ctx.new_page(); pg.set_default_timeout(0); pg.on('pageerror',lambda e:print("ERR",str(e)[:200])); await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(2500)
    f="""async ws=>{const tk=await loadKuromoji();await loadYomi();await loadChimei();const o=[];for(const w of ws){const k=await kataFix(w);const l=await fixLine(k,tk);const r=await lineTokens(l,tk);o.push([l,r.map(x=>[x.surface_form,x.reading||x.surface_form])]);}return o;}"""
    res={}
    for ti,t in enumerate(T):
      ng=[];ch=0
      for i in range(0,len(W),1000):
        B=W[i:i+1000]; r=await pg.evaluate(f,[t.format(w) for w,_ in B])
        for (w,a),(l,k) in zip(B,r):
          s=N(''.join(x[1] for x in k)); c=N(l)!=N(t.format(w)); ch+=c
          if c or not any(s==N(P[ti][0]+x+P[ti][1]) for x in a): ng.append([w,a,l if c else '',' '.join(hira(x[1]) for x in k)])
      print(t,len(W)-len(ng),'/',len(W),'字を変えた',ch,flush=True); res[t]=ng
    json.dump(res,open(out,'w'),ensure_ascii=False)
    await b.close()
asyncio.run(main())
