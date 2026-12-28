# ver.8.24：benkyo の10列目に「中学の書きに出す」印 j を付ける（言葉は kaki_j.txt）。betsu_add.py の後に動かす
# 使い方：python3 kaki_add.py もと.bin 新しい.bin
import gzip,sys,os
D={l[0]:set(l.split()[1:]) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kaki_j.txt'),encoding='utf8') if l[:1] in('C','S','T')}
o=[];n={}
for l in gzip.open(sys.argv[1],'rt',encoding='utf8').read().split('\n'):
  a=l.split('\t')
  if len(a)>7:
    a=(a+['']*2)[:10]; a[9]=''
    k='C' if a[0]=='w' and a[1] in('71','72') else 'S' if a[0]=='w' and a[1] in('70','75') else 'T' if a[0] in 'tr' and a[1] in('70','71','72') else ''
    if k and a[5] and a[2] in D[k]: a[9]='j'; n[k]=n.get(k,0)+1
    l='\t'.join(a).rstrip('\t') if len(a[7])else '\t'.join(a)
  o.append(l)
open(sys.argv[2],'wb').write(gzip.compress('\n'.join(o).encode(),9,mtime=0)); print(n)
