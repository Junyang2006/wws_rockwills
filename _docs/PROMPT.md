# Rockwills Estate Planner Website — AI Prompt Pack

Oct 28, 2026 · @Junyang21

## 使用说明（第二版）

这份 prompt pack 是给你拿去其他 AI 执行的。先贴 MASTER
PROMPT，等它交出共用的
CSS、JS、页头页脚和图片清单，你确认后再一页一页贴分部
prompt。每一页都会同时产出英文版和中文版，验收完再做下一页。

**这一版根据你的回答做了以下修改：**

- **名字**：Logo 用 "WWS" 文字标志，正文用 Wong Wai Sing / 黄伟成。

- **语言**：一开始就做中英双语。英文放在根目录，中文放在 /cn/，页头有 EN
  \| 中文 切换。

- **服务**：保留遗嘱（本地与海外）、信托、遗嘱保管、遗产执行、家族办公室和讲座。Legacy
  Video 整个拿掉。

- **咨询**：第一次免费；建议预约，也接受 walk-in 和上门；每天
  10am–5pm。不提供视频咨询，也不写晚上时段。

- **联系方式**：只用电话和 WhatsApp，没有电邮和社交媒体图标。

- **评价与奖项**：评价区的结构做好，但默认隐藏；奖项先只写名称，年份之后再补。

- **资料写法**：已知的资料直接写进 prompt，不再用占位符，只剩 3
  个变量要在上线前替换（见下表）。

**上一版修掉的问题：**

1.  占位符和句子重复用词（例如 "10 years
    years"）。现在数值直接写死，并规定了格式。

2.  电话拆成显示用、tel: 和 wa.me 三种格式。

3.  英文页不再混入中文，中英各有自己的名称、语言列表和短地址。

4.  meta description 改用短地址，不会超出长度。

5.  表单只走 WhatsApp，删掉会和它冲突的 Netlify 提交。

6.  新增 {{DOMAIN}} 变量，给 canonical、sitemap 和 og:image 使用。

7.  "免费咨询"已经确认，可以放在主按钮上。

8.  评价区统一默认隐藏。

9.  执行的 AI 如果能浏览网页，开工前必须先看 hyken.com 的实际版面。

10. 删掉没有内容支撑的功能（例如讲座视频弹窗），降低 AI
    在后半段偷工的风险。

**仍然有效的三条原则：** 不搬 Rockwills
官网的客户评价；集团数据一律标明属于 Rockwills Group；网站不能看起来像
Rockwills 官网。上线前请你爸跟总部确认加盟商自建网站、使用 logo
和标语的规范。

**上线前要替换的变量：**

| 变量         | 内容                   | 格式                                  |
|--------------|------------------------|---------------------------------------|
| {{DOMAIN}}   | 网站域名               | https://www.example.com，结尾不要斜杠 |
| {{STORY_EN}} | 你爸的入行故事（英文） | 150–250 字，必须是他本人讲的          |
| {{STORY_ZH}} | 同一个故事（中文）     | 同上                                  |

奖项年份不需要变量，之后直接补进 main.js 的 awards 资料就可以。

**之后要跟你爸确认的事（不影响开工，网站里会标 TODO）：**

- CEO Award 和 Platinum Club 的正式名称和年份

- 讲座是否免费

- 在 AEON Big Falim 里的具体位置和停车提示

- Rockwills 总部对品牌使用和隐私声明的要求

## MASTER PROMPT

第一次对话时整段贴给 AI。它的第一个交付物是共用的
style.css、main.js、中英两套页头页脚和图片清单，还不是任何页面。

PROJECT:  
We are building a bilingual (English + Simplified Chinese)
personal-brand website for Wong Wai Sing (黄伟成), a licensed Rockwills
Senior Estate Planner in Ipoh, Perak, Malaysia. He runs his own
Rockwills service centre, one of the few Rockwills planners with a
dedicated office. He has 10 years of experience and has served 1,000+
families with will writing and trust setup.  
  
The website has three jobs, in this order of priority:  
1. Make a stranger in Ipoh trust him within 10 seconds of landing on the
page.  
2. Explain Rockwills estate planning services (wills, trusts, will
custody, executorship, succession planning) in plain language, so the
visitor understands why they need it.  
3. Turn that visitor into a WhatsApp message, a phone call, a walk-in
visit or a booked consultation.  
  
It must also be findable on Google for local searches in both languages,
such as "will writing Ipoh", "estate planner Ipoh", "Rockwills Ipoh",
"trust Ipoh", "insurance trust Perak", "怡保 遗嘱", "怡保 信托",
"Rockwills 怡保".  
  
=====================================================================  
FIXED BUSINESS DATA  
Use exactly as written. Do not reformat, abbreviate, translate
differently or invent anything beyond this list. Store all of it ONCE in
a SITE object at the top of main.js, and hard-code the same values in
the HTML.  
=====================================================================  
Brand mark .............. "WWS" (a text wordmark in the header and
footer; no logo image exists yet)  
Name (EN) ............... Wong Wai Sing (always title case in text;
never all caps)  
Name (ZH) ............... 黄伟成  
Title (EN) .............. Senior Estate Planner \| full form: Licensed
Rockwills Senior Estate Planner  
Title (ZH) .............. Rockwills 持牌高级遗产规划师 (if
rockwills.com/cn/ uses a different Chinese term for "Estate Planner",
use Rockwills' term)  
Centre name (EN) ........ Rockwills Ipoh Will & Trust Services  
Centre name (ZH) ........ Rockwills 怡保遗嘱与信托服务  
Full address ............ Lot No. S02, 2nd Floor, Hala Falim, AEON Big
Falim Ipoh, No. 1, Jalan Lahat, Taman Mas Jaya, 30200 Ipoh, Perak,
Malaysia  
Short address (EN) ...... AEON Big Falim (2nd Floor), Ipoh  
Short address (ZH) ...... 怡保 AEON Big Falim 二楼  
Phone, display .......... +60 17-573 6665  
Phone, tel: link ........ tel:+60175736665  
WhatsApp link ........... https://wa.me/60175736665 (same number for
calls and WhatsApp)  
Opening hours (EN) ...... Daily, 10:00 am – 5:00 pm  
Opening hours (ZH) ...... 每天 上午10时至下午5时  
Opening hours (JSON-LD) . Mo-Su 10:00-17:00  
Years of experience ..... 10 (number only; the word "years" is written
by the page)  
Families served ......... 1,000+ (count-up target 1000, display
"1,000+")  
Languages (EN) .......... English, Mandarin, Cantonese, Malay  
Languages (ZH) .......... 英语、华语、广东话、马来语  
Consultation ............ First consultation is FREE. Appointments
recommended. Walk-ins welcome during opening hours. Home and office
visits available.  
Not offered ............. Video consultations, evening appointments,
Legacy Video. Never mention them.  
Awards .................. Rockwills CEO Award; Rockwills Platinum Club.
Years unknown: store as \[{en, zh, year: null}\], display names only,
\<!-- TODO: confirm exact award names and years --\>  
Email ................... NONE. Do not show any email address
anywhere.  
Social media ............ NONE. Do not add social media icons or
links.  
  
VARIABLES (the only placeholders allowed in the whole project):  
{{DOMAIN}} the live domain, format https://www.example.com with no
trailing slash; used ONLY in canonical, hreflang, og:url, og:image,
sitemap.xml and JSON-LD.  
{{STORY_EN}} Wong Wai Sing's real story of why he became an estate
planner (English).  
{{STORY_ZH}} the same story in Chinese.  
List these three in a comment at the top of main.js.  
  
=====================================================================  
TARGET AUDIENCE  
=====================================================================  
- Malaysian families aged 30-65 in Ipoh and the rest of Perak. Most are
Chinese-speaking; many will choose the Chinese version first.  
- Parents with young children (guardianship), property owners, business
owners (succession), people with assets overseas, adult children worried
about elderly parents.  
- Many are not tech-savvy and browse on a mid-range Android phone.
Mobile is the primary experience.  
- They are uncomfortable talking about death. Tone: warm, calm,
reassuring. Never fear-mongering, never pushy.  
  
=====================================================================  
DESIGN REFERENCE (VERY IMPORTANT)  
=====================================================================  
The structure, rhythm and level of polish must closely follow Shep
Hyken's website (https://hyken.com). Reproduce its STRUCTURE with our
content and our brand colours. Never copy his text, images, logo or
brand.  
  
BEFORE WRITING ANY CSS: if you are able to browse the web, open
https://hyken.com, look at the homepage at desktop width and at 375px,
and write down 5-8 concrete observations (hero height and layout,
headline size, spacing between sections, section background alternation,
card style, footer density). Use them to tune the design system below.
If you cannot browse, say so in one line and follow the pattern list
below. Never claim to have seen the site if you have not.  
  
Patterns to reproduce:  
- Sticky header: wordmark on the left, horizontal navigation with
dropdowns in the centre, and on the right the bold phone number (tel:
link) plus a filled CTA button.  
- Hero: a problem-reframing headline, a one-line subheading naming the
visitor's problems, a credentials line separated by vertical bars, a
short paragraph, a primary CTA and a secondary text link with a circular
icon. A cut-out portrait sits on the right over a soft branded shape.  
- Directly under the hero: a horizontal credibility strip (Shep uses
media logos; we use Rockwills Group facts).  
- A section whose H2 has one key phrase highlighted in the brand colour,
two short paragraphs, a bold one-line takeaway and a CTA.  
- Three big-number stat blocks: icon, small label above, huge number
below.  
- A horizontal strip of four photos.  
- A "what the data says" block with three large-number cards and a
CTA.  
- A testimonial carousel (built, but hidden at launch; see CONTENT
INTEGRITY).  
- A grid of service cards: tag line, title, 3 bullets, link, then a "See
all" button.  
- A "Meet \[Name\]" section: bio on the left, tall portrait on the
right, "Learn More" button.  
- A lead-capture band: image on one side, short form on the other.  
- A dark multi-column footer.  
  
=====================================================================  
BRAND & VISUAL SYSTEM  
=====================================================================  
Personal brand inside the Rockwills family. Premium, warm and
trustworthy: "a private bank that also cares about your family".  
  
Colour tokens (define once in :root and use only these):  
--gold-500: \#D4A72C primary accent (matches the gold of the Rockwills
slogan artwork; confirm against the official logo file later)  
--gold-600: \#B88A1A hover / pressed; small gold text on white  
--gold-100: \#FBF3DC soft gold section background  
--ink-900: \#1C1F24 headings, footer background  
--ink-700: \#3A3F47 body text  
--ink-500: \#6B7280 muted text  
--grey-300: \#BDBDBD dividers, the grey closing quote mark  
--paper: \#FFFFFF  
--paper-warm: \#FAF8F4 alternating section background  
--success: \#2E7D4F form success only  
All text/background pairs must meet WCAG AA. Gold-500 text on white only
at 24px+ bold.  
  
Typography:  
- English headings: Montserrat 800; body: Inter 400/500/600 (Google
Fonts, display=swap, preconnect).  
- Chinese pages: Noto Sans SC 400/700/900 for headings and body, with
Inter as the Latin fallback. Chinese body line-height 1.75; Chinese
headings use 700-900 and no negative letter-spacing.  
- Fluid scale: h1 clamp(2.25rem, 5vw, 4rem); h2 clamp(1.75rem, 3.5vw,
2.75rem); h3 1.375rem; body 1.0625rem; line-height 1.6 body, 1.15
headings (English).  
  
The signature slogan:  
"I want you to always have the best." Render it as styled TEXT (not an
image): Montserrat 800, --gold-500, a large decorative opening quote
mark in --gold-500 at 40% opacity and a closing quote mark in
--grey-300, echoing the Rockwills artwork. Reusable component .slogan.
It stays in English on BOTH language versions as a brand line; on
Chinese pages add a smaller Chinese line underneath:
我希望你永远拥有最好的。  
  
