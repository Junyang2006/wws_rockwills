#!/usr/bin/env python3
"""
WWS website builder.

You do NOT need this file to use or upload the website. It is the tool that was used to
generate the HTML pages, so that the header, footer and <head> are identical on every page.

How it works:
  _source/pages/en/<page>.html  -> /<page>.html        (English)
  _source/pages/zh/<page>.html  -> /cn/<page>.html     (Chinese)
Each source file starts with a JSON block between <!--META and META--> and then the page body.
Run from the project root:  python3 _source/build.py

If you edit a generated .html file by hand and then run this script again, your hand edit will be
overwritten. Edit the files in _source/pages instead, or stop using this script.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_source" / "pages"

PAGES = ["index", "about", "services", "will-writing", "trusts", "do-i-need-a-will",
         "talks", "talk-ipoh-church", "talk-utar-will-trust", "resources", "contact", "privacy", "404"]

# ---------------------------------------------------------------------------
# Fixed business data (must match _docs/SPEC.md)
# ---------------------------------------------------------------------------
PHONE_DISPLAY = "+60 17-573 6665"
TEL = "tel:+60175736665"
WA = "https://wa.me/60175736665"
ADDRESS = ("Lot No. S02, 2nd Floor, Hala Falim, AEON Big Falim Ipoh, No. 1, Jalan Lahat, "
           "Taman Mas Jaya, 30200 Ipoh, Perak, Malaysia")
MAPS = ("https://www.google.com/maps/search/?api=1&query="
        "AEON+Big+Falim+Ipoh%2C+No.+1%2C+Jalan+Lahat%2C+Taman+Mas+Jaya%2C+30200+Ipoh%2C+Perak")

# ---------------------------------------------------------------------------
# Strings used by the shared header / footer
# ---------------------------------------------------------------------------
T = {
    "en": {
        "lang_attr": "en", "og_locale": "en_MY",
        "skip": "Skip to content",
        "brand_title": "Rockwills Senior Estate Planner",
        "brand_label": "WWS, Wong Wai Sing, home page",
        "name": "Wong Wai Sing",
        "nav": {
            "services": "Services", "all": "All Services", "will": "Will Writing",
            "trust": "Trust Services", "custody": "Will Custody",
            "estate": "Estate Administration", "advisory": "Advisory & Family Office",
            "need": "Do I Need a Will?", "talks": "Talks", "about": "About",
            "resources": "Resources", "faq": "FAQ", "guides": "Guides",
        },
        "cta": "Book a Free Consultation",
        "menu_open": "Open menu", "menu_close": "Close menu", "menu": "Menu",
        "main_nav": "Main",
        "call": "Call", "whatsapp": "WhatsApp",
        "f_services": "Services", "f_learn": "Learn", "f_visit": "Visit", "f_contact": "Contact",
        "f_about_rw": "About Rockwills", "rw_about_url": "https://rockwills.com/about-rockwills/",
        "f_positioning": "Helping Perak families plan Wills and Trusts, with care.",
        "centre": "Rockwills Ipoh Will & Trust Services",
        "title_full": "Licensed Rockwills Senior Estate Planner",
        "hours": "Daily, 10:00 am – 5:00 pm",
        "walkin": "Walk-ins welcome",
        "directions": "Get directions",
        "privacy": "Privacy Notice",
        "copyright": "© <span data-year>2026</span> Wong Wai Sing | Licensed Rockwills Senior Estate Planner | Rockwills Ipoh Will &amp; Trust Services",
        "disclosure": "The Trust Services promoted by Rockwills Corporation Sdn Bhd and its franchisees are provided by Rockwills Trustee Berhad.",
        "disclosure_tr": "",
        "slogan_sub": "",
        "float_wa": "Chat on WhatsApp",
        "new_tab": "(opens in a new tab)",
    },
    "zh": {
        "lang_attr": "zh-Hans-MY", "og_locale": "zh_MY",
        "skip": "跳到主要内容",
        "brand_title": "Rockwills 持牌高级遗产规划师",
        "brand_label": "WWS 黄伟成，返回首页",
        "name": "黄伟成",
        "nav": {
            "services": "服务", "all": "全部服务", "will": "缮写遗嘱",
            "trust": "信托服务", "custody": "遗嘱保管",
            "estate": "遗产管理服务", "advisory": "咨询与家族办公室",
            "need": "我需要遗嘱吗？", "talks": "讲座", "about": "关于我",
            "resources": "资源", "faq": "常见问题", "guides": "指南",
        },
        "cta": "预约免费咨询",
        "menu_open": "打开菜单", "menu_close": "关闭菜单", "menu": "菜单",
        "main_nav": "主菜单",
        "call": "致电", "whatsapp": "WhatsApp",
        "f_services": "服务", "f_learn": "了解更多", "f_visit": "到访", "f_contact": "联系",
        "f_about_rw": "关于 Rockwills", "rw_about_url": "https://rockwills.com/cn/about-rockwills/",
        "f_positioning": "用心陪伴霹雳州家庭，做好遗嘱与信托规划。",
        "centre": "Rockwills 怡保遗嘱与信托服务",
        "title_full": "Rockwills 持牌高级遗产规划师",
        "hours": "每天 上午10时至下午5时",
        "walkin": "欢迎直接到访",
        "directions": "导航前往",
        "privacy": "隐私声明",
        "copyright": "© <span data-year>2026</span> 黄伟成 | Rockwills 持牌高级遗产规划师 | Rockwills 怡保遗嘱与信托服务",
        "disclosure": "The Trust Services promoted by Rockwills Corporation Sdn Bhd and its franchisees are provided by Rockwills Trustee Berhad.",
        "disclosure_tr": "由 Rockwills Corporation Sdn Bhd 及其加盟商推广的信托服务，均由 Rockwills Trustee Berhad 提供。",
        "slogan_sub": "我想给你最好的。",
        "float_wa": "WhatsApp 联系",
        "new_tab": "（在新分页打开）",
    },
}

# Which top-level nav item is "current" for each page
NAV_KEY = {
    "index": None, "about": "about", "services": "services", "will-writing": "services",
    "trusts": "services", "do-i-need-a-will": "need", "talks": "talks",
    "talk-ipoh-church": "talks", "talk-utar-will-trust": "talks", "resources": "resources", "contact": None, "privacy": None, "404": None,
}
# Which dropdown link is the current page
DROPDOWN_CURRENT = {"services": "services.html", "will-writing": "will-writing.html",
                    "trusts": "trusts.html"}

# ---------------------------------------------------------------------------
# Icons (simple inline SVGs, 24x24, stroke = currentColor)
# ---------------------------------------------------------------------------
def _svg(body, fill=False, size=24, cls="icon"):
    if fill:
        return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" '
                f'fill="currentColor" aria-hidden="true" focusable="false">{body}</svg>')
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" focusable="false">{body}</svg>')

ICON_PATHS = {
    "phone": '<path d="M5 3h3.2l1.6 4.4-2.2 1.5a11 11 0 0 0 7.5 7.5l1.5-2.2L21 15.8V19a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-circle": '<circle cx="12" cy="12" r="10"/><path d="M8.5 12h7M12.5 8.5 16 12l-3.5 3.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "house": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "building": '<path d="M4 21V5l8-2v18M12 7l8 2v12M2 21h20"/><path d="M7 8h2M7 12h2M7 16h2M15 12h2M15 16h2"/>',
    "document": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3.2 3.2 0 0 1 0 6.2M21 20c0-2.8-1.7-5.1-4.2-5.8"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "check-circle": '<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.7 2.7L16 10"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "heart": '<path d="M12 20s-7.5-4.6-9.2-9.4C1.6 7.2 3.8 4 7 4c2 0 3.6 1.1 5 3 1.4-1.9 3-3 5-3 3.2 0 5.4 3.2 4.2 6.6C19.5 15.4 12 20 12 20z"/>',
    "vault": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="12" cy="12" r="4"/><path d="M12 8v1.5M12 14.5V16M8 12h1.5M14.5 12H16M6 20v1.5M18 20v1.5"/>',
    "scale": '<path d="M12 3v18M7 21h10M5 7h14M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/>',
    "fingerprint": '<path d="M12 11v3.5c0 2.3-.6 4.4-1.7 6.2M8.6 6.3A6 6 0 0 1 18 11v2c0 1.6-.2 3.1-.6 4.5M6 9.8A6 6 0 0 0 6 11v2.5c0 1.8-.5 3.4-1.4 4.8M9 11a3 3 0 0 1 6 0v2.5c0 2.5-.6 4.8-1.8 6.8"/>',
    "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    "map": '<path d="M9 4 3 6.5v13.5l6-2.5 6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>',
    "award": '<circle cx="12" cy="9" r="6"/><path d="m8.5 14 -1.5 7 5-2.5 5 2.5-1.5-7"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "copy": '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
    "plane": '<path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/>',
    "paw": '<circle cx="5.5" cy="10" r="2"/><circle cx="9.5" cy="5.5" r="2"/><circle cx="14.5" cy="5.5" r="2"/><circle cx="18.5" cy="10" r="2"/><path d="M12 11c-3 0-6 4.5-6 7a2.5 2.5 0 0 0 3.5 2.2c1-.4 1.7-.7 2.5-.7s1.5.3 2.5.7A2.5 2.5 0 0 0 18 18c0-2.5-3-7-6-7z"/>',
    "child": '<circle cx="12" cy="5" r="2.5"/><path d="M8 21v-6l-2-1 2-5h8l2 5-2 1v6M10.5 21v-4h3v4"/>',
    "elder": '<circle cx="11" cy="4.5" r="2.2"/><path d="M8.5 21 10 13l-2.5-1L9 8h4l2 5M13 21v-5M17 13v8"/>',
    "self": '<circle cx="12" cy="8" r="3.5"/><path d="M5 21c0-3.9 3.1-7 7-7s7 3.1 7 7"/>',
    "coins": '<ellipse cx="9" cy="7" rx="6" ry="2.6"/><path d="M3 7v4c0 1.4 2.7 2.6 6 2.6s6-1.2 6-2.6V7"/><path d="M9 13.6V17c0 1.4 2.7 2.6 6 2.6s6-1.2 6-2.6v-4c0-1.4-2.7-2.6-6-2.6"/>',
    "refresh": '<path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/>',
    "presentation": '<path d="M3 4h18M4.5 4v10a1 1 0 0 0 1 1h13a1 1 0 0 0 1-1V4M12 15v3M8 21l4-3 4 3"/>',
    "quote": '<path d="M10 7H6a2 2 0 0 0-2 2v4h5v5H4M20 7h-4a2 2 0 0 0-2 2v4h5v5h-5" />',
}
WHATSAPP_PATH = ('<path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm0 18.13h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.18 8.18 0 0 1-1.26-4.37c0-4.54 3.7-8.23 8.24-8.23 2.2 0 4.27.86 5.82 2.42a8.18 8.18 0 0 1 2.41 5.82c0 4.54-3.7 8.24-8.22 8.24zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.13-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.28z"/>')


def icon(name, size=24, cls="icon"):
    if name == "whatsapp":
        return _svg(WHATSAPP_PATH, fill=True, size=size, cls=cls)
    if name not in ICON_PATHS:
        sys.exit(f"Unknown icon: {name}")
    return _svg(ICON_PATHS[name], size=size, cls=cls)


# ---------------------------------------------------------------------------
# Image slots: one registry so EN and ZH pages always share the same slot sizes
# name: (aspect ratio, recommended size px, what the photo should show)
# ---------------------------------------------------------------------------
SLOTS = {
    "home-hero-portrait": ("4/5", "1200 x 1500 (PNG with transparent background)", "Wong Wai Sing, cut-out half-body portrait, smiling, business attire, facing slightly left"),
    "home-problem-family": ("4/3", "1600 x 1200", "A Malaysian family at home (parents, children, maybe grandparents), warm and natural"),
    "home-strip-office": ("4/3", "1200 x 900", "The Ipoh service centre: shopfront or reception"),
    "home-strip-consultation": ("4/3", "1200 x 900", "Wong Wai Sing explaining a plan to clients across a table"),
    "home-strip-talk": ("4/3", "1200 x 900", "Wong Wai Sing giving a talk to a group"),
    "home-strip-signing": ("4/3", "1200 x 900", "A client signing a document (no personal data visible)"),
    "home-meet-portrait": ("3/4", "1200 x 1600", "Wong Wai Sing, tall portrait, at the office, friendly"),
    "home-lead-checklist": ("1/1", "1200 x 1200", "A handwritten checklist and pen on a desk"),
    "home-press-logos": ("8/1", "1600 x 200", "Logos of media that featured Wong Wai Sing (only with real features)"),
    "about-hero-portrait": ("4/5", "1200 x 1500 (PNG with transparent background)", "Wong Wai Sing, cut-out portrait (can be a different pose from the home page)"),
    "about-office-exterior": ("1/1", "1254 x 1254", "Outside of the service centre at AEON Big Falim, sign clearly visible"),
    "about-office-interior": ("4/3", "1448 x 1086", "Inside the service centre: consultation area"),
    "services-hero": ("4/3", "1600 x 1200", "A person signing a document"),
    "services-custody-vault": ("4/3", "1600 x 1200", "A secure document vault or safe (Rockwills custody centre photo if Rockwills allows)"),
    "services-estate-admin": ("4/3", "1600 x 1200", "Family members discussing paperwork calmly with an adviser"),
    "services-advisory": ("4/3", "1600 x 1200", "Business owner(s) in a meeting about succession planning"),
    "services-advisory-2": ("4/3", "1200 x 900", "A parent and child together, illustrating family continuity"),
    "will-hero": ("4/3", "1600 x 1200", "A client reading through a Will document with Wong Wai Sing"),
    "will-foreign": ("4/3", "1600 x 1200", "A family with overseas ties: e.g. a map, passports or a property abroad"),
    "trusts-hero": ("4/3", "1600 x 1200", "A parent with a young child, warm and protective"),
    "trusts-insurance-spotlight": ("4/3", "1600 x 1200", "A couple reviewing an insurance policy together"),
    "talks-hero-stage": ("4/3", "1600 x 1200", "Rows of red seats in an auditorium"),
    "talks-audience-logos": ("8/1", "1600 x 200", "Logos of organisations he has spoken for (only with their permission); section stays hidden until then"),
    "talks-church-cover": ("4/3", "1200 x 900", "Wong Wai Sing addressing the congregation in central Ipoh."),
    "talks-church-speaker-1": ("4/3", "1200 x 900", "Wong Wai Sing speaks to the congregation in Ipoh."),
    "talks-church-speaker-2": ("4/3", "1200 x 900", "Wong discusses the needs of children and other family members."),
    "talks-church-speaker-3": ("4/3", "1200 x 900", "Wong explains how trusts can help families plan for the future."),
    "talks-church-qa": ("4/3", "1200 x 900", "A member of the audience asks a question about wills."),
    "talks-church-draw": ("4/3", "1200 x 900", "The name of a lucky draw winner is read out."),
    "talks-church-prize": ("4/3", "1200 x 900", "A winner receives a prize."),
    "talks-church-gift": ("4/3", "1200 x 900", "The church organisers present Wong with a thank-you gift."),
    "talks-utar-cover": ("4/3", "1200 x 900", "Cover photo of the UTAR Will and Trust planning talk"),
    "talks-utar-detail-1": ("4/3", "1200 x 900", "Wong Wai Sing presenting at the UTAR lecture hall"),
    "talks-utar-detail-2": ("4/3", "1200 x 900", "Audience or group photo from the same UTAR talk"),
    "contact-portrait": ("1/1", "800 x 800", "Wong Wai Sing, friendly head-and-shoulders portrait (shown small and round)"),
    "contact-office-entrance": ("1/1", "1254 x 1254", "The service centre entrance at AEON Big Falim, so visitors recognise the shopfront"),
}

SLOT_USES = {}  # filled during build: slot -> {pages, alt_en, alt_zh}


def slot_html(name, aria, page, lang, extra_cls=""):
    if name not in SLOTS:
        sys.exit(f"Unknown image slot '{name}' on {lang}/{page}. Add it to SLOTS first.")
    ratio, size, _ = SLOTS[name]
    use = SLOT_USES.setdefault(name, {"pages": set(), "alt_en": "", "alt_zh": ""})
    use["pages"].add(page + ".html")
    use["alt_" + lang] = aria
    cls = "img-slot" + (" " + extra_cls if extra_cls else "")
    # Keep the macro and shared slot registry; render a real image only when supplied.
    photo = next((ROOT / "assets" / "img" / (name + ext)
                  for ext in (".webp", ".png", ".jpg", ".jpeg")
                  if (ROOT / "assets" / "img" / (name + ext)).is_file()), None)
    if photo:
        prefix = "../" if lang == "zh" else ""
        url = prefix + "assets/img/" + photo.name
        rw, rh = (int(v) for v in ratio.split("/"))
        eager = name in {"home-hero-portrait", "about-hero-portrait", "services-hero", "will-hero", "trusts-hero", "talks-hero-stage", "contact-portrait"}
        loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
        return (f'<div class="{cls} img-slot--loaded" data-slot="{name}" '
                f'style="aspect-ratio: {ratio}" aria-label="{html.escape(aria, quote=True)}">'
                f'<img src="{url}" alt="{html.escape(aria, quote=True)}" '
                f'width="{rw * 400}" height="{rh * 400}" {loading} decoding="async"></div>')
    label = f"{name} · {ratio.replace('/', ':')}"
    return (f'<div class="{cls}" data-slot="{name}" style="aspect-ratio: {ratio}" role="img" '
            f'aria-label="{html.escape(aria, quote=True)}"><span>{label}</span></div>')


# Rockwills-style first-person lines, shown with the same look as the main slogan.
#   key: (English line, Chinese line under it on cn/ pages, attribution or None)
#   Use in a page body: [[quote:key]]  or  [[quote:key|md]] (medium size)
QUOTES = {
    "wishes": ("Making your wishes come true!", "让您的心愿成真。", None),
    "future": ("I plan ahead for your bright future.", "为您的美好未来，提前做好规划。", None),
    "plan": ("I plan ahead for your bright future", "我提早规划，为你的美好未来。", None),
    "foreign": ("I want to protect my foreign assets", "我想保障我的海外资产。", None),
    "custody": ("I want my Will kept in a safe place", "我想把遗嘱放在安全的地方。", None),
    "trust": ("I want to deal with people I trust", "我想和信得过的人打交道。", None),
    "executor": ("I want someone experienced to be my Executor", "我想找有经验的人担任遗嘱执行人。", None),
    "wealth": ("I want you to inherit my wealth", "我想让你继承我的财富。", None),
    "legacy": ("The goal is not to live forever. The goal is to create something that will",
               "人生的目标不是永远活着，而是创造一些能长久留下来的东西。",
               {"en": "Chuck Palahniuk, award-winning author", "zh": "恰克·帕拉尼克（Chuck Palahniuk），获奖作家"}),
}


def quote_html(key, lang, size=""):
    if key not in QUOTES:
        sys.exit(f"Unknown quote '{key}'. Add it to QUOTES first.")
    text, zh, cite = QUOTES[key]
    cls = "slogan" + (f" slogan--{size}" if size else "")
    out = (f'<div class="quote-block"><p class="{cls}" lang="en"><span class="slogan__q slogan__q--open" aria-hidden="true">‘</span>'
           f'<span class="slogan__text">{text}</span>'
           f'<span class="slogan__q slogan__q--close" aria-hidden="true">’</span></p>')
    if lang == "zh":
        out += f'<p class="slogan-sub">{zh}</p>'
    if cite:
        out += f'<p class="slogan-cite">{cite[lang]}</p>'
    return out + "</div>"


def slogan_html(lang, size=""):
    if size == "home":
        lines = [QUOTES["wishes"][:2], ("I want you to always have the best.", T[lang]["slogan_sub"]), QUOTES["future"][:2]]
        slides = []
        for i, (text, translation) in enumerate(lines):
            subline = f'<span class="home-sub">{translation}</span>' if lang == "zh" else ""
            slides.append(f'<span class="home-line" aria-hidden="{str(bool(i)).lower()}">'
                          f'<span class="slogan" lang="en"><span class="slogan__q slogan__q--open" aria-hidden="true">‘</span>'
                          f'<span class="slogan__text">{text}</span><span class="slogan__q slogan__q--close" aria-hidden="true">’</span></span>{subline}</span>')
        return '<h1 id="hero-title" class="home-lines">' + "".join(slides) + '</h1>' 
    sub = T[lang]["slogan_sub"]
    sub_html = f'<span class="slogan__sub">{sub}</span>' if sub else ""
    cls = "slogan" + (f" slogan--{size}" if size else "")
    return (f'<p class="{cls}" lang="en"><span class="slogan__q slogan__q--open" aria-hidden="true">‘</span>'
            f'<span class="slogan__text">I want you to always have the best.</span>'
            f'<span class="slogan__q slogan__q--close" aria-hidden="true">’</span></p>' +
            (f'<p class="slogan-sub">{sub}</p>' if sub else ""))


# ---------------------------------------------------------------------------
# Shared parts
# ---------------------------------------------------------------------------
def nav_links(lang, page):
    n = T[lang]["nav"]
    return {
        "services": [("services.html", n["all"]), ("will-writing.html", n["will"]),
                     ("trusts.html", n["trust"]), ("services.html#custody", n["custody"]),
                     ("services.html#estate-admin", n["estate"]),
                     ("services.html#advisory", n["advisory"])],
        "resources": [("resources.html#faq", n["faq"]), ("resources.html#guides", n["guides"])],
    }


def dropdown_items(items, page):
    out = []
    for href, label in items:
        cur = ' aria-current="page"' if DROPDOWN_CURRENT.get(page) == href else ""
        out.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return "\n            ".join(out)


# ---------------------------------------------------------------------------
# Language menu (drop-down with flags)
#   SHOW_FLAGS = False removes the flag pictures and keeps the text only.
#   FLAG_EN: "gb" (UK flag) — matches the British spelling used on the site.
# ---------------------------------------------------------------------------
SHOW_FLAGS = True
FLAG_EN = "gb"
FLAG_ZH = "cn"
LANGS = [("en", "English", "EN", FLAG_EN), ("zh", "中文", "中文", FLAG_ZH)]


def lang_menu(lang, page, where):
    a = "" if lang == "en" else "../"
    label = {"en": "Language", "zh": "语言"}[lang]

    def href(code):
        if code == lang:
            return f"{page}.html"
        return f"cn/{page}.html" if code == "zh" else f"../{page}.html"

    def flag(code):
        if not SHOW_FLAGS:
            return ""
        f = FLAG_EN if code == "en" else FLAG_ZH
        return f'<img class="flag" src="{a}assets/img/flags/{f}.svg" alt="" width="21" height="14">'

    cur = next(l for l in LANGS if l[0] == lang)
    items = []
    for code, name, short, _ in LANGS:
        tag = "en" if code == "en" else "zh-Hans-MY"
        if code == lang:
            items.append(f'<li><a href="{href(code)}" lang="{tag}" aria-current="true">{flag(code)}<span>{name}</span>{icon("check", 18)}</a></li>')
        else:
            items.append(f'<li><a href="{href(code)}" lang="{tag}" hreflang="{tag}">{flag(code)}<span>{name}</span></a></li>')
    dark = " lang-menu--panel" if where == "m" else ""
    return (f'<div class="lang-menu{dark}" data-lang-menu>'
            f'<button class="lang-menu__btn" type="button" aria-expanded="false" aria-controls="lang-list-{where}" '
            f'aria-label="{label}: {cur[1]}">{flag(lang)}<span class="lang-menu__cur">{cur[2]}</span>{icon("chevron", 16, "icon icon--chev")}</button>'
            f'<ul class="lang-menu__list" id="lang-list-{where}">{"".join(items)}</ul></div>')


def rockwills_logo_html(compact=False):
    # Owner-approved, simplified gold interpretation of the Rockwills mark.
    mark = """<div class="rockwills-logo" aria-label="Rockwills — Will &amp; Trust Specialist">
      <svg class="rockwills-logo__quill" viewBox="0 0 100 112" aria-hidden="true" focusable="false"><path d="M17 46C8 42 14 31 27 26C44 19 68 22 77 34C87 49 66 66 41 65C25 64 23 58 32 57C45 56 46 81 61 94C75 107 88 97 93 91" fill="none" stroke="#cda652" stroke-width="4.4" stroke-linecap="round"/><path d="M28 101C36 82 38 67 47 45C57 20 66 5 80 2C82 17 70 36 60 47L50 48L57 53C47 66 40 79 32 91L28 101Z" fill="#d9b75e"/><path d="M29 101Q47 49 78 5M54 45L67 43M57 36L71 34" fill="none" stroke="#6d5125" stroke-width="1.5" stroke-linecap="round"/></svg>
      <div class="rockwills-logo__type"><div class="rockwills-logo__wordmark">Rockwills<sup>®</sup></div><div class="rockwills-logo__tagline">Will &amp; Trust Specialist</div></div>
    </div>"""


    if compact:
        return mark.replace(' — Will &amp; Trust Specialist', '').replace('<div class="rockwills-logo__tagline">Will &amp; Trust Specialist</div>', '')
    return mark


def header_html(lang, page):
    t = T[lang]; n = t["nav"]; key = NAV_KEY.get(page)
    links = nav_links(lang, page)
    lang_h = lang_menu(lang, page, "h")
    lang_m = lang_menu(lang, page, "m")

    def top(k, href, label):
        cur = ' aria-current="page"' if key == k else ""
        active = " is-active" if key == k else ""
        return f'<li class="main-nav__item"><a class="main-nav__link{active}" href="{href}"{cur}>{label}</a></li>'

    def dd(k, label, items):
        active = " is-active" if key == k else ""
        return (f'<li class="main-nav__item has-dropdown">\n'
                f'          <button class="main-nav__link main-nav__toggle{active}" type="button" aria-expanded="false" aria-controls="dd-{k}">{label}{icon("chevron", 16, "icon icon--chev")}</button>\n'
                f'          <ul class="dropdown" id="dd-{k}">\n            {dropdown_items(items, page)}\n          </ul>\n        </li>')

    def m_badge(k):
        return f'<span class="m-nav__current">{"Current" if lang == "en" else "当前页面"}</span>' if key == k else ""

    def m_group(k, label, items):
        active = " is-active" if key == k else ""
        return (f'<li class="m-nav__group">\n'
                f'        <button class="m-nav__toggle{active}" type="button" aria-expanded="false" aria-controls="m-{k}"><span>{label}</span><span class="m-nav__meta">{m_badge(k)}{icon("chevron", 20, "icon icon--chev")}</span></button>\n'
                f'        <ul class="m-nav__sub" id="m-{k}" hidden>\n          {dropdown_items(items, page)}\n        </ul>\n      </li>')

    def m_link(k, href, label):
        cur = ' aria-current="page"' if key == k else ""
        return f'<li><a class="m-nav__link" href="{href}"{cur}><span>{label}</span>{m_badge(k)}</a></li>'

    home = page == "index"
    back = "Back Home" if lang == "en" else "返回首页"
    return f"""<a class="skip-link" href="#main">{t['skip']}</a>
