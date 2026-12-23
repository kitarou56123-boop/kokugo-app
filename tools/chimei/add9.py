# バス停の名前から地名・地元の呼び名を選んで chimei-8.bin に足し chimei-9.bin に（ver.6.23）
# 使い方：bus_fetch.py・bus_parse.py で stops.json を作ってから  python3 add9.py 前.bin 後.bin stops.json geo.csv
import gzip,json,re,sys,csv,math,collections
old,new,stops,geo=sys.argv[1:5]
H=open('../../index.html').read()
def js(n):
  m=re.search(n+r'\s*=\s*(?:new Map\()?("(?:[^"\\]|\\.)*")',H); return json.loads(m.group(1))
kh=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
KR=collections.defaultdict(set)
for l in js('const RAW').split('\n'):
  p=l.split('\t')
  if len(p)<5: continue
  for r in (p[3]+','+p[4]).split(','):
    r=kh(r).replace('-','').strip()
    if r: KR[p[0]]|={r.split('.')[0],r.replace('.','')}
for l in js('const NANORI').split('\n'):
  p=l.split('\t')
  if len(p)>1: KR[p[0]]|={kh(x) for x in p[1].split(',') if x}
DK=dict(zip('かきくけこさしすせそたちつてとはひふへほ','がぎぐげござじずぜぞだぢづでどばびぶべぼ')); PK=dict(zip('はひふへほ','ぱぴぷぺぽ')); ZZ={'ぢ':'じ','づ':'ず'}
SP={'ノ':{'の'},'ケ':{'け','が','か'},'ヶ':{'け','が','か'},'ヵ':{'か'},'ツ':{'つ','っ'},'ッ':{'つ','っ'},'之':{'の','し','これ'},'ガ':{'が'}}
nz=lambda s:s.replace('ぢ','じ').replace('づ','ず').replace('ー','')
def var(r):
  o={r}
  if r[0] in DK:o.add(DK[r[0]]+r[1:])
  if r[0] in PK:o.add(PK[r[0]]+r[1:])
  o|={x[:-1]+'っ' for x in o if len(x)>1 and x[-1] in 'つちくき'}
  o|={x[:-1]+'ん' for x in o if len(x)>1 and x[-1] in 'みにむぬ'}
  o|={x[:-1] for x in list(o) if len(x)>2 and x[-1] in 'きうくりいしるつちむす'}   # 送りがな・音の省略
  return {nz(x) for x in o}
def align(K,R):
  R=nz(R); S={0}; prev=None
  for i,c in enumerate(K):
    if c=='々' and prev: rs=prev
    elif 'ぁ'<=c<='ゖ': rs={nz(c)}
    elif c in SP: rs=SP[c]
    elif 'ァ'<=c<='ヺ': rs={nz(kh(c))}
    elif c=='ー': continue
    elif c in KR: rs=set().union(*[var(r) for r in KR[c]])
    else: return None
    T=set()
    for s in S:
      for r in rs:
        if r and R.startswith(r,s): T.add(s+len(r))
        if i and R[s:s+1] in('の','が','つ') and R.startswith(r,s+1): T.add(s+1+len(r))
    S=T; prev=rs
    if not S: return False
  return len(R) in S
L=gzip.open(old,'rt').read().rstrip('\n').split('\n'); loc=L[0][1:].split('|'); li={x:i for i,x in enumerate(loc)}
D=collections.OrderedDict()
for x in L[1:]:
  w,r,k,l=x.split('\t'); D.setdefault(w,[]).append([r,k,l])
Y={}
for f in('yomi-2.bin',):
  for x in gzip.open('../../'+f,'rt').read().split('\n'):
    p=x.split('|')
    if len(p)>1 and not (len(p)>2 and p[2]): Y[p[0]]=p[1].split(',')
G=collections.defaultdict(list)
for r in csv.reader(open(geo)):
  try: la,lo=float(r[11+1]),float(r[13])
  except Exception: continue
  G[int(la*50),int(lo*50)].append((la,lo,r[1]+r[5]))
def city(la,lo):
  a,b=int(la*50),int(lo*50)
  for d in(1,3,6):
    c=[p for i in range(a-d,a+d+1) for j in range(b-d,b+d+1) for p in G.get((i,j),())]
    if c: return min(c,key=lambda p:(p[0]-la)**2+((p[1]-lo)*.82)**2)[2]
  return None
