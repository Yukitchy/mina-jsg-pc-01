"""見比べボード index.html と og.jpg を shots/ から作る。usage: python3 tools/board.py（先に shot.py）"""
import json, pathlib, html
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent; W = R / 'shots' / 'web'; W.mkdir(exist_ok=True)
BASE = 'https://yukitchy.github.io/mina-jsg-pc-01/'
D = json.loads((R / 'shots.json').read_text())
A = {
 'a1': ('左サイドバー', '説明書サイトの型。左に目次、右に全部を1本の読み物として流す',
        ['左の目次＝症状8つ（絵つき）＋章3つ。今読んでいる所に色が付く', '右は症状ごとに「左に症状名と受診の目安／右に薬の行」の2列で8つ続く', 'その下にフレーズ（2列）・受診目安（3列）・緊急番号（3列）', '赤い119の札は左下にいつも見えている']),
 'a2': ('上部ナビ＋症状グリッド', 'スマホの症状タイルをPCで4×2に広げる型。押したタイルの段の真下に薬が開く',
        ['症状8つを絵の大タイルで1画面に', '開いた段に薬3品を大きな箱写真のカードで横並び＋受診の目安', 'フレーズは4列、受診目安は3列、緊急番号は赤い帯で全幅', '右上の「Emergency 119」はスクロールしても残る']),
 'a3': ('3列ペイン', 'メールアプリの型。左＝症状と章、中＝その症状の薬、右＝薬の詳細',
        ['ページはスクロールしない。押すたびに右の列へ進む', '薬の詳細（成分・値段・Amazon）はポップアップでなく右の列にずっと出ている', 'フレーズ・受診目安・緊急は左の「Guide」から。中と右の列をまとめて使う', '緊急だけ左の一覧で赤字']),
 'a4': ('薬の棚＋右の常設欄', '18品の箱写真を最初から全部並べ、症状で絞る型',
        ['最初の画面に箱写真の棚（4列）。どの症状向けかと値段をカードの下に', '症状チップで絞ると、その症状の薬と受診の目安だけになる', '右の欄に緊急番号3つとフレーズ8つを常に出しておく', '受診目安は棚の下に3列']),
 'a5': ('ガイドブック見開き', '旅行ガイドの1冊として、左右2ページずつめくる型',
        ['表紙＋目次 → 症状2つずつ×4見開き → フレーズ → 受診目安＋緊急 → 免責、の7見開き', '右端の耳で章へ飛ぶ。←→キーでもめくれる', '目次の行を押すとそのページへ', '1見開きが1画面に収まるので、スクロールはしない']),
}
CAP = {'pop': '薬を押した時'}
def web(name, w=960):
    src = R / 'shots' / f'{name}.png'
    if not src.exists(): return None
    im = Image.open(src).convert('RGB'); im = im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS)
    im.save(W / f'{name}.webp', quality=84); return f'shots/web/{name}.webp', im.size
