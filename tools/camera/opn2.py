# 写真を選んでから、最初のふりがな・付け終わりまでの時間と、止まり。python3 opn2.py 版 遅さ 回数
import asyncio,re,sys,os,json
exec(open('t.py').read().split('async def main')[0])
R=int(sys.argv[2]); IMG=os.environ.get('IMG','big.jpg')
async def main():
  async with async_playwright() as p:
   for _ in range(int(sys.argv[3])):
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
    async def cdn(r):
        u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    (await c.add_init_script("Object.defineProperty(navigator,'deviceMemory',{get:()=>4})") if os.environ.get('M4') else 0); g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:150]) if 'fetch' not in str(e) else 0); await g.goto(f'http://localhost:8765/{sys.argv[1]}/index.html'); await g.wait_for_timeout(3000)
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.wait_for_timeout(int(os.environ.get('PRE','6000')))
    cd=await c.new_cdp_session(g); await cd.send('Emulation.setCPUThrottlingRate',{'rate':R})
    await g.evaluate("""()=>{ window.__fr=[]; let l=0; const f=t=>{ const T=window.__t0; if(l&&T) window.__fr.push([l-T,t-l]); l=t; const m=window.__M;
       if(T){ const s=(k,v)=>{ if(v&&!m[k]) m[k]=Math.round(performance.now()-T); }; s('英和',EJ); s('読み',YOMI); s('索引',GLIX); s('地名',CHIMEI); s('ふりがな1',FU.words.length); s('全部',/^ふりがなを付けました/.test(FU.msg||'')); } requestAnimationFrame(f); };
      window.__M={}; requestAnimationFrame(f); picIn.addEventListener('change',()=>{ window.__t0=performance.now(); window.__fr=[]; window.__M={}; },true); }""")
    await g.set_input_files('#picIn',IMG)
    for i in range(600):
      await g.wait_for_timeout(300)
      if (await g.evaluate("window.__M['全部']")): break
    fr=await g.evaluate("window.__fr"); a=[x[1] for x in fr if 0<=x[0]<8000]
    print(sys.argv[1],await g.evaluate("window.__M"),'8秒まで：最長',round(max(a)),' 200超',sum(x>200 for x in a),'合計(100超の分)',round(sum(x-100 for x in a if x>100)),'| 後 最長',round(max([x[1] for x in fr if x[0]>=8000] or [0])),flush=True)
    if os.environ.get('OUT'): json.dump(await g.evaluate("FU.words.map(w=>[w.t,Math.round(w.x),Math.round(w.y)])"),open(os.environ['OUT'],'w'),ensure_ascii=False)
    await b.close()
asyncio.run(main())
