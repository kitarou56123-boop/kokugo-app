import sqlite3,csv,re,json,collections
c=sqlite3.connect('/home/claude/benkyo/jam.db')
def hira(s): return ''.join(chr(ord(x)-96) if 'ァ'<=x<='ヶ' else x for x in s)
R=collections.defaultdict(set); ON=collections.defaultdict(list); KU=collections.defaultdict(list); idc=dict(c.execute('select id,literal from character'))
rg=dict(c.execute('select id,cid from rm_group')) if 0 else None
cols=[d[1] for d in c.execute('pragma table_info(reading)')]; cg=[d[1] for d in c.execute('pragma table_info(rm_group)')]
g2c={r[0]:r[1] for r in c.execute('select * from rm_group')}
for r in c.execute("select * from reading where r_type in('ja_on','ja_kun')"):
  ch=idc.get(g2c.get(r[0],r[0])); 
  if not ch: continue
  v=hira(r[2]).replace('-',''); 
  R[ch].add(v.split('.')[0]); R[ch].add(v.replace('.','')); (ON if r[1]=='ja_on' else KU)[ch].append(v.split('.')[0])
DK=dict(zip('かきくけこさしすせそたちつてとはひふへほ','がぎぐげござじずぜぞだぢづでどばびぶべぼ')); HP=dict(zip('はひふへほ','ぱぴぷぺぽ'))
def vs(ch,first,last):
  o=set()
  for r in R[ch]:
    if not r: continue
    X={r}
    if not first:
      if r[0] in DK: X.add(DK[r[0]]+r[1:])
      if r[0] in HP: X.add(HP[r[0]]+r[1:])
      if r[0]=='ち': X.add('じ'+r[1:])
      if r[0]=='つ': X.add('ず'+r[1:])
    if not last:
      for x in list(X):
        if len(x)>1 and x[-1] in 'つくちきう': X.add(x[:-1]+'っ')
        if len(x)>1: X.add(x[:-1]+{'い':'い'}.get(x[-1],x[-1]))
        e=x[-1]; T={'え':'あ','け':'か','げ':'が','せ':'さ','ぜ':'ざ','て':'た','で':'だ','ね':'な','へ':'は','べ':'ば','め':'ま','れ':'ら'}
        if e in T: X.add(x[:-1]+T[e])
    o|=X
  # 動詞の連用形
  for r in list(o):
    T=dict(zip('うくぐすつぬぶむる','いきぎしちにびみり'))
    if len(r)>1 and r[-1] in T: o.add(r[:-1]+T[r[-1]]); 
    if len(r)>1 and r[-1]=='る': o.add(r[:-1])
  return o
def reg(w,y):
  w=[w[i-1] if x=='々' and i else x for i,x in enumerate(w)]; n=len(w)
  S={0}
  for i,ch in enumerate(w):
    N=set()
    for p in S:
      for v in (vs(ch,i==0,i==n-1) if not re.match('[ぁ-んァ-ヶ]',ch) else ({'が','か','け'} if ch in'ヶケ' else {hira(ch)})):
        if v and y.startswith(v,p): N.add(p+len(v))
        if ch=='ノ': pass
      if n>1 and i>0: 
        for v in vs(ch,False,i==n-1):
          for k in 'のがつ':
            if y.startswith(k+v,p): N.add(p+1+len(v))
    S=N
  return len(y) in S
if __name__=='__main__':
  P='x 北海道 青森県 岩手県 宮城県 秋田県 山形県 福島県 茨城県 栃木県 群馬県 埼玉県 千葉県 東京都 神奈川県 新潟県 富山県 石川県 福井県 山梨県 長野県 岐阜県 静岡県 愛知県 三重県 滋賀県 京都府 大阪府 兵庫県 奈良県 和歌山県 鳥取県 島根県 岡山県 広島県 山口県 徳島県 香川県 愛媛県 高知県 福岡県 佐賀県 長崎県 熊本県 大分県 宮崎県 鹿児島県 沖縄県'.split()
  o={}
  for r in csv.DictReader(open('db/out/main/station.csv',encoding='utf8')):
    n=re.sub(r'[(（].*','',r['original_name'] if 'original_name' in r else r['name']); y=r['name_kana']
    if not re.fullmatch('[一-鿿々]{1,4}',n): continue
    if reg(n,y): continue
    k=(n,y); o.setdefault(k,[set(),1]); o[k][0].add(P[int(r['prefecture'])]); o[k][1]&=int(r['closed']) if r['closed'].isdigit() else 0
  print(len(o),sum(1 for v in o.values() if not v[1])); json.dump([[a,b,sorted(v[0]),v[1]] for (a,b),v in o.items()],open('st.json','w'),ensure_ascii=False)
  print(' '.join(f'{a}={b}{"x" if v[1] else ""}{"" if len(v[0])==1 else len(v[0])}' for (a,b),v in o.items()))
