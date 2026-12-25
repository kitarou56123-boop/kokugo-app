# ぼけた1字の試験（ver.7.14）
- 書体：github の google/fonts（Shippori Mincho・BIZ UDPGothic・Zen Old Mincho・M PLUS Rounded 1c・Klee One・Yuji Syuku、OFL）を /home/claude/fonts に置き、~/.fonts にも入れる。見比べに使う書体（Noto）とは別の物で試すため
- `men.py`→`menrun.py 版…`：1字ずつ離して書いた、ぼけた写真4枚（72字）のふりがな。`tr1.py 版…`：同じ写真をなぞる
- `one.py ポート 出力 個数`：エンジンの答えと候補。`th.py`：替える境目（ONE_MIN・ONE_GAP）を決める
- `d2.py`→`d3.py`（`dbl.py`）：Python での試作（ぼけの戻し方・組み合わせ）
