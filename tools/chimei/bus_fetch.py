import gzip,json,os,subprocess,concurrent.futures as cf,sys
b=open('files.json','rb').read(); b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b
X=json.loads(b)['body']
def g(r):
  o=f"z/{r['organization_id']}~{r['feed_id']}.zip"
  if os.path.exists(o) and open(o,'rb').read(2)==b'PK': return 'ok'
  p=subprocess.run(['curl','-sSL','-m','90','-o',o,'-w','%{http_code}',r['file_url']],capture_output=True,text=True)
  if os.path.exists(o) and open(o,'rb').read(2)==b'PK': return 'ok'
  return p.stdout+p.stderr[:80]
import collections
S=X[:int(sys.argv[1])] if len(sys.argv)>1 else X
with cf.ThreadPoolExecutor(6) as e: print(collections.Counter(e.map(g,S)))