Layout: 8px spacing scale; max width 1200px; side padding 20px mobile /
32px desktop; section padding 64px mobile / 96px desktop; radius 12px
cards, 999px pills; one soft card shadow token; breakpoints 640 / 900 /
1200px; mobile-first.  
  
Buttons (one system, used everywhere): .btn-primary (gold background,
ink-900 text, bold, pill, min-height 48px); .btn-secondary (transparent,
2px ink-900 border); .btn-whatsapp (#25D366, white text, inline SVG
WhatsApp icon); .btn-link (text with an arrow that slides 4px on hover).
Visible :focus-visible on all.  
  
Motion: subtle. Fade-up on scroll (once), 200ms hovers, count-up stats
once. All disabled under prefers-reduced-motion.  
  
=====================================================================  
TECHNOLOGY STACK  
=====================================================================  
- HTML5 semantic elements, one h1 per page, logical heading order.  
- ONE shared stylesheet (assets/css/style.css) with custom properties,
Flexbox and Grid. No CSS framework.  
- ONE shared script (assets/js/main.js), loaded with defer. Vanilla
JavaScript only.  
- No build tools, no npm, no backend, no database, no form services.
Must work locally (VS Code Live Server) and when uploaded as-is to
Netlify.  
- External resources allowed: Google Fonts and the Google Maps iframe
embed only. Icons are inline SVG.  
- If you believe something outside this stack is genuinely needed, STOP
and explain why first.  
  
=====================================================================  
BILINGUAL ARCHITECTURE  
=====================================================================  
- English pages live at the root; Chinese pages live in /cn/ with
identical file names (index.html and cn/index.html, and so on).  
- Each language is a complete, separate HTML file with its own text. Do
NOT translate in the browser with JavaScript; Google must see real
Chinese text.  
- \<html lang="en"\> on English pages, \<html lang="zh-Hans-MY"\> on
Chinese pages.  
- Every page has hreflang alternates for en, zh-Hans-MY and x-default
(x-default = English).  
- Header language switcher "EN \| 中文" links to the SAME page in the
other language. On mobile it sits at the top of the slide-in panel.  
- Chinese pages reference shared files with ../assets/...  
- All text created by JavaScript (form errors, quiz text, WhatsApp
messages, toasts, filter announcements) lives in ONE I18N object in
main.js with 'en' and 'zh' keys, chosen by
document.documentElement.lang. No user-facing string may be hard-coded
inside a function.  
- Chinese copy: natural Malaysian Chinese in simplified characters,
written for Malaysian readers, not mainland legal phrasing. Do not
translate word for word; keep the meaning and tone. Use this glossary,
unless rockwills.com/cn/ uses a different term, in which case follow
Rockwills:  
Will 遗嘱 \| Executor 遗嘱执行人 \| Trustee 受托人 \| Trust 信托 \|
Probate 遗嘱认证 \| Letters of Administration 遗产管理书 \| Intestate
无遗嘱身故 \| Guardian 监护人 \| Beneficiary 受益人 \| Estate planning
遗产规划 \| Will custody 遗嘱保管 \| Insurance trust 保险信托 \| Estate
administration 遗产管理  
The first time a legal term appears on a Chinese page, put the English
term in brackets after it.  
  
=====================================================================  
FILE STRUCTURE  
=====================================================================  
/  
├── index.html Home  
├── about.html Meet Wong Wai Sing  
├── services.html All services + Will Custody, Estate Administration,
Advisory & Family Office  
├── will-writing.html Malaysian & foreign will writing  
├── trusts.html Trust services  
├── do-i-need-a-will.html Life situations + 2-minute self-check  
├── talks.html Estate planning talks for organisations  
├── resources.html FAQ + guides  
├── contact.html Book a consultation, visit, map  
├── privacy.html PDPA privacy notice  
├── 404.html  
├── cn/ Chinese versions of ALL the pages above, same file names  
├── robots.txt  
├── sitemap.xml both languages  
├── IMAGE_MANIFEST.md  
└── assets/  
├── css/style.css  
├── js/main.js  
└── img/ (empty for now)  
  
=====================================================================  
SHARED COMPONENTS (identical on every page of the same language)  
=====================================================================  
Header navigation (EN / ZH):  
- Services / 服务 (dropdown): All Services / 全部服务, Will Writing /
遗嘱撰写, Trust Services / 信托服务, Will Custody / 遗嘱保管, Estate
Administration / 遗产管理, Advisory & Family Office / 家族传承与咨询.
The last three link to anchors on services.html (#custody,
\#estate-admin, \#advisory).  
- Do I Need a Will? / 我需要遗嘱吗？  
- Talks / 讲座  
- About / 关于我  
- Resources / 资源 (dropdown): FAQ / 常见问题, Guides / 指南  
- Right side: language switcher, phone number +60 17-573 6665 (tel:
link), .btn-primary "Book a Free Consultation" / "预约免费咨询" -\>
contact.html  
- Mobile: hamburger opens a full-height slide-in panel; dropdowns become
accordions; the panel ends with a WhatsApp button and the phone number.
Focus trapped while open; Esc closes it.  
- The current page gets aria-current="page" and a gold underline.  
  
Footer (ink-900 background; 5 columns on desktop, stacked accordions on
mobile):  
- Column 1 Brand: WWS wordmark, name, title, centre name, the .slogan
component.  
- Column 2 Services: same links as the dropdown.  
- Column 3 Learn: Do I Need a Will?, FAQ, Guides, Talks, About Rockwills
(external: https://rockwills.com/about-rockwills/, new tab,
rel="noopener").  
- Column 4 Visit: full address, opening hours, "Walk-ins welcome" /
"欢迎直接到访", Google Maps link.  
- Column 5 Contact: phone (tel:), WhatsApp (wa.me). Nothing else.  
- Bottom bar: "© {year} Wong Wai Sing \| Licensed Rockwills Senior
Estate Planner \| Rockwills Ipoh Will & Trust Services" (Chinese version
on cn/ pages), Privacy link, and the disclosure line: "The Trust
Services promoted by Rockwills Corporation Sdn Bhd and its franchisees
are provided by Rockwills Trustee Berhad." (keep this line in English on
both versions, with a Chinese translation underneath on cn/ pages). Year
set by JavaScript.  
  
