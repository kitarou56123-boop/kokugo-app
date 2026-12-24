import asyncio,json,sys,re,unicodedata,random
from playwright.async_api import async_playwright
from ev import mk
PORT,src,out,cfgs,a,b=sys.argv[1:7]; W=json.load(open(src))[int(a)::int(b)]
CF={'x':['Noto Sans CJK JP',20,1.0],'y':['Noto Serif CJK JP',22,1.0],'z':['WenQuanYi Zen Hei',26,.5],'a': ['Noto Sans CJK JP', 19, 0.4], 'b': ['Noto Sans CJK JP', 21, 0.6], 'c': ['Noto Sans CJK JP', 23, 0.3], 'd': ['Noto Sans CJK JP', 25, 0.7], 'e': ['Noto Sans CJK JP', 28, 0.4], 'f': ['Noto Sans CJK JP', 31, 0.6], 'g': ['Noto Sans CJK JP', 35, 0.8], 'h': ['Noto Sans CJK JP', 44, 0.5], 'i': ['Noto Serif CJK JP', 26, 0.5], 'j': ['Noto Serif CJK JP', 32, 0.7], 'k': ['Noto Serif CJK JP', 42, 0.5], 'l': ['IPAGothic', 25, 0.5], 'm': ['IPAGothic', 38, 0.6]}
N=lambda s:re.sub(r'\s','',unicodedata.normalize('NFKC',s)).replace('ケ','ヶ').replace('ッ','ツ')
JS="""async([ws,[font,fs,bl]])=>{ await loadV5(); const tk=await loadKuromoji(), o=[]; for(const w of ws){ const c=document.createElement('canvas'),g0=c.getContext('2d'); g0.font=fs+'px "'+font+'"'; const wd=g0.measureText(w).width; c.width=Math.ceil(wd+fs*.7); c.height=Math.ceil(fs*1.5); const g=c.getContext('2d',{willReadFrequently:true}); g.fillStyle='rgb(250,248,244)'; g.fillRect(0,0,c.width,c.height); g.filter='blur('+bl+'px)'; g.font=fs+'px "'+font+'"'; g.fillStyle='rgb(45,45,45)'; g.textBaseline='middle'; g.fillText(w,fs*.35,fs*.77);
 const x=await v5Line(c); let t=x.t; try{ const d=await v5DictFix({text:t,lines:[{t,c:x.p}],conf:x.p}); t=d.text; t=await fixLine(t,tk);}catch(e){} o.push([x.t,t,+x.p.toFixed(3)]); } return o; }"""
async def main():
  async with async_playwright() as p:
    br,pg=await mk(p,PORT); R={}
    for c in cfgs:
      ng=[]; n=0
      for i in range(0,len(W),200):
        B=[x[0] if isinstance(x,list) else x for x in W[i:i+200]]; r=await pg.evaluate(JS,[B,CF[c]]); n+=len(B)
        ng+=[[w]+y for w,y in zip(B,r) if N(y[1])!=N(w)]; print(c,n,n-len(ng),flush=True) if i%2000==0 else 0
      print('■',c,n-len(ng),'/',n,flush=True); R[c]=ng; json.dump(R,open(out,'w'),ensure_ascii=False)
    await br.close()
asyncio.run(main())
