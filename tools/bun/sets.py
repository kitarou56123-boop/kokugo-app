import re,random,json,glob
S=[]
for f in ['/home/claude/corp/rohan4600/Rohan4600_transcript_utf8.txt','/home/claude/corp/ita-corpus/emotion_transcript_utf8.txt','/home/claude/corp/ita-corpus/recitation_transcript_utf8.txt']:
    for l in open(f,encoding='utf-8-sig'):
        l=l.strip()
        if ':' not in l: continue
        t=l.split(':',1)[1].rsplit(',',1)[0]; S.append(re.sub(r'\([ぁ-ゖァ-ヺー]+\)','',t))
random.seed(5); random.shuffle(S); S=[s for s in S if len(s)<46]
print(len(S)); json.dump(S[:900],open('dev.json','w'),ensure_ascii=False); json.dump(S[900:1800],open('held.json','w'),ensure_ascii=False)
