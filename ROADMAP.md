# Roadmap

**Starting point:** EE graduate. Solid computational calculus and linear algebra, but rusty, and never trained formally in proof-writing, analysis, abstract algebra, logic, or probability at rigor.

**Destination — four goals, pursued in parallel after a shared spine:**
1. **Control theory at proof level** — not "plug into Laplace transform," but state, prove, and understand stability/controllability/optimality results.
2. **AI from first principles** — the probability, optimization, and learning-theory foundations under modern ML, not just API calls or architectures.
3. **Type theory** — logic, lambda calculus, Curry–Howard, hands-on in Lean 4, eventually category-theoretic foundations.
4. **Competition-math sharpness** — general problem-solving strength (number theory, combinatorics, inequalities, geometry), no specific exam target.

**Pace assumption:** 10–15 hrs/week. Durations below are calendar estimates at that pace — treat them as planning scaffolding, not deadlines. First revision done 2026-07-19 at the Phase 0 → 1 boundary (see the diagnostic synthesis and the "Current window" section below); next revision after Phase 2.

**Working style:** the three deep tracks (control, AI, type theory) run **in parallel**, not sequentially — a few sessions each per week. Competition math runs alongside *everything*, from week one, as a low-prerequisite way to build proof reflexes and stay sharp while the heavier subjects are still loading their prerequisites.

---

## How the phases fit together

```
Phase 0   Diagnostic quiz
Phase 1   Proof Foundations                         (shared, ~5–6 wks)
Phase 2   Mathematical Core: Analysis + Linear Alg    (shared, ~16–18 wks)
Phase 3   Track-Specific Prerequisites                (parallel, ~10–14 wks)
Phase 4   Core Track Depth                            (parallel, ongoing, ~12+ months)
Phase 5   Advanced / Capstone                         (parallel, open-ended)

Competition math: runs continuously from Phase 1 onward, in the background.
```

Phases 1–2 are strictly shared prerequisites. From Phase 3 onward you're carrying four threads at once; the weekly split suggestion is in each phase.

---

## Phase 0 — Diagnostic ✅ (completed 2026-07-19)

Goal: find out what's actually solid vs. rusty vs. absent, so Phase 1–2 pacing is calibrated instead of guessed.

- `problem-sets/00-diagnostic/quiz.pdf` — short quiz spanning proof technique, analysis intuition, linear algebra, discrete math, and one teaser question per target track.
- All five parts submitted and reviewed 2026-07-15 → 2026-07-19; per-part feedback PDFs sit alongside the submissions.
- **Wrap-up:** `problem-sets/00-diagnostic/synthesis.pdf`. Headline: proof instincts consistently good (no wrong strategies anywhere), proof *fluency* is the trainable gap — one recurring habit (true sub-claims asserted instead of justified: A2, C1, C2a, D1), two genuine conceptual misses in new territory (B2 divergence-test converse, E1a ODE dot-notation), ordinary rust on computational linear algebra. Pacing verdicts: Phase 1 unchanged at ~5–6 wks but exit-by-milestone; Phase 2A keeps its full estimate (analysis is first contact); Phase 2B unchanged with mild optimism; scalar-ODE drill flagged before Phase 3's control material.

---

## Current window — the next 3 months (2026-07-20 → 2026-10-18)

*Written 2026-07-19 at the Phase 0 → 1 boundary. This is the concrete instantiation of Phase 1 and the start of Phase 2 for this calendar window — the phase descriptions below remain the source of truth for content and milestones.*

**Weeks 1–6 (Jul 20 – Aug 30) — Phase 1, problem-first (modality chosen 2026-07-19).** Six curated problem sets, pre-built in `problem-sets/01-proof-foundations/` (`set_1` … `set_6`, one per week below). Book of Proof is the *lookup reference* pulled when a problem exposes an unknown concept — not a cover-to-cover read. Lookups are noted in the submission (diagnostic-style integrity notes). Completing all six sets **plus** Set 6's closed-book exit check = Phase 1 done.

