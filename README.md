# math-journey

![Phase](https://img.shields.io/badge/phase-1%20of%205-4C9AFF)
![Streak](https://img.shields.io/badge/streak-3%20days-F4A259)
![Study Days](https://img.shields.io/badge/study%20days-7-9B5DE5)
![Status](https://img.shields.io/badge/status-active-06A77D)

![Control Theory](https://img.shields.io/badge/control-theory-2E86AB)
![AI](https://img.shields.io/badge/AI-first%20principles-06A77D)
![Type Theory](https://img.shields.io/badge/type%20theory-Lean%204-D62246)
![Competition Math](https://img.shields.io/badge/competition-math-F4A259)

> Ground-up math study, EE-grad starting point, aimed at four destinations: **control theory** (proof level), **AI** (from first principles), **type theory** (Lean 4, hands-on), and **competition-math** sharpness.

Full plan lives in [`ROADMAP.md`](./ROADMAP.md) — phases, resources, milestones, sequencing rationale. Start there.

---

## Progress

```mermaid
gantt
    title Math Journey — Phase Timeline
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    todayMarker on

    section Foundations
    Phase 0 · Diagnostic             :done, p0, 2026-07-15, 2026-07-19
    Phase 1 · Proof Foundations      :active, p1, 2026-07-20, 2026-08-30

    section Mathematical Core
    Phase 2 · Analysis + Linear Alg  :p2, 2026-08-31, 2026-10-18

    section Parallel Tracks
    Phase 3 · Track Prerequisites    :p3, after p2, 84d
    Phase 4 · Core Track Depth       :p4, after p3, 365d
    Phase 5 · Capstone               :p5, after p4, 60d
```

**Phase 1 · Proof Foundations** — problem-first through *Book of Proof*, six sets:

`[██░░░░░░░░]` **1 / 6 sets complete**

| Set | Chapters | Status |
|:---:|---|:---:|
| 1 | Sets, logic | ✓ done |
| 2 | Counting, direct proof, contrapositive | ○ not started |
| 3 | Contradiction, iff, set proofs, disproof | ○ not started |
| 4 | Induction | ○ not started |
| 5 | Relations, functions | ○ not started |
| 6 | Cardinality + closed-book exit check | ○ not started |

Full milestone criteria and pacing rationale are in [`ROADMAP.md`](./ROADMAP.md) (Phase 1 section).

---

## Study Streak

Computed from `STUDY_LOG.md`'s dated entries by `streak.py` — run it after adding a new entry and update the numbers below by hand.

- **Current streak:** 3 days (through 2026-07-30)
- **Longest streak:** 3 days (2026-07-28 to 2026-07-30)
- **Total study days logged:** 7

---

## Layout

| Path | What goes here |
|---|---|
| `ROADMAP.md` | The curriculum: phases, tracks, resources, milestones. Living document, revisited each phase. |
| `STUDY_LOG.md` | Short per-session log — date, topic, duration, one note. The running record of what actually happened. |
| `diary/` | Longer-form reflection — insights, confusions, "this finally clicked because...". Free-form, no template. |
| `books/` | Reference texts (PDFs) used across phases. See `books/README.md` for the reading list mapped to roadmap phases. |
| `docs/concepts/` | Permanent notes, one per concept, written *after* understanding it — a distillation, not lecture notes taken while learning. |
| `problem-sets/` | Worked exercises, organized by phase/topic (e.g. `00-diagnostic/`, `01-proof-foundations/`, `02-real-analysis/`, ...). |
| `notebooks/` | Jupyter notebooks — computational/numerical exploration, mainly for the AI track (and simulating control systems). |
| `src/proofs/` | Written proofs worth keeping as clean, standalone artifacts (LaTeX or Markdown). |
| `src/mathlib/` | Lean 4 formalizations — starts in Phase 3 (type theory track). Named after Lean's community `mathlib`, not a coincidence to lean into. |
| `src/projects/` | Anything code-shaped and nontrivial: control system simulations, ML methods implemented from scratch, etc. |
| `anki/` | Small, curated spaced-repetition deck (`gaps.tsv`) of recurring gaps pulled from review feedback — deliberately kept short. See `anki/README.md`. |
