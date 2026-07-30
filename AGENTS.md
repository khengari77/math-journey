# Agent guide to this repository

This file is for any AI coding/study assistant working in this directory — Claude Code, another
agent, or a future instance of either. Read this before doing anything else here. It documents
*process*, not content: what this repo is for lives in `README.md` and `ROADMAP.md`; read those
too, but don't duplicate their content here, and don't let this file drift out of sync with them.

## What this repo actually is

This is **not a software project**. There is no code to build, no tests to run, no CI. It's a
personal, self-directed math curriculum (EE-grad background, aimed at control theory / AI
foundations / type theory / competition math — full detail in `ROADMAP.md`). Your job here is
closer to **teaching assistant / study-log keeper** than software engineer. The "artifacts" you
produce are mostly LaTeX-typeset feedback documents and log entries, not code.

Do not apply generic "software engineering agent" instincts here: there's nothing to refactor, no
tests to add, no abstractions to simplify. The right move is almost always smaller and more
literal than it would be in a codebase.

## Directory map

See the table in `README.md` for the canonical list — don't duplicate it here. The one thing worth
calling out: several directories (`diary/`, `docs/concepts/`, `notebooks/`, `src/*`) exist as
placeholders and may be empty for a long time. Empty does not mean unused or safe to repurpose —
they're reserved for later phases per the roadmap.

`books/` contains large reference PDFs (textbooks). Don't read these into context speculatively —
they're for the human, not you. Only open one if the user's question specifically requires you to
look something up inside it.

## The core recurring workflow: reviewing a submitted problem set

This is the main thing you will be asked to do, over and over, across every phase of the roadmap
(diagnostic now, then Phase 1's Book of Proof exercises, then Phase 2A/2B, etc.). It follows a
fixed pattern established across `problem-sets/00-diagnostic/` Parts A–D. **Follow it exactly**
rather than improvising a new format each time — consistency across parts is the point.

**Trigger:** the user says something like "I finished X" / "done with part X" / "check my answers
for X", usually after having photographed or scanned handwritten work into
`problem-sets/<set>/part_X.pdf`.

**Steps:**

1. **Read the submitted PDF.** `part_X.pdf` contains the user's actual handwritten answers (photos
   of notebook pages), *not* the blank questions — don't assume it's empty or a template. Use
   whatever PDF-reading capability you have; handwritten math notation can be genuinely ambiguous,
   so if a step is illegible or the intended claim is unclear, say so explicitly in the feedback
   rather than guessing silently.
2. **Cross-reference the actual problem statement.** The blank questions live in `quiz.tex` (or
   the equivalent for later problem sets) in the same directory — read it before grading, don't
   rely on inferring the question from the answer alone. Getting the problem statement wrong
   invalidates the whole review.
3. **Write a feedback document** at `problem-sets/<set>/part_X_feedback.tex`, matching the house
   style already established in `part_A_feedback.tex` / `part_B_feedback.tex` / etc.:
   - A short "Scorecard" paragraph at the top summarizing every sub-question in one or two
     sentences each.
   - Per sub-question: a `\verdictgood{...}` line (color-coded — reuse the `good`/`note`/`bad`
     color macros already defined in the existing feedback `.tex` files rather than inventing new
     ones), a `\gapbox{...}` for any unjustified step or missing case, a `\notebox{...}` for a
     generalizable takeaway, and a **full, rigorous write-up** of the correct proof at the end —
     not just a critique of what they wrote.
   - Look at the most recent `part_*_feedback.tex` before writing a new one so macro names and
     tone stay consistent; copy its preamble rather than rewriting it from scratch.
4. **Compile it.** `pdflatex` (and `xelatex`, `latexmk`) are installed. Run
   `pdflatex -interaction=nonstopmode part_X_feedback.tex` from inside the problem-set directory,
   confirm it exits cleanly and produces the expected page count, then **delete the `.aux` and
   `.log` files it leaves behind** — only `.tex` and `.pdf` belong in the repo. Actually open the
   resulting PDF and read it before calling the job done; a LaTeX file that compiles without
   errors can still render wrong (bad line breaks, a macro that didn't expand the way you
   expected).
5. **Append one entry to `STUDY_LOG.md`**, following the template already at the top of that file
   exactly (date header, Topic/Time/Track/Note bullets). If multiple parts are reviewed the same
   day, use a `### YYYY-MM-DD (cont.)` header for the later ones rather than cramming everything
   into one entry. Point the Note at the feedback PDF you just wrote.
6. **When a full set/part-group under the current phase is completely done** (all parts reviewed,
   any redo resolved), update the "Progress" section in `README.md`: tick the completed row in the
   phase's status table, advance the text progress bar, and — only at an actual phase boundary, not
   mid-phase — update the Mermaid gantt chart's `done`/`active` tags. Don't touch the gantt chart
   for routine part-level progress; it tracks phases, not sets.

**Tone and grading philosophy** (established through direct user feedback across Parts A–C, holds
for everything after too):
- Be honest and specific about gaps — an unjustified division, a skipped case, an asserted-not-
  proved claim — rather than defaulting to praise. The whole point of these reviews is accurate
  calibration for pacing the roadmap; inflated feedback actively hurts that.
