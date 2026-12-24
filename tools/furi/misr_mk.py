# ver.7.4：読み取りエンジンが知らない・苦手な字の入った言葉を、いろいろな書体・大きさで読ませた答え（r/*.json）から「読み違い→正しい言葉」の表 MISR を作る
import json,re,gzip,glob,collections
D='/home/claude/kyu/r/'; A='/home/claude/kokugo-app/'
KN=set(); COMMON=set()
for f in('jm','jr'):
  for o in json.load(open(f'/home/claude/sensei/{f}.json')): KN.add(o['k']); (f=='jm') and COMMON.add(o['k'])
for f in('yomi-2.bin','yomix-1.bin','names-1.bin','chimei-9.bin','places-1.bin'):
  KN|=set(re.findall('[㐀-鿿々]{2,8}',gzip.open(A+f,'rt',encoding='utf8',errors='ignore').read()))
for f in('iryo','iryo2','iryo3','iryo4'):
  for l in open(A+f'tools/furi/{f}.txt'): COMMON.add(l.split(' ')[0])
C=collections.defaultdict(collections.Counter); P=collections.defaultdict(list)
for f in ('w_out','w_out2','v0','v1','t_out'):
  for c,L in json.load(open(D+f+'.json')).items():
    for w,raw,fx,p in L: raw=re.sub(r'\s','',raw); C[raw][w]+=1; P[raw].append(p)
JF=dict(zip('髓囊黃臟歷淚瘦巢內橫溫獸貓髮顏殼黑頰渴搔徵晚搜榖齡頹吞繡牆廢驛雞鱷曉衞俐皙篡儉','髄嚢黄臓歴涙痩巣内横温獣猫髪顔殻黒頬渇掻徴晩捜穀齢頽呑繍墻廃駅鶏鰐暁衛悧晳簒倹'))
out={}
for raw,ws in C.items():
  if raw in KN or not re.fullmatch('[㐀-鿿々]{2,6}',raw): continue
  if ''.join(JF.get(c,c) for c in raw) in KN: continue
  if re.search('[症癖癱癥癲癰癩瘉癒癡癃癗癬瘤癌癮]腫$',raw): continue
  w=max(ws,key=lambda x:(x in COMMON,ws[x])); o=[x for x in ws if x!=w and (x in COMMON)>=(w in COMMON)]
  if o or len(w)!=len(raw) or (len(w)==2 and sum(a!=b for a,b in zip(w,raw))==2 and w not in COMMON): continue
  if w not in COMMON and len(w)==2 and sum(P[raw])/len(P[raw])>0.6: continue
  out[raw]=w
out.update({'顥顥':'顳顬','顆顆':'顳顬','額類':'顳顬','枇糠':'粃糠','枇糠疹':'粃糠疹'})
print(' '.join(f'{a}={b}' for a,b in out.items()))
