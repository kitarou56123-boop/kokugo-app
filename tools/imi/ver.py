import asyncio,re,json
from playwright.async_api import async_playwright
W=json.load(open('W.json')); K='一-龠々㐀-䶿'
ex=[]
for c,m in W.items():
    for g in re.findall('（([^）]*)）|「([^」]*)」',m):
        for p in g:
            for t in re.split('[・＝→、]',p):
                t=t.strip()
                if re.fullmatch('['+K+']{2,}',t): ex.append((c,t))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block"); await c.route(re.compile("^https://"),lambda r:r.abort())
    g=await c.new_page(); await g.goto('http://localhost:8765/index.html'); await g.wait_for_timeout(3000)
    r=await g.evaluate("async L=>{ await loadYomi(); try{await loadMed()}catch(e){} try{await loadChimei()}catch(e){} return L.map(t=>YOMI.has?(YOMI.has(t)||EXTRA_WORDS.some(x=>x[0]===t)||(CHIMEI&&CHIMEI.has(t))||[...(KOT||[]),...(YOJI||[])].some(x=>x.t===t)):1) }",[t for _,t in ex]); await b.close()
    return r
r=asyncio.run(main()); print(len(ex),sum(map(bool,r))); print(' '.join(c+':'+t for (c,t),o in zip(ex,r) if not o))
print('字なし',[(c,t) for c,t in ex if c not in t][:80])
