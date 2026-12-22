# Hourly subject run — complete ONE subject per run (owner approved auto-publish, 20 Dec 2026)

Goal: every subject in `config.json` gets complete, chapter-wise study material. Each run finishes **one whole
subject**: all chapters, advanced notes, diagrams where they help, and practice questions with answers.
The owner approved **auto-publishing**: when the build passes, push to `main` without waiting for a reply.

## 1. Pick the subject
- Run `python3 tools/next_subject.py --claim`. It prints an unfinished subject (one without a COMPLETE file) first, otherwise the next subject with no chapters, keeping all
  departments moving together, and records a claim in `ops/claims.json`.
- **Immediately** commit and push just `ops/claims.json` ("Claim <slug>") so an overlapping run picks another subject.
  If the push is rejected, `git pull --rebase`, run the picker again with `--claim`, and push again.
- If it prints `ALL DONE`, send a short report saying the library is complete and stop. If it prints `ALL CLAIMED`,
  other runs are finishing the last subjects: stop without a message.

## 1b. New reviews (quick, every run)
Before the subject work, follow the review section "1b. Student reviews" of ops/NIGHTLY.md for any rows newer than
`reviews_seen_until`: good reviews (4–5 stars, positive) go live; bad or complaining ones are held in the admin
repository's `admin/held-reviews.json` for the owner. Mention both in your report. Keep this step short.

## 1c. The CEO's own notes (check EVERY run, before writing)
The CEO drops his own handwritten or typed notes into the Google Drive folder **"Aarambh my notes"**
(folder id `15UCLheLJ4kJKsMU_0lN7wKOw1Q_z_6Vk`), named after the subject they belong to.
Before writing a subject, search that folder (Google Drive `search_files`, `'15UCLheLJ4kJKsMU_0lN7wKOw1Q_z_6Vk' in ancestors`)
for a file whose name mentions this subject or its class. `ops/ceo-notes.json` maps subject slugs to the Drive
file ids already there (his spelling varies, so trust the ids). If one exists:
- Read it (PDFs and photos: download and read the pages) and use it as the **skeleton** — his chapter order,
  his topics, the points he marks as important for the exam.
- **Never copy it onto the site.** Write every chapter in your own words at full detail, and fact-check every
  date, number, name and claim against the NCERT/official syllabus source; handwritten notes contain slips, and
  disputed figures must be marked as disputed.
- Record the Drive file id in `ops/drive-processed.json` with the subject slug, so later runs know it was used.
If Drive cannot be reached, say so in the report and write the subject from the official syllabus as usual.

## 2. Get the chapter list right
- School (CBSE): use the **current CBSE / NCERT syllabus** for the session (search cbseacademic.nic.in or ncert.nic.in
  and reputable education sites). Use the NCERT chapter order and names. For skill subjects, use the CBSE unit list.
- UPSC: follow the UPSC syllabus for that paper/topic; split into 8–15 logical chapters.
- Law (LLB): follow the standard BCI / university LLB syllabus for the subject; use the current Acts
  (BNS, BNSS, BSA from 1 July 2024; mention old IPC/CrPC/Evidence Act section numbers only as "formerly").
- MBBS: follow the NMC CBME competency-based topics for that subject/unit; 8–15 chapters.
- Personality Development: 6–10 practical chapters.
- Aim for **6 to 16 chapters**. Never invent chapters that are not in the syllabus.

## 2c. Write in your own words (avoids blocked runs)
A run on 21 Dec 2026 stopped with an error while writing a History chapter, and long near-copies of textbook or source
passages can be blocked by Claude's safety system. So: explain every NCERT section fully but IN YOUR OWN WORDS; never copy
textbook paragraphs; quote a primary source (a traveller, an inscription, a speech) only in a short phrase of under 15
words, and paraphrase the rest; describe sensitive practices (sati, slavery, violence) factually and briefly, without
graphic detail. Save and push each finished chapter as soon as it passes the build check (one commit per chapter), so an
error later in the run never loses finished work.

## 2b. COMPLETE AND DETAILED — the owner's rule (21 Dec 2026: students complained about "only selected topics")
Every chapter must cover the WHOLE chapter, never a selection. Students must be able to study from these notes alone.
- **School (CBSE/NCERT):** open the current NCERT chapter (ncert.nic.in textbook PDFs) and follow it section by section.
  Use the NCERT section numbers and headings (e.g. "## 2.3 ..."), in NCERT order, and cover EVERY section and
  sub-section: every definition, concept, law/theorem/formula (with derivation where the NCERT derives it), every
  solved example worked fully, every table, every box/"Do you know", every in-text question, every activity (what to
  do and what it shows), every map/diagram explained. History/Pol Sci/Geography/Sociology/Economics: every theme,
  source, date, person, case study and data point in the chapter. Nothing in the NCERT chapter may be missing.
