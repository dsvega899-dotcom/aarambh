# Hindi version (approved by the owner on 20 Dec 2026)

Start AFTER the English chapters are complete (tools/next_subject.py prints ALL DONE). Order: School (Class 9–12) first, then UPSC.
Law and MBBS stay English-only for now.

## How it works
- Hindi chapters live in content/hi/chapters/<slug>/NN-<chapter>.md (same format as English: Think deeper with ::: solve video
  solutions, Practice questions + Answers, optional PYQs). Front matter: title in Hindi.
- Pages are built at /hi/subjects/<slug>/<chapter>/ and /hi/subjects/<slug>/ (+ /hi/subjects/<slug>/all/ for the PDF), with
  <html lang="hi">, and a language switch "EN | हिं" on every chapter page that has the other language.
- Write in proper NCERT Hindi-medium terminology (विद्युत धारा, प्रतिरोध, मौलिक अधिकार …), never word-by-word translation.
  Keep numbers, units and chemical formulas in standard form.
- Diagrams: reuse the English SVGs, or add Hindi-labelled copies as content/diagrams/<slug>/hi-<name>.svg.
- Search index includes Hindi chapters; the news strip gets a "new" item for each Hindi subject.
- tools/next_subject.py --lang hi picks the next School/UPSC subject that has English chapters but no Hindi chapters.
