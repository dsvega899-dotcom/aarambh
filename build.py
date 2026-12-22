#!/usr/bin/env python3
"""Aarambh: build the public site from content/entries/*.md into docs/.

Usage:
    python3 build.py           # build the site into the repository root
    python3 build.py --check   # build, then run every check and exit non-zero on a problem

Entry file format (content/entries/<id>.md):

    ---
    title: Fundamental Rights - Articles 12 to 35
    kind: note
    exam: both
    subject: polity
    topic: Part III of the Constitution
    tags: GS Paper II, Prelims, Mains
    date: 2026-12-19
    updated: 2026-12-19
    pinned: true
    file: fundamental-rights.pdf | Printable summary

    kind is note or question; exam is upsc, college or both; subject is a slug from
    config.json; updated, pinned and file are optional; file repeats, one per PDF in files/.
    ---
    Markdown body...

Only the Python standard library is used, so the build runs anywhere.
"""
import datetime as dt
import html
import json
import os
import re
import subprocess
import shutil
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content", "entries")
FILES = os.path.join(ROOT, "files")
STATIC = os.path.join(ROOT, "static")
OUT = ROOT  # GitHub Pages serves the repository root
GENERATED = ["index.html", "404.html", "assets", "notes", "subjects", "school", "departments", "law", "mbbs", "personality", "subjects.json", "content-status.json", "search", "feedback", "about", "privacy", "quiz", "notices", "search-index.json",
             "quizzes.json", "notices.json", "boards", "pyq", "my-study", "global", "languages", "terms", "progress", "control",
             "manifest.webmanifest", "sw.js",
             "sitemap.xml", "robots.txt", ".nojekyll"]

ESC = lambda s: html.escape(str(s or ""), quote=True)
REVIEWS = {}
TICKER = []
TICKER_ICON = {"news": "📢", "new": "🆕", "soon": "🔜"}


def load_ticker():
    problems = []
    path = os.path.join(ROOT, "content", "ticker.json")
    if not os.path.exists(path):
        return problems
    try:
        with open(path, encoding="utf-8") as f:
            items = json.load(f)
    except ValueError as e:
        return [f"content/ticker.json: not valid JSON ({e})"]
    today = dt.date.today().isoformat()
    for k, it in enumerate(items):
        where = f"content/ticker.json item {k + 1}"
        kind, text, url, until = it.get("kind"), (it.get("text") or "").strip(), (it.get("url") or "").strip(), it.get("until", "")
        if kind not in TICKER_ICON or not text or len(text) > 180 or not re.match(r"^\d{4}-\d{2}-\d{2}$", str(until)):
            problems.append(f"{where}: needs kind news/new/soon, text (max 180 characters) and until YYYY-MM-DD")
            continue
        if url and not (url.startswith("https://") or re.match(r"^[a-z0-9][a-z0-9/_-]*/?$", url)):
            problems.append(f"{where}: url must be https:// or a site-relative path like subjects/x/")
            continue
        if until >= today:
            TICKER.append({"kind": kind, "text": text, "url": url, "until": until})
    return problems


def auto_ticker(cfg):
    """News-bar items written by every build, so the bar always matches what is live (CEO asked: automate it every time).
    1) subjects completed in the last 5 days (unless an item already links to them); 2) what the builder is writing now."""
    names = {x["slug"]: x["name"] for x in cfg["subjects"]}
    base = os.path.join(ROOT, "content", "chapters")
    linked = {it["url"] for it in TICKER}
    try:
        with open(os.path.join(ROOT, "ops", "priority.json"), encoding="utf-8") as f:
            prio = [x for x in json.load(f) if x in names]
    except Exception:
        prio = []
    order = prio + [x for x in names if x not in prio]
    until = (dt.date.today() + dt.timedelta(days=2)).isoformat()
    done = [x for x in order if x in CHAPTERS and os.path.exists(os.path.join(base, x, "COMPLETE"))]
    fresh = []
    for x in done:
        d = (DONE_DATE.get(x) or "")[:10]
        if d and (dt.date.today() - dt.date.fromisoformat(d)).days <= 5 and f"subjects/{x}/" not in linked:
            fresh.append({"kind": "new", "text": f"Complete: {names[x]} · all {len(CHAPTERS[x])} chapters live"[:180], "url": f"subjects/{x}/", "until": until})
    nowx = next((x for x in order if x in CHAPTERS and x not in done), None)
    if nowx:
        total = len(SYLLABUS.get(nowx, [])) or 0
        n = len(CHAPTERS[nowx])
        txt = f"Writing now: {names[nowx]} · {n}{' of ' + str(total) if total > n else ''} chapters live · new chapters every few hours"
        fresh.insert(0, {"kind": "soon", "text": txt[:180], "url": f"subjects/{nowx}/", "until": until})
    else:
        nxt = next((x for x in prio if x not in done), None)
        if nxt:
            fresh.insert(0, {"kind": "soon", "text": f"Up next: {names[nxt]} · complete chapter-wise notes coming soon", "url": f"subjects/{nxt}/", "until": until})
    TICKER[:0] = fresh


def ticker_html(root):
    if not TICKER:
        return ""
    parts = []
    for it in TICKER:
        inner = f'<span class="tk-ico">{TICKER_ICON[it["kind"]]}</span>{ESC(it["text"])}'
        if it["url"].startswith("https://"):
            el = f'<a class="tk-item tk-{it["kind"]}" data-until="{it["until"]}" href="{ESC(it["url"])}" target="_blank" rel="noopener noreferrer">{inner}</a>'
        elif it["url"]:
            el = f'<a class="tk-item tk-{it["kind"]}" data-until="{it["until"]}" href="{root}{ESC(it["url"])}">{inner}</a>'
        else:
            el = f'<span class="tk-item tk-{it["kind"]}" data-until="{it["until"]}">{inner}</span>'
        parts.append(el)
    return ('<div class="ticker" data-ticker role="region" aria-label="Today\'s news and updates"><span class="tk-badge"><i></i>TODAY</span>'
            '<div class="tk-view"><div class="tk-track" data-tk-track>' + '<span class="tk-sep">◆</span>'.join(parts) + '<span class="tk-sep">◆</span></div></div>'
            '<button type="button" class="tk-x" data-tk-x aria-label="Hide the news strip for today">✕</button></div>')
CHAPTERS = {}
SYLLABUS = {}   # content/syllabus.json: official chapter names per subject
ALLCH = {}   # every chapter including ones the CEO hid (for the admin Content tab)
ASSET_V = ""
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


# --------------------------------------------------------------------------- content

HIDDEN = set()
VIS = {"depts": [], "chapters": []}   # content/visibility.json, set from the CEO's admin app: hidden departments and chapters
LANG_OPEN = False   # Language Lab closed by the CEO, 22 Dec 2026. Set True to reopen it everywhere.


def load_config():
    with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    cfg["base_url"] = cfg["base_url"].rstrip("/")
    try:
        with open(os.path.join(ROOT, "content", "visibility.json"), encoding="utf-8") as f:
            v = json.load(f)
    except Exception:
        v = {}
    VIS["depts"] = [d for d in v.get("depts", []) if isinstance(d, str)]
    VIS["chapters"] = [c for c in v.get("chapters", []) if isinstance(c, str)]
    cfg["all_subjects"] = list(cfg["subjects"])
    HIDDEN.clear()
    HIDDEN.update(s["slug"] for s in cfg["subjects"] if s.get("hidden") or s.get("dept", "upsc") in VIS["depts"])   # hidden from the admin app: kept, not built
    cfg["departments"] = [d for d in cfg["departments"] if d["key"] not in VIS["depts"]]
    cfg["subjects"] = [s for s in cfg["subjects"] if s["slug"] not in HIDDEN]
    cfg["subject_map"] = {s["slug"]: s for s in cfg["subjects"]}
    fill_school_feel(cfg)
    return cfg


def parse_entry(path):
    with open(path, encoding="utf-8") as f:
        raw = f.read().replace("\r\n", "\n")
    if not raw.startswith("---\n"):
        raise ValueError("missing front matter (the file must start with ---)")
    end = raw.find("\n---", 4)
    if end < 0:
        raise ValueError("front matter is not closed with ---")
    head, body = raw[4:end], raw[end + 4:].lstrip("\n")
    meta = {"files": []}
    for line in head.split("\n"):
        line = line.rstrip()
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError("front matter line has no key: %r" % line)
        key, val = line.split(":", 1)
        key, val = key.strip().lower(), val.strip()
        if key == "file":
            name, _, label = val.partition("|")
            meta["files"].append({"name": name.strip(), "label": label.strip() or name.strip()})
        else:
            meta[key] = val
    entry_id = os.path.splitext(os.path.basename(path))[0]
    tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    return {
        "id": entry_id,
        "title": meta.get("title", "").strip(),
        "kind": meta.get("kind", "note").strip().lower(),
        "exam": meta.get("exam", "upsc").strip().lower(),
        "subject": meta.get("subject", "").strip(),
        "topic": meta.get("topic", "").strip(),
        "tags": tags,
        "date": meta.get("date", "").strip(),
        "updated": (meta.get("updated") or meta.get("date", "")).strip(),
        "pinned": meta.get("pinned", "").strip().lower() in ("true", "yes", "1"),
        "files": meta["files"],
        "body": body,
        "source_path": path,
    }


def load_entries():
    entries = []
    for name in sorted(os.listdir(CONTENT)):
        if name.endswith(".md") and not name.startswith((".", "_")):
            entries.append(parse_entry(os.path.join(CONTENT, name)))
    entries.sort(key=lambda e: e["updated"], reverse=True)
    entries.sort(key=lambda e: not e["pinned"])
    return entries


# --------------------------------------------------------------------------- markdown

INLINE = re.compile(
    r"(`[^`\n]+`)|(\*\*[^*\n]+\*\*)|(\*[^*\n]+\*)|(\[[^\]\n]+\]\((?:https://[^\s)]+|/(?!/)[^\s)]*|\.\.?/[^\s)]*)\))"
)


def inline(text):
    out, last = [], 0
    for m in INLINE.finditer(text):
        out.append(ESC(text[last:m.start()]))
        if m.group(1):
            out.append("<code>%s</code>" % ESC(m.group(1)[1:-1]))
        elif m.group(2):
            out.append("<strong>%s</strong>" % inline(m.group(2)[2:-2]))
        elif m.group(3):
            out.append("<em>%s</em>" % ESC(m.group(3)[1:-1]))
        else:
            label, href = m.group(4)[1:].split("](", 1)
            href = href[:-1]
            ext = ' rel="noopener noreferrer" target="_blank"' if href.startswith("https://") else ""
            out.append('<a href="%s"%s>%s</a>' % (ESC(href), ext, ESC(label)))
        last = m.end()
    out.append(ESC(text[last:]))
    return "".join(out)


def slug_heading(text, used):
    base = re.sub(r"[^a-z0-9]+", "-", re.sub(r"[*`_]", "", text).lower()).strip("-") or "section"
    s, n = base, 2
    while s in used:
        s, n = "%s-%d" % (base, n), n + 1
    used.add(s)
    return s