- Start each school chapter with "## Chapter coverage": a checklist of every NCERT section number and title, each
  ticked ✅ only after you wrote it. Before committing, re-open the NCERT chapter and compare: if any section,
  example or exercise is missing, add it.
- Add "## NCERT exercise solutions": EVERY end-of-chapter NCERT exercise question (including additional/exemplar
  where the NCERT book has them) with a complete, correct answer written in board-exam style. Numericals fully worked.
- Then the usual Think deeper, Practice questions + Answers, PYQs (official only), mind map (non-school only).
- Other departments: cover every topic of the official syllabus for that chapter, with the same "## Chapter coverage" checklist.
- Depth beats speed. If you cannot finish ALL chapters of the subject at full detail in this run, finish as many
  chapters as you can COMPLETELY (in order), build, commit "Chapters: <subject> (part: chapters 1–n)" and push.
  Do NOT create the COMPLETE file; the next run continues this subject automatically (next_subject.py picks
  unfinished subjects first). Never publish a half-written chapter.
- Only when every chapter of the syllabus is written and checked: create `content/chapters/<slug>/COMPLETE`
  (one line: "Complete: <n> chapters, checked against NCERT/syllabus on <date>") in the same commit.

## 3. Write each chapter
File: `content/chapters/<subject-slug>/NN-<chapter-slug>.md` (NN = 01, 02, … no gaps; chapter-slug lowercase-with-hyphens)

```
---
title: <Chapter title>
chapter: <n>
summary: <one line, what the chapter covers>
---
<notes: ## headings, tables, lists, worked examples, key formulas/sections/cases, common mistakes>

## Practice questions
1. … (mix: 1-mark, 3-mark, 5-mark / case-based / numericals as fits the subject; 6–10 questions)

### Answers
1. …
```

Quality rules (non-negotiable):
- **Advanced and exam-ready**: full concepts, definitions, derivations/steps, examples, tables; 700–1800 words per chapter.
- **Accuracy first**: only standard-textbook facts. Re-check every number, date, formula, section number, case
  name and year. If unsure of a detail, leave it out rather than guess.
- Every practice question needs a correct answer. Check all arithmetic by actually computing it.
- MBBS chapters end with: "> Study notes for exams, not medical advice." No patient drug doses.
- Law chapters cite the correct Act and section; leading cases with year.
- Plain, clear English. Never use personal details of anyone.

## 4. Diagrams (where a diagram genuinely helps)
- Save as `content/diagrams/<subject-slug>/<name>.svg` and place it in the text on its own line:
  `![Caption that explains the diagram](diagrams/<subject-slug>/<name>.svg)`
- Plain SVG only: white background rect, `font-family="Arial, sans-serif"`, viewBox around 520×260.
  **No scripts, no event handlers, no external links or images** (the build rejects them).
- Diagrams must be correct: geometry of ray diagrams, labels on the right parts, arrows in the right direction.
  Prefer clear flowcharts, labelled block diagrams, tables-as-diagrams, cycles, circuits, graphs.
  Do not attempt photo-realistic anatomy; use labelled schematic diagrams or flowcharts instead.

## 5. Check and publish (auto)
1. `python3 build.py --check` must print `all checks passed`. Fix every problem it lists.
2. Open 2–3 of the new chapter pages' HTML and one diagram to confirm they render (no broken image paths).
3. `git add -A && git commit -m "Chapters: <Subject name> (<n> chapters)"` then
   `git -c push.negotiate=true push origin main`.
4. Append the slug and chapter count to `ops/progress.json` (create if missing) in the same commit.

## 6. Report
Send one short message (SendUserMessage): subject finished (or "part done, continues next run" with chapters done/total), number of chapters and diagrams, link
`https://dsvega899-dotcom.github.io/aarambh/subjects/<slug>/`, and how many subjects remain
(`python3 tools/next_subject.py --count`).

Never: change site design/code, delete content, or touch other subjects' files in a subject run.

