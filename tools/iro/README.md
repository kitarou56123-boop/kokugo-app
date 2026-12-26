# 地と字の明るさの差が小さい写真の試験（ver.7.17）
- `iromk.py`：薄い色の地に色の字（12枚120か所）→ `iro/`、`iromk2.py`：薄い白抜きと縦書き（6枚51か所）→ `iro2/`（どちらも先にフォルダを作る）
- `gjrun.py <版のフォルダ> 写真…`：写真にふりがなを付けて、読んだ行・自信・すき間の記録（`window.__gapLog`）を出す（`sdrun.py` を使う。http://localhost:8765/<版>/index.html）
- `irosc.py`：`iro_rel.txt`・`iro_pv.txt`（gjrun の出力）を採点
