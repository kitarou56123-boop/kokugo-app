# 小3〜小5の問題を、字だけでなく言葉の難しさでも選び直す（ver.8.2）。bank.json → benkyo-2.bin。もとの一覧は grade.txt、足した対義語は tai_easy.txt
import json,re,gzip
from collections import Counter
from wordfreq import get_frequency_dict
F=get_frequency_dict('ja','large'); B=json.load(open('bank.json')); W=json.load(open('W.json')); G={}; miss=[]
have={(b[0],b[2]):b for b in B}
for l in open('grade.txt'):
    l=l.strip()
    if l.startswith('#'):
        m=re.match(r'#([wyp]) (\d)$',l); k,L=(m[1],int(m[2])) if m else (None,0); continue
    if not l: continue
    for w in l.split(' '):
        b=have.get((k,w))
        if not b: miss.append(w); continue
        if b[1]>5: miss.append(w+'!'); continue
        G.setdefault((k,w),max(L,b[1]))
DROP={'精液','愛人','暗殺','殺人','人殺し','陽子','初音','二宮','山陽','便器'}
TD={'終着','始発','光明','暗黒','進歩','向上'}
out=[]
for b in B:
    b=list(b); k,L,w=b[:3]
    if w in DROP and k=='w': continue
    if L<=5 and k in 'wyp':
        if k=='y': b[1]=6 if (k,w) in G else 75; out.append(b); continue   # 四字熟語は漢検でも5級（小6）から＝小3〜小5には出さない
        b[1]=G.get((k,w)) or (70 if k=='w' and F.get(w,0)>=4e-6 or k!='w' and len(w)<=9 and k=='p' else 75)   # 70＝中学、75＝高校で少しだけ出す
    elif L<=5 and k in 'tr' and (w in TD or b[6] in TD): b[1]=70
    elif L==4 and k=='r': b[1]=5   # 類義語は6級（小5）から
    out.append(b)
for l in open('tai_easy.txt'):
    a=l.strip().split('|')
    if len(a)!=5: continue
    L,x,rx,y,ry=a
    for p,q,r in((x,y,ry),(y,x,rx)):
        if not any(o[0]=='t' and o[2]==q and o[6]==p for o in out): out.append(['t',int(L),q,r,'','0',p,''])
print('無い',len(miss),' '.join(miss)); print(sorted(Counter((b[0],b[1]) for b in out if b[1]<=5 or b[1] in(70,75)).items()),len(out))
open('benkyo-2.bin','wb').write(gzip.compress('\n'.join('\t'.join(map(str,o)) for o in out).encode(),9,mtime=0))
json.dump(out,open('bank2.json','w'),ensure_ascii=False)
