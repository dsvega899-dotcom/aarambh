# Nightly run: how Prep Library is updated

Runs at about 10:40 PM IST so the report arrives by 11 PM.
Site: https://dsvega899-dotcom.github.io/prep-library/ (GitHub Pages serves the repository root of `main`).

## Rules
- Nothing goes on `main` (= live) until the owner replies **publish** to the report in this session.
- All work happens on a branch `nightly/YYYY-MM-DD`.
- `python3 build.py --check` must pass before anything is pushed. It regenerates the site in place.
- Facts must be right: article numbers, amendment numbers, dates, case names, rulers, years. If unsure of a fact, leave it out rather than guess. Prefer standard references (NCERT, Laxmikanth, Spectrum, the Constitution text).
- Write as study notes in our own words; never copy coaching material, books or other websites.

## 1. The owner's uploads (Google Drive)
- Folder id is in `ops/drive-processed.json`. Process every file in it whose id is not in `processed` or `skip_ids`, or whose modifiedTime is newer than the time recorded in `processed`.
- Google Doc: read it. Optional first lines `Subject:`, `Kind:`, `Exam:` set the front matter; otherwise infer them. Keep the owner's content and wording; fix only formatting and obvious typos. Use their headings as `##` sections.
- PDF: download it into `files/<slug>.pdf`, then write an entry whose body is a short, accurate overview of what the PDF covers (read it), with the PDF attached via `file:`.
- Photo of handwritten notes: transcribe faithfully into an entry. Mark anything unreadable as `[unclear]` rather than guessing.
- Record each processed file in `processed` as `{"<id>": {"modified": "<modifiedTime>", "entry": "<entry id>"}}`.

## 1b. Student reviews (Google Form -> Google Sheet)
- Read the owner's review sheet (id `reviews_sheet_id` in `ops/drive-processed.json`; if that fails, search Drive for its title). Columns: Timestamp (DD/MM/YYYY HH:MM:SS, IST), your name, rate 1 to 5, your review, which note. If "which note" holds review text instead of a note title, treat it as part of the review and file it under `site`.
- Take only rows newer than `reviews_seen_until`.
- Match "which note" to an entry by its title (the site's button pre-fills the exact title). "Whole site" or no clear match -> key `site`.
- Leave out: spam, abuse, insults, anything sexual or hateful, and any phone number, email, address or other personal detail (drop the review if removing it would change its meaning). Never edit a review's meaning; fixing an obvious typo is fine.
- Show only the reviewer's first name (or "A student" if blank).
- List the proposed reviews in the report (name, stars, short text, which note) and the ones left out with the reason.
- On "publish", append the approved ones to `content/reviews.json` as {"name", "rating", "text", "date"} under the entry id (or `site`), and set `reviews_seen_until` to the newest timestamp you read.

## 2. Two new entries
- Pick subjects with the fewest entries; one notes entry and one important-questions entry where sensible.
- UPSC Mains depth, fully detailed, like the existing entries in `content/entries/`. Use `##` sections, tables where they help, and one `>` exam-line box.
- File names: lowercase-hyphenated, descriptive. Front matter as in `build.py`'s docstring. `date`/`updated` = today (IST).

## 2b. Instagram carousel for each new entry
- The owner posts by hand from their phone; you prepare everything.
- For each new entry write `instagram/<entry id>/spec.json` (see `instagram/fundamental-rights-articles-12-35/spec.json` and the docstring of `tools/instagram.py`): eyebrow "GS paper · Subject", title, a short subtitle, the subject colour from `config.json`, and 4-5 slides. Each slide: a heading, a `short` label for the cover, and 3-5 short points or `rows`, plus an optional `note` (the exam line). Only facts that are in the entry.
- Run `python3 tools/instagram.py instagram/<id>/spec.json instagram/<id>`. It stops if a slide is too long: shorten it. Look at the slides (make a contact sheet) and fix anything that overlaps.
- Write a caption: one hook line, "Save this for revision", "Full notes + free PDF: link in bio", a question to invite comments, and 10-15 relevant hashtags (#upsc #upscpreparation plus subject tags).
- In the owner's Drive folder `instagram_folder_id`, create a subfolder "NN Title (ready to post)" (NN = `instagram_posts_made` + 1, two digits; then increase the counter), upload Slide 1.png ... Slide N.png and a "Caption (copy and paste)" doc.
- In the report, say which posts are ready and remind: post them after replying "publish", so the link in bio leads to the new notes.

## 3. Check
- Re-read every new entry once for factual errors and fix them.
- `python3 build.py --check` passes.

## 4. Report (SendUserMessage)
Short and plain, for a student on a phone:
- What is ready: each title, subject, and whether it came from Drive or was written new.
- Anything skipped and why (unreadable file, unclear subject, etc.).
- Checks done.
- End with: Reply **publish** to put these live, or tell me what to change.

## 5. On "publish"
Merge the branch into `main` (fast-forward), push, wait about a minute, open the live site in a browser to confirm the new pages load, then confirm with the links.
