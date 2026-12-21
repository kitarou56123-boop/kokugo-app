# 文字だけの読みの試験（写真を作らず、lineTokens に直接文を渡す。数秒で終わる）
# python3 txt.py cases4.txt [-a]   … -a で正解も全部出す。ガリ勉を localhost:8765 に出しておく
import asyncio,sys,json,re,unicodedata,os
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"
sys.argv+=[]; files=[a for a in sys.argv[1:] if not a.startswith('-')]
def hira(s): return ''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
def norm(s):
    s=unicodedata.normalize('NFKC',s); s=hira(s).lower()
    return re.sub(r'[\s、。・,\.\(\)（）「」『』【】!！?？:：;；/\-‐ー―〜~｜|]','',s)
def ansre(a):
    out=''; pos=0
    for m in re.finditer(r'\[([^\]:]*):([^\]]*)\]|\{([^}]*)\}',a):
        out+=re.escape(norm(a[pos:m.start()]))
        alts=[m.group(1),m.group(2)] if m.group(3) is None else m.group(3).split('/')
        out+='(?:'+'|'.join(re.escape(norm(x)) for x in alts)+')'; pos=m.end()
    out+=re.escape(norm(a[pos:])); return re.compile(out)
cs=[]
for f in files:
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l or l.startswith('#'): continue
        p=l.split('|'); cs.append((p[0],p[1].replace('/',''),p[2]))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); ctx=await b.new_context(service_workers="block")
    async def cdn(route):
      u=route.request.url
      if "/npm/" in u:
        rest=u.split("/npm/")[1]; pkg,path=rest.split("/",1); name=pkg.rsplit("@",1)[0]
        lp=NM+name+"/"+path.split("?")[0]
        if os.path.exists(lp): return await route.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*"})
      await route.abort()
    await ctx.route("https://cdn.jsdelivr.net/**",cdn)
    for pat in ["https://huggingface.co/**","https://unpkg.com/**","https://fonts.googleapis.com/**"]: await ctx.route(pat,lambda r:r.abort())
    pg=await ctx.new_page(); pg.on('pageerror',lambda e: print("ERR",str(e)[:200]))
    await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(2500)
    res=await pg.evaluate("""async ws=>{ const tk=await loadKuromoji(); await loadYomi(); try{await loadChimei();}catch(e){}
      const out=[]; for(const w of ws){ const o=await lineTokens(w,tk); out.push(o.map(x=>[x.surface_form,x.reading||x.surface_form])); } return out; }""",[c[1] for c in cs])
    ok=0; cat={}
    for (k,t,a),r in zip(cs,res):
        got=norm(''.join(rd for sf,rd in r)); g=ansre(a).fullmatch(got) is not None; ok+=g
        cc=cat.setdefault(k,[0,0]); cc[0]+=1; cc[1]+=g
        if not g or '-a' in sys.argv: print('○' if g else '×',k,t,'|',' '.join(f'{sf}:{hira(rd)}' for sf,rd in r if sf!=rd and not re.fullmatch(r'[ぁ-んァ-ヶー]+',sf)), '' if g else '≠ '+a)
    print(f'全体 {ok}/{len(cs)}'); [print(' ',k,f'{v[1]}/{v[0]}') for k,v in cat.items()]
    await b.close()
asyncio.run(main())
