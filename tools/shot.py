"""5案をPC幅で撮影＋実測（JSエラー・画像切れ・横はみ出し・薬ポップアップが開くか）→ shots/*.png, shots.json
usage: (cd .. && python3 -m http.server 8791 &)  python3 tools/shot.py"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; U = 'http://localhost:8791/'
(R / 'shots').mkdir(exist_ok=True)
# 案ごとの撮影ステート：(名前, 見出し, その状態にするJS)
ST = {
 'a1': [('top', '開いた直後', ''), ('sym', '症状の段（スクロール途中）', "document.querySelector('#s-stomach').scrollIntoView()"),
        ('guide', '下の章（フレーズ→受診目安）', "document.querySelector('#phrases').scrollIntoView()"), ('sos', '緊急番号', "document.querySelector('#emergency').scrollIntoView()")],
 'a2': [('top', '開いた直後（Feverが開いている）', ''), ('other', '下段の症状を押した時', "document.querySelector('[data-t=diarrhea]').click();scrollTo(0,300)"),
        ('guide', 'フレーズ・受診目安', "document.querySelector('#phrases').scrollIntoView()"), ('sos', '緊急番号の帯', "document.querySelector('#doctor').scrollIntoView()")],
 'a3': [('top', '開いた直後（症状→薬→詳細）', ''), ('other', '別の症状を押した時', "document.querySelector('[data-go=diarrhea]').click();document.querySelectorAll('#c2 [data-med]')[1].click()"),
        ('guide', 'フレーズ', "document.querySelector('[data-go=phrases]').click()"), ('sos', '緊急番号', "document.querySelector('[data-go=emergency]').click()")],
 'a4': [('top', '開いた直後（18品の棚）', ''), ('other', '症状で絞った時', "document.querySelector('[data-c=throat]').click()"),
        ('guide', '受診目安（棚の下）', "document.querySelector('#doctor').scrollIntoView()")],
 'a5': [('top', '表紙と目次', ''), ('other', '症状の見開き', "go(3)"), ('guide', 'フレーズの見開き', "go(5)"), ('sos', '受診目安＋緊急', "go(6)")],
}
CHECK = """(()=>({wide:document.documentElement.scrollWidth>innerWidth+1,
 broken:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src),
 small:[...document.querySelectorAll('body *')].filter(e=>e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&e.offsetParent&&parseFloat(getComputedStyle(e).fontSize)<12).length}))()"""
out = {}; ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    for W, Hh in ((1280, 800), (1440, 900)):
        pg = b.new_page(viewport={'width': W, 'height': Hh}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        for k, states in ST.items():
            for sid, label, js in states:
                pg.goto(f'{U}{k}/', wait_until='networkidle'); pg.wait_for_timeout(250)
                if js: pg.evaluate(js); pg.wait_for_timeout(500)
                c = pg.evaluate(CHECK)
                e = out.setdefault(k, {}).setdefault(sid, {'label': label}); e[f'{W}'] = c
                ok &= not c['wide'] and not c['broken'] and not c['small']
                if W == 1280: pg.screenshot(path=str(R / f'shots/{k}-{sid}.png'))
            pg.goto(f'{U}{k}/', wait_until='networkidle'); pg.wait_for_timeout(250)
            if k == 'a5': pg.evaluate('go(1)'); pg.wait_for_timeout(300)
            pg.locator('[data-med]').first.click(); pg.wait_for_timeout(600)
            opened = pg.evaluate("document.querySelector('#pop').open || !!document.querySelector('#c3 .pc')")
            out[k][f'med{W}'] = opened; ok &= opened
            if W == 1280:
                pg.screenshot(path=str(R / f'shots/{k}-pop.png'))
                if k in ('a1', 'a2', 'a4'): pg.keyboard.press('Escape'); pg.wait_for_timeout(300); pg.screenshot(path=str(R / f'shots/{k}-full.png'), full_page=True)
        print(W, 'errors:', errs[:3]); ok &= not errs; pg.close()
    b.close()
(R / 'shots.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
for k, v in out.items(): print(k, {s: (x if isinstance(x, bool) else {w: (x[w]['wide'], len(x[w]['broken']), x[w]['small']) for w in ('1280', '1440')}) for s, x in v.items()})
print('OK' if ok else 'NG'); sys.exit(0 if ok else 1)
