const k=require('/tmp/ortweb/node_modules/kuromoji'),fs=require('fs'),{ctxBest}=require('./ctx.js');
const D={}; for(const f of process.argv[2].split(',')){ const d=JSON.parse(fs.readFileSync(f)); for(const c in d) (D[c]=D[c]||[]).push(...d[c]); }
const N=s=>s.normalize('NFKC').replace(/\s/g,'').replace(/ヘ/g,'へ').replace(/[―—ｰ]/g,'ー');
k.builder({dicPath:'/tmp/ortweb/node_modules/kuromoji/dict/'}).build((e,tk)=>{ const cost=s=>{ const l=tk.getLattice(s); tk.viterbi_searcher.search(l); return l.nodes_end_at[l.nodes_end_at.length-1][0].shortest_cost; };
 const [J,M]=require('./joyo.json'), JS_=new Set(J), rare=x=>[...x].some(c=>/[㐀-鿿]/.test(c)&&!JS_.has(c));
 const ok=(cur,j,c)=>!/[0-9０-９]/.test(c+cur[j]);
 for(const P of eval(process.argv[3])){ let line=''; const t0=Date.now(); for(const c in D){ let b0=0,b1=0,br=0,fx=0; const ex=[]; for(const [w,x,p,g] of D[c]){ if(!g) continue; const s=g.s, a=N(s)===N(w); let t=s; if(g.r.length&&s.length>2) t=ctxBest(cost,s,g.r,P,ok,rare); const b=N(t)===N(w); b0+=a; b1+=b; if(a&&!b){ br++; ex.push(w+' → '+t); } if(!a&&b) fx++; } line+=` ${c} ${b0}→${b1}(直${fx} 壊${br})`; if(process.argv[4]) console.log(ex.slice(0,+process.argv[4]).join('\n')); } console.log(JSON.stringify(P),line,Date.now()-t0); } });
