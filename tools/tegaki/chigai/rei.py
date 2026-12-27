import asyncio,json,re
from playwright.async_api import async_playwright
src=open('test.py').read(); exec(src[src.index('import gzip'):src.index("B=json")])
S=[[[155,360],[240,400],[330,425]],[[245,655],[160,755]],[[530,130],[470,280],[375,435]],[[510,220],[550,290],[600,345]],[[345,540],[450,480],[545,450]],[[395,655],[500,610],[620,570],[670,590],[650,640],[575,675]],[[460,505],[490,690],[520,880]]]
OK=[s for s in S[:6]]+[[[500,612],[510,700],[520,880]]]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); g=await b.new_page(); await g.goto('about:blank')
    await g.add_script_tag(content=open('inkdiff.js').read().replace('const inkDiff','window.inkDiff')+open('forms.js').read().replace('const inkForms','window.inkForms').replace('const REI','window.REI')+';window.KV='+json.dumps({c:K[c] for c in '令冷零鈴齢領嶺怜伶玲羚'}))
    print(await g.evaluate(r'''([S,OK])=>{ const P=d=>{ const e=document.createElementNS('http://www.w3.org/2000/svg','path'); e.setAttribute('d',d); const n=e.getTotalLength(), k=Math.max(6,Math.min(24,Math.round(n/4))), o=[]; for(let i=0;i<=k;i++){ const q=e.getPointAtLength(n*i/k); o.push([q.x,q.y]); } return o; };
      const F=c=>inkForms(c,KV[c].map(P)); const o=[inkDiff(S,F('冷')),inkDiff(OK,F('冷'))]; for(const c in KV){ const f=F(c); o.push(c, ...f.map(x=>JSON.stringify(inkDiff(x,f)))); 
        const X=f[1].map(s=>s.slice()), k=REI[c]+2; X[k]=[[X[k][0][0],X[k][0][1]-10]].concat(X[k]); o.push(JSON.stringify(inkDiff(X,f))); } return o; }''',[S,OK]))
    await b.close()
asyncio.run(main())
