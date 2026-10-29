# WWS Website — Build Spec (source of truth)

Read this file FIRST when resuming. Page-level content requirements are in `_docs/PROMPT.md`
(the v2 prompt pack). Where this file and PROMPT.md disagree, THIS FILE WINS (it holds the
decisions made after measuring hyken.com and confirming facts with the user).

## 1. Fixed business data (never change, never invent beyond this)

| Field | EN | ZH |
| --- | --- | --- |
| Wordmark | WWS | WWS |
| Name | Wong Wai Sing (never all caps in text) | 黄伟成 |
| Title | Senior Estate Planner / Licensed Rockwills Senior Estate Planner | Rockwills 持牌高级遗产规划师 |
| Centre | Rockwills Ipoh Will & Trust Services | Rockwills 怡保遗嘱与信托服务 |
| Full address | Lot No. S02, 2nd Floor, Hala Falim, AEON Big Falim Ipoh, No. 1, Jalan Lahat, Taman Mas Jaya, 30200 Ipoh, Perak, Malaysia | same (address stays in Latin script) |
| Short address | AEON Big Falim (2nd Floor), Ipoh | 怡保 AEON Big Falim 二楼 |
| Phone display | +60 17-573 6665 | same |
| tel: | tel:+60175736665 | same |
| WhatsApp | https://wa.me/60175736665 | same |
| Hours | Daily, 10:00 am – 5:00 pm | 每天 上午10时至下午5时 |
| JSON-LD hours | Mo-Su 10:00-17:00 | |
| Years | 10 | 10 |
| Families | 1,000+ | 1,000+ |
| Languages | English, Mandarin, Cantonese, Malay | 英语、华语、广东话、马来语 |
| Awards | Rockwills CEO Award; Rockwills Platinum Club (no years yet; keep English names on ZH pages) | |

Consultation: first consultation FREE; appointments recommended; walk-ins welcome daily during
opening hours; home and office visits available.
NEVER mention: video consultation, evening hours, Legacy Video, email address, social media.

Variables (the only placeholders allowed): `{{DOMAIN}}`, `{{STORY_EN}}`, `{{STORY_ZH}}`.

Rockwills Group facts (always labelled as group data): since 1995; 360,000+ wills written;
200,000+ executor & trustee appointments; RM29 billion+ assets under trust; 6,500+ estate planners;
vision: help 1 million families preserve their legacies; values T-R-U-S-T.

Slogan: "I want you to always have the best." — on ZH pages, add Rockwills' own Chinese line
underneath: 我想给你最好的。 (verified on rockwills.com/cn/, 2026-10-28)

Chinese terms from rockwills.com/cn/ (follow these): 遗产规划师, 缮写遗嘱 (will writing),
遗嘱保管, 信托服务, 遗嘱执行人, 遗产管理服务, 家族办公室, 保险信托.
Other glossary: Trustee 受托人 | Probate 遗嘱认证 | Letters of Administration 遗产管理书 |
Intestate 无遗嘱身故 | Guardian 监护人 | Beneficiary 受益人.

## 2. Design system — tuned after measuring hyken.com (2026-10-28)

Measured on hyken.com at 1440px: hero = full viewport (900px) photo background, darkened, white
text left; transparent header over hero, turns solid on scroll; media-logo row INSIDE the hero
bottom; H1 52px; body 18px / line-height 1.5; section headings 52px; buttons 6px radius,
padding 15px 30px, ~58px tall, bold 16px, yellow #FFDD5D with black text; secondary buttons
light grey #F8F8F8; brand blue used for full-bleed stat band and full footer; everything else
plain white; generous section padding 80–130px; stats band: icon + small label + huge number,
centred, three across; research block: each stat as a tinted heading bar + small paragraph +
one very large CTA. Mobile 375px: hero = solid brand colour, H1 32px, one full-width CTA,
cut-out portrait below the CTA; subheading/credentials hidden on mobile; body 18px.

Our mapping (Shep blue -> our ink, Shep yellow -> our gold):

- Colours: ink-900 #1C1F24 (hero, stats band, footer), gold-500 #D4A72C (buttons, accents),
  gold-600 #B88A1A, gold-100 #FBF3DC, ink-700 #3A3F47 body, ink-500 #6B7280 muted,
  grey-300 #BDBDBD, paper #FFFFFF, paper-warm #FAF8F4, success #2E7D4F.
- Hero (desktop): full-viewport ink-900 hero with a soft radial gold glow; text left, cut-out
  portrait right; group-facts strip inside the hero bottom. Header transparent over the hero,
  solid ink-900 after scrolling. Inner pages: shorter ink hero (~420px).
- Hero (mobile): ink background, H1, one full-width gold CTA, portrait below. Credentials line
  kept (it is short) but subheading hidden < 640px.
- Buttons: radius 6px, min-height 56px, padding 15px 30px, 16px bold. Primary gold bg + ink
  text. Secondary #F3F1EC bg + ink text. WhatsApp #25D366 bg + white text (#1E8E4A on hover;
  contrast OK at 16px bold? -> use ink-900 text on #25D366 if contrast fails; validated by script).
- Type: EN headings Montserrat 800 (H1 clamp(2rem,4.2vw,3.25rem) = 32→52px; H2 clamp(1.75rem,
  3.2vw,2.75rem)); body Inter 18px/1.6. ZH: Noto Sans SC, body 18px/1.8, headings 700–900.
- Spacing: section padding 72px mobile / 112px desktop; container 1200px; side padding 20/32px.
- Cards radius 12px, soft shadow.

## 3. Build architecture

- Source of truth for pages: `_source/pages/{en,zh}/<page>.html` — each file = a JSON front-matter
  block (title, description, nav key, etc.) between `<!--META` and `META-->`, then the `<main>` body.
- `_source/build.py` wraps every page with the shared head, header and footer templates
  (`_source/templates/`) and writes `/<page>.html` (EN) and `/cn/<page>.html` (ZH), plus
  sitemap.xml. Run: `python3 _source/build.py` from the project root.
- Output is plain static HTML/CSS/JS; Netlify/Live Server need nothing else.
- `assets/css/style.css`, `assets/js/main.js` are hand-written (not generated).
- Screenshots for QA: `_source/shot.py` (Playwright, PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers).
- Device copy: everything is synced to `C:\Users\Surface Laptop 4\Downloads\WWS` after each
  completed stage (zip -> unzip). The device copy is the durable backup.

## 4. Pages (EN root, ZH in /cn/, same filenames)

index, about, services, will-writing, trusts, do-i-need-a-will, talks, resources, contact,
privacy, 404  → 22 HTML files.

## 5. Contact slugs

?service= will | foreign-will | trust | custody | executor | advisory | talk | not-sure
