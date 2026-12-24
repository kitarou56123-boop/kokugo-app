src=open('/home/claude/memt/m.py').read(); pre=src.split("    await c.add_init_script")[0].replace('b=await p.chromium.launch(args=["--no-sandbox","--js-flags=--expose-gc"],env=EV); c=await b.new_context(','c=await p.chromium.launch_persistent_context("/tmp/udres",args=["--no-sandbox"],env=EV,')
exec(pre+'''    U='http://localhost:8795/index.html'; F='/mnt/user-data/uploads/54399d05-image.png'
    async def op():
      g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:160])); await g.goto(U); await g.wait_for_timeout(2500); return g
    async def st(g): return await g.evaluate("[curTabN,!document.getElementById('camView').hidden,FU.words.length,FU.msg||'',cstat.textContent,localStorage.getItem('gariben-pick'),String(window.gbLow)].join(' | ')")
    async def crash(g):
      d=await c.new_cdp_session(g)
      try: await asyncio.wait_for(d.send('Page.crash'),2)
      except Exception: pass
      await g.close()
    g=await op(); await g.evaluate("document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.set_input_files('#picIn',F); await g.wait_for_timeout(9500); print('途中',await st(g)); await crash(g)
    g=await op(); print('開き直した',await st(g))
    for i in range(40):
      await g.wait_for_timeout(1000)
      if '付けました' in await st(g): break
    await g.wait_for_timeout(1500); print('終わり',await st(g),await g.evaluate("caches.has('gariben-pick')")); await crash(g)
    g=await op(); print('付け終わった後に閉じられた',await st(g)); await c.close()
try: asyncio.run(main())
finally: sv.kill()''')
