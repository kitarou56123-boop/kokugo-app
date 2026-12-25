/* cs＝字の並び、R＝迷い所[{i,n,al:[[字,確からしさ(log)]]}]。文の自然さ（cost）＋λ×確からしさ がいちばん小さくなる組み合わせへ、1か所ずつ替えていく */
function ctxBest(cost,s,R,P,okAlt,rare){ const cs=[...s], cur=R.map(r=>cs.slice(r.i,r.i+r.n).join("")), org=cur.slice();
  const lp=(r,c)=>{ const x=r.al.find(y=>y[0]===c); return x?x[1]:-9; };
  const build=C=>{ let o="", p=0; R.forEach((r,j)=>{ o+=cs.slice(p,r.i).join("")+C[j]; p=r.i+r.n; }); return o+cs.slice(p).join(""); };
  const memo=new Map(), K=t=>{ let v=memo.get(t); if(v===undefined) memo.set(t,v=cost(t)); return v; };
  const L=x=>[...x].length;
  const pen=C=>{ let z=0; for(let j=0;j<R.length;j++){ const o=org[j], c=C[j], q=lp(R[j],c); z-=P.l*q; if(c!==o){ z+=P.m; const d=L(o)-L(c); if(d>0){ const p0=R[j].i, dup=d===1&&(cs[p0-1]===o||cs[p0+R[j].n]===o||/^(.)\1/u.test(o)); if(!dup) z+=P.d*d; } else if(d<0) z-=P.b*d; if(P.r&&rare(o)&&!rare(c)) z-=P.r*q; } } return z; };
  let e=K(build(cur))+pen(cur);
  for(let it=0;it<10;it++){ let b=null; for(let j=0;j<R.length;j++) for(const [c,q] of R[j].al){ if(c===cur[j]||q<R[j].al[0][1]-P.c||!okAlt(cur,j,c,R,cs,org)) continue; const D=cur.slice(); D[j]=c; const t=build(D); if(!t) continue; const v=K(t)+pen(D); if(v<e-1&&(!b||v<b[0])) b=[v,D]; }
    if(!b) break; e=b[0]; cur.splice(0,cur.length,...b[1]); }
  return build(cur); }
if(typeof module!=="undefined") module.exports={ctxBest};