LIST_RE = re.compile(r"^\s*([-*+]|\d+[.)])\s+")
BLOCK_START = re.compile(r"^(#{1,4}\s|```|\s*>|\s*[-*+]\s|\s*\d+[.)]\s|\s*\|)")
HR_RE = re.compile(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$")


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


DIAGRAM_RE = re.compile(r"^!\[([^\]\n]+)\]\((diagrams/[a-z0-9-]+/[a-z0-9-]+\.svg)\)$")


def markdown(src):
    """Return (html, toc) where toc is a list of (level, id, text) for ## and ### headings."""
    lines, i, out, toc, used = src.split("\n"), 0, [], [], set()
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.strip().startswith("```"):
            buf, i = [], i + 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            out.append("<pre><code>%s</code></pre>" % ESC("\n".join(buf)))
            i += 1
            continue
        if HR_RE.match(line):
            out.append("<hr>")
            i += 1
            continue
        if line.strip() == "::: mindmap":   # drawn separately at the top of the chapter
            i += 1
            while i < len(lines) and lines[i].strip() != ":::":
                i += 1
            i += 1
            continue
        if line.strip().startswith("::: solve"):
            title = line.strip()[len("::: solve"):].strip()
            i += 1
            steps, answer, cur = [], [], None
            while i < len(lines) and lines[i].strip() != ":::":
                t = lines[i].strip()
                if t.lower().startswith("step:"):
                    steps.append(t[5:].strip()); cur = steps
                elif t.lower().startswith("answer:"):
                    answer.append(t[7:].strip()); cur = answer
                elif t and cur:
                    cur[-1] += " " + t
                i += 1
            i += 1
            items = "".join(f'<li class="sv-step"><span class="sv-n">{k + 1}</span><span class="sv-t">{inline(st)}</span></li>' for k, st in enumerate(steps))
            ans = ("<div class=\"sv-ans\"><p class=\"sv-ans-h\">✍️ Model answer (write it like this)</p>"
                   + "".join(f"<p>{inline(a_)}</p>" for a_ in answer) + "</div>") if answer else ""
            out.append(f'<div class="solve" data-solve><p class="sv-head">🎬 Video solution{(": " + inline(title)) if title else ""}</p>'
                       f'<ol class="sv-steps">{items}</ol>{ans}</div>')
            continue
        fig = DIAGRAM_RE.match(line.strip())
        if fig:
            out.append('<figure class="diagram"><img src="__ROOT__assets/%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
                       % (ESC(fig.group(2)), ESC(fig.group(1)), inline(fig.group(1))))
            i += 1
            continue
        h = re.match(r"^(#{1,4})\s+(.*)$", line)
        if h:
            level = max(2, min(4, len(h.group(1))))  # "#" and "##" are sections (the page title is the h1)
            text = h.group(2).strip()
            hid = slug_heading(text, used)
            if level in (2, 3):
                toc.append((level, hid, re.sub(r"[*`]", "", text)))
            out.append('<h%d id="%s">%s</h%d>' % (level, hid, inline(text), level))
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:-]*-[\s:|-]*$", lines[i + 1]):
            head = split_row(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = split_row(lines[i])
                rows.append("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(cells[k] if k < len(cells) else "") for k in range(len(head))))
                i += 1
            out.append('<div class="table"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
                       % ("".join("<th>%s</th>" % inline(c) for c in head), "".join(rows)))
            continue
        if line.lstrip().startswith(">"):
            buf = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(buf)))
            continue
        if LIST_RE.match(line):
            ordered = bool(re.match(r"^\s*\d+[.)]\s+", line))
            items = []
            while i < len(lines) and LIST_RE.match(lines[i]):
                if bool(re.match(r"^\s*\d+[.)]\s+", lines[i])) != ordered:
                    break
                text = LIST_RE.sub("", lines[i], count=1)
                i += 1
                while i < len(lines) and lines[i].strip() and not LIST_RE.match(lines[i]) and not BLOCK_START.match(lines[i]):
                    text += " " + lines[i].strip()
                    i += 1
                items.append("<li>%s</li>" % inline(text))
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join(items), tag))
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not BLOCK_START.match(lines[i]) and not HR_RE.match(lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append("<p>%s</p>" % inline(" ".join(para)))
    return "\n".join(out), toc


def plain(md, limit=None):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    text = re.sub(r"[#>*`_|]", " ", text)
    text = re.sub(r"\s*-{3,}\s*", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    if limit and len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return text


# --------------------------------------------------------------------------- page chrome

FONTS = ""  # no outside font service: system fonts only (privacy: no request to any third party)


def fmt_date(iso):
    try:
        return dt.date.fromisoformat(iso).strftime("%-d %b %Y")
    except Exception:
        return iso or ""


def kind_label(kind):
    return "Important questions" if kind == "question" else "Notes"


def n_label(n, slug=None):
    c = len(CHAPTERS.get(slug, [])) if slug else 0
    parts = ([f"{c} chapters"] if c else []) + ([f"{n} {'entry' if n == 1 else 'entries'}"] if n else [])
    if parts:
        return " · ".join(parts)
    eta = SUBJ_ETA.get(slug)
    return f"🔜 Coming {eta}" if eta else "Notes coming soon"


SUBJ_ETA = {}
DONE_DATE = {}


def exam_label(exam):
    return {"upsc": "UPSC", "college": "College", "both": "UPSC · College", "school": "CBSE · NCERT", "law": "Law", "mbbs": "MBBS", "personality": "Personality development", "global": "Global"}.get(exam, exam.upper())


def page(cfg, *, path, title, description, body, depth, og_type="website", jsonld=None, body_class="", root_override=None, noindex=False, scripts=(), intro=None):
    """path is the site path of this page, e.g. 'notes/x/' or ''."""
    root = root_override if root_override is not None else "../" * depth
    canonical = cfg["base_url"] + "/" + path
    full_title = title if title == cfg["site_name"] or title.startswith(cfg["site_name"] + " —") else "%s · %s" % (title, cfg["site_name"])
    verify = ('<meta name="google-site-verification" content="%s">\n' % ESC(cfg["google_site_verification"])
              if cfg.get("google_site_verification") else "")
    ld = "".join('<script type="application/ld+json">%s</script>\n'
                 % json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c") for obj in (jsonld or []))
    intro_head = intro_attr = intro_js = ""
    if intro:
        sl = json.dumps(intro["slug"])
        intro_head = ' data-intro-slug="' + ESC(intro["slug"]) + '"'
        intro_attr = ' data-intro="' + ESC(json.dumps(intro, ensure_ascii=False)) + '"'
        intro_js = '\n<script src="' + root + 'assets/intro.js?v=' + ASSET_V + '" defer></script>'
    return f"""<!DOCTYPE html>
<html lang="{ESC(cfg['language'])}" data-palette="{ESC(cfg.get('palette','saffron'))}"{intro_head}>
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; connect-src 'self'; media-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self' https://docs.google.com; frame-src 'none'; worker-src 'self'; manifest-src 'self'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="X-Content-Type-Options" content="nosniff">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ESC(full_title)}</title>
<meta name="description" content="{ESC(description)}">
{'<meta name="robots" content="noindex, nofollow">' + chr(10) if noindex else ''}<link rel="canonical" href="{ESC(canonical)}">
{verify}<meta property="og:site_name" content="{ESC(cfg['site_name'])}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{ESC(title)}">
<meta property="og:description" content="{ESC(description)}">
<meta property="og:url" content="{ESC(canonical)}">
<meta property="og:image" content="{ESC(cfg['base_url'])}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Aarambh: free UPSC and college notes">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{ESC(cfg['base_url'])}/assets/og.png">
<meta name="theme-color" content="#060a14">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{root}manifest.webmanifest">
<link rel="apple-touch-icon" href="{root}assets/icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Aarambh">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="stylesheet" href="{root}assets/site.css?v={ASSET_V}">
<script src="{root}assets/boot.js?v={ASSET_V}"></script>
{ld}</head>
<body class="{body_class}" data-root="{root}"{intro_attr}>
<a class="skip" href="#main">Skip to content</a>
<header class="masthead">
  <a class="mark" href="{root}" title="Go to the Aarambh home page" aria-label="Aarambh home"><span class="mark-glyph" aria-hidden="true">आ</span><span class="mark-name">{ESC(cfg['site_name'])}</span></a>
  <nav class="topnav" aria-label="Main">
    <button type="button" class="lvl-chip" data-open-level aria-label="Change what you are studying"><span data-lvl-label>📚 Choose level</span> ▾</button>
    <a href="{root}departments/" data-nav="departments">Departments</a>
    <a href="{root}boards/" data-nav="boards">🎯 Boards</a>
    <a href="{root}pyq/" data-nav="pyq">PYQs</a>
    <a href="{root}my-study/" data-nav="mystudy">📌 My study</a>
    <a href="{root}search/?kind=question" data-nav="questions">Questions</a>
    <a href="{root}quiz/" data-nav="quiz">Quiz</a>
    <a href="{root}search/" data-nav="search">Search</a>
    <a href="{root}feedback/" data-nav="feedback">Feedback</a>
    <a href="{root}notices/" data-nav="notices" class="bell" aria-label="Notifications"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg><span class="bell-n" data-bell hidden></span></a>
    <button class="install-btn" type="button" data-install hidden>Install app</button>
  </nav>
</header>
{ticker_html(root)}
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="foot-in">
    <p class="foot-name">{ESC(cfg['site_name'])}</p>
    <p>{ESC(cfg['tagline'])}. Free to read, download and share for study.</p>
    <p class="foot-links"><a href="{root}about/">About</a><a href="{root}privacy/">Privacy policy</a><a href="{root}terms/">Terms and disclaimer</a><a href="{root}feedback/">Feedback</a></p>
    <p class="foot-small">Aarambh is an independent study resource. It is not affiliated with the Union Public Service Commission (UPSC), any government body, or any university.</p>
    <p class="foot-small">Notes are prepared for exam revision. Check figures, dates and sections against your standard textbooks and the current syllabus before relying on them. MBBS notes are for exam study, not medical advice.</p>
  </div>
</footer>
<script src="{root}assets/site.js?v={ASSET_V}" defer></script>
<script src="{root}assets/quiz.js?v={ASSET_V}" defer></script>
<script src="{root}assets/anim.js?v={ASSET_V}" defer></script>
<script src="{root}assets/level.js?v={ASSET_V}" defer></script>
<script src="{root}assets/solve.js?v={ASSET_V}" defer></script>
<script src="{root}assets/progress.js?v={ASSET_V}" defer></script>
<script src="{root}assets/ticker.js?v={ASSET_V}" defer></script>
<script src="{root}assets/mindmap.js?v={ASSET_V}" defer></script>{intro_js}
<script src="{root}assets/scenes.js?v={ASSET_V}" defer></script>
{''.join('<script src="%sassets/%s" defer></script>' % (root, s) for s in scripts)}
</body>
</html>
"""


def entry_card(cfg, e, root):
    subj = cfg["subject_map"].get(e["subject"], {"name": e["subject"], "paper": ""})
    files = len(e["files"])
    return f"""<a class="card card--{e['kind']}" style="--c:{subj.get('color','')}" href="{root}notes/{e['id']}/">
  <span class="card-kind">{kind_label(e['kind'])}</span>
  <span class="card-title">{ESC(e['title'])}</span>
  <span class="card-meta">{ESC(subj['name'])}{(' · ' + ESC(e['topic'])) if e['topic'] else ''}</span>
  <span class="card-foot"><span>{ESC(subj.get('paper',''))}</span><span>{fmt_date(e['updated'])}</span>{f'<span class="card-file">PDF</span>' if files else ''}</span>
</a>"""


# --------------------------------------------------------------------------- pages

def trust_strip(entries, n_subjects, root):
    all_reviews = [r for items in REVIEWS.values() for r in items]
    parts = []
    if all_reviews:
        avg = sum(float(r.get("rating", 0) or 0) for r in all_reviews) / len(all_reviews)
        parts.append(f'<a class="ts ts--stars" href="{root}feedback/"><span class="ts-star" aria-hidden="true">★</span><b>{avg:.1f}</b> from {len(all_reviews)} student {"review" if len(all_reviews) == 1 else "reviews"}</a>')
    parts.append(f'<span class="ts"><b>{len(entries)}</b> notes &amp; question sets</span>')
    parts.append(f'<span class="ts"><b>{n_subjects}</b> subjects</span>')
    parts.append('<span class="ts"><span class="ts-dot" aria-hidden="true"></span>Updated daily</span>')
    parts.append('<span class="ts">100% free</span>')
    return '<p class="hero-stats trust">' + "".join(parts) + '</p>'


def build_home(cfg, entries):
    root = ""
    counts = {}
    for e in entries:
        counts[e["subject"]] = counts.get(e["subject"], 0) + 1
    notes = sum(1 for e in entries if e["kind"] == "note")
    questions = sum(1 for e in entries if e["kind"] == "question")

    upsc = [s for s in cfg["subjects"] if s.get("level") != "school"]
    papers = {}
    for s in upsc:
        papers.setdefault(s["group"], []).append(s)
    ledger = []
    for n, (paper, subs) in enumerate(papers.items(), 1):
        rows = "".join(
            f'<li><a href="{root}subjects/{s["slug"]}/" style="--c:{s.get("color","")}"><span class="lg-dot" aria-hidden="true"></span><span class="lg-name">{ESC(s["name"])}</span>'
            f'<span class="lg-dots" aria-hidden="true"></span><span class="lg-n">{counts.get(s["slug"], 0)}</span></a></li>'
            for s in subs)
        ledger.append(f'<section class="lg-block"><h3 class="lg-paper">{ESC(paper)}</h3><ol class="lg-list">{rows}</ol></section>')

    note_list = [e for e in entries if e["kind"] == "note"][:3]
    q_list = [e for e in entries if e["kind"] == "question"][:3]
    all_reviews = [r for items in REVIEWS.values() for r in items]
    avg = (sum(float(r.get("rating", 0) or 0) for r in all_reviews) / len(all_reviews)) if all_reviews else 0
    stat_tiles = []
    if all_reviews:
        stat_tiles.append(f'<a class="st" href="{root}feedback/"><b>{avg:.1f}</b><span>★ from {len(all_reviews)} student reviews</span></a>')
    stat_tiles.append(f'<a class="st" href="{root}search/?kind=note"><b>{notes}</b><span>detailed notes</span></a>')
    stat_tiles.append(f'<a class="st" href="{root}search/?kind=question"><b>{questions}</b><span>question sets</span></a>')
    stat_tiles.append(f'<a class="st" href="{root}subjects/"><b>{len(cfg["subjects"])}</b><span>subjects</span></a>')

    def head(num, title, sub, link, label):
        return (f'<div class="sh"><div><p class="sh-num">{num}</p><h2>{title}</h2><p class="sh-sub">{sub}</p></div>'
                f'<a class="more" href="{link}">{label}</a></div>')

    groups = []
    for s_ in upsc:
        if s_["group"] not in groups:
            groups.append(s_["group"])
    orbit = ('<div class="gl" aria-hidden="true"><canvas class="gl-sky"></canvas></div>'
             '<button type="button" class="gl-skip">Skip ⏭</button>')
    dcount = {}
    for s_ in cfg["subjects"]:
        dcount[s_.get("dept", "upsc")] = dcount.get(s_.get("dept", "upsc"), 0) + 1
    dept_cards = "".join(
        f'<a class="dept-card" href="{root}{d["path"]}"><span class="dept-ico" aria-hidden="true">{d["icon"]}</span>'
        f'<b>{ESC(d["long"])}</b><small>{ESC(d["blurb"])}</small><em>{dcount.get(d["key"],0)} subjects →</em></a>' for d in cfg["departments"]) + (LANG_CARD.replace("{root}", root) if LANG_OPEN else "")
    body = f"""<section class="hero hero--calm hero--globe">
  {orbit}
  <div class="wrap hero-in">
    <p class="eyebrow">School · UPSC · Law · MBBS · Personality · Global</p>
    <h1 class="hero-title"><span>A quiet place to read,</span> <span><em>revise and return.</em></span></h1>
    <p class="hero-sub">Detailed notes and important questions for {len(cfg["subjects"])} subjects, from Class 9 to UPSC, law and MBBS. Free to read and download.</p>
    <form class="hero-search" action="{root}search/" role="search">
      <span class="sx-ico" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span>
      <label class="sr" for="hq">Search notes and questions</label>
      <input id="hq" name="q" type="search" placeholder="Search notes and questions" autocomplete="off" data-sx>
      <button type="submit">Search</button>
    </form>
    <p class="sx-pop" aria-label="Popular searches"><span>Popular:</span><a href="{root}search/?q=Article+21">Article 21</a><a href="{root}search/?q=1857">Revolt of 1857</a><a href="{root}search/?q=monsoon">Monsoon</a><a href="{root}search/?q=BNS">New criminal laws</a><a href="{root}search/?q=Odissi">Odissi</a></p>
  </div>
</section>

<section class="stats">
  <div class="wrap">
    <div class="st-row">{''.join(stat_tiles)}</div>
    <p class="st-note"><span class="ts-dot" aria-hidden="true"></span>Updated daily · 100% free · No sign-up</p>
  </div>
</section>

<section class="sec my-sec" id="my-subjects">
  <div class="wrap">
    <div class="sh"><div><p class="sh-num">01</p><h2 data-my-title>Your study space</h2><p class="sh-sub" data-my-sub>Choose what you study and your subjects appear here.</p></div>
      <button class="more lvl-btn" type="button" data-open-level>Change level</button></div>
    <div class="my-grid" data-my-grid><button class="my-empty" type="button" data-open-level>📚 Choose your class or exam</button></div>
  </div>
</section>

<section class="sec sec--alt">
  <div class="wrap">
    {head("02", "All departments", str(len(cfg["subjects"])) + " subjects across school, UPSC, law, MBBS and personality development.", root + "departments/", "See all")}
    <div class="dept-grid">{dept_cards}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="qcta">
      <div><p class="sh-num">03</p><h2>Today's quiz</h2><p class="sh-sub">5 Prelims-style questions · about 3 minutes · build your daily streak.</p></div>
      <a class="btn qcta-btn" href="{root}quiz/">Start the quiz →</a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {head("04", "Latest notes", "Freshly added, detailed notes for revision.", root + "search/?kind=note", "All notes")}
    <div class="grid">{''.join(entry_card(cfg, e, root) for e in note_list) or '<p class="empty">The first notes are on their way.</p>'}</div>
  </div>
</section>

<section class="sec sec--alt">
  <div class="wrap">
    {head("05", "Important questions", "Exam-style questions to practise answer writing.", root + "search/?kind=question", "All question sets")}
    <div class="grid">{''.join(entry_card(cfg, e, root) for e in q_list)}</div>
  </div>
</section>

<section class="getapp" data-getapp hidden>
  <div class="wrap getapp-in">
    <img src="{root}assets/icons/icon-192.png" alt="" width="72" height="72">
    <div class="getapp-text"><h2>Get the Aarambh app</h2><p>One tap puts it on your home screen. Opens like an app, and notes you have read work offline.</p></div>
    <button class="btn getapp-btn" type="button" data-install>Install app</button>
  </div>
</section>"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": cfg["site_name"],
           "url": cfg["base_url"] + "/", "description": cfg["description"],
           "potentialAction": {"@type": "SearchAction",
                               "target": cfg["base_url"] + "/search/?q={search_term_string}",
                               "query-input": "required name=search_term_string"}}]
    return page(cfg, path="", title=cfg["site_name"] + " — free notes for Class 9–12, UPSC, Law and MBBS",
                description=cfg["description"], body=body,
                depth=0, jsonld=ld, body_class="home", scripts=("globe.js?v=" + ASSET_V,))


STREAMS = ["Science PCM", "Science PCB", "Commerce", "Humanities"]




DEPT_HOME = {
    "school": dict(theme="th-school", kicker="CBSE · NCERT · Class 9 to 12", title="School Library",
                   tag="Your classroom, open all day. Every chapter, every diagram, every important question.",
                   count=("2027-02-16T10:30:00+05:30", "days to the board exams"),
                   links=[("🎯 Board exam corner", "boards/"), ("📝 Today's quiz", "quiz/"), ("PYQs", "pyq/")],
                   langs="English and Hindi practice for every class"),
    "upsc": dict(theme="th-upsc", kicker="Civil Services · GS I–IV · CSAT · Optionals", title="UPSC Study Hall",
                 tag="Read like an officer. Revise like a topper. Write like an answer-copy that gets 120+.",
                 count=("2027-05-23T09:30:00+05:30", "days to UPSC Prelims 2027"),
                 links=[("📰 Current affairs", "subjects/current-affairs/"), ("PYQs", "pyq/"), ("📝 Today's quiz", "quiz/")],
                 langs="Hindi and English for answer writing"),
    "law": dict(theme="th-law", kicker="LLB · CLAT · Judiciary", title="Law Chambers",
                tag="Sections, cases and reasoning: the way a court reads the law. BNS, BNSS and BSA included.",
                count=None, links=[("⚖️ Constitutional law", "subjects/law-constitutional-1/"), ("PYQs", "pyq/"), ("📝 Today's quiz", "quiz/")],
                langs="Legal English and legal Hindi"),
    "mbbs": dict(theme="th-mbbs", kicker="NMC · CBME · Phase 1 to 3", title="MBBS Ward",
                 tag="From anatomy to medicine, organised by phase. Clear concepts, labelled diagrams and viva-ready answers.",
                 count=None, links=[("🧠 Phase 1", "mbbs/"), ("PYQs", "pyq/"), ("📝 Today's quiz", "quiz/")],
                 langs="Medical English and patient-talk Hindi"),
    "personality": dict(theme="th-pd", kicker="Communication · Confidence · Career", title="Growth Studio",
                        tag="The skills no exam tests but every interview does. Speak, lead, focus and grow.",
                        count=None, links=[("🎤 Public speaking", "subjects/pd-public-speaking/"), ("💼 Interview skills", "subjects/pd-interview/"), ("📝 Today's quiz", "quiz/")],
                        langs="Spoken English (UK and US) and more"),
    "global": dict(theme="th-global", kicker="Global Scholars Desk · Learning beyond borders", title="Global Scholars Desk",
                   tag="Science, maths, business and world affairs in clear English, for students in every country.",
                   count=None, links=[("🧭 Common core", "subjects/gl-critical-thinking/"), ("🔐 Cyber Security", "subjects/gl-cybersecurity-fundamentals/"), ("📝 Today's quiz", "quiz/")],
                   langs="French, German, Spanish, Chinese, Japanese, Arabic and many more"),
}
DEPT_MOTIF = {
    "th-school": '<div class="dm dm-school" aria-hidden="true">' + "".join(f'<span style="--i:{i}">{e}</span>' for i, e in enumerate("✏️📐🔬📚🧪🌍🧮🎨")) + '</div>',
    "th-upsc": ('<svg class="dm dm-upsc" viewBox="0 0 240 160" aria-hidden="true"><path d="M20 58 L120 18 L220 58 Z" class="dm-roof"/>'
                + "".join(f'<rect x="{34 + k * 30}" y="64" width="14" height="70" rx="3" style="--i:{k}"/>' for k in range(6))
                + '<rect x="16" y="136" width="208" height="10" rx="3"/><circle cx="120" cy="42" r="9" class="dm-sun"/></svg>'),
    "th-law": ('<svg class="dm dm-law" viewBox="0 0 240 170" aria-hidden="true"><rect x="116" y="20" width="8" height="128" rx="3"/>'
               '<rect x="80" y="146" width="80" height="10" rx="4"/><g class="dm-beam"><rect x="40" y="34" width="160" height="6" rx="3"/>'
               '<path d="M58 40 L36 92 M58 40 L80 92 M182 40 L160 92 M182 40 L204 92" class="dm-str"/>'
               '<path d="M30 92 Q58 116 86 92 Z"/><path d="M154 92 Q182 116 210 92 Z"/></g><circle cx="120" cy="20" r="8"/></svg>'),
    "th-mbbs": ('<svg class="dm dm-mbbs" viewBox="0 0 300 120" aria-hidden="true"><path class="dm-ecg" d="M0 70 H70 L84 70 L94 30 L106 104 L118 52 L128 70 H170 L180 62 L190 70 H300"/>'
                '<g class="dm-cross"><rect x="246" y="10" width="14" height="40" rx="3"/><rect x="233" y="23" width="40" height="14" rx="3"/></g></svg>'),
    "th-pd": '<div class="dm dm-pd" aria-hidden="true"><span class="dm-sunrise"></span>' + "".join(f'<i style="--i:{i}"></i>' for i in range(12)) + '</div>',
    "th-global": ('<div class="dm dm-global" aria-hidden="true"><svg viewBox="0 0 160 160"><circle cx="80" cy="80" r="70"/><ellipse cx="80" cy="80" rx="30" ry="70"/>'
                  '<ellipse cx="80" cy="80" rx="58" ry="70"/><path d="M10 80 H150 M20 45 H140 M20 115 H140"/></svg>'
                  + "".join(f'<b style="--i:{i}">{w}</b>' for i, w in enumerate(["Hello", "Bonjour", "Hola", "नमस्ते", "こんにちは", "مرحبا", "你好", "Jambo", "Olá", "안녕하세요"])) + '</div>'),
}


def lang_row(h, root):
    if not LANG_OPEN:
        return ""
    return ('<a class="dh-lang" href="%slanguages/"><span>\U0001f5e3\ufe0f</span><b>Language courses for this department</b>'
            '<small>%s</small><em>Coming January 2028</em></a>' % (root, ESC(h["langs"])))


LANG_CARD = ('<a class="dept-card dept-card--lang" href="{root}languages/"><span class="dept-ico" aria-hidden="true">🗣️</span>'
             '<b>Language Lab</b><small>22 language courses for students everywhere: English (UK and US), French, German, Spanish, Chinese, Japanese, Arabic and more.</small>'
             '<em>Coming January 2028</em></a>')


def dept_hero(cfg, key, root):
    h = DEPT_HOME[key]
    slugs = [x["slug"] for x in cfg["subjects"] if x.get("dept", "upsc") == key]
    ready = [x for x in slugs if CHAPTERS.get(x)]
    nch = sum(len(CHAPTERS.get(x, [])) for x in slugs)
    count = (f'<div class="dh-count" data-countdown="{h["count"][0]}"><b data-cd-days>–</b><span>{ESC(h["count"][1])}</span></div>' if h["count"] else "")
    chips = "".join(f'<a class="dh-ready" href="{root}subjects/{x}/">✅ {ESC(cfg["subject_map"][x].get("short", cfg["subject_map"][x]["name"]))}</a>' for x in ready[:10])
    ready_html = (f'<div class="dh-readyrow"><span>Complete now:</span>{chips}</div>' if chips else
                  '<div class="dh-readyrow"><span>⏳ Full chapters are being added to this department every few hours.</span></div>')
    links = "".join(f'<a class="btn btn--quiet" href="{root}{u}">{ESC(t)}</a>' for t, u in h["links"])
    return f"""<section class="dhero {h['theme']}">
  <div class="dh-bg" aria-hidden="true"></div>
  <div class="wrap dh-in">
    <div class="dh-text">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><a href="{root}departments/">Departments</a><span>/</span><span>{ESC(h['title'])}</span></nav>
      <p class="dh-kicker">{ESC(h['kicker'])}</p>
      <h1>{ESC(h['title'])}</h1>
      <p class="dh-tag">{ESC(h['tag'])}</p>
      <div class="dh-stats"><span><b>{len(slugs)}</b> subjects</span><span><b>{len(ready)}</b> complete</span><span><b>{nch}</b> chapters</span></div>
      <div class="dh-links"><button class="btn" type="button" data-open-level>📚 Choose my level</button>{links}</div>
    </div>
    <div class="dh-art">{DEPT_MOTIF[h['theme']]}{count}</div>
  </div>
  <div class="wrap">{ready_html}
    {lang_row(h, root)}
  </div>
</section>"""


def with_hero(cfg, key, root, body):
    return dept_hero(cfg, key, root) + body.replace('<div class="wrap page-head">', '<div class="wrap page-head page-head--sub">', 1)


LANG_GROUPS = [
    ("World languages", [("British English", "English (UK)"), ("American English", "English (US)"), ("French", "Français"), ("German", "Deutsch"),
                         ("Spanish", "Español"), ("Russian", "Русский"), ("Chinese (Mandarin)", "中文"), ("Japanese", "日本語"), ("Korean", "한국어"),
                         ("Arabic", "العربية"), ("Hindi", "हिन्दी"), ("Urdu", "اردو")]),
    ("Africa", [("Swahili", "Kiswahili"), ("Hausa", "Hausa"), ("Yoruba", "Yorùbá"), ("Amharic", "አማርኛ"), ("Zulu", "isiZulu")]),
    ("Caribbean", [("Haitian Creole", "Kreyòl ayisyen"), ("Jamaican Patois", "Patwa")]),
    ("South America", [("Portuguese (Brazil)", "Português"), ("Quechua", "Runa Simi"), ("Guaraní", "Avañe'ẽ")]),
]


def build_languages(cfg):
    root = "../"
    groups = "".join(f'<section class="bd-sec"><h2>{ESC(g)}</h2><div class="lang-grid">'
                     + "".join(f'<div class="lang-card"><b>{ESC(n)}</b><span lang="und">{ESC(native)}</span><em>Coming Jan 2028</em></div>' for n, native in items)
                     + "</div></section>" for g, items in LANG_GROUPS)
    n = sum(len(i) for _, i in LANG_GROUPS)
    body = f"""<section class="dhero th-global">
  <div class="dh-bg" aria-hidden="true"></div>
  <div class="wrap dh-in"><div class="dh-text">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>Language Lab</span></nav>
    <p class="dh-kicker">Coming January 2028</p>
    <h1>🗣️ Language Lab</h1>
    <p class="dh-tag">{n} language courses for students everywhere, level by level from beginner: words, grammar, real conversations and pronunciation.</p>
  </div><div class="dh-art">{DEPT_MOTIF['th-global']}</div></div>
</section>
<div class="wrap boards">{groups}<p class="foot-small">Courses for every department are planned too: Legal English for law, Medical English for MBBS and spoken English for interviews.</p></div>"""
    return page(cfg, path="languages/", title="Language Lab: language courses coming January 2028",
                description="Free language courses coming to Aarambh in January 2028: English (UK and US), French, German, Spanish, Russian, Chinese, Japanese, Korean, Arabic, Hindi, Urdu, African, Caribbean and South American languages.",
                body=body, depth=1, body_class="is-dept is-lang")


def build_school(cfg, entries):
    root = "../"
    counts = {}
    for e in entries:
        counts[e["subject"]] = counts.get(e["subject"], 0) + 1
    school = [s for s in cfg["subjects"] if s.get("level") == "school"]
    tabs, panels = [], []
    for k in ["9", "10", "11", "12"]:
        subs = [s for s in school if s["klass"] == k]
        tabs.append(f'<a class="cls-tab" href="#class-{k}" data-cls="{k}"><b>{k}</b><span>Class</span></a>')
        chips = ""
        if k in ("11", "12"):
            chips = ('<div class="stream-chips" role="group" aria-label="Stream"><button type="button" class="is-on" data-stream="">All</button>'
                     + "".join(f'<button type="button" data-stream="{ESC(st)}">{ESC(st)}</button>' for st in STREAMS) + "</div>")
        cards = []
        for s in subs:
            n = counts.get(s["slug"], 0)
            st = s.get("streams", [])
            tag = (" · " + ESC(", ".join(x.replace("Science ", "") for x in st))) if st and len(st) < 4 else ""
            cards.append(
                f'<a class="subj" style="--c:{s.get("color","")}" href="{root}subjects/{s["slug"]}/" data-streams="{ESC("|".join(st))}">'
                f'<span class="subj-ico" aria-hidden="true">{FEEL.get(s["slug"], ("📚",))[0]}</span>'
                f'<span class="subj-paper">{ESC(s["paper"])}{tag}</span>'
                f'<span class="subj-name">{ESC(s.get("short", s["name"]))}</span><span class="subj-blurb">{ESC(s.get("blurb",""))}</span>'
                f'<span class="subj-n">{n_label(n, s["slug"])}</span></a>')
        panels.append(f'<section class="cls-panel" id="class-{k}" data-cls="{k}"><h2>Class {k}</h2>{chips}<div class="subj-grid">{"".join(cards)}</div></section>')
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>School</span></nav>
  <p class="eyebrow">CBSE · NCERT</p>
  <h1>School: Class 9 to 12</h1>
  <p class="lede">Notes for every class and stream: Science (PCM and PCB), Commerce and Humanities, with English for all. Pick your class.</p>
  <nav class="cls-tabs" aria-label="Classes">{''.join(tabs)}</nav>
</div>
<div class="wrap school">{''.join(panels)}</div>"""
    body = with_hero(cfg, "school", root, body)
    return page(cfg, path="school/", title="Class 9 to 12 notes (CBSE / NCERT)",
                description="Free CBSE / NCERT notes for Class 9, 10, 11 and 12: Maths, Science, Social Science, English, Physics, Chemistry, Biology, Accountancy, Business Studies, Economics, History, Political Science, Geography, Sociology and Psychology.",
                body=body, depth=1, body_class="is-school is-dhome", scripts=("school.js?v=" + ASSET_V,))


GLOBAL_NOTE = ('<div class="gl-note"><p><b>🌍 Welcome, global scholar.</b> 140 courses in 7 sections, written in clear English for students in any country: '
               'notes, diagrams, video solutions and practice questions for every chapter.</p>'
               '<p class="foot-small">Every course shows the date we expect to publish its full chapters. Courses are added one by one, so many arrive before their date.</p></div>')


def build_dept_page(cfg, entries, key):
    root = "../"
    d = next(x for x in cfg["departments"] if x["key"] == key)
    counts = {}
    for e in entries:
        counts[e["subject"]] = counts.get(e["subject"], 0) + 1
    groups = {}
    for s in cfg["subjects"]:
        if s.get("dept") == key:
            groups.setdefault(s["group"], []).append(s)
    chips = ('<div class="stream-chips dept-chips" role="group" aria-label="Filter"><button type="button" class="is-on" data-group="">All</button>'
             + "".join(f'<button type="button" data-group="{ESC(g)}">{ESC(g)}</button>' for g in groups) + "</div>") if len(groups) > 1 else ""
    blocks = []
    for g, subs in groups.items():
        items = "".join(
            f'<a class="subj" style="--c:{s.get("color","")}" href="{root}subjects/{s["slug"]}/"><span class="subj-ico" aria-hidden="true">{FEEL.get(s["slug"], ("📚",))[0]}</span><span class="subj-paper">{ESC(s["paper"])}</span>'
            f'<span class="subj-name">{ESC(s["name"])}</span><span class="subj-blurb">{ESC(s.get("blurb",""))}</span><span class="subj-n">{n_label(counts.get(s["slug"],0), s["slug"])}</span></a>' for s in subs)
        blocks.append(f'<section class="subj-group" data-group="{ESC(g)}"><h2>{ESC(g)}</h2><div class="subj-grid">{items}</div></section>')
    n = sum(len(v) for v in groups.values())
    body = f'''<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><a href="{root}departments/">Departments</a><span>/</span><span>{ESC(d["name"])}</span></nav>
  <p class="eyebrow">Department · {n} subjects</p>
  <h1>{d["icon"]} {ESC(d["long"])}</h1>
  <p class="lede">{ESC(d["blurb"])}</p>
  {GLOBAL_NOTE if key == "global" else ""}
  {chips}
</div>
<div class="wrap dept-body">{''.join(blocks)}</div>'''
    body = with_hero(cfg, key, root, body)
    return page(cfg, path=d["path"], title=d["long"] + " notes", description=d["blurb"], body=body, depth=1,
                body_class="is-dept is-dhome", scripts=("school.js?v=" + ASSET_V,))


def build_departments(cfg, entries):
    root = "../"
    counts = {}
    for s in cfg["subjects"]:
        counts[s.get("dept", "upsc")] = counts.get(s.get("dept", "upsc"), 0) + 1
    cards = "".join(
        f'<a class="dept-card" href="{root}{d["path"]}"><span class="dept-ico" aria-hidden="true">{d["icon"]}</span>'
        f'<b>{ESC(d["long"])}</b><small>{ESC(d["blurb"])}</small><em>{counts.get(d["key"],0)} subjects →</em></a>' for d in cfg["departments"]) + (LANG_CARD.replace("{root}", root) if LANG_OPEN else "")
    body = f'''<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>Departments</span></nav>
  <h1>Departments</h1>
  <p class="lede">{len(cfg["subjects"])} subjects across school, UPSC, law and MBBS. Pick where you study, or explore any department.</p>
  <p><button class="btn" type="button" data-open-level>📚 Choose my level</button></p>
</div>
<div class="wrap"><div class="dept-grid">{cards}</div></div>'''
    return page(cfg, path="departments/", title="Departments", description="All departments: School (Class 9–12), UPSC, Law and MBBS.",
                body=body, depth=1, body_class="is-departments")


def build_subjects_index(cfg, entries):
    root = "../"
    counts = {}
    for e in entries:
        counts[e["subject"]] = counts.get(e["subject"], 0) + 1
    groups = {}
    for s in cfg["subjects"]:
        if s.get("dept", "upsc") == "upsc":
            groups.setdefault(s["group"], []).append(s)
    blocks = []
    for g, subs in groups.items():
        items = "".join(
            f'<a class="subj" style="--c:{s.get("color","")}" href="{root}subjects/{s["slug"]}/"><span class="subj-ico" aria-hidden="true">{FEEL.get(s["slug"], ("📚",))[0]}</span><span class="subj-paper">{ESC(s["paper"])}</span>'
            f'<span class="subj-name">{ESC(s["name"])}</span><span class="subj-blurb">{ESC(s.get("blurb",""))}</span><span class="subj-n">{n_label(counts.get(s["slug"],0), s["slug"])}</span></a>' for s in subs)
        blocks.append(f'<section class="subj-group"><h2>{ESC(g)}</h2><div class="subj-grid">{items}</div></section>')
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><a href="{root}departments/">Departments</a><span>/</span><span>UPSC</span></nav>
  <p class="eyebrow">Department</p>
  <h1>🏛️ UPSC & Civil Services</h1>
  <p class="lede">GS Papers I to IV, CSAT, Essay, optionals and current affairs. Every subject has an introduction, notes and important questions.</p>
  <p><a class="btn school-link" href="{root}departments/">See all departments →</a></p>
</div>
<div class="wrap">{''.join(blocks)}</div>"""
    body = with_hero(cfg, "upsc", root, body)
    return page(cfg, path="subjects/", title="Subjects",
                description="Browse UPSC and college notes by subject: History, Art & Culture, Geography, Polity, International Relations, Economy, Internal Security, Sociology, Psychology, Law and more.",
                body=body, depth=1, body_class="is-dhome")


# The 3-second intro on each subject page: scene, the year it travels to (history), and the words that flash past.
INTRO = {
 "ancient-history": {"scene": "timeline", "year": -2600, "marks": [[320, "Gupta age"], [-322, "Mauryan empire"], [-1500, "Vedic age"], [-2600, "Harappan cities"]]},
 "medieval-history": {"scene": "timeline", "year": 1206, "marks": [[1526, "Mughal empire"], [1336, "Vijayanagara"], [1206, "Delhi Sultanate"]]},
 "modern-history": {"scene": "timeline", "year": 1857, "marks": [[1947, "Independence"], [1942, "Quit India"], [1885, "Congress founded"], [1857, "Revolt of 1857"]]},
 "post-independence-india": {"scene": "timeline", "year": 1947, "marks": [[1991, "Economic reforms"], [1966, "Green Revolution"], [1950, "Constitution in force"], [1947, "Independence"]]},
 "world-history": {"scene": "timeline", "year": 1789, "marks": [[1991, "End of the Cold War"], [1939, "Second World War"], [1914, "First World War"], [1789, "French Revolution"]]},
 "art-and-culture": {"scene": "paint", "words": ["Temples", "Paintings", "Music", "Living traditions"]},
 "indian-dance": {"scene": "rhythm", "words": ["Bharatanatyam", "Kathak", "Odissi", "Kathakali"]},
 "geography": {"scene": "globe", "words": ["Mountains", "Rivers", "Monsoon", "Oceans"]},
 "international-relations": {"scene": "globe", "arcs": True, "words": ["Neighbours", "Partners", "Groupings", "Global institutions"]},
 "sociology": {"scene": "network", "words": ["Family", "Caste", "Community", "Change"]},
 "social-development": {"scene": "network", "words": ["Health", "Education", "Inclusion", "Dignity"]},
 "psychology": {"scene": "network", "pulses": True, "words": ["Attitude", "Emotion", "Motivation", "Mind"]},
 "polity": {"scene": "pillars", "words": ["Justice", "Liberty", "Equality", "Fraternity"]},
 "public-administration": {"scene": "pillars", "words": ["Plan", "Organise", "Direct", "Deliver"]},
 "public-policy": {"scene": "pillars", "words": ["Problem", "Policy", "Action", "Impact"]},
 "law-basics": {"scene": "scales", "words": ["Acts", "Rights", "Duties", "Justice"]},
 "economy": {"scene": "chart", "words": ["Growth", "Money", "Markets", "Development"]},
 "internal-security": {"scene": "radar", "words": ["Borders", "Cyber", "Extremism", "Vigilance"]},
 "current-affairs": {"scene": "news", "words": ["Polity", "Economy", "World", "Today"]},
}


# Look and feel of each subject page: icon, mood line, background motif, and one short fact.
FEEL = {
 "ancient-history": ("🏺", "Walk the streets of Harappa and the halls of Pataliputra.", "timeline", "Did you know?", "Dholavira, a Harappan city in Gujarat, became a UNESCO World Heritage Site in 2021."),
 "medieval-history": ("🏰", "Sultans, empires and the age of great forts.", "timeline", "Did you know?", "The Qutub Minar was begun by Qutb-ud-din Aibak and completed by Iltutmish."),
 "modern-history": ("🕊️", "From the Revolt of 1857 to the midnight of freedom.", "timeline", "Did you know?", "The Indian National Congress held its first session in Bombay in 1885, presided over by W.C. Bonnerjee."),
 "post-independence-india": ("🇮🇳", "Building a nation after 1947.", "timeline", "Did you know?", "More than 560 princely states were integrated into the Indian Union after independence."),
 "world-history": ("🌍", "Revolutions and wars that shaped today's world.", "contour", "Did you know?", "The French Revolution is dated from 1789; the Bastille was stormed on 14 July that year."),
 "art-and-culture": ("🎨", "Temples, paintings, music and living traditions.", "swirl", "Did you know?", "The Brihadeeswara temple at Thanjavur was built by the Chola king Rajaraja I."),
 "indian-dance": ("💃", "Rhythm, expression and stories told through movement.", "swirl", "Did you know?", "The Natya Shastra, attributed to Bharata Muni, is the ancient source text of Indian classical dance."),
 "geography": ("🗺️", "Mountains, monsoons, rivers and resources.", "contour", "Did you know?", "Mawsynram in Meghalaya is often cited as one of the wettest places on Earth."),
 "sociology": ("👥", "How Indian society is built, and how it changes.", "network", "Did you know?", "M.N. Srinivas coined the term 'Sanskritisation'."),
 "social-development": ("🤝", "Welfare, inclusion and dignity for every citizen.", "network", "Did you know?", "Kerala's Kudumbashree, launched in 1998, is one of India's largest networks of women's self-help groups."),
 "psychology": ("🧠", "Understanding the mind behind every decision.", "network", "Did you know?", "Daniel Goleman's 1995 book made 'emotional intelligence' a household term."),
 "polity": ("🏛️", "The Constitution, institutions and the working of democracy.", "pillars", "Did you know?", "The Constitution of India came into force on 26 January 1950."),
 "public-administration": ("🏢", "How governments actually get things done.", "pillars", "Did you know?", "Max Weber described the 'ideal type' model of bureaucracy."),
 "public-policy": ("📜", "From an idea to a scheme on the ground.", "pillars", "Did you know?", "NITI Aayog replaced the Planning Commission on 1 January 2015."),
 "international-relations": ("🌐", "India's place in a changing world.", "contour", "Did you know?", "The Non-Aligned Movement held its first summit in Belgrade in 1961."),
 "law-basics": ("⚖️", "Acts, rights and the rule of law.", "pillars", "Did you know?", "The Bharatiya Nyaya Sanhita replaced the Indian Penal Code from 1 July 2024."),
 "economy": ("📈", "Growth, money, markets and development.", "chart", "Did you know?", "The Reserve Bank of India was established on 1 April 1935."),
 "internal-security": ("🛡️", "Keeping the nation safe from within.", "chart", "Did you know?", "CERT-In is India's national agency for responding to cyber security incidents."),
 "current-affairs": ("📰", "Today's news, linked to tomorrow's exam.", "news", "Study tip", "For every news item, ask which syllabus topic it belongs to. That link is what the exam tests."),
}

# Scene for each subject page, and the eras that history subjects "time travel" through (year < 0 means BCE).
SCENE = {"ancient-history": "time", "medieval-history": "time", "modern-history": "time", "post-independence-india": "time",
         "world-history": "time", "geography": "globe", "international-relations": "globe", "current-affairs": "globe",
         "art-and-culture": "temple", "indian-dance": "dance", "polity": "chakra", "public-administration": "chakra",
         "public-policy": "chakra", "law-basics": "scales", "economy": "chart", "internal-security": "radar",
         "sociology": "network", "social-development": "network", "psychology": "network"}
ERAS = {
 "ancient-history": [(-2600, "c. 2600 BCE", "Harappan cities"), (-1500, "c. 1500 BCE", "Vedic Age"), (-600, "c. 600 BCE", "Mahajanapadas"),
                     (-322, "322 BCE", "Mauryan Empire"), (100, "1st century CE", "Kushanas & Satavahanas"), (320, "c. 320 CE", "Gupta Age"), (606, "606 CE", "Harsha")],
 "medieval-history": [(750, "c. 750", "Tripartite struggle"), (850, "c. 850", "Rise of the Cholas"), (1206, "1206", "Delhi Sultanate"),
                      (1336, "1336", "Vijayanagara"), (1526, "1526", "Mughals at Panipat"), (1556, "1556", "Akbar"), (1707, "1707", "Death of Aurangzeb")],
 "modern-history": [(1757, "1757", "Battle of Plassey"), (1857, "1857", "Revolt of 1857"), (1885, "1885", "Congress founded"),
                    (1905, "1905", "Partition of Bengal"), (1920, "1920", "Non-Cooperation"), (1930, "1930", "Dandi March"),
                    (1942, "1942", "Quit India"), (1947, "1947", "Independence")],
 "post-independence-india": [(1947, "1947", "Independence"), (1950, "1950", "Constitution in force"), (1951, "1951", "First general election"),
                             (1956, "1956", "States reorganised"), (1971, "1971", "Bangladesh war"), (1975, "1975", "Emergency"), (1991, "1991", "Economic reforms")],
 "world-history": [(1760, "c. 1760", "Industrial Revolution"), (1776, "1776", "American Revolution"), (1789, "1789", "French Revolution"),
                   (1871, "1871", "Germany unified"), (1914, "1914", "First World War"), (1917, "1917", "Russian Revolution"),
                   (1939, "1939", "Second World War"), (1945, "1945", "United Nations"), (1991, "1991", "End of the Cold War")],
}


# Class 9-12 (CBSE): look, intro and a study tip for each kind of subject.
SCHOOL_KIND = {
 "maths": ("➗", "Patterns, proofs and problem-solving, one step at a time.", "chart", {"scene": "chart", "words": ["Numbers", "Algebra", "Geometry", "Practice"]}, "Solve every NCERT exercise first: most board questions follow their pattern."),
 "science": ("🔬", "How the world works, from atoms to living things.", "network", {"scene": "network", "pulses": True, "words": ["Matter", "Motion", "Life", "Energy"]}, "Draw neat labelled diagrams and write units with every numerical answer."),
 "social-science": ("🌏", "The past, the land, the people and how we govern ourselves.", "contour", {"scene": "globe", "words": ["History", "Geography", "Democracy", "Economy"]}, "Learn key terms in your own words, then practise 3- and 5-mark answers."),
 "english": ("📖", "Read well, write clearly, speak with confidence.", "news", {"scene": "news", "words": ["Reading", "Writing", "Grammar", "Literature"]}, "Practise one writing task every week with a timer, and check the format."),
 "physics": ("⚛️", "Forces, fields and the laws behind everything that moves.", "swirl", {"scene": "rhythm", "words": ["Motion", "Energy", "Waves", "Fields"]}, "Write the formula, put in values with units, then box the answer."),
 "chemistry": ("🧪", "Atoms, bonds and the reactions that change matter.", "network", {"scene": "network", "words": ["Atoms", "Bonds", "Reactions", "Compounds"]}, "Balance every equation you write, and learn named reactions with one example."),
 "biology": ("🧬", "Life, from a single cell to whole ecosystems.", "network", {"scene": "network", "pulses": True, "words": ["Cells", "Genes", "Body", "Ecology"]}, "Diagrams score: practise drawing and labelling the important ones."),
 "accountancy": ("🧾", "Recording, balancing and understanding money.", "chart", {"scene": "chart", "words": ["Journal", "Ledger", "Balance", "Statements"]}, "Practise entries daily, and always show working notes and formats."),
 "business-studies": ("💼", "How businesses are organised and managed.", "pillars", {"scene": "pillars", "words": ["Plan", "Organise", "Lead", "Control"]}, "Learn each principle or function with one real-life example."),
 "economics": ("📈", "How people, firms and nations make choices.", "chart", {"scene": "chart", "words": ["Demand", "Supply", "Income", "Growth"]}, "Draw and label every diagram, then explain it in two or three lines."),
 "history": ("📜", "Stories of people, places and power through time.", "timeline", None, "Make a timeline of key dates and revise it every week."),
 "political-science": ("🏛️", "Power, rights and how democracies work.", "pillars", {"scene": "pillars", "words": ["Constitution", "Rights", "Institutions", "Democracy"]}, "Link each concept to an Article or a real event in India."),
 "geography": ("🗺️", "The Earth's surface and the people who live on it.", "contour", {"scene": "globe", "words": ["Landforms", "Climate", "Resources", "People"]}, "Practise map work every week; map questions are easy marks."),
 "sociology": ("👥", "Society, groups and how they change.", "network", {"scene": "network", "words": ["Family", "Groups", "Culture", "Change"]}, "Define each concept and add one example from Indian society."),
 "psychology": ("🧠", "Understanding how people think, feel and behave.", "network", {"scene": "network", "pulses": True, "words": ["Mind", "Learning", "Memory", "Self"]}, "Link every concept to an everyday example from your own life."),
}
SCHOOL_HISTORY_INTRO = {
 "11": {"scene": "timeline", "year": -3200, "marks": [[1789, "Age of revolutions"], [-27, "Roman Empire"], [-3200, "Early writing in Mesopotamia"]]},
 "12": {"scene": "timeline", "year": -2600, "marks": [[1950, "Constitution in force"], [1857, "Revolt of 1857"], [1526, "Mughal empire"], [-2600, "Harappan cities"]]},
}


AREA_FEEL = {   # school subjects added later: by area -> (motif, intro scene, words, tip)
 "Languages": ("news", {"scene": "news", "words": ["Reading", "Writing", "Grammar", "Literature"]}, "Read a little every day and practise one writing task each week."),
 "Computers": ("network", {"scene": "network", "pulses": True, "words": ["Logic", "Code", "Data", "Build"]}, "Type and run every program yourself; reading code is not enough."),
 "Maths": ("chart", {"scene": "chart", "words": ["Numbers", "Algebra", "Calculus", "Statistics"]}, "Practise a few problems daily and keep a formula sheet."),
 "Science": ("network", {"scene": "network", "words": ["Concepts", "Methods", "Experiments", "Applications"]}, "Draw diagrams and connect every concept to a real-world use."),
 "Health and life": ("swirl", {"scene": "rhythm", "words": ["Health", "Body", "Care", "Practice"]}, "Link theory to practice and keep your practical record neat."),
 "Commerce": ("chart", {"scene": "chart", "words": ["Business", "Money", "Markets", "Growth"]}, "Learn each concept with a real Indian business example."),
 "Humanities": ("pillars", {"scene": "pillars", "words": ["Ideas", "Society", "Law", "Culture"]}, "Explain each idea in your own words with one example."),
 "Arts": ("swirl", {"scene": "paint", "words": ["Form", "Colour", "Rhythm", "Expression"]}, "Practise regularly and keep a record of your practical work."),
}
DEPT_FEEL = {   # law, MBBS, personality and new UPSC subjects
 "law": ("pillars", {"scene": "scales", "words": ["Acts", "Cases", "Rights", "Justice"]}, "Quote the section and a leading case in every answer."),
 "mbbs": ("network", {"scene": "network", "pulses": True, "words": ["Structure", "Function", "Disease", "Care"]}, "Make flowcharts and diagrams; revise with past university questions."),
 "personality": ("swirl", {"scene": "rhythm", "words": ["Confidence", "Clarity", "Focus", "Growth"]}, "Try one small exercise from each note in real life this week."),
 "upsc": ("contour", {"scene": "globe", "words": ["Concepts", "Current affairs", "Practice", "Revision"]}, "Read, make short notes, then test yourself with previous-year questions."),
 "global": ("contour", {"scene": "globe", "words": ["Learn", "Connect", "Explore", "Grow"]}, "Read a chapter, watch its video solutions, then explain it to a friend in your own words."),
}
UPSC_NEW_INTRO = {
 "environment-ecology": {"scene": "globe", "words": ["Ecosystems", "Biodiversity", "Climate", "Conservation"]},
 "science-technology": {"scene": "radar", "words": ["Space", "Biotech", "IT", "Defence"]},
 "agriculture": {"scene": "chart", "words": ["Crops", "Irrigation", "MSP", "Reforms"]},
 "disaster-management": {"scene": "radar", "words": ["Hazards", "Preparedness", "Response", "Recovery"]},
 "ethics": {"scene": "scales", "words": ["Values", "Integrity", "Empathy", "Probity"]},
 "essay": {"scene": "paint", "words": ["Think", "Plan", "Write", "Refine"]},
 "csat-quant": {"scene": "chart", "words": ["Numbers", "Ratios", "Speed", "Data"]},
 "csat-reasoning": {"scene": "network", "words": ["Logic", "Patterns", "Puzzles", "Decisions"]},
 "csat-comprehension": {"scene": "news", "words": ["Read", "Infer", "Eliminate", "Answer"]},
 "optional-anthropology": {"scene": "timeline", "year": -300000, "marks": [[-10000, "Farming begins"], [-70000, "Humans spread across the world"], [-300000, "Earliest Homo sapiens"]]},
 "optional-psir": {"scene": "pillars", "words": ["Theory", "Thinkers", "India", "World"]},
 "optional-philosophy": {"scene": "network", "pulses": True, "words": ["Knowledge", "Reality", "Ethics", "Mind"]},
}


def fill_school_feel(cfg):
    for s in cfg["subjects"]:
        slug = s["slug"]
        if slug in FEEL and slug in INTRO:
            continue
        if s.get("level") == "school":
            kind = slug.split("-", 1)[1]
            if kind in SCHOOL_KIND:
                icon, mood, motif, intro, tip = SCHOOL_KIND[kind]
                if intro is None:
                    intro = SCHOOL_HISTORY_INTRO.get(s["klass"], SCHOOL_HISTORY_INTRO["12"])
            else:
                motif, intro, tip = AREA_FEEL.get(s.get("area", ""), AREA_FEEL["Science"])
                icon, mood = s.get("icon", "📚"), s.get("blurb", "")
            FEEL.setdefault(slug, (icon, mood, motif, "Study tip", tip))
            INTRO.setdefault(slug, intro)
        else:
            motif, intro, tip = DEPT_FEEL.get(s.get("dept", "upsc"), DEPT_FEEL["upsc"])
            FEEL.setdefault(slug, (s.get("icon", "📚"), s.get("blurb", ""), motif, "Study tip", tip))
            INTRO.setdefault(slug, UPSC_NEW_INTRO.get(slug, intro))


def build_subject(cfg, subj, entries):
    root = "../../"
    mine = [e for e in entries if e["subject"] == subj["slug"]]
    notes = [e for e in mine if e["kind"] == "note"]
    qs = [e for e in mine if e["kind"] == "question"]

    def block(title, items):
        if not items:
            return ""
        return f'<section class="sub-sec"><h2>{title} <span class="n">{len(items)}</span></h2><div class="grid">{"".join(entry_card(cfg, e, root) for e in items)}</div></section>'

    content = chapters_block(subj, CHAPTERS.get(subj["slug"], []), root) + block("Notes", notes) + block("Important questions", qs)
    if not CHAPTERS.get(subj["slug"]) and subj.get("dept") != "global":
        done_n = sum(1 for x in cfg["subjects"] if CHAPTERS.get(x["slug"]))
        what = "selected important topics" if (notes or qs) else "an introduction to the subject"
        content = (f'<section class="soon-box" role="note"><p class="soon-t">📖 Full chapter-wise notes are on the way</p>'
                   f'<p>Right now this page has {what}. Complete notes for every chapter, with practice questions and video solutions, '
                   f'are being added subject by subject ({done_n} of {len(cfg["subjects"])} subjects done so far). Class 12 subjects come first.</p>'
                   f'<p class="soon-s">Want this subject sooner? Tell us on the <a href="{root}feedback/">Feedback page</a>.</p></section>') + content
    if not content:
        content = '<section class="sub-sec"><p class="empty">Notes for this subject are being added. Check back soon.</p></section>'
    intro_path = os.path.join(ROOT, "content", "subjects", subj["slug"] + ".md")
    if os.path.exists(intro_path):
        with open(intro_path, encoding="utf-8") as f:
            intro_html, _ = markdown(f.read())
        content = (f'<section class="sub-intro" style="--c:{subj.get("color","")}"><div class="sheet sheet--intro">'
                   f'<p class="eyebrow">Introduction</p><div class="prose">{intro_html}</div></div></section>') + content
    content = content + f'<section class="sub-sec">{safety_note(cfg, subj, root)}</section>'
    icon, mood, motif, flabel, fact = FEEL.get(subj["slug"], ("📚", subj.get("blurb", ""), "timeline", "", ""))
    if subj.get("level") == "school":
        st = subj.get("streams", [])
        eyebrow = ESC(subj["paper"]) + (" · " + ESC(" · ".join(st)) if st and len(st) < 4 else (" · All streams" if st else ""))
    else:
        eyebrow = ESC(subj["paper"]) + " · " + ESC(subj["group"])
    if subj.get("level") == "school":
        crumbs = (f'<a href="{root}">Home</a><span>/</span><a href="{root}school/">School</a><span>/</span>'
                  f'<a href="{root}school/#class-{subj["klass"]}">Class {subj["klass"]}</a><span>/</span><span>{ESC(subj.get("short", subj["name"]))}</span>')
    elif subj.get("dept") in ("law", "mbbs", "personality"):
        d = next(x for x in cfg["departments"] if x["key"] == subj["dept"])
        crumbs = (f'<a href="{root}">Home</a><span>/</span><a href="{root}{d["path"]}">{ESC(d["name"])}</a><span>/</span>'
                  f'<span>{ESC(subj["name"])}</span>')
    else:
        crumbs = f'<a href="{root}">Home</a><span>/</span><a href="{root}subjects/">UPSC</a><span>/</span><span>{ESC(subj["name"])}</span>'
    sparks = "".join(f'<i style="--x:{(i*37)%100}%;--y:{(i*53+11)%100}%;--t:{6+(i*7)%9}s;--dl:-{(i*13)%10}s"></i>' for i in range(14))
    fact_html = f'<p class="sp-fact"><b>{ESC(flabel)}</b> {ESC(fact)}</p>' if fact else ""
    scene = SCENE.get(subj["slug"], "network")
    eras = ERAS.get(subj["slug"], [])
    eras_attr = ESC(json.dumps([{"y": y, "l": l, "t": t} for y, l, t in eras], ensure_ascii=False))
    tl = ""
    if eras:
        tl = ('<section class="tl" aria-label="Timeline"><div class="wrap"><p class="tl-cap">Travel through time</p><ol class="tl-track">' +
              "".join(f'<li class="tl-era" style="--i:{i}"><span class="tl-dot"></span><b>{ESC(l)}</b><span>{ESC(t)}</span></li>' for i, (y, l, t) in enumerate(eras)) +
              '</ol></div></section>')
    body = f"""<section class="sp sp--{motif}" style="--c:{subj.get('color','')}">
  <div class="sp-motif" aria-hidden="true"></div><div class="sp-sparks" aria-hidden="true">{sparks}</div>
  <div class="wrap sp-in">
    <nav class="crumbs" aria-label="Breadcrumb">{crumbs}</nav>
    <div class="sp-row">
      <div class="sp-text">
        <p class="eyebrow">{eyebrow}</p>
        <h1>{ESC(subj['name'])}</h1>
        <p class="sp-mood">{ESC(mood)}</p>
        <p class="lede">{ESC(subj.get('blurb',''))}</p>
        <p class="sp-chips"><span>📘 {len(notes)} {'note' if len(notes)==1 else 'notes'}</span><span>❓ {len(qs)} question {'set' if len(qs)==1 else 'sets'}</span></p>
      </div>
      <div class="scene" data-scene="{scene}" data-eras="{eras_attr}" data-icon="{icon}" aria-hidden="true"></div>
    </div>
    {fact_html}
  </div>
</section>
<div style="--c:{subj.get('color','')}">{tl}</div>
<div class="wrap sp-body" style="--c:{subj.get('color','')}">{content}</div>"""
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": cfg["base_url"] + "/"},
        {"@type": "ListItem", "position": 2, "name": "Subjects", "item": cfg["base_url"] + "/subjects/"},
        {"@type": "ListItem", "position": 3, "name": subj["name"], "item": cfg["base_url"] + "/subjects/%s/" % subj["slug"]}]}]
    return page(cfg, path="subjects/%s/" % subj["slug"], title="%s notes and questions" % subj["name"],
                noindex=not (notes or qs or CHAPTERS.get(subj["slug"])),
                description="%s notes and important questions for UPSC (%s) and college exams. %s" % (subj["name"], subj["paper"], subj.get("blurb", "")),
                body=body, depth=2, jsonld=ld, body_class="is-subject",
                intro=dict(INTRO.get(subj["slug"], {"scene": "timeline", "year": 1900, "words": []}),
                           slug=subj["slug"], name=subj["name"], color=subj.get("color", "#36e2ff"), icon=icon))


# ---------------------------------------------------------------- chapters (content/chapters/<subject>/NN-name.md)
def content_status(cfg):
    """Private-panel overview: per subject, live chapters and the official chapter names still to come.
    Read by the admin app's Content tab. No student data."""
    def rd(path, default):
        try:
            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default
    syl = rd("content/syllabus.json", {})
    prio = rd("ops/priority.json", [])
    claims = rd("ops/claims.json", {})
    now = dt.datetime.now().timestamp()
    base = os.path.join(ROOT, "content", "chapters")
    order = {slug: i for i, slug in enumerate(prio)}
    rows = []
    def hidden_chapters(slug):   # titles of chapters of a hidden subject, read straight from the files
        out, folder = [], os.path.join(ROOT, "content", "chapters", slug)
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            m = re.match(r"^(\d\d)-([a-z0-9-]+)\.md$", name)
            if m:
                with open(os.path.join(folder, name), encoding="utf-8") as f:
                    t = re.search(r"(?m)^title:\s*(.+)$", f.read(3000))
                out.append({"num": int(m.group(1)), "slug": m.group(2), "title": t.group(1).strip() if t else m.group(2)})
        return out
    for s in cfg["all_subjects"]:
        slug = s["slug"]
        chs = hidden_chapters(slug) if slug in HIDDEN else ALLCH.get(slug, [])
        done = os.path.exists(os.path.join(base, slug, "COMPLETE"))
        names = syl.get(slug, [])
        live = [[c["num"], c["title"].split(" — ")[0], c["slug"], (slug + "/" + c["slug"]) in VIS["chapters"]] for c in chs]
        rows.append({"slug": slug, "name": s["name"], "dept": s.get("dept", "upsc"), "klass": s.get("klass", ""),
                     "group": s["group"], "live": live, "upcoming": [] if done else names[len(chs):],
                     "total": len(chs) if done else (max(len(names), len(chs)) or 0),
                     "status": "complete" if done else ("progress" if chs else "upcoming"),
                     "hidden": bool(s.get("hidden")), "dept_hidden": s.get("dept", "upsc") in VIS["depts"],
                     "working": bool(claims.get(slug, 0) > now), "queue": order.get(slug, -1) + 1 if slug in order else 0})
    return {"hidden_depts": VIS["depts"], "updated": dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).isoformat(timespec="minutes"), "subjects": rows}


def load_chapters(cfg):
    base = os.path.join(ROOT, "content", "chapters")
    out, problems = {}, []
    if not os.path.isdir(base):
        return out, problems
    for subj in sorted(os.listdir(base)):
        folder = os.path.join(base, subj)
        if not os.path.isdir(folder):
            continue
        if subj in HIDDEN:
            continue
        if subj not in cfg["subject_map"]:
            problems.append(f"content/chapters/{subj}: no such subject in config.json")
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".md"):
                continue
            where = f"content/chapters/{subj}/{name}"
            m = re.match(r"^(\d{2})-([a-z0-9-]+)\.md$", name)
            if not m:
                problems.append(f"{where}: file name must look like 01-chapter-name.md")
                continue
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                raw = f.read()
            fm = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
            if not fm:
                problems.append(f"{where}: missing front matter")
                continue
            meta = {}
            for line in fm.group(1).split("\n"):
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            body = fm.group(2).strip()
            if not meta.get("title"):
                problems.append(f"{where}: title is required")
            if len(body) < 600:
                problems.append(f"{where}: chapter body is too short ({len(body)} characters)")
            if "## Practice questions" not in body:
                problems.append(f"{where}: needs a '## Practice questions' section")
            if "## Previous-year questions" in body:
                pyq = body.split("## Previous-year questions", 1)[1].split("\n## ", 1)[0]
                for qline in re.findall(r"(?m)^\d+\.\s.*$", pyq):
                    if not re.search(r"\((?:CBSE|UPSC|CLAT|AILET|NEET|AIIMS|State)[^)]*(?:19|20)\d\d[^)]*\)", qline):
                        problems.append(f"{where}: every previous-year question needs a source tag like (CBSE 2024) or (UPSC CSE 2019)")
                        break
            if ("## Think deeper" not in body or "### Short answer" not in body or "### Long answer" not in body
                    or body.count("::: solve") < 3):
                problems.append(f"{where}: needs '## Think deeper' with '### Short answer' and '### Long answer' questions and at least 3 '::: solve' video solutions")
            if re.search(r"(?i)assertion\s*[:–-]|choose:\s*\(a\)", body.split("## Think deeper", 1)[-1].split("## Practice questions", 1)[0]):
                problems.append(f"{where}: Think deeper must be written-answer questions, not MCQ or assertion–reason")
            for d in DIAGRAM_REF.findall(body):
                if not os.path.exists(os.path.join(ROOT, "content", d)):
                    problems.append(f"{where}: diagram {d} not found in content/")
            out.setdefault(subj, []).append({"subject": subj, "num": int(m.group(1)), "slug": m.group(2),
                                             "title": meta.get("title", m.group(2)), "summary": meta.get("summary", ""),
                                             "body": body})
    for subj, chs in out.items():
        nums = [c["num"] for c in chs]
        if nums != list(range(1, len(chs) + 1)):
            problems.append(f"content/chapters/{subj}: chapters must be numbered 01, 02, 03 … without gaps")
    return out, problems


DIAGRAM_REF = re.compile(r"\]\((diagrams/[a-z0-9-]+/[a-z0-9-]+\.svg)\)")
SVG_BAD = re.compile(r"<script|\bon[a-z]+\s*=|javascript:|<foreignObject|<iframe|<image[^>]+href=\"http", re.I)


def check_diagrams():
    problems = []
    base = os.path.join(ROOT, "content", "diagrams")
    if not os.path.isdir(base):
        return problems
    for dirpath, _, files in os.walk(base):
        for name in files:
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, ROOT)
            if not name.endswith(".svg"):
                problems.append(f"{rel}: only .svg diagrams are allowed")
                continue
            with open(path, encoding="utf-8") as f:
                svg = f.read()
            if not svg.lstrip().startswith("<svg") or SVG_BAD.search(svg):
                problems.append(f"{rel}: diagram must be a plain <svg> with no scripts, event handlers or external links")
    return problems


