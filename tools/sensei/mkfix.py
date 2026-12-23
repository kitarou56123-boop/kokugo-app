# 国語辞典との食い違い（jb・jrb）から yofix-1.bin を作る
import json,re,gzip,sys
from cmp import nm
tag=sys.argv[1]; POS=json.load(open('pos.json')); J=json.load(open(f'jb_{tag}.json')); A=json.load(open(f'jrb_{tag}.json')); src={o['k']:o for f in('jm.json','jr.json') for o in json.load(open(f))}
K='[㐀-鿿々]'
NO=set('龍の口 荒磯 反し 包まれ あり得 歩こう 溺れ死ん 側から 迫り来る 迫り来 刃を交える 入り込み 入り込 避け 力尽 灼か 我が方 倒さ 降って し得る 思惑 その他に この期 堪能 赤褐色 幅広 借入 良い気 未だ 並べて 故か 賞で 在 同相 達川 入り方 襲い掛かる 射殺す 金に飽かし を回って を廻って 端から 右四つ 二色刷り 我が方 引き倒 手掛け 今日では 小雨決行 今日でも 彼の 御田 熟 如何 何れでも 一に 一木 一矢 一男 下田 外に 外 間中 丸本 三春 三省 桑田 高山 高峰 今日は 今日わ 上田 小枝 信義 清澄 滝川 中越 中原 二宮 入来 馬頭 末に 牧野 一子 和英 難波 八幡 金子 金石 深山 山野 新田 米倉 青梅 海山 杉戸 老松 英人 沢地 他人様 二色 観月 舟橋 甕 木部 三方 平生 四手 何の 達 度に 所で 此方 其方 何方も 達て 直に 他 辺 許り 来 出 以て 一握り 大樹 大水 清朝 木彫 御難 学 願 御 多目 一人子 雨模様 乗り越し 締め付け 飾り付け 盛り付け 弄る 負け越し 追手 番頭 文博 夜 出立て 粋が身を食う 上計 元久 永寿 忠恕 三身 水石 牟子 松樹 赤血球凝集 絵付け 捻くれる 打ち手 どの辺 この辺 その辺 放す 蒸す 煮干し この外 その外 間ずっと 下し 熟し 越し 弱き者 然 然う 人は人我は我 家に 上に 前に 中に 今に 先に 時に 共に 実に 誠に 正に 後に 内に 方に 手に 目に 気に 一人に 日に 生 生る 為 為る 成る 有る 居る 在る 無い 様に 直 直ぐ 当て 当たり 終 事 物 者 所 時 上 下 中'.split())
OLD={'archaism','obscure term','obsolete term'}
def names(k): return {nm(x) for x in POS.get(k,[[],[],[]])[2]}
E={}; stat={}
import pickle; F=pickle.load(open('conj.pkl','rb')); cut=0
def add(w,r,c=0):
  global cut
  if c and len({nm(x) for x in F.get(w,())}|{nm(r)})>1: cut+=1; return
  if w not in E: E[w]=r
G='かきくけこいっ'; V={'ku':'かきくけこい','gu':'がぎぐげごい','su':'さしすせそ','tsu':'たちつてとっ','nu':'なにぬねのん','bu':'ばびぶべぼん','mu':'まみむめもん','ru':'らりるれろっ','u':'わいうえおっ'}
for pri,B in((1,J),(0,A)):
  for k,want,got in B:
    if k in NO or k in E: continue
    o=src[k]; P,M,_=POS.get(k,[[],[],[]]); rs=o['a']+o['b']; r=rs[0]
    if re.search('[0-9０-９Ａ-Ｚａ-ｚA-Za-zα-ωΑ-Ω〇×○]',k) or len(k)<2 or len(k)>8: continue
    pure=re.fullmatch(K+'+',k)
    if re.search('[ぁ-ん]$',k) and {nm(x) for x in F.get(k,())}-{nm(x) for x in rs}: cut+=1; continue
    if not pri:
      if OLD&set(M): stat['古い']=stat.get('古い',0)+1; continue
      if pure and len(k)<=3 and nm(got.replace('？','')) in names(k): stat['名前']=stat.get('名前',0)+1; continue
      if pure and len(k)==2 and len(rs)>1 and not pri: continue
      if len(k)==2 and re.search('[にはでをがともへの]$',k): continue
    if pri and pure and len(k)<=3 and nm(got.replace('？','')) in names(k) and len(k)<3: 
      print('名前?',k,r,got); continue
    v=[p for p in P if re.match(r"(Godan|Ichidan) verb",p)]
    if v and re.search('[うくぐすつぬぶむる]$',k) and not any('archaic' in p for p in v):
      m=re.search(r"with '(\w+)' ending",v[0]) ; st,sr=k[:-1],r[:-1]
      if v[0].startswith('Ichidan'):
        if not re.search('[いきぎしじちにひびみりえけげせぜてでねへべめれ]$',sr): continue
        add(k,r)
        if re.search('[ぁ-ん]$',st) and len(st)>=2: add(st,sr,1); add(st+'れ',sr+'れ',1)
        continue
      if 'Iku' in v[0]: row='かきくけこっ'
      elif m and m[1] in V: row=V[m[1]]
      else: add(k,r); continue
      for c in row: add(st+c,sr+c,1)
    elif 'adjective (keiyoushi)' in P and k.endswith('い'):
      for c in 'いくかけさ': add(k[:-1]+c,r[:-1]+c,1)
    else: add(k,r)
