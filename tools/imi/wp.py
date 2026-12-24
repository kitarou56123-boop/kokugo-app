import re,json,glob,html
want=set(open('want.txt',encoding='utf8').read().split('\n'))
exec(open('ex2.py',encoding='utf8').read().split('def senses2')[0].split("exec(src)")[1])
O={};RD={};DIS=set()
def strip_t(x):
    out=[];d=0;i=0
    while i<len(x):
        if x.startswith('{{',i) or x.startswith('{|',i): d+=1;i+=2;continue
        if d and (x.startswith('}}',i) or (x.startswith('|}',i))): d-=1;i+=2;continue
        if not d: out.append(x[i])
        i+=1
    return ''.join(out)
def first(t,x):
    x=re.sub(r'<!--.*?-->','',x,flags=re.S); x=re.sub(r'<ref[^>]*/>','',x); x=re.sub(r'<ref.*?</ref>','',x,flags=re.S)
    x=re.sub(r'\{\{(?:lang|Lang)\|[^|}]*\|([^{}|]*)\}\}',r'\1',x); x=re.sub(r'\{\{(?:読み仮名|ruby|Ruby|読み仮名 ruby不使用|読み仮名_ruby不使用|ふりがな)\|([^{}|]*)\|([^{}|]*)[^{}]*\}\}',r'\1（\2）',x)
    x=re.sub(r'\{\{(?:仮リンク)\|([^{}|]*)[^{}]*\}\}',r'\1',x); x=re.sub(r'\{\{(?:small|nowrap|Nobold|unicode|読み)\|([^{}|]*)\}\}',r'\1',x); x=re.sub(r'\{\{(?:Convert|convert)[^{}]*\}\}','',x)
    x=strip_t(x)
    for l in x.split('\n'):
        l=l.strip()
        if not l or l[0] in '*#:;=|!<[{_' and not re.match(r'\[\[(?!File|ファイル|画像|Image|Category)',l): 
            if l.startswith('=='): return ''
            continue
        l=re.sub(r'\[\[(?:File|ファイル|画像|Image|Category|カテゴリ)[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]','',l,flags=re.I)
        l=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',l); l=re.sub(r'\[\[([^\]]*)\]\]',r'\1',l); l=re.sub(r"'{2,}",'',l); l=re.sub(r'\[https?://\S+\s*([^\]]*)\]',r'\1',l); l=re.sub(r'<[^>]+>','',l).replace('&nbsp;',' '); l=re.sub(r'__\w+__','',l).strip()
        if len(l)<8: continue
        if re.search('(曖昧さ回避|以下のものを指す|以下を参照|次のものがある|次のことを指す|以下の意味|などを指す。?$|複数存在)',l[:200]): return 'D'
        # 最初の文（かっこの中の 。 は数えない）
        d=0;e=len(l)
        for i,c in enumerate(l):
            if c in '（(「『': d+=1
            elif c in '）)」』': d=max(0,d-1)
            elif c=='。' and not d: e=i+1;break
        rest=l[e:].strip(); l=l[:e]; d=0; e2=len(rest)
        for i,c in enumerate(rest):
            if c in '（(「『': d+=1
            elif c in '）)」』': d=max(0,d-1)
            elif c=='。' and not d: e2=i+1;break
        rest=rest[:e2]
        # 見出しとその後のかっこ・「は、」「とは、」
        def cut(l):
            m=re.match(r'^(.{1,60}?)(（)',l)
            for _ in range(3):
                i=l.find('（')
                if i<0 or i>40: break
                d=0
                for j in range(i,len(l)):
                    if l[j]=='（': d+=1
                    elif l[j]=='）':
                        d-=1
                        if d==0: break
                else: break
                if j-i>4000: break
                l=l[:i]+l[j+1:]
            return l
        l=cut(l); m=re.match(r'^.{1,45}?(?:とは|は|とは、|って)、\s*(.{6,})$',l) or re.match(r'^.{1,30}?とは(.{6,})$',l)
        if m: l=m.group(1)
        if len(l)<26 and rest.endswith('。') and len(rest)<110 and not re.match('(また|なお|ただし|別名|英語|略称|旧|同|この|その|これ|それ|本社|所在)',rest): l+=re.sub('（[^（）]*）','',rest)
        l=re.sub(r'\s+',' ',l); l=re.sub('（[、；;，,\s]*）|\(\s*\)','',l); l=re.sub('^[、,\s]+','',l)
        if len(l)>150: l=l[:148].rstrip('、')+'…'
        if '{' in l or '|' in l or '[[' in l or len(l)<6 or not re.search('[ぁ-ん]',l): return ''
        return l
    return ''
for f in sorted(glob.glob('w/*.txt')):
    for b in open(f,encoding='utf8',errors='ignore').read().split('\x01')[1:]:
        t,x=b.split('\n',1); t=html.unescape(t)
        m=re.search(r'<redirect title="([^"]*)"',x)
        if m: RD[t]=html.unescape(m.group(1)); continue
        i=x.find('<text'); x=html.unescape(x[x.find('>',i)+1:].replace('</text>',''))
        if re.search(r'\{\{(aimai|Aimai|曖昧さ回避|人名の曖昧さ回避|地名の曖昧さ回避|Disambig|disambig|同名の地名)',x): DIS.add(t); continue
        if SEX.search(t): continue
        r=first(t,x)
        if r=='D': DIS.add(t); continue
        if r and not SEX.search(r) and not BAD.search(r): O[t]=r
json.dump([O,RD,sorted(DIS)],open('WP.json','w'),ensure_ascii=False); print(len(O),len(RD),len(DIS))
