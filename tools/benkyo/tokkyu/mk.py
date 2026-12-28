# 特級（ver.8.26）の問題を作る：eki.txt・chi.txt・myo.txt（手で選んだ候補）→ データと照らして残った物だけ out.tsv
import csv,re,json,gzip,random,collections,sys,html
from yomi_reg import reg,R,ON,KU,hira
A='/home/claude/kokugo-app/'; ST='/home/claude/toku/db/out/main/station.csv'
P='x 北海道 青森県 岩手県 宮城県 秋田県 山形県 福島県 茨城県 栃木県 群馬県 埼玉県 千葉県 東京都 神奈川県 新潟県 富山県 石川県 福井県 山梨県 長野県 岐阜県 静岡県 愛知県 三重県 滋賀県 京都府 大阪府 兵庫県 奈良県 和歌山県 鳥取県 島根県 岡山県 広島県 山口県 徳島県 香川県 愛媛県 高知県 福岡県 佐賀県 長崎県 熊本県 大分県 宮崎県 鹿児島県 沖縄県'.split()
rd=lambda f:[x for l in open(f,encoding='utf8') if l[0]!='#' for x in l.split()]
BAD=set(rd('nozoku.txt')) if __import__('os').path.exists('nozoku.txt') else set()
BAD|=set(open('yasashii.txt',encoding='utf8').read().split())   # ver.8.31：有名で読めてしまう物（作り手：木っ端微塵にされてこそ特級）
C=collections.defaultdict(list); T=gzip.open(A+'chimei-9.bin','rt',encoding='utf8').read().split('\n'); LOC=T[0][1:].split('|')
for l in T[1:]:
  a=l.split('\t')
  if len(a)>3: C[a[0]].append((a[1],a[2],[LOC[int(i)] for i in re.findall(r'\d+',a[3])],'+' in a[3]))
N=collections.defaultdict(set)
for l in gzip.open(A+'names-1.bin','rt',encoding='utf8').read().split('\n'):
  a=l.split('|')
  if len(a)==3: 
    for y in re.split('[,、]',a[1]): N[a[0]].add(y)
city=lambda ad,p:(lambda s:p+(lambda m:m[1] if m else '')(re.match(r'((?:.{1,5}?郡.{1,6}?[町村])|(?:四日市市|廿日市市|野々市市|市川市|市原市|八日市場市|.{1,6}?市.{1,4}?区|.{1,6}?市|.{1,4}?区|.{1,6}?[町村]))',s)))(re.sub('^'+p,'',ad))
S=collections.defaultdict(list)
for r in csv.DictReader(open(ST,encoding='utf8')):
  n=re.sub(r'[(（].*','',r['original_name']); y=re.sub(r'[(（].*','',r['name_kana'])
  if r['closed']!='0': continue
  S[n].append((y,P[int(r['prefecture'])],city(r['address'],P[int(r['prefecture'])])))
nv=lambda s:s.translate(str.maketrans('がぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽっゃゅょ','かきくけこさしすせそたちつてとはひふへほはひふへほつやゆよ'))
Q=[]; lack=[]; seen=set()
def allr(w): return {x[0] for x in C.get(w,[])}|N.get(w,set())|{x[0] for x in S.get(w,[])}
def add(t,w,y,m):
  if (w,y) in seen: return   # 字も読みも同じ物は1つだけ
  if w+'='+y in BAD or w in BAD: return
  seen.add((w,y)); Q.append([t,w,y,m])
for x in rd('eki.txt'):
  ok=x.endswith('!'); w,_,want=x.rstrip('!').partition('='); H=[h for h in S.get(w,[]) if (not want or h[0]==want) and (ok or not reg(w,h[0]))]
  if not H: lack.append(('駅',x,S.get(w))); continue
  g=collections.defaultdict(list)
  for h in H: g[h[0]].append(h)
  if len(g)>1 and not want: lack.append(('駅の読みが2つ',x,H)); continue
  h=H[0]
  same={k[0] for k in S[w] if k[1]==h[1]}
  if len(same)>1: lack.append(('同じ県に別の読み',x,S[w])); continue
  add(h[1]+'の駅',w,h[0],h[2]+'の駅。')
E={(q[1],q[2]) for q in Q}
for x in dict.fromkeys(rd('chi.txt')):
  z,_,ken=x.partition('@'); ok=z.endswith('!') or bool(ken); w,_,want=z.rstrip('!').partition('=')
  H=[(h[0],[z for z in h[2] if not ken or z.startswith(ken)]) for h in C.get(w,[]) if (not want or h[0]==want) and (ok or not reg(w,h[0]))]
  H=[h for h in H if h[1] and (ken or (w,h[0]) not in E)]
  if not H: lack.append(('地名',x,[(h[0],h[1],h[2][:2]) for h in C.get(w,[])][:4])); continue
  if len(H)>1: lack.append(('地名2',x,[(h[0],h[1][:3]) for h in H][:5])); continue
  h=H[0]; loc=next((z for z in h[1] if len(z)>4),h[1][0]); p=re.match('北海道|東京都|京都府|大阪府|.{2,3}県',loc)[0]
  if any(nv(k[0])!=nv(h[0]) and k[0] not in ('とめ','とよま') and any(z.startswith(p) for z in k[2]) for k in C[w]): lack.append(('同じ県に別の読み',x,[(k[0],k[2][:3]) for k in C[w]])); continue
  if any(q[1]==w and q[2]==h[0] for q in Q): continue
  add(p+'の地名',w,h[0],loc+'の地名。')
