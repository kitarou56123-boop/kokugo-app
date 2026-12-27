import asyncio,json,sys
from playwright.async_api import async_playwright
JS=r'''async(CH)=>{
 const P=d=>{ const e=document.createElementNS('http://www.w3.org/2000/svg','path'); e.setAttribute('d',d); const n=e.getTotalLength(), k=Math.max(6,Math.min(24,Math.round(n/4))), o=[]; for(let i=0;i<=k;i++){ const q=e.getPointAtLength(n*i/k); o.push([q.x,q.y]); } return o; };
 let sd=7; const R=()=>{ sd=(sd*1103515245+12345)&0x7fffffff; return sd/0x7fffffff*2-1; };
 const hand=(M,z)=>{ const w=[R(),R(),R(),R(),R()*3,R()*3].map((v,i)=>i<4?v*5*z:v); return M.map(s=>{ const cx=s.reduce((a,p)=>a+p[0],0)/s.length, cy=s.reduce((a,p)=>a+p[1],0)/s.length, dx=R()*2.4*z,dy=R()*2.4*z,k=1+R()*.09*z,t=R()*.09*z; return s.map(p=>{ let x=(p[0]-cx)*k,y=(p[1]-cy)*k; [x,y]=[x*Math.cos(t)-y*Math.sin(t)+cx+dx,x*Math.sin(t)+y*Math.cos(t)+cy+dy]; return [x+w[0]*Math.sin(y/30+w[4])+w[1]*Math.sin(x/40),y+w[2]*Math.sin(x/30+w[5])+w[3]*Math.sin(y/40)]; }); }); };
 const ext=(s,end,d)=>{ const q=s.map(p=>p.slice()); const a=end?q[q.length-1]:q[0], b=end?q[q.length-3]:q[2], l=Math.hypot(a[0]-b[0],a[1]-b[1])||1, p=[a[0]+(a[0]-b[0])/l*d,a[1]+(a[1]-b[1])/l*d]; end?q.push(p):q.unshift(p); return q; };
 const out={fp:{},bad:{},ex:{}}; const D=inkDiff;
 for(const z of [0,1,1.6]){ let n=0,f={out:0,in:0,less:0,more:0},ex=[]; for(const c of CH){ const d=KV[c]; if(!d) continue; const M=d.map(P); n++; const r=D(hand(M,z),[M]); if(r){ f[r.t]++; ex.push(c+r.t[0]); } } out.fp[z]=[n,f]; out.ex[z]=ex.slice(0,60).join(' '); }
 // わざと間違える
 const E={out:[0,0],in:[0,0],less:[0,0],more:[0,0],join:[0,0]}, miss={out:[],in:[],less:[]};
 for(const c of CH){ const d=KV[c]; if(!d||d.length<4) continue; const M=d.map(P), H=hand(M,1);
  const T=[]; for(let i=0;i<M.length;i++) for(let j=0;j<M.length;j++) if(i!==j&&D.len(M[i])>25&&D.len(M[j])>25){ const X=D.cross(M[i],M[j]); for(const e of [0,1]){ const p=e?M[i][M[i].length-1]:M[i][0], q=D.re(M[j],40).map((s,k)=>[Math.hypot(s[0]-p[0],s[1]-p[1]),k]).sort((a,b)=>a[0]-b[0])[0]; if((!X||X.a<1)&&q[0]<4&&q[1]>8&&q[1]<31) T.push([i,e]); } }
  if(T.length){ const [i,e]=T[Math.floor((R()+1)/2*.999*T.length)], K=H.map(s=>s); K[i]=ext(H[i],e,18); const r=D(K,[M]); E.out[0]++; if(r) E.out[1]++; else miss.out.push(c); }
  { const i=Math.floor((R()+1)/2*.999*M.length), K=H.filter((s,k)=>k!==i), r=D(K,[M]); E.less[0]++; if(r) E.less[1]++; else miss.less.push(c+(i+1)); }
  { const K=H.concat([[[30+R()*20,40+R()*30],[70+R()*15,45+R()*30]]]), r=D(K,[M]); E.more[0]++; if(r) E.more[1]++; }
  { const i=Math.floor((R()+1)/2*.999*(M.length-1)), K=H.map(s=>s); K.splice(i,2,H[i].concat(H[i+1])); const r=D(K,[M]); E.join[0]++; if(r) E.join[1]++; }
 }
 out.bad=E; out.miss={out:miss.out.slice(0,40).join(''),less:miss.less.slice(0,40).join(' ')};
 return out; }'''
import gzip
K={}
for l in gzip.open('/home/claude/kokugo-app/kvg-2.bin','rt'):
    a=l.rstrip('\n').split('\t')
    if len(a)>1: K[a[0]]=a[1].split('|')
B=json.load(open('/home/claude/benkyo/bank3.json'));q=set()
for b in B:
    i=b[5]
    if i and b[0]!='g':
        for p in (i.split(',') if ',' in i or b[0]=='p' else i): q.add(b[2][int(p)])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); g=await b.new_page(); await g.goto('about:blank')
    await g.add_script_tag(content=open('inkdiff.js').read().replace('const inkDiff','window.inkDiff')+';window.KV='+json.dumps({c:K[c] for c in q if c in K})+(f';inkDiff.set({sys.argv[1]},{sys.argv[2]})' if len(sys.argv)>2 else ''))
    r=await g.evaluate(JS,sorted(q)); 
    for k,v in r.items(): print(k,v)
    await b.close()
asyncio.run(main())
