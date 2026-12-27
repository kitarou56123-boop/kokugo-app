# 勉強の問題の束 benkyo-1.bin を作る（ver.8.0）。pool.py・imi.py・W.json（ext.py）・yoji_add.txt・kot_add.txt・tai_add.txt を使う
import json,re,random,gzip
from collections import defaultdict,Counter
from pool import *
random.seed(20261227)
KR={}
for l in gzip.open('../kokugo-app/kradx-2.bin').read().decode().split('\n'):
    if l: KR[l[0]]=set(l[1:])
s=open('../kokugo-app/index.html',encoding='utf8').read()
_i=s.index('KRAD_SRC="')+10; KRT=s[_i:s.index('"',_i)].replace('\\n','\n')
for l in KRT.split('\n'):
    if l: KR[l[0]]=set(l[1:])
def lvk(x): return W.get(x,{}).get('lv')
from ext_lv import lv
JIS=[c for c in RD if '㐀'<=c<='鿿' and lv(c)<=9]
BYP=defaultdict(set)
for k in JIS:
    for p in KR.get(k,()): BYP[p].add(k)
print('部品のある字',sum(k in KR for k in JIS),len(JIS))
SIM={}
KUN0=defaultdict(list)
for _l,_v in q("select h.literal,r.value from character h join rm_group g on g.cid=h.ID join reading r on r.gid=g.ID where r.r_type='ja_kun'"):
    if '.' not in _v and '-' not in _v: KUN0[_l].append(hira(_v))
def similar(k):
    if k in SIM: return SIM[k]
    A=KR.get(k,set()); c=Counter()
    for p in A:
        for x in BYP[p]:
            if x!=k: c[x]+=1
    r=sorted(((n/len(A|KR[x]),x) for x,n in c.items() if n>=2 or len(A)<3),reverse=True)[:24]; SIM[k]=[x for q,x in r if q>=0.4]; return SIM[k]
def allread(w): return set(W.get(w,{}).get('r',[]))|YO.get(w,set())
RY={'う':'い','く':'き','ぐ':'ぎ','す':'し','つ':'ち','ぬ':'に','ぶ':'び','む':'み','る':'り'}
def nari(w,r):   # 送りがなを省いただけの言葉（日雇・付添）は、熟字訓ではない
    def f(i,p):
        if i==len(w): return p==len(r)
        S=set(forms(w[i],i==0,i==len(w)-1))
        for a,b in KFUL[w[i]]:
            x=a+b
            for y in ([x[:-1]+RY[x[-1]]] if x[-1] in RY else [])+([x[:-1]] if x[-1] in 'るい' else []): 
                S.add(y)
                if i and y[0] in DAK: S.add(DAK[y[0]]+y[1:])
        return any(r.startswith(y,p) and f(i+1,p+len(y)) for y in S if y)
    return f(0,0)
KFUL=defaultdict(list)
for _l,_v in q("select h.literal,r.value from character h join rm_group g on g.cid=h.ID join reading r on r.gid=g.ID where r.r_type='ja_kun'"):
    if '.' in _v: _a,_b=hira(_v).strip('-').split('.')[:2]; KFUL[_l].append((_a,_b.strip('-')))
def norm(r): return r.replace('ぢ','じ').replace('づ','ず')
def distract(w,r,parts,pool,L):
    ok={norm(x) for x in allread(w)}|{norm(r)}; c=[]
    for i,k in enumerate(w):
        if not '㐀'<=k<='鿿' or not parts: continue
        own=set(norm(x) for x in RD[k][0]+RD[k][1]); base=parts[i]
        # 形の似た字の音読みで読む間違い（百姓読み）
        for x in similar(k):
            for y in RD[x][0]:
                if y and norm(y) not in own and norm(base) != norm(y) and abs(len(y)-len(base))<=1: c.append((2,''.join(parts[:i])+y+''.join(parts[i+1:])))
        if L<=7:   # 常用漢字の言葉は、その字の別の読みで読む間違い
            for y in RD[k][0]+(KUN0[k] if len(w)==2 and L<=6 else []):
                if y and norm(y)!=norm(base) and '.' not in y and len(y)<=3: c.append((3,''.join(parts[:i])+y+''.join(parts[i+1:])))
    out=[]; seen=set(ok)
    random.shuffle(c); c.sort(key=lambda x:-x[0])
    def add(x):
        x=re.sub('っ$','つ',x); x=re.sub('っ(?=[あいうえおなにぬねのまみむめもやゆよらりるれろわがぎぐげござじずぜぞだでどばびぶべぼ])','つ',x)
        n=norm(x)
        if n in seen or norm(x.replace('っ','つ')) in {y.replace('っ','つ') for y in seen}: return
        # 連濁・半濁だけの違いは「それも正しい」と言われかねないので使わない
        T=str.maketrans('がぎぐげござじずぜぞだでどばびぶべぼぱぴぷぺぽ','かきくけこさしすせそたてとはひふへほはひふへほ')
        if any(n.translate(T)==y.translate(T) for y in ok): return
        seen.add(n); out.append(x)
    a=[x for x in c if x[0]==3][:2]; b=[x for x in c if x[0]==2]
    for _,x in (a+b if L<=7 else b): 
        if len(out)<4: add(x)
    if len(out)<3:
        same=pool.get(len(r),[]); random.shuffle(same)
        for x in same:
            if x[0]==r[0] or x[-1]==r[-1]: add(x)
            if len(out)>=4: break
        for x in same:
            if len(out)>=3: break
            add(x)
    return out[:4]
