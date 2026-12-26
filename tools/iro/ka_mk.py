import cv2,numpy as np,random,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
random.seed(5)
FS=['/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc','/root/.fonts/ShipporiMincho-Regular.ttf','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc']
L=[]
for n in range(30):
  F=FS[n%3]; W=['さきいか','するめいか','やりいか','ほたるいか','わかめ','いかめし'][n%6]; gap=random.choice([1.0,1.5,1.9,2.1]); im=Image.new('RGB',(900,1500),(32,32,36)); d=ImageDraw.Draw(im); y=170
  for c in W:
    g=Image.new('L',(300,300)); ImageDraw.Draw(g).text((150,150),c,font=ImageFont.truetype(F,140),fill=255,anchor='mm',stroke_width=random.choice([0,2,5]))
    M=cv2.getRotationMatrix2D((150,150),random.uniform(-14,14),random.uniform(.85,1.1)); M[0,1]+=random.uniform(-.35,.25); a=cv2.warpAffine(np.array(g),M,(300,300)); 
    im.paste((206,184,112),(330+random.randint(-20,20),y-150),Image.fromarray(a)); y+=int(140*(1 if c!=W[-2] else gap))
  y=200
  for c in '辛子明太風味': d.text((200,y),c,font=ImageFont.truetype(FS[0],110),fill=(206,184,112),anchor='mm'); y+=120
  im=im.filter(ImageFilter.GaussianBlur(1.5)); im.save(f'ka{n}.jpg',quality=85)
