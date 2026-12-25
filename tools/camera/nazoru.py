import asyncio,re,sys,os,json,glob,random
exec(open('t.py').read().split('async def main')[0])
async def main():
  v=sys.argv[1]; random.seed(9); P=sorted(glob.glob('_furi/*_*.jpg')); P=random.sample(P,10)+['big.jpg','u2.png','k0.png','r1.png']; out={}
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"])
    for im in P:
      c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2)
      async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
      await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
      await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
      g=await c.new_page(); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(1500)
      await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.set_input_files('#picIn',im)
      for i in range(300):
        await g.wait_for_timeout(200)
        if (await g.evaluate("FU.msg||''")).startswith(('ふりがなを付けま','字が見')): break
      out[im]=await g.evaluate("""async()=>{ const W=FU.words.filter(w=>[...w.t].length>=2).sort((a,b)=>Math.round(a.y/20)-Math.round(b.y/20)||a.x-b.x).slice(0,10), o=[]; zoomCenter(2); for(const w of W){ const v=w.h>w.w*1.3, L=v?w.h:w.w, pa=[]; for(let i=0;i<=14;i++){ const a=(v?w.y:w.x)+L*(0.08+0.84*i/14); pa.push(v?[w.x+w.w/2,a]:[a,w.y+w.h/2]); } let b=null; try{ b=await traceBox(pa); }catch(e){ b='E'+e; } let t=''; if(b&&b.w){ const r=await selCompute(b); t=r&&r.text||''; } o.push([w.t,t.replace(/\\s+/g,''),b&&b.w?[b.x,b.y,b.w,b.h].map(Math.round):b]); } return o; }"""); await c.close()
    await b.close()
  json.dump(out,open(f'trc_{v}.json','w'),ensure_ascii=False)
asyncio.run(main())
