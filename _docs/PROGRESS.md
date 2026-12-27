# Progress log (update after every finished file)

Resume procedure: read `_docs/SPEC.md`, then this file. Check the last file marked
IN PROGRESS for completeness; if incomplete, rewrite it fully. Then continue from "Next".

## Stage 0 — spec & structure
- [x] _docs/PROMPT.md (v2 prompt pack, converted)
- [x] _docs/SPEC.md
- [x] _docs/PROGRESS.md
- [x] folder structure + build.py + templates

## Stage 1 — shared + home (STOP for user approval after this)
- [x] assets/css/style.css (contrast checked: all text passes AA; slogan on light bg uses --gold-slogan)
- [x] assets/js/main.js (all modules; initSelfCheck is a STUB — implement fully inside main.js in Stage 3)
- [x] templates (head, header, footer) EN + ZH — inside _source/build.py
- [x] index (EN) / cn/index (ZH)
- [x] screenshots 375 + 1280 + 1440 fold, both languages; menu/dropdown/form/WhatsApp tested
- [x] synced to device as zip (device shell unavailable; use SendUserFile + device_commit_files)
- [x] USER APPROVAL of home page design (2026-10-29: "看起来不错")

## Stage 2
- [x] EN: about, services, will-writing, trusts (written, built, shot)
- [x] ZH: about, services, will-writing, trusts (rewritten in Chinese, built, shot, filter/compare/WhatsApp tested)
- [x] fixes: trust-tiles overflow at 375 (2 cols + last spans); shot.py overflow check now compares scrollWidth to viewport width w (is_mobile made innerWidth grow); filter 'All' status text
- [x] synced to device as zip

## Stage 3
- [x] do-i-need-a-will (quiz engine in main.js: QUIZ_ORDER, QUIZ_RULES, COVERED_BY_CURRENT_WILL, I18N.*.quiz)
- [x] talks  - [x] resources (GUIDES in main.js, FAQ JSON-LD 17 Qs, 2 TODO answers excluded)  - [x] contact  - [x] privacy  - [x] 404 (<base href> for Netlify)
- [x] tested: quiz keyboard/refresh/back/retake/WA text, all 8 slugs, form errors+focus, WA messages (no 'undefined'), copy, FAQ search+empty, guide filter, 404 at deep URL, no overflow at 320/375/768/1280
- [x] synced to device as zip

## Stage 4
- [x] language menu: drop-down with flag icons (UK for EN, China for ZH as the owner asked; SHOW_FLAGS toggle in build.py); phones < 480px: menu inside the ☰ panel
- [x] _source/qa.py whole-site check (verified by planting 10 errors; all caught) — 0 problems; --browser: no overflow / JS errors at 320/375/768/1280
- [x] IMAGE_MANIFEST.md (28 slots)  - [x] README.md (final)  - [x] robots/sitemap  - [x] final sync

## Next
BUILD COMPLETE. Waiting for: photos (place per IMAGE_MANIFEST.md, swap .img-slot divs for <img>), {{STORY_EN}}/{{STORY_ZH}}, TODO confirmations (python3 _source/qa.py lists them), {{DOMAIN}}. Owner plans to adjust colours later (tokens in style.css section 2).
Add new image slots to SLOTS in _source/build.py before using them.

## Notes / decisions log
- 2026-10-28: user approved building here; device folder C:\Users\Surface Laptop 4\Downloads\WWS;
  stop after home page for approval.
- 2026-10-28: fonts self-hosted (Montserrat 700/800, Inter 400–700) instead of Google Fonts; Chinese uses
  system fonts (PingFang / Microsoft YaHei / Noto). Faster and no third-party requests.
