# Study Log

One entry per session. Keep it short — this is a record, not an essay (use `diary/` for that). Format:

```
### YYYY-MM-DD
- **Topic:** what you worked on
- **Time:** duration
- **Track:** foundations / analysis / linear-algebra / control / ai / type-theory / competition
- **Note:** one honest sentence — what clicked, what didn't, what's next
```

---

### 2026-07-15
- **Topic:** Kickoff — roadmap drafted, repo structure agreed, diagnostic quiz created
- **Time:** —
- **Track:** foundations
- **Note:** Starting point recorded: EE grad, comfortable with computational calculus/linear algebra, no formal proof-writing/analysis/logic background. Diagnostic quiz in `problem-sets/00-diagnostic/` to calibrate before Phase 1 begins in earnest.

### 2026-07-16
- **Topic:** Diagnostic quiz, Part A (logic & proof technique) submitted and reviewed
- **Time:** —
- **Track:** foundations
- **Note:** A1 (contrapositive) and A3 (injective/surjective) correct and mostly rigorous unaided. A2 (induction, $2^n>n^2$) — correct base case and correct strategy, got stuck isolating the algebraic inequality $2k^2\geq(k+1)^2$ needed to close the inductive step; this is the single most common snag on this exact classic problem. Needed to look up formal induction and injective/surjective definitions — expected at this stage, not a red flag. Feedback in `problem-sets/00-diagnostic/part_A_feedback.pdf`. Signal so far: proof *instincts* (which technique to reach for) are already good; what's missing is fluency writing the pieces up rigorously and unstuck-ing algebraic sub-steps — exactly what Phase 1 is for.

### 2026-07-16 (cont.)
- **Topic:** Diagnostic quiz, Part B (analysis) submitted and reviewed
- **Time:** —
- **Track:** analysis
- **Note:** B1 ($\varepsilon$-N proof) fully correct. Initially credited as independently structuring the answer as scratch-work-then-forward-proof; self-corrected afterward — had seen other (different) worked $\varepsilon$-N examples first, so the proof *structure* was pattern-matched from those, not self-derived. What is still genuinely theirs: recognizing the pattern applied here and correctly executing the algebra (right error term, right bound, right N) on a problem they hadn't seen solved. Real transfer skill, more modest than "invented the method" — corrected in `part_B_feedback.pdf` to reflect this accurately. Good instinct on their part to flag it unprompted; keep taking these self-reports at face value, they're the most reliable calibration signal available. B2 (does $\sum 1/(n\ln n)$ converge?) — genuine conceptual gap, not a slip: concluded "terms $\to 0$ implies convergence," which is false (only the contrapositive holds — the divergence/nth-term test). Correct answer is *diverges* (integral test, $\int dx/(x\ln x) = \ln\ln x \to \infty$). Also reached for L'Hôpital on a non-indeterminate limit. This exact misconception (harmonic-series-adjacent false converse) is extremely common with no formal analysis background and is precisely what Phase 2A (Abbott) targets early — not a foundations-level red flag, just confirms real analysis is genuinely new territory as expected. Feedback in `problem-sets/00-diagnostic/part_B_feedback.pdf`.

### 2026-07-16 (cont.)
- **Topic:** Diagnostic quiz, Part C (linear algebra) submitted and reviewed
- **Time:** —
- **Track:** linear-algebra
- **Note:** C1 ($A^{-1}$ eigenvalue $=1/\lambda$) — correct derivation, but divided by $\lambda$ without checking $\lambda\neq0$; easy one-line fix (follows from $A$ injective), flagged as a general "never divide by an unjustified symbol" habit. C2(a) (subspace proof) — correctly showed closed under addition and scalar multiplication but skipped the $0\in W$ check, the third of the three standard conditions; fast fix, not a conceptual gap. C2(b) (basis for $W$) — genuinely stuck, asked for an explanation rather than guessing (good instinct), so gave the full "solve for dependent variable, parametrize by free variables, read off basis" method rather than just a nudge; worth them drilling a couple more examples before Phase 2B. Notable: used LADR (Axler) — the actual Phase 2B textbook — to look things up, an early honest preview of fit with that book. Feedback in `problem-sets/00-diagnostic/part_C_feedback.pdf`.

