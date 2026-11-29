exec(open('gen.py').read().split("WORDS=")[0])
import json
OUT='/home/claude/kokugo-app/_reg3'; os.makedirs(OUT,exist_ok=True)
cases=[]
def add(im,ans,tag):
    n=f'v{len(cases):04d}'; im.save(f'{OUT}/{n}.png'); cases.append(dict(f=n+'.png',ans=ans,mode='sel',tag=tag))
def vcol(cols,f,step=1.12,gap=1.45):
    S=64; n=max(len(c) for c in cols); W=int(len(cols)*S*gap)+40; H=int(n*S*step)+40
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
    for j,c in enumerate(cols):
        x=W-20-int((j+1)*S*gap)+int(S*(gap-1)/2)
        for i,ch in enumerate(c):
            small=ch in 'ゃゅょっぁぃぅぇぉャュョッァィゥェォ'
            dx,dy=(int(S*0.12),-int(S*0.12)) if small else (0,0)
            if ch in '、。': dx,dy=int(S*0.45),-int(S*0.45)
            if ch=='ー': ch='｜'
            d.text((x+dx,20+int(i*S*step)+dy),ch,font=f,fill='black')
    return im
GAP="三日月 言語 二重 冬至 音楽 薬草 茨城 葛飾 京都 景色 霊園 空室 宗教 量産 豊富 苦言 寒冷 至急 立夏 喜三郎 三重県 二宮 言葉 誓言 菩薩 慈善 景品 雪国 霜柱 露天".split()
KANA="ちょっと待って きっぷ売り場 入院のご案内 お薬手帳 第一・第二 ご自由にどうぞ 押してください しょうゆ 本日休業 ゆっくり".split()
MULTI=[["整形外科","第二診察室"],["山高","水長"],["春夏秋冬","花鳥風月"],["入口","出口","非常口"]]
for fn,f in FON:
    for w in GAP:
        for k in ['きれい','写真風','傾き']: add(degrade(vcol([w],f),k),w,'縦すき間字・'+k)
        add(vcol([w],f,step=1.0),w,'縦狭い字間・きれい'); add(degrade(vcol([w],f,step=0.98),'写真風'),w,'縦狭い字間・写真風')
    for w in KANA:
        for k in ['きれい','写真風']: add(degrade(vcol([w],f),k),w,'縦かな混じり・'+k)
    for cols in MULTI:
        for k in ['きれい','写真風']: add(degrade(vcol(cols,f),k),'\n'.join(cols),'縦複数列・'+k)
json.dump(cases,open(f'{OUT}/cases.json','w'),ensure_ascii=False); print(len(cases))
