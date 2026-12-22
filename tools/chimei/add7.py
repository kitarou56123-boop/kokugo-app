import json,re,gzip
from guess import guess,lines,LOC,D
sm=json.load(open('geo.json'))[2]; li={x:i for i,x in enumerate(LOC)}; add=[]
for z,l in sm:
  w=re.sub('^字','',z)
  if len(w)<3 or w in D or not re.search('[一-鿿]',w) or re.search(r'[\s０-９0-9（）()]',w): continue
  g=guess(w)
  if not g or not re.fullmatch('[ぁ-ゖー]+',g): continue
  D[w]=[g]; add.append(f"{w}\t{g}\tg\t{li.get(l,'')}")
open('/home/claude/dev/chimei-7.bin','wb').write(gzip.compress(('\n'.join(lines+add)+'\n').encode(),9,mtime=0)); print(len(add),add[:3])
open('/home/claude/dev/tools/chimei/koaza_guess.txt.tmp','w').write('')
