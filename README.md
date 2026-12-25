# WWS · Wong Wai Sing — website

Status: **complete**. All 11 pages are built in English and Chinese (22 files) and pass the
whole-site check. What is still missing is real content only Wong Wai Sing can give
(photos, his story, a few confirmations). See "Before going live" below.

## How to look at it

1. Open this folder in **VS Code**.
2. Install the **Live Server** extension (once).
3. Right-click `index.html` → **Open with Live Server**. Switch language with the
   flag menu at the top right (on phones: inside the ☰ menu).

Double-clicking `index.html` also works, but Live Server behaves more like the real website.
`404.html` only looks right through Live Server or the live site (it is built to work at any address).

## What is what

| Path | What it is |
| --- | --- |
| `index.html`, `about.html`, … | English pages |
| `cn/` | Chinese pages (same file names) |
| `assets/css/style.css` | All styling, one file. Colours are the variables at the top (section 2) |
| `assets/js/main.js` | All interactive features, one file. Business data and every text made by JavaScript are at the top |
| `assets/fonts/` | Montserrat + Inter (free licence, files included) |
| `assets/img/` | Put the real photos here (see `IMAGE_MANIFEST.md`); `flags/` holds the two flag icons |
| `IMAGE_MANIFEST.md` | Every photo the site needs (28 slots), its size, file name and alt text |
| `sitemap.xml`, `robots.txt` | For Google |
| `_docs/` | The prompt, the build spec and the progress log |
| `_source/` | The page sources, the build tool and the checking tools |

## Making changes

| To change… | Edit this |
| --- | --- |
| Colours | `assets/css/style.css`, section 2 (`--gold-…`, `--ink-…`). Every page follows |
| Page text | `_source/pages/en/<page>.html` or `_source/pages/zh/<page>.html`, then run `python3 _source/build.py` |
| Menu, footer, phone, address | `_source/build.py` (top of the file), then run the build |
| Self-check questions, results, links | `I18N.en.quiz`, `I18N.zh.quiz` and `QUIZ_RULES` in `assets/js/main.js` |
| Guides on the Resources page | the `GUIDES` list in `assets/js/main.js` (one object per guide) |
| Flags in the language menu | `SHOW_FLAGS`, `FLAG_EN`, `FLAG_ZH` near the top of the header code in `_source/build.py` |

Why edit `_source/` instead of the finished pages: the header and footer are repeated in all 22
pages, and the build writes them for you. A quick typo fix directly in a finished page is fine,
but it will be overwritten the next time the build runs, so make the same fix in `_source/` too.

After any change, run the check:

```
python3 _source/build.py
python3 _source/qa.py            # add --browser to also test every page at 320/375/768/1280px
```

It checks forbidden content (email, video consultation, evening hours, RM prices, social links),
placeholders, broken links and anchors, phone/WhatsApp links, titles, hreflang, labels, duplicate
ids, the sitemap, colour contrast, and lists every TODO still waiting for Wong Wai Sing.

## Before going live

1. **Photos**: save them in `assets/img/` with the file names in `IMAGE_MANIFEST.md`
   (or hand them over and they will be placed for you), plus `og-default.jpg` (1200 x 630).
2. **His story**: replace `{{STORY_EN}}` and `{{STORY_ZH}}` (about page). Do not publish without it.
3. **Confirm the TODO items** listed by `python3 _source/qa.py` (award years, whether talks are free,
   location and parking inside the mall, two FAQ answers, the shareable checklist, Rockwills HQ on
   the privacy notice). Also ask Rockwills HQ whether a personal site may use the Rockwills name
   and group figures as shown.
4. **Domain**: replace every `{{DOMAIN}}` with the real address, e.g. `https://www.example.com`
   (no slash at the end). VS Code: Ctrl+Shift+H replaces in all files.
5. **Upload** (Netlify, free): make a copy of this folder without `_docs/` and `_source/`, then drag
   that copy onto <https://app.netlify.com/drop>. Netlify serves `404.html` automatically.
6. After the site is live, submit `https://your-domain/sitemap.xml` in Google Search Console.
