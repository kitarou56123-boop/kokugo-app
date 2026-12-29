import asyncio,sys,re,os,json
exec(open('/home/claude/waku/noma.py').read().split('async def main')[0])
D=json.load(open('/tmp/no3.json')); N=int(sys.argv[2]); SEED=int(sys.argv[3]); OUT=sys.argv[4]
JS="""async([D,N,SEED])=>{ let s0=SEED; const rnd=()=>{ s0=(s0*1664525+1013904223)>>>0; return s0/4294967296; }, G=()=>(rnd()+rnd()+rnd()-1.5)*1.15; const out=[];
 for(const ch in D){ const L=D[ch].map(s=>{ const p=document.createElementNS('http://www.w3.org/2000/svg','path'); p.setAttribute('d',s); const n=p.getTotalLength(),P=[]; for(let i=0;i<=16;i++){ const q=p.getPointAtLength(n*i/16); P.push([q.x,q.y]); } return P; });
  const n='々〆〃'.includes(ch)?N*6:N;
  for(let t=0;t<n;t++){ const a=G()*.12, sk=G()*.15, sx=.75+rnd()*.45, sy=.75+rnd()*.35, K=.25+rnd()*.9;
   const S=L.map((P,si)=>{ let dx=G()*4*K,dy=G()*4*K,r=G()*.13*K,z=1+G()*.14*K, c=P[8], b=G()*3*K, e0=G()*3*K, e1=G()*3*K; if(ch==='々'&&si===2){ z*=.55+rnd()*.6; dx+=(rnd()-.35)*10*K; dy+=(rnd()-.5)*8*K; } if(ch==='々'&&si===1&&rnd()<.3) z*=.9;
     return P.map((q,i)=>{ let u=i/16, x=(q[0]-c[0])*z,y=(q[1]-c[1])*z, X=x*Math.cos(r)-y*Math.sin(r)+c[0]+dx+Math.sin(u*3.14)*b+e0*(1-u), Y=x*Math.sin(r)+y*Math.cos(r)+c[1]+dy+e1*u; X-=54;Y-=54; X=X*sx+Y*sk; Y=Y*sy+X*a; return [Math.min(.99,Math.max(.01,.5+X/120)),Math.min(.99,Math.max(.01,.5+Y/120))]; }); });
   strokes=S; const R=await runModel(await makeHandTensor()); const pr=handSoftmax(Array.from(R.logits.data)); const rk=rankCands(pr).map(x=>x.char).join('');
   const o=pr.map((v,i)=>[v,i]).sort((x,y)=>y[0]-x[0]).slice(0,24); out.push([ch,rk,o.map(x=>x[1]),o.map(x=>+x[0].toFixed(5)),S.map(q=>q.map(p=>p.map(v=>+v.toFixed(3))))]); } } strokes=[]; return [out,handLabels.map(x=>x&&x.char)]; }"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2)
    async def cdn(r):
      u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
      await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/LT8/**",lambda r:r.fulfill(path="/home/claude/hand/"+r.request.url.split('/')[-1],headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:100])); await g.goto(f'http://localhost:8765/{V}/index.html'); await g.wait_for_timeout(3000)
    await g.evaluate("(async()=>{ await loadHandModel(); await loadRareX(); })()")
    o,lab=await g.evaluate(JS,[D,N,SEED]); json.dump([o,lab],open(OUT,'w'),ensure_ascii=False)
    from collections import Counter,defaultdict; z=defaultdict(Counter); r1=Counter(); n=Counter(); r8=Counter()
    for x in o: z[x[0]][x[1][0]]+=1; r1[x[0]]+=x[1][0]==x[0]; r8[x[0]]+=x[0] in x[1]; n[x[0]]+=1
    nm=Counter(x[0] for x in o if x[1][0]=='々'); 
    for k in n: print(k,f'1番{r1[k]} 8つ{r8[k]} /{n[k]}',z[k].most_common(6),'々が1番',nm[k])
    await b.close()
asyncio.run(main())
