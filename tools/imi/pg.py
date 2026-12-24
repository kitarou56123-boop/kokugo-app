import bz2,re,json,html
out=open('ja.jsonl','w',encoding='utf8'); n=0;k=0; red={}
buf=[];on=False
J=re.compile(r'^==\s*(?:\{\{\s*(?:L\|\s*)?(?:ja|jpn|日本語)[^}]*\}\}|日本語|\[\[日本語\]\]|\{\{ja\}\}|\{\{jpn\}\}|\{\{漢字\}\}.*?).*?==\s*$',re.M)
for l in bz2.open('j.bz2','rt',encoding='utf8'):
    if '<page>' in l: buf=[];on=True
    if on: buf.append(l)
    if '</page>' in l:
        on=False; t=''.join(buf); n+=1
        if '<ns>0</ns>' not in t: continue
        ti=html.unescape(re.search('<title>(.*?)</title>',t).group(1)); m=re.search(r'<text[^>]*>(.*?)</text>',t,re.S)
        if not m: continue
        x=html.unescape(m.group(1)); r=re.match(r'#(?:REDIRECT|転送)\s*\[\[(.*?)\]\]',x,re.I)
        if r: red[ti]=r.group(1); continue
        if not re.fullmatch('[一-龠々〆ヶぁ-んァ-ヴー㐀-䶿]{2,14}',ti): continue
        k+=1; out.write(json.dumps([ti,x],ensure_ascii=False)+'\n')
json.dump(red,open('red.json','w'),ensure_ascii=False); print(n,k,len(red))
