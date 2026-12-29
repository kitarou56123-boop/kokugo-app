import asyncio,re,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':700},device_scale_factor=2); await c.route(re.compile("^https://"),lambda r:r.abort())
    g=await c.new_page(); await g.goto('http://localhost:8765/rel/index.html'); await g.wait_for_timeout(1500); await g.add_style_tag(content='.stq{font-family:"Noto Serif CJK JP"!important}'); await g.evaluate("document.getElementById('splash')?.remove();showTab('study')")
    Q=await g.evaluate("async()=>{const B=await _gbSt.load().then(()=>fetch('benkyo-12.bin')).then(r=>new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).text());window.CQ=B.split('\\n').filter(l=>l[0]==='c'&&l[1]==='\\t').map(l=>{const a=l.split('\\t');return {k:'c',K:'c',L:10,w:a[2],r:a[3],a:a[4],i:'',d:a[6],m:a[7],v:'',p:0}});return CQ.map(q=>[q.w,q.r,q.a])}")
    A=[]
    for i,q in enumerate(Q):
      await g.evaluate("i=>{_gbSt.ST.lv='x';_gbSt.ST.kd='w';return _gbSt.start([Object.assign({},CQ[i])]).then(()=>{document.activeElement?.blur()})}",i); await g.wait_for_timeout(30)
      f=f'{i:03d}.png'; await g.screenshot(path='/tmp/tk/img/'+f); A.append({'img':f,'q':q})
    json.dump({'imgs':A},open('/tmp/tk/ans.json','w'),ensure_ascii=False); print(len(A)); await b.close()
asyncio.run(main())