BADM=re.compile('性交|性器|陰茎|陰嚢|膣|売春|遊女|強姦|情交|自慰|娼|淫|愛人|妾|めかけ|手淫|精液|尻の穴|肛門|自殺|自害|切腹|首つり|蔑|差別|侮蔑|不具|白痴|奴隷|屠殺|死体|乱交|色情|姦|遊廓|艶か|卑猥|猥|みだら|右翼|左翼|下女|娼妓|遊郭|ポルノ|裸|ヤクザ|暴力団|麻薬|覚醒剤|朝鮮|支那|部落')
JUNK=re.compile('未然形|連用形|終止形|連体形|命令形|異綴|誤記|誤用|誤字|別表記|の旧字|異体字|学名|漫画|アルバム|楽曲|歌手|テレビ|番組|小説|映画|株式会社|姓の|人名|名字|駅|都道府県|元号|^地名|にある町|にある村|にある市|市町村|所在|さんずい|参照|を参照^→|の総称で|分類される|落葉|常緑|多年草|一年草|魚の一種|昆虫|鳥類|哺乳類|（化学|元素|化合物')
def clean(m):
    m=re.sub('《[^》]*》','',m); m=re.sub('^(（[^）]{1,14}）)+','',m.strip())
    if '①' in m: m=m.split('①',1)[1].split('②')[0]
    m=re.sub('^(（[^）]{1,14}）)+','',m.strip()); m=re.sub(r'\[[^\]]*\]|（・[^）]*）','',m)
    p=m.split('。'); o=p[0]
    if len(p)>1 and len(o)<7 and p[1]: o+='。'+p[1]
    o=o.strip(' 、・')
    if re.search('[目科属]に属する|[目科].{0,14}[科属]|亜目',o): o='魚や貝などの名前' if re.search('スズキ目|魚|貝|ニシン|カレイ|タラ目|サケ目|フグ|コイ',o) else '植物の名前' if re.search('木|草|植物|バラ|キク|マメ|ユリ|イネ|シソ|花',o) else '生き物の名前'
    return o+'。' if o else ''
MIB={'vulgar expression or word','derogatory','slang','Internet slang','sensitive','manga slang','obscure term','obsolete term','colloquialism',"children's language",'rude or X-rated term (not displayed in educational software)','dated term','rare'}
GB=re.compile('sex|rape|penis|vagina|intercourse|prostitut|suicid|whore|slut|brothel|geisha|nude|corpse|homosexual|erotic|lust',re.I)
def good(w,v,L):
    if v['odd'] or v['y'] or v['pv'] or len(v['r'])!=1 or set(v['mi'])&MIB: return ''
    if L<8 and ('archaism' in v['mi'] or 'historical term' in v['mi']): return ''
    if 'word usually written using kana alone' in v['mi'] and L<8: return ''
    r=v['r'][0]
    if not re.fullmatch('[ぁ-んー]+',r): return ''
    y=YO.get(w)
    if y and r not in y: return ''
    m0=get(w)
    if not m0 or BADM.search(m0) or JUNK.search(m0[:60]) or GB.search(' '.join(v['g'])): return ''
    m=clean(m0)
    if '参照' in m or '～' in m or '環 ' in m: return ''
    if not 5<=len(m)<=70 or len(re.findall('[㐀-鿿ぁ-ん]',m))<4: return ''
    if m in('植物の名前。','生き物の名前。','魚や貝などの名前。') or len(m)<6: return ''
    if L<8 and any(lv(x)>=9 for x in m if '㐀'<=x<='鿿'): return ''
    if m.rstrip('。') in (w,r) or re.search('の略$|と同じ$|の別名$',m.rstrip('。')): return ''
    return m
