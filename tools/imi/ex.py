import re,json,collections
red=json.load(open('red.json'))
P={}
for l in open('ja.jsonl',encoding='utf8'):
    t,x=json.loads(l); P[t]=x
KEEP1={'ふりがな','ruby','Ruby','ルビ','読み仮名','おくりがな','おくりがな2','おくりがな3','w','W','lang','unicode','small','nobr','補助漢字フォント','L','l','m','link','JAlink','jalink','linkja'}
LAB={'q','qualifier','context','タグ','label','lb','語義','defdate','gloss','i','文脈','term','a','sense'}
stat=collections.Counter(); bad=re.compile('卑語|卑俗|俗語・性|性俗|性的|隠語|差別|蔑称|侮蔑|罵')
UNK=collections.Counter()
def tpl(m):
    a=m.group(1).split('|'); n=a[0].strip(); pos=[p for p in a[1:] if not re.match(r'\s*[a-zA-Z0-9_]+\s*=',p)]
    if n in('ふりがな','ruby','Ruby','ルビ','読み仮名','読み仮名 ruby不使用'): return pos[0] if pos else ''
    if n.startswith('おくりがな'): return ''.join(pos[i] for i in range(0,len(pos)) if i%2==0) if n=='おくりがな' and len(pos)>2 else (pos[0]+pos[2] if len(pos)>=3 and n!='おくりがな3' else ''.join(pos[:1]))
    if n in('w','W'): return pos[-1] if pos else ''
    if n in LAB or n in('ja-context',): 
        s='・'.join(p for p in pos if p not in('ja','jpn','_','sort') and not re.fullmatch('[a-z-]+',p)); return '（'+s+'）' if s else ''
    if n in('l','L','link','m','linkja','JAlink','l/ja'): return pos[-1] if pos else ''
    if n in('unicode','lang','small','nobr','補助漢字フォント','JIS2004フォント','拡張漢字','Hanfont','nowrap'): return pos[-1] if pos else ''
    if n in('ISBN','ref','Ref','要出典','cite','R','refn','R:Kokugo Daijiten','wikipedia','Wikipedia','Cite book','Anchor','anchor','ンカー','color'): return ''
    UNK[n]+=1; return '\x00'
def clean(s):
    s=re.sub(r'<!--.*?-->','',s,flags=re.S); s=re.sub(r'<ref[^>]*/>','',s); s=re.sub(r'<ref.*?</ref>','',s,flags=re.S); s=re.sub(r'<ref.*','',s)
    s=re.sub(r'<ruby>(.*?)<r[tp]>.*?</ruby>',r'\1',s); s=re.sub(r'<sup>(.*?)</sup>',r'\1',s)
    for _ in range(4): s=re.sub(r'\{\{([^{}]*)\}\}',tpl,s)
    s=re.sub(r'\[\[(?:Category|カテゴリ|File|ファイル|画像|Image)[^\]]*\]\]','',s,flags=re.I)
    s=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',s); s=re.sub(r'\[\[([^\]]*)\]\]',r'\1',s); s=re.sub(r'\[https?://\S+\s+([^\]]*)\]',r'\1',s); s=re.sub(r'\[?https?://\S+\]?','',s)
    s=re.sub(r"'{2,}",'',s); s=re.sub(r'<[^>]+>','',s); s=s.replace('&nbsp;',' ').replace('\u3000',' '); s=re.sub(r'\s+',' ',s).strip(' :;')
    s=re.sub(r'(?<=[^\x00-\x7f]) (?=[^\x00-\x7f])','',s); return re.sub(r'（\s*）|\(\s*\)','',s)
POS=re.compile(r'noun|verb|adj|adv|idiom|proverb|phrase|suffix|prefix|interj|conj|particle|pronoun|counter|name|abbr|initial|adnom|demons|四字|成句|慣用|故事|ことわざ|名詞|動詞|形容|副詞|接尾|接頭|連体|感動|接続|助詞|代名|略語|固有|熟語|和語|漢語|wago|sinic|num|数詞|rentai|sentence|expression|表現|人名|地名|姓|助数|連語',re.I)
NO=re.compile(r'trans|syn|ant|rel|deriv|der\b|pron|etym|ref|note|翻訳|類義|対義|関連|派生|語源|発音|脚注|出典|参照|備考|注|hom|同音|drv|desc|prov\b|conjug|活用|hyper|hypo|alter',re.I)
def senses(x):
    ja=False;ok=False;out=[];any1=0
    lines=x.split('\n')
    for l in lines:
        l=l.strip(); h=re.match(r'^(=+)\s*(.*?)\s*=+\s*(?:<!--.*)?$',l)
        if h:
            n=len(h.group(1)); t=h.group(2)
            if n<=2: ja=bool(re.search(r'\bja\b|jpn|日本語|ja\}|\{\{ja',t)); ok=False
            elif ja:
                ok=bool(POS.search(t)) and not (NO.search(t) and not re.search(r'noun|verb|idiom|proverb|pronoun|名詞',t)); 
                if ok and re.search(r'verb',t) and out: ok=False   # 「〜する」の言いかえは名詞があれば要らない
            continue
        if not(ja and ok): continue
        m=re.match(r'^#+\s*([^#*:;].*)$',l)
        if not m: continue
        s=clean(m.group(1))
        if '\x00' in s: stat['tpl']+=1; continue
        if '{' in s or '[[' in s or len(s)<2 or s in out: continue
        out.append(s)
    return out
R={};B=[]
for t,x in P.items():
    o=senses(x)
    if o: R[t]=o
json.dump(R,open('R.json','w'),ensure_ascii=False)
print(len(P),len(R),stat,UNK.most_common(45))