| Week | Set (BoP chapters) | Emphasis |
|---|---|---|
| 1 (Jul 20–26) | Set 1 — Ch 1–2 (sets, logic) | Fast pass — largely demonstrated in the diagnostic |
| 2 (Jul 27–Aug 2) | Set 2 — Ch 3–5 (counting, direct proof, contrapositive) | Contrapositive already solid (A1, E3); counting is newer |
| 3 (Aug 3–9) | Set 3 — Ch 6–9 (contradiction, iff, set proofs, disproof) | Set proofs: bring the C2a "check *all* conditions" lesson |
| 4 (Aug 10–16) | Set 4 — Ch 10 (induction, incl. A2 rematch) | Full weight — this is the A2 gap; drill the "isolate the algebraic sub-lemma" move |
| 5 (Aug 17–23) | Set 5 — Ch 11–12 (relations, functions) | Full weight — equivalence relations pay forward everywhere |
| 6 (Aug 24–30) | Set 6 — Ch 14 (cardinality) + closed-book exit check | Cantor is the payoff; Part 2 of the set *is* the Phase 1 milestone |

- Each set is reviewed through the same workflow as the diagnostic before the next one starts.
- Competition thread starts week 1: ~2–3 hrs/wk of AoPS-style number theory / counting problems.
- **Exit by milestone, not calendar:** if sets finish faster, pull Set 6's exit check forward and start Phase 2 early rather than padding.

**Weeks 7–13 (Aug 31 – Oct 18) — Phase 2 begins: Abbott ∥ Axler, alternating sessions.**

- Target by Oct 18: Abbott Ch 1–2 (the real numbers, sequences/series) with exercises; Axler Ch 1–2 (vector spaces, finite-dimensional spaces) plus a start on Ch 3 (linear maps).
- Expect Abbott to be the slow one — that's by design (first contact), not a schedule slip.
- Competition thread continues; fold in AM–GM / basic inequalities once Abbott Ch 1 is done.

**Standing micro-drills** (minutes per week, until reflexive): the scalar-ODE fact ẋ = ax ⇒ x(t) = x₀e^{at} and dot-notation reading (E1a gap); the divergence-test counterexample Σ1/n diverges though 1/n → 0 (B2 gap).

**Checkpoint:** ~2026-10-18 — review this window against actuals, write the next one.

---

## Phase 1 — Proof Foundations (~5–6 weeks)

**Why first:** every downstream subject (analysis, control theory stability arguments, ML theory, type theory, competition proofs) is written in this language: direct/contrapositive/contradiction proof, induction, sets, relations, functions, basic cardinality. This is the one unavoidable sequential dependency in the whole roadmap.

**Resource (already in `books/`):** *Book of Proof*, Hammack — free, and it is genuinely enough. Work every chapter's exercises, not just read.

**Coverage:**
- Propositional & predicate logic (informal) — pays forward directly into Type Theory (Phase 3)
- Direct proof, contrapositive, contradiction, induction (weak + strong)
- Sets, relations (esp. equivalence relations, partial orders), functions (injective/surjective/bijective)
- Cardinality: finite, countable, uncountable — first real "whoa" result (Cantor)

**Start in parallel (low overhead):**
- Competition math thread begins now: elementary number theory (divisibility, gcd, modular arithmetic, Euclidean algorithm) and basic combinatorics (counting, pigeonhole, binomial identities). These use *exactly* the proof toolkit you're building and nothing else — ideal reinforcement.
- Resource (chosen 2026-07-19 off the diagnostic — D1/D2 showed this thread starts on firm ground): AoPS *Introduction to Number Theory* and *Introduction to Counting & Probability* level material, run as periodic problem sets through the standard review workflow.

**Milestone to exit Phase 1:** you can write a clean induction proof and a clean contradiction proof unaided, state precisely what makes a function a bijection, and explain (informally is fine) why the reals are uncountable.

---

## Phase 2 — Mathematical Core (~16–18 weeks)