PAT=defaultdict(set)
for w,v in W.items():
    if v['odd']: continue
    for i,c in enumerate(w):
        for r in v['r']: PAT[(w[:i]+'□'+w[i+1:],r)].add(c)
LV={}; words=[]; G=[]
for w,v in W.items():
    if not re.fullmatch('[㐀-鿿々]{2,3}|[㐀-鿿]{1,2}[ぁ-ん]{1,4}',w): continue
    L=v['lv']
    if L<3 or L>9: continue
    if L<=7 and not v['p']: continue
    m=good(w,v,L)
    if not m: continue
    kan=bool(re.fullmatch('[㐀-鿿々]+',w)); 
    if not kan and L<=7 and len(w)>3: continue
    if L==8 and kan and FQ.get(w,0)<2e-8: continue
    if kan and len(w)==3 and L>=8 and FQ.get(w,0)<3e-8: continue
    r=v['r'][0]; a=align(w,r)
    if a is None:
        if kan and not re.search('[々]',w) and not nari(w,r) and not re.search('旧国|地名|にある|市。$|峠|氏',m): G.append((L,w,r,m))
        continue
    words.append((L,w,r,m,a))
# 熟字訓：常用外や3字も
for w,v in W.items():
    if re.fullmatch('[㐀-鿿]{2,4}',w) and not v['odd'] and v['lv']<=9 and len(v['r'])==1:
        r=v['r'][0]
        if align(w,r) is None and not nari(w,r) and not any(g[1]==w for g in G):
            m0=get(w)
            if not m0 or not re.fullmatch('[ぁ-ん]+',r) or set(v['mi'])&(MIB-{'obscure term'}) or BADM.search(m0): continue
            if not(FQ.get(w,0)>1e-7 or v['p']): continue
            if re.search('姓|地名|都道府県|市町|人名|元号|歌手|漫画|旧国|にある|峠|氏',m0[:80]): continue
            m=clean(m0)
            if 4<=len(m)<=80: G.append((v['lv'],w,r,m))
print('読み書き',Counter(x[0] for x in words),'熟字訓',Counter(x[0] for x in G))
pool={L:defaultdict(list) for L in range(1,10)}
for L,w,r,m,a in words: pool[L][len(r)].append(r)
gp=defaultdict(list)
for L,w,r,m in G:
    if 'ー' not in r and not w.startswith('日本'): gp[len(r)].append(r)
out=[]; short=0
for L,w,r,m,a in words:
    d=distract(w,r,a,pool[L],L)
    if len(d)<3: short+=1; continue
    idx=[i for i,c in enumerate(w) if '㐀'<=c<='鿿' and (lv(c)==L) and PAT[(w[:i]+'□'+w[i+1:],r)]=={c}]
    out.append(['w',L,w,r,'/'.join(a),''.join(map(str,idx)),'/'.join(d),m])
# 熟字訓：自動で集めると意味のずれる物が多いので、選んで書いた一覧（juku.txt）だけを使う。選択肢は同じ仲間（鳥・虫・花・国…）から
JDROP=set('餛飩 魍魎 魑魅 竜骨車 狡い 嗚咽 欷歔 咀嚼 羊羹 伽藍 蒟蒻 提灯 美人局 牡丹 菖蒲 釦 簪 笊 篝火 漸く 徐に 聊か 剰え 扶持 傀儡 颶風 庖丁 蛤 浅蜊 蕨 薇 鵲 鴫 蟇 靨 貘 獺 饅頭 宛ら'.split())
UP8=set('善知鳥 杜若 公魚 柳葉魚 海驢 海象 外郎 心太 老成る 不如帰 時鳥 玉蜀黍 木耳 強請る 無花果 烏賊 海星 海月 海豚 海豹 秋桜 生姜 八百万 東風 曾て'.split())
KATA=set('風信子 仙人掌 鳳梨 曹達 麺麭 麦酒 洋琴 洋灯 燐寸 硝子 瓦斯 護謨 型録 倶楽部 浪漫 亜米利加 英吉利 仏蘭西 独逸 伊太利亜 西班牙 葡萄牙 阿蘭陀 希臘 埃及 印度 露西亜 土耳古 越南 伯林 倫敦 巴里 紐育 桑港 羅馬 秋桜 鸚哥 煙管'.split())
CAT=[('国',r'国。$'),('都市',r'都市|首都。$'),('鳥',r'鳥|かもを飼い|ふくろうの仲間'),('虫',r'虫|蚊の子|網を張る|足がたくさん'),('海',r'海の生き物|海の底|貝|魚|哺乳類|海藻|砂地'),('草木',r'花|木。|草|実|芽|野菜|葉|根|いも|きのこ|果物'),('生き物',r'生き物|動物|かえる'),('食',r'食べ|菓子|料理|酒|飲み'),('体',r'皮膚|傷|髪|くぼみ|音。$|点。$'),('人',r'人。|者。|人を|人$|男の子|人を呼|子。|呼ぶ言葉|兄。|弟。|姉。|妹。'),('時',r'日。|朝。|夕|年。|時期|雨|風|雪|月|空|氷|波|気。'),('動き',r'る。$|う。$'),('様子',r'様子|。最初|そのように|言葉|決して|以前|おまけ|そう')]
def cat(m):
    for n,p in CAT:
        if re.search(p,m): return n
    return '物'
