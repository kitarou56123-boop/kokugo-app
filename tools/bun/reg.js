/* 迷っている所（region）ごとに、読み方の候補を確からしさ付きで出す */
function v5Reg(o,T,C,fr){ const mx=new Float32Array(T), mi=new Int32Array(T); for(let t=0;t<T;t++){ let bi=0,bv=-1; for(let k=0,b=t*C;k<C;k++){ const v=o[b+k]; if(v>bv){ bv=v; bi=k; } } mx[t]=bv; mi[t]=bi; }
  const un=t=>mx[t]<(mi[t]?0.97:0.99), R=[]; let t=0;
  while(t<T){ if(!un(t)){ t++; continue; } let a=t, b=t; for(let u=t+1;u<T&&u<=b+2;u++) if(un(u)) b=u; t=b+1;
    let n=0; while(a>0&&!(mi[a]===0&&!un(a))&&n<8){ a--; n++; } n=0; while(b<T-1&&!(mi[b]===0&&!un(b))&&n<8){ b++; n++; }
    const p=R[R.length-1]; if(p&&a<=p[1]) p[1]=Math.max(p[1],b); else R.push([a,b]); if(b>=t) t=b+1; }
  const out=[]; for(const [a,b] of R){ if(b-a>70) continue; if((a>0&&mi[a]!==0)||(b<T-1&&mi[b]!==0)) continue;
    let B=new Map([["",[1,0,""]]]);   // 字のつながり → [空きで終わる, 字で終わる]
    for(let t=a;t<=b;t++){ const top=[]; const bl=o[t*C]; for(let k=1;k<C;k++){ const v=o[t*C+k]; if(v>0.0008&&(top.length<10||v>top[top.length-1][1])){ top.push([k,v]); top.sort((x,y)=>y[1]-x[1]); if(top.length>10) top.pop(); } }
      const N=new Map(), g=k=>{ let e=N.get(k); if(!e) N.set(k,e=[0,0]); return e; };
      for(const [s,[pb,pn]] of B){ const e=g(s); e[0]+=(pb+pn)*bl; const L=s?s.split(",").pop():""; for(const [k,v] of top){ if(String(k)===L){ e[1]+=pn*v; g(s+","+k)[1]+=pb*v; } else g(s?s+","+k:""+","+k)[1]+=(pb+pn)*v; } }
      B=new Map([...N].sort((x,y)=>y[1][0]+y[1][1]-x[1][0]-x[1][1]).slice(0,30)); }
    const al=[...B].map(([s,e])=>[s.split(",").filter(Boolean).map(k=>v5Dict[+k]||"").join(""),Math.log(e[0]+e[1]+1e-30)]).sort((x,y)=>y[1]-x[1]).slice(0,14).filter((x,i,A)=>x[1]>A[0][1]-8);
    if(al.length<2) continue; let i=0; while(i<fr.length&&fr[i][0]<a) i++; let j=i; while(j<fr.length&&fr[j][0]<=b) j++; out.push({i,n:j-i,a,b,al}); }
  return out; }
