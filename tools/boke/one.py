# ぼけた1字の試験：エンジンの答えと上位の候補を集める。python3 one.py ポート 出力 [個数]
import asyncio,json,sys,random
from playwright.async_api import async_playwright
from ev import mk
JS="""async([ws,[font,fs,bl],seed])=>{ await loadV5(); let r=seed; const rnd=()=>{ r=(r*1103515245+12345)&0x7fffffff; return r/0x7fffffff; }; const o=[]; if(!window.__f) window.__f={}; if(!__f[font]){ await document.fonts.load('40px "'+font+'"','鮎'); __f[font]=1; }
 for(const w of ws){ const c=document.createElement('canvas'); const S=fs*1.6|0; c.width=c.height=S; const g=c.getContext('2d',{willReadFrequently:true}); g.fillStyle='rgb(236,232,222)'; g.fillRect(0,0,S,S); g.filter='blur('+(bl*fs)+'px)'; g.font=fs+'px "'+font+'"'; g.fillStyle='rgb(52,48,46)'; g.textBaseline='middle'; g.textAlign='center'; g.fillText(w,S/2+rnd()-.5,S/2+rnd()-.5); g.filter='none'; const im=g.getImageData(0,0,S,S),d=im.data; for(let i=0;i<d.length;i+=4){ const z=(rnd()+rnd()+rnd()-1.5)*14; d[i]+=z; d[i+1]+=z; d[i+2]+=z; } g.putImageData(im,0,0);
  const x=await v5Line(c); const k=(x.t||'').replace(/\\s+/g,''); const A=V5ALT.get(k); o.push([w,k,+x.p.toFixed(3),A&&A.length===1?A[0].map(y=>[y[0],+y[1].toFixed(5)]):null, window.__one?await window.__one(c,x):null]); } return o; }"""
CF=[(f,s,b) for f in ['Shippori Mincho','BIZ UDPGothic','Zen Old Mincho','Rounded Mplus 1c','Klee One','Yuji Syuku'] for s,b in [(40,.045),(40,.065),(24,.06),(56,.08)]]
async def main():
  async with async_playwright() as p:
    br,pg=await mk(p,sys.argv[1]); N=int(sys.argv[3]) if len(sys.argv)>3 else 700
    W=json.load(open('one_w.json')) if len(sys.argv)>4 else None
    if not W:
      A=await pg.evaluate("(()=>{ const D=new Set(v5Dict||[]), f=[...new Set([...FX.map(x=>x.k),...FISH.map(x=>x.k)].filter(x=>[...x].length===1))], k=[...ONEKUN.keys()], j=[...DB].filter(([c,e])=>e.gr&&e.gr<=8).map(x=>x[0]); return {f,k,j}; })()")
      random.seed(5); print({k:len(v) for k,v in A.items()}); W=list(dict.fromkeys(A['f']+random.sample(A['k'],min(len(A['k']),300))+random.sample(A['j'],400)))
      json.dump(W,open('one_w.json','w'),ensure_ascii=False)
    W=W[:N]; R={}
    for c in CF:
      o=[]
      for i in range(0,len(W),100): o+=await pg.evaluate(JS,[W[i:i+100],c,i+7])
      ok=sum(a[0]==a[1] for a in o); intop=sum(a[0]!=a[1] and bool(a[3]) and any(y[0]==a[0] for y in a[3]) for a in o); R[str(c)]=o
      print(c,'正解',ok,'/',len(o),'候補にある',intop,flush=True)
    json.dump(R,open(sys.argv[2],'w'),ensure_ascii=False); await br.close()
if __name__=='__main__': asyncio.run(main())