- 2026-10-28: JSON-LD uses "brand": Rockwills instead of parentOrganization (franchise, not owned).
- 2026-10-28: floating WhatsApp button hidden < 640px because the bottom Call/WhatsApp bar covers it.
- 2026-10-28: credentials line uses gold dots (bars looked broken when the line wrapped).
- 2026-10-28: slogan band kept on gold-100; slogan text #A97E14 on light, #D4A72C on dark (contrast).
- 2026-10-28: Chinese slogan line = Rockwills' own: 我想给你最好的。
- QA tools: python3 _source/build.py ; PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 _source/shot.py <pages>
- 2026-10-29: self-check: if the visitor's Will was updated in the last 5 years, spouse/ex-spouse/guardian/assets are shown as 'worth checking', not counted as gaps (otherwise a person with a fresh Will would be told their family faces real difficulties).
- 2026-10-29: contact 'What happens next' step 1 avoids promising a reply time (not confirmed).
- 2026-10-29: privacy notice states no tracking cookies (true today); update it if analytics is added.
- 2026-10-29: flags are SVG files (Windows does not show flag emoji). Advised the owner that flags stand for countries, not languages, and that a China flag on a Malaysian site may read as 'services for China'; built as asked with a one-line switch to turn flags off.
- 2026-10-29: Rockwills-style first-person lines added via QUOTES + [[quote:key|md]] in build.py (custody, executor, wealth on services; foreign on will-writing; trust on trusts; plan on do-i-need-a-will; Palahniuk legacy quote on about). Chinese sub-lines are our own (Rockwills has no official Chinese versions).
- 2026-10-29: home data bars reordered: RM90 billion frozen assets, 63%, 1958 (+ distribution table from Distribution Act 1958 s.6, in-law / partner / no-relatives notes, closing question). "2 witnesses" bar removed. NOTE: RM90b is NOT a Parliament figure: it is As-Salihin Trustee's RM70b–RM90b estimate (Malay Mail, 2021); a government reply in Parliament (23 Oct 2024) called a larger RM100b figure inaccurate. Source line says so.

## 2026-10-29 — Talks page revision and consultation wording
- Baseline: rebuilt supplied `WWS-website kkk.zip`; qa checked 22 pages with 0 problems.
- Removed the entire talks-strip-1/2/3/4 block in EN/ZH and removed those entries from the slot registry. Generated IMAGE_MANIFEST.md no longer lists them.
- Formats: Talk / Online talk / At our centre; removed format durations and Small groups; revised the first two descriptions. Centre description retained. Invitation form options and the topics closing sentence now match the new formats and omit the old duration ranges.
- Removed the educational/optional-private-follow-up sentence in both languages.
- Added Past Speaking Engagements above Talk Topics: one full-width clickable UTAR record, one cover-photo slot, summary, no date/time on the listing.
- Added `talk-utar-will-trust.html` in EN/ZH with matching language switch, shared navigation, sitemap entries, source link, return link and two photo slots. Site now has 24 generated HTML pages (12 per language); the additional detail pair is explicitly requested by this revision.
- IMPORTANT INCOMPLETE CONTENT: supplied UTAR article could not be retrieved (decoding error/timeouts/HTTP 503). UTAR news index identifies “Will and trust planning”; speaker/lecture hall supplied by owner. Do not infer event date from URL. Exact event date/time, organiser, audience and complete event account are TODO in both detail sources. Current page is a provisional record, NOT a completed account of the article. Owner should supply article text/PDF/screenshots to finish it.
- New image slots: talks-utar-cover (4:3), talks-utar-detail-1 and talks-utar-detail-2 (16:9). Photos not supplied: all three remain placeholders. Existing placeholder renderer is unchanged.
- Replaced first-consultation-free wording with Free consultation / 免费咨询 throughout source pages, metadata, FAQ and business JSON-LD. No perpetual-free claim added. This user instruction supersedes the old first-consultation wording in SPEC.md; SPEC itself was not edited.
- Validation: build + qa after the consultation change (22 pages) and after talks/detail changes (24 pages): 0 problems. Additional static checks cover removed wording/slots, paired detail pages, listing ordering and image counts. Browser visual QA unavailable: no installed browser; browser download failed. Existing unrelated TODOs remain open.

