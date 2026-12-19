/* Prep Library: daily quiz popup, Quiz Arena and notifications.
   Everything is stored on the student's own device (localStorage); no account.
   An answer is saved the moment it is tapped and can't be changed afterwards. */
(function () {
  "use strict";
  var root = document.body.getAttribute("data-root") || "";
  var page = document.body.className;
  var S = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  function todayIST() {
    try { return new Date().toLocaleDateString("en-CA", { timeZone: "Asia/Kolkata" }); }
    catch (e) { return new Date().toISOString().slice(0, 10); }
  }
  var TODAY = todayIST();
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function fmt(iso) {
    var d = new Date(iso + "T00:00:00");
    return isNaN(d) ? iso : d.toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" });
  }
  function qState(date) { return S.get("pl-q-" + date, { a: [null, null, null, null, null] }); }
  function saveQ(date, st) { S.set("pl-q-" + date, st); }
  function score(quiz) {
    var st = qState(quiz.date), c = 0, n = 0;
    quiz.questions.forEach(function (q, i) { if (st.a[i] !== null && st.a[i] !== undefined) { n++; if (st.a[i] === q.answer) c++; } });
    return { correct: c, answered: n, total: quiz.questions.length, done: n === quiz.questions.length };
  }

  /* ---------- one quiz, rendered into a container ---------- */
  function renderQuiz(box, quiz, onChange) {
    box.textContent = "";
    var st = qState(quiz.date);
    var sc = score(quiz);
    var head = el("div", "qz-head");
    head.appendChild(el("p", "qz-date", (quiz.date === TODAY ? "Today's quiz · " : "Quiz · ") + fmt(quiz.date)));
    head.appendChild(el("h3", "qz-title", quiz.title || "Daily quiz"));
    box.appendChild(head);
    var bar = el("div", "qz-bar"); var fill = el("span"); bar.appendChild(fill);
    var barLbl = el("p", "qz-barlbl");
    box.appendChild(bar); box.appendChild(barLbl);
    function setBar() {
      var s = score(quiz);
      fill.style.width = (s.answered / s.total * 100) + "%";
      barLbl.textContent = s.answered + " of " + s.total + " answered · " + s.correct + " correct";
    }
    setBar();
    var stage = el("div", "qz-stage"); box.appendChild(stage);

    function firstOpen() { for (var i = 0; i < 5; i++) if (st.a[i] === null || st.a[i] === undefined) return i; return -1; }
    function showSummary() {
      stage.textContent = "";
      var s = score(quiz);
      var sum = el("div", "qz-sum");
      sum.appendChild(el("p", "qz-big", s.correct + " / " + s.total));
      sum.appendChild(el("p", "qz-msg", s.correct === 5 ? "Perfect score. Brilliant!" : s.correct >= 3 ? "Good work. Read the explanations to lock it in." : "Keep going. Every attempt builds memory."));
      var list = el("ol", "qz-review");
      quiz.questions.forEach(function (q, i) {
        var li = el("li", st.a[i] === q.answer ? "ok" : "no");
        li.appendChild(el("p", "qz-rq", q.q));
        li.appendChild(el("p", "qz-ra", "Answer: " + q.options[q.answer] + (st.a[i] === q.answer ? "  ✓" : "  ·  You chose: " + q.options[st.a[i]])));
        list.appendChild(li);
      });
      sum.appendChild(list);
      sum.appendChild(el("p", "qz-lock", "Answers are locked for this quiz. A new quiz arrives every day."));
      stage.appendChild(sum);
    }
    function showQ(i) {
      stage.textContent = "";
      var q = quiz.questions[i];
      stage.appendChild(el("p", "qz-num", "Question " + (i + 1) + " of " + quiz.questions.length));
      stage.appendChild(el("p", "qz-q", q.q));
      var opts = el("div", "qz-opts");
      var answered = st.a[i] !== null && st.a[i] !== undefined;
      var after = el("div", "qz-after");
      function reveal() {
        after.textContent = "";
        var right = st.a[i] === q.answer;
        after.appendChild(el("p", right ? "qz-res ok" : "qz-res no", right ? "Correct!" : "Not quite. Correct answer: " + q.options[q.answer]));
        after.appendChild(el("p", "qz-exp", q.explain));
        var next = el("button", "btn qz-next", i < 4 ? "Next question →" : "See my score");
        next.type = "button";
        next.addEventListener("click", function () { var n = firstOpen(); if (n === -1) showSummary(); else showQ(n); });
        after.appendChild(next);
        next.focus({ preventScroll: true });
      }
      q.options.forEach(function (o, k) {
        var b = el("button", "qz-opt");
        b.type = "button";
        b.appendChild(el("span", "qz-key", "ABCD"[k]));
        b.appendChild(el("span", null, o));
        if (answered) {
          b.disabled = true;
          if (k === q.answer) b.classList.add("is-right");
          if (k === st.a[i] && k !== q.answer) b.classList.add("is-wrong");
        }
        b.addEventListener("click", function () {
          if (st.a[i] !== null && st.a[i] !== undefined) return;   // locked
          st.a[i] = k; saveQ(quiz.date, st);
          Array.prototype.forEach.call(opts.children, function (x, idx) {
            x.disabled = true;
            if (idx === q.answer) x.classList.add("is-right");
            if (idx === k && k !== q.answer) x.classList.add("is-wrong");
          });
          setBar(); reveal(); if (onChange) onChange();
        });
        opts.appendChild(b);
      });
      stage.appendChild(opts);
      stage.appendChild(after);
      if (answered) reveal();
    }
    var n = firstOpen();
    if (n === -1) showSummary(); else showQ(n);
  }

  /* ---------- notifications ---------- */
  function unread(notices) {
    var read = S.get("pl-read-notices", []);
    return notices.filter(function (n) { return read.indexOf(n.id) < 0; });
  }
  function updateBell(notices) {
    var u = unread(notices).length;
    document.querySelectorAll("[data-bell]").forEach(function (b) { b.hidden = !u; b.textContent = u > 9 ? "9+" : String(u); });
  }

  /* ---------- popup ---------- */
  function popup(quiz, notices) {
    var shown = S.get("pl-popup", "");
    if (shown === TODAY) return;
    var fresh = unread(notices).filter(function (n) { return S.get("pl-popped-notices", []).indexOf(n.id) < 0; });
    var needQuiz = quiz && !score(quiz).done;
    if (!fresh.length && !needQuiz) return;
    var wrap = el("div", "pop");
    wrap.setAttribute("role", "dialog"); wrap.setAttribute("aria-modal", "true"); wrap.setAttribute("aria-label", "Today on Prep Library");
    var card = el("div", "pop-card");
    var x = el("button", "pop-x", "✕"); x.type = "button"; x.setAttribute("aria-label", "Close");
    card.appendChild(x);
    if (fresh.length) {
      var ns = el("div", "pop-notices");
      ns.appendChild(el("p", "pop-eyebrow", "🔔 New notice" + (fresh.length > 1 ? "s" : "")));
      fresh.slice(0, 3).forEach(function (n) {
        var it = el("div", "pop-n");
        it.appendChild(el("p", "pop-nt", n.title));
        it.appendChild(el("p", "pop-nx", n.text));
        ns.appendChild(it);
      });
      card.appendChild(ns);
      S.set("pl-popped-notices", S.get("pl-popped-notices", []).concat(fresh.map(function (n) { return n.id; })));
    }
    if (needQuiz) {
      var qb = el("div", "qz-panel qz-panel--pop");
      card.appendChild(qb);
      renderQuiz(qb, quiz);
    }
    var later = el("button", "pop-later", needQuiz ? "Later: I'll take it in the Quiz Arena" : "Close");
    later.type = "button";
    card.appendChild(later);
    wrap.appendChild(card);
    function close() {
      S.set("pl-popup", TODAY);
      wrap.remove();
      document.removeEventListener("keydown", esc);
      updateBell(notices);
    }
    function esc(e) { if (e.key === "Escape") close(); }
    x.addEventListener("click", close);
    later.addEventListener("click", close);
    wrap.addEventListener("click", function (e) { if (e.target === wrap) close(); });
    document.addEventListener("keydown", esc);
    document.body.appendChild(wrap);
    setTimeout(function () { wrap.classList.add("is-in"); x.focus({ preventScroll: true }); }, 30);
  }

  /* ---------- arena ---------- */
  function arena(quizzes, today) {
    var statsBox = document.getElementById("arStats"), todayBox = document.getElementById("arToday"), past = document.getElementById("arPast");
    function stats() {
      var ans = 0, cor = 0, done = {};
      quizzes.forEach(function (q) { var s = score(q); ans += s.answered; cor += s.correct; if (s.done) done[q.date] = 1; });
      var streak = 0, d = new Date(TODAY + "T00:00:00");
      if (!done[TODAY]) d.setDate(d.getDate() - 1);
      while (true) { var k = d.toISOString().slice(0, 10); if (!done[k]) break; streak++; d.setDate(d.getDate() - 1); }
      var acc = ans ? Math.round(cor / ans * 100) : 0;
      statsBox.textContent = "";
      [["🔥", streak, streak === 1 ? "day streak" : "days streak"], ["✅", ans, "questions answered"], ["🎯", acc + "%", "accuracy"]].forEach(function (t) {
        var c = el("div", "ar-stat"); c.appendChild(el("span", "ar-ico", t[0])); c.appendChild(el("b", null, String(t[1]))); c.appendChild(el("span", null, t[2])); statsBox.appendChild(c);
      });
      var bar = el("div", "qz-bar ar-bar"); var f = el("span"); f.style.width = acc + "%"; bar.appendChild(f);
      var lab = el("p", "qz-barlbl", "Overall accuracy");
      statsBox.appendChild(bar); statsBox.appendChild(lab);
    }
    stats();
    if (today) renderQuiz(todayBox, today, function () { stats(); drawPast(); });
    else todayBox.textContent = "No quiz yet. Check back tomorrow.";
    function drawPast() {
      past.textContent = "";
      quizzes.filter(function (q) { return !today || q.date !== today.date; }).filter(function (q) { return q.date <= TODAY; })
        .sort(function (a, b) { return b.date.localeCompare(a.date); })
        .forEach(function (q) {
          var s = score(q);
          var row = el("details", "ar-row");
          var sm = el("summary");
          sm.appendChild(el("span", "ar-d", fmt(q.date)));
          sm.appendChild(el("span", "ar-t", q.title || "Quiz"));
          sm.appendChild(el("span", "ar-s" + (s.done ? " done" : ""), s.done ? s.correct + "/5" : s.answered ? s.answered + "/5 answered" : "Not attempted"));
          row.appendChild(sm);
          var b = el("div", "qz-panel"); row.appendChild(b);
          row.addEventListener("toggle", function () { if (row.open && !b.childNodes.length) renderQuiz(b, q, function () { stats(); }); });
          past.appendChild(row);
        });
      if (!past.childNodes.length) past.appendChild(el("p", "empty", "Past quizzes will appear here."));
    }
    drawPast();
  }

  /* ---------- boot ---------- */
  Promise.all([
    fetch(root + "quizzes.json").then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; }),
    fetch(root + "notices.json").then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; })
  ]).then(function (res) {
    var quizzes = res[0] || [], notices = res[1] || [];
    var avail = quizzes.filter(function (q) { return q.date <= TODAY; }).sort(function (a, b) { return b.date.localeCompare(a.date); });
    var current = avail[0] || null;
    if (/is-notices/.test(page)) {
      unread(notices).forEach(function (n) {
        var li = document.querySelector('[data-notice="' + n.id.replace(/"/g, "") + '"]');
        if (li) li.classList.add("is-new");
      });
      S.set("pl-read-notices", notices.map(function (n) { return n.id; }));
    }
    updateBell(notices);
    if (/is-arena/.test(page)) { arena(quizzes, current); return; }
    if (/is-notices/.test(page)) return;
    setTimeout(function () { popup(current, notices); }, 900);
  });
})();