def chapter_toc(toc):
    if len([t for t in toc if t[0] == 2]) < 3:
        return ""
    return '<nav class="toc" aria-label="In this chapter"><p>In this chapter</p><ol>%s</ol></nav>' % "".join(
        f'<li class="toc-{lvl}"><a href="#{hid}">{ESC(txt)}</a></li>' for lvl, hid, txt in toc if lvl == 2)


def build_chapter(cfg, subj, ch, prev_c, next_c, total):
    root = "../../../"
    html, toc = markdown(ch["body"])
    html = html.replace("__ROOT__", root)
    base = f'{root}subjects/{subj["slug"]}/'
    pn = '<nav class="pn" aria-label="Chapters">%s%s</nav>' % (
        f'<a class="pn-prev" href="{base}{prev_c["slug"]}/"><span>Chapter {prev_c["num"]}</span>{ESC(prev_c["title"])}</a>' if prev_c else "<span></span>",
        f'<a class="pn-next" href="{base}{next_c["slug"]}/"><span>Chapter {next_c["num"]}</span>{ESC(next_c["title"])}</a>' if next_c else "")
    minutes = max(1, round(len(plain(ch["body"]).split()) / 200))
    body = f"""<article class="entry entry--note chapter" style="--c:{subj.get('color','')}">
  <div class="wrap entry-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><a href="{base}">{ESC(subj['name'])}</a><span>/</span><span>Chapter {ch['num']}</span></nav>
    <p class="eyebrow"><span class="kind">Chapter {ch['num']} of {total}</span> · {ESC(subj.get('paper',''))}</p>
    <h1>{ESC(ch['title'])}</h1>
    <p class="entry-meta"><span class="rt">{minutes} min read</span> · Notes, diagrams and practice questions</p>
    <div class="entry-actions">
      <button class="btn" type="button" data-print>⬇ Download this chapter (PDF)</button>
      <a class="btn btn--quiet" href="{base}all/">⬇ Whole subject (PDF)</a>
      <button class="btn btn--quiet" type="button" data-save data-key="{subj['slug']}/{ch['slug']}" data-title="{ESC(ch['title'])}" data-sub="{ESC(subj['name'])}">☆ Save</button>
      <button class="btn btn--quiet" type="button" data-share>Copy link</button>
      {wa_link(cfg, f"subjects/{subj['slug']}/{ch['slug']}/", ch['title'] + ' (' + subj['name'] + ')')}
      {report_link(cfg, subj['name'] + ' / Chapter ' + str(ch['num']) + ' ' + ch['title'])}
    </div>
  </div>
  <div class="wrap entry-grid">
    {chapter_toc(toc)}
    <div class="sheet">{mindmap_html(ch['title'], ch['body'], subj)}<div class="prose">
{html}
    </div></div>
  </div>
  <div class="wrap">{safety_note(cfg, subj, root, subj['name'] + ' / Chapter ' + str(ch['num']) + ' ' + ch['title'])}</div>
  <div class="wrap ch-end">
    <button class="btn ch-done" type="button" data-done data-key="{subj['slug']}/{ch['slug']}" data-subj="{subj['slug']}" data-title="{ESC(ch['title'])}" data-sub="{ESC(subj['name'])}">✓ Mark this chapter as done</button>
    <p class="ch-report">Spotted an error in this chapter? {report_link(cfg, subj['name'] + ' / Chapter ' + str(ch['num']) + ' ' + ch['title'], 'lnk')} and it will be checked and fixed.</p>
  </div>
  <div class="wrap">{pn}</div>
</article>"""
    desc = (ch["summary"] or plain(ch["body"], 155))[:160]
    return page(cfg, path=f'subjects/{subj["slug"]}/{ch["slug"]}/', title=f'{ch["title"]} · {subj["name"]}',
                description=desc, body=body, depth=3, og_type="article", body_class="is-entry is-chapter")


