"""Prints the next subject that has no chapters yet. Priority (owner, 20 Dec 2026): School first for the Feb 2027 boards
(Class 10 and 12, then 11, then 9), then UPSC, Law, MBBS, Personality, then the Global Scholars Desk (approved 20 Dec 2026), each department finished in turn.
--count prints how many subjects still have no chapters.
--claim also records the subject in ops/claims.json (commit and push that file at once), so an overlapping
run picks a different subject. Claims older than 4 hours are ignored."""
import json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json")))
chdir = os.path.join(ROOT, "content", "chapters")
done = {d for d in os.listdir(chdir) if any(f.endswith(".md") for f in os.listdir(os.path.join(chdir, d)))} if os.path.isdir(chdir) else set()
order = ["school", "upsc", "law", "mbbs", "personality", "global"]
cpath = os.path.join(ROOT, "ops", "claims.json")
claims = json.load(open(cpath)) if os.path.exists(cpath) else {}
fresh = {k for k, t in claims.items() if time.time() - t < 4 * 3600}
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
if not queue:
    print("ALL CLAIMED"); sys.exit()
pick = queue[0]
if "--claim" in sys.argv:
    claims[pick] = time.time()
    json.dump(claims, open(cpath, "w"), indent=1)
print(pick)