s=open(A+'index.html',encoding='utf8').read(); k=s.index('const NAMENOTE=new Map(['); NOTE=dict(re.findall(r'\["([^"]+)","([^"]+)"\]',s[k:s.index(']);',k)]))
TA=set(rd('myo_tashika.txt'))
for x in dict.fromkeys(rd('myo_tashika.txt')+rd('myo.txt')):
  w,_,y=x.partition('=')
  if x not in TA and y not in N.get(w,()): lack.append(('名字',x,sorted(N.get(w,[]))[:6])); continue
  if x not in TA and reg(w,y): continue
  t=re.sub(r'^(とても)?珍しい名字(（[^）]*）)?。|^読み方の難しい名字。','',NOTE.get(w,'')); t={'一口':'京都府久御山町の地名でもある。「いちぐち」と読む名字もある。'}.get(w,t); add('名字',w,y,t or '難読の名字。')
# 選択肢：そのままの読み1つ＋ほかの難読の読みを借りた物2つ（答えだけが変わった読みに見えないように）
CT=collections.defaultdict(collections.Counter)
for l in gzip.open(A+'yomi-2.bin','rt',encoding='utf8'):
  w,_,y=l.rstrip('\n').partition('|'); y=y.split(',')[0]
  if not re.fullmatch('[一-鿿]{1,3}',w): continue
  def go(i,p,acc):
    if i==len(w): 
      if p==len(y): res.append(acc)
      return
    for v in set(ON[w[i]]+KU[w[i]]):
      if v and y.startswith(v,p): go(i+1,p+len(v),acc+[v])
  res=[]; go(0,0,[])
  if len(res)==1:
    for c,v in zip(w,res[0]): CT[c][v,v in ON[c]]+=1
def rds(c,on):
  t=[v for (v,o),n in CT[c].most_common() if o==on][:2] or [v for (v,o),n in CT[c].most_common(1)] or (ON[c][:1] if on else KU[c][:1]) or ON[c][:1] or KU[c][:1]
  return t or [hira(c) if c not in 'ノヶ' else {'ノ':'の','ヶ':'が'}[c]]
def lit(w):
  w=''.join(w[i-1] if c=='々' and i else c for i,c in enumerate(w)); o=[]
  for i in range(60):
    on=random.random()<.5; mix=random.random()<.25; o.append(''.join(random.choice(rds(c,(random.random()<.5) if mix else on)[:2 if random.random()<.3 else 1]) for c in w))
  return [v for v,_ in collections.Counter(o).most_common()]
out=[]
for q in Q:
  t,w,y,m=q; random.seed(w+y); no={nv(z) for z in allr(w)}|{nv(y)}
  l=[v for v in lit(w) if nv(v) not in no and abs(len(v)-len(y))<=3 and len(v)>1]; l=l[:3]
  D=[random.choice(l)] if l else []
  pool=[z for z in Q if z[0][-2:]==t[-2:] and nv(z[2]) not in no and abs(len(z[2])-len(y))<=1 and not set(z[1])&set(w) and z[2] not in {v for c in w for v in R[c]}]
  # 字の読みを1つでも含む物・同じ県を先に
  def sc(z): return random.random()+(1.2 if any(len(v)>1 and v in z[2] for c in w for v in R[c]) else 0)+(.5 if z[0]==t and t!='名字' else 0)+(.6 if z[2][-1]==y[-1] else 0)
  for z in sorted(pool,key=sc,reverse=True):
    if len(D)>=3: break
    if nv(z[2]) not in {nv(d) for d in D}: D.append(z[2])
  for d in (2,4,9):
    for z in sorted(Q,key=lambda z:random.random()):
      if len(D)<3 and z[0][-2:]==t[-2:] and abs(len(z[2])-len(y))<=d and nv(z[2]) not in no|{nv(x) for x in D}: D.append(z[2])
  assert len(D)==3,(q,D); out.append(q+[D])
if __name__=='__main__':
  open('out.tsv','w',encoding='utf8').write('\n'.join('\t'.join([a,w,y,'/'.join(D),m]) for a,w,y,m,D in out))
  sys.stderr.write(str(len(out))+'\n'); print(len(out),collections.Counter(a[-2:] for a,*_ in out)); 
  for x in lack: print(*x)

  # benkyo に足す：python3 mk.py もと.bin 新しい.bin
  if len(sys.argv)>2:
    L=[l for l in gzip.open(sys.argv[1],'rt',encoding='utf8').read().split('\n') if l and not l.startswith('c\t')]
    L+=['\t'.join(['c','10',w,y,a,'','/'.join(D),m]) for a,w,y,m,D in out]
    open(sys.argv[2],'wb').write(gzip.compress('\n'.join(L).encode(),9,mtime=0))
