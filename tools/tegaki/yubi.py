import asyncio,sys,re
from playwright.async_api import async_playwright
JS="""async()=>{ Element.prototype.setPointerCapture=()=>{}; const R=cv.getBoundingClientRect(), S=ms=>new Promise(r=>setTimeout(r,ms)), out=[];
 const E=(t,id,x,y)=>cv.dispatchEvent(new PointerEvent('pointer'+t,{pointerId:id,clientX:R.left+x*R.width,clientY:R.top+y*R.height,bubbles:true,cancelable:true,pointerType:'touch',button:0}));
 const rep=n=>{ out.push(n+' 画数'+strokes.length+' '+JSON.stringify(strokes.map(s=>[s.length,+(Math.max(...s.map(p=>p[0]))-Math.min(...s.map(p=>p[0]))).toFixed(2)]))); };
 const clr=async()=>{ clearTimeout(recTimer); strokes=[]; cur=null; redraw(); await S(50); };
 await clr(); E('down',5,.95,.95); await S(200); E('down',1,.2,.3); for(let k=1;k<=5;k++){ E('move',1,.2+.06*k,.3); await S(10);} E('up',5,.95,.95); for(let k=6;k<=10;k++){ E('move',1,.2+.06*k,.3); await S(10);} E('up',1,.8,.3); rep('手のひらが先・途中で離れる（正しいのは 1画 幅0.6）');
 await clr(); E('down',1,.2,.3); for(let k=1;k<=7;k++){ E('move',1,.2+.08*k,.3); await S(10);} E('down',2,.2,.6); E('move',1,.8,.3); E('move',2,.26,.6); E('up',1,.8,.3); for(let k=2;k<=10;k++){ E('move',2,.2+.06*k,.6); await S(10);} E('up',2,.8,.6); rep('前の指が離れきる前に次の画（正しいのは 2画 幅0.6と0.6）');
 await clr(); E('down',1,.2,.3); E('up',1,.8,.3); rep('とても速い1画（正しいのは 幅0.6）');
 Element.prototype.setPointerCapture=()=>{ throw new DOMException('x','NotFoundError'); }; await clr(); try{E('down',1,.2,.3);}catch(e){} for(let k=1;k<=10;k++) E('move',1,.2+.06*k,.3); E('up',1,.8,.3); rep('指がもう離れていた時（正しいのは 1画 幅0.6）'); return out.join('\\n'); }"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"])
    for v in ('rel','pv'):
      c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
      await c.route(re.compile("^https://"),lambda r:r.abort()); g=await c.new_page(); await g.goto(f'http://localhost:8765/{v}/index.html'); await g.wait_for_timeout(3000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); print('##',v); print(await g.evaluate(JS))
asyncio.run(main())
