"""깡픽스 카드 렌더러: python3 render.py spec.json [출력폴더]  -> {slug}-01.png ... (1080x1350)
"bg" 경로는 저장소 루트 기준. 배경이 없으면 "bg"를 빼면 된다.

spec.json 예시
{
  "category": "경제",
  "slug": "openai-shock",
  "cover": {"bg": "bg.jpg", "title": ["오픈AI 쇼크 한 방에", "[[5% 무너진]] 증시."], "subtitle": "매도 사이드카까지 잇따라..."},
  "what":   {"title": ["..."], "body": [{"label": "12월 4일", "text": "..."}], "tease": "...다음 장이 궁금한 문장"},
  "sowhat": {"title": ["..."], "body": [...], "tease": "..."}
}
[[단어]] 는 오렌지 강조. what/sowhat 이 없으면 1장짜리.
"""
import html, json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
FONT = HERE / "node_modules/@fontsource"
ORANGE, BG = "#FF7A1A", "#111111"

CSS = f"""
@font-face {{ font-family:'BHS'; src:url('{FONT}/black-han-sans/files/black-han-sans-korean-400-normal.woff2'); }}
@font-face {{ font-family:'BHS'; src:url('{FONT}/black-han-sans/files/black-han-sans-latin-400-normal.woff2'); unicode-range:U+0000-00FF; }}
@font-face {{ font-family:'NSK'; font-weight:400; src:url('{FONT}/noto-sans-kr/files/noto-sans-kr-korean-400-normal.woff2'); }}
@font-face {{ font-family:'NSK'; font-weight:500; src:url('{FONT}/noto-sans-kr/files/noto-sans-kr-korean-500-normal.woff2'); }}
@font-face {{ font-family:'NSK'; font-weight:700; src:url('{FONT}/noto-sans-kr/files/noto-sans-kr-korean-700-normal.woff2'); }}
@font-face {{ font-family:'NSK'; font-weight:900; src:url('{FONT}/noto-sans-kr/files/noto-sans-kr-korean-900-normal.woff2'); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; background:{BG}; color:#fff; font-family:'NSK','Noto Sans CJK KR',sans-serif; overflow:hidden; word-break:keep-all; }}
.card {{ position:relative; width:1080px; height:1350px; overflow:hidden; }}
.bg {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:top; }}
.fade {{ position:absolute; left:0; right:0; bottom:0; height:760px; background:linear-gradient(rgba(17,17,17,0) 0%, rgba(17,17,17,.82) 38%, {BG} 62%); }}
.head {{ position:absolute; left:72px; right:72px; top:68px; display:flex; align-items:center; gap:22px; }}
.pill {{ background:{ORANGE}; color:#111; font-weight:900; font-size:30px; padding:8px 26px; border-radius:999px; }}
.pick {{ font-weight:700; font-size:26px; letter-spacing:3px; color:#fff; }}
.page {{ margin-left:auto; font-weight:500; font-size:26px; letter-spacing:2px; color:#999; }}
.title {{ font-family:'BHS'; font-weight:400; line-height:1.22; letter-spacing:-1px; }}
.title em {{ font-style:normal; color:{ORANGE}; }}
.cover-text {{ position:absolute; left:72px; right:72px; bottom:190px; }}
.cover-text .title {{ font-size:104px; }}
.sub {{ margin-top:30px; font-size:38px; font-weight:500; color:#cfcfcf; }}
.inner {{ position:absolute; left:72px; right:72px; top:210px; }}
.sec {{ color:{ORANGE}; font-weight:900; font-size:30px; letter-spacing:4px; }}
.inner .title {{ font-size:88px; margin-top:26px; }}
.body {{ margin-top:70px; }}
.item {{ margin-top:44px; }}
.lbl {{ font-size:30px; font-weight:700; color:{ORANGE}; }}
.txt {{ font-size:40px; font-weight:500; line-height:1.5; margin-top:8px; color:#eee; }}
.tease {{ position:absolute; left:72px; right:72px; bottom:200px; font-size:40px; font-weight:700; line-height:1.5; color:#fff; }}
.foot {{ position:absolute; left:72px; right:72px; bottom:72px; border-top:1px solid #3a3a3a; padding-top:26px; text-align:right; font-size:26px; color:#bbb; font-weight:500; }}
.foot b {{ font-family:'BHS'; font-weight:400; color:#fff; font-size:30px; margin-right:8px; }}
.foot .h {{ color:{ORANGE}; }}
"""


def t(s):
    s = html.escape(s)
    return re.sub(r"\[\[(.+?)\]\]", r"<em>\1</em>", s)


def title(lines):
    return '<div class="title">' + "<br>".join(t(l) for l in lines) + "</div>"


def head(cat, page=None):
    p = f'<span class="page">{page}</span>' if page else ""
    return f'<div class="head"><span class="pill">{html.escape(cat)}</span><span class="pick">TODAY\'S KKANG PICK</span>{p}</div>'


FOOT = '<div class="foot"><b>KKANG</b>깡픽스 <span class="h">@kkangfix.news</span></div>'


def cover(spec):
    c = spec["cover"]
    bg = f'<img class="bg" src="{(HERE / c["bg"]).as_uri()}"><div class="fade"></div>' if c.get("bg") else ""
    sub = f'<div class="sub">{t(c["subtitle"])}</div>' if c.get("subtitle") else ""
    return f'<div class="card">{bg}{head(spec["category"])}<div class="cover-text">{title(c["title"])}{sub}</div>{FOOT}</div>'


def inner(spec, key, sec, page):
    c = spec[key]
    items = ""
    for b in c["body"]:
        lbl = f'<div class="lbl">{t(b["label"])}</div>' if b.get("label") else ""
        items += f'<div class="item">{lbl}<div class="txt">{t(b["text"])}</div></div>'
    tease = f'<div class="tease">{t(c["tease"])}</div>' if c.get("tease") else ""
    return f'<div class="card">{head(spec["category"], page)}<div class="inner"><div class="sec">{sec}</div>{title(c["title"])}<div class="body">{items}</div></div>{tease}{FOOT}</div>'


def main(path, outdir=None):
    spec = json.loads(Path(path).read_text())
    n = 3 if spec.get("what") else 1
    pages = [("01", cover(spec))]
    if n == 3:
        pages += [("02", inner(spec, "what", "WHAT HAPPENED", "02 / 03")), ("03", inner(spec, "sowhat", "SO WHAT", "03 / 03"))]
    out = Path(outdir) if outdir else HERE / "out"; out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for num, body in pages:
            f = HERE / "out" / f'{spec.get("slug","card")}-{num}.html'; f.parent.mkdir(exist_ok=True)
            f.write_text(f"<!DOCTYPE html><html lang=ko><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>")
            pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            png = out / f'{spec.get("slug","card")}-{num}.png'
            pg.screenshot(path=str(png)); print(png)
        b.close()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
