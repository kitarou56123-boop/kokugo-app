import asyncio,sys,os
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"
D=open(sys.argv[2] if len(sys.argv)>2 else 'kusuri.txt').read().split(); T=['{}','{}錠','{}錠5mg','{}注射','{}散','{}を内服','内{}']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); ctx=await b.new_context(service_workers="block")
    async def cdn(r):
      pkg,path=r.request.url.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
      if os.path.exists(lp): return await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*"})
      await r.abort()
    await ctx.route("https://cdn.jsdelivr.net/**",cdn)
    for q in ["https://huggingface.co/**","https://unpkg.com/**","https://fonts.googleapis.com/**"]: await ctx.route(q,lambda r:r.abort())
    pg=await ctx.new_page(); pg.set_default_timeout(0); await pg.goto(f"http://localhost:{sys.argv[1]}/index.html"); await pg.wait_for_timeout(3000)
    r=await pg.evaluate("""async a=>{const [ws,T]=a;const tk=await loadKuromoji();await loadYomi();await loadChimei();const o=[];for(const w of ws)for(const t of T){const x=t.replace('{}',w),k=await kataFix(x),l=await fixLine(k,tk);if(l!==x)o.push([x,k,l]);}return o;}""",[D,T])
    print(len(D)*len(T),'書き換え',len(r)); [print(*x) for x in r]
    X="内シャント 高カリウム血症 低カリウム血症 高ナトリウム血症 右シャント音 前ショック 後ショック 仙骨ポケット 糖尿病ケト アシドーシス 脳シャント術 気管カニューレ 胃チューブ 膀胱カテーテル 尿道バルーン 創部ドレーン 背部クッション 末梢ルート 中心静脈ポート 下肢ギプス 上肢ギプス 頸部カラー 腰椎コルセット 膝サポーター 体幹ベルト 肩リング 足趾セパレーター 股継手ロック 大腿カフ 内ソケット 外ソケット 膝ロック 踵パッド 足底プレート 血中アンモニア 尿ケトン体 総コレステロール 中性脂肪 空腹時インスリン 骨セメント 人工骨頭カップ 全身スキャン 頭部コンピュータ断層撮影".split()
    r=await pg.evaluate("""async ws=>{const tk=await loadKuromoji();const o=[];for(const w of ws){const k=await kataFix(w),l=await fixLine(k,tk);if(l!==w)o.push([w,k,l]);}return o;}""",X); print('混ざった言葉',len(X),'書き換え',r)
    await b.close()
asyncio.run(main())
