# Nightly run: how Aarambh is updated

Runs at about 10:40 PM IST so the report arrives by 11 PM.
Site: https://dsvega899-dotcom.github.io/aarambh/ (GitHub Pages serves the repository root of `main`).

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

## Weekends (owner's rule, 21 Dec 2026)
Saturday and Sunday (IST) are for developing the site, not uploading notes: on those nights SKIP "Board practice papers backfill" and any new notes or chapters. Reviews, mistake fixes, the news strip and the daily quiz still run every night.

## 1b. Student reviews (Google Form -> Google Sheet)
- Read the owner's review sheet (id `reviews_sheet_id` in `ops/drive-processed.json`; if that fails, search Drive for its title). Columns: Timestamp (DD/MM/YYYY HH:MM:SS, IST), your name, rate 1 to 5, your review, which note. If "which note" holds review text instead of a note title, treat it as part of the review and file it under `site`.
- Take only rows newer than `reviews_seen_until`.
- Match "which note" to an entry by its title (the site's button pre-fills the exact title). "Whole site" or no clear match -> key `site`.
- Leave out: spam, abuse, insults, anything sexual or hateful, and any phone number, email, address or other personal detail (drop the review if removing it would change its meaning). Never edit a review's meaning; fixing an obvious typo is fine.
- NEVER publish any name (the owner decided on 20 Dec 2026: zero student data). Ignore the name column completely, even if filled.
  Give every new review a random study username in the style AdjectiveNoun + two digits (e.g. CuriousComet27, BraveOwl42) that is
  not already used in content/reviews.json. Remove anything personal from the review text (names, phone numbers, emails, school or
  college names, addresses, social-media handles, links); if little is left after that, skip the review.
- OWNER'S RULE (21 Dec 2026): GOOD reviews go live automatically; BAD reviews are HELD for the owner to check.
  - GOOD = 4 or 5 stars AND the text is positive or neutral. Append it straight away to `content/reviews.json` as
    {"name", "rating", "text", "date"} under the entry id (or `site`), build and push. No approval needed.
  - BAD = 1, 2 or 3 stars, OR any complaint/negative text whatever the stars (e.g. "wrong", "missing", "bad", "not
    complete", "need more content" counts as a complaint), OR anything you are unsure about. Do NOT publish it. Add it to
    the private admin repository file `admin/held-reviews.json` (dsvega899-dotcom/aarambh-admin; a list of
    {"at", "rating", "text", "note", "username"}; never the student's name) and list it in your report under
    "⚠️ Held for you to check", with the stars, the text and what it is about. The owner decides: reply "publish
    review <n>" to put it live, or "drop review <n>". A complaint about content is also a to-do: say in the report what
    could fix it.
  - Spam, abuse and personal details are still left out completely (rules above), never held or published.
  - Either way, set `reviews_seen_until` to the newest timestamp you read, so no review is handled twice.
- Report: the reviews that went live (username, stars, short text) and the held ones.

## 2. Two new entries
- Pick subjects with the fewest entries; one notes entry and one important-questions entry where sensible.
- UPSC Mains depth, fully detailed, like the existing entries in `content/entries/`. Use `##` sections, tables where they help, and one `>` exam-line box.
- File names: lowercase-hyphenated, descriptive. Front matter as in `build.py`'s docstring. `date`/`updated` = today (IST).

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

## Step 2b: Daily quiz (every night)
Add `content/quizzes/<tomorrow's date>.json` (tomorrow in IST) with exactly 5 questions: 4 options each,
`answer` = index 0-3 of the correct option, a short `explain`, a `subject` slug. Mix subjects, Prelims level,
facts must be certain. The site shows the newest quiz dated on or before today, so it goes live at midnight IST
once published. `build.py --check` validates the format. Mention the quiz topics in the report.

## Notices
Notices live in `content/notices.json` (id, date, title, text, optional link). Add one only when the owner asks
or when a real new feature/section goes live. New notices show once in the popup, then stay in Notifications.

## Security rules (always)
- Never add third-party scripts, trackers, iframes or embeds. Only the site's own files under assets/ may run.
- No inline <script> blocks: the Content-Security-Policy forbids them. Put code in static/*.js.
- Links inside notes: only https:// or site-relative. Never javascript:, data: or // links.
- Never put personal details (phone, email, address) of anyone on the site, including reviewers.
- Never commit secrets, keys or passwords to the repository.

## School section (Class 9 to 12, CBSE / NCERT)
- 34 school subjects (slugs c9-*, c10-*, c11-*, c12-*) use `exam: school` in the front matter.
- Each night, add ONE UPSC/college entry and ONE school entry (pick the subjects with the fewest entries in each group),
  unless the owner asks otherwise. Alternate notes and important-question sets.
- School content must follow the current CBSE / NCERT syllabus. Do not quote chapter numbers or textbook page numbers.
- Board-exam focus for Class 10 and 12: formats, step marking, diagrams and solved examples.

## Departments and the nightly quota (from 20 Dec 2026)
The site has 245 subjects in five departments (see `departments` and each subject's `dept` in config.json):
School (102, `exam: school`), UPSC (31, `exam: upsc`/`both`), Law (50, `exam: law`), MBBS (50, `exam: mbbs`),
Personality Development (12, `exam: personality`).

**Every night write 4 new entries** (this replaces "two new entries" above and the school rule above):
1. one School entry, 2. one UPSC entry, 3. one Law or MBBS entry (alternate nights), 4. one entry from any department.
Always pick subjects with the FEWEST entries first, so every subject reaches 4 entries over time. Mix notes and important-question sets.

Quality rules per department:
- **MBBS:** standard-textbook facts only; no drug doses for patients; add the line "Study notes for exams, not medical advice." at the end.
- **Law:** cite the correct Act and section (BNS/BNSS/BSA, not IPC/CrPC/Evidence Act, unless explaining the old law); leading cases with year.
- **School:** follow the current CBSE/NCERT syllabus; solved examples and board-style questions.
- **Personality Development:** practical exercises; no medical or therapy claims.

## Mistake reports (every night)
Responses in the review sheet whose note starts with "[MISTAKE]" are error reports, NOT reviews: never show them as public
reviews. For each one: open the chapter/note it names, check the claim against NCERT/official sources, fix the content if the
report is right (commit "Fix: <chapter> (reader report)"), and list in the night report what was reported and what you changed
(or why no change was needed). Ignore abusive or spam reports.

## Board practice papers backfill (one per night)
If a completed Class 10 or Class 12 subject (it has content/chapters/<slug>/) has no content/boards/<slug>.md yet, write its
practice paper following the "Board practice paper" section of ops/SUBJECT_RUN.md. Do one per night, Class 10 Science first.

## News strip (every night)
content/ticker.json feeds the TV-style strip under the menu. Each night:
1. Remove items whose "until" date has passed.
2. Add 2–4 fresh "news" items about exams our students take (CBSE boards, UPSC, NTA exams such as NEET/CUET/JEE/UGC NET, CLAT/AILET,
   state law entrances). Only facts confirmed on the OFFICIAL website or in two reliable news reports; "url" must be the official
   https:// site (cbse.gov.in, upsc.gov.in, nta.ac.in, consortiumofnlus.ac.in …) or a page on our site. One plain line each, max 150
   characters, no rumours, no politics, no paid coaching promotion. "until": the day the news stops mattering (deadline or exam day),
   at most 30 days ahead.
3. Keep the "soon" items (Hindi version, notes for students around the world, new subjects every few hours on weekdays) unless the owner says otherwise.
Keep 6–12 items in total.
