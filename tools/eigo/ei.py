import asyncio,re,sys
from playwright.async_api import async_playwright
Q='AFO|義肢装具士|dyspnea|haemorrhage|orthoses|smartphone|valgus|scoliosis|SpO2|MRSA|O脚|嚥下障害|大腿義足|リハビリ|宅配|区役所|ねこ|猫|お菓子|撤去|うれしい|apple|runs|websites|to go|femoral neck fracture|きんでんぎしゅ|きれい|パソコン|あああ'.split('|')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':900},device_scale_factor=2); await c.route(re.compile("^https://"),lambda r:r.abort())
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8765/rel/index.html'); await g.wait_for_timeout(1500); await g.evaluate("document.getElementById('splash')?.remove();showTab('eng')")
    print('読込ms',await g.evaluate("(async()=>{const t=performance.now();await loadEJ();const a=performance.now()-t;await loadMed();const u=performance.now();await loadWaei();return [a|0,(performance.now()-u)|0,IGL.length,WAT.length]})()"))
    for q in Q:
      r=await g.evaluate("""async q=>{eq.value=q;const t=performance.now();await engSearch();const ms=performance.now()-t|0;return [ms,emeta.textContent,[...eres.children].slice(0,9).map(e=>e.className==='section-t'?'【'+e.textContent+'】':e.innerText.replace(/\\s+/g,' ').slice(0,75))]}""",q)
      print(q,r[0],'ms',r[1]); print('   ','\n    '.join(r[2]))
      if q in('AFO','大腿義足','宅配','smartphone'): await g.screenshot(path=f'ei_{Q.index(q)}.png')
    await b.close()
asyncio.run(main())
