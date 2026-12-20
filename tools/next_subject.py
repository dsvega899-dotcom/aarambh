"""Prints the next subject that has no chapters yet, rotating through departments.
--count prints how many subjects still have no chapters."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json")))
chdir = os.path.join(ROOT, "content", "chapters")
done = {d for d in os.listdir(chdir) if any(f.endswith(".md") for f in os.listdir(os.path.join(chdir, d)))} if os.path.isdir(chdir) else set()
order = ["school", "upsc", "law", "mbbs", "personality"]
todo = {d: [s["slug"] for s in cfg["subjects"] if s.get("dept", "upsc") == d and s["slug"] not in done] for d in order}
remaining = sum(len(v) for v in todo.values())
if "--count" in sys.argv:
    print(remaining); sys.exit()
if not remaining:
    print("ALL DONE"); sys.exit()
# department whose share of finished subjects is lowest goes next (keeps all departments moving together)
def share(d):
    total = sum(1 for s in cfg["subjects"] if s.get("dept", "upsc") == d)
    return (total - len(todo[d])) / total if total else 1
d = min((d for d in order if todo[d]), key=lambda d: (share(d), order.index(d)))
print(todo[d][0])