def build_subject_all(cfg, subj, chs):
    root = "../../../"
    parts = []
    for ch in chs:
        html, _ = markdown(ch["body"])
        html = html.replace("__ROOT__", root)
        parts.append(f'<section class="sheet all-ch" id="ch-{ch["num"]}"><p class="eyebrow">Chapter {ch["num"]}</p><h2 class="all-title">{ESC(ch["title"])}</h2>{mindmap_html(ch["title"], ch["body"], subj)}<div class="prose">{html}</div></section>')
    contents = "".join(f'<li><a href="#ch-{c["num"]}">{ESC(c["title"])}</a></li>' for c in chs)
    body = f"""<article class="entry entry--note all-book" style="--c:{subj.get('color','')}">
  <div class="wrap entry-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><a href="{root}subjects/{subj['slug']}/">{ESC(subj['name'])}</a><span>/</span><span>All chapters</span></nav>
    <p class="eyebrow">Complete notes · {len(chs)} chapters</p>
    <h1>{ESC(subj['name'])}: all chapters</h1>
    <p class="entry-meta">Every chapter on one page, ready to save as a single PDF.</p>
    <div class="entry-actions"><button class="btn" type="button" data-print>⬇ Download whole subject (PDF)</button></div>
  </div>
  <div class="wrap"><nav class="sheet all-contents" aria-label="Contents"><h2>Contents</h2><ol>{contents}</ol></nav>{''.join(parts)}</div>
</article>"""
    return page(cfg, path=f'subjects/{subj["slug"]}/all/', title=f'{subj["name"]}: complete notes (all chapters)',
                description=f'All {len(chs)} chapters of {subj["name"]} with notes, diagrams and practice questions.',
                body=body, depth=3, body_class="is-entry is-all")


