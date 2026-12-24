import asyncio,re,json,sqlite3
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block"); await c.route(re.compile("^https://"),lambda r:r.abort())
    g=await c.new_page(); await g.goto('http://localhost:8765/index.html'); await g.wait_for_timeout(4000)
    r=await g.evaluate("async()=>{ await loadYomi(); await loadMed(); await loadChimei(); const o={}; for(const [k,v] of YOMI) o[k]=YOMITAG.get(k)||''; for(const k of MEDJA.keys()) if(!(k in o)) o[k]='m'; for(const x of EXTRA_WORDS) o[x[0]]='x'; return o }")
    json.dump(r,open('app.json','w'),ensure_ascii=False); import collections; print(len(r),collections.Counter(r.values())); await b.close()
asyncio.run(main())
