import asyncio,json,sys,random
from playwright.async_api import async_playwright
from ev import mk
import one
async def main():
  async with async_playwright() as p:
    br,g=await mk(p,'8765/dev'); random.seed(4); W=random.sample(json.load(open('one_w.json')),200)
    await g.evaluate("ONE_MIN=0;ONE_GAP=0;0"); A=[]
    for c in [('Shippori Mincho',40,.065),('BIZ UDPGothic',56,.08),('Zen Old Mincho',24,.06),('Klee One',40,.045)]:
      for w in W:
        await g.evaluate("window.__oneLog=[]"); r=(await g.evaluate(one.JS,[[w],c,7]))[0]; L=await g.evaluate("window.__oneLog"); 
        if L: l=L[0]; A.append((w,l[0],l[1],l[2][0],l[2][2],l[2][1]-l[3][1]))
    for lo in (.5,.6,.65,.7,.75):
      for gp in (0,.3,.6,1,1.5): 
        ch=[x for x in A if x[4] and x[4]>=lo and x[5]>=gp and x[3]!=x[1]]; print(lo,gp,'変えた',len(ch),'直った',sum(x[3]==x[0] for x in ch),'壊れた',sum(x[1]==x[0] for x in ch),end=' | ')
      print()
    # 本物の字が無い時（かな・作り物）の似ている度合い
    N=[]
    for w in 'あいうえおかきくけこさしすせそたちつてとなにぬねのアイウエオカキクケコサシスセソABCDEFG0123456789★●→&?':
        await g.evaluate("window.__oneLog=[]"); r=(await g.evaluate(one.JS,[[w],('BIZ UDPGothic',40,.065),7]))[0]; L=await g.evaluate("window.__oneLog"); 
        if L: N.append((w,L[0][0],L[0][1],L[0][2][0],L[0][2][2],round(L[0][2][1]-L[0][3][1],1)))
    print(N); await br.close()
asyncio.run(main())
