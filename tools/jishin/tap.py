import asyncio,re,sys,os,json
exec(open('t.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':390,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True)
    async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); await g.goto('http://localhost:8765/pv/index.html'); await g.wait_for_timeout(4000)
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.set_input_files('#picIn','mih.jpg')
    for i in range(300):
      await g.wait_for_timeout(200)
      if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けま'): break
    async def pt(x,y): return await g.evaluate("([x,y])=>{const r=pc.getBoundingClientRect(),s=r.width/1100;return [r.x+x*s,r.y+y*s]}",[x,y])
    for n,(x,y) in {'low':(126,355),'ok':(126,238),'tako':(126,695)}.items():
      await g.touchscreen.tap(*(await pt(x,y))); await g.wait_for_timeout(2500); print(n,(await g.evaluate("camRes.innerText+wordInfo.innerText")).replace('\n',' ')[:170]); await g.screenshot(path=f'tap_{n}.png')
    a=await pt(82,355); z=await pt(170,355); await g.mouse.move(*a); await g.mouse.down()
    for i in range(1,16): await g.mouse.move(a[0]+(z[0]-a[0])*i/15,a[1]); await g.wait_for_timeout(30)
    await g.mouse.up(); await g.wait_for_timeout(3500); print('なぞる',(await g.evaluate("camRes.innerText+wordInfo.innerText")).replace('\n',' ')[:170]); await b.close()
asyncio.run(main())
