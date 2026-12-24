import json,re,collections,os
F=json.load(open('F.json')); O,RD,D=json.load(open('WP.json')); A=json.load(open('A.json')); G=json.load(open('jmg.json')); app=json.load(open('app.json'))
JMW=set(t for a in G for l in a for t in l)
H={}
if os.path.exists('hand.txt'):
    for l in open('hand.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if '=' in l: k,m=l.split('=',1); H[k]=m
name=lambda t: app.get(t) in('g','n','pn','sn') and t not in JMW
Z=dict(F)
SPEC=re.compile(r'\d+(枚目|作目|thシングル|st |nd |rd |th )|シングル(である|。|CD)|メジャーデビュー|アルバム(である|。|名)|ロックバンド|(公開|製作|制作|監督|放送|上映)[^。]{0,24}映画|(による|原作の|作の|連載)[^。]{0,24}(小説|漫画|作品|絵本|戯曲|楽曲)|の(楽曲|小説|戯曲)(である|。|名)|(漫画家|歌手|俳優|女優|声優|タレント|騎手|プロ[^。]{0,8}選手|プロレスラー|芸人|作曲家|音楽ユニット|ボーカルユニット|アイドルグループ)(である|。|、)|テレビドラマ(である|。)|放送された|放送されて|放送中|(する|していた|である|行う|おこなう)企業(である|。|グループ)|合弁企業|株式会社(である|。)|公開された|発売され|リリースした|架空の|競走馬|稲の品種|イネの品種|キャラクター|コンピュ?ータゲーム|アドベンチャーゲーム')
for t,m in O.items():
    if t in Z or name(t): continue
    m=re.sub('^『?'+re.escape(t)+'』?(?=は)','',m); m=re.sub('^は、?','',m)
    if SPEC.search(m) and not(t in JMW and re.search('とは|総称|のこと|一種|の一つ|用語|を指す|をいう|名称',m) and not re.search('曲|枚目|作目',m)): continue
    if m.startswith(t+'は'): m=m[len(t)+1:].lstrip('、')
    if len(m)>5: Z[t]=m
kan=lambda s:set(re.findall('[一-龠々]',s))
for t,k in RD.items():
    k=k.split('#')[0]
    if t in Z or name(t) or k==t: continue
    k0=re.sub(r' \(.*\)$','',k)
    a,b=set(t),set(k0)
    if len(a&b)/len(a|b)>=.6 or (not kan(t) and re.search('[ァ-ヴ]',t) and '(' not in k and t in JMW):
        if k in O: Z[t]=O[k]
        elif k in F and k!=k0: pass
        elif k in F: Z[t]='='+k
Z.update(H)
for t,k in A.items():
    if t not in Z and k in Z: Z[t]='='+k
# 書き方ちがい（ウィキペディア・手書きで意味が付いた分も）
kn=lambda s:re.sub('[^一-龠々]','',s); kanaN=collections.Counter(k for a in G for k in set(a[1]))
for ks,rs in G:
    have=[k for k in ks if k in Z and Z[k][0]!='=']
    for k in ks:
        if k in Z or len(k)<2: continue
        c=[h for h in have if kn(h)==kn(k)] or have or [r for r in rs if r in Z and Z[r][0]!='=' and kanaN[r]==1]
        if c: Z[k]='='+c[0]
    for r in rs:
        if r not in Z and kanaN[r]==1 and len(r)>=2 and have: Z[r]='='+have[0]
Z={k:v for k,v in Z.items() if len(k)>1 and '\t' not in v and '\n' not in v and not (v[0]=='=' and v[1:] not in Z)}
json.dump(Z,open('Z.json','w'),ensure_ascii=False)
jm=[j['k'] for j in json.load(open('/home/claude/sensei/jm.json'))]
mis=[k for k in jm if k not in Z and len(k)>1]
print('全部',len(Z),'参照',sum(v[0]=='=' for v in Z.values()),'よく使う言葉で無い',len(mis))
gen=[k for k,v in app.items() if v=='' and len(k)>1]; print('一般の言葉',len(gen),'意味あり',sum(k in Z for k in gen))
open('mis.txt','w').write('\n'.join(mis))
