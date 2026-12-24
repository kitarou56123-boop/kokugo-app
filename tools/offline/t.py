import asyncio,subprocess,time,shutil,os,sys
from playwright.async_api import async_playwright
EV={k:v for k,v in os.environ.items() if 'proxy' not in k.lower()}; UD='/tmp/udoff'; shutil.rmtree(UD,ignore_errors=True); open('/tmp/miss.log','w').close()
sv=[subprocess.Popen(['python3','/home/claude/kokugo-app/tools/offline/srv.py']),subprocess.Popen(['python3','-m','http.server','8766','-d','/home/claude/kokugo-app'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)]
A=['--no-sandbox','--no-proxy-server','--ignore-certificate-errors','--host-resolver-rules=MAP cdn.jsdelivr.net 127.0.0.1:8443,MAP huggingface.co 127.0.0.1:8443,MAP unpkg.com 127.0.0.1:8443,MAP * ~NOTFOUND , EXCLUDE localhost,EXCLUDE 127.0.0.1']
async def go():
  async with async_playwright() as p:
    c=await p.chromium.launch_persistent_context(UD,args=A,env=EV,ignore_https_errors=True,viewport={'width':360,'height':760},device_scale_factor=2)
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:160])); t=time.time(); await g.goto('http://localhost:8766/index.html')
    for i in range(int(os.environ.get('W','260'))):
      await g.wait_for_timeout(1000)
      if await g.evaluate("localStorage.getItem('gariben-prefetch')")=='13': break
    print('先取り',await g.evaluate("localStorage.getItem('gariben-prefetch')"),round(time.time()-t),'秒',await g.evaluate("(async()=>{const o={};for(const k of await caches.keys())o[k]=(await (await caches.open(k)).keys()).length;const e=await navigator.storage.estimate();return JSON.stringify(o)+' '+Math.round(e.usage/1e6)+'MB 分離'+crossOriginIsolated})()"))
    await c.close()
    for s in sv: s.kill()
    c=await p.chromium.launch_persistent_context(UD,args=A,env=EV,ignore_https_errors=True,viewport={'width':360,'height':760},device_scale_factor=2)
    await c.set_offline(True)
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:160])); bad=set(); g.on('requestfailed',lambda r:bad.add(r.url[:110]))
    await g.goto('http://localhost:8766/index.html'); await g.wait_for_timeout(6000); print('onLine',await g.evaluate("navigator.onLine"))
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()")
    b=await (await g.query_selector('#cv')).bounding_box(); X=lambda x,y:(b['x']+b['width']*x,b['y']+b['height']*y)
    for a,z in(((.2,.35),(.8,.35)),((.5,.12),(.18,.85)),((.5,.36),(.85,.85))):
      await g.mouse.move(*X(*a)); await g.mouse.down(); await g.mouse.move(*X((a[0]+z[0])/2,(a[1]+z[1])/2),steps=6); await g.mouse.move(*X(*z),steps=6); await g.mouse.up()
    await g.wait_for_timeout(6000); print('手書き（大）→',(await g.evaluate("wres.innerText")).replace('\n',' ')[:80])
    async def tx(s): return (await g.evaluate("s=>document.querySelector(s).innerText",s)).replace('\n',' ')
    await g.evaluate("document.getElementById('t-read').click()")
    for w in ['矜持','走る','はなてん','タンパク質']: 
      await g.fill('#q',w); await g.press('#q','Enter'); await g.wait_for_timeout(2500); print('よみ',w,'→',(await tx('#p-read'))[9:140])
    await g.evaluate("document.getElementById('t-cam').click()"); await g.set_input_files('#picIn','/home/claude/enge/shot.png')
    for i in range(160):
      await g.wait_for_timeout(250)
      if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けました'): break
    print('カメラ',await g.evaluate("FU.words.map(w=>w.t).join(' ')"))
    await g.evaluate("void showWordResult('壊死')"); await g.wait_for_timeout(2000); print('意味',(await tx('#wordInfo'))[:120])
    try:
      r=await g.evaluate("(async()=>{const w=await getOcrWorker('jpn_vert');return !!w})()"); print('予備の読み取り',r)
    except Exception as e: print('予備×',str(e)[:200])
    await g.evaluate("document.getElementById('t-eng').click()"); await g.fill('#eq','rehabilitation'); await g.press('#eq','Enter'); await g.wait_for_timeout(1500); print('英語',(await g.evaluate("document.body.innerText")).replace('\n',' ')[-300:][:220])
    await g.evaluate("openSheet('蓮')"); await g.wait_for_timeout(1500); print('ほかの形',await g.evaluate("document.body.innerText.includes('ほかの形')"),'書き順',await g.evaluate("(async()=>{await loadKVG();return !!KVG['蓮']})()"))
    for h in ['#haru','#natsu','#aki','#fuyu']:
      for n in ['','-night']: 
        k={'#haru':'','#natsu':'-natsu','#aki':'-aki','#fuyu':'-fuyu'}[h]; r=await g.evaluate("u=>fetch(u).then(r=>r.ok).catch(()=>false)",'sakura-tree'+k+n+'.webp')
        if not r: print('絵×',h,n)
    await g.evaluate("document.querySelector('a[href^=\"http\"]')&&0"); 
    print('外のページ',await g.evaluate("(()=>{const a=moreLink('犬');document.body.appendChild(a);a.click();return document.getElementById('offMsg')?document.getElementById('offMsg').textContent:'なし'})()")); await g.screenshot(path='/home/claude/wik/off.png')
    for u in ['spec.html','bus-credits.html']: await g.goto('http://localhost:8766/'+u); print(u,(await g.evaluate("document.body.innerText")).replace('\n',' ')[:60])
    print('失敗した通信',sorted(bad)); await c.close()
try: asyncio.run(go())
finally:
  for s in sv: s.kill()
