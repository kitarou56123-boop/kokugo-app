# へん・つくりの形のデータ bushu-N.bin を作る（ver.7.9）。画数の少ない字の「無い字」を見つけるため。
# JIS の漢字 約6,200字を 24×24・16段階（少しぼかす）に縮めた物（ゴシックと明朝）と、字の部品の分け方（cjkvi-ids、CHISE IDS）
# 使い方：python3 mk_bushu.py ids.txt 出力ファイル   ids.txt＝https://raw.githubusercontent.com/cjkvi/cjkvi-ids/master/ids.txt
import sys,re,struct,gzip,json,numpy as np,cv2,mk
from PIL import ImageFont
IDS={}
for l in open(sys.argv[1],encoding='utf8'):
  p=l.rstrip('\n').split('\t')
  if len(p)>2: IDS[p[1]]=re.sub(r'\[.*?\]','',p[2])
EQ={'礻':'示','衤':'衣','氵':'水','扌':'手','⺡':'水','飠':'食','𩙿':'食','⻝':'食','糹':'糸','訁':'言','釒':'金','牜':'牛','忄':'心','犭':'犬','⺼':'月','辶':'⻌'}
ST={'⿰':'H','⿲':'H','⿱':'V','⿳':'V','⿸':'Q','⿺':'Z','⿵':'O','⿴':'O','⿶':'O','⿷':'O'}   # Q＝たれ（广疒）、Z＝にょう、O＝かまえ
def split(c):
  t=IDS.get(c,'')
  if not t or t[0] not in ST: return None
  def take(i):
    ch=t[i]
    if ch in '⿰⿱⿴⿵⿶⿷⿸⿹⿺⿻': return take(take(i+1))
    if ch in '⿲⿳': return take(take(take(i+1)))
    return i+1
  try: j=take(1); a,b=t[1:j],t[j:]; return (ST[t[0]],EQ.get(a,a),EQ.get(b,b))
  except Exception: return None
def jis(c):
  try: return len(c.encode('euc_jp'))==2
  except Exception: return False
f=[ImageFont.truetype(mk.N+n,mk.S) for n in('NotoSansCJK-Medium.ttc','NotoSerifCJK-Medium.ttc')]
K=[c for c in mk.ALL if jis(c) and 3<=mk.cross(mk.draw(c,f[0]))<8]
extra=[c for c in mk.ALL if not jis(c) and 0x4e00<=ord(c)<=0x9fff and split(c)]   # JISに無い字は部品の分け方だけ（読み取りの答えに出るため）
o=json.dumps({'k':''.join(K),'p':[split(c) or 0 for c in K],'x':{c:split(c) for c in extra}},ensure_ascii=False,separators=(',',':')).encode()
o=struct.pack('<I',len(o))+o
for g in f:
  for c in K:
    v=np.round(np.clip(cv2.GaussianBlur(mk.desc(mk.draw(c,g),24),(0,0),.8),0,1)*15).astype(np.uint8).ravel(); o+=bytes(v[0::2]<<4|v[1::2])
open(sys.argv[2],'wb').write(gzip.compress(o,9,mtime=0)); print(len(K),len(extra),len(o))
