"""Whole-site quality check. Run from the project root:

    python3 _source/qa.py              # content + structure checks
    python3 _source/qa.py --browser    # also opens every page in Chromium (needs Playwright)

Prints every problem found and a list of the TODO notes still waiting for Wong Wai Sing.
Exit code 1 if any problem is found.
"""
import html
import json
import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
EN = sorted(p for p in ROOT.glob("*.html"))
ZH = sorted(p for p in (ROOT / "cn").glob("*.html"))
PAGES = EN + ZH
ALLOWED_PLACEHOLDERS = {"{{DOMAIN}}", "{{STORY_EN}}", "{{STORY_ZH}}"}
problems = []


def bad(page, what, detail=""):
    problems.append(f"{page.relative_to(ROOT).as_posix()}: {what} {detail}".rstrip())


class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.h1, self.labels_for, self.inputs, self.imgs, self.slots = [], 0, set(), [], [], []
        self.label_depth = 0
        self.html_lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.html_lang = a.get("lang")
        if tag == "h1":
            self.h1 += 1
        if tag == "label":
            self.label_depth += 1
            if a.get("for"):
                self.labels_for.add(a["for"])
        if tag in ("input", "select", "textarea") and a.get("type") not in ("hidden",):
            self.inputs.append((a, self.label_depth > 0))
        if tag == "img":
            self.imgs.append(a)
        if a.get("data-slot"):
            self.slots.append(a)

    def handle_endtag(self, tag):
        if tag == "label":
            self.label_depth -= 1


# ---------------------------------------------------------------- 1. EN / ZH parity
for p in EN:
    if not (ROOT / "cn" / p.name).exists():
        bad(p, "has no Chinese version")
for p in ZH:
    if not (ROOT / p.name).exists():
        bad(p, "has no English version")

# ---------------------------------------------------------------- 2. page-by-page checks
FORBIDDEN = [
    (r"[\w.+-]+@[\w-]+\.[a-z]{2,}", "email address"),
    (r"(?i)legacy video", "Legacy Video"),
    (r"(?i)video (call|consult)|视频", "video consultation"),
    (r"(?i)\bevening\b|晚上", "evening hours"),
    (r"RM\s?\d(?![\d.,]*\s?(billion|亿))|RM\d+亿(?<!RM290亿)", "RM price"),
    (r"(?i)facebook\.com|instagram\.com|tiktok\.com|linkedin\.com|twitter\.com|x\.com/", "social media link"),
    (r"中国大陆|大陆地区|中国香港|中国台湾|中国澳门", "wording the owner asked to avoid"),
]
todos = {}
used_slots = set()
for p in PAGES:
    s = p.read_text(encoding="utf-8")
    zh = p.parent.name == "cn"
    body = re.sub(r"<script[^>]*>.*?</script>", "", s, flags=re.S)
    visible = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    for pat, name in FORBIDDEN:
        for m in re.finditer(pat, visible):
            bad(p, f"forbidden content ({name}):", repr(visible[max(0, m.start() - 25):m.end() + 15]))
    for ph in set(re.findall(r"\{\{[A-Z_]+\}\}", s)) - ALLOWED_PLACEHOLDERS:
        bad(p, "unknown placeholder", ph)
    if re.search(r"\[\[[a-z]+:|%%[A-Z]+%%", s):
        bad(p, "unexpanded build macro")

    # head
    t = re.search(r"<title>(.*?)</title>", s)
    d = re.search(r'<meta name="description" content="(.*?)"', s)
    if not t or not d:
        bad(p, "missing title or description")
    else:
        tl, dl = len(html.unescape(t.group(1))), len(html.unescape(d.group(1)))
        if (not zh and (tl > 62 or dl > 160)) or (zh and (tl > 40 or dl > 90)):
            bad(p, f"title/description long ({tl}/{dl} characters)")
    if p.name != "404.html":
        if len(re.findall(r'rel="alternate" hreflang="(en|zh-Hans-MY|x-default)"', s)) != 3:
            bad(p, "hreflang tags incomplete")
        if 'rel="canonical"' not in s:
            bad(p, "no canonical")
    elif 'name="robots" content="noindex"' not in s:
        bad(p, "404 should be noindex")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            json.loads(block)
        except ValueError as e:
            bad(p, "JSON-LD does not parse", str(e))

    # structure
    sc = Scan()
    sc.feed(s)
    if sc.h1 != 1:
        bad(p, f"has {sc.h1} <h1> (should be 1)")
    if sc.html_lang != ("zh-Hans-MY" if zh else "en"):
        bad(p, "wrong <html lang>", str(sc.html_lang))
    dups = {i for i in sc.ids if sc.ids.count(i) > 1}
    if dups:
        bad(p, "duplicate id", ", ".join(sorted(dups)))
    for a, wrapped in sc.inputs:
        if a.get("type") == "search" and a.get("id") in sc.labels_for:
            continue
        if not (wrapped or a.get("id") in sc.labels_for or a.get("aria-label") or a.get("tabindex") == "-1"):
            bad(p, "form field without a label", a.get("name", "?"))
    for a in sc.imgs:
        if "alt" not in a:
            bad(p, "image without alt", a.get("src", ""))
    for a in sc.slots:
        used_slots.add(a["data-slot"])
        if not a.get("aria-label"):
            bad(p, "photo slot without description", a["data-slot"])
    if "<form" in s and len(re.findall(r'<form[^>]*data-wa-form', s)) > s.count('href="privacy.html"') - 1:
        bad(p, "a form without a Privacy Notice link")

    # links
    for href in re.findall(r'href="([^"#:?{]+\.html)(?:[#?][^"]*)?"', s):
        target = (ROOT / ("cn" if zh else "") / href) if p.name == "404.html" else (p.parent / href)
        if not target.resolve().exists():
            bad(p, "broken link", href)
    if p.name != "404.html":
        for href, anchor in re.findall(r'href="([\w./-]*\.html)?#([\w-]+)"', s):
            tf = (p.parent / href) if href else p
            if tf.exists() and f'id="{anchor}"' not in tf.read_text(encoding="utf-8"):
                bad(p, "link to a missing section", f"{href}#{anchor}")
    for h in re.findall(r'href="(tel:[^"]*)"', s):
        if h != "tel:+60175736665":
            bad(p, "wrong phone link", h)
    for h in re.findall(r'href="(https://wa\.me/[^"?]*)', s):
        if h != "https://wa.me/60175736665":
            bad(p, "wrong WhatsApp link", h)
    if 'href="privacy.html"' not in s:
        bad(p, "no link to the Privacy Notice")
    for m in re.finditer(r"360,000|200,000|6,500|RM29|RM290", visible):
        if "Rockwills" not in visible[max(0, m.start() - 1500):m.end() + 300]:
            bad(p, "group figure not labelled as Rockwills data", m.group(0))

    # TODO notes still open
    notes = [re.sub(r"\s+", " ", n).strip() for n in re.findall(r"<!--\s*TODO:?(.*?)-->", s, re.S)]
    if notes:
        todos[p.relative_to(ROOT).as_posix()] = notes

