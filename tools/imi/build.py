import json,gzip,struct,re
Z=json.load(open('Z.json'))
for k in list(Z):
    v=Z[k]
    if v[0]=='=': continue
    v=re.sub('[①②③④⑤]（[^（）]*）。?(?=[①②③④⑤]|$)','',v); v=re.sub('^①(?!.*②)','',v); v=re.sub('^[、。）」\\s]+','',v)
    if len(v)<3 or not re.search('[ぁ-んァ-ヶ一-龠]',v): del Z[k]
    else: Z[k]=v
Z={k:v for k,v in Z.items() if not(v[0]=='=' and (v[1:] not in Z or Z[v[1:]][0]=='=' and Z.get(Z[v[1:]][1:],'=')[0]=='='))}
N=512
app=json.load(open('app.json')); G=json.load(open('jmg.json')); RD={}
for ks,rs in G:
    for k in ks:
        if k not in app and re.search('[一-龠々]',k): RD.setdefault(k,rs[0])   # 読みがなの辞書に無い言葉（走る など）は、読みも持つ
n=0
for k in Z:
    if k in RD: Z[k]='《'+RD[k]+'》'+Z[k]; n+=1
print('読み',n)
def h(w):
    x=0
    b=w.encode('utf-16-le')
    for i in range(0,len(b),2): x=(x*31+b[i]+256*b[i+1])&0xffffffff
    return x
B=[[] for _ in range(N)]
for k in sorted(Z): B[h(k)%N].append(k+'\t'+Z[k])
g=[gzip.compress(('\n'.join(b)+'\n').encode(),9,mtime=0) for b in B]
o=[4+4*(N+1)]
for x in g: o.append(o[-1]+len(x))
open('/home/claude/kokugo-app/imi-1.bin','wb').write(struct.pack('<I',N)+struct.pack(f'<{N+1}I',*o)+b''.join(g))
print(len(Z),o[-1]); json.dump(Z,open('Zf.json','w'),ensure_ascii=False)