<!-- ===== HEADER START ===== -->
<header class="site-header" data-header>
  <div class="container site-header__inner">
    <a class="brand" href="{'#page-top' if home else 'index.html'}" aria-label="{back}" data-back="{back}" data-brand="{t['brand_label']}">
      {rockwills_logo_html(compact=True)}
      <span class="brand__switch"><span class="brand__mark">WWS</span><span class="brand__back">{back}</span></span>
      <span class="brand__text"><span class="brand__name">{t['name']}</span><span class="brand__title">{t['brand_title']}</span></span>
    </a>
    <nav class="main-nav" aria-label="{t['main_nav']}">
      <ul class="main-nav__list">
        {dd('services', n['services'], links['services'])}
        {top('need', 'do-i-need-a-will.html', n['need'])}
        {top('talks', 'talks.html', n['talks'])}
        {top('about', 'about.html', n['about'])}
        {dd('resources', n['resources'], links['resources'])}
      </ul>
    </nav>
    <div class="header-actions">
      {lang_h}
      <div class="header-cta">
        <a class="btn btn--primary btn--sm" href="contact.html">{t['cta']}</a>
        <a class="header-phone" href="{TEL}">{icon('phone', 16)}<span>{PHONE_DISPLAY}</span></a>
      </div>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="{t['menu_open']}" data-label-open="{t['menu_open']}" data-label-close="{t['menu_close']}"><span class="nav-toggle__label">{t['menu']}</span><span class="nav-toggle__bars" aria-hidden="true"></span></button>
    </div>
  </div>
