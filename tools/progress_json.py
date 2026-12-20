"""Prints the library's progress as JSON (counts only, no personal data). The builder uploads it to the owner's
private Drive file "Prep Library progress (private)" after every subject, for the owner's private progress app."""
import json, os, subprocess, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
chdir = os.path.join(ROOT, "content", "chapters")
def nch(slug):
    d = os.path.join(chdir, slug)
    return len([f for f in os.listdir(d) if f.endswith(".md")]) if os.path.isdir(d) else 0
def when(slug):
    try:
        return subprocess.run(["git", "log", "-1", "--format=%cI", "--", f"content/chapters/{slug}"], cwd=ROOT,
                              capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return ""
ORDER = ["school", "upsc", "law", "mbbs", "personality", "global"]
KR = {"10": 0, "12": 0, "11": 1, "9": 2}
subs = cfg["subjects"]
done = [s for s in subs if nch(s["slug"])]
queue = []
for d in ORDER:
    lst = [s for s in subs if s.get("dept") == d and not nch(s["slug"])]
    if d == "school":
        lst.sort(key=lambda s: KR.get(str(s.get("klass")), 3))
    queue += lst
out = {
    "updated": dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).isoformat(timespec="minutes"),
    "total": len(subs), "done": len(done), "chapters": sum(nch(s["slug"]) for s in done),
    "depts": [{"key": d, "total": sum(1 for s in subs if s.get("dept") == d),
               "done": sum(1 for s in done if s.get("dept") == d)} for d in ORDER],
    "next": [s["name"] for s in queue[:5]],
    "recent": sorted([{"name": s["name"], "chapters": nch(s["slug"]), "when": when(s["slug"]),
                       "url": "https://dsvega899-dotcom.github.io/prep-library/subjects/%s/" % s["slug"]} for s in done],
                     key=lambda r: r["when"], reverse=True)[:10],
}
print(json.dumps(out, ensure_ascii=False, indent=1))
