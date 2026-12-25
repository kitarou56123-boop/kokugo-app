import asyncio,json,sys
sys.path.insert(0,'..'); from playwright.async_api import async_playwright
from ev import mk
async def main():
  S=json.load(open('dev.json'))+json.load(open('held.json'))+json.load(open('safe.json'))
  for i in range(1,11):
    for l in open(f'/home/claude/kokugo-app/tools/furi/cases{i}.txt'):
      p=l.strip().split('|')
      if len(p)>2 and l[0]!='#': S.append(p[1].replace('/',''))
  async with async_playwright() as p:
    b,pg=await mk(p,'8770'); await pg.evaluate("s=>{window.__S=s}",S); o,k=await pg.evaluate(open('fxt.js').read()); print(len(S),len(o)); json.dump(o,open(sys.argv[1],'w'),ensure_ascii=False)
    for x in o[:70]: print(x)
    for x in k: print(x)
    await b.close()
asyncio.run(main())
