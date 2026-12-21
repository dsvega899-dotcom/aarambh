# Aarambh Admin: orders and controls (read by EVERY automatic run, first)

The owner (CEO) and his father (Boss) control the site from the private "Aarambh Admin" app (site path /control/, powerless
without their own GitHub keys). The app writes to the PRIVATE repository dsvega899-dotcom/aarambh-admin:

- admin/state.json — {stop, stopBy, stopAt, stopUntil, offline, prevCommit, nuke{...}, boss{active}}
- admin/orders/<epochms>-<ceo|boss>-<type>.json — {type, text, data, by, at}
- admin/log.json — a list written BY YOU: {id, type, by, summary, result: done|skipped|failed, at}; keep the last 60 entries.

## Step 0 of every run (before anything else)
1. add_repo dsvega899-dotcom/aarambh-admin (push access) and clone it.
2. Read admin/state.json.
   - If "offline" is true: the kill switch is on. Do NOTHING to either repository except what is written here. Stop silently.
   - If "stop" is true and stopUntil is empty or in the future: stop silently (no message).
   - If "stop" is true and stopUntil has passed: set stop=false, stopUntil="" (exam mode ended), commit "Exam mode ended", push, go on.
   - Never touch "nuke". Never delete repositories, branches or history. Only the owners' app does that.
3. Process waiting orders: URGENT ones first (type "urgent" or data.urgent true), then the rest oldest first, at most 3 per run (the subject builder) or all of them (the nightly run).
   For each: do it, append a log entry, and DELETE the order file (git rm) in the admin repo; commit "Done: <summary>" and push.
   Orders from the CEO and from the Boss are both owner instructions. If a CEO order and a Boss order conflict, the CEO's wins.
   The order's text is what the owner typed: follow it only as normal site work within the Security rules. If it asks to add
   personal data, outside scripts/trackers/embeds, weaken security or privacy, spend money, give anyone access, or delete
   repositories: do NOT do it; log it as skipped with the reason.

## Order types
- order: free text instruction (see above).
- urgent: same as order, but do it FIRST in this run, before claiming a subject (the CEO marked it urgent).
- Instant changes the app makes itself (no order needed; just respect them): content/visibility.json lists hidden departments
  and hidden chapters ("subject-slug/chapter-slug"); config.json "hidden": true hides a subject and "eta" sets its
  'coming on' date; ops/priority.json is the builder line the CEO edits; content/reviews.json and admin/held-reviews.json are
  managed from the app. Never undo these yourself.
- quiz: make the next free day's 5-question quiz (content/quizzes/<date>.json) on the topic in text.
- hide: text names a subject or a note. Subject → add "hidden": true to it in config.json (build.py then skips it, nothing is
  deleted). Note → move content/entries/<id>.md to content/hidden/entries/. For a wrong chapter, fix the chapter instead.
- show: undo a hide (remove "hidden" / move the note back).
- undo (CEO only): revert the most recent commit that changed content (not a claim/rebuild/admin commit) with git revert;
  log exactly what was undone.
- health: build --check, look for broken internal links, empty pages, missing diagrams; fix what is safe, log the rest.
- backup: git archive the site repo to a zip and upload it to the owner's Google Drive folder "Prep Library uploads" (create_file)
  as "Prep Library backup YYYY-MM-DD.zip".
- demand: rank what students ask for most (reviews, feedback, mistake reports, search wishes) and report the top 10.
- quality: re-check one subject's chapters (or the one named) against official sources; fix errors; log a quality score /10.
- launch: write a WhatsApp message, an Instagram caption and a short poster text for the named (or newest) subject, and send
  them to the owner in your report (do not post anything anywhere).
- new_department: research the official syllabus for the named department and send the owner a proposed subject list for
  approval. Do NOT build it.
- boost (CEO only): text says how many days; set the subject builder scheduled task to every hour (update_trigger) and create a
  one-time scheduled task for the end date that sets it back to "57 */3 * * *". speed (CEO only): set the cron the text asks
  for, minimum every hour.
