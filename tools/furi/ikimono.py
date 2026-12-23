import asyncio,sys,os,re,json
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"; PORT=sys.argv[1]
W=[];c=''
for l in open(sys.argv[2] if len(sys.argv)>2 else 'ikimono.txt'):
  l=l.strip()
  if not l: continue
  if ' ' not in l: c=l; continue
  w,r=l.split(' ',1); W.append((c,w,r.split(',')))
hira=lambda s:''.join(chr(ord(x)-96) if 'ァ'<=x<='ヶ' else x for x in s)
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
    pg=await ctx.new_page(); pg.set_default_timeout(0); await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(3000)
    res=await pg.evaluate("""async ws=>{const tk=await loadKuromoji();await predWords();await loadYomi();await loadChimei();const o=[];const J=async w=>{const l=await fixLine(await kataFix(w),tk);return (await lineTokens(l,tk)).map(x=>x.reading||x.surface_form)};
      for(const w of ws){ showTab('read'); q.value=w; await wordBtn.onclick(); const cs=[...document.querySelectorAll('#wordsWrap .word')].filter(d=>d.querySelector('b')&&d.querySelector('b').textContent===w).map(d=>d.querySelector('span').textContent.split('　')[0].split('・'));
        o.push([cs.flat(),await J(w),(await J(w+'を見た'))]);} return o;}""",[x[1] for x in W])
    T={}; out=[]
    for (c,w,a),(f,k,k2) in zip(W,res):
      f=[hira(x) for x in f]; K=hira(''.join(k)); K2=hira(''.join(k2)); t=T.setdefault(c,[0,0,0,0,0]); t[0]+=1
      s=any(x in a for x in f); s1=bool(f) and f[0] in a; r=K in a; r2=any(K2==x+'をみた' for x in a)
      t[1]+=s; t[2]+=s1; t[3]+=r; t[4]+=r2
      if not(s and s1 and r and r2): out.append((c,w,a[0],'探す:'+('○' if s1 else '△' if s else '×')+'・'.join(f[:4]),'写真:'+('○' if r else '×'+K),'文:'+('○' if r2 else '×'+K2[:-3])))
    for c,t in T.items(): print(c,'全',t[0],'探すで出る',t[1],'一番目が正しい',t[2],'写真',t[3],'文の中',t[4])
    
    for x in out: print(' | '.join(x))
    await b.close()
asyncio.run(main())
