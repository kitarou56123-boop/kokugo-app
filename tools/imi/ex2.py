import re,json,collections
src=open('ex.py',encoding='utf8').read().split('R={};B=[]')[0]
exec(src)
KJ='一-龠々㐀-䶿'
SEX=re.compile('性交|性行為|自慰|射精|オーガズム|オルガスム|性的興奮|性的快|性的な行為|性風俗|アダルト|AV女優|AV男優|売春|買春|淫売|遊女を買|ポルノ|口淫|肛門性|女陰|男根|勃起|陰茎を|手淫|性欲を|性器を|淫行|淫語|精液を|ソープランド|同衾|風俗店|風俗嬢|性玩具|コンドームを|セックス|まんこ|ちんこ|ちんぽ')
BAD=re.compile('卑語|卑俗|俗語、性|隠語|差別|蔑称|蔑んで|侮蔑|罵|けなして')
def senses2(x):
    ja=False;ok=False;head='';out=[]
    for l in x.split('\n'):
        l=l.strip(); h=re.match(r'^(=+)\s*(.*?)\s*=+\s*(?:<!--.*)?$',l)
        if h:
            n=len(h.group(1)); t=h.group(2)
            if n<=2: ja=bool(re.search(r'\bja\b|jpn|日本語',t)); ok=False
            elif ja:
                ok=bool(POS.search(t)) and not (NO.search(t) and not re.search(r'noun|verb|idiom|proverb|pronoun|名詞',t)); v=bool(re.search('verb',t)) and not re.search('adverb',t)
                head=t if n<=3 or ok else head
                sv=v
            continue
        if not(ja and ok): continue
        m=re.match(r'^#+\s*([^#*:;].*)$',l)
        if not m:
            if not l.startswith(('#','*',':')): head+=' '+l; sv=sv and not re.search('五段|一段',l)
            continue
        s=clean(m.group(1))
        if '\x00' in s or '{' in s or '[[' in s or '|' in s: continue
        tag=''; g=re.match(r'^【(.*?)】\s*',s)
        if g: tag=g.group(1); s=s[g.end():]
        while True:
            g=re.match(r'^（([^（）]*)）',s)
            if g and (re.fullmatch(r'[\x00-\x7f・、\s]*',g.group(1)) or re.fullmatch('[一-龠ァ-ヶーぁ-ん0-9 a-z・、/]*(他動詞|自動詞|サ変)[一-龠]*',g.group(1))): s=s[g.end():]
            else: break
        s=re.sub('^（漢語的表現）|^（語義\d+）','',s).strip()
        if re.search('〕$',s) and '〔' not in s: s=s[:-1]
        if len(s)<2 or SEX.search(s) or BAD.search(s): continue
        if not re.search('[ぁ-んァ-ヶ一-龠]',s) or any(s==o[0] for o in out): continue
        out.append((s if s[-1] in '。」）!?！？' else s+'。',tag,re.sub(r'\s+',' ',head),1 if v and re.search('(する|すること)?。?$',s) and v else 0))
    return out
S={t:o for t,x in P.items() if not SEX.search(t) for o in [senses2(x)] if o}
wag=collections.defaultdict(list)
for t,x in P.items():
    for k in re.findall(r'\{\{wagokanji of\|([^}|]*)',x): wag[t].append(k)
cnt=collections.Counter(k for v in wag.values() for k in v)
REF=re.compile(r'^(?:→|「|『|「)?([ぁ-んァ-ヴー一-龠々]{1,14})(?:」|』)?(?:（[^）]*）)?(を参照|参照|の漢字表記|の別表記|の表記ゆれ|の異表記|の学術的表記|の旧表記|の誤表記|の旧字体表記|の新字体表記)[。.]?$')
kan=lambda t:set(re.findall('['+KJ+']',t))
def pick(t,k,seen=()):
    if k in seen or k not in S: return []
    a=S[k]; c=kan(t)
    r=[o for o in a if c and o[1] and c<=kan(o[1])]
    if r: return [o for o in r]
    r=[o for o in a if not o[1] and c and c<=kan(o[2])]
    if r: return r
    if not c or (cnt[k]<=1 and not any(kan(o[1]) or kan(o[2]) for o in a)) or kan(k): return a
    return []
def res(t,seen=()):
    if t in seen: return []
    o=S.get(t); 
    if o:
        f=o[0][0]; m=REF.match(f)
        if m:
            q=pick(t,m.group(1)) ; q2=[x[0] for x in q if not REF.match(x[0])]
            if q2: return q2
            q=res(m.group(1),seen+(t,)) if m.group(1)!=t and (kan(m.group(1)) or not kan(t)) else []
            if q: return q
            return []
        n=[x for x in o if not x[3]]; v=[x for x in o if x[3]]
        if n and v and re.search('noun|名詞',''.join(x[2] for x in n)) and not re.search('[うくぐすつぬぶむる]$',t): o=n
        return [x[0] for x in o if not REF.match(x[0])]
    for k in wag.get(t,[]):
        q=[x[0] for x in pick(t,k) if not REF.match(x[0])]
        if q: return q
    return []
R={}
for t in P:
    if SEX.search(t): continue
    q=res(t)
    if q: R[t]=q
for t,k in red.items():
    k=k.split('#')[0]
    if t not in R and k in R and re.fullmatch('['+KJ+'〆ヶぁ-んァ-ヴー]{2,14}',t): R[t]=R[k]
def fmt(q):
    q=q[:5]; out=[]; n=0
    for s in q:
        if len(s)>110:
            p=s[:110].rfind('。'); s=s[:p+1] if p>12 else s[:108].rstrip('、')+'…'
        if out and n+len(s)>150: break
        out.append(s); n+=len(s)
    return out[0] if len(out)==1 else ''.join('①②③④⑤'[i]+s for i,s in enumerate(out))
F={t:fmt(q) for t,q in R.items() if not re.match('(漢字の)?部首|「.」の(漢字表記|別)',q[0])}
json.dump(F,open('F.json','w'),ensure_ascii=False)
print(len(F),sum(map(len,F.values())))
jm=[j['k'] for j in json.load(open('/home/claude/sensei/jm.json'))]
mis=[k for k in jm if k not in F]; print('よく使う言葉',len(jm),'意味あり',len(jm)-len(mis)); import random; random.seed(1); print(' '.join(random.sample(mis,150)))