Floating WhatsApp button: bottom-right on every page. Opens
https://wa.me/60175736665 with a pre-filled message in the page's
language that names the topic of the current page (e.g. "Hi, I'm
interested in Trust Services and would like to book a free
consultation." / "您好，我想了解信托服务，并预约免费咨询。"). Use
encodeURIComponent. On mobile it sits above a slim sticky bottom bar
with two buttons: Call / 致电 and WhatsApp.  
  
=====================================================================  
CONTENT SOURCE  
=====================================================================  
All service descriptions, processes, FAQ answers and group facts come
from the official Rockwills website (https://rockwills.com; Chinese
terms from https://rockwills.com/cn/). Rewrite in our own words: same
meaning, not copied sentence by sentence. Write for readers with no
legal background: short sentences, explain each legal term the first
time it appears.  
  
Rockwills Group facts (store ONCE in main.js; always labelled as
Rockwills Group):  
- Established 1995; pioneer of will writing, trust and will custody
services in the region  
- 360,000+ wills written  
- 200,000+ executor and trustee appointments  
- RM29 billion+ assets under trust  
- 6,500+ Rockwills estate planners nationwide  
- Vision: to help 1 million families preserve their legacies  
- Core values T-R-U-S-T: Trustworthiness, Responsibility, Understanding,
Service Excellence, Teamwork  
  
=====================================================================  
CONTENT INTEGRITY RULES (NON-NEGOTIABLE)  
=====================================================================  
1. Never present Rockwills Group numbers or awards as Wong Wai Sing's
personal achievements. Group facts always carry a label such as "Backed
by Rockwills Group" / "Rockwills 集团实力".  
2. Never invent testimonials, client names, reviews, star ratings,
awards, media features or personal stories.  
3. Personal facts about Wong Wai Sing come ONLY from FIXED BUSINESS DATA
and the two STORY variables. Do not fill gaps with plausible-sounding
details.  
4. Testimonials, press logos and audience logos: build the components
fully, but every one of these sections has the class .is-hidden at
launch, plus an HTML comment explaining that removing .is-hidden turns
it on once real content (with written permission) exists. Never show
visible "\[placeholder\]" text to visitors.  
5. The story section is the only visible placeholder allowed, and it
carries \<!-- TODO: do NOT publish until replaced with the real story
--\>.  
6. The site must never look like or claim to be the official Rockwills
Corporation website: no portal logins, no Rockwills HQ address or phone
as the contact, no "Join as Franchisee" or "Refer & Earn", no "official
site" wording. Wong Wai Sing's name always comes first; Rockwills
appears as "Licensed Rockwills Senior Estate Planner".  
7. No RM prices or package amounts anywhere. Where a Rockwills plan has
terms, write "Terms as per Rockwills; ask for current details" / "条款以
Rockwills 为准，欢迎询问最新详情".  
8. Every service page ends with a one-line disclaimer: general
information only, not legal advice.  
9. Only claim what FIXED BUSINESS DATA confirms. Free consultation,
walk-ins, home and office visits: yes. Video calls, evenings, Legacy
Video, email, social media: never.  
  
=====================================================================  
IMAGES  
=====================================================================  
No final images yet. Do NOT use stock photo URLs, AI-generated images or
any external image. For every image the design needs, insert:  
\<div class="img-slot" data-slot="home-hero-portrait"
style="aspect-ratio: 4/5" role="img" aria-label="Portrait of Wong Wai
Sing, cut-out, smiling, business attire"\>\<span\>home-hero-portrait ·
4:5 · cut-out PNG\</span\>\</div\>  
.img-slot = soft gold-100 box, dashed grey-300 border, slot label
centred in small muted text. Slot names are unique
(page-section-description) and SHARED by both languages (the Chinese
page uses the same slot with a Chinese aria-label).  
Maintain IMAGE_MANIFEST.md as a table: slot \| pages \| aspect ratio \|
recommended size (px) \| what the photo should show \| file name (e.g.
home-hero-portrait.webp) \| alt EN \| alt ZH.  
  
=====================================================================  
SEO (every page, both languages)  
=====================================================================  
- Unique \<title\> under 60 characters (Chinese titles under 30
characters), naming Ipoh / 怡保 where natural.  
- Unique meta description under 155 characters (Chinese under 80). Use
the SHORT address in descriptions, never the full address.  
- Canonical, hreflang, og:url and og:image use {{DOMAIN}} (e.g.
{{DOMAIN}}/cn/trusts.html).  
- Open Graph + Twitter card tags; theme-color \#1C1F24; viewport meta.  
- index.html, cn/index.html, contact.html and cn/contact.html include
JSON-LD (@type LegalService) with name, address, telephone
"+60175736665", openingHours "Mo-Su 10:00-17:00", areaServed Ipoh and
Perak, availableLanguage, and parentOrganization Rockwills. No email
field.  
- resources.html and cn/resources.html include FAQPage JSON-LD in their
own language.  
- robots.txt and sitemap.xml list every page in both languages.  
  
=====================================================================  
ACCESSIBILITY  
=====================================================================  
Skip link; visible focus; full keyboard support; dropdowns and
accordions are buttons with aria-expanded/aria-controls; carousels have
prev/next buttons, labelled dots, pause on hover/focus, never
auto-advance faster than 6s; form fields have \<label\>s and inline
errors linked with aria-describedby; tap targets 44x44px minimum.  
  
=====================================================================  
FORMS (WhatsApp only, no backend)  
=====================================================================  
- Forms validate in JavaScript, then build a tidy multi-line message in
the page's language and open https://wa.me/60175736665?text=... with
encodeURIComponent.  
- Call window.open() DIRECTLY inside the submit handler (no await or
setTimeout before it), otherwise phones block it as a pop-up. If
window.open returns null, fall back to window.location.href.  
- No Netlify Forms, no form services, no hidden data collection. A
honeypot field is still used to stop bots.  
- Every form collecting personal data has a required PDPA consent
checkbox linking to privacy.html (or cn/privacy.html).  
- Phone validation accepts Malaysian formats: 01X-XXXXXXX, 011-XXXXXXXX,
+601X..., with spaces or dashes.  
  
=====================================================================  
JAVASCRIPT (main.js)  
=====================================================================  
One small named function per feature, each with a short comment, each
checking that its elements exist before running:  
initNav, initReveal, initCounters, initCarousel, initAccordion,
initWhatsApp, initForms, initFilter (shared by the trust finder and the
guides grid), initSubnav, initFaqSearch, initSelfCheck, setYear.  
Keep each function short and readable. Quality over feature count: if a
feature in a page prompt cannot be built well, say so instead of
shipping a weak version.  
  
=====================================================================  
CODE QUALITY  
=====================================================================  
- Clean, consistently indented, beginner-readable; short comments above
major sections and every JS function.  
- Simple BEM-like class names (.card, .card\_\_title,
.card--featured).  
- No inline styles except aspect-ratio on .img-slot. No duplicated CSS
rules.  
- Wrap header and footer in \<!-- ===== HEADER START ===== --\> / \<!--
===== HEADER END ===== --\> (and FOOTER) comments so they are easy to
update across files.  
  
=====================================================================  
HOW WE WILL WORK  
=====================================================================  
Step 1 (this message): reply with  
(a) your Shep Hyken observations, or one line saying you cannot
browse;  
(b) a short bullet confirmation of the plan;  
(c) any questions you genuinely need answered;  
(d) the complete assets/css/style.css, assets/js/main.js (including the
SITE, GROUP_FACTS and I18N objects), the English AND Chinese header and
footer HTML, and the initial IMAGE_MANIFEST.md.  
Do not build any page yet.  
Step 2 onwards: I send one page prompt at a time. Build that page in
BOTH languages (e.g. index.html and cn/index.html) using the shared CSS
and JS. Any new CSS or JS is given as a clearly marked addition to
style.css or main.js, never a separate file.  
  
WHEN YOU PROVIDE CODE, ALWAYS STATE:  
1. File name and full path.  
2. Complete file or addition; for an addition, exactly where it goes.  
3. What the code does, in 2-3 plain sentences.  
4. How to test it in VS Code with Live Server: what to click and what
should happen on desktop and at 375px (Chrome DevTools device mode), in
both languages.  
5. Which image slots were added to IMAGE_MANIFEST.md.  
  
Do not assume I understand advanced programming. If anything in this
brief is unclear or contradictory, ask before building.

## PAGE PROMPT 1：index.html + cn/index.html（首页）

首页的区块顺序和 Shep 的首页一一对应。Legacy Video
卡片已换成家族传承，评价区默认隐藏。

PAGE: index.html + cn/index.html (Home)  
  
PURPOSE:  
The page most visitors land on from Google or a WhatsApp link. Within
one scroll it must answer: Who is this person? Why should I trust him?
Why do I need this now? Every section ends with a way to contact him.
Follow the Shep Hyken homepage structure from the master prompt, section
by section. Build both languages; the Chinese page mirrors the English
structure exactly.  
  
SEO:  
- EN \<title\>: Estate Planner in Ipoh \| Wills & Trusts \| Wong Wai
Sing  
- ZH \<title\>: 怡保遗产规划师 \| 遗嘱与信托 \| 黄伟成  
- EN description: Licensed Rockwills estate planner at AEON Big Falim,
Ipoh. Will writing and trusts for 1,000+ families. Free consultation,
walk-ins welcome.  
- ZH description: 怡保 Rockwills
持牌遗产规划师，服务超过1,000个家庭。遗嘱撰写与信托规划，免费咨询，欢迎到访
AEON Big Falim 二楼。  
- Include the LegalService JSON-LD block.  
  
SECTIONS (in this exact order):  
  
1. HERO  
- Eyebrow: "Licensed Rockwills Estate Planner in Ipoh" / "怡保 Rockwills
持牌遗产规划师"  
- H1: "A Will Isn't About Death. It's About the People You Love." /
"遗嘱不是关于离开，而是关于你爱的人。"  
- Subheading (one line, muted): "The real problems are frozen bank
accounts, family disputes, children without a guardian, and years of
court paperwork." /
"真正的问题是：银行户口被冻结、家人起争执、孩子没有监护人，还有漫长的法庭手续。"  
- Credentials line with vertical bars: "Senior Estate Planner \| 1,000+
Families Served \| 10 Years' Experience \| Own Service Centre in Ipoh" /
"高级遗产规划师 \| 服务超过1,000个家庭 \| 10年经验 \|
怡保自设服务中心"  
- Paragraph: Wong Wai Sing helps Perak families put a clear plan in
place, so that when the time comes, the people they love are protected,
provided for and spared the stress.  
- Buttons: .btn-primary "Book a Free Consultation" -\> contact.html;
.btn-link with a circular arrow icon "Do I need a Will? Take the
2-minute check" -\> do-i-need-a-will.html  
- Small line under the buttons: "Walk-ins welcome daily, 10am–5pm at
AEON Big Falim" / "每天上午10时至下午5时，欢迎直接到 AEON Big Falim
找我们"  
- Right side: img-slot "home-hero-portrait" (4:5, cut-out PNG) on a
large soft gold-100 blob. A small white card overlaps its bottom edge:
name, title, tiny gold badge "Licensed Rockwills Planner".  
- Mobile: text first, portrait below at 80% width, buttons full width.  
  
2. CREDIBILITY STRIP  
- Label: "Backed by Rockwills Group" / "Rockwills 集团实力"  
- Four facts with thin dividers, read from GROUP_FACTS: Since 1995 \|
360,000+ Wills Written \| RM29 Billion+ Assets Under Trust \| 6,500+
Estate Planners  
- A second row "As featured in" + img-slot "home-press-logos" (8:1),
class .is-hidden.  
  
3. PROBLEM -\> SOLUTION  
- H2: "Plan Once, and \*\*Protect Your Family for Generations\*\*" (bold
part in gold) / "规划一次，\*\*守护家人几代人\*\*"  
- Paragraph 1: Most families don't lose wealth because they had too
little. They lose it because nothing was written down. Without a Will,
the law decides who gets what, assets can be frozen for months or years,
and relatives may disagree over decisions you could have made in one
meeting.  
- Paragraph 2: Estate planning is not only for the rich. If you are
married, have children, own property, run a business or hold insurance,
you already have something worth protecting.  
- Bold takeaway: "The goal is simple: your wishes, carried out exactly,
with no stress left for your family."  
- .btn-primary "Let's Talk About Your Family's Plan" -\> contact.html  
- Right side on desktop: img-slot "home-problem-family" (4:3).  
  
4. PERSONAL STATS (three big numbers; these are HIS numbers)  
- House icon: "Families protected" / "守护的家庭" -\> 1,000+
(count-up)  
- Calendar icon: "Years of experience" / "年经验" -\> 10 (count-up)  
- Building icon: "Own service centre" / "自设服务中心" -\> "Ipoh" /
"怡保" (text, no count-up), sub-label "One of the few Rockwills planners
with a dedicated office" / "少数拥有独立办公室的 Rockwills 规划师之一"  
  
5. PHOTO STRIP  
Four 4:3 img-slots (horizontal scroll-snap on mobile):
"home-strip-office", "home-strip-consultation", "home-strip-talk",
"home-strip-signing".  
  
6. SLOGAN BAND  
- Full-width gold-100 band with the .slogan component, very large.  
- Line under it: "That is the promise behind every Will and every Trust
I prepare." / "这是我为每一份遗嘱、每一个信托许下的承诺。"  
- .btn-secondary "Meet Wong Wai Sing" / "认识黄伟成" -\> about.html  
  
7. WHAT THE DATA SAYS  
- H2: "Why So Many Malaysians Are Still Unprotected" /
"为什么那么多大马人还没有保障"  
- Three cards, huge number + 1-2 lines:  
a) "63%" - In a Rockwills survey of 521 Malaysians, 63% had not written
a Will or set up a Trust. Source line under the card: Rockwills "Will
You or Will You Not" survey, reported by The Edge Malaysia (2018).  
b) "1958" - Without a Will, a non-Muslim estate is divided by a fixed
formula under the Distribution Act 1958, whatever you would have
wanted.  
c) "2" - A valid Will must be signed in front of two witnesses, and a
beneficiary or their spouse should not be one of them.  
- .btn-primary "Take the 2-Minute Will Check" -\>
do-i-need-a-will.html  
  
8. SERVICES GRID  
- H2: "How I Can Help" / "我能为你做什么"  
- Intro: Every family is different. These are starting points, not
off-the-shelf packages. We begin with a conversation about your
situation and build the plan around it.  
- Six cards: gold tag pill, title, 3 bullets, .btn-link:  
1. "I only have assets in Malaysia" - Malaysian Will Writing -
consultation at the centre, your home or office; reviewed by Rockwills'
in-house legal team; stored safely in the Rockwills custody vault -\>
will-writing.html  
2. "I have assets overseas" - Foreign Will Writing - planning for assets
outside Malaysia; avoids cross-border complications; coordinated with
your Malaysian Will -\> will-writing.html#foreign  
3. "I want to protect specific people" - Trust Services - insurance
trust; trusts for children, parents and special needs; money released
the way you decide -\> trusts.html  
4. "I want my Will kept safe" - Will Custody - humidity-controlled
vault; 24-hour security; only your Executor can retrieve it -\>
services.html#custody  
5. "I want an experienced Executor" - Estate Administration - Rockwills
Trustee Berhad as your Executor; impartial and permanent; spares your
family the legal work -\> services.html#estate-admin  
6. "I want my business and wealth to pass on smoothly" - Advisory &
Family Office - family business succession; trust structures for family
wealth; Rockwills specialists behind you -\> services.html#advisory  
- .btn-secondary "See All Services" / "查看全部服务" -\> services.html  
  
9. TESTIMONIAL CAROUSEL (built but hidden)  
- H2: "What Families Say" / "客户心声"  
- Build the full carousel with 3 slides (quote icon, one-word bold
title, quote, client first name + town), wrapper class .is-hidden, plus
a comment explaining how to enable it once real testimonials with
written permission exist. Slide text inside the HTML may be "\[Real
testimonial\]" since it is never shown while hidden.  
  
10. HOW IT WORKS  
- Step 1 Discuss / 了解: a relaxed conversation at the Ipoh centre
(appointment or walk-in), your home or your office, about your family
and assets.  
- Step 2 Instruct / 决定: you decide who receives what, who will be
Executor and who will be guardian; the Will is drafted and legally
vetted.  
- Step 3 Sign / 签署: you sign in front of two witnesses, and the Will
goes into safe custody.  
- Horizontal on desktop, vertical timeline on mobile.  
  
11. MEET WONG WAI SING  
- Left: H2 "Meet Wong Wai Sing" / "认识黄伟成". Two short paragraphs
from FIXED BUSINESS DATA (title, 10 years, 1,000+ families, his own
centre at AEON Big Falim, the four languages). Do not add a story
teaser; the story lives only on about.html. .btn-primary "Learn More" /
"了解更多" -\> about.html  
- Right: img-slot "home-meet-portrait" (3:4).  
  
12. LEAD CAPTURE BAND  
- Left: img-slot "home-lead-checklist" (1:1).  
- Right: H3 "Get a Free Personal Assets Checklist" /
"免费索取个人资产清单"; one line: it helps your family find every
account, policy and property in one place. Form: name, WhatsApp number,
PDPA checkbox, .btn-whatsapp "Send Me the Checklist". Submit opens
WhatsApp with a pre-filled request. \<!-- TODO: confirm with Rockwills
which checklist or booklet may be shared --\>  
  
