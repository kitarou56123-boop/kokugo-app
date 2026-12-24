import re
H={}
for f in('h1.txt','h2.txt','h4.txt'):
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l: continue
        k,m=l.split('=',1)
        for w in k.split('/'): H[w]=m
K='〇一二三四五六七八九十'
R=['','いち','に','さん','よん','ご','ろく','しち','はち','く']
for n in list(range(11,32)):
    a=('二十' if n>=20 else '十') if n<30 else '三十'; w=(a+(K[n%10] if n%10 else ''))+'日'
    for t in(w,''.join('０１２３４５６７８９'[int(c)] for c in str(n))+'日'): H.setdefault(t,f'月の{n}番目の日。または、{n}日の間。')
open('hand.txt','w',encoding='utf8').write('\n'.join(f'{k}={m}' for k,m in H.items())+'\n'); print(len(H))
