# 言葉の意味（imi-1.bin、ver.7.0）の作り方

元のデータ（どちらも CC BY-SA 4.0。imi-*.bin も同じ条件）
- ウィクショナリー日本語版 dumps.wikimedia.org/jawiktionary（2026-12-01）
- ウィキペディア日本語版 dumps.wikimedia.org/jawiki（2026-12-01、約4.8GB を流しながら要る言葉だけ取る）

順番（/home/claude/wik で動かす）：`pg.py`（ページを取り出す）→ `ex2.py`（日本語の意味だけ抜き出す。性的・差別的な説明は外す）→ `var.py`・`words.py` → `dl.sh`（`flt.c` で絞る）→ `wp.py`（1文目を取る）→ `h3.py`（手で書いた意味 h1・h2・h4.txt を1つに）→ `mk1.py`（1つにまとめる。手で書いた物がいちばん強い。同じ名前の曲・漫画・会社などは外す）→ `build.py`（imi-1.bin）。
作り直して公開する時は imi-2.bin に名前を上げ、sw.js の OLD_DATA と PREFETCH_VER も。漢字1字の意味は imi1.txt（index.html の MEANRAW2）。
