# ページのメモリ（Chromium の描く側のプロセスの RSS）を場面ごとに
import asyncio,re,os,subprocess
from playwright.async_api import async_playwright
s=open('shot2.py').read(); NM="/tmp/ortweb/node_modules/"
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
def rss():
  o=subprocess.run("ps -eo pid,rss,args | grep -- '--type=renderer' | grep -v grep",shell=True,capture_output=True,text=True).stdout.split('\n'); return max([int(x.split()[1])//1024 for x in o if x] or [0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':390,'height':844},device_scale_factor=2)
    async def cdn(r):
      u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
      if os.path.exists(lp): await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"})
      else: await r.abort()
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); await g.goto('http://localhost:8791/index.html'); await g.wait_for_timeout(2500); print('開いてすぐ',rss())
    await g.wait_for_timeout(9000); print('辞書を先読みした後',rss())
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.wait_for_timeout(9000); print('カメラの画面',rss())
    for n in range(3):
      await g.set_input_files('#picIn','good.jpg'); m=0
      for i in range(100):
        await g.wait_for_timeout(300); m=max(m,rss())
        if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けました') and i>15: break
      print('写真',n+1,'一番多い時',m,'終わり',rss()); await g.wait_for_timeout(1500)
    await b.close()
asyncio.run(main())
