import zipfile,csv,io,glob,re,json,collections,unicodedata,os
kh=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in unicodedata.normalize('NFKC',s))
R=[];bad=0;st=collections.Counter()
def rd(z,n):
  m=[i for i in z.namelist() if i.split('/')[-1]==n]
  if not m: return []
  b=z.read(m[0])
  for e in('utf-8-sig','cp932'):
    try: t=b.decode(e); break
    except UnicodeDecodeError: t=''
  return list(csv.DictReader(io.StringIO(t)))
for f in sorted(glob.glob('z/*~*.zip')):
  try: z=zipfile.ZipFile(f); S=rd(z,'stops.txt'); T=rd(z,'translations.txt')
  except Exception as e: bad+=1; print(f,e); continue
  by={};bi={}
  for t in T:
    t={(k or '').strip():(v or '').strip() for k,v in t.items() if isinstance(v,str) or v is None}
    if 'trans_id' in t:
      if t.get('lang')=='ja-Hrkt': by[t['trans_id']]=t.get('translation','')
    elif t.get('language')=='ja-Hrkt' and t.get('table_name')=='stops' and t.get('field_name')=='stop_name':
      if t.get('field_value'): by[t['field_value']]=t['translation']
      elif t.get('record_id'): bi[t['record_id']]=t['translation']
  n=0
  for s in S:
    nm=(s.get('stop_name') or '').strip(); r=bi.get(s.get('stop_id')) or by.get(nm)
    try: la,lo=float(s['stop_lat']),float(s['stop_lon'])
    except Exception: continue
    if nm: R.append([nm,kh(r) if r else '',la,lo,os.path.basename(f)[:-4]]); n+=1
  st['読みあり' if any(x[1] for x in R[-n:]) else '読みなし']+=1
json.dump(R,open('stops.json','w'),ensure_ascii=False)
U={(a,b) for a,b,*_ in R}; print(len(R),'名前',len({x[0] for x in R}),'読みつき',len({a for a,b in U if b}),st,bad)
print([x for x in R if '百合野' in x[0]][:6]); print(__import__('random').Random(1).sample(sorted(U),60))