## Think deeper: short and long answers (REQUIRED in every chapter; build --check enforces it)
NO MCQs and NO assertion–reason here (the user asked for written answers). Put this BEFORE `## Practice questions`:

    ## Think deeper: short and long answers

    ### Short answer questions (3 marks each)

    **Q1.** <analytical question: case-based, application, numerical or "explain why">

    ::: solve
    Step: one idea per step, 3–5 steps (these become the scenes of the animated video)
    Answer: one model-answer paragraph of 60–110 words, written the way a student should write it in the exam
    :::

    **Q2.** ... (same format)

    ### Long answer question (5 marks)

    **Q3.** ...

    ::: solve
    Step: 4–6 steps
    Answer: paragraph 1 (definition / setting up)
    Answer: paragraph 2 (main explanation / working)
    Answer: paragraph 3 (conclusion, uses, significance)  (total 200–350 words)
    :::

Each `::: solve` block is turned by the site into an animated video solution (question card, one scene per Step, answer
scene) followed by the written model answer. Keep each Step short (under about 35 words) so it fits on a phone screen.
For Law: issue → section → application to facts → conclusion. For MBBS: clinical reasoning only, no patient drug doses.

## Previous-year questions (add when official papers are reachable; never invent)
After `## Practice questions` (and its answers), add an optional section:

    ## Previous-year questions

    1. <question text exactly as asked> *(CBSE 2024)*
    2. <question> *(UPSC CSE Prelims 2019)*

    ### Answers
    1. ...

Rules: take questions ONLY from official past papers you have actually opened in this run (cbse.gov.in / cbseacademic.nic.in
for boards, upsc.gov.in for UPSC, consortiumofnlus.ac.in for CLAT, nta.ac.in for NEET). Every numbered question MUST end with a
source tag in brackets naming the exam and year, e.g. (CBSE 2024), (UPSC CSE Mains 2021 GS-II), (CLAT 2023) — build --check refuses
untagged questions. If you could not open an official paper, leave this section out. Never reconstruct a PYQ from memory.

## Board practice paper (Class 10 and Class 12 subjects only)
When you finish a school subject with klass 10 or 12, also write `content/boards/<slug>.md`:
front matter `title: <Subject> practice paper (CBSE pattern, 2027)`, then General instructions, Sections A–E following the
current official CBSE sample-paper pattern for that subject (check cbseacademic.nic.in in this run; if you cannot open it, follow
the most recent pattern you can confirm and say "pattern as of <year>"), total marks and time, then `## Answers` with marking-scheme
style answers. Label it clearly as a Aarambh practice paper, not an official paper. It appears on /boards/ automatically.

## News strip (every finished subject)
Add one item to content/ticker.json (keep valid JSON):
  {"kind": "new", "text": "New: <Subject name> complete · <n> chapters with video solutions", "url": "subjects/<slug>/", "until": "<today + 5 days, YYYY-MM-DD>"}
Also delete any items whose "until" date has passed. Keep at most 6 "new" items (drop the oldest).


## Mind map (UPSC, Law, MBBS and Global Scholars Desk chapters ONLY — never for School subjects)
Right after the chapter's front matter, write a mind map block (it is drawn at the top of the chapter and in the PDF):

    ::: mindmap
    - <Main section 1>: <point> => <one-line detail>; <point> => <detail>; <point> => <detail>
    - <Main section 2>: ...
    :::

4–8 branches (the chapter's main sections), 2–5 points each (max ~35 characters: key terms, formulas, dates, names,
causes/effects), and after '=>' a one-line detail for each point (max ~110 characters: the fact, date, section or example to remember).
On the site the map grows like a tree: heading → branches → points → details; tapping an open part closes it. It must let a student revise the whole chapter in one look. Without the block the site builds a simpler one
automatically from the headings, so always write it for long chapters.

## Owner's private progress app (every run, after the push)
Run `python3 tools/progress_json.py` and put its output, compacted to one line of JSON, into the DESCRIPTION of the owner's
private Drive file "Prep Library progress (private).json" (file id 1ndb5C1WnB70dhisgyDvkEtmgaSfR9ztX) with the Google Drive
update_file tool (fileId + description). Nothing else goes there. If Drive cannot be reached, mention it in your message.


## News bar progress is AUTOMATIC (CEO, 22 Dec 2026)
Every build now adds "Writing now / Up next" and "Complete: <subject>" items to the news bar by itself (build.py auto_ticker). You may still add a 🆕 item for a finished subject, but never add "chapters X–Y live" progress items by hand: they go out of date.
