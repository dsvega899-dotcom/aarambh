"""Prints the next subject that has no chapters yet. Priority (owner, 20 Dec 2026): School first for the Feb 2027 boards
(Class 10 and 12, then 11, then 9), then UPSC, Law, MBBS, Personality, then the Global Scholars Desk (approved 20 Dec 2026), each department finished in turn.
--count prints how many subjects still have no chapters.
--claim also records the subject in ops/claims.json (commit and push that file at once), so an overlapping
run picks a different subject. Claims older than 2.5 hours are ignored."""
import json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json")))
chdir = os.path.join(ROOT, "content", "chapters")
# A subject is finished only when its folder has a COMPLETE marker (written after the last chapter is checked).
# Subjects with some chapters but no marker are unfinished and are continued first.
started = {d for d in os.listdir(chdir) if any(f.endswith(".md") for f in os.listdir(os.path.join(chdir, d)))} if os.path.isdir(chdir) else set()
done = {d for d in started if os.path.exists(os.path.join(chdir, d, "COMPLETE"))}
partial = started - done
try:   # departments closed by the CEO (content/visibility.json) are never built
    CLOSED = json.load(open(os.path.join(ROOT, "content", "visibility.json"))).get("depts", [])
except Exception:
    CLOSED = []
order = [d for d in ["school", "upsc", "law", "mbbs", "personality", "global"] if d not in CLOSED]
cpath = os.path.join(ROOT, "ops", "claims.json")
claims = json.load(open(cpath)) if os.path.exists(cpath) else {}
fresh = {k for k, t in claims.items() if time.time() - t < 2.5 * 3600}
todo = {d: [s["slug"] for s in cfg["subjects"] if s.get("dept", "upsc") == d and s["slug"] not in done] for d in order}
avail = {d: [x for x in v if x not in fresh] for d, v in todo.items()}
remaining = sum(len(v) for v in todo.values())
if "--count" in sys.argv:
    print(remaining); sys.exit()
if not remaining:
    print("ALL DONE"); sys.exit()
KLASS_RANK = {"10": 0, "12": 0, "11": 1, "9": 2}
queue = []
for d in order:
    subs = [x for x in cfg["subjects"] if x.get("dept", "upsc") == d]
    if d == "school":
        subs = sorted(subs, key=lambda x: KLASS_RANK.get(str(x.get("klass")), 3))  # stable: keeps config order inside a class
    queue += [x["slug"] for x in subs if x["slug"] not in done and x["slug"] not in fresh]
ppath = os.path.join(ROOT, "ops", "priority.json")   # owner's "Make next" list from the admin remote
prio = json.load(open(ppath)) if os.path.exists(ppath) else []
queue = [x for x in prio if x in queue] + [x for x in queue if x not in prio]
queue = [x for x in queue if x in partial] + [x for x in queue if x not in partial]   # finish half-done subjects first
if not queue:
    print("ALL CLAIMED"); sys.exit()
pick = queue[0]
if "--claim" in sys.argv:
    claims[pick] = time.time()
    json.dump(claims, open(cpath, "w"), indent=1)
print(pick)