# 総点検・人の付けたふりがなの「直す用」で見つけた物
print(stat)
H='底屈=ていくつ 背屈=はいくつ 正義=せいぎ 出口=でぐち 同様=どうよう 仕様=しよう 台詞=せりふ 惧れ=おそれ 煽ら=あおら 煽り=あおり 煽る=あおる 煽っ=あおっ 煽れ=あおれ 数多く=かずおおく 主に=おもに 縁の下=えんのした 合い間=あいま 着せ替え=きせかえ 盛り付け=もりつけ 締め付け=しめつけ 色ムラ=いろむら 誘起さ=ゆうきさ 云える=いえる 云う=いう 数え=かぞえ 失くし=なくし 失くす=なくす 失くさ=なくさ 悪どい=あくどい 計らい=はからい 亡い=ない 剝げ=はげ 剝がれ=はがれ 剝がし=はがし 剝がす=はがす 剝が=はが 魅かれ=ひかれ 村内=そんない 建屋=たてや 東端=とうたん 西端=せいたん 酒好き=さけずき 白板=はくばん 越前=えちぜん 昨夏=さくか 寛文=かんぶん 小楯=こだて 元夫=もとおっと 比島=ひとう 水上バイク=すいじょうばいく 真の=しんの 真に=しんに 大の=だいの 花の=はなの 水の=みずの 抔=など 仕上材=しあげざい 目先=めさき 鳩尾=みぞおち 雑魚=ざこ 河原=かわら 投網=とあみ 凸凹=でこぼこ 手札=てふだ 強面=こわもて 札付き=ふだつき 札付=ふだつき 船酔い=ふなよい 天晴れ=あっぱれ 火傷=やけど 茗荷谷=みょうがだに 唯唯諾諾=いいだくだく 流砂=りゅうさ 数多=あまた 博士号=はくしごう 余所行き=よそゆき 御母堂=ごぼどう 桑果=そうか 直向き=ひたむき 詩歌=しいか 供物=くもつ 魔除け=まよけ 護符=ごふ 本命星=ほんみょうしょう 河魚腹疾=かぎょのふくしつ 無頓着=むとんちゃく 氷霜=ひょうそう 恙なく=つつがなく 恙なし=つつがなし 弛ま=たゆま 人集り=ひとだかり 拭い=ぬぐい 拭う=ぬぐう 歪む=ゆがむ 歪み=ゆがみ 歪ん=ゆがん 歪め=ゆがめ 縞柄=しまがら 縦縞柄=たてじまがら 横縞柄=よこじまがら 爆買い=ばくがい 無茶振り=むちゃぶり 暑気払い=しょきばらい 入り口=いりぐち 出入り口=でいりぐち 昆布締め=こぶじめ 京染=きょうぞめ 江戸染=えどぞめ 小狡い=こずるい 小狡く=こずるく 五十歩百歩=ごじっぽひゃっぽ 十中八九=じっちゅうはっく 上下一心=しょうかいっしん 鶴の一声=つるのひとこえ 一昨年=おととし 叙々苑=じょじょえん 離れ部屋=はなれべや 行ってきます=いってきます 行って来ます=いってきます 行ってらっしゃい=いってらっしゃい 行ったり来たり=いったりきたり 多種多様=たしゅたよう 複雑多様=ふくざつたよう 滑落=かつらく 今日この頃=きょうこのごろ 長い間=ながいあいだ 下っ腹=したっぱら 他にも=ほかにも 城内=じょうない 女帝=じょてい 新入り=しんいり 船乗り=ふなのり 高峰=こうほう 出張所=しゅっちょうじょ 我が儘=わがまま 田畑=たはた 牧場=ぼくじょう 早急=さっきゅう 殆=ほとん 強いて=しいて'
for x in H.split():
  k,r=x.split('='); E[k]=r
E.pop('殆',None); E.pop('田畑',None); E.pop('牧場',None)
for k in NO|{'災害情報ハブ'}: E.pop(k,None)
for k in [k for k in E if re.search('腔|頭蓋',k)]: E.pop(k)   # 医学の読み（くう・ずがい）を優先
print('ぶつかり',cut); print(len(E)); t='\n'.join(f'{k}\t{v}' for k,v in E.items()); open('yofix.txt','w').write(t)
open('/home/claude/kokugo-app/yofix-1.bin','wb').write(gzip.compress(t.encode(),9)); import os; print(os.path.getsize('/home/claude/kokugo-app/yofix-1.bin'))