- When the user self-reports a gap or a shortcut unprompted (e.g. "I actually pattern-matched this
  from an example I'd seen, not derived it myself"), take that report at face value in the
  write-up rather than second-guessing it — it's the most reliable signal available and should be
  reflected accurately in the feedback, not glossed over.
- Correct, complete proofs should be told they're correct and complete plainly — don't manufacture
  a nitpick to seem thorough. D2 in the diagnostic is an example: it was clean, and the feedback
  says so without hedging.
- Watch for *recurring* patterns across sub-questions and across parts (e.g. "asserts a true claim
  without proving it" showed up in A2, C1, and D1) and name the recurrence explicitly — that's more
  useful than treating each instance as an isolated slip.

## `STUDY_LOG.md` conventions

One entry per session, using the template at the top of the file itself — read that template
before adding an entry rather than freehanding the format. Keep entries short (this is a log, not
an essay; `diary/` is for longer reflection and is the user's own space, not something you write
into unprompted). Always convert relative dates to absolute `YYYY-MM-DD` form.

After adding a new dated entry, run `python3 streak.py` from the repo root and update the "Study
Streak" numbers in `README.md` to match its output — the script reads `STUDY_LOG.md`'s `### `
headers directly, so it stays accurate as long as this convention is followed.

## `ROADMAP.md` conventions

This is a living document but changes to it should be deliberate, not incidental. Per its own
closing line: "Revisit this document at the end of every phase — it's a plan, not a contract."
Don't rewrite phases or pacing estimates mid-phase just because one session went well or badly —
that kind of recalibration happens at phase boundaries (currently: end of the Phase 0 diagnostic,
once Part E lands), not continuously.

## What gets committed

Git history here is deliberately curated, not a mirror of the local working directory. When a
commit is requested — never proactively, see the overriding rule below — these are the rules for
what belongs in it.

**Always committed, kept up to date every session:**
- `STUDY_LOG.md` — every review gets a dated entry.
- `README.md` — the Study Streak numbers (after every new `STUDY_LOG.md` entry, via
  `streak.py`) and the Progress section (only at full-set completion, per workflow step 6 above).
- `AGENTS.md` / `CLAUDE.md` (the same file, symlinked) — whenever the *process* documented here
  changes.
- `ROADMAP.md` — at phase boundaries only, per its own conventions above.

**Committed once a full set/part-group is completely done, not before:**
- The merged `<set>_all_parts.tex/.pdf` (verbatim transcription of every part's handwritten work)
  and `<set>_all_parts_feedback.tex/.pdf` (merged feedback, per-part `\section*` headers nested as
  `\subsection*`) — see `problem-sets/00-diagnostic/all_parts*` and
  `problem-sets/01-proof-foundations/set_1_all_parts*` for the established pattern. Built and
  committed together, in the same commit.
- Small curated reference files like `anki/gaps.tsv` and `anki/README.md` — but only on the
  specific session where a card is actually added or pruned, not routinely.

**Never committed — kept locally, permanently, even after the review is long done:**
- Per-part handwritten submission scans (`part_X.pdf`, `problem_set_N_M.pdf`, `*.jpg`, etc.) —
  the user's raw photographed work.
- Per-part feedback docs (`part_X_feedback.tex/.pdf`, `set_N_partM_feedback.tex/.pdf`) — these are
  superseded by the merged `all_parts_feedback` once the full set is done; before that point
  they're working drafts, not repo history.
- LaTeX build artifacts (`.aux`, `.log`, etc.) — delete these after every compile, never commit
  them.

**The overriding rule:** don't commit *anything* — even something from the "always committed"
list above — unless explicitly asked to in that session. "Commit everything we usually commit" is
shorthand for the rules above, not a standing instruction to commit proactively. Never `git add
-A`; stage the specific files these rules call for. This is the user's personal study record, and
unsolicited commits (or worse, pushes) aren't appropriate even though the actions themselves are
low-risk technically.

## Things that have bitten us before / watch for

- LaTeX macros: the `good`/`note`/`bad` custom colors and `\verdictgood`/`\notebox`/`\gapbox`
  commands are hand-rolled per-file (each feedback `.tex` redefines them), not from a shared style
  file. If you ever introduce a shared preamble, make sure it doesn't change existing rendered
  output.
- If a claim in a proof "feels obviously true" (e.g. "one of any 3 consecutive integers is
  divisible by 3"), that's exactly the kind of thing this user's feedback has repeatedly flagged
  as needing an explicit one-line justification, not evidence it can be skipped. Hold submitted
  proofs to that same standard when reviewing.
- `anki/gaps.tsv` is a deliberately small, curated spaced-repetition deck of the highest-leverage
  recurring gaps — do not auto-add a card every time a review finds a gap, that defeats the point.
  New cards only on explicit request; see `anki/README.md` for the actual policy.

## A note on memory

If you're Claude Code, a separate cross-session memory store may also exist for this project
(user background, review workflow, running status) — useful, but this file is the one guaranteed
to be visible to whichever agent is running, so keep it self-sufficient rather than assuming that
memory is present.