13. FINAL CTA BAND (ink-900)  
- H2: "Your family deserves a plan, not a guess." /
"你的家人值得一个清楚的计划，而不是猜测。"  
- Buttons: .btn-primary "Book a Free Consultation", .btn-whatsapp
"WhatsApp Wong Wai Sing"  
- Small line: "Free consultation · Walk-ins welcome daily 10am–5pm ·
English, Mandarin, Cantonese, Malay" / "免费咨询 ·
每天上午10时至下午5时欢迎到访 · 英语、华语、广东话、马来语"  
  
ACCEPTANCE CHECKLIST:  
- At 375px, hero headline, credentials line and both buttons fit without
horizontal scroll, in both languages.  
- Phone link, WhatsApp buttons and the language switcher work on both
pages.  
- Counters animate once; under reduced motion they show the final value
immediately.  
- The testimonial section and press row are present in the HTML but not
visible.  
- No email, social icon, video consultation, evening time or Legacy
Video appears.  
- Lighthouse mobile: Accessibility 95+, SEO 95+.  
- New image slots listed in IMAGE_MANIFEST.md with EN and ZH alt text.

## PAGE PROMPT 2：about.html + cn/about.html（关于你爸）

前半讲你爸个人，后半讲他背后的 Rockwills
集团。入行故事只留位置，奖项先只写名称。

PAGE: about.html + cn/about.html (Meet Wong Wai Sing)  
  
PURPOSE:  
People do not hand their family's future to a company; they hand it to a
person. This page makes the visitor feel they already know Wong Wai
Sing: who he is, why he does this work, how he works, and that an
established group stands behind him. Build both languages.  
  
SEO:  
- EN \<title\>: About Wong Wai Sing \| Rockwills Estate Planner, Ipoh  
- ZH \<title\>: 关于黄伟成 \| 怡保 Rockwills 遗产规划师  
- EN description: Meet Wong Wai Sing, licensed Rockwills Senior Estate
Planner with 10 years' experience helping 1,000+ Perak families with
Wills and Trusts.  
- ZH description: 认识黄伟成，Rockwills
持牌高级遗产规划师，10年来协助超过1,000个霹雳州家庭规划遗嘱与信托。  
  
SECTIONS:  
  
1. PAGE HERO  
- Breadcrumb: Home / About · 首页 / 关于我  
- Eyebrow: "Meet Your Estate Planner" / "认识你的遗产规划师"  
- H1: "Hi, I'm Wong Wai Sing." / "你好，我是黄伟成。"  
- Intro: licensed Rockwills Senior Estate Planner, running his own
Rockwills service centre at AEON Big Falim, Ipoh, helping families with
Wills, Trusts and estate planning for 10 years.  
- Right: img-slot "about-hero-portrait" (4:5, cut-out) on the gold blob,
same treatment as the home hero.  
  
2. WHY I DO THIS  
- H2: "Why I Do This Work" / "我为什么做这份工作"  
- Narrow reading column (max 680px; Chinese max 640px) with a pull-quote
beside it on desktop.  
- Body: {{STORY_EN}} on the English page, {{STORY_ZH}} on the Chinese
page, inside a visible dashed box until replaced, plus \<!-- TODO: do
NOT publish until replaced with the real story --\>.  
- Pull-quote: a second dashed box "\[One sentence from his real
story\]".  
- Do not write a sample story, not even as an example.  
  
3. AT A GLANCE (2x2 on mobile, 4 across on desktop)  
- "10" years in estate planning / 年遗产规划经验  
- "1,000+" families served / 个家庭  
- "4" languages: English, Mandarin, Cantonese, Malay /
种语言：英语、华语、广东话、马来语  
- "Ipoh" his own Rockwills service centre at AEON Big Falim / 怡保 AEON
Big Falim 自设服务中心  
  
4. HOW I WORK (four principle cards with icons, first person)  
- I listen first / 先聆听 - every plan starts with your family
situation, not a product.  
- I explain in plain words / 用简单的话解释 - you understand every
clause before you sign; no pressure, no rushing.  
- I come to you, or you come to me / 我上门，或你来找我 - home or office
visits, or drop by the centre any day 10am–5pm; appointments
recommended, walk-ins welcome.  
- I stay with you / 长期陪伴 - when life changes (marriage, children,
new property, divorce), I help you review and update your plan.  
  
5. RECOGNITION  
- H2: "Recognition" / "荣誉"  
- Two simple award cards built from the awards array in main.js:
"Rockwills CEO Award" and "Rockwills Platinum Club" (keep these English
names on the Chinese page as well, until official Chinese names are
confirmed). No years shown while year is null; the layout must still
look complete without years. \<!-- TODO: confirm exact award names and
years --\>  
- Do not add any award that is not in the array.  
  
6. THE SERVICE CENTRE  
- H2: "Visit the Ipoh Service Centre" / "欢迎来怡保服务中心"  
- Left: full address, "Daily, 10:00 am – 5:00 pm", "Walk-ins welcome;
appointments recommended", and \<!-- TODO: add landmark and parking tips
inside AEON Big Falim --\>.  
- Right: img-slots "about-office-exterior" (16:9) and
"about-office-interior" (16:9), stacked.  
- .btn-secondary "Get Directions" / "导航前往" -\> Google Maps search
link for the full address (new tab).  
  
7. BACKED BY ROCKWILLS GROUP  
- H2: "Backed by Malaysia's Pioneer in Will Writing" /
"背后是马来西亚遗嘱撰写的先驱"  
- Paragraph: Rockwills started in 1995 and pioneered professional will
writing, trust and will custody services in the region. Trust services
are provided by its licensed trust company, Rockwills Trustee Berhad. As
a licensed Rockwills planner, Wong Wai Sing works with the group's
in-house lawyers, trust officers and custody facilities.  
- Stat row from GROUP_FACTS, count-up, labelled "Rockwills Group" /
"Rockwills 集团": 360,000+ Wills written; 200,000+ Executor and Trustee
appointments; RM29 billion+ assets under trust; 6,500+ estate
planners.  
- T-R-U-S-T tiles: big gold letter + word (EN), with the Chinese word
under each on cn/ pages: Trustworthiness 诚信, Responsibility 负责,
Understanding 体谅, Service Excellence 卓越服务, Teamwork 团队合作.  
- Vision line in italics: "Rockwills' vision: to help 1 million families
preserve their legacies." / "Rockwills
的愿景：帮助一百万个家庭守护他们的传承。"  
- .btn-link "Learn more about Rockwills" / "了解 Rockwills" -\>
https://rockwills.com/about-rockwills/ (Chinese page links to
https://rockwills.com/cn/about-rockwills/), new tab, rel="noopener".  
  
8. CLOSING CTA  
- H2: "Let's Have a Conversation" / "我们聊聊吧"  
- Line: "The first consultation is free. Most families leave it with a
lot more peace of mind." /
"第一次咨询免费，大部分家庭聊完之后都安心了许多。"  
- Buttons: .btn-primary "Book a Free Consultation", .btn-whatsapp
"WhatsApp Me" / "WhatsApp 我"  
  
TONE:  
First person in sections 2, 4 and 8; third person elsewhere. Warm,
humble, specific. No superlatives such as "best", "No. 1" or "top" (the
slogan is the only exception).  
  
ACCEPTANCE CHECKLIST:  
- The story section is clearly a placeholder and cannot be mistaken for
real content, in both languages.  
- Every Rockwills number is labelled as group data.  
- The award cards look finished without years.  
- The directions link opens the correct address.  
- At 375px the T-R-U-S-T tiles wrap cleanly (3 + 2, or one column).  
- New image slots listed in IMAGE_MANIFEST.md.

## PAGE PROMPT 3：services.html + cn/services.html（服务总览）

服务目录加上三个次要服务的详细说明。Legacy Video
已删除，讲座以卡片形式链接到讲座页。

PAGE: services.html + cn/services.html (All Services)  
  