</header>
<div class="m-nav" id="mobile-nav" hidden>
  <div class="m-nav__panel" role="dialog" aria-modal="true" aria-label="{t['menu']}">
    <div class="m-nav__head">
      <a class="m-nav__home" href="{'#page-top' if home else 'index.html'}">{back}</a>
      <button class="m-nav__close" type="button" aria-label="{t['menu_close']}"><span>{'Close' if lang == 'en' else '关闭菜单'}</span>{icon('close', 20)}</button>
    </div>
    <div class="m-nav__top">
      {lang_m}
    </div>
    {rockwills_logo_html()}
    <ul class="m-nav__list">
      {m_group('services', 'Our Services' if lang == 'en' else '我们的服务', links['services'])}
      {m_link('need', 'do-i-need-a-will.html', n['need'])}
      {m_link('talks', 'talks.html', 'Talks &amp; Events' if lang == 'en' else '讲座与活动')}
      {m_link('about', 'about.html', 'About Wong Wai Sing' if lang == 'en' else '关于黄伟成')}
      {m_group('resources', n['resources'] if lang == 'en' else '实用资讯', links['resources'])}
    </ul>
    <div class="m-nav__contact">
      <h2 class="m-nav__contact-title">{'Contact Us' if lang == 'en' else '联系我们'}</h2>
      <div class="m-nav__actions">
        <a class="btn btn--primary btn--block" href="contact.html">{icon('calendar', 18)}<span>{'Book Consult' if lang == 'en' else '预约咨询'}</span></a>
        <a class="btn btn--whatsapp btn--block" href="{WA}" data-wa>{icon('whatsapp', 20)}<span>{t['whatsapp']}</span></a>
      </div>
    </div>
  </div>
