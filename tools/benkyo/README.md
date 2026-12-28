# 勉強の問題（benkyo-5.bin）の作り方（ver.8.2）

1. `pip download jamdict-data --no-deps --no-binary :all:` で JMdict・KANJIDIC のデータ（jam.db）を取り出す
2. `ext.py` → W.json（言葉・読み・印）、`yoji_now.txt`（index.html の YOJI をそのまま書き出した物）
3. `build.py` → bank.json（wordfreq の日本語の頻度も使う）

4. `regrade.py` → **benkyo-5.bin**。小3〜小5 の問題は `grade.txt`（手で選んだ一覧）にある物だけ残し、字がやさしくても言葉が大人向けの物は 70（中学）・75（高校）へ。四字熟語は 6（中学）以上だけ。`tai_easy.txt`＝足したやさしい対義語（読み付き）。`imi_ko3〜5.txt`＝小学生向けの意味（その学年までの漢字だけ。`chk.py 学年` で確かめる）。`imi_kop.txt`＝ことわざの小学生向けの意味（`chkp.py`）。`imi_tai.txt`＝対義語・類義語の小学生向けの意味（学年|言葉|意味）

- 手で書いた物：`yoji_add.txt`（四字熟語）・`kot_add.txt`（ことわざ・故事）・`tai_add.txt`（対義語・類義語）・`juku.txt`（熟字訓・当て字）。教わった問題はここに足す。
- 1行：種類 番号 言葉 読み 字ごとの読み 書く字の場所 選択肢（対義語・類義語はもとの言葉） 意味
- `betsu_add.py`（ver.8.14）：bank2.json に、別の書き方の一覧 `betsu.txt` を9列目として、中学から上の対義語・類義語の意味 `imi_tai2.txt` を8列目に足し、**benkyo-8.bin**（アプリが使う物）を作る。regrade.py の後に必ず動かす。
- 小学6年（ver.8.17）：言葉と意味 `imi_ko6.txt`、もとの一覧に無かった言葉 `ko6_add.txt`（読みの区切り・書く字の場所）、えらぶ答え `ko6_dis.txt`、中学へ回すことわざ・四字熟語と書き直した意味 `ko6_kot.txt`。全部 `betsu_add.py` で入る。
- 中学の書き（ver.8.24）：`kaki_j.txt`＝手で選んだ普段使う言葉（C 中学の漢字・S 小学校の漢字・T 対義語類義語）。`kaki_add.py もと 新しい物` で10列目に印 j。betsu_add.py の後に必ず動かす（今の benkyo-9.bin は benkyo-8.bin から）。
- 特級（ver.8.26、`tokkyu/`）：`eki.txt`・`chi.txt`・`myo.txt`・`myo_tashika.txt`（手で選んだ候補。`!`＝ふつうに読めても入れる、`@県`）、`nozoku.txt`（読みが怪しい・紛らわしい物を外す）・`yasashii.txt`（有名で読めてしまう物を外す）→ `mk.py もと.bin 新しい.bin`（tokkyu の中で動かす）が、駅のデータ（github の Seo-4d696b75/station_database を /home/claude/toku/db に）・chimei・names と照らして、合う物だけ問題にする。`yomi_reg.py`＝漢字のふつうの読みで読めるかの判定。選択肢＝そのままの読み1つ＋ほかの難読の読み2つ。教わったら txt に足す。kaki_add.py の後に必ず動かす。
- 難関・最難関の「読み」（ver.8.32）：`yomi_add.py もと.bin 新しい.bin`（W.json・jam.db のある作業フォルダで。build.py と同じ場所に yomi8.txt・build_sim.py も置く）。特級まで足した後、いちばん最後に動かす。今の benkyo-12.bin は benkyo-11.bin から。
- 作り直して公開する時は benkyo-13.bin に名前を上げ、sw.js の OLD_DATA と PREFETCH_VER も。
- 試験：`stu.py e3,e4 wky`（言葉を全部解かせる。書く問題は KanjiVG の線をなぞる。te3.py と同じ場所に置く）
