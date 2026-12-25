async()=>{ const tk=await loadKuromoji(); await loadYomi(); await loadChimei(); const out=[]; const S=window.__S; const L=(t)=>fixLine(t,tk);
 for(const t of S){ const u=await L(t); if(u!==t){ const c=await tk.cost([t,u]); out.push([t,u,c[1]-c[0]]); } } 
 const K=[]; for(const [a,b] of Object.entries({"骨粗素症":"骨粗鬆症","心筋梗基":"心筋梗塞","脳梗寒":"脳梗塞","誤嚥性肺災":"誤嚥性肺炎","女子犬学":"女子大学","芽花覆菜":"芽花椰菜","番加":"番茄","便処理":"便処理","尿回収":"尿回収"})){ const u=await L(a), c=await tk.cost([a,u]); K.push([a,u,b===u,c[1]-c[0]]); } return [out,K]; }
