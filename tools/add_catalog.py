"""One-off: adds the approved catalogue (Dec 2026) to config.json and writes subject introductions."""
import io, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from catalog_school import SCHOOL_NEW, EXISTING_STREAMS
from catalog_more import UPSC_NEW, LAW, MBBS, PERSONALITY

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json")))
subs = cfg["subjects"]
have = {s["slug"] for s in subs}
for s in subs:
    s["level"] = s.get("level", "upsc")
    s["dept"] = "school" if s["level"] == "school" else "upsc"

HOW = {
 "school": "Read the NCERT/CBSE book chapter by chapter, make short notes in your own words, and solve the end-of-chapter questions and CBSE sample papers. For skill subjects, keep your practical file up to date: practicals carry marks.",
 "upsc": "Start with the NCERTs or a standard book, then move to current affairs and previous-year questions. Make short notes you can revise many times, and practise answer writing.",
 "law": "Read the bare Act alongside your textbook, learn the leading cases with their facts and principle, and practise problem questions. Keep a list of sections you need to quote.",
 "mbbs": "Study from the standard textbooks your college recommends; use these pages for quick revision before university exams and NEET-PG. Draw diagrams and flowcharts, and revise with past questions.",
 "personality": "Practise a little every day: these are skills, and they grow only with use. Try one exercise from each note in real life and notice what changes.",
}
WHY = {
 "school": "Strong Class 11 and 12 basics decide your board result and your preparation for entrance exams and college.",
 "upsc": "This topic is tested in the Civil Services Examination; the same base helps in State PSC exams too.",
 "law": "This subject is part of the LLB course and is useful for judicial services and law entrance exams.",
 "mbbs": "This subject is part of the MBBS curriculum under the National Medical Commission and is tested in university exams and NEET-PG.",
 "personality": "These skills help in interviews, college, work and everyday life, whatever you study.",
}
NOTE = {
 "school": "> Syllabus details change from year to year. Always check the current CBSE syllabus for your session.",
 "mbbs": "> These are study notes for exams, not medical advice. Follow your college curriculum and standard textbooks.",
 "law": "> Laws change. Check the current bare Act and latest amendments before relying on any section.",
}

def write_intro(slug, dept, blurb, covers):
    body = blurb + "\n\n## What it covers\n" + "\n".join("- " + c for c in covers) + "\n\n## How to study it\n" + HOW[dept] + "\n\n## Why it matters\n" + WHY[dept] + "\n"
    if dept in NOTE:
        body += "\n" + NOTE[dept] + "\n"
    io.open(os.path.join(ROOT, "content", "subjects", slug + ".md"), "w", encoding="utf-8").write(body)

added = 0
for k in ("11", "12"):
    for base, name, group, icon, colour, streams, blurb, covers in SCHOOL_NEW:
        slug = f"c{k}-{base}"
        if slug in have:
            continue
        subs.append({"slug": slug, "name": f"Class {k} {name}", "short": name, "group": f"Class {k}", "paper": f"Class {k} · CBSE",
                     "color": colour, "blurb": blurb, "level": "school", "dept": "school", "klass": k, "streams": streams,
                     "icon": icon, "area": group})
        lead = blurb + (" In Class 11 you build the base; Class 12 builds on it for the board exam." if k == "11" else " Class 12 is the board-exam year, so revise Class 11 basics too.")
        write_intro(slug, "school", lead, covers); added += 1
    for base, streams in EXISTING_STREAMS.items():
        for s in subs:
            if s["slug"] == f"c{k}-{base}":
                s["streams"] = streams

def add(items, dept, level, paper):
    global added
    for slug, name, group, icon, colour, blurb, covers in items:
        if slug in have:
            continue
        subs.append({"slug": slug, "name": name, "group": group, "paper": paper(group), "color": colour, "blurb": blurb,
                     "level": level, "dept": dept, "icon": icon})
        write_intro(slug, dept, blurb, covers); added += 1

add(UPSC_NEW, "upsc", "upsc", lambda g: {"Ethics & Essay": "GS IV · Essay", "CSAT": "Prelims Paper II", "Optional subjects": "Optional", "Society & Geography": "GS I · GS III", "Economy & Security": "GS III"}.get(g, "GS"))
add(LAW, "law", "law", lambda g: "LLB" if g not in ("Entrance and judiciary",) else "CLAT · Judiciary")
add(MBBS, "mbbs", "mbbs", lambda g: "MBBS · " + g.split(" · ")[0])
add(PERSONALITY, "personality", "personality", lambda g: "For everyone")

cfg["departments"] = [
 {"key": "school", "name": "School", "long": "School · Class 9 to 12", "icon": "🎒", "path": "school/", "blurb": "CBSE / NCERT notes for Class 9 to 12: Science (PCM, PCB), Commerce and Humanities."},
 {"key": "upsc", "name": "UPSC", "long": "UPSC & Civil Services", "icon": "🏛️", "path": "subjects/", "blurb": "GS Papers I–IV, CSAT, Essay, optionals and current affairs."},
 {"key": "law", "name": "Law", "long": "Law · LLB, CLAT & Judiciary", "icon": "⚖️", "path": "law/", "blurb": "Core LLB subjects, electives, and preparation for CLAT and judicial services."},
 {"key": "mbbs", "name": "MBBS", "long": "MBBS · Phase 1 to 3", "icon": "🩺", "path": "mbbs/", "blurb": "Pre-clinical, para-clinical and clinical subjects for university exams and NEET-PG."},
 {"key": "personality", "name": "Personality Development", "long": "Personality Development", "icon": "🌱", "path": "personality/", "blurb": "Communication, interviews, leadership, focus and wellbeing, for every student."},
]
json.dump(cfg, open(os.path.join(ROOT, "config.json"), "w"), ensure_ascii=False, indent=2)
print("added", added, "total", len(subs))