# 名前の後ろに付く物。(字,読み) を外す。施設は、地名に付くことが多い公の物だけ前を地名の候補にする
OFF=[('前','まえ'),('入口','いりぐち'),('入り口','いりぐち'),('口','ぐち'),('口','くち'),('上','うえ'),('下','した'),('中央','ちゅうおう'),('東','ひがし'),('西','にし'),('南','みなみ'),('北','きた'),('角','かど'),('終点','しゅうてん'),('公園','こうえん')]
PUB=[('公民館','こうみんかん'),('小学校','しょうがっこう'),('中学校','ちゅうがっこう'),('小学校','しょうがくこう'),('郵便局','ゆうびんきょく'),('支所','ししょ'),('出張所','しゅっちょうじょ'),('集会所','しゅうかいしょ'),('集会所','しゅうかいじょ'),('自治会館','じちかいかん'),('農協','のうきょう'),('団地','だんち'),('公会堂','こうかいどう'),('駐在所','ちゅうざいしょ'),('駐在所','ちゅうざいじょ'),('住宅','じゅうたく'),('保育所','ほいくしょ'),('保育園','ほいくえん'),('バス停','ばすてい'),('車庫','しゃこ')]
FAC=re.compile('[①-⑳ｦ-ﾟ＜＞]|病院|医院|内科|外科|整形|美容|理容|金庫|法務|石油|商店|町内会|養生|三叉路|十字路|大通|地区$|[市県町村]営|窯業|連絡所|公会堂|集落|旧道|方面|フリー|汽船|遊園|水車|城跡|会館|体育|工務|建設|運送|自動車|タクシー|食堂|酒店|薬品|本部|局$|館$|館下|社前|旧.*屋|グループ|クラブ|病院|医院|診療|クリニック|薬局|歯科|学校|小学|中学|高校|高専|大学|学園|短大|キャンパス|校前|小前|中前|保育|幼稚|こども園|児童|郵便|役所|役場|庁舎|支所|公民館|会館|センター|ホール|図書|美術|博物|記念|資料館|体育|球場|競技|運動|プール|グラウンド|グランド|公園|広場|店|ストア|スーパー|マート|モール|プラザ|イオン|銀行|信金|農協|ＪＡ|JA|会社|工業|工場|製作|電機|製薬|本社|営業所|車庫|ターミナル|バスセンター|駅|空港|ホテル|旅館|温泉|荘|苑|園前|の里|の家|の湯|ホーム|施設|福祉|保健|老人|デイ|ケア|消防|警察|交番|駐在|裁判|税務|県庁|刑務|自衛|駐屯|基地|事務所|出張所|集会|住宅|マンション|ハイツ|神社|神宮|天満宮|八幡宮|稲荷|寺前|寺$|観音|地蔵|教会|墓|霊園|斎場|葬|交差点|ＩＣ|IC$|インター|パーキング|駐車|サービスエリア|道の駅|高速|国道|県道|バス|停留|仮設|臨時|降車|乗車|のりば|乗り場|番地|号線|号棟|番$|組$|班$|集荷|選果|加工|市場|港$|桟橋|ダム|浄水|水源|発電|変電|処理|研究|試験|技術|専門|訓練|文化|交流|スポーツ|総合|公社|組合|株式|新聞|放送|電力|ガス|NTT|宅$|様$|踏切|歩道|信号|ポンプ|橋前|ゴルフ|スキー|キャンプ|牧場|農園|自治|コミュニ|中継|分岐|折返|別れ|丁目|条|線$|第[0-9一二三四五六七八九十]')
def loose(K,R,ex):
  # 漢字からは読めない地元の読み（神母の木＝いげのき・恵曇＝えとも）：続いた1〜2字だけ合わない物は残す。前の読み＋別の言葉（平野＝ひらのちく）は入力の間違い
  if any(R!=x and R.startswith(x) and len(R)-len(x)>=2 for x in ex) or len(R)>3*len(K)+1 or len(R)<len(K): return False
  if re.search('(みなみ|ひがし|にし|きた|まえ|ぐち|ちく|だんち|しょ|えき)$',R) and not re.search('[南東西北前口区地所駅]$',K): return False
  if re.search('[ぁ-ゖァ-ヺ]',K) and [c for c in K if 'ぁ'<=c<='ゖ' and c not in R]: return False
  for n in(1,2):
    for i in range(len(K)-n+1):
      a,b=K[:i],K[i+n:]
      for s in range(len(R)+1):
        for t in range(s+1,min(len(R),s+(3 if n==1 else 5))+1):
          if (align(a,R[:s]) if a else s==0) and (align(b,R[t:]) if b else t==len(R)): return True
  return False
