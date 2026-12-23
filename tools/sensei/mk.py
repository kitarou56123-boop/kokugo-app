import re,json
R=re.compile(r'([一-龠々〆ヶヵ㐀-䶿豈-﫿０-９0-9]+)\(([ぁ-んァ-ヶー]+)\)'); O=[]
for f in ('rohan4600/Rohan4600_transcript_utf8.txt','ita-corpus/emotion_transcript_ruby_utf8.txt','ita-corpus/recitation_transcript_ruby_utf8.txt'):
  for l in open(f,encoding='utf8'):
    if ':' not in l: continue
    i,b=l.strip().split(':',1); b=b.rsplit(',',1)[0]; t='';w=[];p=0
    for m in R.finditer(b): t+=b[p:m.start()]; w.append([len(t),m[1],m[2]]); t+=m[1]; p=m.end()
    t+=b[p:]
    if '(' in t: continue
    O.append({'id':i,'t':t,'w':w})
json.dump(O,open('gold.json','w'),ensure_ascii=False); print(len(O),sum(len(o['w']) for o in O),O[5])
