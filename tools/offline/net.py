# ver.7.1：取り込みが終わった後、開いた時の確かめのほかに通信しないか・新しい版が届くか
import asyncio,subprocess,time,shutil,os,re,http.server,threading,functools
from playwright.async_api import async_playwright
EV={k:v for k,v in os.environ.items() if 'proxy' not in k.lower()}; UD='/tmp/udnet'; shutil.rmtree(UD,ignore_errors=True); open('/tmp/ext.log','w').close()
D='/tmp/gsite'; shutil.rmtree(D,ignore_errors=True); shutil.copytree('/home/claude/kokugo-app',D,ignore=shutil.ignore_patterns('.git','tools')); L=[]
class H(http.server.SimpleHTTPRequestHandler):
  def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
  def log_message(s,f,*a): L.append(str(a[0])+' '+str(a[1]) if len(a)>1 else str(a))
h=http.server.ThreadingHTTPServer(('127.0.0.1',8767),H); threading.Thread(target=h.serve_forever,daemon=True).start()
sv=subprocess.Popen(['python3','/home/claude/kokugo-app/tools/offline/srv.py'])
A=['--no-sandbox','--no-proxy-server','--ignore-certificate-errors','--host-resolver-rules=MAP * 127.0.0.1:8443 , EXCLUDE localhost,EXCLUDE 127.0.0.1']
def ext(): return [x for x in open('/tmp/ext.log').read().split('\n') if x and 'google.com' not in x and 'googleapis.com/' not in x.replace('fonts.googleapis','F')]
def cut(n):
  a,b=L[:],open('/tmp/ext.log').read().split('\n'); L.clear(); open('/tmp/ext.log','w').close(); print('【'+n+'】ガリ勉の場所:',a,'\n   外:',[x for x in b if x][:12])
def up(v,c):
  for f in('index.html','spec.html'):
    t=open(D+'/'+f,encoding='utf8').read(); open(D+'/'+f,'w',encoding='utf8').write(re.sub(r'ver\.\d+\.\d+（2026-12-24）',f'ver.{v}（2026-12-24）',t))
  if c: t=open(D+'/sw.js').read(); open(D+'/sw.js','w').write(re.sub(r'gariben-v\d+',c,t))
VER="document.body.textContent.match(/ver\\.\\d+\\.\\d+（2026-12-24）/)[0]"
async def go():
  async with async_playwright() as p:
    async def op():
      c=await p.chromium.launch_persistent_context(UD,args=A,env=EV,ignore_https_errors=True,viewport={'width':360,'height':760},device_scale_factor=2)
      g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:160])); await g.goto('http://localhost:8767/'); return c,g
    c,g=await op()
    for i in range(300):
      await g.wait_for_timeout(1000)
      if await g.evaluate("localStorage.getItem('gariben-fonts')")=='1': break
    print('取り込み',i,'秒',await g.evaluate("localStorage.getItem('gariben-prefetch')")); await c.close(); L.clear(); open('/tmp/ext.log','w').close()
    c,g=await op(); await g.wait_for_timeout(7000); cut('開いてから7秒'); print('分離',await g.evaluate('crossOriginIsolated'),'書体',await g.evaluate("localStorage.getItem('gariben-fonts')"))
    await g.evaluate("document.getElementById('t-read').click()")
    for w in ['矜持','伊右衛門','はなてん','杲昊晃','鬱']: await g.fill('#q',w); await g.press('#q','Enter'); await g.wait_for_timeout(1500)
    await g.fill('#q',''); await g.evaluate("document.getElementById('t-cam').click()"); await g.set_input_files('#picIn','/home/claude/enge/shot.png')
    for i in range(200):
      await g.wait_for_timeout(250)
      if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けました'): break
    for w in ['壊死','膵頭十二指腸切除術','伊右衛門','播種']:
      await g.evaluate("w=>void showWordResult(w)",w); await g.wait_for_timeout(1200); print(w,(await g.evaluate("wordInfo.innerText")).replace('\n',' ')[:110])
    for t in ['t-eng','t-kot','t-fish','t-write']:
      await g.evaluate("t=>{const e=document.getElementById(t);e&&e.click()}",t); await g.wait_for_timeout(2500)
    await g.evaluate("openSheet('蓮')"); await g.wait_for_timeout(3000)
    await g.evaluate("document.dispatchEvent(new Event('visibilitychange'))"); await g.wait_for_timeout(15000); cut('全部の画面を使った間')
    await c.close(); L.clear(); open('/tmp/ext.log','w').close()
    for v,k in(('7.2','gariben-v900'),('7.3',None)):
      up(v,k); c,g=await op(); a=await g.evaluate(VER); t=time.time(); b=a
      while time.time()-t<30 and v not in b:
        await g.wait_for_timeout(500)
        try: b=await g.evaluate(VER)
        except Exception: pass
      print('更新',v,'開いた時',a,'→',b,round(time.time()-t,1),'秒'); await g.wait_for_timeout(8000); cut('更新'); await c.close()
      c,g=await op(); print('開き直し',await g.evaluate(VER)); await c.close(); L.clear()
try: asyncio.run(go())
finally: sv.kill()