## 2026-10-30 — Supplied photos and complete UTAR event report
- Baseline: latest owner-supplied `WWS-website-updated(1).zip`; build + qa passed on 24 pages before changes.
- Connected `[[slot:...]]` macros to real images through slot_html: discover matching WebP/PNG/JPG/JPEG in assets/img; preserve placeholder when no photo exists. EN/ZH paths, alt text, fixed ratios, responsive cover cropping, lazy loading and eager hero portraits are supported. No generated HTML was edited by hand.
- Processed the 16 supplied files into 20 WebP image slots. Personal portrait reused in home-hero-portrait, home-meet-portrait (3:4), about-hero-portrait and contact-portrait (square head-and-shoulders), with user-authorised crops and original facial appearance/transparency retained.
- Matched supplied home-strip-tal to home-strip-talk, vault door to services-custody-vault, and services-advisory2 to a second image slot in the existing Advisory section. Other named photos follow their matching slots. Image alt descriptions describe the supplied scenes, without identifying stock-photo people as Wong Wai Sing or his clients.
- UTAR: talks-utar-detail pic used for talks-utar-cover and talks-utar-detail-1; talk-utar-details2 pic used for talks-utar-detail-2. Both detail frames are 4:3 and capped at 520px width. The second supplied file is a very wide composite: contain fitting preserves both presentations inside its 4:3 frame rather than cutting people out.
- Replaced provisional UTAR detail EN/ZH with the owner's supplied complete article and Chinese translation, including CEE, both speakers, the event date 4 April 2019, discussion topics and souvenir presentation by Ho Mei Kei. Minor English grammar/Grant of Probate spelling corrected. Claims/numbers remain attributed to the historical event report rather than promoted as new current site statistics. The owner previously supplied Lecture Hall as venue. No clock time was supplied, so none was invented. Removed obsolete missing-article TODOs. Date remains absent from the listing card.
- Article layout follows the supplied news reference: introduction, first centred photo/caption, report paragraphs, second centred photo/caption and original UTAR source link.
- No supplied photo for these slots: home-lead-checklist, home-press-logos (hidden), about-office-exterior, about-office-interior, services-hero, talks-hero-stage, talks-audience-logos (hidden), contact-office-entrance. They retain placeholders. No unrelated image substitutions were made.
- Validation: build + qa after each change group, 24 pages, 0 problems. Verified every local image source exists and decodes, EN/ZH photo parity, 20 connected slots, both 4:3 detail frames, article date/participants and date-free listing cards. Portrait crops visually inspected. Browser screenshot testing could not run: no installed Chromium; its download failed. Existing story/domain/other confirmation TODOs remain.

## 2026-12-26 — Photos, navigation and Ipoh church talk
- Rebuilt the supplied archive before changes. QA passed on 24 pages.
- Installed home-lead-checklist, services-hero and talks-hero-stage WebP files with matching bilingual descriptions.
- Home portrait now has a centred unboxed caption. Borderless gold WWS switches to Back to top on scroll. Inner pages link back to the current language's homepage.
- Removed the mobile Call/WhatsApp bar and its reserved space. Retained in-page contact links and the desktop WhatsApp shortcut.
- Added an EN/ZH public church talk report based on the owner's account, linked above UTAR. TODO confirm church name and date. Six pending 4:3 photos in IMAGE_MANIFEST.md. Use talks-church-speaker-1 for both cover and first photo. Add files under assets/img and rebuild.
- Build and QA passed after each change group. Final 26 pages, zero problems. Chromium checked home, talks, church report and services at 320 to 1440px in both languages, including mobile navigation and portrait contrast. Other existing content TODOs remain.

## 2026-12-26 — Header spacing and expanded church report
- Started from WWS-website-Ipoh.zip. Baseline and final build + QA passed on 26 pages.
- WWS / TOP / HOME (WWS / 置顶 / 首页) use one fixed-width space. Widened only the header, kept links on one line, collapsed navigation below 1240px and moved the header CTA into the menu on narrower screens.
- Added the owner's event date, time, central Ipoh location, languages, property and child planning, custody question and prizes in both languages. Church unnamed by request. Family scenarios are illustrations. No verbatim answer or custody provider supplied.
- Seven 4:3 photos pending. The first is also the listing cover. See IMAGE_MANIFEST.md for filenames. Rebuild after installing images.
- Chromium checked EN/ZH header widths from 320 to 1920 and navigation, scroll stability, date and seven slots at 375, 1240, 1440. Previous unrelated TODOs remain.

