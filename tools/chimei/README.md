# 地名・駅名の辞書 chimei-N.bin の作り方（ver.5.5 から）

1. 元データを src/ に置く
   - 駅：github.com/Seo-4d696b75/station_database の out/main/station.csv と out/extra/station.csv（廃止された駅も。CC BY 4.0）
     → src/out_main_station.csv、src/out_extra_station.csv
   - 住所：github.com/geolonia/japanese-addresses の data/latest.csv（アドレス・ベース・レジストリ等が元。大字・町丁目のカナ）→ src/geo.csv
   - 郵便番号の地名：アプリの places-1.bin（そのまま読む）
2. app.json（アプリの MUNI と CITIES を書き出した物）と kread.json（漢字の音訓・名乗り）を作る（build.py の上のほうのメモ参照。index.html の MUNI・CITIES・RAW・NANORI から）
3. `python3 build.py` … 同じ市町村の中で、前と後ろの共通部分から地名を1つずつに分ける（厚田区濃昼→濃昼＝ごきびる）。分け目の読みが漢字の読みと合う時だけ。→ places.json・sup.json
3b. 国土地理院の地名情報：`python3 gsi_fetch.py experimental_nrpt` と `experimental_nnfpt`（cyberjapandata.gsi.go.jp への通信の許可が要る。/home/claude/gsi に jsonl）
4. `python3 final.py` … 駅と extra.txt（使う人から教わった字・ほかのデータにない小さな字）を足して ../../chimei-N.bin を作る
   - 1行目：#場所1|場所2|…　2行目から：字<TAB>読み<TAB>種類（s駅 x廃止の駅 p地名 n名字）<TAB>場所の番号（4つまで、多い時は +）
5. 作り直したら名前の番号を上げる（chimei-1.bin → chimei-2.bin）。index.html の loadChimei と prefetchAll の名前も。

教わった地名は extra.txt に「字<TAB>読み<TAB>場所<TAB>種類」で足す。quiz.txt は難読地名クイズの答えで、入っているか確かめる用。
