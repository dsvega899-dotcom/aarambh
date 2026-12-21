/* Aarambh Admin — private control panel for Aarambh (CEO + Boss).
   Security model:
   - The page itself is public but powerless. Every action uses the person's own GitHub key, which GitHub checks.
   - The key is stored only on this device, encrypted with the person's code (AES-GCM, key derived with PBKDF2).
   - CEO key: full control (content, controls, kill switch, nuke final order). Boss key: everything except
     "bring back online", resuming, and the nuke final order; the Boss approves the nuke first.
   - Nothing here loads from any other company; the only server contacted is api.github.com. */
(function () {
  "use strict";
  var OWNER = "dsvega899-dotcom", SITE = OWNER + "/aarambh", ADMIN = OWNER + "/aarambh-admin";
  var SITE_URL = "https://dsvega899-dotcom.github.io/aarambh/";
  var NUKE_PHRASE = "DESTROY AARAMBH", NUKE_MINUTES = 10, NUKE_APPROVAL_HOURS = 24;
  var DEPTS = { school: "School (Class 9–12)", upsc: "UPSC", law: "Law", mbbs: "MBBS", personality: "Personality", global: "Global Scholars Desk" };
  var app = document.getElementById("app");
  var S = { role: "", token: "", user: null, tab: "home", subjects: null, state: null, stateSha: "" };

  /* ---------------- gold line icons (replace emoji everywhere; drawn here, nothing loaded from outside) ---------------- */
  var P = {
    home: "M3 11l9-8 9 8M5 9.5V20h5v-6h4v6h5V9.5", book: "M4 19.5V5a2 2 0 0 1 2-2h14v15H6a2 2 0 0 0-2 2 2 2 0 0 0 2 2h14", plus: "M12 5v14M5 12h14",
    wrench: "M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z", sliders: "M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6",
    alert: "M12 3l10 18H2zM12 10v4M12 17.5v.5", crown: "M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z", check: "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM8 12.5l3 3 5-6.5",
    pen: "M4 20h4L20 8l-4-4L4 16zM14 6l4 4", next: "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM8 12h8M13 8l4 4-4 4", inbox: "M3 13h5l2 3h4l2-3h5M5 5h14l2 8v6H3v-6z",
    eye: "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z", map: "M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14",
    bolt: "M13 2L4 14h7l-1 8 9-12h-7z", cal: "M4 6h16v14H4zM4 10h16M8 3v4M16 3v4", clock: "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 6v6l4 2",
    user: "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0", pause: "M8 5v14M16 5v14", skip: "M5 5l9 7-9 7zM19 5v14", lock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4",
    cross: "M6 6l12 12M18 6L6 18", spark: "M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z", eyeoff: "M3 3l18 18M10.6 6.1A10 10 0 0 1 22 12s-1.3 2.3-3.6 4.2M6.6 6.6C3.9 8.4 2 12 2 12s4 7 10 7c1.6 0 3-.4 4.3-1",
    pulse: "M3 12h4l3-7 4 14 3-7h4", save: "M5 3h11l5 5v13H5zM8 3v6h8M8 21v-7h8v7", signal: "M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M12 19.5v.5",
    flask: "M9 3h6M10 3v6l-5 10a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-10V3", mega: "M3 11v2l13 5V6zM16 9h1a3 3 0 0 1 0 6h-1M6 14l1 5h3l-1-4", phone: "M7 2h10v20H7zM11 18h2",
    cap: "M2 9l10-5 10 5-10 5zM6 11v5c3 2.5 9 2.5 12 0v-5M22 9v6", pillars: "M3 21h18M4 10h16M12 3l9 5H3zM6 10v8M10 10v8M14 10v8M18 10v8",
    scale: "M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0zM12 3l-2 2h4z", med: "M9 3h6v6h6v6h-6v6H9v-6H3V9h6z",
    sprout: "M12 21v-9M12 12c0-4 3-7 8-7 0 5-3 7-8 7zM12 14c0-3-2.5-5-7-5 0 4 2.5 5 7 5z", globe: "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20",
    undo: "M9 14L4 9l5-5M4 9h11a5 5 0 0 1 0 10h-3", rocket: "M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2M9 15l-3-3c1-4 4-8 10-9 0 6-5 9-9 10zM14 7.5a1.5 1.5 0 1 0 0 .01", timer: "M12 22a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM12 10v4l2 2M9 2h6", target: "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10zM12 13a1 1 0 1 0 0-2 1 1 0 0 0 0 2z", news: "M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2M7 9h7M7 13h7M7 16h4", bell: "M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4", mic: "M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0zM5 11a7 7 0 0 0 14 0M12 18v3M9 21h6", book2: "M12 6c-2-1.5-5-2-9-2v15c4 0 7 .5 9 2 2-1.5 5-2 9-2V4c-4 0-7 .5-9 2zM12 6v15"
  };
  var EMO = [["👨‍💼", "user"], ["☢️", "alert"], ["☢", "alert"], ["⚠️", "alert"], ["🗺️", "map"], ["🗺", "map"], ["✍️", "pen"], ["✍", "pen"], ["👁", "eye"],
    ["🏠", "home"], ["📚", "book"], ["➕", "plus"], ["🛠", "wrench"], ["🎛", "sliders"], ["👑", "crown"], ["✅", "check"], ["🔜", "next"], ["📖", "book2"],
    ["📥", "inbox"], ["⏳", "clock"], ["👀", "eye"], ["⚡", "bolt"], ["📅", "cal"], ["🔭", "clock"], ["👤", "user"], ["⏸", "pause"], ["⏭", "skip"], ["🔒", "lock"],
    ["❌", "cross"], ["🧩", "spark"], ["🙈", "eyeoff"], ["🩺", "pulse"], ["💾", "save"], ["📡", "signal"], ["🧪", "flask"], ["📣", "mega"], ["📲", "phone"], ["📰", "news"], ["🎤", "mic"], ["↩️", "undo"], ["↩", "undo"], ["🚀", "rocket"], ["⏱", "timer"], ["🎯", "target"], ["🔔", "bell"], ["🚨", "alert"], ["✋", "cross"], ["🔁", "undo"], ["▶", "next"]];
  var DOTS = { "🟢": "ok", "🔴": "bad" };
  function iconEl(name, cls) {
    var sp = document.createElement("span"); sp.className = "ic" + (cls ? " " + cls : ""); sp.setAttribute("aria-hidden", "true");
    sp.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="' + P[name] + '"/></svg>';
    return sp;
  }
  var EMO_RE = new RegExp("(" + EMO.map(function (e) { return e[0]; }).concat(Object.keys(DOTS)).map(function (x) { return x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join("|") + ")\uFE0F?\\s?", "g");
  function iconize(root) {
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), list = [], n;
    while ((n = w.nextNode())) { EMO_RE.lastIndex = 0; if (EMO_RE.test(n.data) && !(n.parentNode && /^(TEXTAREA|INPUT|SCRIPT|STYLE)$/.test(n.parentNode.nodeName))) list.push(n); }
    list.forEach(function (t) {
      var frag = document.createDocumentFragment(), last = 0, m; EMO_RE.lastIndex = 0;
      while ((m = EMO_RE.exec(t.data))) {
        if (m.index > last) frag.appendChild(document.createTextNode(t.data.slice(last, m.index)));
        var e = m[1];
        if (DOTS[e]) { var d = document.createElement("span"); d.className = "live-dot " + DOTS[e]; frag.appendChild(d); }
        else frag.appendChild(iconEl(EMO.find(function (x) { return x[0] === e; })[1]));
        last = m.index + m[0].length;
      }
      frag.appendChild(document.createTextNode(t.data.slice(last)));
      t.parentNode.replaceChild(frag, t);
    });
  }
  new MutationObserver(function (ms) { ms.forEach(function (m) { m.addedNodes.forEach(function (x) { if (x.nodeType === 1) iconize(x); else if (x.nodeType === 3 && x.parentNode) iconize(x.parentNode); }); }); })
    .observe(document.documentElement, { childList: true, subtree: true });
  var DEPTICON = { school: "cap", upsc: "pillars", law: "scale", mbbs: "med", personality: "sprout", global: "globe" };

  /* ---------------- small helpers ---------------- */
  function h(tag, attrs, kids) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === "on") Object.keys(attrs.on).forEach(function (ev) { e.addEventListener(ev, attrs.on[ev]); });
      else if (k === "text") e.textContent = attrs[k];
      else if (k === "class") e.className = attrs[k];
      else if (attrs[k] !== false && attrs[k] != null) e.setAttribute(k, attrs[k] === true ? "" : attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c != null) e.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return e;
  }
  function boss() { return S.role === "boss"; }
  /* gold header banner for each screen */
  function head(icon, title, sub) {
    return h("div", { class: "phead" }, [iconEl(icon, "big"), h("div", {}, [h("h1", { text: title }), sub ? h("p", { class: "soft", text: sub }) : null])]);
  }
  /* append children, skipping empty ones (Element.append would print "null") */
  function put() { for (var i = 0; i < arguments.length; i++) { var x = arguments[i]; if (x != null && x !== false) app.append(x); } }
  /* labels: Boss sees Hindi under English */
  function L(en, hi) { return [en]; }  /* English only for CEO and Boss (owner, 21 Dec 2026) */
  function btn(cls, en, hi, fn, extra) { var b = h("button", Object.assign({ type: "button", class: cls || "", on: { click: fn } }, extra || {}), L(en, hi)); return b; }
  function toast(msg) { var t = h("div", { class: "toast", role: "status", text: msg }); document.body.appendChild(t); setTimeout(function () { t.remove(); }, 3200); }
  function nowISO() { return new Date().toISOString(); }
  function fmt(d) { return new Date(d).toLocaleString("en-IN", { day: "numeric", month: "short", hour: "numeric", minute: "2-digit", timeZone: "Asia/Kolkata" }); }
  function b64(str) { return btoa(unescape(encodeURIComponent(str))); }
  function unb64(str) { return decodeURIComponent(escape(atob(str.replace(/\s/g, "")))); }
  function slugify(t) { return (t || "").toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 50) || "note"; }
  function store(k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} }
  function load(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }

  function confirmBox(title, body, okText, okCls) {
    return new Promise(function (res) {
      var m = h("div", { class: "modal", role: "dialog", "aria-modal": "true" }, [h("div", { class: "card" }, [
        h("h2", { text: title }), h("p", { class: "soft", text: body }),
        h("div", { class: "row" }, [
          btn(okCls || "primary", okText || "Yes, do it", "हाँ", function () { m.remove(); res(true); }),
          btn("", "Cancel", "रद्द करें", function () { m.remove(); res(false); })])])]);
      document.body.appendChild(m);
    });
  }

  /* ---------------- encrypted key on this device ---------------- */
  var enc = new TextEncoder(), dec = new TextDecoder();
  function bufToB64(b) { return btoa(String.fromCharCode.apply(null, new Uint8Array(b))); }
  function b64ToBuf(s) { return Uint8Array.from(atob(s), function (c) { return c.charCodeAt(0); }); }
  async function keyFrom(code, salt) {
    var base = await crypto.subtle.importKey("raw", enc.encode(code), "PBKDF2", false, ["deriveKey"]);
    return crypto.subtle.deriveKey({ name: "PBKDF2", salt: salt, iterations: 250000, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
  }
  async function saveKey(token, code, role, login) {
    var salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
    var k = await keyFrom(code, salt);
    var ct = await crypto.subtle.encrypt({ name: "AES-GCM", iv: iv }, k, enc.encode(token));
    store("pla-key", JSON.stringify({ s: bufToB64(salt), i: bufToB64(iv), c: bufToB64(ct), role: role, login: login }));
  }
  async function openKey(code) {
    var rec = JSON.parse(load("pla-key") || "null"); if (!rec) return null;
    var k = await keyFrom(code, b64ToBuf(rec.s));
    var pt = await crypto.subtle.decrypt({ name: "AES-GCM", iv: b64ToBuf(rec.i) }, k, b64ToBuf(rec.c));
    return { token: dec.decode(pt), role: rec.role, login: rec.login };
  }
  function forget() { store("pla-key", null); store("pla-fails", null); location.hash = ""; location.reload(); }

  /* ---------------- GitHub ---------------- */
  async function gh(path, opts) {
    opts = opts || {};
    var r = await fetch("https://api.github.com" + path, {
      method: opts.method || "GET", cache: "no-store",
      headers: Object.assign({ "Authorization": "Bearer " + S.token, "Accept": opts.accept || "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28" },
                             opts.body ? { "Content-Type": "application/json" } : {}),
      body: opts.body ? JSON.stringify(opts.body) : undefined });
    if (r.status === 204) return null;
    var txt = await r.text(), data; try { data = txt ? JSON.parse(txt) : null; } catch (e) { data = txt; }
    if (!r.ok) { var err = new Error((data && data.message) || ("GitHub error " + r.status)); err.status = r.status; throw err; }
    return data;
  }
  async function getFile(repo, path) {
    try { var f = await gh("/repos/" + repo + "/contents/" + path + "?ref=main"); return { sha: f.sha, text: unb64(f.content) }; }
    catch (e) { if (e.status === 404) return { sha: "", text: "" }; throw e; }
  }
  async function putFile(repo, path, text, msg, sha) {
    return gh("/repos/" + repo + "/contents/" + path, { method: "PUT", body: Object.assign({ message: msg, content: b64(text), branch: "main" }, sha ? { sha: sha } : {}) });
  }
  /* read–modify–write with one retry on conflicts */
  async function editJSON(repo, path, fallback, change, msg) {
    for (var i = 0; i < 3; i++) {
      var f = await getFile(repo, path), val = f.text ? JSON.parse(f.text) : JSON.parse(JSON.stringify(fallback));
      var out = change(val);
      try { await putFile(repo, path, JSON.stringify(out, null, 2) + "\n", msg, f.sha); return out; }
      catch (e) { if (e.status !== 409 && e.status !== 422) throw e; }
    }
    throw new Error("Someone else changed this at the same moment. Please try again.");
  }
  var STATE0 = { stop: false, stopBy: "", stopAt: "", stopUntil: "", offline: false, offlineBy: "", offlineAt: "", prevCommit: "",
                 nuke: { approvedBy: "", approvedAt: "", armedAt: "", cancelledAt: "" }, boss: { active: true }, updated: "" };
  async function readState() { var f = await getFile(ADMIN, "admin/state.json"); S.state = f.text ? JSON.parse(f.text) : JSON.parse(JSON.stringify(STATE0)); S.stateSha = f.sha; return S.state; }
  function who() { return boss() ? "Boss" : "CEO"; }
  async function setState(change, msg) {
    S.state = await editJSON(ADMIN, "admin/state.json", STATE0, function (s) { s.nuke = s.nuke || {}; s.boss = s.boss || { active: true }; change(s); s.updated = nowISO(); return s; }, msg + " (" + who() + ")");
    return S.state;
  }
  async function order(type, text, data) {
    var item = { type: type, text: text || "", data: data || {}, by: who(), at: nowISO() };
    var name = "admin/orders/" + Date.now() + "-" + who().toLowerCase() + "-" + type + ".json";
    await putFile(ADMIN, name, JSON.stringify(item, null, 2) + "\n", "Order from " + who() + ": " + type);
    /* read it back from GitHub: only show "received" when the system really has it */
    var back = null; for (var i = 0; i < 3 && !back; i++) { try { var f = await getFile(ADMIN, name); if (f.text && JSON.parse(f.text).at === item.at) back = f; } catch (e) {} if (!back) await new Promise(function (r) { setTimeout(r, 1200); }); }
    if (!back) throw new Error("Not confirmed: the system did not save it. Check your internet and send again.");
    item.file = name; return item;
  }
  function hhmm(d) { return d.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }); }
  function receipt(item) {
    return new Promise(function (done) {
      var m = h("div", { class: "modal", role: "dialog", "aria-modal": "true" }, [h("div", { class: "card receipt" }, [
        h("div", { class: "rc-tick", "aria-hidden": "true", text: "✅" }),
        h("h2", {}, L("Received by the system", "सिस्टम को मिल गया")),
        h("p", { class: "soft", text: "“" + (item.text || item.type).slice(0, 140) + ((item.text || "").length > 140 ? "…" : "") + "”" }),
        h("div", { class: "rc-rows" }, [
          h("div", {}, [h("b", { text: "📥 Saved" }), h("span", { text: hhmm(new Date(item.at)) + " · checked ✓" })]),
          h("div", {}, [h("b", { text: "⏳ Next automatic run" }), h("span", { text: "about " + hhmm(nextRun(new Date())) })]),
          h("div", {}, [h("b", { text: "👀 Track it" }), h("span", { text: "Orders → Your orders" })])]),
        btn("primary big", "OK", "ठीक है", function () { m.remove(); done(); })])]);
      document.body.appendChild(m);
    });
  }
  async function loadSubjects() {
    if (S.subjects) return S.subjects;
    var raw = await gh("/repos/" + SITE + "/contents/subjects.json?ref=main", { accept: "application/vnd.github.raw+json" });
    S.subjects = typeof raw === "string" ? JSON.parse(raw) : raw; return S.subjects;
  }

  /* ---------------- start: setup, invite or lock ---------------- */
  function start() {
    var m = location.hash.match(/^#invite=([A-Za-z0-9_\-=.]+)/);
    if (m) return setupScreen("boss", m[1]);
    if (!load("pla-key")) return setupScreen("ceo", "");
    lockScreen();
  }

  function setupScreen(role, inviteToken) {
    app.textContent = "";
    var isBoss = role === "boss";
    S.role = role;
    var tokenIn = h("input", { type: "password", autocomplete: "off", spellcheck: "false", placeholder: "github_pat_…", "aria-label": "Your GitHub key" });
    var code1 = h("input", { type: "password", inputmode: "numeric", autocomplete: "off", placeholder: "Choose your code", "aria-label": "Choose your code" });
    var code2 = h("input", { type: "password", inputmode: "numeric", autocomplete: "off", placeholder: "Type it again", "aria-label": "Type your code again" });
    var errEl = h("p", { class: "err", role: "alert" });
    put(
      h("h1", {}, L(isBoss ? "Welcome, Boss 👋" : "Set up Aarambh Admin (CEO)", isBoss ? "स्वागत है 🙏" : "")),
      h("p", { class: "soft" }, isBoss ? L("Your son invited you to Aarambh's control panel. Choose a code you will remember, then add this app to your home screen.",
                                        "अपना एक कोड चुनिए जो आपको याद रहे, फिर इस ऐप को होम स्क्रीन पर जोड़िए।")
                                    : ["Paste your CEO key from GitHub (the setup steps tell you how). It stays only on this device, locked with your code."]),
      isBoss ? null : h("label", { text: "Your GitHub key" }), isBoss ? null : tokenIn,
      h("label", {}, L("Your code (4 to 8 digits)", "आपका कोड (4 से 8 अंक)")), code1, code2, errEl,
      btn("primary big", isBoss ? "Save and open" : "Connect and save", "सेव करें और खोलें", async function () {
        errEl.textContent = "";
        var tok = isBoss ? unb64(inviteToken.replace(/-/g, "+").replace(/_/g, "/")) : tokenIn.value.trim();
        if (!tok) { errEl.textContent = "Paste your GitHub key first."; return; }
        if (!/^\d{4,8}$/.test(code1.value)) { errEl.textContent = "Your code must be 4 to 8 digits."; return; }
        if (code1.value !== code2.value) { errEl.textContent = "The two codes are different."; return; }
        S.token = tok;
        try {
          var u = await gh("/user");
          if (u.login !== OWNER) { errEl.textContent = "This key does not belong to Aarambh's GitHub account."; S.token = ""; return; }
          await gh("/repos/" + ADMIN);
          S.user = u;
          await saveKey(tok, code1.value, role, u.login);
          if (isBoss) history.replaceState(null, "", location.pathname);
          toast(isBoss ? "Saved. Welcome, Boss!" : "Saved. Welcome, CEO!");
          main();
        } catch (e) { S.token = ""; errEl.textContent = e.status === 401 ? "This key is not valid or has expired." : "Could not connect: " + e.message; }
      }),
      isBoss ? h("div", { class: "card" }, [h("p", {}, L("📲 Add to home screen: tap the ⋮ menu (Android) or Share ⬆ (iPhone) → “Add to Home screen”.", "📲 होम स्क्रीन पर जोड़ें: ⋮ मेनू या शेयर ⬆ → “Add to Home screen” दबाएँ।"))]) : null
    );
  }

  function lockScreen() {
    app.textContent = "";
    var rec = JSON.parse(load("pla-key") || "{}"); S.role = rec.role || "ceo";
    var code = "", dots = h("div", { class: "dots", "aria-live": "polite" }), errEl = h("p", { class: "err", role: "alert", style: "text-align:center" });
    function draw() { dots.textContent = ""; if (!code.length) dots.appendChild(h("span", { class: "soft", text: "4 to 8 digits" })); for (var i = 0; i < code.length; i++) dots.appendChild(h("i", { class: "on" })); dots.setAttribute("aria-label", code.length + " digits entered"); }
    function shake() { dots.classList.remove("shake"); void dots.offsetWidth; dots.classList.add("shake"); if (navigator.vibrate) navigator.vibrate(120); }
    async function tryOpen() {
      var fails = +(load("pla-fails") || 0), until = +(load("pla-wait") || 0);
      if (Date.now() < until) { errEl.textContent = "Too many tries. Wait " + Math.ceil((until - Date.now()) / 1000) + " seconds."; code = ""; draw(); return; }
      try {
        var k = await openKey(code); S.token = k.token; S.role = k.role; store("pla-fails", null); main();
      } catch (e) {
        fails++; store("pla-fails", String(fails));
        if (fails >= 5) store("pla-wait", String(Date.now() + Math.min(3600, 30 * Math.pow(2, fails - 5)) * 1000));
        errEl.textContent = "Wrong code."; code = ""; draw(); shake();
      }
    }
    var keys = h("div", { class: "keys" });
    "1 2 3 4 5 6 7 8 9 ⌫ 0 ✓".split(" ").forEach(function (k) {
      keys.appendChild(h("button", { type: "button", "aria-label": k === "⌫" ? "Delete" : k === "✓" ? "Open" : k, class: k === "✓" ? "primary" : "", on: { click: function () {
        errEl.textContent = "";
        if (k === "⌫") code = code.slice(0, -1); else if (k === "✓") { if (code) tryOpen(); return; } else if (code.length < 8) code += k;
        draw();
      } } }, [k]));
    });
    draw();
    app.append(h("div", { class: "lock" }, [h("div", { class: "avatar", "aria-hidden": "true", text: "आ" }), h("p", { class: "lock-role", text: S.role === "boss" ? "Boss" : "CEO" }),
      h("h1", {}, L(S.role === "boss" ? "Welcome back, Boss" : "Welcome back, CEO", S.role === "boss" ? "अपना कोड डालिए" : "")),
      h("p", { class: "soft", text: "Enter your code to open Aarambh Admin" }), dots, errEl, keys,
      h("p", { style: "text-align:center;margin-top:24px" }, [btn("", "Forget this device", "यह फ़ोन भूल जाएँ", async function () {
        if (await confirmBox("Forget this device?", "The key is removed from this phone. You will need a new invite or key to set it up again.", "Forget", "danger")) forget();
      })])]));
  }

  /* ---------------- main shell ---------------- */
  async function main() {
    app.textContent = ""; app.append(h("p", { class: "boot", text: "Connecting…" }));
    try { await readState(); } catch (e) { app.textContent = ""; app.append(h("p", { class: "err", text: "Could not reach GitHub: " + e.message }), btn("", "Try again", "", main)); return; }
    if (boss() && S.state.boss && S.state.boss.active === false) {
      app.textContent = ""; app.append(h("h1", { text: "Access paused" }), h("p", {}, L("The CEO has paused Boss access on this device.", "CEO ने इस फ़ोन से बॉस एक्सेस रोक दिया है।")),
        btn("", "Remove from this phone", "", forget)); return;
    }
    render();
  }
  var TABS = [["home", "🏠", "Home", "होम"], ["content", "📚", "Content", "सामग्री"], ["add", "➕", "Add", "जोड़ें"], ["orders", "🛠", "Orders", "आदेश"], ["control", "🎛", "Control", "कंट्रोल"], ["danger", "☢️", "Danger", "ख़तरा"]];
  function render() {
    app.textContent = "";
    var nav = document.querySelector("nav.tabs"); if (nav) nav.remove();
    nav = h("nav", { class: "tabs", "aria-label": "Sections" });
    TABS.forEach(function (t) {
      nav.appendChild(h("button", { type: "button", class: S.tab === t[0] ? "on" : "", "aria-current": S.tab === t[0] ? "page" : false, on: { click: function () { S.tab = t[0]; render(); } } },
        [h("b", { text: t[1] }), t[2]]));
    });
    document.body.appendChild(nav);
    ({ home: viewHome, content: viewContent, add: viewAdd, orders: viewOrders, control: viewControl, danger: viewDanger })[S.tab]();
  }

  /* ---------------- HOME ---------------- */
  function nextRun(now) { var d = new Date(now); d.setUTCMinutes(57, 0, 0); for (var i = 0; i < 8; i++) { if (d.getUTCHours() % 3 === 0 && d > now) return d; d = new Date(d.getTime() + 3600000); } return d; }
  var clockTimer = 0;
  async function viewHome() {
    var st = S.state, status;
    if (st.offline) status = h("span", { class: "pill p-bad", text: "🔴 SITE OFFLINE (kill switch)" });
    else if (st.stop) status = h("span", { class: "pill p-warn", text: "⏸ Automatic runs paused" + (st.stopUntil ? " until " + fmt(st.stopUntil) : "") });
    else status = h("span", { class: "pill p-ok", text: "🟢 All systems running" });
    var ringFg = h("circle", { class: "fg", cx: "60", cy: "60", r: "50" });
    var ring = h("div", { class: "ring" }); ring.innerHTML = '<svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="plg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe29a"/><stop offset=".5" stop-color="#f5b942"/><stop offset="1" stop-color="#c9861a"/></linearGradient></defs><circle class="bg" cx="60" cy="60" r="50"/></svg>';
    ring.querySelector("svg").appendChild(document.createElementNS("http://www.w3.org/2000/svg", "circle"));
    var fg = ring.querySelector("svg circle:last-child"); fg.setAttribute("class", "fg"); fg.setAttribute("cx", "60"); fg.setAttribute("cy", "60"); fg.setAttribute("r", "50");
    var pct = h("b", { text: "–" }); ring.appendChild(h("div", {}, [pct, h("span", { text: "complete" })]));
    var doneEl = h("p", { class: "soft", text: "Loading…" }), nextEl = h("p", { class: "soft" });
    var clock = h("div", { class: "clock", text: "--:--:--" });
    var depts = h("div"), log = h("div", { class: "log" }, [h("p", { class: "soft", text: "Loading…" })]);
    var plan = h("div", { class: "plan" }, [h("p", { class: "soft", text: "Loading the plan…" })]);
    getFile(ADMIN, "admin/roadmap.json").then(function (f) {
      plan.textContent = ""; var r = f.text ? JSON.parse(f.text) : { steps: [] };
      if (r.updated) plan.append(h("p", { class: "soft", text: "Updated " + fmt(r.updated) }));
      var badge = { done: ["✅ Done", "b-done"], now: ["⚡ Now", "b-wait"], next: ["📅 Next", "b-plan"], later: ["🔭 Later", "b-plan"], you: ["👤 Your turn", "b-bad"] };
      (r.steps || []).forEach(function (st) {
        var b = badge[st.status] || badge.later;
        plan.append(h("div", { class: "card plan-step" }, [
          h("div", { class: "row", style: "justify-content:space-between" }, [h("b", { text: st.when }), h("span", { class: "badge " + b[1], text: b[0] })]),
          h("p", { class: "plan-t", text: st.title }),
          h("ul", {}, (st.items || []).map(function (x) { return h("li", { text: x }); }))]));
      });
    }).catch(function (e) { plan.textContent = ""; plan.append(h("p", { class: "err", text: "Could not load the plan: " + e.message })); });
    put(
      h("div", { class: "row", style: "justify-content:space-between" }, [h("div", {}, [h("span", { class: "role", text: who() === "Boss" ? "👨‍💼 Boss" : "👑 CEO" }), h("h1", { text: "Aarambh" })]), status]),
      boss() ? null : commandBar(),
      h("div", { class: "card row hero" }, [ring, h("div", {}, [doneEl, h("p", { class: "soft" }, L("Next subject starts in", "अगला विषय शुरू होगा")), clock, nextEl])]),
      boss() ? null : h("h2", { text: "Growth" }), boss() ? null : growthCard(),
      h("h2", {}, L("Departments", "विभाग")), depts,
      h("h2", {}, L("Latest activity", "हाल की गतिविधि")), h("div", { class: "card" }, [log]),
      h("h2", {}, L("🗺️ Future plan", "🗺️ आगे की योजना")), plan,
      h("p", {}, [h("a", { class: "btn", href: SITE_URL, target: "_blank", rel: "noopener" }, L("Open the website ↗", "वेबसाइट खोलें ↗"))])
    );
    clearInterval(clockTimer);
    function tick() { var s = Math.max(0, Math.round((nextRun(new Date()) - new Date()) / 1000)); clock.textContent = [Math.floor(s / 3600), Math.floor(s % 3600 / 60), s % 60].map(function (x) { return String(x).padStart(2, "0"); }).join(":"); }
    tick(); clockTimer = setInterval(tick, 1000);
    try {
      var subs = await loadSubjects(), done = subs.filter(function (s) { return s.ch > 0; });
      var p = done.length / subs.length * 100, C = 2 * Math.PI * 50;
      fg.style.strokeDasharray = C; fg.style.strokeDashoffset = C * (1 - Math.max(p, .8) / 100);
      pct.textContent = (p < 10 ? p.toFixed(1) : Math.round(p)) + "%";
      doneEl.textContent = done.length + " of " + subs.length + " subjects complete · " + done.reduce(function (a, s) { return a + s.ch; }, 0) + " chapters";
      var prio = []; try { var pf = await getFile(SITE, "ops/priority.json"); prio = pf.text ? JSON.parse(pf.text) : []; } catch (e) {}
      var order_ = ["school", "upsc", "law", "mbbs", "personality", "global"], KR = { "10": 0, "12": 0, "11": 1, "9": 2 }, q = [];
      order_.forEach(function (d) { var l = subs.filter(function (s) { return s.dept === d && !s.ch; }); if (d === "school") l.sort(function (a, b) { return (KR[a.klass] ?? 3) - (KR[b.klass] ?? 3); }); q = q.concat(l); });
      q = prio.map(function (sl) { return q.find(function (s) { return s.slug === sl; }); }).filter(Boolean).concat(q.filter(function (s) { return prio.indexOf(s.slug) < 0; }));
      nextEl.textContent = "Up next: " + (q[0] ? q[0].name : "everything is complete 🎉");
      order_.forEach(function (d) {
        var all = subs.filter(function (s) { return s.dept === d; }), dn = all.filter(function (s) { return s.ch > 0; }).length;
        var bar = h("div", { class: "bar" }, [h("i", { style: "width:" + Math.max(all.length ? dn / all.length * 100 : 0, dn ? 2 : 0) + "%" })]);
        depts.appendChild(h("div", { class: "card dept" }, [h("div", { class: "row", style: "justify-content:space-between" }, [h("b", { class: "dname" }, [iconEl(DEPTICON[d], "dep"), DEPTS[d]]), h("span", { class: "soft", text: dn + " / " + all.length })]), bar]));
      });
      var commits = await gh("/repos/" + SITE + "/commits?per_page=12");
      log.textContent = "";
      commits.filter(function (c) { return !/^(Rebuild after merge|Claim )/.test(c.commit.message); }).slice(0, 10).forEach(function (c) {
        log.appendChild(h("div", {}, [c.commit.message.split("\n")[0], h("small", { text: fmt(c.commit.author.date) })]));
      });
    } catch (e) { doneEl.textContent = "Could not load: " + e.message; }
  }

  /* ---------------- CEO powers: shared helpers ---------------- */
  var VIS0 = { depts: [], chapters: [] };
  function editVis(change, msg) { return editJSON(SITE, "content/visibility.json", VIS0, function (v) { v.depts = v.depts || []; v.chapters = v.chapters || []; change(v); return v; }, who() + ": " + msg); }
  function editCfg(change, msg) { return editJSON(SITE, "config.json", {}, function (c) { change(c); return c; }, who() + ": " + msg); }
  function form(title, fields, okText) {
    return new Promise(function (res) {
      var ins = fields.map(function (f) {
        var el = f.options ? h("select", {}, f.options.map(function (o) { return h("option", { value: o[0], text: o[1], selected: o[0] === f.value ? true : false }); }))
                           : h(f.long ? "textarea" : "input", { type: f.type || "text", value: f.value || "", placeholder: f.placeholder || "", maxlength: f.max || "300" });
        if (f.long && f.value) el.value = f.value;
        return [h("label", { text: f.label }), el];
      });
      var m = h("div", { class: "modal", role: "dialog", "aria-modal": "true" }, [h("div", { class: "card" }, [h("h2", { text: title })]
        .concat([].concat.apply([], ins)).concat([h("div", { class: "row", style: "margin-top:14px" }, [
          btn("primary", okText || "Save", "", function () { m.remove(); res(ins.map(function (x) { return x[1].value.trim(); })); }),
          btn("", "Cancel", "", function () { m.remove(); res(null); })])]))]);
      document.body.appendChild(m); var f0 = m.querySelector("input,textarea,select"); if (f0) f0.focus();
    });
  }
  async function statusData() { if (!CS.data) CS.data = await loadStatus(); return CS.data; }
  function norm(t) { return (t || "").toLowerCase().replace(/class\s*/g, "c").replace(/[^a-z0-9]+/g, " ").trim(); }
  function findSubject(q, list) {
    var n = norm(q); if (!n) return null;
    var best = null, score = 0;
    list.forEach(function (x) {
      var a = norm(x.name), b = norm(x.slug.replace(/-/g, " "));
      var sc = (a === n || b === n) ? 100 : (a.indexOf(n) >= 0 || b.indexOf(n) >= 0) ? 60 - Math.abs(a.length - n.length) / 10 : n.split(" ").filter(function (w) { return w.length > 1 && (a + " " + b).indexOf(w) >= 0; }).length * 10;
      if (sc > score) { score = sc; best = x; }
    });
    return score >= 20 ? best : null;
  }
  var DEPT_WORDS = { school: ["school"], upsc: ["upsc"], law: ["law"], mbbs: ["mbbs", "medical"], personality: ["personality"], global: ["global", "global scholars"] };
  function findDept(q) { var n = norm(q); return Object.keys(DEPT_WORDS).find(function (k) { return DEPT_WORDS[k].indexOf(n) >= 0 || n === k + " department"; }) || ""; }
  async function setHidden(kind, key, hide) {
    if (kind === "dept") await editVis(function (v) { v.depts = v.depts.filter(function (x) { return x !== key; }); if (hide) v.depts.push(key); }, (hide ? "hide" : "show") + " department " + key);
    else if (kind === "chapter") await editVis(function (v) { v.chapters = v.chapters.filter(function (x) { return x !== key; }); if (hide) v.chapters.push(key); }, (hide ? "hide" : "show") + " chapter " + key);
    else await editCfg(function (c) { (c.subjects || []).forEach(function (x) { if (x.slug === key) { if (hide) x.hidden = true; else delete x.hidden; } }); }, (hide ? "hide" : "show") + " subject " + key);
    CS.data = null;
  }
  async function editPrio(change, msg) { return editJSON(SITE, "ops/priority.json", [], function (a) { a = change(a.slice()); return a; }, who() + ": " + msg); }

  async function addSubject(dept) {
    var data = await statusData(), groups = [];
    data.subjects.forEach(function (x) { if (x.dept === dept && groups.indexOf(x.group) < 0) groups.push(x.group); });
    var f = [{ label: "Subject name (e.g. Class 12 Fine Arts)", max: "80" }, { label: "Group", options: groups.map(function (g) { return [g, g]; }), value: groups[0] },
             { label: "One-line description for students", max: "160", placeholder: "What this subject covers" }];
    if (dept === "school") f.push({ label: "Class", options: [["9", "Class 9"], ["10", "Class 10"], ["11", "Class 11"], ["12", "Class 12"]], value: "12" });
    var v = await form("Add a subject to " + DEPTS[dept], f, "Add subject"); if (!v) return;
    if (v[0].length < 3 || v[2].length < 10) { toast("Write the name and a one-line description."); return; }
    var pre = dept === "school" ? "c" + v[3] + "-" : dept === "upsc" ? "" : dept + "-";
    var slug = slugify(pre + v[0].replace(/^class\s*\d+\s*/i, "")).slice(0, 48);
    if (data.subjects.some(function (x) { return x.slug === slug; })) { toast("A subject with this name already exists."); return; }
    var subj = { slug: slug, name: v[0], group: v[1], paper: dept === "school" ? "Class " + v[3] + " · CBSE" : DEPTS[dept], color: "#c9861a", blurb: v[2], level: dept, dept: dept };
    if (dept === "school") { subj.klass = v[3]; subj.streams = []; subj.short = v[0].replace(/^class\s*\d+\s*/i, ""); }
    if (!(await confirmBox("Add “" + v[0] + "”?", "It appears in " + DEPTS[dept] + " with an introduction page, and the builder will write its chapters when its turn comes.", "Add"))) return;
    try {
      var intro = v[2] + "\n\n## How to study it\nRead each chapter carefully, make short notes in your own words, and practise the questions at the end of every chapter.\n\n> Complete chapter-wise notes for this subject are on the way.\n";
      await putFile(SITE, "content/subjects/" + slug + ".md", intro, who() + ": intro for new subject " + slug);
      await editCfg(function (c) { c.subjects.push(subj); }, "new subject " + slug);
      CS.data = null; toast("Subject added · live in about 2 minutes"); render();
    } catch (e) { toast("Could not add it: " + e.message); }
  }

  /* ---------------- COMMAND BAR (CEO): plain-word commands that act straight away ---------------- */
  async function runCommand(raw) {
    var t = raw.trim(), lo = t.toLowerCase(), m, data = await statusData(), subs = data.subjects, plan = null;
    if ((m = lo.match(/^(hide|show)\s+(.+?)\s+chapter\s+(\d+)$/)) || (m = lo.match(/^(hide|show)\s+chapter\s+(\d+)\s+(?:of|in)\s+(.+)$/))) {
      var subjQ = /^\d+$/.test(m[2]) ? m[3] : m[2], num = /^\d+$/.test(m[2]) ? +m[2] : +m[3];
      var sx = findSubject(subjQ, subs), ch = sx && sx.live.find(function (c) { return c[0] === num; });
      if (ch) plan = [m[1] === "hide" ? "Hide" : "Show", "chapter " + num + " “" + ch[1] + "” of " + sx.name, function () { return setHidden("chapter", sx.slug + "/" + ch[2], m[1] === "hide"); }];
    } else if ((m = lo.match(/^(hide|show)\s+(.+)$/))) {
      var d = findDept(m[2].replace(/\bdepartment\b/, "").trim());
      if (d) plan = [m[1] === "hide" ? "Hide" : "Show", "the whole " + DEPTS[d] + " department", function () { return setHidden("dept", d, m[1] === "hide"); }];
      else { var s1 = findSubject(m[2], subs); if (s1) plan = [m[1] === "hide" ? "Hide" : "Show", "the subject " + s1.name, function () { return setHidden("subject", s1.slug, m[1] === "hide"); }]; }
    } else if ((m = lo.match(/^(?:next|build next|make next)\s*:?\s+(.+)$/))) {
      var s2 = findSubject(m[1], subs);
      if (s2) plan = ["Build next", s2.name + " (moves to the front of the builder's line)", function () { return editPrio(function (a) { a = a.filter(function (x) { return x !== s2.slug; }); a.unshift(s2.slug); return a; }, "build " + s2.slug + " next"); }];
    } else if ((m = t.match(/^urgent\s*:?\s+(.+)$/i))) {
      plan = ["Urgent order", m[1], function () { return order("urgent", m[1], { urgent: true }).then(receipt); }];
    } else if ((m = t.match(/^news\s*:?\s+(.+?)(?:\s+(https:\/\/\S+))?$/i))) {
      var nt = m[1], nu = m[2] || "";
      plan = ["Add to the news strip (3 days)", nt + (nu ? " → " + nu : ""), function () { var until = new Date(Date.now() + 3 * 864e5).toISOString().slice(0, 10); return editJSON(SITE, "content/ticker.json", [], function (a) { a.unshift({ kind: "news", text: nt, url: nu, until: until }); return a; }, who() + " added a news strip item"); }];
    } else if ((m = t.match(/^notice\s*:?\s+(.+?)\s*\|\s*(.+)$/i))) {
      var tt = m[1], tx = m[2];
      plan = ["Post a notice", tt + ": " + tx, function () { return editJSON(SITE, "content/notices.json", [], function (a) { a.unshift({ id: slugify(tt) + "-" + Date.now().toString(36), date: new Date().toISOString().slice(0, 10), title: tt, text: tx }); return a; }, who() + " posted a notice"); }];
    } else if ((m = lo.match(/^pause(?:\s+builder)?(?:\s+(?:for\s+)?(\d+)\s*days?)?$/))) {
      var n = Math.min(30, Math.max(1, +(m[1] || 1))), until2 = new Date(Date.now() + n * 864e5).toISOString();
      plan = ["Pause automatic runs", "for " + n + " day" + (n > 1 ? "s" : "") + ", until " + fmt(until2), function () { return setState(function (s0) { s0.stop = true; s0.stopBy = "CEO (command)"; s0.stopAt = nowISO(); s0.stopUntil = until2; }, "Pause " + n + " days"); }];
    } else if (/^(resume|start builder|unpause)$/.test(lo)) {
      plan = ["Resume automatic runs", "the builder starts again at its next run", function () { return setState(function (s0) { s0.stop = false; s0.stopUntil = ""; }, "Resume"); }];
    }
    if (!plan) plan = ["Send as an order", "I didn't recognise this as a command, so the builder will read it at its next run: “" + t + "”", function () { return order("order", t).then(receipt); }];
    if (!(await confirmBox(plan[0] + "?", plan[1], "Do it"))) return false;
    await plan[2](); toast("Done ✓ Live on the site in about 2 minutes"); CS.data = null; return true;
  }
  function commandBar() {
    var inp = h("input", { placeholder: "Type a command… e.g. hide MBBS · next Class 12 Geography", "aria-label": "Command", autocomplete: "off" });
    var go = async function () { var v = inp.value.trim(); if (!v) return; try { if (await runCommand(v)) inp.value = ""; } catch (e) { toast("Could not do it: " + e.message); } };
    inp.addEventListener("keydown", function (e) { if (e.key === "Enter") go(); });
    var help = h("details", { class: "cmd-help" }, [h("summary", { text: "What can I type?" }), h("ul", {}, [
      "hide MBBS · show MBBS (whole department)", "hide Class 12 Physics · show Class 12 Physics", "hide Class 12 History chapter 2",
      "next Class 12 Geography (builder does it next)", "urgent: fix the date in History chapter 5", "news: CBSE date sheet out https://cbse.gov.in",
      "notice: Holiday | No new notes on 25 Dec", "pause 2 days · resume"].map(function (x) { return h("li", { text: x }); }))]);
    return h("div", { class: "card cmd" }, [h("div", { class: "cmd-row" }, [iconEl("bolt", "cmd-ic"), inp,
      btn("", "Speak", "", function () { dictate(inp); }, { "aria-label": "Speak a command" }), btn("primary", "Go", "", go)]), help]);
  }

  /* ---------------- GROWTH STATS ---------------- */
  function growthCard() {
    var box = h("div", { class: "card growth" }, [h("p", { class: "soft", text: "Loading growth…" })]);
    (async function () {
      try {
        var data = await statusData(), subs = await loadSubjects();
        var total = data.subjects.reduce(function (a, x) { return a + x.live.length; }, 0);
        var done = data.subjects.filter(function (x) { return x.status === "complete"; }).length;
        var week = subs.filter(function (x) { return x.done && Date.now() - new Date(x.done) < 7 * 864e5; }).length;
        var since = new Date(Date.now() - 13 * 864e5); since.setHours(0, 0, 0, 0);
        var cs = await gh("/repos/" + SITE + "/commits?path=content/chapters&per_page=100&since=" + since.toISOString());
        var days = []; for (var i = 13; i >= 0; i--) { var d0 = new Date(Date.now() - i * 864e5); days.push({ k: d0.toLocaleDateString("en-CA", { timeZone: "Asia/Kolkata" }), l: d0.toLocaleDateString("en-IN", { day: "numeric", timeZone: "Asia/Kolkata" }), n: 0 }); }
        cs.forEach(function (c) { var msg = c.commit.message; if (!/^Chapters?:|^Class 12 History ch/.test(msg)) return; var k = new Date(c.commit.author.date).toLocaleDateString("en-CA", { timeZone: "Asia/Kolkata" }); var dd = days.find(function (x) { return x.k === k; }); if (dd) dd.n++; });
        var max = Math.max(1, Math.max.apply(null, days.map(function (x) { return x.n; })));
        box.textContent = "";
        box.append(h("div", { class: "g-tiles" }, [
          h("div", {}, [h("b", { text: String(total) }), h("span", { text: "chapters live" })]),
          h("div", {}, [h("b", { text: String(done) }), h("span", { text: "subjects complete" })]),
          h("div", {}, [h("b", { text: String(week) }), h("span", { text: "finished this week" })])]),
          h("p", { class: "g-cap", text: "Chapter uploads per day · last 14 days" }),
          h("div", { class: "g-bars" }, days.map(function (x) { return h("div", { class: "g-col", title: x.k + ": " + x.n }, [h("small", { text: x.n ? String(x.n) : "" }), h("i", { style: "height:" + Math.max(3, x.n / max * 100) + "%" }), h("em", { text: x.l })]); })));
      } catch (e) { box.textContent = ""; box.append(h("p", { class: "err", text: "Could not load growth: " + e.message })); }
    })();
    return box;
  }

  /* ---------------- CONTENT: departments → subjects → chapter names ---------------- */
  var CS = { data: null, dept: "", subj: "" };
  async function loadStatus() {
    var raw = await gh("/repos/" + SITE + "/contents/content-status.json?ref=main", { accept: "application/vnd.github.raw+json" });
    return typeof raw === "string" ? JSON.parse(raw) : raw;
  }
  var ST = { complete: ["✅ Complete", "b-done"], progress: ["✍️ In progress", "b-wait"], upcoming: ["🔜 Upcoming", "b-plan"] };
  function liveCount(x) { return x.live.length; }
  async function viewContent() {
    var box = h("div", {}, [h("p", { class: "soft", text: "Loading…" })]);
    app.append(box);
    try { if (!CS.data) CS.data = await loadStatus(); }
    catch (e) { box.textContent = ""; box.append(h("p", { class: "err", text: "Could not load: " + e.message }), btn("", "Try again", "फिर कोशिश करें", function () { render(); })); return; }
    box.textContent = "";
    var all = CS.data.subjects, hd = CS.data.hidden_depts || [], ceo = !boss();
    function hiddenTag(on) { return on ? h("span", { class: "badge b-bad", text: "Hidden" }) : null; }
    async function act(fn, ok) { try { await fn(); toast(ok + " · live in about 2 minutes"); render(); } catch (e) { toast("Could not do it: " + e.message); } }
    function back(fn, en, hi) { return btn("", "← " + en, "← " + hi, fn); }
    function refresh() { CS.data = null; render(); }
    var upd = h("p", { class: "soft", text: "Updated " + fmt(CS.data.updated) + " · updates after every upload" });
    if (!CS.dept) {
      box.append(h("h1", {}, L("Content", "सामग्री")), upd,
        h("p", { class: "soft" }, L("Tap a department to see its subjects and chapters.", "विषय और अध्याय देखने के लिए विभाग पर टैप करें।")));
      Object.keys(DEPTS).forEach(function (d) {
        var l = all.filter(function (x) { return x.dept === d; });
        var c = l.filter(function (x) { return x.status === "complete"; }).length, p = l.filter(function (x) { return x.status === "progress"; }).length;
        var ch = l.reduce(function (a, x) { return a + liveCount(x); }, 0);
        box.append(h("button", { type: "button", class: "card dept cs-row", on: { click: function () { CS.dept = d; render(); } } }, [
          h("div", { class: "row", style: "justify-content:space-between" }, [h("b", { class: "dname" }, [iconEl(DEPTICON[d], "dep"), DEPTS[d]]), h("span", { class: "row", style: "gap:8px" }, [hiddenTag(hd.indexOf(d) >= 0), h("span", { class: "soft", text: "›" })])]),
          h("p", { class: "soft", text: l.length + " subjects · ✅ " + c + " complete · ✍️ " + p + " in progress · 🔜 " + (l.length - c - p) + " upcoming" }),
          h("p", { class: "soft", text: "📖 " + ch + " chapters live" })]));
      });
      box.append(btn("", "↻ Refresh", "↻ ताज़ा करें", refresh));
      return;
    }
    if (!CS.subj) {
      var l = all.filter(function (x) { return x.dept === CS.dept; });
      var rank = { progress: 0, complete: 1, upcoming: 2 };
      l.sort(function (a, b) { return rank[a.status] - rank[b.status] || (a.queue || 999) - (b.queue || 999); });
      var dh = hd.indexOf(CS.dept) >= 0;
      box.append(back(function () { CS.dept = ""; render(); }, "Departments", "विभाग"), h("h1", { text: DEPTS[CS.dept] }), upd);
      if (ceo) box.append(h("div", { class: "card tools" }, [h("b", { text: "Department tools" }), h("p", { class: "soft", text: dh ? "This department is HIDDEN from the website." : "This department is visible on the website." }),
        h("div", { class: "row" }, [
          btn(dh ? "ok" : "warn", dh ? "Show this department" : "Hide this department", "", async function () {
            if (!(await confirmBox((dh ? "Show " : "Hide ") + DEPTS[CS.dept] + "?", dh ? "It comes back on the website with all its subjects." : "The whole department disappears from the website. Nothing is deleted; you can show it again.", dh ? "Show" : "Hide"))) return;
            act(function () { return setHidden("dept", CS.dept, !dh); }, dh ? "Department shown" : "Department hidden");
          }),
          btn("", "Add a subject", "", async function () { addSubject(CS.dept); })])]));
      l.forEach(function (x) {
        var s = ST[x.status], n = liveCount(x);
        var info = x.status === "upcoming" ? (x.queue ? "#" + x.queue + " in the builder's line" : "Waiting in line") : n + (x.total ? " of " + x.total : "") + " chapters live";
        box.append(h("button", { type: "button", class: "card cs-row", on: { click: function () { CS.subj = x.slug; render(); } } }, [
          h("div", { class: "row", style: "justify-content:space-between;gap:8px" }, [h("b", { text: x.name }), h("span", { class: "row", style: "gap:6px" }, [hiddenTag(x.hidden), h("span", { class: "badge " + s[1], text: s[0] })])]),
          h("p", { class: "soft", text: info + (x.working ? " · 🛠 builder working on it now" : "") })]));
      });
      return;
    }
    var x = all.find(function (y) { return y.slug === CS.subj; });
    box.append(back(function () { CS.subj = ""; render(); }, DEPTS[CS.dept], "वापस"), h("h1", { text: x.name }),
      h("p", { class: "row", style: "gap:8px" }, [h("span", { class: "badge " + ST[x.status][1], text: ST[x.status][0] }), hiddenTag(x.hidden), x.working ? h("span", { class: "soft", text: "🛠 builder working on it now" }) : null]));
    if (ceo) box.append(h("div", { class: "card tools" }, [h("b", { text: "Subject tools" }), h("div", { class: "row", style: "margin-top:10px" }, [
      btn(x.hidden ? "ok" : "warn", x.hidden ? "Show subject" : "Hide subject", "", async function () {
        if (!(await confirmBox((x.hidden ? "Show " : "Hide ") + x.name + "?", x.hidden ? "It comes back on the website." : "It disappears from the website. Nothing is deleted.", x.hidden ? "Show" : "Hide"))) return;
        act(function () { return setHidden("subject", x.slug, !x.hidden); }, x.hidden ? "Subject shown" : "Subject hidden");
      }),
      btn("", "Rename", "", async function () {
        var v = await form("Rename subject", [{ label: "New name", value: x.name, max: "80" }], "Rename"); if (!v || v[0].length < 3) return;
        act(function () { return editCfg(function (c) { c.subjects.forEach(function (y) { if (y.slug === x.slug) y.name = v[0]; }); }, "rename " + x.slug); }, "Renamed");
      }),
      btn("", "Coming-on date", "", async function () {
        var v = await form("When is it coming?", [{ label: "Shown on the subject page, e.g. “by 1 Feb 2027” (leave empty to remove)", value: "", max: "40" }], "Save"); if (!v) return;
        act(function () { return editCfg(function (c) { c.subjects.forEach(function (y) { if (y.slug === x.slug) { if (v[0]) y.eta = v[0]; else delete y.eta; } }); }, "date for " + x.slug); }, "Date saved");
      }),
      x.status !== "complete" ? btn("", "Build it next", "", async function () {
        act(function () { return editPrio(function (a) { a = a.filter(function (z) { return z !== x.slug; }); a.unshift(x.slug); return a; }, "build " + x.slug + " next"); }, "It's next in the builder's line");
      }) : null])]));
    var list = h("div", { class: "card" });
    if (x.live.length) list.append(h("h2", {}, L("✅ Live chapters (" + x.live.length + ")", "✅ प्रकाशित अध्याय")));
    x.live.forEach(function (c) {
      var hid = !!c[3];
      list.append(h("div", { class: "cs-ch" + (hid ? " hid" : "") }, [h("span", { text: c[0] + ". " + c[1] + (hid ? "  (hidden)" : "") }),
        h("span", { class: "row", style: "gap:10px;flex:none" }, [
          hid ? null : h("a", { href: SITE_URL + "subjects/" + x.slug + "/" + c[2] + "/", target: "_blank", rel: "noopener", text: "Open ↗" }),
          ceo ? h("button", { type: "button", class: "mini", on: { click: async function () {
            if (!(await confirmBox((hid ? "Show" : "Hide") + " chapter " + c[0] + "?", c[1], hid ? "Show" : "Hide"))) return;
            act(function () { return setHidden("chapter", x.slug + "/" + c[2], !hid); }, hid ? "Chapter shown" : "Chapter hidden");
          } } }, [hid ? "Show" : "Hide"]) : null])]));
    });
    if (x.upcoming.length) {
      list.append(h("h2", {}, L("🔜 Upcoming chapters (" + x.upcoming.length + ")", "🔜 आने वाले अध्याय")));
      x.upcoming.forEach(function (t, i) { list.append(h("div", { class: "cs-ch up" }, [h("span", { text: (x.live.length + i + 1) + ". " + t })])); });
      list.append(h("p", { class: "soft", text: "Names from the official NCERT/CBSE 2025–26 syllabus. The builder checks the syllabus again before writing." }));
    } else if (x.status !== "complete") {
      list.append(h("p", { class: "soft" }, L("🔜 Chapter list coming: it's added when the builder starts this subject.", "🔜 अध्यायों की सूची तब आएगी जब यह विषय शुरू होगा।")));
    }
    box.append(list);
  }

  /* ---------------- ADD CONTENT ---------------- */
  async function viewAdd() {
    var subs = await loadSubjects().catch(function () { return []; });
    var dept = h("select", { "aria-label": "Department" }, Object.keys(DEPTS).map(function (k) { return h("option", { value: k, text: DEPTS[k] }); }));
    var subj = h("select", { "aria-label": "Subject" });
    function fill() { subj.textContent = ""; subs.filter(function (s) { return s.dept === dept.value; }).forEach(function (s) { subj.appendChild(h("option", { value: s.slug, text: s.name })); }); }
    dept.addEventListener("change", fill); fill();
    var kind = h("select", { "aria-label": "Kind" }, [h("option", { value: "note", text: "Notes" }), h("option", { value: "question", text: "Important questions" })]);
    var title = h("input", { maxlength: "120", placeholder: "e.g. The Revolt of 1857: causes and results" });
    var topic = h("input", { maxlength: "80", placeholder: "Short topic (optional)" });
    var body = h("textarea", { placeholder: "Write or paste your notes here. Use ## for headings and - for points." });
    var mic = btn("", "🎤 Speak", "🎤 बोलिए", function () { dictate(body); });
    var errEl = h("p", { class: "err", role: "alert" });
    function step(n, t, kids) { return h("div", { class: "card step" }, [h("div", { class: "step-h" }, [h("span", { class: "step-n", text: String(n) }), h("b", { text: t })])].concat(kids)); }
    app.append(head("plus", "Add content", "Goes live on the website in about 2 minutes, marked as added by " + who() + "."),
      h("div", { class: "steps", "aria-hidden": "true" }, [h("span", { text: "1 Where" }), h("i"), h("span", { text: "2 What" }), h("i"), h("span", { text: "3 Write" })]),
      step(1, "Where does it go?", [h("label", { text: "Department" }), dept, h("label", { text: "Subject / stream" }), subj, h("label", { text: "Type" }), kind]),
      step(2, "What is it about?", [h("label", { text: "Title" }), title, h("label", { text: "Topic" }), topic]),
      step(3, "Write it", [body, h("div", { class: "row", style: "margin-top:10px" }, [mic])]), errEl,
      btn("primary big", "Publish to the website", "वेबसाइट पर आकाशित करें", async function () {
        errEl.textContent = "";
        var t = title.value.replace(/[\r\n]+/g, " ").trim(), b = body.value.trim();
        if (t.length < 5) { errEl.textContent = "Add a title (at least 5 letters)."; return; }
        if (b.length < 150) { errEl.textContent = "Write a little more (at least 150 characters)."; return; }
        if (/(\b\d{10}\b|@[a-z0-9.-]+\.[a-z]{2,})/i.test(b)) { errEl.textContent = "Remove phone numbers and email addresses: no personal data on the site."; return; }
        if (!(await confirmBox("Publish this?", "“" + t + "” will be live on the website in about 2 minutes.", "Publish"))) return;
        var s = subs.find(function (x) { return x.slug === subj.value; }), exam = s ? s.dept : "upsc";
        var d = new Date(), stamp = d.toISOString().slice(0, 16).replace(/[-:T]/g, "");
        var fm = "---\ntitle: " + t.replace(/:/g, " -") + "\nkind: " + kind.value + "\nexam: " + exam + "\nsubject: " + subj.value + "\ntopic: " + (topic.value.replace(/[\r\n:]+/g, " ").trim() || t.replace(/:/g, " -")) +
                 "\ntags: Added by " + who() + "\ndate: " + d.toISOString().slice(0, 10) + "\n---\n" + b.replace(/^---$/gm, "***") + "\n";
        try { await putFile(SITE, "content/entries/" + slugify(subj.value + "-" + t) + "-" + stamp + ".md", fm, who() + " added: " + t); toast("Published! Live in about 2 minutes ✅"); title.value = body.value = topic.value = ""; }
        catch (e) { errEl.textContent = "Could not publish: " + e.message; }
      }));
  }

  function dictate(target) {
    var R = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!R) { toast("Voice typing is not available in this browser. Use your keyboard's 🎤 button."); return; }
    var r = new R(); r.lang = "en-IN"; r.interimResults = false;
    r.onresult = function (e) { target.value = (target.value ? target.value + " " : "") + e.results[0][0].transcript; };
    r.onerror = function () { toast("Could not hear you. Try again."); };
    r.start(); toast("Listening… speak now 🎤");
  }

  /* ---------------- ORDERS + quick actions ---------------- */
  async function viewOrders() {
    var subs = await loadSubjects().catch(function () { return []; });
    var text = h("textarea", { placeholder: "e.g. Fix the date of Ajatashatru's reign in Ancient History chapter 5" });
    var errEl = h("p", { class: "err", role: "alert" });
    var urg = h("input", { type: "checkbox", id: "urg" });
    var SEG = [["order", "Order", "wrench"], ["news", "News & Notice", "news"], ["jobs", "Jobs", "bolt"]].concat(boss() ? [] : [["reviews", "Reviews", "spark"]]).concat([["history", "History", "clock"]]);
    var panes = {}; SEG.forEach(function (x) { panes[x[0]] = h("div", { class: "pane" }); });
    S.otab = S.otab || "order";
    var seg = h("div", { class: "seg", role: "tablist" });
    function showPane(k) { S.otab = k; SEG.forEach(function (x) { panes[x[0]].hidden = x[0] !== k; }); Array.prototype.forEach.call(seg.children, function (b, i) { b.className = SEG[i][0] === k ? "on" : ""; b.setAttribute("aria-selected", SEG[i][0] === k); }); }
    SEG.forEach(function (x) { seg.appendChild(h("button", { type: "button", role: "tab", on: { click: function () { showPane(x[0]); } } }, [iconEl(x[2]), x[1]])); });
    var realAppend = app.append.bind(app), cur = "order";
    var app_ = { append: function () { panes[cur].append.apply(panes[cur], arguments); } };
    realAppend(head("wrench", "Orders", "Done by the builder on its next run (within 3 hours). You get a message when it's done."), seg);
    SEG.forEach(function (x) { realAppend(panes[x[0]]); });
    app_.append(h("div", { class: "card" }, [h("label", {}, L("Give an order", "आदेश दीजिए")), text, h("div", { class: "row", style: "margin-top:8px" }, [
        btn("", "🎤 Speak", "🎤 बोलिए", function () { dictate(text); }),
        btn("primary", "Send order", "आदेश भेजें", async function () {
          errEl.textContent = ""; var t = text.value.trim();
          if (t.length < 8) { errEl.textContent = "Write the order first."; return; }
          var u_ = urg.checked && !boss();
          if (!(await confirmBox((u_ ? "Send this URGENT order?" : "Send this order?"), t + (u_ ? "\n\nThe builder does it first at its next run." : ""), "Send"))) return;
          try { var it = await order(u_ ? "urgent" : "order", t, u_ ? { urgent: true } : {}); text.value = ""; urg.checked = false; await receipt(it); loadQueue(); } catch (e) { errEl.textContent = e.message; }
        })]), boss() ? null : h("label", { class: "urg", for: "urg" }, [urg, iconEl("bolt"), "Urgent: the builder does this first"]), errEl]));

    /* quick actions */
    cur = "news";
    var news = h("input", { maxlength: "150", placeholder: "Headline (one line)" }), newsUrl = h("input", { placeholder: "Official link (https://…) or leave empty" }), newsDays = h("input", { type: "number", min: "1", max: "30", value: "3" });
    var nTitle = h("input", { maxlength: "60", placeholder: "Notice title" }), nText = h("textarea", { style: "min-height:90px", maxlength: "300", placeholder: "Notice text" });
    var e2 = h("p", { class: "err", role: "alert" });
    app_.append(h("h2", {}, L("📰 News strip", "📰 न्यूज़ पट्टी")), h("div", { class: "card" }, [news, h("label", { text: "Link" }), newsUrl, h("label", { text: "Show for how many days" }), newsDays,
      btn("primary", "Add to the news strip", "न्यूज़ पट्टी में जोड़ें", async function () {
        e2.textContent = ""; var t = news.value.trim(), u = newsUrl.value.trim(), days = Math.min(30, Math.max(1, +newsDays.value || 3));
        if (t.length < 8) { e2.textContent = "Write the headline."; return; }
        if (u && !/^https:\/\/[^\s]+$/.test(u)) { e2.textContent = "The link must start with https://"; return; }
        if (!(await confirmBox("Add this headline?", t, "Add"))) return;
        var until = new Date(Date.now() + days * 864e5).toISOString().slice(0, 10);
        try { await editJSON(SITE, "content/ticker.json", [], function (a) { a.unshift({ kind: "news", text: t, url: u, until: until }); return a; }, who() + " added a news strip item"); toast("Added. Live in about 2 minutes ✅"); news.value = newsUrl.value = ""; }
        catch (e) { e2.textContent = e.message; }
      })]),
      h("h2", {}, L("🔔 Notice", "🔔 सूचना")), h("div", { class: "card" }, [nTitle, h("label", { text: "Text" }), nText,
      btn("primary", "Post notice", "सूचना लगाएँ", async function () {
        e2.textContent = ""; var t = nTitle.value.trim(), x = nText.value.trim();
        if (t.length < 4 || x.length < 10) { e2.textContent = "Write a title and some text."; return; }
        if (!(await confirmBox("Post this notice?", t + ": " + x, "Post"))) return;
        try { await editJSON(SITE, "content/notices.json", [], function (a) { a.unshift({ id: slugify(t) + "-" + Date.now().toString(36), date: new Date().toISOString().slice(0, 10), title: t, text: x }); return a; }, who() + " posted a notice"); toast("Posted. Live in about 2 minutes ✅"); nTitle.value = nText.value = ""; }
        catch (e) { e2.textContent = e.message; }
      })]), e2);
    if (!boss()) {
      var live = h("div", { class: "card" }, [h("p", { class: "soft", text: "Loading…" })]);
      app_.append(h("h2", { text: "Live on the site now" }), live);
      (async function loadLive() {
        try {
          var tk = await getFile(SITE, "content/ticker.json"), nt = await getFile(SITE, "content/notices.json");
          var items = tk.text ? JSON.parse(tk.text) : [], notes = nt.text ? JSON.parse(nt.text) : [];
          live.textContent = "";
          live.append(h("b", { text: "News strip (" + items.length + ")" }));
          items.forEach(function (it, i) {
            live.append(h("div", { class: "mgr" }, [h("div", {}, [it.text, h("small", { text: (it.kind === "new" ? "Site update" : "News") + (it.until ? " · until " + it.until : "") })]),
              h("span", { class: "row", style: "gap:6px;flex:none" }, [
                h("button", { type: "button", class: "mini", on: { click: async function () {
                  var v = await form("Edit news item", [{ label: "Text", value: it.text, long: true, max: "200" }, { label: "Link", value: it.url || "", max: "300" }, { label: "Show until (YYYY-MM-DD)", value: it.until || "", max: "10" }], "Save");
                  if (!v || v[0].length < 5) return;
                  try { await editJSON(SITE, "content/ticker.json", [], function (a) { var k = a.findIndex(function (z) { return z.text === it.text; }); if (k >= 0) { a[k].text = v[0]; a[k].url = v[1]; if (v[2]) a[k].until = v[2]; else delete a[k].until; } return a; }, who() + " edited a news strip item"); toast("Saved · live in about 2 minutes"); loadLive(); } catch (e) { toast(e.message); }
                } } }, ["Edit"]),
                h("button", { type: "button", class: "mini bad", on: { click: async function () {
                  if (!(await confirmBox("Remove this news item?", it.text, "Remove", "danger"))) return;
                  try { await editJSON(SITE, "content/ticker.json", [], function (a) { return a.filter(function (z) { return z.text !== it.text; }); }, who() + " removed a news strip item"); toast("Removed · live in about 2 minutes"); loadLive(); } catch (e) { toast(e.message); }
                } } }, ["Remove"])])]));
          });
          live.append(h("b", { style: "display:block;margin-top:16px", text: "Notices (" + notes.length + ")" }));
          notes.forEach(function (it) {
            live.append(h("div", { class: "mgr" }, [h("div", {}, [it.title, h("small", { text: (it.date || "") + " · " + (it.text || "").slice(0, 80) })]),
              h("button", { type: "button", class: "mini bad", on: { click: async function () {
                if (!(await confirmBox("Remove this notice?", it.title, "Remove", "danger"))) return;
                try { await editJSON(SITE, "content/notices.json", [], function (a) { return a.filter(function (z) { return z.id !== it.id; }); }, who() + " removed a notice"); toast("Removed · live in about 2 minutes"); loadLive(); } catch (e) { toast(e.message); }
              } } }, ["Remove"])]));
          });
        } catch (e) { live.textContent = ""; live.append(h("p", { class: "err", text: e.message })); }
      })();
    }

    /* priority */
    cur = "jobs";
    if (boss()) {
    var pSel = h("select", { "aria-label": "Subject to build next" }, subs.filter(function (s) { return !s.ch; }).map(function (s) { return h("option", { value: s.slug, text: DEPTS[s.dept] + " · " + s.name }); }));
    app_.append(h("h2", {}, L("🎯 Build this subject next", "🎯 यह विषय अगला बनाओ")), h("div", { class: "card" }, [pSel, h("div", { style: "margin-top:8px" }, [btn("primary", "Make it next", "अगला बनाओ", async function () {
      if (!(await confirmBox("Make this next?", pSel.options[pSel.selectedIndex].text, "Yes"))) return;
      try { await editJSON(SITE, "ops/priority.json", [], function (a) { a = a.filter(function (x) { return x !== pSel.value; }); a.unshift(pSel.value); return a; }, who() + ": build " + pSel.value + " next"); toast("Done. It will be built next ✅"); }
      catch (e) { toast(e.message); }
    })])]));

    } else {
      var qbox = h("div", { class: "card" }, [h("p", { class: "soft", text: "Loading the builder's line…" })]);
      app_.append(h("h2", { text: "Builder's line" }), qbox);
      (async function () {
        try {
          var pf = await getFile(SITE, "ops/priority.json"), line = pf.text ? JSON.parse(pf.text) : [], dirty = false;
          var name = {}; subs.forEach(function (x) { name[x.slug] = x; });
          var saveB = btn("primary", "Save the new line", "", async function () {
            if (!(await confirmBox("Save the builder's line?", "The builder follows this order from its next run. Unfinished subjects are always finished first.", "Save"))) return;
            try { await editJSON(SITE, "ops/priority.json", [], function () { return line.slice(); }, who() + ": reordered the builder's line"); dirty = false; draw(); toast("Saved ✓ The builder follows the new line"); } catch (e) { toast(e.message); }
          });
          var addSel = h("select", { "aria-label": "Add a subject to the line" }, subs.filter(function (x) { return !x.ch; }).map(function (x) { return h("option", { value: x.slug, text: DEPTS[x.dept] + " · " + x.name }); }));
          function mv(i, d) { var j = i + d; if (j < 0 || j >= line.length) return; var t0 = line[i]; line[i] = line[j]; line[j] = t0; dirty = true; draw(); }
          function draw() {
            qbox.textContent = "";
            qbox.append(h("p", { class: "soft", text: "The builder writes subjects in this order (" + line.length + " in line). Unfinished subjects are always completed first." }));
            var ol = h("div", { class: "qlist" });
            line.forEach(function (sl, i) {
              var sx = name[sl];
              ol.append(h("div", { class: "qrow" + (i === 0 ? " first" : "") }, [h("span", { class: "qn", text: String(i + 1) }),
                h("span", { class: "qt", text: sx ? sx.name : sl }), h("span", { class: "row", style: "gap:4px;flex:none" }, [
                  h("button", { type: "button", class: "mini", "aria-label": "Move up", disabled: i === 0 ? true : false, on: { click: function () { mv(i, -1); } } }, ["↑"]),
                  h("button", { type: "button", class: "mini", "aria-label": "Move down", disabled: i === line.length - 1 ? true : false, on: { click: function () { mv(i, 1); } } }, ["↓"]),
                  h("button", { type: "button", class: "mini", "aria-label": "Move to the top", on: { click: function () { line.splice(i, 1); line.unshift(sl); dirty = true; draw(); } } }, ["Top"]),
                  h("button", { type: "button", class: "mini bad", "aria-label": "Remove from the line", on: { click: function () { line.splice(i, 1); dirty = true; draw(); } } }, ["✕"])])]));
            });
            qbox.append(ol, h("label", { text: "Add a subject to the line" }), addSel,
              h("div", { class: "row", style: "margin-top:8px" }, [
                btn("", "Add at the top", "", function () { line = line.filter(function (z) { return z !== addSel.value; }); line.unshift(addSel.value); dirty = true; draw(); }),
                btn("", "Add at the end", "", function () { line = line.filter(function (z) { return z !== addSel.value; }); line.push(addSel.value); dirty = true; draw(); })]));
            if (dirty) qbox.append(h("div", { style: "margin-top:12px" }, [saveB]));
          }
          draw();
        } catch (e) { qbox.textContent = ""; qbox.append(h("p", { class: "err", text: e.message })); }
      })();
    }

    /* one-tap jobs */
    var jobs = [["quiz", "🧩 Make tomorrow's quiz on a topic", "🧩 कल का क्विज़"], ["hide", "🙈 Hide a subject/chapter (say which)", "🙈 कुछ छुपाओ"], ["show", "👁 Show it again", "👁 फिर दिखाओ"],
                ["health", "🩺 Site health check", "🩺 साइट जाँच"], ["backup", "💾 Backup to Drive", "💾 बैकअप"], ["demand", "📡 What students want most", "📡 छात्रों की माँग"],
                ["quality", "🧪 Quality check a subject", "🧪 गुणवत्ता जाँच"], ["launch", "📣 Launch kit for a new subject", "📣 आचार सामग्री"], ["new_department", "➕ Propose a new department", "➕ नया विभाग"]];
    if (!boss()) jobs.push(["undo", "↩️ Undo the last change", ""], ["boost", "🚀 Boost mode (faster for N days)", ""], ["speed", "⏱ Change builder speed", ""]);
    var jt = h("input", { placeholder: "Details (which subject, topic, how many days…)" });
    var grid = h("div", { class: "grid" });
    jobs.forEach(function (j) {
      grid.appendChild(btn("", j[1], j[2], async function () {
        if (!(await confirmBox(j[1] + "?", jt.value || "No extra details.", "Send"))) return;
        try { var it2 = await order(j[0], jt.value.trim()); jt.value = ""; await receipt(it2); loadQueue(); } catch (e) { toast(e.message); }
      }));
    });
    app_.append(h("h2", {}, L("⚡ One-tap jobs", "⚡ एक टैप काम")), h("div", { class: "card" }, [jt, h("div", { style: "height:10px" }), grid]));
    if (!boss()) {
      cur = "reviews";
      var rv = h("div", {}, [h("p", { class: "soft", text: "Loading reviews…" })]);
      app_.append(rv);
      var WORDS = ["Curious", "Brave", "Bright", "Calm", "Clever", "Swift", "Keen", "Bold", "Wise", "Lucky"], ANIM = ["Comet", "Eagle", "Tiger", "Owl", "Falcon", "Lotus", "Panda", "Star", "River", "Peak"];
      function uname() { return WORDS[Math.floor(Math.random() * 10)] + ANIM[Math.floor(Math.random() * 10)] + (10 + Math.floor(Math.random() * 90)); }
      function stars(n) { return "★★★★★".slice(0, n) + "☆☆☆☆☆".slice(0, 5 - n); }
      (async function loadReviews() {
        try {
          var hf = await getFile(ADMIN, "admin/held-reviews.json"), held = hf.text ? JSON.parse(hf.text) : [];
          var lf = await getFile(SITE, "content/reviews.json"), lv = lf.text ? JSON.parse(lf.text) : {};
          rv.textContent = "";
          var hc = h("div", { class: "card" }, [h("b", { text: "Held for you (" + held.length + ")" }), h("p", { class: "soft", text: "Low-star or complaining reviews wait here. Publish puts it on the site with a random study username." })]);
          if (!held.length) hc.append(h("p", { class: "soft", text: "Nothing held right now." }));
          held.forEach(function (r) {
            hc.append(h("div", { class: "mgr" }, [h("div", {}, [h("span", { class: "stars", text: stars(+r.rating || 0) }), " " + (r.text || ""), h("small", { text: (r.note || "") + (r.at ? " · " + fmt(r.at) : "") })]),
              h("span", { class: "row", style: "gap:6px;flex:none" }, [
                h("button", { type: "button", class: "mini", on: { click: async function () {
                  if (!(await confirmBox("Publish this review?", r.text, "Publish"))) return;
                  try {
                    await editJSON(SITE, "content/reviews.json", {}, function (o) { o.site = o.site || []; o.site.unshift({ name: r.username || uname(), rating: Math.max(1, Math.min(5, +r.rating || 3)), text: r.text, date: (r.at || nowISO()).slice(0, 10) }); return o; }, who() + " published a held review");
                    await editJSON(ADMIN, "admin/held-reviews.json", [], function (a) { return a.filter(function (z) { return !(z.at === r.at && z.text === r.text); }); }, who() + ": review published");
                    toast("Published · live in about 2 minutes"); loadReviews();
                  } catch (e) { toast(e.message); }
                } } }, ["Publish"]),
                h("button", { type: "button", class: "mini bad", on: { click: async function () {
                  if (!(await confirmBox("Delete this held review?", r.text, "Delete", "danger"))) return;
                  try { await editJSON(ADMIN, "admin/held-reviews.json", [], function (a) { return a.filter(function (z) { return !(z.at === r.at && z.text === r.text); }); }, who() + ": review dropped"); toast("Deleted"); loadReviews(); } catch (e) { toast(e.message); }
                } } }, ["Delete"])])]));
          });
          var lc = h("div", { class: "card" }, [h("b", { text: "Live on the site" })]);
          Object.keys(lv).filter(function (k) { return k[0] !== "_" && Array.isArray(lv[k]); }).forEach(function (k) {
            lv[k].forEach(function (r) {
              lc.append(h("div", { class: "mgr" }, [h("div", {}, [h("span", { class: "stars", text: stars(+r.rating || 0) }), " " + r.text, h("small", { text: r.name + " · " + (k === "site" ? "Feedback page" : k) + " · " + (r.date || "") })]),
                h("button", { type: "button", class: "mini bad", on: { click: async function () {
                  if (!(await confirmBox("Remove this review from the site?", r.text, "Remove", "danger"))) return;
                  try { await editJSON(SITE, "content/reviews.json", {}, function (o) { o[k] = (o[k] || []).filter(function (z) { return !(z.name === r.name && z.text === r.text); }); return o; }, who() + " removed a review"); toast("Removed · live in about 2 minutes"); loadReviews(); } catch (e) { toast(e.message); }
                } } }, ["Remove"])]));
            });
          });
          rv.append(hc, lc);
        } catch (e) { rv.textContent = ""; rv.append(h("p", { class: "err", text: e.message })); }
      })();
    }
    cur = "history";
    var q = h("div", { class: "log" }); app_.append(h("h2", {}, L("Your orders", "आपके आदेश")), h("div", { class: "card" }, [q]));
    async function loadQueue() {
      q.textContent = "";
      try {
        var ls = function (path) { return gh("/repos/" + ADMIN + "/contents/" + path + "?ref=main").catch(function (e) { if (e.status === 404) return []; throw e; }); };
        var parse = function (f) { var m = f.name.match(/^(\d+)-(\w+)-(.+)\.json$/); return m ? { f: f, ms: +m[1], by: m[2], type: m[3] } : null; };
        var waiting = (await ls("admin/orders")).filter(function (f) { return f.type === "file"; }).map(parse).filter(Boolean);
        var planned = (await ls("admin/orders/planned")).filter(function (f) { return f.type === "file"; }).map(parse).filter(Boolean);
        var lg = await getFile(ADMIN, "admin/log.json"); var arr = lg.text ? JSON.parse(lg.text) : [];
        var text = async function (o) { try { var t = await getFile(ADMIN, o.f.path); return (JSON.parse(t.text).text || o.type).slice(0, 110); } catch (e) { return o.type; } };
        var row = function (badge, cls, txt, when) { return h("div", { class: "ord" }, [h("span", { class: "badge " + cls, text: badge }), h("div", {}, [txt, h("small", { text: when })])]); };
        if (!waiting.length && !planned.length && !arr.length) q.append(h("p", { class: "soft", text: "No orders yet." }));
        for (var o of waiting.slice(-10).reverse()) q.append(row("📥 Received · waiting", "b-wait", await text(o), "sent " + fmt(o.ms) + " · next run about " + hhmm(nextRun(new Date()))));
        for (var p of planned.slice(-10).reverse()) q.append(row("📅 Planned", "b-plan", await text(p), "sent " + fmt(p.ms)));
        arr.slice(-10).reverse().forEach(function (x) { q.append(row(x.result === "failed" ? "⚠️ Problem" : x.result === "skipped" ? "⏭ Skipped" : "✅ Done", x.result === "failed" ? "b-bad" : "b-done", x.summary || x.type, x.at ? fmt(x.at) : "")); });
      } catch (e) { q.append(h("p", { class: "err", text: e.message })); }
    }
    showPane(S.otab);
    loadQueue();
  }

  /* ---------------- CONTROL: stop, exam mode, kill switch ---------------- */
  function viewControl() {
    var st = S.state;
    app.append(head("sliders", "Control", "Switch automatic work on or off, and manage access."));
    /* STOP */
    var sw = h("span", { class: "switch" + (st.stop ? "" : " on"), "aria-hidden": "true" }, [h("i")]);
    var stopCard = h("div", { class: "card ctl" }, [h("div", { class: "ctl-row" }, [h("div", {}, [h("b", { text: "Automatic runs" }), h("span", { class: "ctl-st " + (st.stop ? "off" : "on"), text: st.stop ? "OFF" : "ON" })]), sw]),
      h("p", { class: "soft", text: st.stop ? "Paused by " + (st.stopBy || "?") + " · " + (st.stopAt ? fmt(st.stopAt) : "") + (st.stopUntil ? " · resumes " + fmt(st.stopUntil) : "") : "Running normally." })]);
    if (!st.stop) stopCard.append(btn("warn big", "⏸ Switch OFF all automatic runs", "⏸ सारे ऑटोमैटिक काम रोकें", async function () {
      if (!(await confirmBox("Stop all automatic runs?", "The builder and nightly runs will do nothing until the CEO resumes them. The website stays online.", "STOP", "warn"))) return;
      await setState(function (s) { s.stop = true; s.stopBy = who(); s.stopAt = nowISO(); s.stopUntil = ""; }, "STOP"); toast("Stopped ⏸"); render();
    }));
    else if (!boss()) stopCard.append(btn("ok big", "Switch automatic runs back ON", "", async function () {
      if (!(await confirmBox("Resume?", "Automatic runs start again from the next scheduled time.", "Resume", "ok"))) return;
      await setState(function (s) { s.stop = false; s.stopUntil = ""; }, "Resume"); toast("Resumed ▶"); render();
    }));
    else stopCard.append(h("p", { class: "soft" }, L("Only the CEO can resume.", "दोबारा शुरू सिर्फ़ CEO कर सकते हैं।")));
    app.append(stopCard);
    /* exam mode (CEO) */
    if (!boss()) {
      var days = h("input", { type: "number", min: "1", max: "30", value: "3", "aria-label": "Days" });
      app.append(h("div", { class: "card ctl" }, [h("div", { class: "ctl-row" }, [h("div", {}, [h("b", { text: "Exam mode" }), h("span", { class: "ctl-st " + (st.stopBy === "CEO (exam mode)" && st.stop ? "on" : "off"), text: st.stopBy === "CEO (exam mode)" && st.stop ? "ON until " + fmt(st.stopUntil) : "OFF" })]), iconEl("book2", "big")]), h("p", { class: "soft", text: "Pause everything for some days; it restarts by itself." }), h("label", { text: "Days" }), days,
        h("div", { style: "margin-top:8px" }, [btn("primary", "Start exam mode", "", async function () {
          var n = Math.min(30, Math.max(1, +days.value || 3)), until = new Date(Date.now() + n * 864e5).toISOString();
          if (!(await confirmBox("Exam mode for " + n + " days?", "Automatic runs pause until " + fmt(until) + ", then restart on their own.", "Start"))) return;
          await setState(function (s) { s.stop = true; s.stopBy = "CEO (exam mode)"; s.stopAt = nowISO(); s.stopUntil = until; }, "Exam mode"); toast("Exam mode on 📖"); render();
        })])]));
    }
    /* KILL SWITCH */
    var kc = h("div", { class: "card nuke" }, [h("h2", { style: "margin-top:0" }, L("🔴 Kill switch", "🔴 किल स्विच")),
      h("p", { class: "soft" }, L(st.offline ? "The website is OFFLINE (by " + st.offlineBy + ", " + fmt(st.offlineAt) + ")." : "Takes the whole website offline in about a minute. Nothing is deleted; the CEO can bring it back exactly as it was.",
                                   st.offline ? "वेबसाइट बंद है।" : "पूरी वेबसाइट लगभग 1 मिनट में बंद हो जाएगी। कुछ भी डिलीट नहीं होगा।"))]);
    if (!st.offline) kc.append(btn("danger big", "🔴 Take the website offline", "🔴 वेबसाइट बंद करें", killSwitch));
    else if (!boss()) kc.append(btn("ok big", "🔁 Bring the website back online", "", bringBack));
    else kc.append(h("p", { class: "soft" }, L("Only the CEO can bring it back.", "वापस सिर्फ़ CEO चालू कर सकते हैं।")));
    /* team (CEO) */
    if (!boss()) app.append(viewTeam());
    app.append(h("h2", { text: "Emergency" }), kc);
    app.append(h("div", { class: "card" }, [h("p", { class: "soft", text: "Signed in on this device as " + who() + "." }), btn("", "Lock now", "लॉक करें", function () { S.token = ""; lockScreen(); })]));
  }

  async function killSwitch() {
    if (!(await confirmBox("Take the whole website offline?", "Every page will show “Aarambh is offline”. All automatic runs stop. Nothing is deleted.", "Take offline", "danger"))) return;
    try {
      toast("Taking the website offline…");
      var ref = await gh("/repos/" + SITE + "/git/ref/heads/main"), head = ref.object.sha;
      var commit = await gh("/repos/" + SITE + "/git/commits/" + head);
      var root = await gh("/repos/" + SITE + "/git/trees/" + commit.tree.sha);
      var keep = root.tree.filter(function (e) { return e.path === "control" || e.path === ".github" || e.path === "admin_app"; });
      var offline = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Aarambh is offline</title></head>' +
        '<body style="margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:#0a2540;color:#fff;font:18px system-ui,sans-serif;text-align:center;padding:24px"><div><h1 style="font-weight:300">Aarambh is offline</h1><p style="color:#a9c4e2">Please check back later.</p></div></body></html>';
      var blob = await gh("/repos/" + SITE + "/git/blobs", { method: "POST", body: { content: offline, encoding: "utf-8" } });
      var marker = await gh("/repos/" + SITE + "/git/blobs", { method: "POST", body: { content: JSON.stringify({ killedBy: who(), at: nowISO(), prevCommit: head }), encoding: "utf-8" } });
      var tree = await gh("/repos/" + SITE + "/git/trees", { method: "POST", body: { tree: keep.map(function (e) { return { path: e.path, mode: e.mode, type: e.type, sha: e.sha }; })
        .concat([{ path: "index.html", mode: "100644", type: "blob", sha: blob.sha }, { path: "404.html", mode: "100644", type: "blob", sha: blob.sha }, { path: "OFFLINE.json", mode: "100644", type: "blob", sha: marker.sha }]) } });
      var c = await gh("/repos/" + SITE + "/git/commits", { method: "POST", body: { message: "KILL SWITCH: website taken offline by " + who(), tree: tree.sha, parents: [head] } });
      await gh("/repos/" + SITE + "/git/refs/heads/main", { method: "PATCH", body: { sha: c.sha, force: false } });
      await setState(function (s) { s.offline = true; s.offlineBy = who(); s.offlineAt = nowISO(); s.prevCommit = head; s.stop = true; s.stopBy = who() + " (kill switch)"; s.stopAt = nowISO(); }, "KILL SWITCH");
      toast("The website is going offline 🔴"); render();
    } catch (e) { toast("Kill switch failed: " + e.message); }
  }
  async function bringBack() {
    if (!(await confirmBox("Bring the website back?", "Everything returns exactly as it was before the kill switch.", "Bring back", "ok"))) return;
    try {
      var prev = S.state.prevCommit; if (!prev) { toast("No saved version found."); return; }
      var pc = await gh("/repos/" + SITE + "/git/commits/" + prev), ref = await gh("/repos/" + SITE + "/git/ref/heads/main");
      var c = await gh("/repos/" + SITE + "/git/commits", { method: "POST", body: { message: "Website back online (by CEO)", tree: pc.tree.sha, parents: [ref.object.sha] } });
      await gh("/repos/" + SITE + "/git/refs/heads/main", { method: "PATCH", body: { sha: c.sha, force: false } });
      await setState(function (s) { s.offline = false; s.prevCommit = ""; s.stop = false; s.stopUntil = ""; }, "Back online");
      toast("The website is coming back online 🟢"); render();
    } catch (e) { toast("Could not bring it back: " + e.message); }
  }

  /* ---------------- TEAM (CEO): invite / pause Boss ---------------- */
  function viewTeam() {
    var key = h("input", { type: "password", autocomplete: "off", placeholder: "Paste the Boss key (github_pat_…)" }), out = h("div");
    var active = !S.state.boss || S.state.boss.active !== false;
    return h("div", { class: "card" }, [h("div", { class: "ctl-row" }, [h("div", { class: "boss-id" }, [h("span", { class: "boss-av", text: "B" }), h("div", {}, [h("b", { text: "Boss access" }), h("span", { class: "ctl-st " + ((!S.state.boss || S.state.boss.active !== false) ? "on" : "off"), text: (!S.state.boss || S.state.boss.active !== false) ? "ACTIVE" : "PAUSED" })])])]),
      h("p", { class: "soft", text: "Create the Boss key on GitHub (see the setup steps), paste it here, and send the link on WhatsApp. Delete the WhatsApp message after he has opened it." }),
      key, h("div", { class: "row", style: "margin-top:8px" }, [btn("primary", "Make invite link", "", async function () {
        out.textContent = ""; var k = key.value.trim(); if (!/^github_pat_|^ghp_/.test(k)) { toast("That does not look like a GitHub key."); return; }
        var link = location.origin + location.pathname + "#invite=" + b64(k).replace(/\+/g, "-").replace(/\//g, "_");
        out.append(h("p", { class: "soft", text: "Send this link to your father (WhatsApp):" }), h("p", {}, [h("code", { text: link })]),
          btn("", "Copy link", "", function () { navigator.clipboard.writeText(link).then(function () { toast("Copied ✅"); }, function () { toast("Copy it by long-pressing."); }); }));
        key.value = "";
      })]), out,
      h("p", { class: "soft", style: "margin-top:12px", text: active ? "Boss access is active." : "Boss access is paused." }),
      active ? btn("", "⏸ Pause Boss access", "", async function () {
        if (!(await confirmBox("Pause Boss access?", "The Boss app stops working. To cancel the key for good, also delete it on GitHub (Settings → Developer settings → Fine-grained tokens).", "Pause"))) return;
        await setState(function (s) { s.boss = { active: false }; }, "Pause Boss"); toast("Boss access paused"); render();
      }) : btn("", "▶ Allow Boss access again", "", async function () { await setState(function (s) { s.boss = { active: true }; }, "Allow Boss"); toast("Boss access allowed"); render(); }),
      h("p", {}, [h("a", { class: "btn", href: "https://github.com/settings/personal-access-tokens", target: "_blank", rel: "noopener", text: "Manage keys on GitHub ↗" })])]);
  }

  /* ---------------- DANGER: two-key nuke ---------------- */
  var nukeTimer = 0;
  function codeCheck(label) {
    return new Promise(function (res) {
      var inp = h("input", { type: "password", inputmode: "numeric", autocomplete: "off", "aria-label": "Your code" }), err = h("p", { class: "err" });
      var m = h("div", { class: "modal" }, [h("div", { class: "card" }, [h("h2", { text: label }), h("p", { class: "soft", text: "Enter your code to confirm." }), inp, err,
        h("div", { class: "row", style: "margin-top:10px" }, [btn("danger", "Confirm", "पुष्टि करें", async function () {
          try { await openKey(inp.value); m.remove(); res(true); } catch (e) { err.textContent = "Wrong code."; }
        }), btn("", "Cancel", "रद्द करें", function () { m.remove(); res(false); })])])]);
      document.body.appendChild(m); inp.focus();
    });
  }
  function approvalValid(n) { return n && n.approvedAt && !n.cancelledAt && (Date.now() - new Date(n.approvedAt)) < NUKE_APPROVAL_HOURS * 3600e3; }
  async function viewDanger() {
    await readState().catch(function () {});
    var n = (S.state && S.state.nuke) || {}, armed = approvalValid(n) && n.armedAt && !n.cancelledAt;
    app.append(h("div", { class: "phead danger-h" }, [iconEl("alert", "big"), h("div", {}, [h("h1", { text: "Danger zone" }), h("p", { class: "soft", text: "Destroys the whole website forever. It needs two keys, and either of you can cancel during the 10-minute countdown." })])]));
    var k1 = approvalValid(n), k2 = !!armed;
    function keyTile(num, who_, ok, sub) { return h("div", { class: "key" + (ok ? " ok" : "") }, [h("span", { class: "key-n", text: "KEY " + num }), iconEl(ok ? "check" : "lock", "big"), h("b", { text: who_ }), h("small", { text: sub })]); }
    app.append(h("div", { class: "keys2" }, [keyTile(1, "Boss approval", k1, k1 ? "Given · " + fmt(n.approvedAt) : "Not given"), h("i", { class: "key-link" }), keyTile(2, "CEO final order", k2, k2 ? "Countdown running" : (k1 ? "Ready" : "Locked until key 1"))]));
    var card = h("div", { class: "card nuke" });
    app.append(card);
    if (approvalValid(n)) card.append(h("p", { class: "soft", text: "Boss approval is valid for 24 hours." }));
    if (armed) {
      var cd = h("div", { class: "count", text: "--:--" }); card.append(h("p", {}, L("☢️ COUNTDOWN RUNNING", "☢️ उलटी गिनती चल रही है")), cd,
        btn("ok big", "✋ CANCEL DESTRUCTION", "✋ नष्ट करना रोकें", async function () { await setState(function (s) { s.nuke.cancelledAt = nowISO(); s.nuke.armedAt = ""; }, "Nuke cancelled"); toast("Cancelled. Nothing was destroyed."); render(); }));
      var end = new Date(n.armedAt).getTime() + NUKE_MINUTES * 60e3;
      clearInterval(nukeTimer);
      nukeTimer = setInterval(async function () {
        if (S.tab !== "danger") { clearInterval(nukeTimer); return; }
        var left = Math.max(0, Math.round((end - Date.now()) / 1000)); cd.textContent = Math.floor(left / 60) + ":" + String(left % 60).padStart(2, "0");
        if (left % 15 === 0) { await readState().catch(function () {}); if (!S.state.nuke || S.state.nuke.cancelledAt || !S.state.nuke.armedAt) { clearInterval(nukeTimer); toast("Destruction was cancelled."); render(); return; } }
        if (left === 0 && !boss()) { clearInterval(nukeTimer); executeNuke(); }
      }, 1000);
      if (!boss()) card.append(h("p", { class: "soft", text: "Keep this screen open. When the countdown ends, everything is deleted." }));
      return;
    }
    if (boss()) {
      if (!approvalValid(n)) card.append(btn("danger big", "☢️ Approve destruction", "☢️ नष्ट करने की मंज़ूरी दें", async function () {
        if (!(await confirmBox("Approve destroying Aarambh?", "Your approval lasts 24 hours. Nothing happens unless the CEO also gives the final order.", "Approve", "danger"))) return;
        if (!(await codeCheck("Approve destruction"))) return;
        await setState(function (s) { s.nuke = { approvedBy: "Boss", approvedAt: nowISO(), armedAt: "", cancelledAt: "" }; }, "Nuke approved by Boss"); toast("Approval given ☢️"); render();
      }));
      else card.append(btn("", "Withdraw my approval", "मंज़ूरी वापस लें", async function () { await setState(function (s) { s.nuke.cancelledAt = nowISO(); }, "Nuke approval withdrawn"); render(); }));
      return;
    }
    /* CEO */
    if (!approvalValid(n)) { card.append(h("p", { class: "soft", text: "🔒 Locked. The Boss must approve first (from his app)." })); return; }
    var phrase = h("input", { placeholder: "Type " + NUKE_PHRASE, autocomplete: "off" }), backup = h("input", { type: "checkbox", id: "bk" });
    card.append(h("label", { text: "Type the words exactly:" }), phrase, h("p", { class: "row", style: "margin-top:10px" }, [backup, h("label", { for: "bk", style: "margin:0", text: "Download a backup of the website to this device first" })]),
      btn("danger big", "☢️ FINAL ORDER: start the 10-minute countdown", "", async function () {
        if (phrase.value.trim() !== NUKE_PHRASE) { toast("Type the words exactly."); return; }
        if (!(await codeCheck("Final order"))) return;
        if (backup.checked) window.open("https://github.com/" + SITE + "/archive/refs/heads/main.zip", "_blank", "noopener");
        await setState(function (s) { s.nuke.armedAt = nowISO(); s.nuke.cancelledAt = ""; }, "NUKE armed by CEO"); render();
      }));
  }
  async function executeNuke() {
    app.textContent = ""; app.append(h("h1", { text: "☢️ Destroying…" }));
    var res = [];
    for (var repo of [SITE, ADMIN]) {
      try { await gh("/repos/" + repo, { method: "DELETE" }); res.push("✅ Deleted " + repo); }
      catch (e) { res.push("❌ " + repo + ": " + e.message + (e.status === 403 ? " (the CEO key needs the Administration permission)" : "")); }
    }
    app.append(h("div", { class: "card" }, res.map(function (r) { return h("p", { text: r }); })),
      h("p", { class: "soft", text: "Also delete the scheduled tasks in Claude, the Aarambh files in Google Drive, and the Google Form, and delete both keys on GitHub." }));
    store("pla-key", null);
  }

  window.addEventListener("hashchange", function () { if (/^#invite=/.test(location.hash)) start(); });
  start();
})();