C=collections.defaultdict(lambda:[set(),collections.Counter(),False])   # (字,読み)->[配信元, 市町村, 名前そのまま]
drop=collections.Counter(); sus=[]
KAN=re.compile('[㐀-鿿々]')
for nm,r,la,lo,fd in json.load(open(stops)):
  if not r: drop['読みなし']+=1; continue
  nm=re.sub(r'[（(［\[〔【].*$','',nm).strip(); nm=re.split(r'[\s　・／/~〜～:：]',nm)[0]; r=re.sub(r'[（(［\[〔【].*$','',r).strip(); r=re.split(r'[\s・/~〜:]',r)[0]
  m=re.match('^(.*?[^一二三四五六七八九十0-9０-９])[一二三四五六七八九十0-9０-９]+丁目.*$',nm); rr=re.match('^(.*?)(いっ|に|さん|よん|ご|ろく|なな|はっ|はち|きゅう|じゅっ|じゅう|[0-9]+)+ちょうめ.*$',r)
  if m and rr: nm,r=m.group(1),rr.group(1)
  if not KAN.search(nm) or not re.fullmatch('[ぁ-ゖー]+',r) or re.search('[A-Za-z0-9Ａ-Ｚ０-９]',nm): drop['字以外']+=1; continue
  cand=[(nm,r,True)]; a,b=nm,r
  for _ in range(3):
    hit=False
    for s,y in OFF[:3]+PUB:
      if a.endswith(s) and b.endswith(y) and len(a)-len(s)>=2: a,b=a[:-len(s)],b[:-len(y)]; cand.append((a,b,False)); hit=True; break
    if not hit: break
  ct=None
  for w,y,raw in cand:
    if FAC.search(w) or w.endswith('前') and len(w)>2 or w.endswith('入口') or not 2<=len(w)<=8 or not KAN.search(w): drop['施設など']+=1; continue
    ct=ct or city(la,lo); e=C[w,y]; e[0].add(fd); e[2]|=raw
    if ct: e[1][ct]+=1
pref=lambda c:re.match('(北海道|東京都|京都府|大阪府|.{2,3}県)',c).group(1)
nw=nl=nr=0; NEW=[]; bw=collections.defaultdict(list)
for (w,r),e in C.items(): bw[w].append((len(e[0]),r,e))
for w,v in bw.items():
  v.sort(key=lambda x:(-x[0],x[1])); ex=D.get(w,[])
  for n,r,e in v:
    t=next((x for x in ex if nz(x[0])==nz(r)),None); ids=[li[c] for c,_ in e[1].most_common() if c in li]
    if t:   # もうある読み：場所だけ足す
      have=[int(i) for i in t[2].replace('+','').split(',') if i]; plus='+' in t[2]; add=[]
      for i in ids:
        if i in have+add: continue
        full=len(have)+len(add)>=4
        if full and (len(have)+len(add)>=8 or pref(loc[i]) in {pref(loc[j]) for j in have+add}): plus=True; continue
        add.append(i)
      if add or plus!=('+' in t[2]): t[2]=','.join(map(str,have+add))+('+' if plus else ''); nl+=bool(add)
      continue
    ok=align(w,r)
    lo=ok is not True and n<2 and loose(w,r,[x[0] for x in ex]); LO=globals().setdefault('LO',[]); lo and LO.append((w,r))
    if ok is not True and n<2 and not lo: sus.append((w,r,sorted(e[1])[:1],[x[0] for x in ex][:2])); continue
    if any(w.endswith(s) and r.endswith(y) and any(nz(x[0])==nz(r[:-len(y)]) for x in D.get(w[:-len(s)],[])) for s,y in OFF+PUB+[('下','しも'),('上','かみ'),('中','なか')]): drop['前の地名だけで読める']+=1; continue
    if not ex and w in Y and r in Y[w]: drop['ふつうの言葉']+=1; continue
    if w in Y and not ex and not re.search('町|村|台|丘|坂|谷|沢|川|野|原|山|島|崎|浦|田|津|浜|瀬|越|峠',w): drop['ふつうの言葉']+=1; continue
    D.setdefault(w,[]).append([r,'b',','.join(map(str,ids[:4]))+('+' if len(ids)>4 else '')]); nw+=not ex; nr+=bool(ex); NEW.append((w,r,e[2],n)); ex=D[w]
# 教わった地名（住所でも駅でもない）
for l in open('local.txt'):
  p=l.split()
  if len(p)<3: continue
  w,r,c=p; i=str(li[c]); t=next((x for x in D.get(w,[]) if x[0]==r),None)
  if t is None: D.setdefault(w,[]).append([r,'p',i])
  elif i not in t[2].replace('+','').split(','): t[2]=i+(','+t[2] if t[2] else '')
open(new,'wb').write(gzip.compress(('\n'.join([L[0]]+['\t'.join([w]+x) for w,v in D.items() for x in v])+'\n').encode(),9,mtime=0))
print('新しい字',nw,'新しい読み',nr,'場所を足した',nl,'あやしいので外した',len(sus),dict(drop))
import random; random.seed(5)
print('読めない読み',len(LO),random.sample(LO,60)); print('新',[a[:2] for a in random.sample(NEW,90)]); print('新しい読み',[ (a,b,[x[0] for x in D[a]][:3]) for a,b,_,_ in random.sample([n for n in NEW if len(D[n[0]])>1],40)]); print('外',random.sample(sus,70))
json.dump(NEW,open('/tmp/new9.json','w'),ensure_ascii=False); json.dump(sus,open('/tmp/sus9.json','w'),ensure_ascii=False)