def wa_link(cfg, path, title):
    from urllib.parse import quote
    url = cfg["base_url"] + "/" + path
    return ('<a class="btn btn--quiet btn--wa" href="https://wa.me/?text=%s" target="_blank" rel="noopener noreferrer">'
            '🟢 Share on WhatsApp</a>' % ESC(quote(f"{title}: free notes on Aarambh {url}", safe="")))


def report_link(cfg, label, cls="btn btn--quiet"):
    from urllib.parse import quote
    form, field = cfg.get("review_form_url"), cfg.get("review_entry_note")
    if not form or not field:
        return ""
    href = f"{form}?usp=pp_url&{field}=" + quote(f"[MISTAKE] {label}. What is wrong: ", safe="")
    return f'<a class="{cls} btn--report" href="{ESC(href)}" target="_blank" rel="noopener noreferrer">⚠ Report a mistake</a>'


MM_SKIP = ("think deeper", "practice questions", "previous-year questions", "answers", "common mistakes", "summary", "key terms", "quick revision")
MM_WEAK = {"the same", "uses", "use", "note", "example", "remember", "important", "not", "only", "both", "always", "never", "true", "false", "yes", "no"}
MM_COLORS = ["#36e2ff", "#ff9f1c", "#b388ff", "#3ee07a", "#ff5c8a", "#ffd166", "#60a5fa", "#2dd4bf"]


