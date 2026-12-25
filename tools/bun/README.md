# 文の自然さで字を選ぶ（ver.7.11）の試験
- 文集：github の mmorise/rohan4600 と mmorise/ita-corpus（パブリックドメイン）。`sets.py` で dev.json（係数を決める用）と held.json（確かめだけの用）に分ける
- `app.py ポート 文.json 出力 始め とばし [写り方]`：アプリのまま読ませて、v5Ctx なし・ありを比べる → `cmp.py 1 出力…`
- `fxt.py`：正しい文をそのまま `fixLine` に通し、書き換えてしまう物を数える（0 のはず）
- `col.py`→`tune.js`：迷い所を集めて係数を決める（作業場所は /home/claude/waku/c）
