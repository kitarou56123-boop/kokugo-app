# はっきり写った写真・ぼけた写真で、なぞった時の1行が出る割合
src=open('tap.py').read(); a=src.index("    async def pt("); b=src.index("await b.close()")
src=src.replace("'mih.jpg'","IMG").replace("async def main():\n","async def main():\n for IMG in ['big.jpg','_blr/'+sorted(x for x in os.listdir('_blr') if x.startswith('s1'))[0],'m4.jpg']:\n",1)
a=src.index("    async def pt("); b=src.index("await b.close()")
src=src[:a]+'''    r=await g.evaluate("""async()=>{ const W=FU.words.filter(w=>!w.ki).slice(0,24), o=[]; for(const w of W){ const v=w.h>w.w*1.3, pa=[]; for(let i=0;i<=14;i++){ const a=(v?w.y:w.x)+(v?w.h:w.w)*(.1+.8*i/14); pa.push(v?[w.x+w.w/2,a]:[a,w.y+w.h/2]); } await traceRead(pa); for(let k=0;k<60;k++){ await new Promise(r=>setTimeout(r,60)); if(camRes.querySelector('.furi')) break; } await new Promise(r=>setTimeout(r,250)); o.push([w.t,!!w.low,(camRes.querySelector('.furi')||{}).textContent||'',!!camRes.querySelector('.lowrd')]); } return o; }"""); print(IMG,len(r),'なぞって印',sum(x[3] for x in r),[(x[0],x[2]) for x in r if x[3]][:9],'タップなら印',[x[0] for x in r if x[1]])
    '''+src[b:]
exec(src)
