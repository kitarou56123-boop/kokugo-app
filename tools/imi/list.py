import asyncio,re,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block"); await c.route(re.compile("^https://"),lambda r:r.abort())
    g=await c.new_page(); await g.goto('http://localhost:8765/index.html'); await g.wait_for_timeout(6000)
    r=await g.evaluate("""async()=>{ try{await loadNari()}catch(e){} return [...DB.values()].map(e=>[e.k,e.st,e.on,e.kun,meaningOf(e.k)?meaningOf(e.k).text:'',(NARI.get?NARI.get(e.k):NARI[e.k])||'',e.fq,(VAR_OLD2NEW.get(e.k)||[]).join('')]) }""")
    json.dump(r,open('/home/claude/imi/db.json','w'),ensure_ascii=False); print(len(r)); await b.close()
asyncio.run(main())
