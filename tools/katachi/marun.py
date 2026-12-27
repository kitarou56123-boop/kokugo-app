import sys
s=open('sdrun.py').read().replace("json.load(open('sd.json'))","json.load(open('mare.json'))").replace("tuple(sys.argv[1:])","(sys.argv[1],)")
s=s.replace("async def main():","TOT=[0,0,0,0]\nasync def main():",1)
i=s.index("      L=await"); j=s.index("    await b.close()")
s=s[:i]+"""      W=await g.evaluate("FU.words.map(w=>[w.t,w.x,w.y,w.w,w.h,w.unk||0])"); bad=[]
      for ch,x,y in P:
        h=[w for w in W if w[1]-6<=x<=w[1]+w[3]+6 and w[2]-6<=y<=w[2]+w[4]+6]; h=h[0] if h else None
        k=3 if not h else 2 if h[5]==1 else 0 if h[0]==ch else 1; TOT[k]+=1
        if k: bad.append(ch+'→'+('無' if k==3 else '？' if k==2 else h[0]))
      print(v,im,' '.join(bad),flush=True)
    print(v,'正 誤 ？ 無',TOT)
"""+s[j:]
exec(s)
