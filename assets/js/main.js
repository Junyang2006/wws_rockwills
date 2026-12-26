/* ==========================================================================
   WWS · Wong Wai Sing — shared JavaScript (all pages, both languages)

   Placeholders still to replace before going live (search the whole folder):
     {{DOMAIN}}    live domain, e.g. https://www.example.com (no trailing slash)

   Every function below checks that its elements exist before doing anything,
   so this one file can be loaded on every page.
   ========================================================================== */
(function () {
  "use strict";

  /* ---------- Fixed business data (edit here if anything changes) ---------- */
  var SITE = {
    nameEn: "Wong Wai Sing",
    nameZh: "黄伟成",
    phoneDisplay: "+60 17-573 6665",
    tel: "tel:+60175736665",
    whatsappNumber: "60175736665",
    hoursEn: "Daily, 10:00 am – 5:00 pm",
    hoursZh: "每天 上午10时至下午5时",
    years: 10,
    families: "1,000+",
    awards: [
      // TODO: confirm award years with Wong Wai Sing, then fill in "year".
      { en: "Rockwills CEO Award", zh: "Rockwills CEO Award", year: null },
      { en: "Rockwills 100k Club", zh: "Rockwills 100k Club", year: null },
      { en: "Rockwills Diamond Club", zh: "Rockwills Diamond Club", year: null }
    ]
  };

  /* Rockwills Group facts — always shown as GROUP data, never as personal achievements */
  var GROUP_FACTS = {
    since: 1995,
    wills: "360,000+",
    appointments: "200,000+",
    assets: "RM29 billion+",
    planners: "6,500+"
  };

  /* ---------- All text created by JavaScript, in both languages ---------- */
  var I18N = {
    en: {
      waDefault: "Hi, I found your website and would like to book a free consultation.",
      waTopic: "Hi, I'm interested in {topic} and would like to book a free consultation.",
      required: "Please fill in this field.",
      phone: "Please enter a valid Malaysian phone number, e.g. 012-345 6789.",
      email: "Please enter a valid email address.",
      consent: "Please tick this box so we can contact you.",
      choose: "Please choose at least one option.",
      sep: ": ",
      copied: "Copied",
      chars: "{n} / {max} characters",
      filterStatus: "Showing {n} for “{label}”",
      filterAll: "Showing all {n}",
      faqEmpty: "No matching questions.",
      forms: {
        lead: "Hi, please send me the free Personal Assets Checklist.",
        consult: "New consultation request",
        talk: "Talk enquiry:",
        question: "Question from website:"
      },
      labels: { name: "Name", phone: "Phone", area: "Area", language: "Preferred language", interest: "Interested in", place: "Meeting place", day: "Preferred day", time: "Preferred time", message: "Message", org: "Organisation", audience: "Audience", size: "Audience size", date: "Preferred date", format: "Format", question: "Question" },
      guideCats: { wills: "Wills", trusts: "Trusts", executors: "Executors", business: "Business", family: "Family" },
      guideSoon: "Coming soon",
      guideRead: "Read the guide",

      /* Self-check quiz (do-i-need-a-will.html). Change any sentence here; the logic is further down. */
      quiz: {
        progress: "Question {n} of {total}",
        back: "Back",
        next: "Next",
        finish: "See my result",
        pick: "Please choose an answer.",
        questions: {
          // text = the question, short = label used in the WhatsApp message
          // options: key: [answer shown on screen, short answer for the WhatsApp message]
          q1: { text: "Do you currently have a valid Will?", short: "Will",
                options: { current: ["Yes, updated in the last 5 years", "Yes, updated in the last 5 years"], old: ["Yes, but it's older or my life has changed since", "Yes, but it's older"], none: ["No", "No"], unsure: ["Not sure", "Not sure"] } },
          q2: { text: "Are you married?", short: "Married",
                options: { yes: ["Yes", "Yes"], no: ["No", "No"], divorced: ["Divorced or separated", "Divorced / separated"] } },
          q3: { text: "Do you have children under 18?", short: "Children under 18",
                options: { yes: ["Yes", "Yes"], no: ["No", "No"] } },
          q4: { text: "Do you own property or a business?", short: "Property / business",
                options: { property: ["Property", "Property"], business: ["Business", "Business"], both: ["Both", "Both"], neither: ["Neither", "Neither"] } },
          q5: { text: "Do you have life insurance?", short: "Life insurance",
                options: { nominated: ["Yes, with a nomination", "Yes, with a nomination"], unsure: ["Yes, but I'm not sure about the nomination", "Yes, not sure about the nomination"], no: ["No", "No"] } },
          q6: { text: "Do you have assets outside Malaysia?", short: "Assets outside Malaysia",
                options: { yes: ["Yes", "Yes"], no: ["No", "No"] } },
          q7: { text: "Is anyone depending on you financially (for example parents, or a family member with special needs)?", short: "Someone depends on me",
                options: { yes: ["Yes", "Yes"], no: ["No", "No"] } }
        },
        resultTitle: "Your result",
        headline: {
          low: "You're in a good position. A quick review is still worth it.",
          mid: "A few gaps worth closing soon.",
          high: "Your family would face real difficulties without a plan."
        },
        intro: "Based on your answers, these are worth looking at:",
        nothing: "Nothing urgent stood out. Reviewing your plan every few years keeps it up to date.",
        covered: "Your Will should already cover these. Worth checking it still does:",
        // One entry per risk flag: title, one-sentence explanation, links [page, link text]
        flags: {
          "no-will": { title: "You don't have a valid Will yet", text: "Without a Will, the law decides who receives your assets, and your family must apply to court for Letters of Administration, which usually takes longer than probate.", links: [["will-writing.html", "About Will Writing"]] },
          "outdated-will": { title: "Your Will may be out of date", text: "Marriage, divorce, children or new property can mean an older Will no longer matches your wishes. A review is quick.", links: [["will-writing.html", "About Will Writing"]] },
          "spouse": { title: "Protecting your spouse", text: "Your spouse does not automatically inherit everything. Without a Will, non-Muslim estates are shared in fixed portions under the Distribution Act 1958, for example with your children or parents.", links: [["will-writing.html", "About Will Writing"]] },
          "ex-spouse": { title: "You're divorced or separated", text: "A separated spouse can still inherit if there is no Will, and an older Will may still name a former spouse. Make sure your plan matches your life now.", links: [["will-writing.html", "About Will Writing"]] },
          "guardian": { title: "Naming a guardian for your children", text: "A Will lets you choose who looks after your children if something happens to both parents, and how money left to them is managed.", links: [["will-writing.html", "About Will Writing"]] },
          "assets": { title: "Your property or business", text: "Clearly assigning property and business interests avoids doubt and disputes over who receives what.", links: [["will-writing.html", "About Will Writing"]] },
          "succession": { title: "Who takes over your business", text: "Plan who receives your shares and how your family gets fair value, for example with a Buy-Sell Trust or OPC Trust.", links: [["trusts.html", "About Trusts"], ["services.html#advisory", "Business succession advice"]] },
          "insurance-trust": { title: "Your life insurance payout", text: "An Insurance Trust can release the money for set purposes, such as school fees, and in stages instead of one lump sum.", links: [["trusts.html", "About Insurance Trusts"]] },
          "foreign-will": { title: "Assets outside Malaysia", text: "Overseas assets can need separate legal steps in each country. A Foreign Will helps your family avoid cross-border complications.", links: [["will-writing.html#foreign", "About Foreign Wills"]] },
          "dependants": { title: "People who depend on you", text: "A Trust can keep supporting a parent or a family member with special needs, releasing money for their care over time.", links: [["trusts.html", "About Trusts"]] }
        },
        send: "Send My Results to Wong Wai Sing",
        retake: "Retake",
        waIntro: "Hi, I just did the 2-minute self-check on your website. My answers:",
        waOutro: "Could you advise me on the next step?"
      }
    },
    zh: {
      waDefault: "您好，我在网站上看到您的资料，想预约免费咨询。",
      waTopic: "您好，我想了解{topic}，并预约免费咨询。",
      required: "请填写这一栏。",
      phone: "请输入有效的马来西亚电话号码，例如 012-345 6789。",
      email: "请输入有效的电邮地址。",
      consent: "请勾选同意，我们才能联系您。",
      choose: "请至少选择一项。",
      sep: "：",
      copied: "已复制",
      chars: "{n} / {max} 字",
      filterStatus: "共有 {n} 项适合「{label}」",
      filterAll: "显示全部 {n} 项",
      faqEmpty: "找不到相关问题。",
      forms: {
        lead: "您好，请发送免费的个人资产清单给我。",
        consult: "新的咨询预约",
        talk: "讲座询问：",
        question: "网站提问："
      },
      labels: { name: "姓名", phone: "电话", area: "地区", language: "语言", interest: "想了解", place: "见面地点", day: "日子", time: "时段", message: "留言", org: "机构", audience: "听众", size: "人数", date: "希望日期", format: "形式", question: "问题" },
      guideCats: { wills: "遗嘱", trusts: "信托", executors: "遗嘱执行人", business: "企业", family: "家庭" },
      guideSoon: "即将推出",
      guideRead: "阅读指南",

      /* 自我评估问卷（cn/do-i-need-a-will.html）。要改句子就改这里，逻辑在下面。 */
      quiz: {
        progress: "第{n}题，共{total}题",
        back: "上一题",
        next: "下一题",
        finish: "看结果",
        pick: "请选择一个答案。",
        questions: {
          q1: { text: "你现在有一份有效的遗嘱吗？", short: "遗嘱",
                options: { current: ["有，过去5年内更新过", "有，5年内更新过"], old: ["有，但比较旧，或之后生活有了变化", "有，但比较旧"], none: ["没有", "没有"], unsure: ["不确定", "不确定"] } },
          q2: { text: "你已婚吗？", short: "婚姻",
                options: { yes: ["已婚", "已婚"], no: ["未婚", "未婚"], divorced: ["离婚或分居", "离婚／分居"] } },
          q3: { text: "你有18岁以下的孩子吗？", short: "18岁以下孩子",
                options: { yes: ["有", "有"], no: ["没有", "没有"] } },
          q4: { text: "你有房产或生意吗？", short: "房产／生意",
                options: { property: ["有房产", "房产"], business: ["有生意", "生意"], both: ["两者都有", "两者都有"], neither: ["都没有", "都没有"] } },
          q5: { text: "你有人寿保险吗？", short: "人寿保险",
                options: { nominated: ["有，并已做提名", "有，已提名"], unsure: ["有，但不确定有没有提名", "有，不确定提名"], no: ["没有", "没有"] } },
          q6: { text: "你在马来西亚以外有资产吗？", short: "海外资产",
                options: { yes: ["有", "有"], no: ["没有", "没有"] } },
          q7: { text: "有人在经济上依靠你吗？（例如父母，或有特殊需要的家人）", short: "有人依靠我",
                options: { yes: ["有", "有"], no: ["没有", "没有"] } }
        },
        resultTitle: "你的结果",
        headline: {
          low: "你的情况不错，不过简单检讨一下还是值得的。",
          mid: "有几个缺口，最好尽快补上。",
          high: "如果没有规划，你的家人会面对不小的困难。"
        },
        intro: "根据你的答案，这几点值得留意：",
        nothing: "没有发现紧急的问题。每隔几年检讨一次，规划就能保持最新。",
        covered: "你的遗嘱应该已经涵盖以下几点，值得确认一下：",
        flags: {
          "no-will": { title: "你还没有有效的遗嘱", text: "没有遗嘱，你的资产由法律决定分给谁，家人还要向法庭申请遗产管理书，通常比遗嘱认证花更多时间。", links: [["will-writing.html", "了解缮写遗嘱"]] },
          "outdated-will": { title: "你的遗嘱可能已经过时", text: "结婚、离婚、生孩子或买了新房产之后，旧遗嘱可能已经不符合你现在的意愿。检讨一下很快。", links: [["will-writing.html", "了解缮写遗嘱"]] },
          "spouse": { title: "保障你的配偶", text: "配偶不会自动继承全部资产。没有遗嘱时，非穆斯林的遗产按《1958年遗产分配法令》以固定比例分配，例如要和孩子或父母一起分。", links: [["will-writing.html", "了解缮写遗嘱"]] },
          "ex-spouse": { title: "你已离婚或分居", text: "没有遗嘱的话，分居中的配偶仍然可以继承；旧遗嘱也可能还写着前配偶的名字。请确保规划符合你现在的情况。", links: [["will-writing.html", "了解缮写遗嘱"]] },
          "guardian": { title: "为孩子指定监护人", text: "通过遗嘱，你可以决定万一父母都发生不测时由谁照顾孩子，以及留给他们的钱如何管理。", links: [["will-writing.html", "了解缮写遗嘱"]] },
          "assets": { title: "你的房产或生意", text: "清楚写明房产和生意由谁继承，可以避免疑问和争执。", links: [["will-writing.html", "了解缮写遗嘱"]] },
          "succession": { title: "生意由谁接手", text: "事先安排股份由谁接手，以及家人如何得到合理价值，例如通过股份买卖信托或一人公司信托。", links: [["trusts.html", "了解信托服务"], ["services.html#advisory", "企业传承咨询"]] },
          "insurance-trust": { title: "你的保险赔偿金", text: "保险信托可以把赔偿金用在指定用途，例如学费，也可以分期发放，而不是一次过。", links: [["trusts.html", "了解保险信托"]] },
          "foreign-will": { title: "马来西亚以外的资产", text: "海外资产可能要在每个国家各自办理法律手续。海外遗嘱可以帮家人避免跨国的麻烦。", links: [["will-writing.html#foreign", "了解海外遗嘱"]] },
          "dependants": { title: "依靠你的家人", text: "信托可以继续照顾父母或有特殊需要的家人，按时发放照护所需的钱。", links: [["trusts.html", "了解信托服务"]] }
        },
        send: "把结果发给黄伟成",
        retake: "重新评估",
        waIntro: "您好，我刚在您的网站做了2分钟自我评估。我的答案：",
        waOutro: "想请您建议下一步该怎么做。"
      }
    }
  };

  /* ---------- Self-check quiz: questions and scoring rules (language-independent) ----------
     QUIZ_ORDER: the questions and the answer keys, in the order they are shown.
     QUIZ_RULES: which risk flags each answer adds ("q1:none" = question 1, answer "none").
     COVERED_BY_CURRENT_WILL: flags an up-to-date Will normally handles; when the visitor says
       their Will was updated in the last 5 years, these are listed as "worth checking" and are
       not counted as gaps.
     Headline: 0–1 gaps = low, 2–3 = mid, 4 or more = high. */
  var QUIZ_ORDER = [
    { id: "q1", options: ["current", "old", "none", "unsure"] },
    { id: "q2", options: ["yes", "no", "divorced"] },
    { id: "q3", options: ["yes", "no"] },
    { id: "q4", options: ["property", "business", "both", "neither"] },
    { id: "q5", options: ["nominated", "unsure", "no"] },
    { id: "q6", options: ["yes", "no"] },
    { id: "q7", options: ["yes", "no"] }
  ];
  var QUIZ_RULES = {
    "q1:old": ["outdated-will"],
    "q1:none": ["no-will"],
    "q1:unsure": ["no-will"],
    "q2:yes": ["spouse"],
    "q2:divorced": ["ex-spouse"],
    "q3:yes": ["guardian"],
    "q4:property": ["assets"],
    "q4:business": ["assets", "succession"],
    "q4:both": ["assets", "succession"],
    "q5:nominated": ["insurance-trust"],
    "q5:unsure": ["insurance-trust"],
    "q6:yes": ["foreign-will"],
    "q7:yes": ["dependants"]
  };
  var COVERED_BY_CURRENT_WILL = ["spouse", "ex-spouse", "guardian", "assets"];

  /* ---------- Guides (resources.html#guides). Add a guide = add one object. ----------
     category: wills | trusts | executors | business | family   (must match a filter button)
     url: leave "" until the article exists; the card then shows "Coming soon". */
  var GUIDES = [
    { category: "wills", url: "",
      title_en: "What Happens If You Pass Away Without a Will in Malaysia?", title_zh: "在马来西亚没有遗嘱就离世，会发生什么？",
      summary_en: "Who inherits under the Distribution Act 1958, and what your family has to go through.", summary_zh: "《1958年遗产分配法令》下由谁继承，以及家人要经历哪些手续。" },
    { category: "trusts", url: "",
      title_en: "Will vs Trust in Malaysia: What's the Difference?", title_zh: "遗嘱和信托有什么不同？",
      summary_en: "When a Will is enough, and when a Trust protects your family better.", summary_zh: "什么时候遗嘱就够，什么时候信托更能保障家人。" },
    { category: "executors", url: "",
      title_en: "What Does an Executor Actually Do?", title_zh: "遗嘱执行人到底要做什么？",
      summary_en: "The duties, the paperwork and how to choose the right person or company.", summary_zh: "执行人的职责、要办的文件，以及如何选对人或机构。" },
    { category: "trusts", url: "",
      title_en: "Insurance Trust vs Nomination: Which Protects Your Children Better?", title_zh: "保险信托与保险提名：哪一个更能保障孩子？",
      summary_en: "How each one pays out, and why the difference matters for young children.", summary_zh: "两者怎样发放赔偿金，以及这对年幼孩子为什么重要。" },
    { category: "business", url: "",
      title_en: "Estate Planning for Business Owners in Perak", title_zh: "霹雳州企业主的遗产规划",
      summary_en: "Keeping the business running and your family protected when you are gone.", summary_zh: "你不在之后，如何让生意继续运作，同时保障家人。" },
    { category: "family", url: "",
      title_en: "Talking to Your Parents About Their Will", title_zh: "如何和父母谈遗嘱",
      summary_en: "A gentle way to start the conversation, and what to ask.", summary_zh: "用温和的方式开口，以及要问哪些问题。" }
  ];

  var LANG = (document.documentElement.lang || "en").toLowerCase().indexOf("zh") === 0 ? "zh" : "en";
  var TXT = I18N[LANG];
  var REDUCED = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function fill(str, data) { return str.replace(/\{(\w+)\}/g, function (_, k) { return data[k] != null ? data[k] : ""; }); }
  function waUrl(text) { return "https://wa.me/" + SITE.whatsappNumber + "?text=" + encodeURIComponent(text); }

  /* ---------- 1. Header: sticky background, dropdowns, mobile menu ---------- */
  function initHomeLines() {
    var lines = $$(".home-line");
    if (!lines.length) return;
    var index = 0;
    function next() {
      try {
        index = (Number(sessionStorage.getItem("wws.home.next")) || 0) % lines.length;
        sessionStorage.setItem("wws.home.next", String((index + 1) % lines.length));
      } catch (_) { /* Use the in-memory index when storage is unavailable. */ }
      lines.forEach(function (line, i) { line.setAttribute("aria-hidden", String(i !== index)); });
      index = (index + 1) % lines.length;
    }
    next();
    window.addEventListener("pageshow", function (event) { if (event.persisted) next(); });
    $$('a[href="#page-top"]').forEach(function (link) { link.addEventListener("click", next); });
  }

  function initNav() {
    var header = $("[data-header]");
    if (!header) return;

    // Solid header once the page is scrolled
    var brand = header.querySelector(".brand");
    function onScroll() {
      var down = window.scrollY > 0;
      header.classList.toggle("is-scrolled", down);
      if (brand && document.body.dataset.page === "index") {
        var label = down ? brand.dataset.back : brand.dataset.brand;
        if (brand.getAttribute("aria-label") !== label) brand.setAttribute("aria-label", label);
      }
    }
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    // Desktop dropdowns (click / keyboard; hover is handled in CSS)
    $$(".main-nav__toggle").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var item = btn.closest(".has-dropdown");
        var open = !item.classList.contains("is-open");
        closeDropdowns();
        item.classList.toggle("is-open", open);
        btn.setAttribute("aria-expanded", String(open));
      });
    });
    function closeDropdowns() {
      $$(".has-dropdown.is-open").forEach(function (item) {
        item.classList.remove("is-open");
        $(".main-nav__toggle", item).setAttribute("aria-expanded", "false");
      });
    }
    document.addEventListener("click", function (e) { if (!e.target.closest(".has-dropdown")) closeDropdowns(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeDropdowns(); });

    // Mobile slide-in menu with focus trap
    var toggle = $(".nav-toggle");
    var panelWrap = $("#mobile-nav");
    if (!toggle || !panelWrap) return;
    var panel = $(".m-nav__panel", panelWrap);

    function focusables() { return $$("a[href], button:not([disabled])", panel).filter(function (el) { return el.offsetParent !== null && window.getComputedStyle(el).visibility === "visible"; }); }
    function openMenu() {
      var home = $(".m-nav__home", panel);
      home.textContent = document.body.dataset.page === "index" && !header.classList.contains("is-scrolled") ? "WWS" : brand.dataset.back;
      panelWrap.hidden = false;
      panel.scrollTop = 0;
      document.body.classList.add("nav-open");
      toggle.setAttribute("aria-expanded", "true");
      toggle.setAttribute("aria-label", toggle.dataset.labelClose);
      var f = focusables(); if (f.length) f[0].focus();
    }
    function closeMenu(restoreFocus) {
      panelWrap.hidden = true;
      document.body.classList.remove("nav-open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", toggle.dataset.labelOpen);
      if (restoreFocus !== false) toggle.focus();
    }
    toggle.addEventListener("click", openMenu);
    $(".m-nav__close", panel).addEventListener("click", closeMenu);
    panelWrap.addEventListener("click", function (e) { if (e.target === panelWrap) closeMenu(); });
    panelWrap.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { closeMenu(); return; }
      if (e.key !== "Tab") return;
      var f = focusables(), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    // Close the menu when an in-page link is chosen
    $$("a[href]", panel).forEach(function (a) { a.addEventListener("click", function () { if (!panelWrap.hidden) closeMenu(false); }); });
    window.addEventListener("resize", function () { if (window.innerWidth >= 1240 && !panelWrap.hidden) closeMenu(false); });
    // Accordion groups inside the mobile menu
    $$(".m-nav__toggle", panel).forEach(function (btn) {
      btn.addEventListener("click", function () {
        var sub = document.getElementById(btn.getAttribute("aria-controls"));
        var open = btn.getAttribute("aria-expanded") !== "true";
        btn.setAttribute("aria-expanded", String(open));
        sub.hidden = !open;
      });
    });
  }

  /* ---------- 1b. Language menu (EN / 中文 drop-down) ---------- */
  function initLangMenu() {
    $$("[data-lang-menu]").forEach(function (menu) {
      var btn = $(".lang-menu__btn", menu), links = $$("a", menu);
      function set(open, focusBtn) {
        menu.classList.toggle("is-open", open);
        btn.setAttribute("aria-expanded", String(open));
        if (!open && focusBtn) btn.focus();
      }
      btn.addEventListener("click", function (e) {
        e.stopPropagation();
        var open = !menu.classList.contains("is-open");
        set(open);
        if (open && e.detail === 0) links[0].focus(); // opened with the keyboard: move into the list
      });
      menu.addEventListener("keydown", function (e) {
        var i = links.indexOf(document.activeElement);
        if (e.key === "Escape" && menu.classList.contains("is-open")) { e.stopPropagation(); set(false, true); }
        else if (e.key === "ArrowDown") { e.preventDefault(); if (!menu.classList.contains("is-open")) set(true); links[(i + 1) % links.length].focus(); }
        else if (e.key === "ArrowUp") { e.preventDefault(); if (!menu.classList.contains("is-open")) set(true); links[(i - 1 + links.length) % links.length].focus(); }
      });
      menu.addEventListener("focusout", function (e) { if (!menu.contains(e.relatedTarget)) set(false); });
      document.addEventListener("click", function (e) { if (!menu.contains(e.target)) set(false); });
    });
  }

  /* ---------- 2. Fade-up on scroll ---------- */
  function initReveal() {
    var items = $$(".reveal");
    if (!items.length) return;
    if (REDUCED || !("IntersectionObserver" in window)) { items.forEach(function (el) { el.classList.add("is-visible"); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { io.observe(el); });
  }

  /* ---------- 3. Count-up numbers (the HTML already holds the final value) ---------- */
  function initCounters() {
    var nums = $$("[data-count]");
    if (!nums.length || REDUCED || !("IntersectionObserver" in window)) return;
    function run(el) {
      var target = parseInt(el.dataset.count, 10), suffix = el.dataset.suffix || "", start = null, dur = 1400;
      function step(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / dur, 1), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * eased).toLocaleString("en-US") + suffix;
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { run(en.target); io.unobserve(en.target); } });
    }, { threshold: 0.4 });
    nums.forEach(function (el) { io.observe(el); });
  }

  /* ---------- 4. Carousel (testimonials) ---------- */
  function initCarousel() {
    $$(".carousel").forEach(function (root) {
      var slides = $$(".carousel__slide", root), dots = $$(".carousel__dot", root);
      if (slides.length < 2) return;
      var i = 0, timer = null, paused = false;
      function show(n) {
        i = (n + slides.length) % slides.length;
        slides.forEach(function (s, k) { s.classList.toggle("is-active", k === i); s.setAttribute("aria-hidden", String(k !== i)); });
        dots.forEach(function (d, k) { d.setAttribute("aria-current", String(k === i)); });
      }
      var prev = $("[data-carousel-prev]", root), next = $("[data-carousel-next]", root);
      if (prev) prev.addEventListener("click", function () { show(i - 1); });
      if (next) next.addEventListener("click", function () { show(i + 1); });
      dots.forEach(function (d, k) { d.addEventListener("click", function () { show(k); }); });
      root.addEventListener("mouseenter", function () { paused = true; });
      root.addEventListener("mouseleave", function () { paused = false; });
      root.addEventListener("focusin", function () { paused = true; });
      root.addEventListener("focusout", function () { paused = false; });
      show(0);
      // Auto-advance every 7s, only when the carousel is actually visible
      if (!REDUCED) timer = setInterval(function () { if (!paused && root.offsetParent !== null) show(i + 1); }, 7000);
    });
  }

  /* ---------- 5. Footer accordions (mobile) ---------- */
  function initAccordion() {
    $$("[data-footer-col]").forEach(function (col) {
      var btn = $(".site-footer__toggle", col);
      if (!btn) return;
      btn.addEventListener("click", function () {
        var open = !col.classList.contains("is-open");
        col.classList.toggle("is-open", open);
        btn.setAttribute("aria-expanded", String(open));
      });
    });
    // FAQ: on small screens keep only one answer open per group
    $$("[data-faq-group]").forEach(function (group) {
      var items = $$("details", group);
      items.forEach(function (d) {
        d.addEventListener("toggle", function () {
          if (d.open && window.innerWidth < 900) items.forEach(function (o) { if (o !== d) o.open = false; });
        });
      });
    });
  }

  /* ---------- 6. WhatsApp links with a page-aware message ---------- */
  function initWhatsApp() {
    var topic = document.body.dataset.waTopic;
    var pageMsg = topic ? fill(TXT.waTopic, { topic: topic }) : TXT.waDefault;
    $$("a[data-wa]").forEach(function (a) {
      var text = a.dataset.waText || (a.dataset.waTopic ? fill(TXT.waTopic, { topic: a.dataset.waTopic }) : pageMsg);
      a.href = waUrl(text);
      a.target = "_blank";
      a.rel = "noopener";
    });
  }

  /* ---------- 7. Forms: validate, then hand the message to WhatsApp ---------- */
  var PHONE_RE = /^(\+?6?0)1[0-9][\s-]?\d{3,4}[\s-]?\d{4}$/;
  function normalisePhone(v) { return v.replace(/[\s-]/g, ""); }

  function initForms() {
    $$("form[data-wa-form]").forEach(function (form) {
      // Pre-tick an interest from ?service=... (contact page)
      var svc = new URLSearchParams(window.location.search).get("service");
      if (svc) { var box = $('input[name="interest"][value="' + svc.replace(/[^a-z-]/g, "") + '"]', form); if (box) box.checked = true; }

      // Live character counter
      $$("textarea[data-counter]", form).forEach(function (ta) {
        var out = document.getElementById(ta.dataset.counter), max = ta.getAttribute("maxlength");
        function upd() { out.textContent = fill(TXT.chars, { n: ta.value.length, max: max }); }
        ta.addEventListener("input", upd); upd();
      });

      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var firstBad = null;

        $$(".field", form).forEach(function (field) {
          var input = $("input, select, textarea", field);
          if (!input) return;
          var err = $(".field__error", field), msg = "";
          if (input.type === "checkbox" && field.dataset.group) {
            var any = $$('input[type="checkbox"]', field).some(function (c) { return c.checked; });
            if (field.hasAttribute("data-required") && !any) msg = TXT.choose;
          } else if (input.type === "radio") {
            var picked = $$('input[type="radio"]', field).some(function (r) { return r.checked; });
            if (field.hasAttribute("data-required") && !picked) msg = TXT.choose;
          } else if (input.type === "checkbox") {
            if (input.required && !input.checked) msg = TXT.consent;
          } else {
            var v = input.value.trim();
            if (input.required && !v) msg = TXT.required;
            else if (v && input.dataset.type === "phone" && !PHONE_RE.test(normalisePhone(v))) msg = TXT.phone;
            else if (v && input.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) msg = TXT.email;
          }
          field.classList.toggle("is-invalid", !!msg);
          if (err) err.textContent = msg;
          $$("input, select, textarea", field).forEach(function (el) { el.setAttribute("aria-invalid", msg ? "true" : "false"); });
          if (msg && !firstBad) firstBad = input;
        });
        if (firstBad) { firstBad.focus(); return; }

        // Honeypot: bots fill the hidden field; people never see it
        var hp = $(".hp input", form);
        if (hp && hp.value) { showSuccess(form, ""); return; }

        var kind = form.dataset.waForm;
        var lines = [TXT.forms[kind] || ""];
        $$("[data-msg]", form).forEach(function (el) {
          // data-label on the field overrides the default label (e.g. "Contact person")
          var key = el.dataset.msg, label = el.dataset.label || TXT.labels[key] || key, value = "";
          if (el.matches("fieldset, .field")) {
            value = $$("input:checked", el).map(function (c) { return c.dataset.text || c.value; }).join(", ");
          } else if (el.tagName === "SELECT") {
            value = el.value ? el.options[el.selectedIndex].text : "";
          } else {
            value = el.dataset.type === "phone" ? normalisePhone(el.value.trim()) : el.value.trim();
          }
          if (value) lines.push(label + TXT.sep + value);
        });
        var text = lines.join("\n");
        // Open WhatsApp straight away (inside the click) so phones don't block it as a pop-up
        // (window.open with "noopener" always returns null, so we cut the link to this page by hand)
        var w = window.open(waUrl(text), "_blank");
        if (w) { try { w.opener = null; } catch (err) { /* ignore */ } }
        else { window.location.href = waUrl(text); }
        var nameInput = $('[data-msg="name"]', form);
        showSuccess(form, nameInput ? nameInput.value.trim().split(/\s+/)[0] : "");
      });
    });

    function showSuccess(form, firstName) {
      var box = document.getElementById(form.dataset.success);
      if (!box) return;
      // data-prefix lets English say "Thank you, Mei!" and Chinese say "谢谢Mei！"
      $$("[data-first-name]", box).forEach(function (el) { el.textContent = firstName ? (el.dataset.prefix || "") + firstName : ""; });
      form.hidden = true;
      box.classList.add("is-visible");
      box.setAttribute("tabindex", "-1");
      box.focus();
    }
  }

  /* ---------- 8. Filter pills (trust finder, guides) ---------- */
  function initFilter() {
    $$("[data-filter-group]").forEach(function (group) {
      var buttons = $$("[data-filter]", group);
      var target = document.getElementById(group.dataset.filterGroup);
      var status = document.getElementById(group.dataset.filterStatus);
      if (!target) return;
      var cards = $$("[data-for]", target);
      buttons.forEach(function (btn) {
        btn.addEventListener("click", function () {
          var key = btn.dataset.filter, n = 0;
          buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b === btn)); });
          cards.forEach(function (c) {
            var show = key === "all" || (" " + c.dataset.for + " ").indexOf(" " + key + " ") > -1;
            c.hidden = !show; if (show) n++;
          });
          if (status) status.textContent = fill(key === "all" ? TXT.filterAll : TXT.filterStatus, { n: n, label: btn.textContent.trim() });
        });
      });
    });
  }

  /* ---------- 9. In-page sub-navigation highlight ---------- */
  function initSubnav() {
    var nav = $("[data-subnav]");
    if (!nav || !("IntersectionObserver" in window)) return;
    var links = $$("a[href^='#']", nav);
    var map = {};
    links.forEach(function (a) { var s = document.getElementById(a.getAttribute("href").slice(1)); if (s) map[s.id] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          links.forEach(function (a) { a.removeAttribute("aria-current"); });
          var a = map[en.target.id];
          if (a) {
            a.setAttribute("aria-current", "true");
            // Scroll only the sub-nav sideways (not the page), so smooth page scrolling is not interrupted
            var ul = a.closest("ul"); if (ul) ul.scrollLeft = a.offsetLeft - ul.clientWidth / 2 + a.offsetWidth / 2;
          }
        }
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }

  /* ---------- 10. FAQ search ---------- */
  function initFaqSearch() {
    var input = $("[data-faq-search]");
    if (!input) return;
    var items = $$("details.faq"), groups = $$("[data-faq-group]"), empty = $("[data-faq-empty]");
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase(), shown = 0;
      items.forEach(function (d) {
        var hit = !q || d.textContent.toLowerCase().indexOf(q) > -1;
        d.hidden = !hit; if (hit) shown++;
        if (q && hit) d.open = false;
      });
      groups.forEach(function (g) { g.hidden = !$$("details.faq", g).some(function (d) { return !d.hidden; }); });
      if (empty) empty.hidden = shown > 0;
    });
  }

  /* ---------- 10b. Comparison tables: on phones, show one column at a time ---------- */
  function initCompare() {
    $$("[data-compare]").forEach(function (group) {
      var table = document.getElementById(group.dataset.compare);
      if (!table) return;
      var buttons = $$("[data-show]", group);
      buttons.forEach(function (btn) {
        btn.addEventListener("click", function () {
          table.setAttribute("data-show", btn.dataset.show);
          buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b === btn)); });
        });
      });
    });
  }

  /* ---------- 11. Copy-to-clipboard buttons ---------- */
  function initCopy() {
    $$("[data-copy]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var text = btn.dataset.copy, toast = document.getElementById(btn.dataset.toast);
        function done() { if (toast) { toast.textContent = TXT.copied; setTimeout(function () { toast.textContent = ""; }, 2000); } }
        if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, done); else done();
      });
    });
  }

  /* ---------- 11b. Guide cards (resources.html), built from GUIDES ---------- */
  function renderGuides() {
    var list = document.getElementById("guide-list");
    if (!list) return;
    list.innerHTML = GUIDES.map(function (g) {
      var title = esc(g["title_" + LANG]), summary = esc(g["summary_" + LANG]);
      var foot = g.url
        ? '<a class="btn-link" href="' + esc(g.url) + '">' + TXT.guideRead + '<span class="visually-hidden">' + TXT.sep + title + "</span></a>"
        : '<span class="guide-card__soon">' + TXT.guideSoon + "</span>";
      return '<article class="guide-card" data-for="' + esc(g.category) + '">' +
        '<span class="guide-card__cat">' + esc(TXT.guideCats[g.category] || g.category) + "</span>" +
        "<h3>" + title + "</h3><p>" + summary + "</p>" + foot + "</article>";
    }).join("");
  }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* ---------- 12. Self-check quiz (do-i-need-a-will.html) ----------
     Shows one question at a time, keeps answers in sessionStorage (this browser tab only),
     and sends nothing anywhere unless the visitor taps the WhatsApp button. */
  function initSelfCheck() {
    var root = $("[data-selfcheck]");
    if (!root) return;
    var Q = TXT.quiz, KEY = "wws-selfcheck-v1", total = QUIZ_ORDER.length;
    var state = load() || { step: 0, answers: {} };
    if (state.step > total) state.step = total;

    function load() {
      try { var s = JSON.parse(window.sessionStorage.getItem(KEY)); return s && typeof s.step === "number" && s.answers ? s : null; }
      catch (e) { return null; }
    }
    function save() { try { window.sessionStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* storage blocked: quiz still works */ } }
    function clear() { try { window.sessionStorage.removeItem(KEY); } catch (e) { /* ignore */ } }

    root.innerHTML =
      '<div class="quiz__head"><p class="quiz__count" data-q-count></p>' +
      '<div class="quiz__bar" aria-hidden="true"><span data-q-bar></span></div></div>' +
      '<form class="quiz__form" novalidate data-q-form>' +
      '<div data-q-body></div><p class="quiz__err" data-q-err role="alert"></p>' +
      '<div class="quiz__nav"><button class="btn btn--secondary" type="button" data-q-back>' + Q.back + '</button>' +
      '<button class="btn btn--primary" type="submit" data-q-next></button></div></form>' +
      '<div class="quiz__result" data-q-result aria-live="polite"></div>';
    var form = $("[data-q-form]", root), body = $("[data-q-body]", root), err = $("[data-q-err]", root);
    var back = $("[data-q-back]", root), next = $("[data-q-next]", root), result = $("[data-q-result]", root);
    var count = $("[data-q-count]", root), bar = $("[data-q-bar]", root), head = $(".quiz__head", root);

    function bringIntoView() {
      if (root.getBoundingClientRect().top < 0) root.scrollIntoView({ behavior: REDUCED ? "auto" : "smooth", block: "start" });
    }

    function showQuestion(focus) {
      var item = QUIZ_ORDER[state.step], q = Q.questions[item.id], chosen = state.answers[item.id];
      form.hidden = false; head.hidden = false; result.innerHTML = "";
      count.textContent = fill(Q.progress, { n: state.step + 1, total: total });
      bar.style.width = Math.round(((state.step + 1) / total) * 100) + "%";
      body.innerHTML = '<fieldset class="quiz__q"><legend tabindex="-1">' + esc(q.text) + '</legend><div class="quiz__opts">' +
        item.options.map(function (key) {
          return '<label class="quiz__opt"><input type="radio" name="' + item.id + '" value="' + key + '"' + (chosen === key ? " checked" : "") +
            '><span>' + esc(q.options[key][0]) + "</span></label>";
        }).join("") + "</div></fieldset>";
      err.textContent = "";
      back.hidden = state.step === 0;
      next.textContent = state.step === total - 1 ? Q.finish : Q.next;
      if (focus) { bringIntoView(); $("legend", body).focus({ preventScroll: true }); }
    }

    function flagsFor(answers) {
      var flags = [];
      QUIZ_ORDER.forEach(function (item) {
        (QUIZ_RULES[item.id + ":" + answers[item.id]] || []).forEach(function (f) { if (flags.indexOf(f) < 0) flags.push(f); });
      });
      return flags;
    }

    function showResult(focus) {
      var flags = flagsFor(state.answers);
      var hasCurrentWill = state.answers.q1 === "current";
      var gaps = flags.filter(function (f) { return !(hasCurrentWill && COVERED_BY_CURRENT_WILL.indexOf(f) > -1); });
      var checks = flags.filter(function (f) { return gaps.indexOf(f) < 0; });
      var level = gaps.length <= 1 ? "low" : gaps.length <= 3 ? "mid" : "high";

      function flagItem(f) {
        var d = Q.flags[f];
        return '<li class="quiz__flag"><h4>' + esc(d.title) + "</h4><p>" + esc(d.text) + '</p><p class="quiz__links">' +
          d.links.map(function (l) { return '<a class="btn-link" href="' + l[0] + '">' + esc(l[1]) + "</a>"; }).join("") + "</p></li>";
      }

      // WhatsApp message: intro, one line per answer, closing question
      var lines = [Q.waIntro];
      QUIZ_ORDER.forEach(function (item, i) {
        var q = Q.questions[item.id], a = state.answers[item.id];
        lines.push((i + 1) + ". " + q.short + TXT.sep + (a ? q.options[a][1] : "-"));
      });
      lines.push("", Q.waOutro);
      var waIcon = $(".wa-float svg"), iconHtml = waIcon ? waIcon.outerHTML : "";

      form.hidden = true; head.hidden = true;
      result.innerHTML =
        '<div class="quiz__res quiz__res--' + level + '">' +
        '<p class="quiz__res-label">' + esc(Q.resultTitle) + "</p>" +
        '<h3 class="quiz__headline" tabindex="-1">' + esc(Q.headline[level]) + "</h3>" +
        (gaps.length ? "<p>" + esc(Q.intro) + '</p><ul class="quiz__flags">' + gaps.map(flagItem).join("") + "</ul>" : "<p>" + esc(Q.nothing) + "</p>") +
        (checks.length ? '<p class="quiz__covered-title">' + esc(Q.covered) + '</p><ul class="quiz__flags quiz__flags--covered">' + checks.map(flagItem).join("") + "</ul>" : "") +
        '<div class="btn-row quiz__actions"><a class="btn btn--whatsapp btn--lg" href="' + waUrl(lines.join("\n")) + '" target="_blank" rel="noopener">' +
        iconHtml + "<span>" + esc(Q.send) + "</span></a>" +
        '<button class="btn btn--secondary btn--lg" type="button" data-q-retake>' + esc(Q.retake) + "</button></div></div>";
      $("[data-q-retake]", result).addEventListener("click", function () {
        clear(); state = { step: 0, answers: {} }; showQuestion(true);
      });
      if (focus) { bringIntoView(); $(".quiz__headline", result).focus({ preventScroll: true }); }
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var item = QUIZ_ORDER[state.step], picked = $('input[name="' + item.id + '"]:checked', form);
      if (!picked) { err.textContent = Q.pick; return; }
      state.answers[item.id] = picked.value;
      if (state.step < total - 1) { state.step++; save(); showQuestion(true); }
      else { state.step = total; save(); showResult(true); }
    });
    form.addEventListener("change", function () { err.textContent = ""; });
    back.addEventListener("click", function () { if (state.step > 0) { state.step--; save(); showQuestion(true); } });

    // Resume where the visitor left off (no focus jump on page load)
    if (state.step >= total) showResult(false); else showQuestion(false);
  }

  /* ---------- 13. Footer year ---------- */
  function setYear() { $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); }); }

  /* ---------- Start ---------- */
  document.documentElement.classList.add("js");
  function start() {
    initHomeLines();
    initNav(); initLangMenu(); initReveal(); initCounters(); initCarousel(); initAccordion();
    initWhatsApp(); initForms(); renderGuides(); initFilter(); initSubnav(); initFaqSearch(); initCompare(); initCopy();
    initSelfCheck(); setYear();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();

  // Expose read-only data for page scripts (e.g. the self-check quiz)
  window.WWS = { SITE: SITE, GROUP_FACTS: GROUP_FACTS, I18N: I18N, lang: LANG };
})();