</div>
<!-- ===== HEADER END ===== -->"""


def footer_html(lang, page):
    t = T[lang]; n = t["nav"]
    links = nav_links(lang, page)
    svc = "\n            ".join(f'<li><a href="{h}">{l}</a></li>' for h, l in links["services"])
    tr = f'<p class="site-footer__disclosure-tr">{t["disclosure_tr"]}</p>' if t["disclosure_tr"] else ""
    return f"""<!-- ===== FOOTER START ===== -->
<footer class="site-footer">
  <div class="container">
    <div class="site-footer__grid">
      <div class="site-footer__brand">
        {rockwills_logo_html()}
        <a class="brand brand--footer" href="index.html" aria-label="{t['brand_label']}">
          <span class="brand__mark">WWS</span>
          <span class="brand__text"><span class="brand__name">{t['name']}</span><span class="brand__title">{t['brand_title']}</span></span>
        </a>
        <p class="site-footer__centre">{t['centre']}</p>
        {slogan_html(lang, 'footer')}
      </div>
      <div class="site-footer__col" data-footer-col>
        <h2 class="site-footer__h"><button class="site-footer__toggle" type="button" aria-expanded="false">{t['f_services']}{icon('chevron', 18, 'icon icon--chev')}</button></h2>
        <ul class="site-footer__links">
            {svc}
        </ul>
      </div>
      <div class="site-footer__col" data-footer-col>
        <h2 class="site-footer__h"><button class="site-footer__toggle" type="button" aria-expanded="false">{t['f_learn']}{icon('chevron', 18, 'icon icon--chev')}</button></h2>
        <ul class="site-footer__links">
            <li><a href="do-i-need-a-will.html">{n['need']}</a></li>
            <li><a href="resources.html#faq">{n['faq']}</a></li>
            <li><a href="resources.html#guides">{n['guides']}</a></li>
            <li><a href="talks.html">{n['talks']}</a></li>
            <li><a href="about.html">{n['about']}</a></li>
            <li><a href="{t['rw_about_url']}" target="_blank" rel="noopener">{t['f_about_rw']}<span class="visually-hidden"> {t['new_tab']}</span></a></li>
        </ul>
      </div>
      <div class="site-footer__col" data-footer-col>
        <h2 class="site-footer__h"><button class="site-footer__toggle" type="button" aria-expanded="false">{t['f_visit']}{icon('chevron', 18, 'icon icon--chev')}</button></h2>
        <ul class="site-footer__links site-footer__links--plain">
            <li class="site-footer__info">{icon('pin', 18)}<span>{ADDRESS}</span></li>
            <li class="site-footer__info">{icon('clock', 18)}<span>{t['hours']}<br>{t['walkin']}</span></li>
            <li><a class="site-footer__link-strong" href="{MAPS}" target="_blank" rel="noopener">{t['directions']}{icon('arrow', 16)}<span class="visually-hidden"> {t['new_tab']}</span></a></li>
        </ul>
      </div>
      <div class="site-footer__col site-footer__col--contact">
        <h2 class="site-footer__h site-footer__h--static">{t['f_contact']}</h2>
        <ul class="site-footer__links site-footer__links--plain">
            <li><a class="site-footer__contact" href="{TEL}">{icon('phone', 18)}<span>{PHONE_DISPLAY}</span></a></li>
            <li><a class="site-footer__contact" href="{WA}" data-wa>{icon('whatsapp', 18)}<span>{t['whatsapp']}</span></a></li>
        </ul>
        <a class="btn btn--primary btn--sm site-footer__cta" href="contact.html">{t['cta']}</a>
      </div>
    </div>
    <div class="site-footer__bottom">
      <p>{t['copyright']}</p>
      <p><a href="privacy.html">{t['privacy']}</a></p>
      <p class="site-footer__disclosure">{t['disclosure']}</p>
      {tr}
    </div>
  </div>
