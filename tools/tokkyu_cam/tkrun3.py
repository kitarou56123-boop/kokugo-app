# ふりがなの試験：画像を1枚ずつガリ勉に読ませ、付けたふりがな（__fuLog）を res_<名前>.json に保存
# 使い方：python3 run.py <問題のフォルダ> <名前>   （http://localhost:8765/index.html でガリ勉を出しておく）
import asyncio,sys,json,os,time
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"
D="/tmp/tk"; NAME=sys.argv[1]+"_z"; V=sys.argv[1]; S=0; L=sys.argv[2].split(","); ONLY=None
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
async def main():
    A=json.load(open(os.path.join(D,'ans.json'))); A['imgs']=[x for x in A['imgs'] if x['img'][:3] in L]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--no-sandbox"])
        ctx=await b.new_context(service_workers="block",viewport={'width':390,'height':844},device_scale_factor=2)
        async def cdn(route):
            u=route.request.url; fn=u.split('/')[-1].split('?')[0]
            if "/npm/" in u:
                rest=u.split("/npm/")[1]; pkg,path=rest.split("/",1); name=pkg.rsplit("@",1)[0]
                lp=NM+name+"/"+path.split("?")[0]
                if os.path.exists(lp): return await route.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(fn),"Cross-Origin-Resource-Policy":"cross-origin"})
            await route.abort()
        await ctx.route("https://cdn.jsdelivr.net/**",cdn)
        await ctx.route("https://unpkg.com/**",lambda r:r.abort())
        await ctx.route("https://huggingface.co/PaddlePaddle/**", lambda r: r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"), headers={"Access-Control-Allow-Origin":"*"}))
        for pat in ["https://huggingface.co/LT8/**","https://fonts.googleapis.com/**","https://*.wikipedia.org/**","https://*.wiktionary.org/**"]:
            await ctx.route(pat, lambda r: r.abort())
        pg=await ctx.new_page(); pg.set_default_timeout(0)
        pg.on('pageerror',lambda e: print("ERR",str(e)[:200]))
        await pg.goto("http://localhost:8765/"+V+"/index.html",wait_until="domcontentloaded"); await pg.wait_for_timeout(3500)
        await pg.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()")
        await pg.click("#t-cam"); await pg.wait_for_timeout(500)
        out={}
        for im in A['imgs']:
            if ONLY and ONLY not in im['img']: continue
            t0=time.time()
            await pg.evaluate("window.__fuLog=[]; FU.msg=null;")
            await pg.set_input_files("#picIn",os.path.join(D,'img',im['img']))
            for i in range(600):
                await pg.wait_for_timeout(250)
                m=await pg.evaluate("FU.msg||''")
                if m.startswith('ふりがなを付けました') or 'ふりがなを付ける字が見つかりません' in m: break
            await pg.wait_for_timeout(200)
            out[im['img']]={'log':await pg.evaluate("window.__fuLog"),'W':await pg.evaluate("photo.width")}
            A.setdefault('n',0); json.dump(out,open(os.path.join(D,f'res_{NAME}.json'),'w'),ensure_ascii=False); print(im['img'],len(out[im['img']]['log']),round(time.time()-t0,1),flush=True)
            # 写真の中の字を読む部品が止まらないように、時々ページを開き直す
        json.dump(out,open(os.path.join(D,f'res_{NAME}.json'),'w'),ensure_ascii=False)
        await b.close()
asyncio.run(main())
