import json,re
src=open('menrun.py').read()
G=json.load(open('_kt/gt.json')); pick=[k for k in G if k in('A_med_0','A_ipa_1','B_bold_0','B_mincho_1','C_bold_0','C_ipa_0','C_med_0','C_mincho_0','D_med_0','D_wqy_0','E_ipa_0','E_mincho_1','E_wqy_2','E_serif_3','G_ipa_0','G_med_0','G_wqy_0')]
src=src.replace("J=json.load(open('men.json'))","J={'_kt/'+k+'.jpg':[(c,x,y) for x,y,c in G[k]] for k in pick}").replace("k=W/1400","k=W/(await g.evaluate('photoHi?photoHi.W:photo.width'))")
a=src.index("      print(v,im"); b=src.index("    await b.close()")
src=src[:a]+"""      r=[(c,t) for c,t,_ in got]; one=[x for x in r if len(x[0])==1]; fk=[x for x in r if len(x[0])==2]; RES.setdefault(v,{})[im]=got
      print(v,im[4:],'本物',sum(c==t for c,t in one),'/',len(one),'？',sum(t=='？' for c,t in one),' 作り物を？か空欄',sum(t in('？','') for c,t in fk),'/',len(fk),flush=True)
"""+src[b:]
src=src.replace("asyncio.run(main())","RES={}\nasyncio.run(main())\njson.dump(RES,open('kt_'+sys.argv[1]+'.json','w'),ensure_ascii=False)")
exec(src)
