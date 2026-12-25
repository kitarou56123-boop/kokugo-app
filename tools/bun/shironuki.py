# 色の帯に白文字（いろいろな色・書体・縦横）と、ふつうの写真で、前と今度を比べる
import asyncio,os,re,sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess
F=lambda n,s:ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',n]).decode(),s)
T=[['示談の前に','市町や国保組合の窓口に','ご相談ください'],['ご自由にお取りください','本日休診','駐車場は裏側です'],['面会時間のお知らせ','感染対策にご協力ください','受付は二階です'],['冷蔵庫に保管','要予約','診療科目'],['立入禁止','非常口','火気厳禁']]
C=[((200,45,45),(255,255,255)),((30,90,170),(255,255,255)),((40,120,70),(250,245,200)),((25,25,25),(240,240,240)),((235,120,20),(255,255,255)),((250,215,40),(20,20,20)),((90,50,120),(255,235,120))]
ims=[]
for i,(bg,fg) in enumerate(C):
  for j,fn in enumerate(['Noto Sans CJK JP:bold','Noto Serif CJK JP']):
    im=Image.new('RGB',(1000,1100),(238,235,228)); d=ImageDraw.Draw(im); y=40; ans=[]
    for t in T[(i+j)%5]+T[(i+j+2)%5]:
      d.rounded_rectangle((60,y,940,y+110),radius=50 if j else 0,fill=bg); d.text((110,y+22),t,font=F(fn,60),fill=fg); y+=165; ans.append(t)
    im=im.rotate(1.2,fillcolor=(238,235,228)).filter(ImageFilter.GaussianBlur(1)); n=f'inv/{i}_{j}'; im.save(n+'.png'); ims.append((n,ans))
json.dump(ims,open('inv/a.json','w'),ensure_ascii=False)