kt=lambda r:''.join(chr(ord(x)+96) if 'ぁ'<=x<='ゖ' else x for x in r)
J=[]
for l in open('juku.txt').read().strip().split('\n'):
    L,w,r,m=l.split('|')
    if w in JDROP: continue
    J.append((8 if w in UP8 else int(L),w,kt(r) if w in KATA else r,m,('カ' if w in KATA and cat(m) not in('国','都市') else '')+('カ' if w in KATA else '')+cat(m) if cat(m) in('国','都市') or w not in KATA else 'カ物'))
print('熟字訓の仲間',Counter(x[4] for x in J))
for L,w,r,m,g in J:
    ok={norm(hira(x)) for x in allread(w)}|{norm(hira(r))}; ok|={norm(hira(x[2])) for x in J if x[3]==m}
    end=lambda x:x[-1] if g=='動き' else ''
    c=[x for x in J if x[4]==g and norm(hira(x[2])) not in ok and end(x[2])==end(r)]; random.shuffle(c); c.sort(key=lambda x:abs(x[0]-L)+abs(len(x[2])-len(r))*.6+(0 if (hira(x[1][-1])==hira(w[-1]) or not re.match('[ぁ-ん]',x[1][-1])) else 2))
    d=[]; 
    for x in c[:9]:
        if x[2] not in d: d.append(x[2])
    d=d[:7]; random.shuffle(d)
    if len(d)<4:
        c=[x for x in J if x[4][0]==g[0] and norm(hira(x[2])) not in ok] if g[0]=='カ' else [x for x in J if x[4][0]!='カ' and norm(hira(x[2])) not in ok and abs(len(x[2])-len(r))<=1]
        random.shuffle(c)
        for x in c:
            if x[2] not in d: d.append(x[2])
            if len(d)>=4: break
    out.append(['g',L,w,r,'','','/'.join(d[:4]),m])
# 四字熟語
Y={}
for l in open('yoji_now.txt').read().split('\n'):
    p=l.split('|')
    if len(p)==3 and re.fullmatch('[㐀-鿿々]{4}',p[0]): Y[p[0]]=(p[1],p[2],0)
DROP=set('哀毀骨立 鷺翻鳧舞 炳然煥乎 跂行喙息 零絹尺楮 鳳凰銜書 常山蛇勢 膾炙人口 折檻諫言 晏嬰狐裘 濠梁之上 雲雨巫山 羽觴飛ばす'.split())
FIX={'鶏群一鶴':'けいぐんいっかく','竜攘虎搏':'りゅうじょうこはく'}
for l in open('yoji_add.txt').read().split('\n'):
    p=l.split('|')
    if len(p)==3 and len(p[0])==4 and p[2] and p[0] not in DROP and re.fullmatch('[㐀-鿿]{4}',p[0]) and p[0] not in Y: Y[p[0]]=(FIX.get(p[0],p[1]),p[2],1)
YP=defaultdict(set)
for w in list(Y)+[k for k,v in W.items() if v['y'] and len(k)==4]:
    for i in range(4): YP[w[:i]+'□'+w[i+1:]].add(w[i])