PURPOSE:  
One place where a visitor sees every service Wong Wai Sing offers
through Rockwills, finds the one matching their situation, and reads
enough to book. Will Writing and Trusts have their own pages; this page
gives full detail for Will Custody (#custody), Estate Administration
(#estate-admin) and Advisory & Family Office (#advisory), plus Other
Professional Services (#other). Build both languages; anchor ids are
identical on both.  
  
SEO:  
- EN \<title\>: Estate Planning Services in Ipoh \| Wong Wai Sing  
- ZH \<title\>: 怡保遗产规划服务 \| 黄伟成  
- EN description: Will writing, trusts, will custody, executorship and
succession planning in Ipoh through licensed Rockwills planner Wong Wai
Sing. Free consultation.  
- ZH description:
在怡保提供遗嘱撰写、信托、遗嘱保管、遗产管理与家族传承规划。Rockwills
持牌规划师黄伟成，免费咨询。  
  
SECTIONS:  
  
1. PAGE HERO  
- Breadcrumb: Home / Services · 首页 / 服务  
- H1: "Estate Planning, Done Properly" / "把遗产规划做好、做对"  
- Intro: From your first Will to a family trust or a business succession
plan, every service is backed by Rockwills' legal team, licensed trust
company and custody facilities.  
- Right: img-slot "services-hero" (16:9), a consultation across a
table.  
  
2. "START WITH YOUR SITUATION" FINDER  
- H2: "Start With Your Situation" / "从你的情况开始"  
- Six first-person pill links:  
"I only have assets in Malaysia" / "我的资产只在马来西亚" -\>
will-writing.html  
"I have assets overseas" / "我在海外也有资产" -\>
will-writing.html#foreign  
"I want to protect specific people" / "我想保障特定的家人" -\>
trusts.html  
"I want my Will kept safe" / "我想妥善保管遗嘱" -\> \#custody  
"I want someone experienced as my Executor" / "我想找有经验的遗嘱执行人"
-\> \#estate-admin  
"I want my business and wealth to pass on smoothly" /
"我想让事业和财富顺利传承" -\> \#advisory  
- Mobile: full-width vertical list. Smooth scrolling with
scroll-margin-top so headings are not hidden under the sticky header.  
  
3. SERVICE OVERVIEW GRID  
Seven cards (same .card component as the home grid): tag line, title,
2-sentence summary, link. Order: Malaysian Will Writing, Foreign Will
Writing, Trust Services, Will Custody, Estate Administration, Advisory &
Family Office, Estate Planning Talks (-\> talks.html, tag "For companies
and associations" / "企业与社团讲座").  
  
4. \#custody - WILL CUSTODY / 遗嘱保管  
- Tag: "I want my Will kept in a safe place"  
- Lead: A Will that cannot be found is as good as no Will at all.
Rockwills keeps your original Will safe so your Executor can retrieve it
when it matters.  
- Benefit grid (icon + title + one line), 2 columns mobile, 4 desktop:  
Easily located - you or your Executor can find it quickly.  
Confidential - after your passing, only your appointed Executor may
retrieve it.  
Safe storage - humidity-controlled vault, protected against fire and
flood.  
Tamper-proof - security stamp embossing on every page.  
Unique digital code - accurate identification of each Will.  
RFID tracking - every Will is tagged and tracked.  
Secure facility - biometric access, 24-hour CCTV, regular audits.  
Good location - close to a police station and fire station.  
- Plans box (gold-100): "Custody plans: Annual, Lifetime and Lifetime
Plus. Some plans include complimentary accidental death coverage and,
with Lifetime Plus, a probate legal-fee subsidy. Terms as per Rockwills;
ask for current details." No RM amounts.  
- img-slot "services-custody-vault" (4:3)  
- .btn-link "Ask about Will Custody" -\> WhatsApp, message names Will
Custody.  
  
5. \#estate-admin - ESTATE ADMINISTRATION / 遗产管理  
- Tag: "I want someone experienced to be my Executor"  
- Plain explanation: An Executor carries out your Will after you pass
away: collecting assets, paying debts, applying for probate and
distributing what is left. It is heavy, time-consuming work that often
lands on a grieving family member.  
- The alternative: appoint Rockwills Trustee Berhad as your Executor and
Trustee, so your family does not have to deal with court hearings, tax,
accounts and paperwork while grieving.  
- Five advantage cards:  
Legal knowledge - more than 30 in-house legal professionals.  
Permanence - a company does not pass away midway through the job.  
Resources - trained staff with the time and systems to do it properly.  
Impartial - follows your written wishes through structured processes,
without taking sides.  
Experience - Rockwills reports that more than 65% of clients who
appointed it as Executor did so for its experience.  
- img-slot "services-estate-admin" (4:3)  
  
6. \#advisory - ADVISORY & FAMILY OFFICE / 家族传承与咨询  
- Tag: "I want my business and wealth to pass on smoothly"  
- Copy: For business owners and families with significant assets, a Will
alone is rarely enough. Rockwills' specialists help design family
business succession plans, trust structures and family office
arrangements, so ownership, control and income pass to the next
generation without disputes or disruption.  
- Who it is for: family business owners; partners in a company; families
with property portfolios; families with members overseas.  
- img-slot "services-advisory" (4:3)  
- .btn-link "Talk about succession planning" -\>
contact.html?service=advisory  
  
7. \#other - OTHER PROFESSIONAL SERVICES / 其他专业服务  
- Short block: Rockwills also has in-house legal specialists,
accountants, trust advisors and financial planners. If your situation
does not fit a box, ask, and Wong Wai Sing will connect you with the
right specialist.  
  
8. DISCLAIMER + CLOSING  
- Muted line: general information only, not legal advice; Trust Services
are provided by Rockwills Trustee Berhad.  
- Dark CTA band reused from the home page.  
  
INTERACTION:  
A sticky in-page sub-navigation under the header: Custody / 保管,
Executor / 执行人, Advisory / 传承. It highlights the section in view
(initSubnav). Horizontally scrollable on mobile.  
  
ACCEPTANCE CHECKLIST:  
- Every anchor from the header dropdown lands correctly, not hidden
under the header, in both languages.  
- No RM amounts and no Legacy Video anywhere.  
- Sub-navigation highlight follows scrolling on desktop and mobile.  
- New image slots listed in IMAGE_MANIFEST.md.

## PAGE PROMPT 4：will-writing.html + cn/will-writing.html（遗嘱撰写）

核心业务页，同时承接 "will writing Ipoh" 和 "怡保 遗嘱"
这两类搜索。上一版没有根据的咨询时长已经删掉。

PAGE: will-writing.html + cn/will-writing.html (Malaysian & Foreign Will
Writing)  
  
PURPOSE:  
The main money page and SEO landing page for "will writing Ipoh" / "怡保
遗嘱". A visitor should finish it understanding what a Will does, what
happens without one, exactly what they get from a Rockwills Will
prepared by Wong Wai Sing, and how simple the process is. It must
convert to a consultation or a walk-in. Build both languages.  
  
SEO:  
- EN \<title\>: Will Writing in Ipoh \| Rockwills Will by Wong Wai
Sing  
- ZH \<title\>: 怡保遗嘱撰写 \| Rockwills 遗嘱 \| 黄伟成  
- EN description: Professional will writing in Ipoh. Legally vetted,
safely stored, at our centre, your home or office. Free consultation
with Wong Wai Sing.  
- ZH description:
怡保专业遗嘱撰写，由法律团队审核并妥善保管。可到服务中心、上门或到你的办公室，免费咨询。  
- EN H1 must contain "Will Writing in Ipoh"; ZH H1 must contain "怡保"
and "遗嘱".  
  
SECTIONS:  
  
1. HERO  
- Breadcrumb: Home / Services / Will Writing · 首页 / 服务 / 遗嘱撰写  
- Eyebrow: "I only have assets in Malaysia" / "我的资产只在马来西亚"  
- H1: "Will Writing in Ipoh, Done Properly" /
"在怡保，把遗嘱写好、写对"  
- Lead: A Will makes sure your assets go to the people you choose, names
who will look after your children, and saves your family months of legal
process. Wong Wai Sing prepares Rockwills Wills that are legally vetted
and kept in safe custody.  
- Buttons: .btn-primary "Book a Free Consultation", .btn-whatsapp
"WhatsApp Me"  
- Right: img-slot "will-hero" (4:3), a client reviewing a document.  
  
2. WITH A WILL vs WITHOUT A WILL (the key visual)  
- H2: "What Changes When You Have a Will" /
"有遗嘱和没有遗嘱，差别在哪里"  
- Desktop: a real \<table\> with two columns. Mobile: two toggle buttons
"Without a Will / With a Will" (aria-pressed) switching one card.  
Who inherits: a fixed legal formula (Distribution Act 1958, for
non-Muslims) \| you decide  
Who manages the estate: family applies for Letters of Administration,
usually slower \| your chosen Executor applies for Probate  
Young children: no named guardian \| you name a guardian  
Time for family: typically longer, more paperwork \| typically faster,
clear instructions  
Family disputes: more likely \| far less room for disagreement  
Charities and special wishes: not possible \| included as you wish  
- One line for Muslim visitors: "Planning for Muslim families follows
Faraid and Wasiat rules; Rockwills offers Islamic estate planning. Ask
Wong Wai Sing for details." \<!-- TODO: have Wong Wai Sing confirm this
wording --\>  
  
3. WHAT YOU GET (feature grid, icon + title + 1-2 lines, 3 columns
desktop)  
- Meet where it suits you: at the Ipoh centre (appointment or walk-in),
your home or your office, in private.  
- Legally vetted: every Will is reviewed by Rockwills' team of more than
30 in-house legal advisors.  
- Tamper-proof: a unique digital code and security stamp embossing on
every page.  
- Safe custody: kept in the Rockwills vault with tracking and back-up
systems.  
- Personal Assets Inventory Booklet & Departure Guide: one place to
record assets, liabilities, beneficiaries and key contacts, so your
Executor doesn't have to hunt for them.  
- Room to grow: add Trusts or succession planning later as life
changes.  
  
4. WHO NEEDS A WILL  
- Six compact tiles: I am married / I have children / I own property / I
want my say / I am divorced / I want to give to charity, each with one
line (rewritten from Rockwills' "Do you need a Will?" section).  
- .btn-link "Not sure? Take the 2-minute check" /
"不确定？花2分钟测一测" -\> do-i-need-a-will.html  
  
5. THE PROCESS (3 numbered steps with a connecting line)  
- 1 Discuss / 了解: we talk about your family, assets and wishes. The
first consultation is free.  
- 2 Instruct / 决定: you choose beneficiaries, Executor and guardian;
the Will is drafted and legally vetted.  
- 3 Sign / 签署: you sign in front of two independent witnesses; the
Will goes into safe custody.  
- Do not state how long any step takes.  
- "What to bring" / "需要准备的资料" checklist (decorative check icons):
your IC; a list of main assets (property, bank accounts, insurance,
investments, business shares); names and IC numbers of beneficiaries;
who you want as Executor and guardian.  
  
6. \#foreign - FOREIGN WILL WRITING / 海外资产遗嘱  
- Eyebrow: "I have assets in Malaysia and overseas" /
"我在马来西亚和海外都有资产"  
- Copy: Owning property, bank accounts or investments overseas is
increasingly common. Many people put everything into one Will without
realising each country has its own inheritance rules and court
processes, which can delay or complicate how overseas assets are
handled. A properly structured Foreign Will plans for assets outside
Malaysia so each part of your estate can be dealt with smoothly.  
- Common cases: property in Australia, the UK or Singapore; overseas
bank accounts; shares held abroad; children studying or living
overseas.  
- img-slot "will-foreign" (4:3)  
- .btn-link "Ask about assets overseas" -\> WhatsApp, message names
Foreign Will.  
  
7. VALID WILL ESSENTIALS (gold-100 info card)  
- H3: "What makes a Will valid in Malaysia" /
"在马来西亚，有效遗嘱的条件"  
- You are at least 18 and of sound mind; you make it voluntarily; you
sign in front of two witnesses, who also sign in front of you; a
beneficiary or spouse should not be a witness.  
  
8. MINI FAQ (accordion, 4 questions)  
- What is an Executor?  
- Should I tell the person I want to appoint as Executor? (Yes, get
their consent; consider someone younger than you.)  
- Can I change my Will later? (Yes; review it after marriage, divorce, a
new child or a major purchase.)  
- What happens if I die without a Will?  
- .btn-link "See all FAQs" / "查看所有常见问题" -\> resources.html#faq  
  
9. DISCLAIMER + CTA BAND  
- Disclaimer: general information only, not legal advice.  
- CTA band: H2 "Write Your Will This Month" / "这个月，把遗嘱写好";
buttons Book / WhatsApp; small line "Or simply walk in, daily 10am–5pm
at AEON Big Falim."  
  
ACCEPTANCE CHECKLIST:  
- The comparison is a real table on desktop and an accessible toggle on
mobile, in both languages.  
- \#foreign is reachable from the header dropdown and the home page
card.  
- FAQ accordion is keyboard-operable.  
- No step duration, no RM amounts.  
- New image slots listed in IMAGE_MANIFEST.md.

## PAGE PROMPT 5：trusts.html + cn/trusts.html（信托服务）

Rockwills
的信托产品很多，这一页按"你想保护谁"分组，再用筛选按钮切换，避免一整面墙的产品名称。

PAGE: trusts.html + cn/trusts.html (Trust Services)  
  
PURPOSE:  
Most visitors have heard of a Will but don't understand Trusts. This
page explains in plain language what a Trust does that a Will cannot,
then helps the visitor find the right trust by WHO or WHAT they want to
protect. Present Rockwills' many trust products grouped and filterable,
never as a wall of products. Build both languages.  
  
SEO:  
- EN \<title\>: Trust Services in Ipoh \| Insurance & Family Trusts \|
Wong Wai Sing  
- ZH \<title\>: 怡保信托服务 \| 保险信托与家庭信托 \| 黄伟成  
- EN description: Insurance trusts, family trusts and special needs
trusts in Ipoh, provided by Rockwills Trustee Berhad. Free consultation
with Wong Wai Sing.  
- ZH description: 怡保保险信托、家庭信托与特殊需要信托，由 Rockwills
Trustee Berhad 提供。欢迎预约黄伟成免费咨询。  
  
COMPLIANCE LINE (near the top of the page AND in the footer):  
"Trust Services promoted by Rockwills franchisees and estate planners
are provided by Rockwills Trustee Berhad, a trust company registered
under the Trust Companies Act 1949." (Chinese translation on cn/ pages,
keeping the company and Act names in English.)  
  
SECTIONS:  
  
1. HERO  
- Breadcrumb: Home / Services / Trust Services · 首页 / 服务 /
信托服务  
- Eyebrow: "I want to protect specific people" / "我想保障特定的家人"  
- H1: "Trusts That Protect the People You Love" /
"用信托，保护你爱的人"  
- Lead: A Will says who gets what. A Trust also controls when, how and
for what purpose they receive it, and trust assets can often be released
without waiting for probate.  
- Buttons: Book / WhatsApp  
- Right: img-slot "trusts-hero" (4:3), a parent with a child.  
  
2. WILL vs TRUST  
- H2: "Will or Trust? Often Both." / "遗嘱还是信托？通常两者都需要"  
- Three-row comparison:  
When it works: Will - after death, through probate \| Trust - set up
now; works during your lifetime and after  
How money is released: Will - usually one distribution \| Trust - can be
staged, for specific purposes (school fees, medical bills, a monthly
allowance)  
Speed for your family: Will - waits for probate \| Trust assets are
outside the estate, so they can be released without waiting for
probate  
- One line: "Most families start with a Will and add a Trust for the
people who need extra protection."  
  
3. TRUST FINDER (core of the page)  
- H2: "Find the Right Trust" / "找到适合你的信托"  
- Filter pills (buttons with aria-pressed): All / 全部 \| My children /
孩子 \| My parents / 父母 \| Myself / 自己 \| My business / 事业 \| My
insurance payout / 保险赔偿金 \| My pets / 宠物  
- Each card has data-for="children parents ..."; initFilter shows/hides
cards with a short fade and updates an aria-live line ("Showing 4 trusts
for My parents" / "共有4种适合「父母」的信托"). With JavaScript off, all
cards show.  
- Cards (title, one plain paragraph, "Good for" line, WhatsApp link
pre-filled with the trust name):  
1. Insurance Trust \[children, parents, myself, insurance\] - directs
your insurance payout to children's education and medical needs,
parents' maintenance, or your own care if you become incapacitated; can
include instructions to settle debts. Good for: parents with life
insurance and young children.  
2. Life Policy Trust \[insurance, children\] - a cost-effective way to
make sure a life policy payout is managed and distributed as you wish.  
3. Trust for Specific Purpose / Family Trust \[children, parents\] -
sets aside assets for named people or causes, such as ageing parents,
children's education or charity; the assets sit outside your estate and
pass with minimum hassle.  
4. Special Needs Trust \[children\] - secures long-term care and funds
for a child with special needs, even if you pass away, become disabled
or fall critically ill.  
5. Elder Care Trust \[parents\] - ensures continued care and financial
support for your elderly parents if something happens to you.  
6. Self Care Trust \[myself\] - protects assets for your own care and
medical needs, activated by events such as critical illness or mental
incapacity.  
7. Lite Trust \[children, parents, myself\] - a simple, practical trust
for straightforward protection and smooth distribution.  
8. Buy-Sell Trust \[business\] - for business partners: agree a fair
value and payment method in advance, often funded by life insurance, so
the business continues and your family receives fair value in cash.  
9. OPC Trust \[business\] - for One Person Companies: your shares pass
to your successor without waiting for probate, while you keep full
control during your lifetime and can change instructions anytime.  
10. Pet Trust \[pets\] - Rockwills was the first in Malaysia to offer
this: appoint a caregiver and set aside funds for your pets' welfare.  
11. Annuity Trust \[children, parents\] - channels income such as rent
from investment properties to your spouse, children or loved ones in a
structured way.  
Do not add any trust that is not on this list.  
  
4. SPOTLIGHT: INSURANCE TRUST (featured band)  
- H2: "Why Insurance Trust Matters" / "为什么保险信托这么重要"  
- Five benefit rows with icons:  
Paid out your way - for specific purposes like school fees, and in
stages instead of a lump sum if you prefer.  
Faster for your family - policies under trust are not part of your
estate, so there is no waiting for Probate or Letters of
Administration.  
No stress for beneficiaries - the Trustee deals with the insurance
company for them.  
Beyond nomination limits - name any person or organisation as
beneficiary, not restricted by insurance nomination rules.  
Change anytime - update your instructions at any point in your
lifetime.  
- img-slot "trusts-insurance-spotlight" (4:3)  
  
5. SPOTLIGHT: BUSINESS OWNERS (two cards side by side)  
- Buy-Sell Trust: fair value agreed in advance; smooth transition
without inexperienced heirs stepping in; funded by life insurance;
impartial trustee; cash for your family.  
- OPC Trust: fast transfer to your successor; full control in your
lifetime (you remain trustee and director); no trustee annual fees until
the trust passes to Rockwills as trustee; change anytime.  
- .btn-link "Talk about business succession" -\>
services.html#advisory  
  
6. PREPAID ADMINISTRATION (small info card)  
- "Prepaid Gold / Silver: lock in estate administration costs today as a
hedge against inflation, with discounts on administration for your
beneficiaries. Terms as per Rockwills; ask for current details."  
  
7. CLOSING  
- Disclaimer: general information only, not legal or tax advice.  
- CTA band: H2 "Not Sure Which Trust Fits?" /
"不知道哪一种信托适合你？"; line "Tell me who you want to protect, and
I'll walk you through the options." /
"告诉我你想保护谁，我为你一一说明。"; buttons Book / WhatsApp.  
  
ACCEPTANCE CHECKLIST:  
- Filter works by mouse, keyboard and touch; the active pill has
aria-pressed="true"; the aria-live count updates in the page's
language.  
- Every WhatsApp link pre-fills the correct trust name in the page's
language.  
- The Rockwills Trustee Berhad line appears near the top and in the
footer.  
- No RM amounts.  
- New image slots listed in IMAGE_MANIFEST.md.

## PAGE PROMPT 6：do-i-need-a-will.html + cn/do-i-need-a-will.html（自我评估）

全站的引流工具。所有题目和结果文字都放进 I18N
对象，中英两个版本共用同一套逻辑。

PAGE: do-i-need-a-will.html + cn/do-i-need-a-will.html (Life
Situations + 2-Minute Self-Check)  
  
PURPOSE:  
Many people think "I'm too young" or "my family will sort it out". This
page gently shows them, through their own answers, which risks apply to
them, then hands them to Wong Wai Sing on WhatsApp with their answers
already written. It is the site's main lead magnet, playing the role of
Shep Hyken's free research report. Build both languages with ONE shared
quiz engine.  
  
SEO:  
- EN \<title\>: Do I Need a Will in Malaysia? 2-Minute Check \| Wong Wai
Sing  
- ZH \<title\>: 我需要遗嘱吗？2分钟自我评估 \| 黄伟成  
- EN description: Married, have children or own property? Take a free
2-minute check to see what happens to your family without a Will in
Malaysia.  
- ZH description:
已婚、有孩子或有房产？花2分钟免费测一测，看看在马来西亚没有遗嘱时，家人会面对什么。  
  
SECTIONS:  
  
1. HERO  
- Breadcrumb: Home / Do I Need a Will? · 首页 / 我需要遗嘱吗？  
- H1: "Do You Need a Will? Find Out in 2 Minutes." /
"你需要遗嘱吗？2分钟就知道。"  
- Lead: Answer 7 quick questions. You'll see which risks apply to your
family and what a simple plan would fix. No sign-up needed.  
- .btn-primary "Start the Check" / "开始评估" scrolls to the quiz.  
  
2. LIFE SITUATIONS (six cards, rewritten from Rockwills' "Do you need a
Will?" section)  
- H2: "Six Moments That Make a Will Essential" /
"六个需要遗嘱的人生时刻"  
- I am married - your spouse does not automatically inherit everything
unless your Will says so.  
- I have children - you need to name a guardian in case something
happens to both parents.  
- I own property - property and investments should be clearly assigned
so there is no doubt about who receives what.  
- I want my say - without a Will, the law decides the distribution, with
no regard to your wishes.  
- I am divorced - you may want to remove your ex-spouse as a beneficiary
while making sure your children are cared for.  
- I want to give to charity - a Will lets your support for causes you
care about continue.  
  
3. THE 2-MINUTE SELF-CHECK (initSelfCheck)  
One question per screen, progress bar ("Question 3 of 7" /
"第3题，共7题"), Back and Next buttons, large tap-friendly answers.  
Q1 Do you currently have a valid Will? \[Yes, updated in the last 5
years / Yes, but it's older or my life has changed since / No / Not
sure\]  
Q2 Are you married? \[Yes / No / Divorced or separated\]  
Q3 Do you have children under 18? \[Yes / No\]  
Q4 Do you own property or a business? \[Property / Business / Both /
Neither\]  
Q5 Do you have life insurance? \[Yes, with a nomination / Yes, not sure
about the nomination / No\]  
Q6 Do you have assets outside Malaysia? \[Yes / No\]  
Q7 Is anyone depending on you financially (parents, a family member with
special needs)? \[Yes / No\]  
  
All question, answer and result text lives in I18N.en.quiz and
I18N.zh.quiz. The logic below is written once and is
language-independent (answers are stored by key, e.g. "q1:none").  
  
Result logic (a commented RULES object, easy to edit):  
- Each answer can add a risk flag:  
No Will / Not sure -\> "no-will"; old Will -\> "outdated-will"  
Children under 18 -\> "guardian"  
Married -\> "spouse"; Divorced -\> "ex-spouse"  
Property or business -\> "assets"; business -\> also "succession"  
Life insurance -\> "insurance-trust"  
Overseas assets -\> "foreign-will"  
Dependants -\> "dependants"  
- Result screen:  
Headline by number of flags: 0-1 "You're in a good position. A quick
review is still worth it." / 2-3 "A few gaps worth closing soon." / 4+
"Your family would face real difficulties without a plan."  
Each flag as a plain-language line with one sentence of explanation and
its service link (guardian -\> will-writing.html; insurance-trust -\>
trusts.html; foreign-will -\> will-writing.html#foreign; succession -\>
trusts.html and services.html#advisory; dependants -\> trusts.html;
no-will / outdated-will / spouse / ex-spouse / assets -\>
will-writing.html).  
A big .btn-whatsapp "Send My Results to Wong Wai Sing" /
"把结果发给黄伟成" opening WhatsApp with a pre-filled message in the
page's language listing all 7 answers in short form
(encodeURIComponent).  
A .btn-secondary "Retake" / "重新评估" that resets everything.  
- Save progress in sessionStorage so a refresh keeps answers; clear it
on Retake. Store nothing else; send nothing anywhere unless the visitor
taps the WhatsApp button.  
- Privacy line under the quiz: "Your answers stay on your device unless
you choose to send them to me on WhatsApp." /
"你的答案只留在你的设备上，除非你选择用 WhatsApp 发给我。"  
- Accessibility: each question is a fieldset with a legend; answers are
radio inputs styled as big buttons; focus moves to the new question
heading on Next/Back; the result region uses aria-live="polite".  
  
4. IF THERE'S NO WILL (for people who scroll past the quiz)  
- H2: "If There's No Will" / "如果没有遗嘱"  
- Vertical timeline: family applies to court for Letters of
Administration -\> administrators and sureties may be required -\>
assets divided by the Distribution Act 1958 formula (non-Muslims) -\>
the process is typically longer than probate with a Will.  
- One line: "This is general information. Every family's situation is
different."  
  
5. CTA BAND  
- H2: "Prefer to Just Talk?" / "想直接聊聊？"; buttons Call / WhatsApp;
small line "Free consultation · Walk-ins welcome daily 10am–5pm".  
  
ACCEPTANCE CHECKLIST:  
- Quiz fully usable with keyboard only and at 320px width, in both
languages.  
- Refreshing mid-quiz keeps answers; Retake clears them.  
- The WhatsApp message contains all 7 answers and reads naturally in
each language.  
- No quiz text is hard-coded inside functions; RULES and I18N are
commented so a non-programmer can change a sentence or a link.

## PAGE PROMPT 7：talks.html + cn/talks.html（讲座）

对应 Shep 的 Speaking
页。已确认你爸会办讲座；讲座是否收费还没确认，所以页面上不写"免费"。

PAGE: talks.html + cn/talks.html (Estate Planning Talks)  
  
PURPOSE:  
The direct equivalent of Shep Hyken's "Speaking" section. Companies,
associations, temples, churches, clan associations, school PTAs,
insurance agencies and community groups in Perak can invite Wong Wai
Sing to give an estate planning talk. One talk reaches dozens of
families at once, so this page exists to get organisers to send an
enquiry. Layout and card styles mirror Shep's keynote topics. Build both
languages.  
  
SEO:  
- EN \<title\>: Will & Trust Talks for Organisations in Perak \| Wong
Wai Sing  
- ZH \<title\>: 遗嘱与信托讲座 \| 霹雳州机构邀请 \| 黄伟成  
- EN description: Invite Wong Wai Sing to give an estate planning talk
for your company, association or community group in Ipoh and Perak.  
- ZH description:
邀请黄伟成为你的公司、社团或团体主讲遗嘱与信托讲座，服务怡保及霹雳州各地。  
  
SECTIONS:  
  
1. HERO  
- Breadcrumb: Home / Talks · 首页 / 讲座  
- Eyebrow: "For Organisers" / "给主办单位"  
- H1: "Estate Planning Talks Your Audience Will Actually Act On" /
"让听众真正行动起来的遗产规划讲座"  
- Subheading: practical, plain-language sessions on Wills, Trusts and
protecting your family, tailored to your audience.  
- Credentials line: "10 Years in Estate Planning \| 1,000+ Families
Served \| English, Mandarin, Cantonese, Malay" / "10年遗产规划经验 \|
服务超过1,000个家庭 \| 英语、华语、广东话、马来语"  
- Buttons: .btn-primary "Invite Wong Wai Sing to Speak" /
"邀请黄伟成主讲" (scrolls to \#invite); .btn-whatsapp "Ask on
WhatsApp".  
- Right: img-slot "talks-hero-stage" (4:3), him presenting.  
  
2. PAST AUDIENCES STRIP  
- "Past audiences include" / "曾合作的单位" + img-slot
"talks-audience-logos" (8:1). Class .is-hidden until real logos with
permission exist.  
  
3. TALK TOPICS (keynote-style cards: tag, title, takeaways)  
a) "Families \| Young Parents" - Protecting Your Children If the
Unexpected Happens / 万一发生意外，如何保护孩子 - why naming a guardian
matters; what happens to assets left to minors; how an insurance trust
pays for school and medical needs; a 10-minute checklist for every
parent.  
b) "Everyone \| Basics" - Wills Made Simple: What Every Malaysian Should
Know / 遗嘱入门：每个大马人都该知道的事 - what makes a Will valid; what
happens without one (Distribution Act 1958); choosing an Executor; myths
that stop people writing a Will.  
c) "Business Owners \| Partners" - Your Business After You: Succession
Without Disputes / 你离开之后，事业如何不起纷争地传承 - Buy-Sell Trust
between partners; OPC Trust for one-person companies; keeping the
business running; protecting family income.  
d) "Adult Children \| Caregivers" - Caring for Ageing Parents /
照顾年迈父母的规划 - Elder Care Trust; what happens if a parent loses
mental capacity; Self Care Trust for your own future; talking about
estate planning with your parents.  
- Paragraph under the grid: every talk is adapted to your audience,
language and time slot, from a 30-minute lunch talk to a 90-minute
workshop with Q&A.  
  
4. FORMATS (three small cards)  
- Lunch talk / 午间讲座: 30-45 minutes, at your office or venue.  
- Workshop / 工作坊: 60-90 minutes with Q&A and a planning worksheet.  
- At our centre / 在服务中心: small groups at the Ipoh centre, AEON Big
Falim.  
- Small line: "Talks are educational. Any follow-up consultation is
optional and private." \<!-- TODO: confirm whether talks are free; if
yes, add "No cost to organisers" --\>  
  
5. FOR ORGANISERS (Shep's "For Meeting Planners")  
- What Wong Wai Sing needs: a venue, a projector or screen, the expected
audience size and language, a preferred date.  
- What he brings: slides, handouts, Q&A.  
  
6. ORGANISER TESTIMONIALS  
- Reuse the carousel component with 2 slides, class .is-hidden, with the
enable-later comment.  
  
7. PHOTO STRIP  
- Four 4:3 img-slots: "talks-strip-1" to "talks-strip-4".  
  
8. TALK ENQUIRY FORM (id="invite")  
- Fields: organisation name, contact person, phone/WhatsApp, audience
type (company staff, association members, religious group, school
parents, insurance agency, other), estimated audience size (number),
preferred language (English, Mandarin, Cantonese, Malay), preferred date
(date input), format (lunch talk, workshop, at our centre), message,
PDPA checkbox.  
- Handled by initForms; WhatsApp message starts "Talk enquiry:" /
"讲座询问：".  
  
ACCEPTANCE CHECKLIST:  
- No video player, no modal, no claim that talks are free.  
- Form errors appear inline and are read by screen readers, in both
languages.  
- Hidden sections stay hidden and can be switched on by removing one
class.  
- New image slots listed in IMAGE_MANIFEST.md.

## PAGE PROMPT 8：resources.html + cn/resources.html（FAQ 与指南）

主要作用是
SEO。咨询相关的问题现在都有确定答案了，只剩两题需要你爸确认措辞。

PAGE: resources.html + cn/resources.html (FAQ + Guides)  
  
PURPOSE:  
Answer the questions people actually type into Google, build trust
through useful information, and give Google rich content to index. Plays
the role of Shep Hyken's "Articles & Podcast" section. Two anchored
parts: \#faq and \#guides. Build both languages.  
  
SEO:  
- EN \<title\>: Will & Trust FAQ Malaysia \| Wong Wai Sing, Ipoh  
- ZH \<title\>: 遗嘱与信托常见问题 \| 黄伟成 怡保  
- EN description: Clear answers about Wills, Executors, Trusts and
estate planning in Malaysia, from Ipoh estate planner Wong Wai Sing.  
- ZH description:
关于马来西亚遗嘱、遗嘱执行人、信托与遗产规划的清楚解答，由怡保遗产规划师黄伟成整理。  
- FAQPage JSON-LD in each page's own language, containing every FAQ
whose answer is final (exclude answers marked TODO), text matching the
visible answer exactly.  
  
SECTIONS:  
  
1. HERO  
- Breadcrumb: Home / Resources · 首页 / 资源  
- H1: "Answers About Wills, Trusts and Estate Planning" /
"关于遗嘱、信托与遗产规划的解答"  
- Search input "Search questions..." / "搜索问题……" (initFaqSearch:
case-insensitive match on question and answer; for Chinese, plain
substring match). Empty state: "No matching questions. Ask me on
WhatsApp" with a WhatsApp link.  
  
2. \#faq (accordion, grouped under H2s). Plain language, 2-5 sentences
each, based on Rockwills' FAQ and service pages.  
  
Wills / 遗嘱  
- Why do I need a Will? - So your assets go to the people you choose.
Without one (dying "intestate"), the law decides how they are divided.  
- What makes a Will valid in Malaysia? - You are 18 or older, of sound
mind and acting voluntarily; you sign in front of two witnesses, who
sign in front of you; a beneficiary or spouse should not witness it.  
- What happens if I die without a Will? - For non-Muslims, assets are
divided under the Distribution Act 1958 in fixed shares depending on
whether you leave a spouse, children and/or parents. Getting Letters of
Administration usually takes considerably longer than getting probate
with a Will.  
- How is a Rockwills Will different from a DIY Will? - Access to
in-house lawyers plus accounting, finance and tax specialists; Will
Custody; licensed trust services; comprehensive estate planning
including offshore matters.  
- When should I update my Will? - After marriage, divorce, a new child,
buying property, starting a business or moving overseas; a review every
few years is good practice.  
- I'm Muslim. Can I still plan my estate? - Yes. Islamic estate planning
follows Faraid and allows a Wasiat of up to one-third for non-heirs,
plus tools such as Hibah. Rockwills offers Islamic estate planning.
\<!-- TODO: Wong Wai Sing to confirm wording --\>  
  
Executors / 遗嘱执行人  
- What is an Executor? - The person or company who carries out your
Will: finding beneficiaries, tracing and collecting assets, paying
debts, applying for probate, distributing assets and working with the
guardian of your children.  
- Should I tell the person I want as Executor? - Yes, get their consent
first, since they can refuse the role. Choose someone younger than
you.  
- Can a company be my Executor? - Yes. Rockwills Trustee Berhad can act
as Executor and Trustee, offering permanence, impartiality and legal
resources. Link to services.html#estate-admin.  
  
Trusts / 信托  
- What is the difference between a Will and a Trust? - 2-sentence
summary + link to trusts.html.  
- What is an Insurance Trust? - Plain explanation + benefits summary +
link to trusts.html.  
- Doesn't an insurance nomination already do this? - A nomination limits
who you can name and how the money is paid; an Insurance Trust lets you
set purposes, staged payments and any beneficiary. \<!-- TODO: Wong Wai
Sing to confirm wording --\>  
- Who manages the Trust? - Rockwills Trustee Berhad, a trust company
registered under the Trust Companies Act 1949.  
  
Working with Wong Wai Sing / 关于咨询  
- Is the first consultation free? - Yes. The first consultation is free
and there is no obligation.  
- Do I need an appointment? - Appointments are recommended so he can set
aside time for you, but walk-ins are welcome at the AEON Big Falim
centre every day, 10am-5pm.  
- Can you come to my home or office? - Yes, home and office visits are
available.  
- Which languages do you consult in? - English, Mandarin, Cantonese and
Malay.  
- Where is my Will kept? - In the Rockwills custody vault. Link to
services.html#custody.  
- How do I contact you? - Call or WhatsApp +60 17-573 6665, or visit the
centre.  
Answers marked TODO show a small muted "Being updated" label and stay
out of the JSON-LD until confirmed.  
  
3. \#guides  
- H2: "Guides" / "指南"  
- A grid of guide cards built from a GUIDES array in main.js (bilingual
fields: title_en, title_zh, summary_en, summary_zh, category, url).
Adding a guide = adding one object.  
- Seed 6 planned guides; each card shows a "Coming soon" / "即将推出"
tag and has no link yet. Do not write the articles.  
1. What Happens If You Pass Away Without a Will in Malaysia? (Wills)  
2. Will vs Trust in Malaysia: What's the Difference? (Trusts)  
3. What Does an Executor Actually Do? (Executors)  
4. Insurance Trust vs Nomination: Which Protects Your Children Better?
(Trusts)  
5. Estate Planning for Business Owners in Perak (Business)  
6. Talking to Your Parents About Their Will (Family)  
- Category filter pills reuse initFilter.  
- "More reading from Rockwills" row with 3 external links (new tab):
https://rockwills.com/what-happens-if-you-pass-away-without-a-will-in-malaysia/
;
https://rockwills.com/will-vs-trust-in-malaysia-what-is-the-difference/
;
https://rockwills.com/what-are-the-primary-duties-of-a-will-executor/  
  
4. ASK A QUESTION BAND  
- H2: "Didn't Find Your Answer?" / "找不到答案？" + short form (name,
question, WhatsApp number, PDPA checkbox) -\> WhatsApp, message starts
"Question from website:" / "网站提问：".  
  
ACCEPTANCE CHECKLIST:  
- FAQ search works in both languages and shows the empty state.  
- JSON-LD validates in Google's Rich Results Test and excludes TODO
answers.  
- Accordions: one open per group on mobile, several allowed on
desktop.  
- Adding a guide only requires one new object in GUIDES.

## PAGE PROMPT 9：contact + privacy + 404（中英各一套）

联系页是所有按钮的终点。这一版拿掉了电邮、视频咨询和晚上时段，加上
walk-in 和每天营业的资讯，表单只走 WhatsApp。

PAGES: contact.html, privacy.html, 404.html + their cn/ versions  
  
=== contact.html + cn/contact.html ===  
  
PURPOSE:  
Every CTA on the site ends here. A visitor must be able to call,
WhatsApp or plan a visit within 5 seconds, without scrolling on mobile.
Follow Shep Hyken's simple "form beside contact details" pattern, then
add the map and visit details a local audience needs.  
  
SEO:  
- EN \<title\>: Contact Wong Wai Sing \| Rockwills Estate Planner,
Ipoh  
- ZH \<title\>: 联系黄伟成 \| 怡保 Rockwills 遗产规划师  
- EN description: Free will and trust consultation in Ipoh. Call,
WhatsApp or walk in daily 10am–5pm at AEON Big Falim (2nd Floor).  
- ZH description:
怡保免费遗嘱与信托咨询。欢迎致电、WhatsApp，或每天上午10时至下午5时到
AEON Big Falim 二楼找我们。  
- LegalService JSON-LD (same block as the home page, in the page's
language).  
  
SECTIONS:  
  
1. HERO + QUICK ACTIONS (above the fold on mobile)  
- Breadcrumb: Home / Contact · 首页 / 联系  
- H1: "Let's Talk About Your Family's Plan" / "聊聊你的家庭规划"  
- Lead: "The first consultation is free. No pressure, no jargon." /
"第一次咨询免费，不推销、不讲术语。"  
- Three large action tiles (stacked on mobile), each fully clickable:  
Call / 致电 - +60 17-573 6665 (tel:+60175736665)  
WhatsApp - "Replies during opening hours" / "营业时间内回复"
(https://wa.me/60175736665)  
Visit / 到访 - "AEON Big Falim (2nd Floor), Ipoh · Daily 10am–5pm ·
Walk-ins welcome" (Google Maps link)  
  
2. CONSULTATION FORM (left on desktop) + DETAILS CARD (right)  
Form fields, all with visible labels:  
- Full name (required)  
- Phone / WhatsApp (required; Malaysian formats; normalise for the
message)  
- Area: Ipoh, Menglembu, Bercham, Tambun, Batu Gajah, Kampar, Taiping,
Teluk Intan, Other Perak, Outside Perak  
- Preferred language: English, Mandarin, Cantonese, Malay  
- I'm interested in (checkboxes, each with a slug value): Will Writing
(will), Foreign Will (foreign-will), Trust Services (trust), Will
Custody (custody), Executor / Estate Administration (executor), Business
Succession (advisory), Estate Planning Talk (talk), Not sure yet
(not-sure)  
- Where would you like to meet? (radio): At the Ipoh centre / My home /
My office  
- Preferred day (radio): Weekday / Weekend  
- Preferred time (radio): Morning (10am–1pm) / Afternoon (1pm–5pm)  
- Message (optional, 500 characters max with a live counter)  
- PDPA consent (required): "I agree that Wong Wai Sing may use my
details to contact me about this enquiry, as described in the Privacy
Notice." (link to privacy.html / cn/privacy.html)  
- Honeypot field hidden from humans.  
- Submit: .btn-whatsapp "Send via WhatsApp" / "通过 WhatsApp 发送". On
valid submit, build a tidy multi-line message ("New consultation
request" / "新的咨询预约", then one field per line, skipping empty
optional fields) and open WhatsApp as specified in the master prompt
(window.open inside the handler, location.href fallback). Then replace
the form with a success panel: "Thank you, {first name}. WhatsApp should
now be open with your details. If it didn't open, call +60 17-573 6665."
plus a "Back to home" link.  
- Read ?service=\<slug\> with URLSearchParams to pre-tick the matching
checkbox. Valid slugs: will, foreign-will, trust, custody, executor,
advisory, talk, not-sure.  
  
Details card (sticky on desktop):  
- img-slot "contact-portrait" (1:1, small round)  
- WWS wordmark, Wong Wai Sing / 黄伟成, Senior Estate Planner, Rockwills
Ipoh Will & Trust Services  
- Full address, opening hours, phone, WhatsApp, each with an icon. Copy
buttons for phone and address with a "Copied" / "已复制" toast
(aria-live).  
- Languages, and "Appointments recommended · Walk-ins welcome · Home and
office visits available".  
- The .slogan component, small.  
- No email address.  
  
3. MAP  
- Google Maps \<iframe\> embed for the full address (loading="lazy",
title, referrerpolicy="no-referrer-when-downgrade"), 400px tall desktop
/ 300px mobile.  
- "How to find us" / "怎么找到我们": "2nd Floor, AEON Big Falim, Ipoh."
\<!-- TODO: add exact location inside the mall and parking tips --\>  
- img-slot "contact-office-entrance" (16:9) so visitors recognise the
shopfront.  
  
4. WHAT HAPPENS NEXT (3 small steps)  
- 1 I reply to confirm a time. 2 We meet at the centre, your home or
your office. 3 You decide, with no obligation.  
  
=== privacy.html + cn/privacy.html ===  
A short, plain-language privacy notice in the spirit of Malaysia's
Personal Data Protection Act 2010, with H2 sections:  
Who we are (Wong Wai Sing, Rockwills Ipoh Will & Trust Services,
licensed Rockwills Senior Estate Planner); What we collect (what you
type into forms and send by WhatsApp; the self-check keeps answers only
in your browser session); Why (to reply to enquiries and provide estate
planning services); Who we share with (Rockwills Corporation Sdn Bhd and
Rockwills Trustee Berhad, only when you go ahead with a service; never
sold); How long we keep it; Your rights (access, correction, withdrawing
consent) and how to exercise them (call, WhatsApp or visit the centre;
no email); link to Rockwills' PDPA policy
https://rockwills.com/pdpa-policy/; "Last updated" date.  
Add \<!-- TODO: confirm with Rockwills HQ whether their standard PDPA
notice must be used instead --\>.  
  
=== 404.html + cn/404.html ===  
H1 "This page has moved or doesn't exist." / "这个页面已移动或不存在。",
the .slogan component, and three buttons: Home, Services, Contact.
Shared header and footer. (Netlify serves the root 404.html
automatically; the cn/ version is linked from it via the language
switcher.)  
  
ACCEPTANCE CHECKLIST:  
- At 375px the three quick-action tiles are visible without scrolling,
in both languages.  
- Invalid submit shows inline errors and moves focus to the first
invalid field.  
- contact.html?service=trust pre-ticks Trust Services; every slug
works.  
- The WhatsApp message has one field per line and never contains
"undefined".  
- No email address, no video-call or evening option anywhere.  
- The map iframe has a title and loads lazily.  
- privacy.html is linked from every form and from the footer.

## 收尾阶段：全站检查、图片替换、上线前替换

九个分部 prompt 都执行完之后（中英共 22 个 HTML
文件），按顺序使用下面三个 prompt。

**A. 全站一致性检查（全部页面做完后立刻用）**

TASK: Full-site consistency and quality review (both languages).  
  
All pages are built. Before adding images, review the whole site as a
strict senior front-end reviewer and fix what you find. Check and report
on each item:  
  
1. Header and footer markup are identical across all pages of the same
language (except aria-current), and the EN and ZH versions have the same
structure. List and fix differences.  
2. Every English page has a matching cn/ page with the same file name,
the language switcher points to the matching page, and hreflang tags
(en, zh-Hans-MY, x-default) are correct on all 22 pages.  
3. Every internal link and anchor works in both languages:
services.html#custody, \#estate-admin, \#advisory, \#other;
will-writing.html#foreign; resources.html#faq, \#guides;
talks.html#invite.  
4. The ?service= slugs are exactly: will, foreign-will, trust, custody,
executor, advisory, talk, not-sure. Every link to contact.html and the
logic in initForms use only these.  
5. Every WhatsApp link opens https://wa.me/60175736665 with a correct,
encoded message in the page's language; every tel: link is
tel:+60175736665.  
6. FIXED BUSINESS DATA check: search all files and report any mismatch
with the master prompt (name spelling, title, centre name, address,
hours, 10 years, 1,000+, languages). Report any all-caps "WONG WAI SING"
in body text.  
7. Content integrity: report any visible testimonial, client name, award
not in the awards array, media logo, star rating, invented personal
story, RM amount, email address, social media link, video consultation,
evening hours or Legacy Video mention. Report any Rockwills Group number
not labelled as group data. Confirm all .is-hidden sections are still
hidden.  
8. No user-facing text is hard-coded inside a JavaScript function; it
all comes from I18N.  
9. The only remaining placeholders are {{DOMAIN}}, {{STORY_EN}} and
{{STORY_ZH}}. List every file and line where each appears.  
10. SEO: unique title and description per page and language, within
length limits, using the short address; one h1 per page; sitemap.xml
lists all pages in both languages; JSON-LD validates.  
11. Accessibility: keyboard-only walkthrough of each page type; colour
contrast of every text/background pair against WCAG AA; Chinese pages
use the Chinese font stack and line-height.  
12. Mobile: test every page at 320, 375, 768 and 1280px in both
languages; report horizontal scroll, overlaps, or body text below
16px.  
  
Output a table: item \| status (pass / fixed / needs my input) \| what
changed. Then give only the changed files or code blocks, each with its
path and exactly where it goes.

**B. 图片替换（你把图片一次性交给 AI 时用）**

TASK: Replace image placeholders with real images.  
  
I am uploading the real photos now. IMAGE_MANIFEST.md is the single
source of truth. Each slot is shared by the English and Chinese pages.  
  
1. Look at every uploaded image and match it to the most suitable slot
by content and aspect ratio. Show the proposed matching as a table: slot
\| uploaded file \| why it fits \| crop needed (yes/no). Wait for my
confirmation before writing any code.  
2. Flag images that should NOT be used: watermarked stock photos, low
resolution (under 1200px wide for hero or large slots, under 600px for
cards), identifiable clients without stated permission, or documents
showing personal data.  
3. After I confirm, for each slot, in BOTH languages:  
- Rename the file to the manifest name in assets/img/ and convert to
WebP (JPG fallback only for the hero, via \<picture\>).  
- Replace the .img-slot div with \<img src="..." alt="..." width="..."
height="..." loading="lazy" decoding="async"\>; Chinese pages use
../assets/img/. The hero uses loading="eager" and
fetchpriority="high".  
- Alt text from the manifest's alt EN / alt ZH columns, refined to
describe the actual photo. Decorative images get alt="".  
- object-fit: cover, with object-position chosen so faces are never
cropped.  
4. Cut-out portrait slots (home-hero-portrait, about-hero-portrait): if
the uploaded portrait has a background, tell me; do not remove it
automatically unless I ask.  
5. Set og:image on every page to the most suitable real image (1200x630
crop), still using {{DOMAIN}}.  
6. Slots without a matching photo stay as placeholders; list them at the
end.  
7. Add a Status column (done / still missing) to IMAGE_MANIFEST.md.

**C. 上线前替换（拿到域名和故事之后用）**

TASK: Final replacements before going live.  
  
1. Replace {{DOMAIN}} everywhere with: \[paste domain, e.g.
https://www.wws-rockwills.com, no trailing slash\]. Check canonical,
hreflang, og:url, og:image, sitemap.xml and JSON-LD on all pages.  
2. Replace {{STORY_EN}} on about.html and {{STORY_ZH}} on cn/about.html
with the texts below. Keep the meaning; fix only grammar and
punctuation; do not add details. Remove the dashed placeholder style and
the TODO comment, and choose one real sentence from each story for the
pull-quote.  
STORY_EN: \[paste\]  
STORY_ZH: \[paste\]  
3. Update the awards array in main.js with these confirmed names and
years: \[paste\]. Show years in the award cards now that they exist.  
4. If I provide real testimonials below (with written permission), add
them to the carousel on index.html and cn/index.html and remove
.is-hidden: \[paste or write "none"\].  
5. Search all files for any remaining "{{", "TODO" and "\[" placeholder
text, and list each one with file and line so I can decide what to do.

**上线前人工检查清单（这几项 AI 替你做不了）**

- [ ] 你爸亲口讲的入行故事（中英各一份）已经交给 AI 替换

- [ ] 全站搜不到 {{

- [ ] 奖项的正式名称和年份已经确认

- [ ] 讲座是否免费已经确认，并更新讲座页

- [ ] AEON Big Falim 里的具体位置和停车提示已经补上

- [ ] 你爸已跟 Rockwills 总部确认：可以自建网站、可以使用 logo
  和标语，以及隐私声明的写法

- [ ] 用自己的手机实际点一次：电话、WhatsApp、地图、表单、语言切换

- [ ] 上线到 Netlify，绑定域名，提交到 Google Search
  Console，并建立或认领 Google Business Profile（本地搜索最有效的一步）

## 资料来源

- [Rockwills 官网首页](https://rockwills.com/)

- [About Rockwills](https://rockwills.com/about-rockwills/)

- [Malaysian Will
  Writing](https://rockwills.com/our-service/malaysian-will-writing/)

- [Trust Services](https://rockwills.com/our-service/trust-services/)

- [Will Custody](https://rockwills.com/our-service/will-custody/)

- [Estate Administration
  Services](https://rockwills.com/our-service/estate-administration-services/)

- [Rockwills FAQ](https://rockwills.com/faq/)

- [The Edge Malaysia：Rockwills "Will You or Will You Not"
  调查](https://theedgemalaysia.com/article/estate-planning-more-malaysians-aware-importance-wills-and-trusts-says-rockwills)

- [Shep Hyken 官网](https://hyken.com)
