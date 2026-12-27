/* 書いた線（画ごとの点の列）を、書き順データの線と画ごとに見くらべる。返す物：{t:種類, x,y:場所（書いた線の座標）} か null */
const inkDiff=(()=>{
  const len=P=>{ let s=0; for(let i=1;i<P.length;i++) s+=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]); return s; };
  const re=(P,n)=>{ const L=len(P)||1e-6, o=[P[0].slice(0,2)]; let k=1, a=0; for(let i=1;i<n;i++){ const t=L*i/(n-1); while(k<P.length-1&&a+Math.hypot(P[k][0]-P[k-1][0],P[k][1]-P[k-1][1])<t){ a+=Math.hypot(P[k][0]-P[k-1][0],P[k][1]-P[k-1][1]); k++; } if(P.length<2){ o.push(P[0].slice(0,2)); continue; } const d=Math.hypot(P[k][0]-P[k-1][0],P[k][1]-P[k-1][1])||1e-6, u=Math.max(0,Math.min(1,(t-a)/d)); o.push([P[k-1][0]+(P[k][0]-P[k-1][0])*u,P[k-1][1]+(P[k][1]-P[k-1][1])*u]); } return o; };
  const norm=S=>{ let a=1e9,b=1e9,c=-1e9,d=-1e9; for(const s of S) for(const p of s){ a=Math.min(a,p[0]); c=Math.max(c,p[0]); b=Math.min(b,p[1]); d=Math.max(d,p[1]); } let w=c-a,h=d-b; const m=Math.max(w,h)||1; if(w<m*.35) w=m; if(h<m*.35) h=m; const cx=(a+c)/2, cy=(b+d)/2; return {f:p=>[50+(p[0]-cx)/w*100,50+(p[1]-cy)/h*100]}; };
  const N=14, D=(A,B)=>{ let s=0,r=0; for(let i=0;i<A.length;i++){ s+=Math.hypot(A[i][0]-B[i][0],A[i][1]-B[i][1]); r+=Math.hypot(A[i][0]-B[A.length-1-i][0],A[i][1]-B[A.length-1-i][1]); } return Math.min(s,r+A.length*4)/A.length; };
  const hung=C=>{ const n=C.length,m=C[0].length,u=Array(n+1).fill(0),v=Array(m+1).fill(0),p=Array(m+1).fill(0),w=Array(m+1).fill(0); for(let i=1;i<=n;i++){ p[0]=i; let j0=0; const mv=Array(m+1).fill(1e9), us=Array(m+1).fill(false); do{ us[j0]=true; const i0=p[j0]; let dl=1e9,j1=0; for(let j=1;j<=m;j++) if(!us[j]){ const c=C[i0-1][j-1]-u[i0]-v[j]; if(c<mv[j]){ mv[j]=c; w[j]=j0; } if(mv[j]<dl){ dl=mv[j]; j1=j; } } for(let j=0;j<=m;j++) if(us[j]){ u[p[j]]+=dl; v[j]-=dl; } else mv[j]-=dl; j0=j1; }while(p[j0]!==0); do{ const j1=w[j0]; p[j0]=p[j1]; j0=j1; }while(j0); } const o=Array(n).fill(-1); for(let j=1;j<=m;j++) if(p[j]) o[p[j]-1]=j-1; return o; };   // 行（少ない方）→列
  /* 2本の線の交わり：それぞれの線で、交わりの前後の長さの短い方（＝つき出した長さ） */
  const cross=(A,B)=>{ let r=null,la=0; const LA=len(A),LB=len(B); for(let i=1;i<A.length;i++){ const a=A[i-1],b=A[i],da=Math.hypot(b[0]-a[0],b[1]-a[1]); let lb=0; for(let j=1;j<B.length;j++){ const c=B[j-1],d=B[j],db=Math.hypot(d[0]-c[0],d[1]-c[1]), q=(b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0]); if(Math.abs(q)>1e-9){ const t=((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/q, s=((c[0]-a[0])*(b[1]-a[1])-(c[1]-a[1])*(b[0]-a[0]))/q; if(t>=0&&t<=1&&s>=0&&s<=1){ const x=la+t*da,y=lb+s*db, e={a:Math.min(x,LA-x),b:Math.min(y,LB-y),as:x<LA-x?0:1,bs:y<LB-y?0:1,p:[a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])]}; if(!r||Math.min(e.a,e.b)>Math.min(r.a,r.b)) r=e; r.n=(r.n||0)+1; } } lb+=db; } la+=da; } return r; };
  const near=(A,B)=>{ let m=1e9; for(const p of [A[0],A[A.length-1]]) for(const q of B) m=Math.min(m,Math.hypot(p[0]-q[0],p[1]-q[1])); for(const p of [B[0],B[B.length-1]]) for(const q of A) m=Math.min(m,Math.hypot(p[0]-q[0],p[1]-q[1])); return m; };
  function one(U,M){ const nu=norm(U), nm=norm(M), u=U.map(s=>re(s.map(nu.f),N)), m=M.map(s=>re(s.map(nm.f),N)), sw=u.length>m.length, a=sw?m:u, b=sw?u:m, as=hung(a.map(x=>b.map(y=>D(x,y))));
    let cost=0; as.forEach((j,i)=>cost+=D(a[i],b[j])); cost/=a.length; const mp=new Map(); as.forEach((j,i)=>sw?mp.set(j,i):mp.set(i,j));   // 書いた画→お手本の画
    return {U,M,u,m,mp,cost,nu,nm}; }
  /* 3本以上が1か所に集まる所（木の ノ・右はらい など）は、つき出しを見ない */
  const busy=(m,a,b)=>{ let q=null,d=1e9; for(const s of m[a]) for(const t of m[b]){ const e=Math.hypot(s[0]-t[0],s[1]-t[1]); if(e<d){ d=e; q=s; } } return m.some((S,i)=>i!==a&&i!==b&&S.some(p=>Math.hypot(p[0]-q[0],p[1]-q[1])<6)); };
  const inv=(o,p)=>{ const f=o.nu.f, a=f([0,0]), b=f([1,1]); return [(p[0]-a[0])/(b[0]-a[0]),(p[1]-a[1])/(b[1]-a[1])]; };
  function diff(U,MS){ if(!U.length||!MS.length) return null; const o=MS.map(M=>one(U,M)).sort((a,b)=>(a.cost+Math.abs(a.U.length-a.M.length)*8)-(b.cost+Math.abs(b.U.length-b.M.length)*8))[0];
    const n=U.length,k=o.M.length, mid=P=>P[N>>1];
    if(n!==k){   // 画の数がちがう：つなげて書いただけなら よい
      const few=n<k, A=few?o.u:o.m, B=few?U.map(s=>s.map(o.nu.f)):o.M.map(s=>s.map(o.nm.f)), T=few?o.M.map(s=>s.map(o.nm.f)):U.map(s=>s.map(o.nu.f)), x=A.length,y=T.length;
      const J=Array.from({length:x+1},()=>Array(y+1).fill(null)); J[0][0]={c:0};   // A の1画＝T の続いた1〜4画
      for(let i=1;i<=x;i++) for(let j=1;j<=y;j++) for(let q=1;q<=4&&q<=j;q++){ const w=J[i-1][j-q]; if(!w) continue; const G=[].concat(...T.slice(j-q,j)), c=w.c+D(A[i-1],re(G,N))+(q-1)*1.5; if(!J[i][j]||c<J[i][j].c) J[i][j]={c,q}; }
      let j=y, bad=null; for(let i=x;i>0&&!bad;i--){ const w=J[i]&&J[i][j]; if(!w){ bad=[0,0]; break; } if(w.q>1){ const G=T.slice(j-w.q,j), cg=D(A[i-1],re([].concat(...G),N)), cs=Math.min(...G.map(g=>D(A[i-1],re(g,N)))); if(cg>cs*.95) bad=[cg,cs]; } j-=w.q; }   // つなげた形より、1画だけの形に近い＝本当に足りない（多い）
      const used=new Set(few?[...o.mp.values()]:[...o.mp.keys()]), S=few?o.m:o.u, ex=S.map((s,i)=>i).filter(i=>!used.has(i)), big=ex.sort((p,q)=>len(S[q])-len(S[p]))[0], r={t:few?"less":"more",bad};
      if(!bad) return null;
      if(few){ const e=mid(o.m[big]); [r.x,r.y]=inv(o,e); r.s=o.M[big]; } else [r.x,r.y]=inv(o,mid(o.u[big])); r.no=big; return r; }
    const f=P=>re(P,40), u=U.map(s=>f(s.map(o.nu.f))), m=o.M.map(s=>f(s.map(o.nm.f))); let best=null;
    for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ const a=o.mp.get(i), b=o.mp.get(j), X=cross(u[i],u[j]), Y=cross(m[a],m[b]);
      if(D(o.u[i],o.m[a])>30||D(o.u[j],o.m[b])>30) continue;
      if(X&&(!Y||Math.min(Y.a,Y.b)<2)){ if(Math.min(X.a,X.b)>=T1&&Math.min(X.a/len(u[i]),X.b/len(u[j]))>=.14&&near(m[a],m[b])<14&&!busy(m,a,b)){ const v=Math.min(X.a,X.b); if(!best||v>best.v) best={t:"out",v,p:X.p,a,b}; } }
      else if(Y&&Math.min(Y.a,Y.b)>=T2&&(!X||Math.min(X.a,X.b)<1.2)){ const v=Math.min(Y.a,Y.b); let q=null,d=1e9; for(const s of u[i]) for(const t of u[j]){ const e=Math.hypot(s[0]-t[0],s[1]-t[1]); if(e<d){ d=e; q=s; } } if(!best||v>best.v) best={t:"in",v,p:q,a,b}; } }
    if(best) [best.x,best.y]=inv(o,best.p); return best; }
  let T1=9, T2=11; diff.set=(a,b)=>{ T1=a; T2=b; }; diff.one=one; diff.cross=cross; diff.near=near; diff.len=len; diff.re=re; return diff; })();
