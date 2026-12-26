import asyncio,re,sys,os,json
exec(open('t.py').read().split('async def main')[0])
J=json.load(open('sd.json'))
async def main():
  async with async_playwright() as p:
   for v in tuple(sys.argv[1:]):
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2)
    async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(4000)
    await g.evaluate('''()=>{ window.__col=[]; const a=v5Line, b=v5ReadColumn, sn=v5StackN; let cur=null, tag=0; v5StackN=function(c,g,n){ tag=n; return sn.apply(this,arguments); }; v5Line=async function(c,r){ const tg=tag; tag=0; const x=await a.apply(this,arguments); if(cur) cur.push([tg,x.t,+x.p.toFixed(2),+x.pa.toFixed(2)]); return x; }; v5ReadColumn=async function(p){ const st=v5Stack(p); cur=[['nch',st.nch,p.width,p.height,(st.dims||[]).map(d=>d.map(Math.round).join('x')).join(' ')]]; const c=cur; const x=await b.apply(this,arguments); cur=null; c.push(['=>',x.t,x.p]); window.__col.push(c); return x; }; }''')
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam')
    for im,P in J.items():
      await g.evaluate("window.__gapLog=[];window.__fuLog=[];window.__kanaLog=[];FU.msg=''"); await g.set_input_files('#picIn',im)
      for i in range(900):
        await g.wait_for_timeout(200)
        if (await g.evaluate("FU.msg||''")).startswith(('ふりがなを付けま','ふりがなを付ける字が見','字が見')): break
      L=await g.evaluate("window.__fuLog"); W=await g.evaluate("photo.width"); k=1; got=[]
      for ch,x,y in P:
        h=[l for l in L if (l['x0']-9<=x*k<=l['x0']+l['w']+9 and l['y0']+l['a']-9<=y*k<=l['y0']+l['z']+9 if l['v'] else l['y0']-9<=y*k<=l['y0']+l['h']+9 and l['x0']+l['a']-9<=x*k<=l['x0']+l['z']+9)]; got.append((ch,h[0]['t'] if h else '',''.join(r[1] for r in h[0]['rs']) if h else ''))
      print('  GAP',await g.evaluate("window.__kanaLog"))
      for c in await g.evaluate("window.__col.splice(0)"): print('   COL',c)
      Q=await g.evaluate("[photo.width,FU.words.map(w=>[w.t,w.low||0])]")
      print(v,im,Q[0],[(l['t'],[r for r in l['rs'] if r[1] and r[0]!=r[1]],[round(x,2) for x in (l.get('ps') or [])],[l['x0']+l['a'],l['y0'],l['z']-l['a'],l['h']]) for l in sorted(L,key=lambda l:l['y0']) if l['y0']>.7*Q[0]*580/668 and l['y0']<.86*Q[0]*580/668],flush=True)
    await b.close()
asyncio.run(main())
