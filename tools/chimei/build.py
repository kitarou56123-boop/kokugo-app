import csv,gzip,json,re,collections,os
app=json.load(open('/home/claude/chimei/app.json'))
CITIES=app['cities']
def kh(s): return ''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
def has_kan(s): return re.search(r'[\u3400-\u9fff\uf900-\ufaff々]',s) is not None
NUMK='〇一二三四五六七八九十百'
ent=collections.defaultdict(set)  # city -> {(K,R)}
for l in gzip.decompress(open('/home/claude/kokugo-app/places-1.bin','rb').read()).decode().split('\n'):
  p=l.split('\t')
  if len(p)<3: continue
  K,R,cs=p
  if re.search(r'[0-9０-９]',K+R): continue
  for c in cs.split(','):
    if c.isdigit() and int(c)<len(CITIES): ent[CITIES[int(c)]].add((K,R))
for x in csv.reader(open('/home/claude/chimei/src/geo.csv')):
  if x[0]=='都道府県コード': continue
  K=re.sub('^大?字','',x[8]); R=kh(x[9]).strip()
  K=re.sub('['+NUMK+']+丁目$','',K); R=re.sub(r'\s*[0-9]+$','',R)
  if not K or not R or re.search(r'[0-9\s、\-]',R) or re.search(r'[0-9０-９]',K): continue
  ent[x[1]+x[5]].add((K,R))
def plaus(K,R):
  if not K or not R: return False
  if not has_kan(K): return False
  if not re.fullmatch('[ぁ-ゖー]+',R): return False
  if R[0] in 'ゃゅょっんぁぃぅぇぉーゎ': return False
  nk=len(K)
  if len(R)<nk or len(R)>6*nk+1: return False
  pos=0
  for c in K:
    if 'ぁ'<=c<='ゖ':
      j=R.find(c,pos)
      if j<0: return False
      pos=j+1
  return True
KR=json.load(open('/home/claude/chimei/kread.json'))
DK=dict(zip('かきくけこさしすせそたちつてとはひふへほはひふへほ','がぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ'))
SPEC={'ノ':['の'],'ケ':['け','が','か'],'ヶ':['け','が','か'],'ツ':['つ'],'之':['の','し'],'ガ':['が']}
def rds(ch):
  if ch in SPEC: return SPEC[ch]
  if 'ぁ'<=ch<='ゖ': return [ch]
  if 'ァ'<=ch<='ヶ': return [chr(ord(ch)-0x60)]
  return KR.get(ch)
def var_start(r):
  out={r}
  if r and r[0] in DK: out.add(DK[r[0]]+r[1:])
  return out
def ok_start(K,R):
  ch=K[0]
  if ch=='々': return True
  rs=rds(ch)
  if not rs: return True
  for rd in rs:
    for v in var_start(rd):
      if R.startswith(v) or R.startswith(v[:1]): return True
  return False
def ok_end(K,R):
  ch=K[-1]
  if ch=='々': return True
  rs=rds(ch)
  if not rs: return True
  for rd in rs:
    for v in var_start(rd)|{x[:-1]+'っ' for x in var_start(rd) if len(x)>=2}:
      if R.endswith(v) or R.endswith(v[-1:]) : return True
  return False
import unicodedata
def nz(x):
  x=unicodedata.normalize('NFD',x).replace('\u3099','').replace('\u309a','')
  return unicodedata.normalize('NFC',x).translate(str.maketrans('ぁぃぅぇぉっゃゅょゎ','あいうえおつやゆよわ'))
U2I=dict(zip('うくすつぬふむゆる','いきしちにひみいり'))
def forms(ch):
  rs=rds(ch)
  if rs is None: return None
  out=set()
  for r in rs:
    out.add(r)
    if len(r)>=2 and r[-1]=='る': out.add(r[:-1])
    if len(r)>=2 and r[-1] in U2I: out.add(r[:-1]+U2I[r[-1]])
    if len(r)>=2 and r[-1] in 'つちくき': out.add(r[:-1]+'っ')
  return {nz(x) for x in out if x}
def strong_end(K,R):
  f=forms(K[-1]); 
  if f is None or K[-1]=='々': return True
  R=nz(R); return any(R.endswith(x) for x in f)
def ok_end(K,R):
  f=forms(K[-1])
  if f is None or K[-1]=='々': return True
  R=nz(R); return any(R.endswith(x) or R.endswith(x[-1]) for x in f)
def ok_start(K,R):
  f=forms(K[0])
  if f is None or K[0]=='々': return True
  R=nz(R); return any(R.startswith(x) or R.startswith(x[0]) for x in f)
def ok_split(A,a,B,b):
  if ok_end(A,a) and ok_start(B,b): return True
  return strong_end(A,a) and len(A)>=2 and strong_end(A[-1],a) and True and len(a)>=2
def lcp(a):
  s=min(a); t=max(a); i=0
  while i<len(s) and s[i]==t[i]: i+=1
  return s[:i]
out=collections.defaultdict(lambda: collections.defaultdict(set))  # K->R->{city}
sup=collections.Counter()
def emit(K,R,c,w=1,trust=False):
  if (trust and has_kan(K) and re.fullmatch('[ぁ-ゖー]+',R)) or plaus(K,R): out[K][R].add(c); sup[(K,R)]+=w