def _mm_plain(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[*_`>#]", "", t).strip(" -•\t")
    return re.sub(r"\s+", " ", t).strip()


def _mm_short(t, n=120):
    t = _mm_plain(t)
    if len(t) <= n:
        return t
    cut = t[:n]
    k = max(cut.rfind(". "), cut.rfind("; "), cut.rfind(", "))
    return (cut[:k] if k > 50 else cut.rsplit(" ", 1)[0]) + "…"


def mindmap_data(body):
    """[(branch, [(point, detail), ...]), ...]. A hand-written '::: mindmap' block wins
    ('- Branch: point => detail; point2 => detail2'); otherwise built from ## sections, ### headings / key bold terms."""
    lines = body.split("\n")
    for i, ln in enumerate(lines):
        if ln.strip() == "::: mindmap":
            br = []
            for t in lines[i + 1:]:
                t = t.strip()
                if t == ":::":
                    break
                if t.startswith("- ") and ":" in t:
                    name, rest = t[2:].split(":", 1)
                    pts = []
                    for x in rest.split(";"):
                        if not x.strip():
                            continue
                        pt, _, det = x.partition("=>")
                        pts.append((pt.strip(), det.strip()))
                    br.append((name.strip(), pts[:5]))
            return br
    br, cur, h3 = [], None, None
    for ln in lines:
        if ln.startswith("## "):
            name = ln[3:].strip()
            cur = None if name.lower().startswith(MM_SKIP) else {"n": name, "h": [], "b": []}
            h3 = None
            if cur:
                br.append(cur)
        elif cur and ln.startswith("### "):
            h3 = [ln[4:].strip(), ""]
            cur["h"].append(h3)
        elif cur and ln.strip():
            if h3 is not None and not h3[1] and not ln.lstrip().startswith(("|", "!", ":::")):
                h3[1] = _mm_short(ln, 130)
            for b in re.findall(r"\*\*([^*]{3,38})\*\*", ln):
                b = b.strip().rstrip(":")
                if len(b) < 4 or re.match(r"^[₹$€£\d.,\s]+(\s?[a-zA-Z]{0,4})?$", b) or b.lower() in MM_WEAK:
                    continue
                if b not in [x[0] for x in cur["b"]]:
                    det = _mm_short(ln, 120)
                    cur["b"].append((b, "" if _mm_plain(det).lower() == b.lower() else det))
    return [(c["n"], [tuple(x) for x in (c["h"] or c["b"])][:4]) for c in br]


MM_DEPTS = ("upsc", "law", "mbbs", "global")   # owner, 20 Dec 2026: mind maps for higher exams and courses only, not school


def mindmap_html(title, body, subj=None):
    if not subj or subj.get("dept", "upsc") not in MM_DEPTS:
        return ""
    br = mindmap_data(body)
    if len(br) < 3:
        return ""
    br = br[:8]
    data = {"t": title, "k": [{"t": _mm_plain(n), "k": [{"t": _mm_plain(p), "k": ([{"t": d}] if d else [])} for p, d in pts]} for n, pts in br]}
    items = "".join(
        f'<li style="--k:{MM_COLORS[i % len(MM_COLORS)]}"><b>{inline(n)}</b>'
        + (f'<ul>{"".join(f"<li>{inline(p)}" + (f"<small>{ESC(d)}</small>" if d else "") + "</li>" for p, d in pts)}</ul>' if pts else "") + "</li>"
        for i, (n, pts) in enumerate(br))
    return (f'<section class="mm" aria-label="Mind map of this chapter" data-mm="{ESC(json.dumps(data, ensure_ascii=False))}">'
            f'<p class="mm-h">🧠 Mind map · tap to grow, tap again to close</p>'
            f'<div class="mm-static"><div class="mm-core"><span>{ESC(title)}</span></div><ul class="mm-br">{items}</ul></div></section>')


def chapters_block(subj, chs, root):
    if not chs:
        return ""
    items = "".join(
        f'<a class="ch-row" data-ck="{subj["slug"]}/{c["slug"]}" href="{root}subjects/{subj["slug"]}/{c["slug"]}/"><span class="ch-n">{c["num"]:02d}</span>'
        f'<span class="ch-t">{ESC(c["title"])}</span><span class="ch-go">Read →</span></a>' for c in chs)
    return (f'<section class="sub-sec chapters"><div class="ch-head"><h2>Chapters <span class="n">{len(chs)}</span></h2>'
            f'<a class="btn" href="{root}subjects/{subj["slug"]}/all/">⬇ Download all chapters (PDF)</a></div>'
            f'<div class="ch-prog" data-ch-prog="{subj["slug"]}" data-total="{len(chs)}" hidden><span class="chp-bar"><i></i></span><span class="chp-t"></span></div>'
            f'<div class="ch-list">{items}</div></section>')


def build_entry(cfg, e, prev_e, next_e):
    root = "../../"
    subj = cfg["subject_map"].get(e["subject"], {"name": e["subject"], "paper": "", "slug": e["subject"]})
    body_html, toc = markdown(e["body"])
    body_html = body_html.replace("__ROOT__", root)
    toc_html = ""
    if len([t for t in toc if t[0] == 2]) >= 3:
        toc_html = '<nav class="toc" aria-label="On this page"><p>On this page</p><ol>%s</ol></nav>' % "".join(
            f'<li class="toc-{lvl}"><a href="#{hid}">{ESC(txt)}</a></li>' for lvl, hid, txt in toc if lvl == 2)
    files_html = ""
    if e["files"]:
        items = "".join(
            f'<li><a class="dl" href="{root}files/{ESC(f["name"])}" download><span class="dl-type">PDF</span>'
            f'<span class="dl-name">{ESC(f["label"])}</span><span class="dl-act">Download</span></a></li>'
            for f in e["files"])
        files_html = f'<section class="files"><h2>Downloads</h2><ul>{items}</ul></section>'
    tags_html = ("<ul class=\"tags\">%s</ul>" % "".join(
        f'<li><a href="{root}search/?q={ESC(t)}">{ESC(t)}</a></li>' for t in e["tags"])) if e["tags"] else ""
    pn = ""
    if prev_e or next_e:
        pn = '<nav class="pn" aria-label="More in this subject">%s%s</nav>' % (
            f'<a class="pn-prev" href="{root}notes/{prev_e["id"]}/"><span>Previous</span>{ESC(prev_e["title"])}</a>' if prev_e else "<span></span>",
            f'<a class="pn-next" href="{root}notes/{next_e["id"]}/"><span>Next</span>{ESC(next_e["title"])}</a>' if next_e else "")
    desc = plain(e["body"], 155) or e["title"]
    updated_note = f' · Updated {fmt_date(e["updated"])}' if e["updated"] and e["updated"] != e["date"] else ""
    minutes = max(1, round(len(plain(e["body"]).split()) / 200))
    body = f"""<article class="entry entry--{e['kind']}" style="--c:{subj.get('color','')}" data-url="{ESC(cfg['base_url'] + '/notes/' + e['id'] + '/')}">
  <div class="wrap entry-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><a href="{root}subjects/{subj['slug']}/">{ESC(subj['name'])}</a></nav>
    <p class="eyebrow"><span class="kind">{kind_label(e['kind'])}</span> · {ESC(subj.get('paper',''))} · {exam_label(e['exam'])}</p>
    <h1>{ESC(e['title'])}</h1>
    <p class="entry-meta">{ESC(e['topic']) + ' · ' if e['topic'] else ''}<span class="rt">{minutes} min read</span> · Added {fmt_date(e['date'])}{updated_note}</p>
    <div class="entry-actions">
      <button class="btn" type="button" data-print>Save as PDF</button>
      <button class="btn btn--quiet" type="button" data-save data-key="n/{e['id']}" data-title="{ESC(e['title'])}" data-sub="{ESC(subj.get('name',''))}">☆ Save</button>
      <button class="btn btn--quiet" type="button" data-share>Copy link</button>
      {wa_link(cfg, f"notes/{e['id']}/", e['title'])}
      {report_link(cfg, 'Note: ' + e['title'])}
    </div>
  </div>
  <div class="wrap entry-grid">
    {toc_html}
    <div class="sheet">
      <div class="prose">
{body_html}
      </div>
      {files_html}
      {tags_html}
      {comments_block(cfg, REVIEWS, e["id"], e["title"])}
    </div>
  </div>
  <div class="wrap">{safety_note(cfg, subj, root, 'Note: ' + e['title']) if subj.get('slug') else ''}</div>
  <div class="wrap">{pn}</div>
</article>"""
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": e["title"][:110],
           "description": desc, "inLanguage": cfg["language"], "datePublished": e["date"],
           "dateModified": e["updated"] or e["date"], "articleSection": subj["name"],
           "keywords": ", ".join(e["tags"]), "isAccessibleForFree": True,
           "mainEntityOfPage": cfg["base_url"] + "/notes/%s/" % e["id"],
           "author": {"@type": "Organization", "name": cfg["site_name"]},
           "publisher": {"@type": "Organization", "name": cfg["site_name"]}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": cfg["base_url"] + "/"},
              {"@type": "ListItem", "position": 2, "name": subj["name"], "item": cfg["base_url"] + "/subjects/%s/" % subj["slug"]},
              {"@type": "ListItem", "position": 3, "name": e["title"], "item": cfg["base_url"] + "/notes/%s/" % e["id"]}]}]
    return page(cfg, path="notes/%s/" % e["id"], title=e["title"], description=desc, body=body,
                depth=2, og_type="article", jsonld=ld, body_class="is-entry")


def load_reviews():
    path = os.path.join(ROOT, "content", "reviews.json")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return {k: v for k, v in data.items() if not k.startswith("_") and isinstance(v, list)}


def stars(n):
    n = max(0, min(5, int(float(n or 0) + 0.5)))
    return "★" * n + "☆" * (5 - n)


def comments_block(cfg, reviews, key, note_title, heading="Reviews",
                   intro="Found this useful, spotted a mistake, or want a topic covered? Write a review. Reviews appear here after a check."):
    """Approved reviews for one page plus a 'Write a review' button to the Google Form."""
    items = reviews.get(key, [])
    form = cfg.get("review_form_url", "").strip()
    if not items and not form:
        return ""
    head = ""
    if items:
        avg = sum(float(r.get("rating", 0) or 0) for r in items) / len(items)
        head = (f'<p class="rv-sum"><span class="rv-stars" aria-hidden="true">{stars(avg)}</span>'
                f'<b>{avg:.1f}</b> out of 5 · {len(items)} {"review" if len(items) == 1 else "reviews"}</p>')
    cards = "".join(
        f'<li class="rv"><p class="rv-top"><span class="rv-stars" aria-label="{int(r.get("rating", 0))} out of 5">{stars(r.get("rating"))}</span>'
        f'<b>{ESC(r.get("name") or "A student")}</b><span class="rv-date">{fmt_date(r.get("date", ""))}</span></p>'
        f'<p class="rv-text">{ESC(r.get("text", ""))}</p></li>' for r in sorted(items, key=lambda r: r.get("date", ""), reverse=True))
    button = ""
    if form:
        href = form
        entry = cfg.get("review_entry_note", "").strip()
        if entry:
            href += ("&" if "?" in form else "?") + "usp=pp_url&" + entry + "=" + urllib.parse.quote(note_title)
        button = (f'<a class="btn rv-btn" href="{ESC(href)}" target="_blank" rel="noopener noreferrer">Write a review</a>'
                  '<p class="rv-priv">🔒 Please don\'t write your name or any personal details. Every review is shown with a random study username, like CuriousComet27.</p>')
    return f"""<section class="comments" id="reviews">
  <h2>{ESC(heading)}</h2>
  {head}
  <p class="comments-intro">{ESC(intro)}</p>
  {button}
  {('<ul class="rv-list">' + cards + '</ul>') if cards else '<p class="empty">No reviews yet. Be the first.</p>'}
</section>"""


def build_search(cfg):
    root = "../"
    opts = "".join(f'<option value="{ESC(s["slug"])}">{ESC(s["name"])}</option>' for s in cfg["subjects"])
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>Search</span></nav>
  <h1>Search</h1>
</div>
<div class="wrap search">
  <form class="filters" id="filters" role="search">
    <div class="sx-big">
      <span class="sx-ico" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span>
      <label class="sr" for="sq">Search</label>
      <input id="sq" name="q" type="search" placeholder="Topic, article, movement, ruler…" autocomplete="off" data-sx data-sx-inline>
    </div>
    <label class="sr" for="skind">Kind</label>
    <select id="skind" name="kind"><option value="">Notes and questions</option><option value="note">Notes</option><option value="question">Important questions</option></select>
    <label class="sr" for="ssubject">Subject</label>
    <select id="ssubject" name="subject"><option value="">All subjects</option>{opts}</select>
    <label class="sr" for="sexam">Exam</label>
    <select id="sexam" name="exam"><option value="">All exams</option><option value="upsc">UPSC</option><option value="college">College</option></select>
  </form>
  <p class="count" id="count" aria-live="polite"></p>
  <div class="grid" id="results"></div>
  <noscript><p class="empty">Search needs JavaScript. Browse by <a href="{root}subjects/">subject</a> instead.</p></noscript>
</div>"""
    return page(cfg, path="search/", title="Search notes and questions",
                description="Search every note and important question on " + cfg["site_name"] + ".",
                body=body, depth=1, body_class="is-search")


def build_feedback(cfg):
    root = "../"
    thread = comments_block(cfg, REVIEWS, "site", "Whole site", heading="Reviews of Aarambh",
                            intro="Tell us what helped, what is missing, and which topics you want next. Reviews appear here after a check.")
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>Feedback</span></nav>
  <h1>Feedback and reviews</h1>
  <p class="lede">Your reviews help other students find good notes, and tell us what to write next.</p>
</div>
<div class="wrap fb-wrap"><div class="sheet sheet--plain">{thread or '<p class="empty">Reviews open soon.</p>'}</div></div>"""
    return page(cfg, path="feedback/", title="Feedback and reviews",
                description="Reviews and feedback from students using " + cfg["site_name"] + ".", body=body, depth=1)


SAFE_RULES = [
    ("medical", "🩺", "Not medical advice. These are study notes for exams. Do not use them to diagnose, treat or give medicine to anyone; no medicine doses are given here. For any health problem, see a qualified doctor; in an emergency, call your local emergency number."),
    ("legal", "⚖️", "Not legal advice. Laws change and differ between countries. Always check the current bare Act, treaty or official text, and ask a qualified lawyer about any real case."),
    ("cyber", "🔐", "For defence and learning only. Accessing or testing any computer, network or account without the owner's written permission is illegal. Practise only on your own systems or official practice labs."),
    ("money", "💰", "Not financial, tax or investment advice. Examples are for learning only. Rules and rates change; check official sources and talk to a qualified professional before making money decisions."),
    ("mind", "💚", "Not a substitute for professional care. If you are going through a hard time, talk to someone you trust or a qualified counsellor or doctor."),
]


def safety_kinds(subj):
    slug, dept, group = subj["slug"], subj.get("dept", "upsc"), subj.get("group", "")
    k = set()
    if dept == "mbbs" or (dept == "global" and group == "Medicine") or any(w in slug for w in ("health-care", "medical-diagnostics", "first-aid")):
        k.add("medical")
    if dept == "law" or (dept == "global" and group == "International Law") or any(w in slug for w in ("law-basics", "legal-studies", "cyber-law", "business-law", "ethics-and-professionalism")):
        k.add("legal")
    if (dept == "global" and group == "Cyber Security") or "cyber" in slug:
        k.add("cyber")
    if any(w in slug for w in ("accountancy", "accounting", "financ", "taxation", "insurance", "money", "invest", "trade-finance", "payments", "commodity", "mergers")):
        k.add("money")
    if any(w in slug for w in ("psycholog", "psychiatry", "mental-health", "mental-fitness", "wellbeing", "stress", "emotional")):
        k.add("mind")
    return [r for r in SAFE_RULES if r[0] in k]


def safety_note(cfg, subj, root, label=""):
    dept = subj.get("dept", "upsc")
    body = {"school": "Always check the current CBSE syllabus for your session and follow your NCERT textbook and teachers.",
            "upsc": "Always check the latest official UPSC notification and syllabus.",
            "law": "Sections follow the new criminal laws (BNS, BNSS and BSA) where they apply.",
            "global": "Courses differ between countries and universities; follow your own course outline."}.get(dept, "")
    extra = "".join(f'<li><span aria-hidden="true">{i}</span> {ESC(t)}</li>' for _, i, t in safety_kinds(subj))
    rep_link = report_link(cfg, (label or subj["name"]), "lnk")
    return (f'<aside class="safe" role="note" aria-label="Important: please read">'
            f'<p class="safe-h">🛡️ Please read before you study</p><ul>{extra}'
            f'<li><span aria-hidden="true">📘</span> For study only. These notes are prepared with the help of AI and checked, but they can still contain mistakes. '
            f'Confirm important facts with your textbook, official sources and teachers. {ESC(body)}</li>'
            f'<li><span aria-hidden="true">🏛️</span> Aarambh is an independent, free library. It is not connected with or approved by CBSE, NCERT, UPSC, NTA, NMC, BCI, any university or any exam board.</li></ul>'
            f'<p class="safe-f">Found an error? {rep_link} · Read the full <a href="{root}terms/">Terms of use and disclaimer</a>.</p></aside>')


TERMS = """<p><strong>Last updated: 20 December 2026.</strong> By using Aarambh you agree to these terms. If you do not agree, please do not use the site.</p>
<h2>1. For study only</h2>
<p>Aarambh is a free study library. Everything on it (notes, chapters, diagrams, video solutions, quizzes, practice papers and news items) is for general education and exam revision only.</p>
<h2>2. How the content is made, and its limits</h2>
<p>Content is prepared with the help of artificial intelligence and then checked. We work hard to keep it accurate, but it may contain errors, be incomplete, or become out of date when syllabi, laws or facts change. Always confirm important facts with your prescribed textbooks, official sources and teachers. Aarambh does not guarantee any exam result.</p>
<h2>3. Not professional advice</h2>
<ul><li><strong>Medical:</strong> medicine and MBBS notes are not medical advice and must never be used to diagnose, treat or give medicine to anyone. No patient medicine doses are given. See a qualified doctor for any health matter; in an emergency, call your local emergency number.</li>
<li><strong>Legal:</strong> law notes are not legal advice. Laws change and differ by country. Consult a qualified lawyer about any real situation.</li>
<li><strong>Money:</strong> accounting, finance, trade and business notes are not financial, tax or investment advice.</li>
<li><strong>Mental health:</strong> psychology and wellbeing notes do not replace professional care.</li>
<li><strong>Cyber security:</strong> material is for defence and learning only. Accessing or testing systems without written permission is illegal; you are responsible for using what you learn lawfully.</li></ul>
<h2>4. Independent site</h2>
<p>Aarambh is independent. It is not connected with, sponsored by or approved by CBSE, NCERT, UPSC, NTA, the National Medical Commission, the Bar Council of India, the International Baccalaureate, Cambridge, any university, exam board or government body. Names of exams, boards and organisations are used only to describe what the notes cover; all trade marks belong to their owners.</p>
<h2>5. Previous-year questions and official material</h2>
<p>Previous-year questions are quoted from official public papers for study and criticism, with their exam and year, and remain the property of the bodies that set them. Our practice papers follow official patterns but are not official papers.</p>
<h2>6. Links to other websites</h2>
<p>We link only to official or trusted websites, but we do not control them and are not responsible for their content.</p>
<h2>7. How you may use our content</h2>
<p>You may read, download, print and share our pages for your own study or for teaching, free of charge, with a link back to Aarambh. You may not sell our content, republish it as your own, or remove notices from it.</p>
<h2>8. Reviews, feedback and reports</h2>
<p>When you send feedback, a review or a mistake report, please do not include personal details. We never publish names: every review is shown with a random study username, and we may edit or remove reviews. Reports are checked and, where right, the content is corrected.</p>
<h2>9. Copyright concerns</h2>
<p>If you believe something on Aarambh uses your copyrighted work without permission, tell us through the Feedback page with the page link and details. We will review it promptly and remove the material if the concern is valid.</p>
<h2>10. Younger students</h2>
<p>Aarambh collects no accounts and no personal data from students. Younger students should use the internet with a parent's or teacher's guidance.</p>
<h2>11. Limitation of liability</h2>
<p>Aarambh is provided free and "as is". To the fullest extent allowed by law, Aarambh and its team are not liable for any loss or harm arising from the use of, or reliance on, its content. You use the content at your own discretion.</p>
<h2>12. Changes</h2>
<p>We may update these terms; the date at the top shows the latest version. See also our <a href="../privacy/">Privacy policy</a>.</p>"""


def build_simple(cfg, slug, title, description, html_body):
    root = "../"
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>{ESC(title)}</span></nav>
  <h1>{ESC(title)}</h1>
</div>
<div class="wrap fb-wrap"><div class="sheet sheet--plain"><div class="prose">{html_body}</div></div></div>"""
    return page(cfg, path=slug + "/", title=title, description=description, body=body, depth=1)


ABOUT = """<p>Aarambh is a free study site for students preparing for the <strong>UPSC Civil Services Examination</strong> (Prelims and Mains) and for <strong>college exams</strong> in History and Political Science.</p>
<h2>What you will find here</h2>
<ul><li><strong>Notes</strong> written for revision: structured, detailed, and filed by General Studies paper and subject.</li>
<li><strong>Important questions</strong> in the Mains pattern, with guidance on how to structure answers.</li>
<li>Free <strong>PDF downloads</strong> and a <strong>Save as PDF</strong> button on every note.</li></ul>
<h2>How notes are made</h2>
<p>Notes are written from standard references such as NCERT textbooks, the Constitution of India and well-known reference books, and are checked before they are published. Some notes are prepared with the help of AI tools and reviewed before publishing. If you spot a mistake, please tell us on the <a href="../feedback/">Feedback</a> page and it will be corrected.</p>
<h2>Free, always</h2>
<p>Every note on Aarambh is free to read, download and share for study. You can also install Aarambh as an app on your phone from the home page.</p>"""

PRIVACY = """<p><em>Last updated: 20 December 2026</em></p>
<p><strong>In one line: Aarambh collects no personal data from students.</strong></p>
<h2>What we collect</h2>
<ul><li><strong>Nothing.</strong> There are no accounts, no sign-ins, no cookies of our own, no tracking, no analytics and no ads. You can read and download everything without telling us anything about yourself.</li>
<li><strong>Reviews and mistake reports.</strong> These are sent through a Google Form and contain only what you type: a rating, your class or exam, and your message. Please do not write your name or personal details. We never publish names: every review is shown with a random study username (like CuriousComet27). Anything personal written inside a message (phone numbers, emails, school names, social media handles) is removed before publishing.</li></ul>
<h2>What stays on your own device</h2>
<p>Your chosen level, your "My study" progress, saved chapters, quiz answers and, if you install the app, pages for offline reading are stored only in your own browser on your own device. They are never sent to us, and clearing your browser data removes them.</p>
<h2>No outside companies on our pages</h2>
<p>Our pages load nothing from other companies: no outside fonts, scripts, trackers or embedded videos. Links to official websites (for example cbse.gov.in) only open when you tap them.</p>
<h2>Services outside our control</h2>
<ul><li><strong>GitHub Pages</strong> hosts the site and, like every web host, may keep basic technical logs (such as IP addresses) for security. We do not see or keep these.</li>
<li><strong>Google Forms</strong> receives reviews and reports. Our forms are set not to collect email addresses and not to require sign-in. Google's privacy policy applies to the form.</li>
<li><strong>Google Search Console</strong> shows us only overall search totals (for example, how many people found the site through Google). It never identifies anyone.</li></ul>
<h2>Children</h2>
<p>Many of our readers are school students. Because we collect no personal data, there is nothing to protect, share or sell. Younger students should use the internet with a parent's or teacher's guidance.</p>
<h2>Changes and questions</h2>
<p>If this ever changes (for example, if ads were added in future), this page will be updated first. For any privacy question, or to ask for a review to be removed, leave a message on the <a href="../feedback/">Feedback</a> page.</p>"""


def load_quizzes():
    folder = os.path.join(ROOT, "content", "quizzes")
    out, problems = [], []
    if not os.path.isdir(folder):
        return out, problems
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".json"):
            continue
        where = "content/quizzes/" + name
        try:
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                qz = json.load(f)
        except Exception as ex:
            problems.append(f"{where}: not valid JSON ({ex})")
            continue
        if qz.get("date") != name[:-5]:
            problems.append(f"{where}: date must match the file name")
        qs = qz.get("questions", [])
        if len(qs) != 5:
            problems.append(f"{where}: needs exactly 5 questions, has {len(qs)}")
        for i, q in enumerate(qs, 1):
            if len(q.get("options", [])) != 4 or not isinstance(q.get("answer"), int) or not 0 <= q["answer"] <= 3:
                problems.append(f"{where}: question {i} needs 4 options and an answer from 0 to 3")
            if not q.get("q") or not q.get("explain"):
                problems.append(f"{where}: question {i} needs text and an explanation")
        out.append(qz)
    return out, problems


def load_notices():
    path = os.path.join(ROOT, "content", "notices.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    return sorted(items, key=lambda n: n.get("date", ""), reverse=True)


BOARD_FACTS = [
    ("📅", "Exams begin", "16 February 2027 for both Class 10 and Class 12."),
    ("🔚", "Last papers", "Class 10 (Phase 1) ends on 9 March 2027; Class 12 ends on 9 April 2027."),
    ("🔁", "Two exams for Class 10", "Phase 1 in February–March is compulsory. An optional Phase 2 in May lets you improve your marks in up to three subjects."),
    ("✅", "Pass mark", "At least 33% in each subject."),
]
BOARD_PLAN = [
    ("Days 30–21", "Finish the syllabus", "Close every chapter you have not studied. Read the notes once, then do the chapter's practice questions. Mark weak chapters."),
    ("Days 20–11", "Practise writing answers", "Do the Think deeper short and long answers in every chapter. Write them on paper and compare with the model answer. Learn diagrams and labels by drawing them."),
    ("Days 10–4", "Full papers", "Do one full paper every day in 3 hours (official CBSE sample papers and our practice papers). Check mistakes and revise only those topics."),
    ("Days 3–1", "Light revision", "Formulas, definitions, diagrams and your own mistake list. Sleep 7–8 hours. Do not start new topics."),
    ("Exam day", "Stay calm", "Read the paper for 15 minutes, start with questions you know, keep 10 minutes at the end to check, and underline key words in long answers."),
]


def build_boards(cfg):
    root = "../"
    sm = cfg["subject_map"]
    tabs, panels = [], []
    for k in (10, 12):
        subs = [x for x in cfg["subjects"] if x.get("dept") == "school" and str(x.get("klass")) == str(k)]
        cards = []
        for x in subs:
            chs = CHAPTERS.get(x["slug"], [])
            if chs:
                links = "".join(f'<li><a href="{root}subjects/{x["slug"]}/{c["slug"]}/#think-deeper-short-and-long-answers">{ESC(c["title"])}</a></li>' for c in chs)
                inner = f'<p class="bd-ok">✅ {len(chs)} chapters ready · important questions with video solutions</p><details><summary>Important questions by chapter</summary><ol>{links}</ol></details>'
            else:
                inner = '<p class="bd-wait">⏳ Chapters and important questions are being added</p>'
            paper = (f'<a class="btn btn--quiet" href="{root}boards/{x["slug"]}/">📝 Practice paper</a>' if x["slug"] in BOARD_PAPERS else "")
            cards.append(f'<div class="bd-card" style="--c:{x.get("color","")}"><a class="bd-name" href="{root}subjects/{x["slug"]}/">{ESC(x.get("icon",""))} {ESC(x["name"])}</a>{inner}'
                         f'<div class="bd-acts"><a class="btn btn--quiet" href="{root}subjects/{x["slug"]}/">Open subject</a>{paper}</div></div>')
        tabs.append(f'<button type="button" class="bd-tab{" is-on" if k == 10 else ""}" data-bd-tab="{k}">Class {k}</button>')
        panels.append(f'<div class="bd-panel" data-bd-panel="{k}"{"" if k == 10 else " hidden"}><div class="bd-grid">{"".join(cards)}</div></div>')
    facts = "".join(f'<div class="bd-fact"><span>{i}</span><b>{ESC(h)}</b><p>{ESC(t)}</p></div>' for i, h, t in BOARD_FACTS)
    plan = "".join(f'<li><span class="bd-day">{ESC(d)}</span><b>{ESC(h)}</b><p>{ESC(t)}</p></li>' for d, h, t in BOARD_PLAN)
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>Board exams</span></nav>
  <p class="eyebrow">CBSE · Class 10 and 12 · 2027</p>
  <h1>Board exam corner</h1>
  <p class="lede">Everything for the 2027 boards in one place: important questions with video solutions, practice papers and a 30-day revision plan.</p>
  <div class="bd-count" data-countdown="2027-02-16T10:30:00+05:30"><b data-cd-days>–</b><span>days to go until the first board paper</span></div>
</div>
<div class="wrap boards">
  <section class="bd-facts">{facts}</section>
  <p class="foot-small">Always check your own date sheet and admit card on the official site, <a href="https://www.cbse.gov.in/" target="_blank" rel="noopener noreferrer">cbse.gov.in</a>. Official sample papers and marking schemes are on <a href="https://cbseacademic.nic.in/" target="_blank" rel="noopener noreferrer">cbseacademic.nic.in</a>.</p>
  <section class="bd-sec"><h2>Subjects and important questions</h2>
    <div class="bd-tabs" role="tablist">{''.join(tabs)}</div>
    {''.join(panels)}
  </section>
  <section class="bd-sec"><h2>30-day revision plan</h2><ol class="bd-plan">{plan}</ol></section>
  <section class="bd-sec"><h2>Previous-year questions</h2><p>Real past board questions, tagged by year, are added chapter by chapter. <a href="{root}pyq/">Open the PYQ bank →</a></p></section>
</div>"""
    return page(cfg, path="boards/", title="CBSE Board exams 2027: important questions, practice papers and revision plan",
                description="Class 10 and 12 CBSE board exam 2027: important questions with video solutions, practice papers, PYQs and a 30-day revision plan.",
                body=body, depth=1, body_class="is-boards", scripts=("school.js?v=" + ASSET_V,))


BOARD_PAPERS = {}


def load_board_papers(cfg):
    problems = []
    d = os.path.join(ROOT, "content", "boards")
    if not os.path.isdir(d):
        return problems
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".md"):
            continue
        slug = fn[:-3]
        where = f"content/boards/{fn}"
        if slug not in cfg["subject_map"]:
            problems.append(f"{where}: no subject with slug '{slug}'")
            continue
        with open(os.path.join(d, fn), encoding="utf-8") as f:
            raw = f.read()
        fm = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not fm:
            problems.append(f"{where}: missing front matter")
            continue
        meta = dict((k.strip(), v.strip()) for k, v in (ln.split(":", 1) for ln in fm.group(1).split("\n") if ":" in ln))
        body = fm.group(2).strip()
        if not meta.get("title") or "## Answers" not in body or len(body) < 1500:
            problems.append(f"{where}: needs a title, the full paper and an '## Answers' section")
            continue
        BOARD_PAPERS[slug] = {"title": meta["title"], "body": body}
    return problems


def build_board_paper(cfg, slug):
    root = "../../"
    subj = cfg["subject_map"][slug]
    bp = BOARD_PAPERS[slug]
    html, toc = markdown(bp["body"])
    html = html.replace("__ROOT__", root)
    body = f"""<article class="entry entry--note" style="--c:{subj.get('color','')}">
  <div class="wrap entry-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><a href="{root}boards/">Board exams</a><span>/</span><span>{ESC(subj['name'])}</span></nav>
    <p class="eyebrow"><span class="kind">Practice paper</span> · CBSE pattern · not an official paper</p>
    <h1>{ESC(bp['title'])}</h1>
    <div class="entry-actions"><button class="btn" type="button" data-print>⬇ Download paper (PDF)</button>{wa_link(cfg, f"boards/{slug}/", bp['title'])}{report_link(cfg, 'Practice paper: ' + bp['title'])}</div>
  </div>
  <div class="wrap"><div class="sheet"><div class="prose">{html}</div></div></div>
</article>"""
    return page(cfg, path=f"boards/{slug}/", title=bp["title"], description=f"Practice paper in the CBSE board pattern for {subj['name']}, with answers.",
                body=body, depth=2, body_class="is-entry")


def build_pyq(cfg):
    root = "../"
    groups = {}
    total = 0
    for slug, chs in CHAPTERS.items():
        sj = cfg["subject_map"][slug]
        rows = []
        for c in chs:
            if "## Previous-year questions" in c["body"]:
                part = c["body"].split("## Previous-year questions", 1)[1].split("\n## ", 1)[0]
                n = len(re.findall(r"(?m)^\d+\.\s", part))
                if n:
                    total += n
                    rows.append(f'<li><a href="{root}subjects/{slug}/{c["slug"]}/#previous-year-questions">{ESC(c["title"])}</a> <span class="n">{n}</span></li>')
        if rows:
            groups.setdefault(sj.get("dept", "upsc"), []).append(f'<div class="bd-card" style="--c:{sj.get("color","")}"><a class="bd-name" href="{root}subjects/{slug}/">{ESC(sj.get("icon",""))} {ESC(sj["name"])}</a><ol class="pyq-list">{"".join(rows)}</ol></div>')
    names = {d["key"]: d["name"] for d in cfg["departments"]}
    secs = "".join(f'<section class="bd-sec"><h2>{ESC(names.get(k, k))}</h2><div class="bd-grid">{"".join(v)}</div></section>' for k, v in groups.items())
    if not secs:
        secs = '<p class="empty">The first previous-year questions are being added. Check back soon.</p>'
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>PYQ bank</span></nav>
  <p class="eyebrow">CBSE · UPSC · Law entrance · NEET</p>
  <h1>Previous-year questions</h1>
  <p class="lede">Real questions from past exams, placed in the chapter they belong to, each tagged with its exam and year. {total} questions so far.</p>
</div>
<div class="wrap boards">{secs}<p class="foot-small">Questions are taken from official past papers. If a question or year looks wrong, use "Report a mistake" on its chapter.</p></div>"""
    return page(cfg, path="pyq/", title="Previous-year questions (PYQ bank) by chapter", description="Chapter-wise previous-year questions for CBSE boards, UPSC, law entrance and NEET, with exam and year.",
                body=body, depth=1, body_class="is-pyq")


def build_my_study(cfg):
    root = "../"
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>My study</span></nav>
  <p class="eyebrow">Saved only on this device</p>
  <h1>My study</h1>
  <p class="lede">Your finished chapters, your progress in each subject and the chapters you saved. No account and no sign-in: it stays on your phone or laptop.</p>
</div>
<div class="wrap mystudy" data-mystudy>
  <section class="bd-sec" data-ms-last hidden><h2>Continue where you left off</h2><div data-ms-last-body></div></section>
  <section class="bd-sec"><h2>My progress</h2><div class="ms-prog" data-ms-prog><p class="empty">Open any chapter and tap "✓ Mark this chapter as done" at the end. Your progress shows up here.</p></div></section>
  <section class="bd-sec"><h2>☆ Saved chapters</h2><div class="ms-saved" data-ms-saved><p class="empty">Tap "☆ Save" on any chapter or note to keep it here.</p></div></section>
  <p class="foot-small">Clearing your browser data removes this list.</p>
</div>"""
    return page(cfg, path="my-study/", title="My study: progress and saved chapters", description="Your study progress and saved chapters on Aarambh, kept on your own device.",
                body=body, depth=1, body_class="is-mystudy")


def build_quiz_page(cfg):
    root = "../"
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>Quiz Arena</span></nav>
  <p class="eyebrow">Daily practice</p>
  <h1>Quiz Arena</h1>
  <p class="lede">Five Prelims-style questions every day. Each answer locks as soon as you choose it, so your score is real.</p>
</div>
<div class="wrap arena" id="arena">
  <section class="ar-stats" id="arStats" aria-label="Your progress"></section>
  <section class="qz-panel" id="arToday"><p class="empty">Loading today's quiz…</p></section>
  <section class="ar-past"><h2>Past quizzes</h2><div class="ar-list" id="arPast"></div></section>
  <p class="foot-small ar-note">Your answers are saved on this device only. No account needed.</p>
</div>"""
    return page(cfg, path="quiz/", title="Quiz Arena: daily UPSC practice",
                description="Daily 5-question UPSC Prelims quiz with explanations, progress and streaks. Free, no sign-up.",
                body=body, depth=1, body_class="is-arena")


def build_notices_page(cfg, notices):
    root = "../"
    items = "".join(
        f'''<li class="nt" data-notice="{ESC(n["id"])}"><span class="nt-dot" aria-hidden="true"></span>
<div><p class="nt-date">{fmt_date(n.get("date",""))}</p><h2>{ESC(n["title"])}</h2><p>{ESC(n.get("text",""))}</p>
{f'<a class="more" href="{root}{ESC(n["link"])}">Open</a>' if n.get("link") else ""}</div></li>''' for n in notices)
    body = f"""<div class="wrap page-head">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}">Home</a><span>/</span><span>Notifications</span></nav>
  <h1>Notifications</h1>
  <p class="lede">News, new features and important updates from Aarambh.</p>
</div>
<div class="wrap fb-wrap"><ul class="nt-list">{items or '<li class="empty">No notices yet.</li>'}</ul></div>"""
    return page(cfg, path="notices/", title="Notifications", description="Updates and notices from Aarambh.",
                body=body, depth=1, body_class="is-notices")


def build_404(cfg):
    body = """<div class="wrap page-head nf">
  <p class="eyebrow">404</p>
  <h1>This page is not in the library.</h1>
  <p class="lede">The link may be old, or the note may have moved. Try a search, or start from the subjects.</p>
  <p><a class="btn" href="{base}/">Home</a> <a class="btn btn--quiet" href="{base}/search/">Search</a></p>
</div>"""
    body = body.replace("{base}", ESC(cfg["base_url"]))
    return page(cfg, path="404.html", title="Page not found", description="Page not found.", body=body, depth=0,
                root_override=cfg["base_url"] + "/")


def build_admin(cfg):
    root = "../"
    subj_opts = "".join(f'<option value="{ESC(s["slug"])}">{ESC(s["name"])}</option>' for s in cfg["subjects"])
    body = f"""<div class="wrap page-head">
  <p class="eyebrow">Owner only</p>
  <h1>Upload</h1>
  <p class="lede">Add, edit or remove notes and question sets. Saved changes go live on the site in about a minute.</p>
</div>
<div class="wrap admin" id="admin" data-repo="{ESC(cfg.get('github_repo',''))}" data-branch="{ESC(cfg.get('github_branch','main'))}">

  <section class="panel" id="connect">
    <h2>Unlock uploading</h2>
    <p>Paste your GitHub upload key. It stays in this browser and is sent only to GitHub. Never share it with anyone, including in a chat.</p>
    <div class="field" id="repoField"><label for="a_repo">Repository</label><input id="a_repo" placeholder="your-username/aarambh" autocomplete="off"></div>
    <div class="field"><label for="a_token">Upload key</label><input id="a_token" type="password" placeholder="github_pat_…" autocomplete="off"></div>
    <label class="check"><input id="a_remember" type="checkbox"> Remember on this device</label>
    <p class="msg" id="connectMsg" hidden></p>
    <button class="btn" id="connectBtn" type="button">Unlock</button>
    <details class="howto"><summary>How do I get an upload key?</summary>
      <ol>
        <li>On github.com open <b>Settings → Developer settings → Personal access tokens → Fine-grained tokens</b>, and choose <b>Generate new token</b>.</li>
        <li>Name it <i>Aarambh upload</i> and pick an expiry (90 days is sensible).</li>
        <li>Under <b>Repository access</b> choose <b>Only select repositories</b> and pick your <i>aarambh</i> repository.</li>
        <li>Under <b>Permissions → Contents</b> choose <b>Read and write</b>. Leave everything else as it is.</li>
        <li>Generate it, copy it, and paste it above.</li>
      </ol>
    </details>
  </section>

  <section class="panel" id="list" hidden>
    <div class="sec-head"><h2>Your entries</h2><span><button class="btn" id="newBtn" type="button">+ New entry</button> <button class="btn btn--quiet" id="lockBtn" type="button">Lock</button></span></div>
    <p class="msg" id="listMsg" hidden></p>
    <ul class="alist" id="alist"></ul>
  </section>

  <section class="panel" id="editor" hidden>
    <div class="sec-head"><h2 id="edTitle">New entry</h2><button class="btn btn--quiet" id="backBtn" type="button">Back to list</button></div>
    <form id="edForm" autocomplete="off">
      <div class="field"><label for="e_title">Title</label><input id="e_title" required placeholder="e.g. Mauryan administration: key features"></div>
      <div class="frow">
        <div class="field"><label for="e_kind">Kind</label><select id="e_kind"><option value="note">Notes</option><option value="question">Important questions</option></select></div>
        <div class="field"><label for="e_exam">Exam</label><select id="e_exam"><option value="upsc">UPSC</option><option value="college">College</option><option value="both">Both</option></select></div>
        <div class="field"><label for="e_subject">Subject</label><select id="e_subject">{subj_opts}</select></div>
      </div>
      <div class="frow">
        <div class="field"><label for="e_topic">Topic <span>optional</span></label><input id="e_topic" placeholder="e.g. Mauryan Empire"></div>
        <div class="field"><label for="e_tags">Tags <span>comma separated</span></label><input id="e_tags" placeholder="GS Paper I, Mains, PYQ 2023"></div>
      </div>
      <div class="field"><label for="e_body">Notes <span>## heading · - bullet · **bold** · &gt; key line · | table |</span></label>
        <textarea id="e_body" rows="18" placeholder="## Key points&#10;- First point&#10;- Second point&#10;&#10;&gt; Line worth writing in the exam"></textarea></div>
      <div class="field"><label for="e_files">PDFs <span>up to 25 MB each</span></label><input id="e_files" type="file" accept="application/pdf" multiple>
        <ul class="flist" id="flist"></ul></div>
      <label class="check"><input id="e_pinned" type="checkbox"> Pin to the top of the site</label>
      <p class="msg" id="edMsg" hidden></p>
      <div class="factions"><button class="btn" id="saveBtn" type="submit">Save and publish</button><button class="btn btn--quiet btn--danger" id="delBtn" type="button" hidden>Delete entry</button></div>
    </form>
  </section>
</div>"""
    return page(cfg, path="admin/", title="Upload", description="Owner upload page.", body=body, depth=1,
                body_class="is-admin", noindex=True, scripts=("admin.js",))


# --------------------------------------------------------------------------- build + checks

def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def validate(cfg, entries):
    problems, ids = [], set()
    for s_ in cfg["subjects"]:
        if not os.path.exists(os.path.join(ROOT, "content", "subjects", s_["slug"] + ".md")):
            problems.append(f"content/subjects/{s_['slug']}.md: missing subject introduction")
    for e in entries:
        where = os.path.relpath(e["source_path"], ROOT)
        if not ID_RE.match(e["id"]):
            problems.append(f"{where}: file name must be lowercase letters, digits and hyphens")
        if e["id"] in ids:
            problems.append(f"{where}: duplicate id")
        ids.add(e["id"])
        if not e["title"]:
            problems.append(f"{where}: missing title")
        if e["kind"] not in ("note", "question"):
            problems.append(f"{where}: kind must be note or question, not {e['kind']!r}")
        if e["exam"] not in ("upsc", "college", "both", "school", "law", "mbbs", "personality"):
            problems.append(f"{where}: exam must be upsc, college, both or school")
        if e["subject"] not in cfg["subject_map"]:
            problems.append(f"{where}: unknown subject {e['subject']!r}")
        for key in ("date", "updated"):
            try:
                dt.date.fromisoformat(e[key])
            except Exception:
                problems.append(f"{where}: {key} must be YYYY-MM-DD, got {e[key]!r}")
        if len(plain(e["body"])) < 200 and not e["files"]:
            problems.append(f"{where}: body is under 200 characters and there is no file")
        for f in e["files"]:
            if not os.path.isfile(os.path.join(FILES, f["name"])):
                problems.append(f"{where}: attached file files/{f['name']} does not exist")
    return problems


def check_links():
    """Every internal href/src in docs/ must resolve to a file."""
    problems = []
    attr = re.compile(r'(?:href|src)="([^"#?]*)(?:[#?][^"]*)?"')
    for dirpath, dirs, names in os.walk(OUT):
        dirs[:] = [d for d in dirs if d not in (".git", "content", "static", "__pycache__")]
        for name in names:
            if not name.endswith(".html"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            for target in attr.findall(text):
                if not target or target.startswith(("http://", "https://", "mailto:", "data:")) or name == "404.html":
                    continue
                if target.startswith("/"):
                    if name == "404.html":
                        continue  # 404 uses site-root links by design
                    problems.append(f"{os.path.relpath(path, OUT)}: root-absolute link {target}")
                    continue
                full = os.path.normpath(os.path.join(dirpath, target))
                if os.path.isdir(full):
                    full = os.path.join(full, "index.html")
                if not os.path.exists(full):
                    problems.append(f"{os.path.relpath(path, OUT)}: broken link {target}")
    return problems


def build(check=False):
    global REVIEWS, ASSET_V
    import hashlib
    h = hashlib.sha1()
    for name in sorted(os.listdir(STATIC)):
        fp = os.path.join(STATIC, name)
        if os.path.isfile(fp):
            with open(fp, "rb") as f:
                h.update(f.read())
    ASSET_V = h.hexdigest()[:10]
    cfg = load_config()
    entries = [e for e in load_entries() if e["subject"] not in HIDDEN]
    REVIEWS = load_reviews()
    problems = validate(cfg, entries)

    # remove only what a previous build generated; sources (content/, files/, static/) stay
    for name in GENERATED:
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        elif os.path.exists(path):
            os.remove(path)
    shutil.copytree(STATIC, os.path.join(OUT, "assets"))
    shutil.copytree(os.path.join(ROOT, "admin_app"), os.path.join(OUT, "control"))   # private admin app (powerless without a key)
    open(os.path.join(OUT, ".nojekyll"), "w").close()

    CHAPTERS.clear()
    chs_all, chproblems = load_chapters(cfg)
    problems += chproblems + check_diagrams()
    ALLCH.clear(); ALLCH.update(chs_all)
    hide_ch = set(VIS["chapters"])
    CHAPTERS.update({k: [c for c in v if k + "/" + c["slug"] not in hide_ch] for k, v in chs_all.items()})
    for k in [k for k, v in CHAPTERS.items() if not v]:
        del CHAPTERS[k]
    DONE_DATE.clear()
    for slug in CHAPTERS:
        try:
            out = subprocess.run(["git", "log", "-1", "--format=%cI", "--", f"content/chapters/{slug}"], cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip()
            DONE_DATE[slug] = out or dt.date.today().isoformat()
        except Exception:
            DONE_DATE[slug] = dt.date.today().isoformat()
    SUBJ_ETA.clear()
    SUBJ_ETA.update({x["slug"]: x["eta"] for x in cfg["subjects"] if x.get("eta")})
    TICKER.clear()
    problems += load_ticker()
    try:
        with open(os.path.join(ROOT, "content", "syllabus.json"), encoding="utf-8") as f:
            SYLLABUS.clear(); SYLLABUS.update({k: v for k, v in json.load(f).items() if not k.startswith("_")})
    except Exception:
        pass
    auto_ticker(cfg)
    dsrc = os.path.join(ROOT, "content", "diagrams")
    if os.path.isdir(dsrc):
        shutil.copytree(dsrc, os.path.join(OUT, "assets", "diagrams"))
    write("index.html", build_home(cfg, entries))
    write("subjects/index.html", build_subjects_index(cfg, entries))
    write("school/index.html", build_school(cfg, entries))
    write("departments/index.html", build_departments(cfg, entries))
    counts_all = {}
    for e in entries:
        counts_all[e["subject"]] = counts_all.get(e["subject"], 0) + 1
    write("subjects.json", json.dumps([{
        "slug": s["slug"], "name": s["name"], "short": s.get("short", s["name"]), "icon": FEEL.get(s["slug"], ("📚",))[0],
        "color": s.get("color", "#ff9f1c"), "dept": s.get("dept", "upsc"), "group": s["group"], "klass": s.get("klass", ""),
        "streams": s.get("streams", []), "n": counts_all.get(s["slug"], 0), "ch": len(CHAPTERS.get(s["slug"], [])),
        "done": DONE_DATE.get(s["slug"], "")} for s in cfg["subjects"]], ensure_ascii=False))
    write("content-status.json", json.dumps(content_status(cfg), ensure_ascii=False))
    for key in [k for k in ("law", "mbbs", "personality", "global") if k not in VIS["depts"]]:
        write(key + "/index.html", build_dept_page(cfg, entries, key))
    for s in cfg["subjects"]:
        write("subjects/%s/index.html" % s["slug"], build_subject(cfg, s, entries))
    for e in entries:
        same = [x for x in entries if x["subject"] == e["subject"]]
        k = same.index(e)
        write("notes/%s/index.html" % e["id"],
              build_entry(cfg, e, same[k - 1] if k > 0 else None, same[k + 1] if k + 1 < len(same) else None))
    for slug, chs in CHAPTERS.items():
        subj = cfg["subject_map"][slug]
        for k, ch in enumerate(chs):
            write(f"subjects/{slug}/{ch['slug']}/index.html",
                  build_chapter(cfg, subj, ch, chs[k - 1] if k else None, chs[k + 1] if k + 1 < len(chs) else None, len(chs)))
        write(f"subjects/{slug}/all/index.html", build_subject_all(cfg, subj, chs))
    write("search/index.html", build_search(cfg))
    write("feedback/index.html", build_feedback(cfg))
    quizzes, qproblems = load_quizzes()
    problems += qproblems
    notices = load_notices()
    write("quizzes.json", json.dumps(quizzes, ensure_ascii=False))
    write("notices.json", json.dumps(notices, ensure_ascii=False))
    write("quiz/index.html", build_quiz_page(cfg))
    problems += load_board_papers(cfg)
    write("boards/index.html", build_boards(cfg))
    for bslug in BOARD_PAPERS:
        write(f"boards/{bslug}/index.html", build_board_paper(cfg, bslug))
    write("pyq/index.html", build_pyq(cfg))
    write("my-study/index.html", build_my_study(cfg))
    if LANG_OPEN:
        write("languages/index.html", build_languages(cfg))
    write("notices/index.html", build_notices_page(cfg, notices))
    write("about/index.html", build_simple(cfg, "about", "About Aarambh",
          "What Aarambh is, how its notes are made, and who it is for.", ABOUT))
    write("privacy/index.html", build_simple(cfg, "privacy", "Privacy policy",
          "How Aarambh handles your information.", PRIVACY))
    write("terms/index.html", build_simple(cfg, "terms", "Terms of use and disclaimer",
          "The terms of use and disclaimer for Aarambh: study only, not professional advice, independent site.", TERMS))
    write("404.html", build_404(cfg))

    index = [{"id": e["id"], "title": e["title"], "kind": e["kind"], "exam": e["exam"], "subject": e["subject"],
              "subjectName": cfg["subject_map"].get(e["subject"], {}).get("name", e["subject"]),
              "paper": cfg["subject_map"].get(e["subject"], {}).get("paper", ""),
              "topic": e["topic"], "tags": e["tags"], "updated": e["updated"], "files": len(e["files"]),
              "text": plain(e["body"], 4000)} for e in entries]
    for slug, chs in CHAPTERS.items():
        sj = cfg["subject_map"][slug]
        index += [{"id": f"{slug}/{c['slug']}", "u": f"subjects/{slug}/{c['slug']}/", "title": f"{c['title']} (Chapter {c['num']})",
                   "kind": "note", "exam": sj.get("dept", "upsc"), "subject": slug, "subjectName": sj["name"], "paper": sj.get("paper", ""),
                   "topic": f"Chapter {c['num']}", "tags": [], "updated": "", "files": 0, "text": plain(c["body"], 3000)} for c in chs]
    write("search-index.json", json.dumps(index, ensure_ascii=False))

    today = dt.date.today().isoformat()
    urls = [("", today), ("subjects/", today), ("school/", today), ("departments/", today), ("law/", today), ("mbbs/", today), ("personality/", today), ("global/", today), ("languages/", today), ("terms/", today), ("search/", today), ("feedback/", today), ("about/", today), ("privacy/", today), ("quiz/", today), ("notices/", today), ("boards/", today), ("pyq/", today)]
    closed = set(VIS["depts"]) | (set() if LANG_OPEN else {"languages"})
    urls = [u for u in urls if u[0].strip("/") not in closed]
    urls += [("boards/%s/" % b, today) for b in BOARD_PAPERS]
    urls += [("subjects/%s/" % s["slug"], today) for s in cfg["subjects"]
             if CHAPTERS.get(s["slug"]) or counts_all.get(s["slug"], 0)]
    urls += [("notes/%s/" % e["id"], e["updated"] or e["date"]) for e in entries]
    for slug, chs in CHAPTERS.items():
        urls += [("subjects/%s/%s/" % (slug, c["slug"]), today) for c in chs] + [("subjects/%s/all/" % slug, today)]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += ["  <url><loc>%s</loc><lastmod>%s</lastmod></url>" % (ESC(cfg["base_url"] + "/" + u), d) for u, d in urls]
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    manifest = {"name": cfg["site_name"] + ": free notes library", "short_name": cfg["site_name"],
                "description": cfg["description"], "start_url": "./", "scope": "./", "display": "standalone",
                "orientation": "portrait", "background_color": "#060a14", "theme_color": "#060a14", "lang": cfg["language"],
                "categories": ["education", "books"],
                "icons": [{"src": "assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                          {"src": "assets/icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
                "shortcuts": [                              {"name": "Board exams", "short_name": "Boards", "url": "./boards/", "icons": [{"src": "assets/icons/icon-192.png", "sizes": "192x192"}]},
                              {"name": "My study", "short_name": "My study", "url": "./my-study/", "icons": [{"src": "assets/icons/icon-192.png", "sizes": "192x192"}]},
                              {"name": "Today's quiz", "short_name": "Quiz", "url": "./quiz/", "icons": [{"src": "assets/icons/icon-192.png", "sizes": "192x192"}]}]}
    write("manifest.webmanifest", json.dumps(manifest, ensure_ascii=False, indent=2))
    version = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M%S")
    with open(os.path.join(STATIC, "sw.template.js"), encoding="utf-8") as f:
        write("sw.js", f.read().replace("__VERSION__", version))
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % cfg["base_url"])

    if check:
        problems += check_links()
    print("built %d entries, %d subject pages into the repository root" % (len(entries), len(cfg["subjects"])))
    for p in problems:
        print("PROBLEM:", p)
    if check and problems:
        sys.exit(1)
    if check:
        print("all checks passed")
    return entries


if __name__ == "__main__":
    build(check="--check" in sys.argv)