secs = []
for n, (k, (name, lead, pts)) in enumerate(A.items(), 1):
    states = [(s, v['label']) for s, v in D[k].items() if isinstance(v, dict)] + [('pop', CAP['pop'])]
    main = web(f'{k}-top')
    figs = []
    for s, label in states[1:]:
        src, (w, h) = web(f'{k}-{s}', 640)
        figs.append(f'<figure><a href="{src}" target="_blank"><img src="{src}" alt="" width="{w}" height="{h}" loading="lazy"></a><figcaption>{html.escape(label)}</figcaption></figure>')
    full = web(f'{k}-full', 480)
    if full: figs.append(f'<figure class="full"><a href="{full[0]}" target="_blank"><img src="{full[0]}" alt="" width="{full[1][0]}" height="{full[1][1]}" loading="lazy"></a><figcaption>ページ全体（縦に縮小）</figcaption></figure>')
    secs.append(f'''<section id="{k}"><div class="hd"><p class="no">案{n}</p><h2>{html.escape(name)}</h2><p class="lead">{html.escape(lead)}</p>
<ul>{"".join(f"<li>{html.escape(p)}</li>" for p in pts)}</ul><a class="go" href="{k}/" target="_blank">PCで触る →</a></div>
<figure class="main"><a href="{k}/" target="_blank"><img src="{main[0]}" alt="案{n} {html.escape(name)} 1280×800" width="{main[1][0]}" height="{main[1][1]}"></a><figcaption>開いた直後（1280×800）</figcaption></figure>
<div class="row">{"".join(figs)}</div></section>''')
page = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sick Guide Japan PC表示 5案ボード</title>
<meta name="description" content="Sick Guide Japan をPC幅で開いた時の見た目5案の見比べ">
<meta property="og:title" content="Sick Guide Japan PC表示 5案ボード"><meta property="og:description" content="左サイドバー／症状グリッド／3列ペイン／薬の棚／ガイドブック見開き">
<meta property="og:url" content="{BASE}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="img/sgj-fav-6-32.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#F7F7F4;color:#1D2522;font:15px/1.65 Inter,"Noto Sans JP",sans-serif}}
.wrap{{max-width:1400px;margin:0 auto;padding:48px 32px 96px}}
h1{{font-size:30px;margin:0 0 8px;letter-spacing:-.01em}}.sub{{color:#56625E;margin:0 0 6px;max-width:58em}}
nav.jump{{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 40px}}nav.jump a{{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid #E2E4DF;border-radius:10px;background:#fff;text-decoration:none;color:inherit;font-weight:600;font-size:14px}}
section{{border-top:1px solid #1D2522;padding:28px 0 40px;display:grid;grid-template-columns:300px 1fr;gap:20px 32px}}
.no{{margin:0;font:700 40px/1 Inter;color:#0B7A55;letter-spacing:-.03em}}
h2{{font-size:22px;margin:10px 0 6px}}.lead{{margin:0 0 10px}}
.hd ul{{margin:0 0 16px;padding-left:18px;font-size:13px;color:#3d4743}}.hd li{{margin:3px 0}}
.go{{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:12px;background:#1D2522;color:#fff;text-decoration:none;font-weight:600;font-size:14px}}
figure{{margin:0}}figure img{{display:block;width:100%;height:auto;border:1px solid #E2E4DF;border-radius:10px;background:#fff}}
figure.main img{{box-shadow:0 20px 50px #1D25221a}}
figcaption{{font-size:13px;font-weight:600;margin-top:6px;color:#3d4743}}
.row{{grid-column:2;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px;align-items:start}}
.row .full img{{max-height:420px;object-fit:cover;object-position:top}}
.note{{font-size:13px;color:#56625E;border-left:3px solid #0B7A55;padding:2px 0 2px 12px;margin:8px 0 0;max-width:62em}}
@media (max-width:900px){{section{{grid-template-columns:1fr}}.row{{grid-column:1}}.wrap{{padding:28px 16px 60px}}}}
</style></head><body><div class="wrap">
<h1>Sick Guide Japan <span style="display:inline-block">PC表示 5案</span></h1>
<p class="sub">本番（スマホ前提の1列）をPCで開いた時の組み方の見比べです。中身は本番の症状8・薬18品・フレーズ8・受診目安3段階・緊急連絡先3・免責をそのまま使い、写真も本番と同じものです。どの案も下固定タブは使っていないので、スマホのタブ案がどれに決まっても食い違いません。</p>
<p class="note">画像はすべて Chromium 1280×800 の実写（1440×900 でもはみ出し・画像切れ・12px未満の文字が0件なのを確認済み）。大きい画像を押すとその案が開きます。英字は ui-ux-pro-max が医療向けに推す Atkinson Hyperlegible、数字だけ Inter（斜線つきゼロを避けるため）。配色は本番の白・墨・薬局グリーン、赤は緊急だけ。</p>
<nav class="jump">{"".join(f'<a href="#{k}">案{i} {html.escape(v[0])}</a>' for i, (k, v) in enumerate(A.items(), 1))}</nav>
{"".join(secs)}
</div></body></html>'''
(R / 'index.html').write_text(page)
# OGP：5案の開いた直後を1枚に
og = Image.new('RGB', (1200, 630), '#F7F7F4'); tiles = [Image.open(R / f'shots/{k}-top.png').convert('RGB') for k in A]
big = tiles[0].resize((588, 368), Image.LANCZOS); og.paste(big, (8, 8))
for i, t in enumerate(tiles[1:]):
    og.paste(t.resize((294, 184), Image.LANCZOS), (604 + (i % 2) * 296, 8 + (i // 2) * 186))
from PIL import ImageDraw, ImageFont
d = ImageDraw.Draw(og); f = None
for fp in ('/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc', '/System/Library/Fonts/Hiragino Sans GB.ttc'):
    try: f = ImageFont.truetype(fp, 52); g = ImageFont.truetype(fp, 26); break
    except Exception: pass
d.text((40, 420), 'Sick Guide Japan', fill='#0B7A55', font=g)
d.text((40, 462), 'PC表示 5案', fill='#1D2522', font=f)
d.text((40, 540), '左サイドバー／症状グリッド／3列ペイン／薬の棚／見開き', fill='#56625E', font=g)
og.save(R / 'og.jpg', quality=86); print('board ok')
