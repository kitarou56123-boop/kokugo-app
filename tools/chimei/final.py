import json,csv,gzip,collections,re
P=json.load(open('places.json')); S=json.load(open('sup.json'))
app=json.load(open('app.json'))
cities=set(app['cities'])|{a+k for k,r,a,t in app['muni'] if t!='p'}
prefs=[k for k,r,a,t in app['muni'] if t=='p']
PREF={}
import itertools
order=['北海道','青森県','岩手県','宮城県','秋田県','山形県','福島県','茨城県','栃木県','群馬県','埼玉県','千葉県','東京都','神奈川県','新潟県','富山県','石川県','福井県','山梨県','長野県','岐阜県','静岡県','愛知県','三重県','滋賀県','京都府','大阪府','兵庫県','奈良県','和歌山県','鳥取県','島根県','岡山県','広島県','山口県','徳島県','香川県','愛媛県','高知県','福岡県','佐賀県','長崎県','熊本県','大分県','宮崎県','鹿児島県','沖縄県']
cl=sorted(cities,key=len,reverse=True)
def loc(pref,addr):
  a=addr if addr.startswith(pref) else pref+addr
  for c in cl:
    if a.startswith(c): return c
  return pref
W=collections.defaultdict(lambda: collections.defaultdict(lambda:[0,set(),set()]))  # K->R->[score,kinds,locs]
for K,d in P.items():
  for R,locs in d.items():
    e=W[K][R]; e[0]+=S.get(K+'\t'+R,1); e[1].add('p'); e[2].update(locs)
seen=set()
for f,closedset in [('src/out_main_station.csv',False),('src/out_extra_station.csv',True)]:
  for r in csv.DictReader(open(f)):
    K=r['original_name'].strip(); R=r['name_kana'].strip()
    if not K or not R or not re.fullmatch('[ぁ-ゖー]+',R): continue
    key=(K,R,r['code'])
    if key in seen: continue
    seen.add(key)
    closed = r['closed']=='1'
    e=W[K][R]; e[0]+= 4 if closed else 20; e[1].add('x' if closed else 's'); e[2].add(loc(order[int(r['prefecture'])-1],r['address']))
# 国土地理院 電子国土基本図（地名情報）居住地名・自然地名（ver.6.0、/home/claude/gsi の jsonl）
import os
NUM='〇一二三四五六七八九十百'
def okR(R): return re.fullmatch('[ぁ-ゖゔー]+',R) is not None
grid=collections.defaultdict(collections.Counter)
for x in csv.reader(open('src/geo.csv')):
  try: grid[(int(float(x[12])*20),int(float(x[13])*20))][x[1]+x[5]]+=1
  except: pass
def near(lng,lat):
  a,b=int(lat*20),int(lng*20)
  for rr in range(0,4):
    c=collections.Counter()
    for da in range(-rr,rr+1):
      for db in range(-rr,rr+1): c.update(grid.get((a+da,b+db),{}))
    if c: return c.most_common(1)[0][0]
  return ''
for fn,kind in [('/home/claude/gsi/experimental_nrpt.jsonl','r'),('/home/claude/gsi/experimental_nnfpt.jsonl','n')]:
  if not os.path.exists(fn): continue
  for l in open(fn):
    p=json.loads(l)
    if p.get('gaijiFlg')=='1': continue
    loc=(p.get('preName','')+p.get('citName','').replace('　','').replace(' ','')) if kind=='r' else near(*p['_c'])
    for K,R in [(p.get('name',''),p.get('kana','')),(p.get('Aname',''),p.get('Akana',''))]:
      K=K.strip(); R=R.strip()
      if not K or not R: continue
      K2=re.sub('['+NUM+']+丁目$','',K); 
      if K2!=K: K=K2; R=re.sub('(いっ|に|さん|よん|ご|ろく|なな|はっ|きゅう|じゅう|じゅっ)+ちょうめ$','',R)
      if not K or not okR(R) or not re.search(r'[\u3400-\u9fff\uf900-\ufaff々]',K): continue
      e=W[K][R]; e[0]+=6; e[1].add('p')
      if loc: e[2].add(loc)
# 地名集日本（国土地理院、sorami/gazetter-of-japan）：山・川・湖・島・岬・海など約4,000
for r in csv.DictReader(open('src/gaz.csv')):
  K=r['kanji'].strip(); R=r['kana'].strip()
  if not K or not re.fullmatch('[ぁ-ゖー]+',R) or r['class'] in ('Undersea feature',): continue
  e=W[K][R]; e[0]+=8; e[1].add('p')
for ln,l in enumerate(open('extra.txt')):
  p=l.rstrip('\n').split('\t')
  if len(p)<4: continue
  K,R,w,k=p
  e=W[K][R]; e[0]+=1000+ln*50; e[1].update(k); e[1].add('e'); 
  if w: e[2].add(w)
LOC=sorted({x for K in W for R in W[K] for x in W[K][R][2]})
li={x:i for i,x in enumerate(LOC)}
lines=[]
for K in sorted(W):
  if not re.search(r'[\u3400-\u9fff\uf900-\ufaff々ヶ]',K): continue
  for R,(sc,kd,ls) in sorted(W[K].items(),key=lambda t:-t[1][0]):
    kd=''.join(sorted(kd,key='sxpnN'.index)) if all(c in 'sxpnN' for c in kd) else ''.join(sorted(kd))
    ll=sorted(ls,key=lambda x:x)
    lines.append(f"{K}\t{R}\t{kd}\t{','.join(str(li[x]) for x in ll[:4])}{'+' if len(ll)>4 else ''}")
txt='#'+'|'.join(LOC)+'\n'+'\n'.join(lines)+'\n'
open('chimei.txt','w').write(txt)
gz=gzip.compress(txt.encode(),9,mtime=0)
open('/home/claude/kokugo-app/chimei-5.bin','wb').write(gz)
print(len(lines),len(LOC),len(txt)//1024,'KB',len(gz)//1024,'KB gz', len({l.split('\t')[0] for l in lines}),'words')