</footer>
<!-- ===== FOOTER END ===== -->
<a class="wa-float" href="{WA}" data-wa aria-label="{t['float_wa']}">{icon('whatsapp', 30)}</a>
 """


def business_jsonld(lang):
    data = {
        "@context": "https://schema.org",
        "@type": "LegalService",
        "name": "Rockwills Ipoh Will & Trust Services – Wong Wai Sing" if lang == "en"
                else "Rockwills 怡保遗嘱与信托服务 – 黄伟成",
        "url": "{{DOMAIN}}/" + ("" if lang == "en" else "cn/"),
        "image": "{{DOMAIN}}/assets/img/home-hero-portrait.webp",
        "telephone": "+60175736665",
        "priceRange": "Free consultation",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Lot No. S02, 2nd Floor, Hala Falim, AEON Big Falim Ipoh, No. 1, Jalan Lahat, Taman Mas Jaya",
            "addressLocality": "Ipoh", "addressRegion": "Perak",
            "postalCode": "30200", "addressCountry": "MY",
        },
        "openingHours": "Mo-Su 10:00-17:00",
        "areaServed": [{"@type": "City", "name": "Ipoh"}, {"@type": "State", "name": "Perak"}],
        "availableLanguage": ["English", "Mandarin Chinese", "Cantonese", "Malay"],
        "founder": {"@type": "Person", "name": "Wong Wai Sing", "alternateName": "黄伟成",
                    "jobTitle": "Senior Estate Planner"},
        "brand": {"@type": "Brand", "name": "Rockwills", "url": "https://rockwills.com"},
    }
    return json.dumps(data, ensure_ascii=False, indent=2)


def faq_jsonld(body, lang):
    """Builds FAQPage JSON-LD from <details class="faq" ...> items that are NOT marked data-todo."""
    items = []
    for m in re.finditer(r'<details class="faq"([^>]*)>(.*?)</details>', body, re.S):
        if "data-todo" in m.group(1):
            continue
        q = re.search(r'<summary[^>]*>(.*?)</summary>', m.group(2), re.S)
        a = re.search(r'<div class="faq__a">(.*?)</div>', m.group(2), re.S)
        if not q or not a:
            continue
        strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
        items.append({"@type": "Question", "name": strip(q.group(1)),
                      "acceptedAnswer": {"@type": "Answer", "text": strip(a.group(1))}})
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items},
                      ensure_ascii=False, indent=2)


FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='10' fill='%231C1F24'/%3E%3Ctext x='32' y='42' "
           "font-family='Arial,sans-serif' font-size='24' font-weight='800' text-anchor='middle' "
           "fill='%23D4A72C'%3EWWS%3C/text%3E%3C/svg%3E")


def head_html(lang, page, meta, body):
    t = T[lang]
    a = "" if lang == "en" else "../"
    path = "" if page == "index" else f"{page}.html"
    en_url = "{{DOMAIN}}/" + path
    zh_url = "{{DOMAIN}}/cn/" + path
    url = en_url if lang == "en" else zh_url
    og_img = "{{DOMAIN}}/assets/img/" + meta.get("og_image", "og-default") + ".jpg"
    extra = ""
    if meta.get("jsonld") == "business":
        extra += f'\n<script type="application/ld+json">\n{business_jsonld(lang)}\n</script>'
    if meta.get("jsonld") == "faq":
        extra += f'\n<script type="application/ld+json">\n{faq_jsonld(body, lang)}\n</script>'
    robots = '\n<meta name="robots" content="noindex">' if meta.get("noindex") else ""
    # 404: Netlify serves this file at ANY missing URL (e.g. /cn/old/page), so relative links
    # must resolve from the site root. <base> fixes that. (Open it via Live Server, not file://.)
    base = ""
    if page == "404":
        base = '\n<base href="/">' if lang == "en" else '\n<base href="/cn/">'
    return f"""<!DOCTYPE html>
