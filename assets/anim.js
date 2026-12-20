/* Prep Library: active menu glow, page transitions, live search, and interactive animations. */
(function () {
  "use strict";
  var root = document.body.getAttribute("data-root") || "";
  var calm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches;
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }

  /* ---------- 1. the glowing menu item follows the page you are on ---------- */
  function markNav() {
    var p = location.pathname, key = "";
    if (/\/(subjects|notes)\//.test(p)) key = "subjects";
    else if (/\/quiz\//.test(p)) key = "quiz";
    else if (/\/search\//.test(p)) key = new URLSearchParams(location.search).get("kind") === "question" ? "questions" : "search";
    else if (/\/feedback\//.test(p)) key = "feedback";
    else if (/\/notices\//.test(p)) key = "notices";
    document.querySelectorAll("[data-nav]").forEach(function (a) {
      var on = a.getAttribute("data-nav") === key;
      a.classList.toggle("is-active", on);
      if (on) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
  }
  markNav();
  var act = document.querySelector(".topnav a.is-active");
  if (act && act.scrollIntoView && innerWidth < 760) act.scrollIntoView({ inline: "center", block: "nearest" });
  var kindSel = document.getElementById("skind");
  if (kindSel) kindSel.addEventListener("change", function () { setTimeout(markNav, 0); });

  /* ---------- 1b. tap a card: it flips over, then the page opens ---------- */
  var FLIP = ".subj, .card, .lg-list a, .st, .ledger--cards .lg-block a, .qcta-btn, .sx-pop a, .ar-row summary, .pn a, .nt .more";
  if (!calm) document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || !a.matches(FLIP) || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return;
    var u = new URL(a.href, location.href);
    if (u.origin !== location.origin) return;
    e.preventDefault(); e.stopImmediatePropagation();
    a.classList.add("is-flip");
    var sm = /\/subjects\/([^\/]+)\/$/.exec(u.pathname);
    if (sm) { var cx0 = e.clientX, cy0 = e.clientY; setTimeout(function () { zombie(u.href, sm[1], a, cx0, cy0); }, 420); return; }
    setTimeout(function () { document.body.classList.add("is-leaving"); }, 380);
    setTimeout(function () { location.href = u.href; }, 560);
  }, true);

  /* a subject panel: it flips, the room goes dark, and a zombie hand pulls you in */
  var HAND = '<svg class="zb-hand" viewBox="0 0 220 420" aria-hidden="true">' +
    '<defs><linearGradient id="zbSkin" x1="0" x2="1"><stop offset="0" stop-color="#4f6b45"/><stop offset=".5" stop-color="#7f9d6b"/><stop offset="1" stop-color="#46603d"/></linearGradient>' +
    '<linearGradient id="zbCloth" x1="0" x2="1"><stop offset="0" stop-color="#2b2338"/><stop offset=".5" stop-color="#43374f"/><stop offset="1" stop-color="#241d2f"/></linearGradient></defs>' +
    '<path d="M62 420 L70 250 Q110 232 150 250 L160 420 Z" fill="url(#zbSkin)"/>' +
    '<path d="M98 300 l6 4 M96 312 l8 3 M95 324 l9 2" stroke="#2c3a26" stroke-width="2" stroke-linecap="round"/>' +
    '<path d="M50 420 L58 318 L70 330 L80 312 L92 328 L104 310 L116 326 L128 309 L140 327 L152 312 L164 330 L172 420 Z" fill="url(#zbCloth)"/>' +
    '<g class="zb-fingers">' +
    '<path d="M70 250 Q60 200 66 180 Q72 160 92 158 L132 158 Q154 160 158 182 Q162 210 150 250 Z" fill="url(#zbSkin)"/>' +
    '<rect x="68" y="88" width="20" height="84" rx="10" fill="url(#zbSkin)" transform="rotate(-12 78 170)"/>' +
    '<rect x="92" y="66" width="20" height="100" rx="10" fill="url(#zbSkin)" transform="rotate(-3 102 166)"/>' +
    '<rect x="116" y="70" width="20" height="96" rx="10" fill="url(#zbSkin)" transform="rotate(5 126 166)"/>' +
    '<rect x="138" y="94" width="18" height="78" rx="9" fill="url(#zbSkin)" transform="rotate(14 147 172)"/>' +
    '<rect x="150" y="168" width="18" height="62" rx="9" fill="url(#zbSkin)" transform="rotate(48 159 220)"/>' +
    '<g fill="#2a2a22"><ellipse cx="62" cy="99" rx="7" ry="5" transform="rotate(-12 78 170)"/><ellipse cx="102" cy="73" rx="7" ry="5"/>' +
    '<ellipse cx="126" cy="77" rx="7" ry="5" transform="rotate(5 126 166)"/><ellipse cx="148" cy="100" rx="6" ry="5" transform="rotate(14 147 172)"/></g>' +
    '<path d="M84 200 q10 8 22 0 M120 188 l14 10 M124 200 l6 -8 M90 220 l4 6" stroke="#2c3a26" stroke-width="2" fill="none" stroke-linecap="round"/>' +
    '<circle cx="138" cy="226" r="6" fill="#5b7a3c" opacity=".8"/></g></svg>';
  function zombie(href, slug, card, px, py) {
    try { sessionStorage.removeItem("pl-intro-" + slug); } catch (er) {}
    var r = card.getBoundingClientRect();
    if (!px && !py) { px = r.left + r.width / 2; py = r.top + r.height / 2; }
    var W = innerWidth, H = innerHeight;
    var z = el("div", "zb"); z.setAttribute("aria-hidden", "true");
    z.style.setProperty("--x", px + "px"); z.style.setProperty("--y", py + "px");
    var lines = ""; for (var li = 0; li < 46; li++) lines += '<i style="left:' + ((li * 37) % 100) + '%;--d:' + ((li * 13) % 10) / 20 + 's;--h:' + (60 + (li * 29) % 140) + 'px;--w:' + (1 + li % 3) + 'px"></i>';
    z.innerHTML = '<div class="zb-cam"><div class="zb-dark"></div><div class="zb-fog"></div><div class="zb-target"></div><div class="zb-vortex"></div><div class="zb-crack"></div><div class="zb-wrap">' + HAND + '</div></div><div class="zb-lines">' + lines + '</div><div class="zb-black"></div>';
    document.body.appendChild(z);
    var wrap = z.querySelector(".zb-wrap"), fingers = z.querySelector(".zb-fingers"), crack = z.querySelector(".zb-crack");
    var hw = Math.min(W * .46, 260), hh = hw * 420 / 220;
    /* hand position = where its palm centre is, as a translate from the bottom-centre resting point */
    function at(x, y, rot, sc) { return "translate(" + (x - W / 2) + "px," + (y - (H - hh * .45) - hh * .48) + "px) rotate(" + (rot || 0) + "deg) scale(" + (sc || 1) + ")"; }
    var restY = H - hh * .42, tx = Math.min(W - hw * .35, Math.max(hw * .35, px)), ty = Math.max(hh * .25, Math.min(H - hh * .2, py));
    requestAnimationFrame(function () { z.classList.add("s1"); });                       // the room goes dark
    setTimeout(function () {                                                               // the hand rises and starts searching
      z.classList.add("s2");
      wrap.animate([
        { transform: at(W / 2, H + hh * .6, 8) },
        { transform: at(W / 2, restY, -4), offset: .18 },
        { transform: at(W * .28, restY - H * .08, -18), offset: .38 },
        { transform: at(W * .72, restY - H * .12, 16), offset: .6 },
        { transform: at(W * .45, restY - H * .05, -6), offset: .74 },
        { transform: at(tx, ty, 0, 1.08), offset: 1 }
      ], { duration: 2300, easing: "ease-in-out", fill: "forwards" });
      fingers.animate([{ transform: "rotate(0)" }, { transform: "rotate(-5deg) scale(1.03)" }, { transform: "rotate(4deg) scale(.98)" }, { transform: "rotate(0)" }],
        { duration: 420, iterations: 5, easing: "ease-in-out" });
    }, 450);
    setTimeout(function () { z.classList.add("s-found"); }, 2650);                       // it finds you
    setTimeout(function () {                                                               // grab: fingers close, a tug back
      fingers.animate([{ transform: "scale(1,1)" }, { transform: "scale(.92,.72)" }], { duration: 200, fill: "forwards", easing: "ease-in" });
      z.classList.add("s3");
      wrap.animate([{ transform: at(tx, ty, 0, 1.08) }, { transform: at(tx, ty - 26, -6, 1.14) }, { transform: at(tx, ty - 10, 3, 1.1) }],
        { duration: 380, easing: "ease-out", fill: "forwards" });
    }, 2900);
    var cy = H - 35;                                                                       // the crack, where we fall
    setTimeout(function () {                                                               // the yank: hard and fast down into the crack
      z.classList.add("s4");
      wrap.animate([{ transform: at(tx, ty - 10, 3, 1.1) }, { transform: at(W / 2, cy + hh * .2, 0, .7) }],
        { duration: 300, easing: "cubic-bezier(.7,0,1,.6)", fill: "forwards" });
      z.querySelector(".zb-cam").animate([
        { transform: "none", filter: "none" },
        { transform: "translateY(-6%) scale(1.06)", filter: "blur(0)", offset: .25 },
        { transform: "translateY(14%) scale(1.4) rotate(-6deg)", filter: "blur(2px)", offset: .55 },
        { transform: "translateY(40%) scale(3.2) rotate(-28deg)", filter: "blur(8px)" }
      ], { duration: 900, easing: "cubic-bezier(.5,0,.9,.6)", fill: "forwards" });
    }, 3280);
    setTimeout(function () { z.classList.add("s5"); }, 3480);                             // the vortex opens, we fall
    setTimeout(function () { z.classList.add("s6"); }, 4150);                             // blackout
    setTimeout(function () { location.href = href; }, 4350);
  }
  window.addEventListener("pageshow", function () { document.querySelectorAll(".zb").forEach(function (n) { n.remove(); }); });
  window.addEventListener("pageshow", function () { document.querySelectorAll(".is-flip").forEach(function (n) { n.classList.remove("is-flip"); }); });

  /* ---------- 2. page transitions (browsers without built-in ones) ---------- */
  var vt = document.documentElement.classList.contains("vt");
  if (!vt && !calm) {
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]");
      if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || a.target || a.hasAttribute("download")) return;
      var u = new URL(a.href, location.href);
      if (u.origin !== location.origin || (u.pathname === location.pathname && u.hash)) return;
      if (/\.(pdf|png|jpe?g|zip|docx?)$/i.test(u.pathname)) return;
      e.preventDefault();
      document.body.classList.add("is-leaving");
      setTimeout(function () { location.href = u.href; }, 170);
    });
    window.addEventListener("pageshow", function () { document.body.classList.remove("is-leaving"); });
  }

  /* ---------- 3. a scroll progress bar ---------- */
  var bar = el("div", "scrollbar"); bar.setAttribute("aria-hidden", "true");
  document.body.appendChild(bar);
  var top = el("button", "totop", "↑"); top.type = "button"; top.setAttribute("aria-label", "Back to top");
  top.addEventListener("click", function () { scrollTo({ top: 0, behavior: calm ? "auto" : "smooth" }); });
  document.body.appendChild(top);
  var head = document.querySelector(".masthead");
  function onScroll() {
    var h = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = "scaleX(" + (h > 0 ? Math.min(1, scrollY / h) : 0) + ")";
    top.classList.toggle("is-on", scrollY > 600);
    if (head) head.classList.toggle("is-scrolled", scrollY > 10);
  }
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* ---------- 4. things float in as you scroll ---------- */
  var revealSel = ".st, .qcta, .sh, .card, .sheet, .lg-block, .sec-head, .sub-card, .ar-stat, .ar-row, .nt, .rv, .review, .toc, .dl, .pn a, .getapp, .band .wrap > *";
  function prepReveal(scope) {
    if (calm || !("IntersectionObserver" in window)) return;
    var items = (scope || document).querySelectorAll(revealSel);
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add("is-in"); io.unobserve(en.target);
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: .06 });
    var lastParent = null, i = 0;
    items.forEach(function (n) {
      if (n.classList.contains("rv-prep") || n.closest(".pop")) return;
      if (n.parentNode !== lastParent) { lastParent = n.parentNode; i = 0; }
      n.style.setProperty("--d", Math.min(i++, 8) * 60 + "ms");
      n.classList.add("rv-prep");
      io.observe(n);
    });
  }
  prepReveal();
  /* the search page and the arena draw their cards later */
  ["results", "arPast", "arStats", "arToday"].forEach(function (id) {
    var box = document.getElementById(id);
    if (box && "MutationObserver" in window) new MutationObserver(function () { prepReveal(box); }).observe(box, { childList: true });
  });

  /* ---------- 5. numbers count up ---------- */
  if (!calm) document.querySelectorAll(".trust b, .ar-stat b, .st b").forEach(function (b) {
    var m = /^([\d.]+)(.*)$/.exec(b.textContent.trim()); if (!m) return;
    var end = parseFloat(m[1]), dec = (m[1].split(".")[1] || "").length, t0 = null;
    b.textContent = (0).toFixed(dec) + m[2];
    setTimeout(function step(ts) {
      requestAnimationFrame(function (now) {
        t0 = t0 || now; var k = Math.min(1, (now - t0) / 1100), e = 1 - Math.pow(1 - k, 3);
        b.textContent = (end * e).toFixed(dec) + m[2];
        if (k < 1) step();
      });
    }, 250);
  });

  /* ---------- 6. light that follows the pointer, gentle tilt, ripple on tap ---------- */
  if (fine && !calm) {
    document.addEventListener("pointermove", function (e) {
      var c = e.target.closest && e.target.closest(".card, .sheet, .lg-block, .ar-stat, .nt, .qz-opt, .sub-card");
      if (!c) return;
      var r = c.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      c.style.setProperty("--mx", x + "px"); c.style.setProperty("--my", y + "px");
      if (c.classList.contains("card")) {
        c.style.setProperty("--rx", ((y / r.height) - .5) * -6 + "deg");
        c.style.setProperty("--ry", ((x / r.width) - .5) * 6 + "deg");
      }
    }, { passive: true });
    document.addEventListener("pointerout", function (e) {
      var c = e.target.closest && e.target.closest(".card");
      if (c && !c.contains(e.relatedTarget)) { c.style.removeProperty("--rx"); c.style.removeProperty("--ry"); }
    });
  }
  if (!calm) document.addEventListener("pointerdown", function (e) {
    var b = e.target.closest && e.target.closest(".btn, button, .topnav a, .card, .qz-opt, .hero-search button, .sx-pop a");
    if (!b || b.closest(".pop-x")) return;
    var r = b.getBoundingClientRect(), s = Math.max(r.width, r.height) * 2.2, w = el("span", "ripple");
    w.style.width = w.style.height = s + "px";
    w.style.left = (e.clientX - r.left - s / 2) + "px"; w.style.top = (e.clientY - r.top - s / 2) + "px";
    if (getComputedStyle(b).position === "static") b.style.position = "relative";
    b.classList.add("has-ripple"); b.appendChild(w);
    setTimeout(function () { w.remove(); }, 650);
  });

  /* ---------- 7. a search box that feels real ---------- */
  var index = null, loading = null;
  function getIndex() {
    if (index) return Promise.resolve(index);
    if (!loading) loading = fetch(root + "search-index.json").then(function (r) { return r.json(); }).then(function (d) { index = d; return d; }).catch(function () { return []; });
    return loading;
  }
  var HINTS = ["Article 21", "Mauryan administration", "Revolt of 1857", "Indian monsoon", "Bharatiya Nyaya Sanhita", "Odissi", "Weber's bureaucracy", "Neighbourhood First", "Inflation", "Temple architecture"];
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function hl(t, q) {
    var s = esc(t); if (q.length < 2) return s;
    var i = t.toLowerCase().indexOf(q.toLowerCase());
    return i < 0 ? s : esc(t.slice(0, i)) + "<mark>" + esc(t.slice(i, i + q.length)) + "</mark>" + esc(t.slice(i + q.length));
  }
  function recent() { try { return JSON.parse(localStorage.getItem("pl-recent") || "[]"); } catch (e) { return []; } }
  function remember(q) {
    q = q.trim(); if (q.length < 2) return;
    var r = recent().filter(function (x) { return x.toLowerCase() !== q.toLowerCase(); }); r.unshift(q);
    try { localStorage.setItem("pl-recent", JSON.stringify(r.slice(0, 5))); } catch (e) {}
  }

  document.querySelectorAll("input[data-sx]").forEach(function (inp) {
    var box = inp.closest("form, .sx-big"), inline = inp.hasAttribute("data-sx-inline");
    box.classList.add("sx");
    /* clear, voice and the "/" key hint */
    var tools = el("span", "sx-tools");
    var clr = el("button", "sx-clear", "✕"); clr.type = "button"; clr.setAttribute("aria-label", "Clear search"); clr.hidden = !inp.value;
    tools.appendChild(clr);
    var Rec = window.SpeechRecognition || window.webkitSpeechRecognition, mic = null;
    if (Rec) {
      mic = el("button", "sx-mic"); mic.type = "button"; mic.setAttribute("aria-label", "Search by voice");
      mic.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/></svg>';
      tools.appendChild(mic);
    }
    if (fine) { var k = el("kbd", "sx-kbd", "/"); k.title = "Press / to search"; tools.appendChild(k); }
    inp.insertAdjacentElement("afterend", tools);

    /* suggestions list */
    var list = el("div", "sx-list"); list.setAttribute("role", "listbox"); list.id = inp.id + "-list"; list.hidden = true;
    box.appendChild(list);
    inp.setAttribute("role", "combobox"); inp.setAttribute("aria-autocomplete", "list");
    inp.setAttribute("aria-controls", list.id); inp.setAttribute("aria-expanded", "false");
    var items = [], sel = -1;

    function open(on) { list.hidden = !on; inp.setAttribute("aria-expanded", on ? "true" : "false"); box.classList.toggle("is-open", on); }
    function paint() {
      var q = inp.value.trim();
      list.textContent = ""; items = []; sel = -1;
      if (inline && q) { open(false); return; }
      if (!q) {
        var r = recent();
        if (!r.length) { open(false); return; }
        list.appendChild(el("p", "sx-cap", "Recent searches"));
        r.forEach(function (t) { add("🕘", t, "", function () { go(t); }); });
        open(true); return;
      }
      getIndex().then(function (d) {
        if (inp.value.trim() !== q) return;
        var terms = q.toLowerCase().split(/\s+/);
        var hits = d.map(function (e) {
          var title = e.title.toLowerCase(), hay = (e.title + " " + e.topic + " " + e.subjectName + " " + e.tags.join(" ") + " " + e.text).toLowerCase();
          if (!terms.every(function (t) { return hay.indexOf(t) >= 0; })) return null;
          var sc = terms.reduce(function (s, t) { return s + (title.indexOf(t) === 0 ? 5 : title.indexOf(t) >= 0 ? 3 : (e.topic + e.subjectName).toLowerCase().indexOf(t) >= 0 ? 2 : 1); }, 0);
          return { e: e, sc: sc };
        }).filter(Boolean).sort(function (a, b) { return b.sc - a.sc; }).slice(0, 6);
        list.textContent = ""; items = []; sel = -1;
        if (!hits.length) { list.appendChild(el("p", "sx-cap", "No quick matches. Press Enter to search everything.")); open(true); return; }
        hits.forEach(function (h) {
          add(h.e.kind === "question" ? "❓" : "📘", h.e.title, h.e.subjectName + (h.e.kind === "question" ? " · Important questions" : " · Notes"),
            function () { remember(q); location.href = root + "notes/" + encodeURIComponent(h.e.id) + "/"; }, q);
        });
        add("🔎", 'See all results for "' + q + '"', "", function () { go(q); });
        open(true);
      });
    }
    function add(icon, title, sub, act, q) {
      var o = el("div", "sx-item"); o.setAttribute("role", "option"); o.id = list.id + "-" + items.length;
      o.style.setProperty("--d", items.length * 35 + "ms");
      o.appendChild(el("span", "sx-i", icon));
      var t = el("span", "sx-t"); t.innerHTML = q ? hl(title, q) : esc(title); o.appendChild(t);
      if (sub) o.appendChild(el("span", "sx-s", sub));
      o.addEventListener("mousedown", function (e) { e.preventDefault(); act(); });
      list.appendChild(o); items.push({ n: o, act: act });
    }
    function move(d) {
      if (!items.length) return;
      if (sel >= 0) items[sel].n.classList.remove("is-sel");
      sel = (sel + d + items.length) % items.length;
      items[sel].n.classList.add("is-sel"); inp.setAttribute("aria-activedescendant", items[sel].n.id);
    }
    function go(q) {
      remember(q);
      if (inline) { inp.value = q; inp.dispatchEvent(new Event("input", { bubbles: true })); open(false); return; }
      location.href = root + "search/?q=" + encodeURIComponent(q);
    }
    inp.addEventListener("input", function () { clr.hidden = !inp.value; paint(); });
    inp.addEventListener("focus", function () { getIndex(); paint(); });
    inp.addEventListener("blur", function () { setTimeout(function () { open(false); }, 120); });
    inp.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Escape") { open(false); }
      else if (e.key === "Enter" && sel >= 0 && !list.hidden) { e.preventDefault(); items[sel].act(); }
      else if (e.key === "Enter") remember(inp.value);
    });
    clr.addEventListener("click", function () { inp.value = ""; clr.hidden = true; inp.dispatchEvent(new Event("input", { bubbles: true })); inp.focus(); });
    if (mic) mic.addEventListener("click", function () {
      var r = new Rec(); r.lang = "en-IN"; r.interimResults = false;
      box.classList.add("is-listening");
      r.onresult = function (ev) { inp.value = ev.results[0][0].transcript; clr.hidden = false; inp.dispatchEvent(new Event("input", { bubbles: true })); inp.focus(); };
      r.onend = r.onerror = function () { box.classList.remove("is-listening"); };
      try { r.start(); } catch (e) { box.classList.remove("is-listening"); }
    });

    /* typing placeholder */
    if (!calm && !inp.value) {
      var base = inp.placeholder, hi = 0, ci = 0, del = false, timer;
      (function type() {
        if (document.activeElement === inp || inp.value) { inp.placeholder = base; timer = setTimeout(type, 800); return; }
        var w = HINTS[hi];
        ci += del ? -1 : 1;
        inp.placeholder = "Try: " + w.slice(0, ci) + (ci % 2 ? "|" : "");
        var wait = del ? 35 : 85;
        if (!del && ci >= w.length) { del = true; wait = 1400; }
        else if (del && ci <= 0) { del = false; hi = (hi + 1) % HINTS.length; wait = 300; }
        timer = setTimeout(type, wait);
      })();
    }
  });
  /* "/" focuses search anywhere */
  document.addEventListener("keydown", function (e) {
    if (e.key !== "/" || /input|textarea|select/i.test((document.activeElement || {}).tagName || "")) return;
    var s = document.querySelector("input[data-sx]");
    if (s) { e.preventDefault(); s.focus(); }
    else { e.preventDefault(); location.href = root + "search/"; }
  });
})();