### 2026-07-19
- **Topic:** Diagnostic quiz, Part D (discrete math & number theory) submitted and reviewed
- **Time:** —
- **Track:** foundations / competition
- **Note:** Worked through with almost no outside lookups this time — only one small clarifying question along the way, a good sign for Phase 1 readiness. D1 ($6\mid n^3-n$) — correct factorization $(n-1)n(n+1)$ and correct high-level strategy (3 consecutive integers ⇒ one div by 3, one div by 2), but same pattern as C1: true sub-claims asserted rather than proved, plus a quieter gap in jumping from "divisible by 2 and by 3" to "divisible by 6" without naming that this needs coprimality (Euclid's lemma). D2 (pigeonhole, 12 integers mod 11) — fully correct and rigorous, no gaps; cleanest, most complete proof of the diagnostic so far, reached for unaided. Feedback in `problem-sets/00-diagnostic/part_D_feedback.pdf`.

### 2026-07-19 (cont.)
- **Topic:** Diagnostic quiz, Part E1 (control theory taste — $\dot X=-3X$ stability) submitted and reviewed
- **Time:** —
- **Track:** control
- **Note:** Now working through Part E one problem at a time rather than all at once. E1(a) (solve the ODE) — genuine miss: read the dot in $\dot X$ as Leibniz's $dy/dx$ instead of $dX/dt$, effectively solving a different equation entirely (final answer had no $t$ in it, a useful tell), plus a separate integration slip inside that wrong equation ($x^2$ term dropped). Correct answer is $X(t)=X_0e^{-3t}$ via separation of variables — first time this repo has hit the core scalar-ODE fact ($\dot x=ax\Rightarrow x_0e^{at}$) that everything in the control track builds on, so worth deliberately drilling before going further into that track. E1(b) (why sign determines stability, without the explicit solution) — correct and well-argued unaided, using "feedback" language appropriately; notably didn't depend on getting (a) right, so the qualitative/geometric intuition for stability is already there even though the algebra isn't yet. Feedback in `problem-sets/00-diagnostic/part_E1_feedback.pdf`.

### 2026-07-19 (cont.)
- **Topic:** Diagnostic quiz, Part E2–E3 (probability & logic tastes) submitted and reviewed — Part E now complete
- **Time:** —
- **Track:** ai / type-theory
- **Note:** Both fully correct, no gaps. E2 ($E[X]$, $\mathrm{Var}(X)$ for sum of two dice) — solved the one-die case first as a warm-up (good instinct, also correct), then got $E[X]=7$ and $\mathrm{Var}(X)=35/6$ via a complete, correct direct enumeration of the 36-outcome joint distribution; flagged the linearity-of-expectation/independent-variances shortcut as a note since the brute-force table won't scale past two dice. E3 (tautology check on $(P\to Q)\leftrightarrow(\lnot Q\to\lnot P)$) — correct truth table, correct conclusion (it is a tautology); this is literally the law of contrapositive stated as an equivalence, the same principle already used unprompted in A1 — nice recurring-technique connection. Self-reported needing to look up $E[X]$/variance definitions, how to read logical notation, and the definition of tautology — exactly the expected kind of lookup for Part E's "genuinely new territory" framing, and didn't cost any correctness once the definitions were in hand. Feedback in `problem-sets/00-diagnostic/part_E23_feedback.pdf`. All five diagnostic parts (A–E) are now submitted and reviewed — due for the wrap-up synthesis across all parts before Phase 1 begins in earnest.

### 2026-07-19 (cont.)
- **Topic:** Phase 0 wrap-up synthesis + roadmap recalibration at the phase boundary
- **Time:** —
- **Track:** foundations
- **Note:** Diagnostic complete, so did the promised end-of-phase recalibration. Synthesis across A–E in `problem-sets/00-diagnostic/synthesis.pdf` — headline: proof instincts consistently ahead of proof fluency (no wrong strategies anywhere in the diagnostic); one recurring trainable habit (asserting true sub-claims — A2/C1/C2a/D1); two conceptual misses in genuinely new territory (B2, E1a); LA rust. `ROADMAP.md` updated: Phase 0 marked done, Phase 1 kept at ~5–6 wks but exit-by-milestone, Phase 2A/2B estimates unchanged, competition resources fixed (AoPS Intro NT / Counting & Probability level), scalar-ODE pre-drill added ahead of Phase 3 control, and a dated 3-month execution window added (Book of Proof weeks 1–6 → Abbott ∥ Axler weeks 7–13, checkpoint ~2026-10-18). Same session, decided on a problem-first modality for Phase 1 (kinaesthetic preference, self-identified): instead of reading Book of Proof cover to cover, work six curated problem sets with the book as lookup-on-demand reference — all six pre-built in `problem-sets/01-proof-foundations/` (`set_1`–`set_6`), one per week, each reviewed before the next. Set 6 ends with a closed-book exit check (fresh induction, contradiction, bijection, and uncountability problems) that is the Phase 1 completion criterion. Phase 1 starts 2026-07-20 with Set 1 (sets & logic).
