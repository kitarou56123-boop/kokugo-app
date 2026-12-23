import json,re,gzip,random,sys
sys.path.insert(0,'/home/claude/sensei'); random.seed(4)
J=json.load(open('/home/claude/sensei/jm.json')); R=json.load(open('/home/claude/sensei/jr.json'))
src=open('/home/claude/kokugo-app/index.html',encoding='utf8').read()
raw=re.search(r'const RAW = "((?:[^"\\]|\\.)*)"',src)[1].replace('\\n','\n').replace('\\t','\t').split('\n'); print(repr(raw[0])[:120])
gr={}
for l in raw:
  f=re.split(r'[\t|]',l); gr[f[0]]=f[2] if len(f)>2 else ''
hard=lambda w:any(gr.get(c,'x') not in list('12345678') for c in w)
K=lambda w:re.fullmatch('[一-龠々]{2,4}',w)
H=[o['k'] for o in J if K(o['k']) and hard(o['k'])]; H2=[o['k'] for o in R if K(o['k']) and hard(o['k'])]; E=[o['k'] for o in J if K(o['k']) and not hard(o['k'])]
N=[l.split('|')[0] for l in gzip.open('/home/claude/kokugo-app/names-1.bin','rt').read().split('\n') if '|' in l]; N=[n for n in N if K(n)]
# 辞書に無い組み合わせの下の名前（壊さないか）
fam='田中 山本 森内 谷口 松尾 岩永 濵﨑 渡邊'.split(); giv='寛和 孝昌 毅彦 桂子 璃音 颯真 琉偉 紬希 蒼汰 凜花 瑛太 晟也 絢斗 莉央 柚葉 惺矢 碧斗 朔弥 煌大 奏汰 昊空 皐月 翠咲 泰雅 椛音 暖乃'.split()
G=giv+[a+b for a in fam for b in giv]
med=[y.split('=')[0] for y in re.findall(r'[一-龠]{2,6}=[ぁ-ん,]+',re.search(r'const IRYO=\{.*?\n\s*"医療.*?\n|const IRYO=\{[\s\S]*?\};',src)[0])]
print(len(H),len(H2),len(E),len(N),len(G),len(med))
json.dump({'難しい言葉':random.sample(H,min(900,len(H))),'珍しい難しい言葉':random.sample(H2,900),'ふつうの言葉':random.sample(E,900),'名前':random.sample(N,900),'新しい名前':G,'医療':med},open('/home/claude/enge/lists.json','w'),ensure_ascii=False)
L=json.load(open('/home/claude/enge/lists.json'))
for i,(k,v) in enumerate(L.items()): json.dump(v,open(f'/home/claude/enge/l{i}.json','w'),ensure_ascii=False)