def decompose(items,c,depth=0):
  # items: set of (K,R)
  if depth>3 or len(items)<2: return
  # prefix groups
  by=collections.defaultdict(list)
  for K,R in items:
    for i in range(1,len(K)): by[K[:i]].append((K,R))
  newitems=set()
  for A,g in by.items():
    if len(g)<2 or len(A)<2: continue
    nxt={K[len(A)] for K,R in g}
    if len(nxt)<2: continue
    a=lcp([R for K,R in g])
    if not plaus(A,a): continue
    # the parent prefix must have shorter reading (boundary sanity)
    rem=[(K[len(A):],R[len(a):]) for K,R in g]
    if not all(plaus(k,r) or not has_kan(k) for k,r in rem): continue
    if not all(ok_split(A,a,k,r) for k,r in rem if k): continue
    if len(nxt)==2 and len(g)==2:
      # weak evidence: require both remainders >=1 kanji and reading starts differ
      if rem[0][1][:1]==rem[1][1][:1]: continue
    emit(A,a,c)
    for k,r in rem:
      emit(k,r,c); newitems.add((k,r))
  # suffix groups
  bs=collections.defaultdict(list)
  for K,R in items:
    for i in range(1,len(K)): bs[K[-i:]].append((K,R))
  for B,g in bs.items():
    if len(g)<3: continue
    prv={K[-len(B)-1] for K,R in g}
    if len(prv)<3: continue
    b=lcp([R[::-1] for K,R in g])[::-1]
    if not plaus(B,b): continue
    rem=[(K[:-len(B)],R[:-len(b)]) for K,R in g]
    if not all(plaus(k,r) or not has_kan(k) for k,r in rem): continue
    if not all(ok_split(k,r,B,b) for k,r in rem if k): continue
    emit(B,b,c)
    for k,r in rem: emit(k,r,c); newitems.add((k,r))
  decompose(newitems-items,c,depth+1)
DIR={'東':['ひがし'],'西':['にし'],'南':['みなみ'],'北':['きた'],'上':['かみ'],'下':['しも'],'中':['なか'],'新':['しん'],'本':['ほん'],'元':['もと'],'奥':['おく'],'大':['おお'],'小':['こ','お'],'内':['うち'],'外':['そと'],'前':['まえ'],'後':['うしろ']}
GEN_SUF={'町':['ちょう','まち'],'村':['むら','そん'],'区':['く']}
for c,items in ent.items():
  for K,R in items: emit(K,R,c,5,True)
  decompose(items,c)
# muni
for k,rr,area,t in app['muni']:
  emit(k,rr,k if t=='p' else area,5,True)
  if t!='p' and len(k)>=3:
    for s in {'市':['し'],'区':['く'],'町':['まち','ちょう'],'村':['むら','そん']}.get(k[-1],[]):
      if rr.endswith(s): emit(k[:-1],rr[:-len(s)],area); break
for K in list(out):
  i=K.find('郡')
  if 0<i<len(K)-1:
    A,B=K[:i+1],K[i+1:]
    for R in list(out[K]):
      for b in list(out.get(B,{})):
        if R.endswith(b) and len(R)>len(b)+2 and R[:-len(b)].endswith('ぐん'):
          for c in list(out[K][R]):
            emit(A,R[:-len(b)],c,3); emit(A[:-1],R[:-len(b)-2],c,3)
# strip 町/村 suffix of derived words (郷ノ浦町 -> 郷ノ浦)
for K in list(out):
  for R in list(out[K]):
    for s,rs in GEN_SUF.items():
      if K.endswith(s) and len(K)>=3:
        for x in rs:
          if R.endswith(x):
            for c in list(out[K][R]): emit(K[:-1],R[:-len(x)],c,sup[(K,R)],sup[(K,R)]>=5)
for K in list(out):
  if len(K)<3: continue
  for R in list(out[K]):
    for d,rs in DIR.items():
      for x in rs:
        if K.startswith(d) and R.startswith(x) and d not in '大小内外前後':
          for c in list(out[K][R]): emit(K[1:],R[len(x):],c,0.5)
        if K.endswith(d) and R.endswith(x) and d in '東西南北上下中新本':
          for c in list(out[K][R]): emit(K[:-1],R[:-len(x)],c,0.5)
for K in list(out):
  for k2,r2 in [(K,R) for R in out[K]]:
    pass
json.dump({f'{K}\t{R}':v for (K,R),v in sup.items()},open('/home/claude/chimei/sup.json','w'),ensure_ascii=False)
BADSTART=set('町村区郡丁ノケヶが之のツ条番々')
for K in list(out):
  if K[0] in BADSTART or K.startswith('ちょう'):
    del out[K]; continue
  if len(K)==1:
    for R in list(out[K]):
      if sup[(K,R)]<2: del out[K][R]
    if not out[K]: del out[K]
print('words',len(out),'pairs',sum(len(v) for v in out.values()))
json.dump({K:{R:sorted(v) for R,v in d.items()} for K,d in out.items()},open('/home/claude/chimei/places.json','w'),ensure_ascii=False)
