# 本物の画面：書き終わった線が前の版と同じ絵か、伸ばした分が残らないか、枠の向き・暗い画面でも
import asyncio,re
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"])
    for dark in ('light','dark'):
      O={}
      for v in ('rel','pv'):
        c=await b.new_context(service_workers="block",color_scheme=dark,viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True); await c.route(re.compile("^https://"),lambda r:r.abort()); g=await c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(3000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()")
        cd=await c.new_cdp_session(g)
        async def draw():
          r=await g.evaluate("(()=>{const r=cv.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
          for s in ([(.2,.2),(.8,.25)],[(.5,.1),(.5,.9)],[(.3,.5),(.7,.8)]):
            for i in range(11):
              x=s[0][0]+(s[1][0]-s[0][0])*i/10; y=s[0][1]+(s[1][1]-s[0][1])*i/10; await cd.send('Input.dispatchTouchEvent',{'type':'touchStart' if i==0 else 'touchMove','touchPoints':[{'id':1,'x':round(r[0]+x*r[2]),'y':round(r[1]+y*r[3])}]})
            await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        await draw(); await g.wait_for_timeout(200); a=await g.evaluate("cv.toDataURL()"); await g.set_viewport_size({'width':420,'height':760}); await g.wait_for_timeout(400); await draw(); await g.wait_for_timeout(100); b2=await g.evaluate("cv.toDataURL()"); O[v]=(a,b2); print(dark,v,'エラー',E,'残り',await g.evaluate("typeof ctT==='undefined'?'-':[...ctT.getImageData(0,0,cvT.width,cvT.height).data].some(x=>x)"),'印',await g.evaluate("document.documentElement.className+document.body.className"))
      import base64,io,numpy as np; from PIL import Image; I=lambda u:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))))[:,:,3].astype(int)
      for k in (0,1):
        x,y=I(O['rel'][k]),I(O['pv'][k]); d=abs(x-y); print(dark,x.shape,y.shape,'違う点',(d>0).sum(),'はっきり違う(半分以上)',(d>127).sum(),'最大',d.max(),'墨',(x>127).sum(),(y>127).sum())
      print(dark,'書いた線が同じ絵か',O['rel'][0]==O['pv'][0],O['rel'][1]==O['pv'][1])
asyncio.run(main())
