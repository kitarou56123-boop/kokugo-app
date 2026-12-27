import struct,gzip,re
b=open('/home/claude/kokugo-app/imi-1.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; o=struct.unpack(f'<{n+1}I',b[4:8+4*n]); D={}
for k in range(n):
    for l in gzip.decompress(b[o[k]:o[k+1]]).decode().split('\n'):
        if '\t' in l: a,m=l.split('\t',1); D[a]=m
def get(w,d=0):
    m=D.get(w,''); m=re.sub('^《[^》]*》','',m)
    return get(m[1:],d+1) if m[:1]=='=' and d<2 else ('' if m[:1]=='=' else m)
