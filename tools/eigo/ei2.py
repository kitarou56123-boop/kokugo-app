import asyncio,re
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block"); await c.route(re.compile("^https://"),lambda r:r.abort())
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8765/rel/index.html'); await g.wait_for_timeout(1500); await g.evaluate("loadEJ().then(()=>0)")
    print(await g.evaluate("""()=>'Orthosis AFO KAFO ROM PET pet PEG DVT dyspnea scoliosis hemiplegia fibrillation gastrocnemius Plantarflexion CPAP apple PRO ABC'.split(' ').map(w=>w+'='+enGloss(w)+'｜'+((enEntry(w)||{}).m||'').slice(-40))"""))
    W=open('/tmp/m.py').read(); miss=re.search(r"miss='([^']*)'",W).group(1).split()
    print('前に無かった94語のうちカメラでも出る',await g.evaluate("w=>w.filter(x=>enEntry(x)).length+'/'+w.length+' 無い:'+w.filter(x=>!enEntry(x))",miss)); await g.evaluate("loadMed().then(()=>0)")
    print('医学の辞書も読んだ後',await g.evaluate("w=>w.filter(x=>enEntry(x)).length+' 無い:'+w.filter(x=>!enEntry(x))",miss))
    import gzip; q=sorted({l.split('\t')[2] for l in gzip.decompress(open('/home/claude/kokugo-app/benkyo-8.bin','rb').read()).decode().split('\n') if l[:2]=='w\t'})
    print('和英',await g.evaluate("async q=>{await loadWaei();const rev=buildRev();const no=q.filter(w=>!IGJA.has(w)&&!MEDJA.has(w)&&!rev.has(toHira(w))&&!waByJa(w).length);return q.length-no.length+'/'+q.length+' '+no.slice(0,15)}",q))
    await b.close()
asyncio.run(main())
