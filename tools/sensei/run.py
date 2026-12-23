# ガリ勉（lineTokens）に文を読ませて tokens を保存：python3 run.py gold.json out.json [index.htmlのあるポート]
import asyncio,sys,json,os
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"; T=[o['t'] for o in json.load(open(sys.argv[1]))]; P=sys.argv[3]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block")
    async def cdn(r):
      u=r.request.url
      if "/npm/" in u:
        pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        if os.path.exists(lp): return await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*"})
      await r.abort()
    await c.route("https://cdn.jsdelivr.net/**",cdn); [await c.route(x,lambda r:r.abort()) for x in ("https://huggingface.co/**","https://unpkg.com/**","https://fonts.googleapis.com/**")]; g=await c.new_page(); g.set_default_timeout(0)
    await g.goto(f"http://localhost:{P}/index.html"); await g.wait_for_timeout(2500); o=[]
    for i in range(0,len(T),200):
      o+=await g.evaluate("""async ws=>{ const tk=await loadKuromoji(); await loadYomi(); try{await loadChimei();}catch(e){}
       const out=[]; for(const w of ws){ let o=[]; try{ o=await lineTokens(w,tk); }catch(e){} out.push(o.map(x=>[x.surface_form,x.reading||x.surface_form])); } return out; }""",T[i:i+200])
    json.dump(o,open(sys.argv[2],'w'),ensure_ascii=False); await b.close()
asyncio.run(main())
