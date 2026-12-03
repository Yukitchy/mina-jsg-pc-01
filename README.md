# Sick Guide Japan PC表示 5案ボード
- 各案 `a1`〜`a5/index.html`（骨格が案ごとに別）。共通部品は `core.js` / `core.css`、中身は本番 japan-sick-guide の `data.js` / `meds.js` / `img/` の写し
- 撮影と実測: `python3 -m http.server 8791 &` → `/usr/local/bin/python3 tools/shot.py` → `tools/board.py`