<html lang="{t['lang_attr']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{base}
<title>{html.escape(meta['title'])}</title>
<meta name="description" content="{html.escape(meta['description'], quote=True)}">{robots}
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="zh-Hans-MY" href="{zh_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta name="theme-color" content="#1C1F24">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{'WWS · Wong Wai Sing' if lang == 'en' else 'WWS · 黄伟成'}">
<meta property="og:title" content="{html.escape(meta['title'], quote=True)}">
<meta property="og:description" content="{html.escape(meta['description'], quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="{t['og_locale']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="preload" href="{a}assets/fonts/montserrat-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add("js")</script>
<link rel="stylesheet" href="{a}assets/css/style.css?v=6">
<script src="{a}assets/js/main.js?v=5" defer></script>{extra}
</head>"""


# ---------------------------------------------------------------------------
# Macros usable inside page bodies
#   [[icon:name]] or [[icon:name|size]]
#   [[slot:name|aria label]] or [[slot:name|aria label|extra-class]]
#   [[slogan]] or [[slogan:big]]
#   [[quote:key]] or [[quote:key|md]]   (lines from QUOTES)
#   %%TEL%% %%WA%% %%PHONE%% %%ADDRESS%% %%MAPS%%
# ---------------------------------------------------------------------------
def expand(body, lang, page):
    def _icon(m):
        parts = m.group(1).split("|")
        return icon(parts[0], int(parts[1]) if len(parts) > 1 else 24)

    def _slot(m):
        parts = m.group(1).split("|")
        return slot_html(parts[0], parts[1], page, lang, parts[2] if len(parts) > 2 else "")

    body = re.sub(r"\[\[icon:([^\]]+)\]\]", _icon, body)
    body = re.sub(r"\[\[slot:([^\]]+)\]\]", _slot, body)
    body = re.sub(r"\[\[slogan(?::(\w+))?\]\]", lambda m: slogan_html(lang, m.group(1) or ""), body)
    body = re.sub(r"\[\[quote:(\w+)(?:\|(\w+))?\]\]", lambda m: quote_html(m.group(1), lang, m.group(2) or ""), body)
    for k, v in {"%%TEL%%": TEL, "%%WA%%": WA, "%%PHONE%%": PHONE_DISPLAY,
                 "%%ADDRESS%%": ADDRESS, "%%MAPS%%": MAPS}.items():
        body = body.replace(k, v)
    leftover = re.findall(r"\[\[[^\]]*\]\]|%%[A-Z]+%%", body)
    if leftover:
        sys.exit(f"Unexpanded macro in {lang}/{page}: {leftover[:3]}")
    return body


def build_page(lang, page):
    src = SRC / lang / f"{page}.html"
    if not src.exists():
        return False
    raw = src.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--META\s*(\{.*?\})\s*META-->\s*(.*)\Z", raw, re.S)
    if not m:
        sys.exit(f"{src}: missing META block")
    meta = json.loads(m.group(1))
    body = expand(m.group(2), lang, page)
    topic = html.escape(meta.get("wa_topic", ""), quote=True)
    out = (head_html(lang, page, meta, body) +
           f'\n<body id="page-top" class="page-{page}" data-page="{page}" data-wa-topic="{topic}">\n' +
           header_html(lang, page) +
           f'\n<main id="main">\n{body.strip()}\n</main>\n' +
           footer_html(lang, page) + "\n</body>\n</html>\n")
    dest = ROOT / (f"{page}.html" if lang == "en" else f"cn/{page}.html")
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    return True


def write_sitemap(built):
    urls = []
    for page in PAGES:
        if page == "404" or page not in built:
            continue
        path = "" if page == "index" else f"{page}.html"
        for prefix in ("", "cn/"):
            loc = "{{DOMAIN}}/" + prefix + path
            urls.append(
                f"  <url>\n    <loc>{loc}</loc>\n"
                f'    <xhtml:link rel="alternate" hreflang="en" href="{{{{DOMAIN}}}}/{path}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="zh-Hans-MY" href="{{{{DOMAIN}}}}/cn/{path}"/>\n'
                f"  </url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n",
        encoding="utf-8")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: {{DOMAIN}}/sitemap.xml\n",
                                     encoding="utf-8")


def write_manifest():
    rows = []
    for name, (ratio, size, what) in SLOTS.items():
        use = SLOT_USES.get(name)
        if not use:
            continue
        pages = ", ".join(sorted(use["pages"]))
        rows.append(f"| {name} | {pages} | {ratio.replace('/', ':')} | {size} | {what} | "
                    f"{name}.webp | {use['alt_en']} | {use['alt_zh']} |")
    (ROOT / "IMAGE_MANIFEST.md").write_text(
        "# Image manifest\n\n"
        "Every photo the website needs. Each slot is used by both the English page and the Chinese "
        "page (cn/). File names are what the photo should be saved as inside `assets/img/`.\n\n"
        "| Slot | Pages | Ratio | Recommended size (px) | What the photo should show | File name | Alt (EN) | Alt (ZH) |\n"
        "| --- | --- | --- | --- | --- | --- | --- | --- |\n" + "\n".join(rows) +
        "\n\nAlso needed: `og-default.jpg` (1200 x 630) — the preview image when the site is shared on "
        "WhatsApp or Facebook.\n", encoding="utf-8")


def main():
    built = []
    for page in PAGES:
        ok_en = build_page("en", page)
        ok_zh = build_page("zh", page)
        if ok_en != ok_zh:
            sys.exit(f"Page '{page}' exists in only one language — build both.")
        if ok_en:
            built.append(page)
    write_sitemap(built)
    write_manifest()
    print("Built:", ", ".join(built))


if __name__ == "__main__":
    main()
