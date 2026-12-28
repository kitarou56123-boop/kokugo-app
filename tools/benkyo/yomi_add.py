# 難関・最難関の「読み」（ver.8.32）： python3 yomi_add.py もと.bin 新しい.bin
# 1) 難関（番号8）の読みは yomi8.txt の言葉だけ（ほかは消さずに10列目へ印 x。「書き」と「おさらい」は同じ行を使うため）  2) 番号8・9の選択肢を、本物の言葉の読みに作り直す
import sys,gzip,re,random
from collections import defaultdict
from pool import *
import build_sim as B
random.seed(832)
src,dst=sys.argv[1:3]; KP={}
for l in open('yomi8.txt',encoding='utf8'):
    if l[0] in 'wg': KP[l[0]]=set(l.split()[1:])
KAN='[㐀-鿿々]'
norm=lambda r:r.replace('ぢ','じ').replace('づ','ず')
T=str.maketrans('がぎぐげござじずぜぞだでどばびぶべぼぱぴぷぺぽ','かきくけこさしすせそたてとはひふへほはひふへほ')
flat=lambda r:norm(r).translate(T).replace('っ','つ')
# 本物の言葉の読み（珍しすぎる物は除く）
JR=defaultdict(set); OK=defaultdict(set)
for w,v in W.items():
    if v['odd'] or not v['r'] or set(v['mi'])&{'obscure term','obsolete term','vulgar expression or word','derogatory','slang','sensitive','rude or X-rated term (not displayed in educational software)'}: continue
    if B.BAD.search(w): continue
    r=v['r'][0]
    if not re.fullmatch('[ぁ-んー]+',r): continue
    if re.fullmatch(KAN+'{2,3}',w) and FQ.get(w,0)>1e-7: JR[r].add(w)
    m=re.fullmatch('('+KAN+')([ぁ-ん]{1,4})',w)
    if m and r.endswith(m[2]) and len(r)>len(m[2]): OK[m[2]].add((r[:-len(m[2])],w))
def make(w,r,parts):
    bad={flat(x) for x in set(W.get(w,{}).get('r',[]))|YO.get(w,set())}|{flat(r)}; out=[]; seen=set(bad)
    def add(x):
        if re.search('っ(?![かきくけこさしすせそたちつてとぱぴぷぺぽ])',x) or 'っわ' in x or align(w,x): return   # 字の別の音訓でそう読める物も使わない
        if len(out)<4 and flat(x) not in seen: seen.add(flat(x)); out.append(x); return True
    ks=[i for i,k in enumerate(w) if re.fullmatch(KAN,k)]
    allk=''.join(w[i] for i in ks)==w
    for k in w:      # その字1字だけの読みとしてある物は使わない
        if re.fullmatch('[㐀-鿿]',k): 
            for x in RD[k][0]+RD[k][1]: bad.add(flat(x)); seen.add(flat(x))
    if allk:
        c=[]
        for i in ks:
            if w[i]=='々': continue
            own={flat(x) for x in RD[w[i]][0]+RD[w[i]][1]}; base=parts[i]
            for n,x in enumerate(B.similar(w[i])):
                for y in RD[x][0]+(RD[x][1] if base in RD[w[i]][1] else []):
                    if not y or flat(y) in own or abs(len(y)-len(base))>1: continue
                    z=''.join(parts[:i])+y+''.join(parts[i+1:]); 
                    for q in (z,re.sub('[つくちき](?=[かきくけこさしすせそたちつてと])','っ',z,count=1)):
                        if q in JR: c.append((n+random.random()*6,i,q)); break
        c.sort(); per=defaultdict(int)
        for lim in (2,9):   # 前の字・後ろの字を取りまぜて
            for _,i,z in c:
                if per[i]<lim and add(z): per[i]+=1
        if len(out)<4:      # 足りない時：片方の読みが同じで長さの近い本物の言葉
            P=[x for x in JR if abs(len(x)-len(r))<=1 and (x.startswith(parts[0]) or x.endswith(parts[-1]))]
            random.shuffle(P); P.sort(key=lambda x:abs(len(x)-len(r)))
            for x in P: add(x)
        return out
    m=re.fullmatch('('+KAN+')([ぁ-ん]{1,5})',w)
    if m:
        st=r[:-len(m[2])]
        KU=[x for x in RD[w[0]][1] if len(x)>1]      # 弛まる に ゆるまる のような、その字の別の訓で読める物は使わない
        C={(a,x) for a,x in OK.get(m[2],set()) if not any(flat(a).startswith(flat(k)) for k in KU)}
        s=[(abs(len(a)-len(st))*2-(a[0]==st[0])-(a[-1]==st[-1])*1.5-(W[x]['lv']>=8)*1+(W[x]['lv']<=5)*1.5+random.random()*2.5,a+m[2]) for a,x in C if abs(len(a)-len(st))<=1]
        for _,x in sorted(s): add(x)
        if len(out)==4: return out
    # 前の字か後ろの字がかなとつながった言葉：漢字1字の読みだけ、本物の訓読みに替える
    c=[]
    for i in ks:
        base=parts[i]; own={flat(x) for x in RD[w[i]][0]+RD[w[i]][1]}
        nx=w[i+1:]; ok=re.match('[ぁ-ん]*',nx)[0]
        if ok:
            for a,x in OK.get(ok,set()):
                if abs(len(a)-len(base))<=1 and flat(a) not in own: c.append((abs(len(a)-len(base))*2+random.random()*2-(W[x]['lv']>=7),i,a))
        else:
            for x in B.similar(w[i]):
                for y in RD[x][1 if base in RD[w[i]][1] or i==0 else 0]:
                    if y and flat(y) not in own and abs(len(y)-len(base))<=1: c.append((1+random.random()*2,i,y))
    c.sort()
    for _,i,y in c: add(''.join(parts[:i])+y+''.join(parts[i+1:]))
    return out
o=[]; n=defaultdict(int); few=[]; used=defaultdict(set)
for l in gzip.open(src).read().decode().rstrip('\n').split('\n'):
    a=l.split('\t'); K=a[0]
    if K in 'wg' and a[1]=='8':
        if a[2] not in KP[K]:
            n[K+'外した']+=1; a=(a+['']*3)[:10]; a[9]='x'; o.append('\t'.join(a)); continue
        used[K].add(a[2]); n[K+'残した']+=1
    if K=='w' and a[1] in '89':
        d=make(a[2],a[3],a[4].split('/'))
        if len(d)<4:
            few.append((a[2],d)); 
            for x in a[6].split('/'):
                if len(d)<4 and x not in d and flat(x)!=flat(a[3]): d.append(x)
        a[6]='/'.join(d)
    o.append('\t'.join(a))
for K in 'wg':
    if KP[K]-used[K]: print('一覧にあって問題に無い',K,KP[K]-used[K])
print(dict(n),'足りず前の選択肢を足した',len(few),[x[0] for x in few][:80])
open(dst,'wb').write(gzip.compress(('\n'.join(o)+'\n').encode(),9,mtime=0))