for w,(r,m,n) in Y.items():
    L=max(3,min(9,lv(w))); 
    if n: L=max(8,L)
    I=[i for i,c in enumerate(w) if c!='々' and YP[w[:i]+'□'+w[i+1:]]=={c}]
    b=max((lv(w[i]) for i in I),default=0); I=[i for i in I if lv(w[i])>=min(b,L) or lv(w[i])>=7] if L>=7 else [i for i in I if lv(w[i])>=L] or I
    if I: out.append(['y',L,w,r,'/'.join(align(w,r) or []),''.join(map(str,I)),'',m])
# ことわざ
s2=re.search(r'const KOT=`([^`]*)`',s).group(1).split('\n'); K={}
for l in s2:
    p=l.split('|')
    if len(p)>=3: K[p[0]]=(p[1],p[2],0)
for l in open('kot_add.txt').read().strip().split('\n'):
    p=l.split('|')
    if p[0] not in('牝鶏晨す','掌中の珠') and p[0] not in K: K[p[0]]=(p[1],p[2],1)
for w,(r,m,n) in K.items():
    if BADM.search(m): continue
    ks=[c for c in w if '㐀'<=c<='鿿']
    if not ks or len(w)>22: continue
    L=max(3,min(9,max(lv(c) for c in ks))); 
    if n: L=max(8,L)
    t=min(L,max(lv(c) for c in ks)); I=[i for i,c in enumerate(w) if '㐀'<=c<='鿿' and (lv(c)>=t or lv(c)>=7 and L>=8) and w.count(c)==1]
    if I: out.append(['p',L,w,r,'',','.join(map(str,I)),'',m])
# 対義語・類義語
XR={'醜陋':'しゅうろう','貧窶':'ひんく','揣摩':'しま','桑梓':'そうし'}
SKIP={('湯治','温浴'),('熟睡','昏睡'),('壊滅','潰滅'),('仄聞','側聞'),('褒貶','黙殺'),('閑暇','忙殺')}
T=[]; 
for l in open('tai_add.txt').read().strip().split('\n'):
    k,L,a,b=l.split('|')
    if (a,b) in SKIP: continue
    c=max(3,min(9,lv(a+b))); L=int(L)
    if L==9 and c==7: c=8
    c={'知音':9,'放縦':8,'自制':8,'野暮':7,'味読':7}.get(b,{'放縦':8}.get(a,c))
    T.append((k,c,a,b))
ADJ=defaultdict(set)
for k,L,a,b in T: ADJ[a].add(b); ADJ[b].add(a)
def rd(x): return XR.get(x) or W[x]['r'][0]
AW=defaultdict(set)
for k,L,a,b in T: AW[L]|={a,b}
for k,L,a,b in T:
    for x,y in((a,b),(b,a)):
        ry=rd(y); I=[i for i,c in enumerate(y) if '㐀'<=c<='鿿' and c not in x and PAT[(y[:i]+'□'+y[i+1:],ry)]<={c}]
        mx=max((lv(y[i]) for i in I),default=0); I=[i for i in I if lv(y[i])>=min(mx,L)]
        if I: out.append(['t' if k=='対' else 'r',L,y,ry,'/'.join(align(y,ry) or []),''.join(map(str,I)),x,''])
# むずかしさの番号：3〜5＝小3〜小5の字、6＝小6の字、常用漢字の残りは新聞などでよく出る順に 71・72・73・74（漢検4級・3級・準2級・2級の字数の割合）、8・9＝JIS第1・第2水準の常用外
_f=dict(q("select literal,freq from character")); _j=sorted([c for c in RD if lv(c)==7],key=lambda c:(int(_f[c]) if _f.get(c) else 9999,c)); C7={}
for n,c in enumerate(_j): C7[c]=71 if n<313 else 72 if n<597 else 73 if n<925 else 74
EASY=set('明日 大人 今日 昨日 今朝 今年 下手 上手 友達 時計 部屋 川原 母さん 父さん 一人 二人 一日 二十日 八百屋 真っ赤 真っ青'.split())
for o in out:
    if o[0]=='g': o[1]={4:3 if o[2] in EASY else 4,5:5,6:71,7:73}.get(o[1],o[1])
    elif o[1]==7:
        z=[C7[c] for c in o[2]+(o[6] if o[0] in 'tr' else '') if c in C7]; o[1]=max(z) if z else 73
print(Counter((o[0],o[1]) for o in out),'選択肢不足',short)
json.dump(out,open('bank.json','w'),ensure_ascii=False,indent=0)
t='\n'.join('\t'.join(map(str,o)) for o in out)
open('benkyo-1.bin','wb').write(gzip.compress(t.encode(),9)); import os; print(len(out),os.path.getsize('benkyo-1.bin'))
