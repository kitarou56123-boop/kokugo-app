# 絵を作り、エンジンの答えと迷い所を集める
import asyncio,json,sys
sys.path.insert(0,'..'); from playwright.async_api import async_playwright
from ev import mk
PORT,src,out,a,b=sys.argv[1:6]; W=json.load(open(src))[int(a)::int(b)]
CF={'m':['Noto Sans CJK JP',22,1.3],'s':['Noto Serif CJK JP',22,1.1],'i':['IPAGothic',18,0.8]}
REG=open('reg.js').read()
JS="""async([ws,[font,fs,bl],sd])=>{ let rs=sd; const rnd=()=>(rs=(rs*1103515245+12345)&0x7fffffff)/0x7fffffff; await loadV5(); const o=[]; for(const w of ws){ const c=document.createElement('canvas'),g0=c.getContext('2d'); g0.font=fs+'px "'+font+'"'; const wd=g0.measureText(w).width; c.width=Math.ceil(wd+fs*.8); c.height=Math.ceil(fs*1.5); const g=c.getContext('2d',{willReadFrequently:true}); g.fillStyle='rgb(232,228,220)'; g.fillRect(0,0,c.width,c.height); g.filter='blur('+bl+'px)'; g.font=fs+'px "'+font+'"'; g.fillStyle='rgb(60,58,58)'; g.textBaseline='middle'; g.setTransform(1,(rnd()-.5)*.012,0,1,0,0); g.fillText(w,fs*(.3+rnd()*.2),fs*(.72+rnd()*.1)); g.setTransform(1,0,0,1,0,0); g.filter='none'; const im=g.getImageData(0,0,c.width,c.height); for(let i=0;i<im.data.length;i+=4){ const z=(rnd()+rnd()-1)*22; for(let k=0;k<3;k++) im.data[i+k]+=z; } g.putImageData(im,0,0);
 window.__reg=null; const x=await v5Line(c); o.push([w,x.t,+x.p.toFixed(3),window.__reg]); } return o; }"""
async def main():
  async with async_playwright() as p:
    br,pg=await mk(p,PORT)
    await pg.evaluate(REG.replace('function v5Reg','window.v5Reg=function')+"\n; window.__m0=v5Mid; v5Mid=async function(s,o,T,C,fr,pr,al){ const r=v5Reg(o,T,C,fr); window.__reg={s,r}; return window.__m0(s,o,T,C,fr,pr,al); }; 0") 
    R={}
    for k,c in CF.items():
      R[k]=[]
      for i in range(0,len(W),50): R[k]+=await pg.evaluate(JS,[W[i:i+50],c,i+7])
      n=lambda s:''.join(s.split()); print(k,sum(n(x[0])==n(x[1]) for x in R[k]),len(W),flush=True); json.dump(R,open(out,'w'),ensure_ascii=False)
    await br.close()
asyncio.run(main())
