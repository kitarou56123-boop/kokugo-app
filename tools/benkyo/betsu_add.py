# bank2.json＋betsu.txt → benkyo-7.bin（9列目＝別の書き方「場所:字」）。脂が乗る・弧影悄然の直しも（ver.8.14）
import json,gzip,re
B=json.load(open('bank2.json')); A={}
for l in open('betsu.txt'):
    if l[0]=='#' or not l.strip(): continue
    w,*x=l.split(); A.setdefault(w,{}).update(dict(y.split('=') for y in x))
KT=dict(l.rstrip('\n').split('|') for l in open('imi_tai2.txt') if l.strip())   # 中学から上の対義語・類義語の意味（ver.8.15）
out=[]; used=set(); n=0
for b in B:
    b=list(map(str,b[:8]))
    if b[2]=='弧影悄然': continue                      # 孤影悄然 の書きまちがい（正しい方は別にある）
    if b[2]=='油が乗る': b[2]='脂が乗る'; b[1]='71'; print(b)   # 辞書の見出しは 脂
    if b[2]=='意匠惨澹': pass
    if b[0] in 'tr' and not b[7]: b[7]=KT[b[2]]
    w=b[2]; K=b[0]; i=b[5]; r=[]
    sp=set(map(int,i.split(',') if ',' in i or K=='p' else i)) if i else set()
    if w in A and K!='g':
        used.add(w)
        for c,al in A[w].items():
            assert c in w,(w,c)
            for p,ch in enumerate(w):
                if ch==c and p in sp: r.append(f'{p}:{al}')
    # く（食う）は 喰、智恵、蠅 など、どの言葉でも同じ物
    if K=='p':
        for p,ch in enumerate(w):
            if p not in sp: continue
            nx=w[p+1:p+2]; have=[x for x in r if x.startswith(f'{p}:')]
            if have: continue
            if ch=='食' and nx and nx in 'わいうえっ': r.append(f'{p}:喰')
            if ch=='知' and nx=='恵': r.append(f'{p}:智')
    if '竜' in w and K=='y':
        for p,ch in enumerate(w):
            if ch=='竜' and p in sp: r.append(f'{p}:龍')
    if r: n+=1; b.append(','.join(r))
    out.append(b)
print('使わなかった',sorted(set(A)-used)); print('別の書き方のある問題',n,'全部',len(out))
open('benkyo-7.bin','wb').write(gzip.compress('\n'.join('\t'.join(b) for b in out).encode(),9,mtime=0))
json.dump(out,open('bank3.json','w'),ensure_ascii=False)
