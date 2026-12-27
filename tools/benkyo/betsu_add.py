# bank2.json＋betsu.txt → benkyo-8.bin（9列目＝別の書き方「場所:字」）。脂が乗る・弧影悄然の直しも（ver.8.14）
import json,gzip,re
B=json.load(open('bank2.json')); A={}
for l in open('betsu.txt'):
    if l[0]=='#' or not l.strip(): continue
    w,*x=l.split(); A.setdefault(w,{}).update(dict(y.split('=') for y in x))
KT=dict(l.rstrip('\n').split('|') for l in open('imi_tai2.txt') if l.strip())   # 中学から上の対義語・類義語の意味（ver.8.15）
# 小学6年（ver.8.17）：言葉は imi_ko6.txt（意味つき）にある物だけ、足した言葉 ko6_add.txt、ことわざ・四字熟語は ko6_kot.txt の一覧の物を中学（70）へ
from ext_lv import lv
D6=dict(l.rstrip('\n').split('|') for l in open('imi_ko6.txt') if l.strip()); T6=open('ko6_kot.txt').read().split('#'); X6=set(T6[1].split('\n',1)[1].split())|set(T6[2].split('\n',1)[1].split()); M6=dict(l.split('|') for l in T6[3].split('\n')[1:] if l)
KA6=[x.split('>') for x in '互い>たがい 奥深い>おく深い 含まれて>ふくまれて 珍しい>めずらしい 違>ちが 逃れ>のがれ 仕掛け>しかけ 遅れて>おくれて 頼んだ>たのんだ 頼>たよ 地震・洪水・台風>大雨・台風・地しん 撃てば>うてば 切り離せない>切りはなせない その場の状況に合わせて>その場の様子に合わせて 干渉されない>口出しされない 連絡>れんらく 滅びる>ほろびる 年齢>年れい 城壁>城のかべ 武田信玄>武田信げん 収穫>とり入れ 一人も出塁させずに>一人もるいに出さずに 与え>あたえ 扱>あつか 寝て>ねて 砂浜>すなはま 暦>こよみ'.split()]
def kana6(m):
    m=m.replace('反撃すること','やり返すこと').replace('反撃','やり返し')
    for a,b in KA6:
        if a!='反撃': m=m.replace(a,b)
    return m
import random; random.seed(6)
A6=[l.split() for l in open('ko6_add.txt') if l.strip()]; have={b[2] for b in B if b[0]=='w'}
def dis(w,ps,RP):   # えらぶ答えのまちがい：同じ形の別の言葉から
    r=ps.replace('/',''); n=ps.count('/')+1; han=sum('㐀'<=c<='鿿' for c in w); P=[]
    for v,q in RP:
        if v==w or set(v)&set(w)&set(c for c in w if '㐀'<=c<='鿿'): continue
        if han>=2 and q.count('/')==1 and n==2: a,b=ps.split('/'); c,d=q.split('/'); P+=[c+b,a+d]
        elif han==1 and v[1:]==w[1:]: P.append(q.replace('/',''))
        elif han==1 and len(w)>1 and v[-1]==w[-1] and sum('㐀'<=c<='鿿' for c in v)==1: P.append(q.replace('/',''))
        elif han>=2 and n>2 and q.count('/')==n-1: x=ps.split('/'); y=q.split('/'); k=random.randrange(n); x[k]=y[k]; P.append(''.join(x))
    P=[p for p in dict.fromkeys(P) if p!=r]; random.shuffle(P); P.sort(key=lambda p:abs(len(p)-len(r))); return '/'.join(P[:3])
RP=[(a[0],a[1]) for a in A6]+[(b[2],b[4]) for b in B if b[0]=='w' and b[2] in D6]
DS6=dict(l.split() for l in open('ko6_dis.txt') if l.strip())
for w,ps,sp in A6:
    if w not in have: B.append(['w','6',w,ps.replace('/',''),ps,'' if sp=='-' else sp,DS6.get(w) or dis(w,ps,RP),D6[w]])
out=[]; used=set(); n=0
for b in B:
    b=list(map(str,b[:8]))
    if b[2]=='弧影悄然': continue                      # 孤影悄然 の書きまちがい（正しい方は別にある）
    if b[2]=='油が乗る': b[2]='脂が乗る'; b[1]='71'; print(b)   # 辞書の見出しは 脂
    if b[2]=='意匠惨澹': pass
    if b[0] in 'tr' and not b[7]: b[7]=KT[b[2]]
    if b[0]=='w' and b[2] in D6: b[1]='6'; b[7]=D6[b[2]]
    elif b[0]=='w' and b[1]=='6': b[1]='70'
    elif b[0] in 'py' and b[1]=='6' and b[2] in X6: b[1]='70'
    if b[1]=='6' and b[0]!='w': b[7]=kana6(M6.get(b[2],b[7]))
    if b[1]=='6':
        x=[c for c in b[7] if '㐀'<=c<='鿿' and lv(c)>6]
        if x: print('習わない字',b[2],b[7],x)
        if b[0]=='w' and len([q for q in b[6].split('/') if q])<3: print('選択肢',b)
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
open('benkyo-8.bin','wb').write(gzip.compress('\n'.join('\t'.join(b) for b in out).encode(),9,mtime=0))
json.dump(out,open('bank3.json','w'),ensure_ascii=False)