## 2026-12-26 — Church photography, event details and Back Home
- Baseline WWS-website-Ipoh-v2.zip. Build and QA passed before edits and after each change, 26 pages.
- Added eight original WebP images. The dedicated talks-church-cover comes from speaker-0封面 and the QA filename was trimmed. Seven article images follow their slot names. Applied a subtle display-only SVG sharpening filter to cover, speaker-1 and QA.
- Matched UTAR event facts and added the church council / Rockwills invitation and purpose in EN and ZH. No specific church name supplied.
- Replaced TOP/HOME with Back Home / 返回首页. The homepage switches immediately on scroll with a fixed footprint and 120ms motion, respecting reduced motion.
- Chromium checked navigation across widths 320–1920, both languages. At 375, 1240 and 1440 verified 1px scroll, return links, dedicated cover and seven decoded detail images. Confirmed sharpening by render comparison. Unrelated TODOs unchanged.

## 2026-12-26 — Approved mobile menu, footer logo and About recognition (V4)
- Baseline: WWS-website-Ipoh-v3.zip; rebuilt and QA passed before edits.
- Mobile header 76 → 68 CSS px (about 10.5% shorter). Gold Menu / 菜单 text with hamburger, visible Close / 关闭菜单 and fixed Back Home. Desktop header unchanged.
- Approved hand-drawn gold Rockwills quill/wordmark beneath language selector and above the services list; the same mark above WWS in every EN/ZH footer. No opaque white logo image. Current-section marker and expandable submenus. Contact Us / 联系我们 separated by a line, with two side-by-side booking and WhatsApp buttons. Removed only the menu's phone row; footer phone/contact links remain.
- Removed the entire personal story placeholder section on both About pages at owner's request; replaces earlier story requirements. Kept CEO Award, added Rockwills 100k Club and Rockwills Diamond Club, removed Platinum Club from About, home and JS. Award years remain unconfirmed; no invented years.
- Changed source generator/pages, shared CSS/JS only, plus this record; generated all 26 pages. CSS/JS cache version 4. SPEC and README are historical instructions where superseded above.
- Build + QA after navigation/footer and About/awards changes: 26 pages, 0 problems. Chromium checked responsive headers and menus in both languages at 320–1920 CSS px (17 widths), menu opening/closing, subgroup toggles, contact alignment, homepage WWS switching and return, language switching, footer mark; local images verified. Existing unrelated TODOs remain. GitHub was not modified.

## 2026-12-26 — V5 bilingual homepage, branding and consultation wording
- Started from WWS-website-Ipoh-v4(1).zip. Baseline build and QA passed for 26 pages including the two talk detail pairs.
- Home keeps ink-900 without gold shapes. Three messages cycle per tab on load, refresh, history restore and Home clicks. No timed changes or TM. Chinese translations, new introductions, existing credentials, hours and group data. No unverified market ranking. Mobile portrait on #F9F6ED with space above and below the colour break.
- Reused compact header mark, centred desktop header and R-only mobile version. Preserved menu and footer. Hidden mobile inner hero booking and WhatsApp links, retained in-content actions. Added Will Writing quote, reduced four service anchor paddings, revised data heading and consultation wording including FAQ schema. CSS/JS version 5.
- Build and QA passed after each group. Node syntax and simulated rotation passed. Verified original mobile menus, desktop nav links/actions, footers, credentials and facts against V4. Local Chromium executable unavailable, responsive rendering and real browser interaction not verified. Existing unrelated TODOs and domain placeholder remain. No publication.

## 2026-12-27 — V6 office photos
- Rebuilt original V5, 26 pages with no QA issues. Replaced the temporary CSS-only approach with standard WebP files and generated img elements in both languages. The About and Contact views share the same entrance photo under their own slot filenames. About also shows the reception area.
- Matched photo ratios (1:1 and 4:3) to avoid cropping. Bumped stylesheet URL to v6 to bypass cached CSS. Build and QA passed for 26 pages. No publication.
