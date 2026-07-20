# math-journey

Ground-up math study, EE-grad starting point, aimed at four destinations: **control theory** (proof level), **AI** (from first principles), **type theory** (Lean 4, hands-on), and **competition-math** sharpness.

Full plan lives in [`ROADMAP.md`](./ROADMAP.md) — phases, resources, milestones, sequencing rationale. Start there.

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

## Status

Phase 0 (diagnostic) — just kicked off. See `problem-sets/00-diagnostic/`.
