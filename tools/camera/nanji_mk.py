from PIL import Image,ImageDraw,ImageFont
import json
W=[w for w in json.load(open('/home/claude/kyu/r/w3.json')) if len(w)<=4]
D='/usr/share/fonts/opentype/noto/'
I=[];n=0
for fn,sz in((D+'NotoSansCJK-Regular.ttc',25),(D+'NotoSerifCJK-Regular.ttc',27)):
  for a in range(0,len(W),48):
    B=W[a:a+48]; S=4; im=Image.new('RGB',(800*S,760*S),'white'); d=ImageDraw.Draw(im); f=ImageFont.truetype(fn,sz*S,index=0)
    for i,w in enumerate(B): d.text(((60+190*(i%4))*S,(60+56*(i//4))*S),w,font=f,fill=(35,35,38),anchor='lm')
    nm=f'h{n:02}.jpg'; im.resize((800,760),Image.BOX).save(nm,quality=88); I.append({'img':nm,'w':B}); n+=1
json.dump({'imgs':I},open('ans.json','w'),ensure_ascii=False); print(n,len(W))
