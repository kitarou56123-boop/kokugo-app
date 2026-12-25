import asyncio,re,sys,os,json
exec(open('t.py').read().split('async def main')[0])
J=json.load(open('men.json'))
async def main():
  async with async_playwright() as p:
   for v in tuple(sys.argv[1:]):
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':390,'height':844},device_scale_factor=2)
    async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(4000)
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam')
    for im,P in J.items():
      await g.evaluate('window.__edge=[]')
      await g.evaluate("window.__fuLog=[];FU.msg=''"); await g.set_input_files('#picIn',im)
      for i in range(900):
        await g.wait_for_timeout(200)
        if (await g.evaluate("FU.msg||''")).startswith(('ふりがなを付けま','字が見')): break
      L=await g.evaluate("window.__fuLog"); W=await g.evaluate("photo.width"); k=W/1400; got=[]
      for ch,x,y in P:
        h=[l for l in L if (l['x0']-9<=x*k<=l['x0']+l['w']+9 and l['y0']+l['a']-9<=y*k<=l['y0']+l['z']+9 if l['v'] else l['y0']-9<=y*k<=l['y0']+l['h']+9 and l['x0']+l['a']-9<=x*k<=l['x0']+l['z']+9)]; got.append((ch,h[0]['t'] if h else '',''.join(r[1] for r in h[0]['rs']) if h else ''))
      E=sorted(x[1] for x in await g.evaluate('window.__edge')); print('ふち',E[0],E[len(E)//2],E[-3:]); print(v,im,sum(a==t for a,t,_ in got),'/',len(P),' '.join(f'{a}→{t or "無"}({r})' for a,t,r in got if a!=t),flush=True)
      await (await g.query_selector('#photo')).screenshot(path=f'sc_{v}_{im[:2]}.png')
    await b.close()
asyncio.run(main())
