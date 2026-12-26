import json
from collections import defaultdict
T=json.load(open('tr.json')); m=[e for e in T if e['name']=='FireAnimationFrame'][0]; key=(m['pid'],m['tid'])
E=[e for e in T if (e['pid'],e['tid'])==key and e.get('ph')=='X' and 'dur' in e]
R=sorted([e for e in E if e['name']=='ThreadControllerImpl::RunTask' or e['name']=='ThreadPool_RunTask'],key=lambda e:-e['dur'])
print('30ms超え',sum(e['dur']>30000 for e in R),'50超え',sum(e['dur']>50000 for e in R),'合計',round(sum(e['dur'] for e in R if e['dur']>30000)/1000))
S=defaultdict(lambda:[0,0,0])
for r in R:
    if r['dur']<30000: continue
    a=r.get('args',{}); k=str(a.get('src_func') or a)[:90]; S[k][0]+=1; S[k][1]+=r['dur']/1000; S[k][2]=max(S[k][2],r['dur']/1000)
for k,v in sorted(S.items(),key=lambda x:-x[1][1])[:10]: print(' ',v[0],round(v[1]),round(v[2]),k)
for r in R[:10]:
    K=defaultdict(float)
    for e in E:
        if e is not r and r['ts']<=e['ts']<r['ts']+r['dur'] and e['dur']>4000:
            d=e.get('args',{}).get('data',{}) or {}
            K[e['name']+' '+str(d.get('functionName',''))+':'+str(d.get('lineNumber',''))]+=e['dur']/1000
    print(round(r['dur']/1000),str(r.get('args',{}).get('src_func'))[:50],{k:round(v) for k,v in sorted(K.items(),key=lambda x:-x[1])[:6]})