**Why these two, together, before anything else:** every one of the three deep tracks leans on both. Control theory needs analysis for stability/limit arguments and linear algebra for state-space structure. AI needs analysis for convergence proofs and linear algebra for essentially everything (SVD, PCA, gradients as linear maps). Type theory needs the abstraction habit analysis and linear algebra both train, and linear algebra's proof style (vector spaces as an algebraic structure) is a soft on-ramp to the abstract algebra that category theory later needs.

Run both concurrently — alternate sessions through the week rather than finishing one before starting the other; they reinforce each other (e.g. norms and completeness show up in both).

### 2A. Real Analysis
- **Resource:** Abbott, *Understanding Analysis* — chosen over Rudin for a first pass: more motivation and narrative, still fully rigorous, and it *is* what math majors use for a first analysis course.
- Coverage: the real numbers (completeness axiom), sequences and their limits, series, topology of ℝ (open/closed/compact), limits and continuity (ε-δ), differentiation, a working pass at Riemann integration (can be lighter — control theory will revisit integration in context).
- This is where "rigor" clicks. Expect this to feel like the hardest single stretch of the whole roadmap — that's normal, not a sign you're behind.

### 2B. Linear Algebra Done Right
- **Resource:** Axler, *Linear Algebra Done Right* — deliberately not a repeat of your EE linear algebra. Coordinate-free, proof-based, no determinant-first tricks. This *is* the version of linear algebra control theory and ML papers actually assume.
- Coverage: vector spaces over general fields, linear maps, eigenvalues/eigenvectors done via invariant subspaces (not determinants), inner product spaces, the spectral theorem, operators on complex vs. real vector spaces.
- The spectral theorem is the payoff result — it's the reason state-space control theory and PCA both work.

**Competition thread continues:** move from number theory/combinatorics into basic inequalities (AM-GM, Cauchy–Schwarz) — which you're now equipped to actually prove, not just apply.

**Milestone to exit Phase 2:** comfortable proving convergence/continuity from the ε-δ definition without hand-waving; can prove the spectral theorem for self-adjoint operators; can explain why "linear algebra" in an EE course and "linear algebra" in Axler are the same subject wearing different clothes.

---

## Phase 3 — Track-Specific Prerequisites (~10–14 weeks, parallel)

Foundations are shared; from here each track needs one more prerequisite layer before the "real" material. Suggested split of a 10–15 hr week: ~4–5 hrs each on two tracks, lighter touch on the third, rotating — don't try to give all three equal deep-focus time every single week, that's a recipe for shallow progress on all fronts. Competition math stays at ~2–3 hrs/week throughout.

