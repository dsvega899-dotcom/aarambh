"""Prints the next subject that has no chapters yet, rotating through departments.
--count prints how many subjects still have no chapters.
--claim also records the subject in ops/claims.json (commit and push that file at once), so an overlapping
run picks a different subject. Claims older than 4 hours are ignored."""
import json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json")))
chdir = os.path.join(ROOT, "content", "chapters")
done = {d for d in os.listdir(chdir) if any(f.endswith(".md") for f in os.listdir(os.path.join(chdir, d)))} if os.path.isdir(chdir) else set()
order = ["school", "upsc", "law", "mbbs", "personality"]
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
# department whose share of finished subjects is lowest goes next (keeps all departments moving together)
def share(d):
    total = sum(1 for s in cfg["subjects"] if s.get("dept", "upsc") == d)
    return (total - len(todo[d])) / total if total else 1
cands = [d for d in order if avail[d]]
if not cands:
    print("ALL CLAIMED"); sys.exit()
d = min(cands, key=lambda d: (share(d), order.index(d)))
pick = avail[d][0]
if "--claim" in sys.argv:
    claims[pick] = time.time()
    json.dump(claims, open(cpath, "w"), indent=1)
print(pick)
