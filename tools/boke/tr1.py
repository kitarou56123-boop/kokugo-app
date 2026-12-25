# お品書きの字をなぞる
import asyncio,json,os,re,sys
src=open('menrun.py').read(); a=src.index("      for i in range(900)"); b=src.index("    await b.close()")
src=src[:a]+'''      for i in range(900):
        await g.wait_for_timeout(200)
        if (await g.evaluate("FU.msg||''")).startswith(('ふりがなを付けま','字が見')): break
      k=(await g.evaluate("photo.width"))/1400; got=[]
      for ch,x,y in P:
        t=await g.evaluate("""async([x,y,r])=>{ zoomCenter(2); const pa=[]; for(let i=0;i<=14;i++) pa.push([x-r+2*r*i/14,y]); let b=null; try{ b=await traceBox(pa); if(b&&b.w){ const q=await selCompute(b); return (q&&q.text||"").replace(/\\\\s/g,""); } }catch(e){ return "E"+e; } return ""; }""",[x*k,y*k,36*k]); got.append((ch,t))
      print('なぞる',v,im,sum(a==t for a,t in got),'/',len(P),' '.join(f'{a}→{t or "無"}' for a,t in got if a!=t),flush=True)
'''+src[b:]
exec(src)
