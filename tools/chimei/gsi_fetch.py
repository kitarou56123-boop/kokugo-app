import asyncio,aiohttp,ssl,json,os,sys,math,csv,time
LAYER=sys.argv[1]; OUT=f'/home/claude/gsi/{LAYER}.jsonl'; DONE=f'/home/claude/gsi/{LAYER}.done'
def tile(lat,lng,z=15):
  n=2**z; x=int((lng+180)/360*n); y=int((1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*n); return x,y
base=set()
for r in csv.reader(open('/home/claude/chimei/src/geo.csv')):
  try: base.add(tile(float(r[12]),float(r[13])))
  except: pass
for r in csv.DictReader(open('/home/claude/chimei/src/out_extra_station.csv')): base.add(tile(float(r['lat']),float(r['lng'])))
seen=set()
if os.path.exists(DONE):
  for l in open(DONE): x,y,h=l.split(); seen.add((int(x),int(y)))
queue=[]
def push(t):
  if t not in seen: seen.add(t); queue.append(t)
R0=1
for x,y in base:
  for dx in range(-R0,R0+1):
    for dy in range(-R0,R0+1): push((x+dx,y+dy))
# resume: expand around earlier hits
if os.path.exists(DONE):
  for l in open(DONE):
    x,y,h=l.split()
    if h=='1':
      for dx in (-2,-1,0,1,2):
        for dy in (-2,-1,0,1,2): push((int(x)+dx,int(y)+dy))
async def main():
  ctx=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
  conn=aiohttp.TCPConnector(limit=48,ssl=ctx)
  fo=open(OUT,'a'); fd=open(DONE,'a'); n=0; hits=0; t0=time.time()
  async with aiohttp.ClientSession(connector=conn,trust_env=True,timeout=aiohttp.ClientTimeout(total=30)) as s:
    async def one(x,y):
      nonlocal n,hits
      u=f'https://cyberjapandata.gsi.go.jp/xyz/{LAYER}/15/{x}/{y}.geojson'
      for tr in range(4):
        try:
          async with s.get(u) as r:
            if r.status==404: fd.write(f'{x} {y} 0\n'); break
            if r.status==200:
              d=await r.json(content_type=None)
              for f in d.get('features',[]): p=f['properties']; p['_c']=f['geometry']['coordinates']; fo.write(json.dumps(p,ensure_ascii=False)+'\n')
              fd.write(f'{x} {y} 1\n'); hits+=1
              for dx in (-2,-1,0,1,2):
                for dy in (-2,-1,0,1,2): push((x+dx,y+dy))
              break
        except Exception as e:
          await asyncio.sleep(1+tr*2)
      n+=1
      if n%5000==0: print(n,len(queue),hits,round(time.time()-t0),flush=True); fo.flush(); fd.flush()
    sem=asyncio.Semaphore(48); tasks=set()
    while queue or tasks:
      while queue and len(tasks)<200:
        x,y=queue.pop(); 
        async def w(x=x,y=y):
          async with sem: await one(x,y)
        tasks.add(asyncio.create_task(w()))
      done,_=await asyncio.wait(tasks,return_when=asyncio.FIRST_COMPLETED); tasks-=done
  fo.close(); fd.close(); print('END',n,hits,round(time.time()-t0),flush=True)
asyncio.run(main())