### Control theory → ODEs & Dynamical Systems
- **Pre-drill (flagged by diagnostic E1a, 2026-07-19):** before starting this material, spend one or two short sessions on scalar linear ODEs — ẋ = ax ⇒ x(t) = x₀e^{at}, separation of variables, and reading dot notation as d/dt — so the book doesn't start on a pothole.
- **Resource:** Hirsch, Smale & Devaney, *Differential Equations, Dynamical Systems, and an Introduction to Chaos* (or Arnold's *Ordinary Differential Equations* if you want more formal density).
- Coverage: existence/uniqueness (Picard–Lindelöf), linear systems ẋ = Ax and the matrix exponential (this is where Phase 2B's spectral theorem pays off directly), phase portraits, a first pass at Lyapunov stability.
- This is the direct bridge from "EE knows Laplace transforms and Bode plots" to "prove a system is stable."

### AI → Probability Theory (rigorous)
- **Resource:** Blitzstein & Hwang, *Introduction to Probability* — rigorous but keeps intuition (Harvard Stat 110), good bridge before anything measure-theoretic.
- Coverage: probability spaces, random variables, expectation, joint/conditional distributions, law of large numbers, central limit theorem (statement + proof sketch), an introduction to why measure theory eventually matters (won't go deep yet).
- Alongside: start light optimization — convexity, gradient descent convergence intuition — as a preview of Phase 4.

### Type theory → Mathematical Logic + Lambda Calculus, hands-on Lean begins
- **Resource:** start with propositional/predicate logic formalized a notch beyond Phase 1 (natural deduction, soundness/completeness at an informal level), then Pierce's *Types and Programming Languages* (TAPL) opening chapters on the untyped and simply-typed lambda calculus.
- **Tooling starts now, not later:** install Lean 4 + `mathlib`, work through *Theorem Proving in Lean 4* and the *Natural Number Game* / *Mathematics in Lean* exercises in parallel with the TAPL reading. Formalizing Phase 1–2 results you already proved on paper (e.g. induction proofs, basic set theory, maybe an easy linear algebra lemma) in Lean is excellent reinforcement and gives immediate checkable feedback — put these in `src/mathlib/`.
- Curry–Howard correspondence is the concept this whole sub-phase is building toward: proofs *are* programs, propositions *are* types. Once that clicks, TAPL and Lean stop feeling like two separate subjects.

**Milestone to exit Phase 3:** can derive the matrix exponential solution to ẋ = Ax and assess stability from eigenvalues; can state and use the CLT correctly; can explain Curry–Howard in your own words and have formalized at least a handful of small lemmas in Lean.

---

## Phase 4 — Core Track Depth (parallel, ongoing — the "meat," ~12+ months)

This phase doesn't really end — it's where each track becomes an actual specialization. Sketched here so you can see where things are headed; we'll break each of these into its own detailed sub-plan as you approach it.

### Control theory
- Linear systems theory proper: controllability, observability, canonical forms, pole placement — Sontag, *Mathematical Control Theory* (free PDF) or Callier & Desoer.
- Lyapunov stability theory in depth (Khalil, *Nonlinear Systems* — the standard graduate reference).
- Optimal control: calculus of variations → Pontryagin's Minimum Principle → LQR. Needs a working amount of convex optimization (see AI track below — genuine cross-track reuse).
- Eventually: functional analysis (Hilbert/Banach spaces) for infinite-dimensional and robust control.

### AI from first principles
- Convex Optimization — Boyd & Vandenberghe (free PDF). Directly reused by control theory's optimal-control work above.
- Statistical Learning Theory — Shalev-Shwartz & Ben-David, *Understanding Machine Learning*: PAC learning, VC dimension, why generalization works (or fails).
- Information theory — Cover & Thomas, as needed for entropy/KL-divergence-heavy corners of ML.
- Matrix calculus and the linear-algebra-as-computation-graph view of backprop, once the above is solid.

### Type theory
- Deepen Lean formalization work — larger proofs, contributing toward or at least reading real `mathlib` source.
- Category theory — Awodey, *Category Theory* — the structure underlying both type theory and a lot of modern pure math; also clarifies things like functors/monads if you ever look at typed functional programming.
- Dependent type theory proper, moving toward Homotopy Type Theory (the HoTT book) as a stretch goal, not a requirement.

### Competition math
- Graduate from foundational problem sets to genuine olympiad-style problems across number theory, combinatorics, inequalities, and geometry. Engel's *Problem-Solving Strategies* is the standard reference here. No exam target — this track's job is to keep your proof reflexes sharp and give you hard, fast feedback the "read a textbook" tracks don't.

---

## Phase 5 — Advanced / Capstone (open-ended)

Not planned in detail yet — revisit once Phase 4 is underway. Rough shape: nonlinear/robust control, measure-theoretic probability and deeper learning theory, HoTT and formal contributions to Lean's `mathlib`, Putnam-difficulty competition practice if you want a harder ceiling by then. The nice accident here: your `src/mathlib/` folder is literally named after Lean's real community-maintained math library — a plausible long-run capstone is contributing something real to it.

---

## Logging

- `STUDY_LOG.md` — one line per session (date, what, how long, one honest note).
- `diary/` — longer-form reflection when something clicks, or doesn't.
- `docs/concepts/` — permanent reference notes once you're confident in a concept (write these *after* you understand something, as a distillation, not while learning it).
- `problem-sets/` — worked exercises, organized by phase/topic.
- `src/proofs/` — proofs worth keeping as clean written artifacts.
- `src/mathlib/` — Lean formalizations.
- `src/projects/` — anything code-shaped: simulating a control system, implementing an ML method from scratch, etc.

Revisit this document at the end of every phase — it's a plan, not a contract.
