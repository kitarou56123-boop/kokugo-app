import asyncio,re,sys,os,json
exec(open('t.py').read().split('async def main')[0])

async def main():
  async with async_playwright() as p:
   for v in tuple(sys.argv[1:]):
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2)
    async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(2500)
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.evaluate("document.getElementById('t-cam').click()")
    cd=await c.new_cdp_session(g); await cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
    import time; await g.evaluate("window._t0=0"); await g.set_input_files('#picIn','sm_m01.jpg'); t0=time.time(); last=None; end=None
    while time.time()-t0<90:
      st=await g.evaluate("[document.body.classList.contains('nap'),FU.words.length,/^ふりがなを付けました/.test(FU.msg||'')]")
      if st[2] and end is None: end=time.time()-t0
      if (st[0],st[2])!=last: print(v,round(time.time()-t0,1),'秒 居眠り',st[0],'付いた言葉',st[1],'付け終わり',st[2],flush=True); last=(st[0],st[2])
      if st[0] and st[2]: break
      await g.wait_for_timeout(150)
    await b.close()
asyncio.run(main())