# ---------------------------------------------------------------- 3. site files
sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
for p in PAGES:
    if p.name == "404.html":
        continue
    path = "" if p.name == "index.html" else p.name
    loc = "{{DOMAIN}}/" + ("cn/" if p.parent.name == "cn" else "") + path
    if f"<loc>{loc}</loc>" not in sitemap:
        bad(p, "missing from sitemap.xml")
if "Sitemap:" not in (ROOT / "robots.txt").read_text(encoding="utf-8"):
    problems.append("robots.txt: no Sitemap line")
manifest = (ROOT / "IMAGE_MANIFEST.md").read_text(encoding="utf-8")
for slot in sorted(used_slots):
    if f"| {slot} |" not in manifest:
        problems.append(f"IMAGE_MANIFEST.md: slot {slot} missing")
for f in ("assets/css/style.css", "assets/js/main.js", "assets/img/flags/gb.svg", "assets/img/flags/cn.svg"):
    if not (ROOT / f).exists():
        problems.append(f"missing file {f}")

# ---------------------------------------------------------------- 4. colour contrast (WCAG AA)
def lum(hexc):
    c = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def blend(fg_rgba, bg):
    r, g, b, a = fg_rgba
    bb = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * a + y * (1 - a)):02X}" for x, y in zip((r, g, b), bb))


PAIRS = [  # (text, background, minimum, where)
    ("#3A3F47", "#FFFFFF", 4.5, "body text"),
    ("#6B7280", "#FFFFFF", 4.5, "muted text"),
    ("#6B7280", "#FAF8F4", 4.5, "muted text on warm sections"),
    ("#8A6510", "#FFFFFF", 4.5, "small gold text"),
    ("#8A6510", "#FBF3DC", 4.5, "gold tags (guide/service)"),
    ("#8A6510", "#FDF9EE", 4.5, "gold text on pale gold"),
    ("#A97E14", "#FBF3DC", 3.0, "slogan on gold band (large text)"),
    ("#A97E14", "#FFFFFF", 3.0, "slogan on white (large text)"),
    ("#1C1F24", "#D4A72C", 4.5, "primary buttons"),
    ("#1C1F24", "#25D366", 4.5, "WhatsApp buttons"),
    ("#1C1F24", "#F3F1EC", 4.5, "secondary buttons"),
    ("#D4A72C", "#1C1F24", 4.5, "gold on dark"),
    (blend((255, 255, 255, .72), "#1C1F24"), "#1C1F24", 4.5, "muted text on dark"),
    (blend((255, 255, 255, .55), "#14161A"), "#14161A", 4.5, "footer disclosure"),
    ("#B42318", "#FFFFFF", 4.5, "form errors"),
    ("#2E7D4F", "#EAF5EE", 4.5, "form success title"),
    ("#7EE2A8", "#1C1F24", 4.5, "'Copied' message"),
]
for fg, bg, need, where in PAIRS:
    r = ratio(fg, bg)
    if r < need:
        problems.append(f"contrast: {where} {fg} on {bg} = {r:.2f} (needs {need})")

# ---------------------------------------------------------------- 5. optional browser pass
if "--browser" in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for w in (320, 375, 768, 1280):
            ctx = b.new_context(viewport={"width": w, "height": 800}, is_mobile=w < 640)
            pg = ctx.new_page()
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            for p in PAGES:
                if p.name == "404.html":
                    continue  # needs a web server; checked separately
                errors.clear()
                pg.goto(p.as_uri())
                pg.wait_for_timeout(120)
                sw = pg.evaluate("document.documentElement.scrollWidth")
                if sw > w:
                    bad(p, f"wider than the screen at {w}px ({sw}px)")
                if errors:
                    bad(p, f"JavaScript error at {w}px", errors[0])
            ctx.close()
        b.close()

# ---------------------------------------------------------------- report
print(f"Checked {len(PAGES)} pages.")
if problems:
    print(f"\n{len(problems)} problem(s):")
    for x in problems:
        print("  -", x)
else:
    print("No problems found.")
print("\nStill to confirm with Wong Wai Sing (TODO notes in the pages):")
seen = {}
for page, notes in todos.items():
    for n in notes:
        seen.setdefault(n, []).append(page)
for n, pages in seen.items():
    print(f"  - {n}  [{', '.join(pages)}]")
sys.exit(1 if problems else 0)
