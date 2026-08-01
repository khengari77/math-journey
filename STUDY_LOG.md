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

### 2026-07-20
- **Topic:** Phase 1, Set 1 Part 1 (sets) submitted and reviewed — first submission of the problem-first era
- **Time:** —
- **Track:** foundations
- **Note:** Strong opener. 1.1 correct throughout (small notational note: reused the letter $C$ for both a specific set and the complex numbers — same "letter already taken" habit as A3). 1.2 all six true/false correct with clean $\in$-vs-$\subseteq$ reasoning. 1.3 correct throughout, and the informal power-set-cardinality argument (1.3c) is genuinely good — it's exactly the induction Set 4 will ask for later, already worked out conceptually. 1.4 correct except (c), which asserted $A\times B\neq B\times A$ without quite closing the argument with a concrete witness pair — same recurring "assert, don't fully justify" pattern from the diagnostic (A2/C1/C2a/D1), so still the thing to watch. 1.5(a) fully correct, with an unprompted and genuinely useful connection between De Morgan's law and digital logic's $\overline{A+B}=\overline A\cdot\overline B$ — real transfer from the EE background. 1.5(b) (indexed sets, self-reported as brand new material, along with power sets and describing sets in words) got the right final answer $\bigcap_{i=1}^\infty(-1/i,1/i)=\{0\}$, but only proved the easy direction (0 is in every interval) — the harder direction (nothing else survives) was replaced with an informal "reaches $i=\infty$" argument rather than the Archimedean-property argument that's actually needed; full two-direction write-up given. Feedback in `problem-sets/01-proof-foundations/set_1_part1_feedback.pdf`.

### 2026-07-28
- **Topic:** Phase 1, Set 1 Part 2 (logic) submitted and reviewed
- **Time:** —
- **Track:** foundations
- **Note:** 2.1 (statement vs. non-statement) and 2.2 (truth tables for De Morgan and material implication, plus the vacuous-truth explanation) both fully correct, though 2.2(a)'s identity went unnamed despite already knowing "De Morgan's Law" by name from 1.5(a). The session's real signal is a single recurring mechanical gap across three separate sub-problems: in 2.3(b), translated $\exists x\,\forall y\,(x\le y)$ using the same $\forall\dots\exists\dots$ word order as 2.3(c) instead of $\exists\dots\forall\dots$, which silently flipped the answer from false to true and erased the entire point of the exercise (quantifier order changes meaning); in 2.4(b) and 2.4(c), negated a nested quantifier chain by flipping only the innermost relation and leaving every quantifier untouched, when negation requires flipping each quantifier ($\forall\leftrightarrow\exists$) on the way in. Same root cause each time: quantifier order/flips aren't yet a fully automatic mechanical step, even though the informal, single-quantifier case (2.4a) is solid. 2.5 mostly clean — correct converse and contrapositive, correct 3-line proof that the converse holds, and 2.5(b) correctly named "the contrapositive" as the one equivalent to the original — but the negation of the conditional was written as another conditional instead of the required conjunction $P\land\lnot Q$. 2.5(b)'s cited tautology, $\lnot P\Rightarrow\lnot Q$ (the inverse's form, not $\lnot Q\Rightarrow\lnot P$), was initially flagged as a conceptual gap; self-reported as a transcription slip instead, which the correct contrapositive written three lines above it corroborates — corrected in the feedback doc. Pushed back (in-chat) on two of the three points raised about this review: 2.4(b)/(c)'s quantifier-flip requirement is explicit in the problem's own parenthetical and is the same move made correctly in 2.4(a), and 2.3(b)/(c)'s "more" vs "less" wording choice doesn't address the actual issue, which is quantifier *order* ($\forall\exists$ written where $\exists\forall$ was needed), not relation direction — both gaps stand as originally assessed. Essentially no outside lookups this time (self-reported), beyond one pre-submission wording clarification on 2.4 answered directly in-session. Feedback in `problem-sets/01-proof-foundations/set_1_part2_feedback.pdf`.

### 2026-07-28 (cont.)
- **Topic:** Phase 1, Set 1 Part 2 — redo of 2.3(b) and 2.4(b),(c), reviewed
- **Time:** —
- **Track:** foundations
- **Note:** Both flagged quantifier-flip gaps fixed correctly on the first redo attempt. 2.4(b) and 2.4(c) now flip every quantifier on the way in ($\forall x\,\exists y\,y^2=x$; $\exists\varepsilon\,\forall N\,\exists n\ge N\,|a_n-L|\ge\varepsilon$), matching the mechanical rule exactly — the earlier "negate only the innermost relation" habit is gone. 2.3(b) is now translated with the correct $\exists x\,\forall y\,(x\le y)$ order and correctly judged false, and the closing sentence ("b is false because it implies an absolute smallest integer") shows the $\exists\forall$-vs-$\forall\exists$ distinction is now genuinely understood, not just pattern-matched. Two small polish points left, both justification-precision rather than correctness: 2.3(b)'s "integers are infinite" reasoning isn't quite sufficient on its own (needs the concrete witness $x-1$, since $\N$ is also infinite but has a least element), and 2.3(c)'s invocation of "the Archimedean Property" reaches for a bigger tool than the one-line direct construction actually needs. Addendum appended to the same feedback doc: `problem-sets/01-proof-foundations/set_1_part2_feedback.pdf`. Set 1 (both parts, plus the redo) is now fully done. Also added `streak.py` and a visual progress section (Mermaid gantt chart of the phase timeline, Phase 1 set-by-set progress table, colored badges) to `README.md` this session, plus corresponding new workflow steps in `AGENTS.md`/`CLAUDE.md`.

### 2026-07-29
- **Topic:** Phase 1, Set 2 Part 1 (counting) submitted and reviewed
- **Time:** —
- **Track:** foundations / competition
- **Note:** Strong start to Set 2, on pace with the roadmap's week-2 slot. 1.1 correct throughout, including a clean, fully-reasoned explanation of the ordered-vs-unordered overshoot factor in (c). 1.2(a) and (c) are clean, correct binomial-coefficient computations. 1.2(b) (Pascal's identity by counting) has exactly the right case split (contains a fixed element vs. doesn't) but both cases are asserted rather than justified, and — the more significant miss — the write-up stops before ever stating the concluding sentence that the two mutually exclusive, exhaustive cases add to give the identity; full write-up supplied. 1.2(d) correct both ways, and the second way nicely reuses the Set 1 power-set result (1.3c) as the problem intended — real continuity across sets. 1.3(a) is a clean, correct double-counting explanation. 1.3(b) lands the right final answer (60) but silently multiplies the moduli ($|U|/(5\cdot2)$) to get $|A\cap B|$ without noting this only works because $\gcd(2,5)=1$ — flagged as directly relevant groundwork for the competition number-theory thread starting alongside this set. No new instance of the diagnostic's "assert instead of prove" pattern beyond 1.2(b) — otherwise a clean, well-justified submission. Feedback in `problem-sets/01-proof-foundations/set_2_part1_feedback.pdf`.

### 2026-07-30
- **Topic:** Phase 1, Set 2 Part 2 (direct proof) submitted and reviewed
- **Time:** —
- **Track:** foundations
- **Note:** 2.1(a) and 2.1(b) (sum/product of two odds) both get the algebra and the closure-under-$+/\times$ justification right, but both stop one sentence short of the actual conclusion — never explicitly invoke the definition of even/odd to close the argument ("$m+n=2k$, therefore $m+n$ is even"). This is the same "proof stops right before its own conclusion" pattern flagged in 1.2(b) last session, now recurring twice more in a single submission — worth watching as its own habit distinct from the diagnostic's older "asserts without proving" pattern. 2.2(a) (transitivity of divisibility, $a\mid b,b\mid c\Rightarrow a\mid c$) is correct but never names the witness $X=kj$ or justifies $kj\in\Z$ — a smaller version of the same under-specification habit. 2.2(b) (the $a\mid(mb+nc)$ workhorse lemma) reaches the right final answer but is written backward: opens by *assuming* the equation it's supposed to derive ($mb+nc=ax$) rather than substituting $b=ad,c=ae$ directly and reading off the witness $X=md+ne$ — a genuine logical-direction issue, not just a missing line; full corrected write-up given. 2.3 (proof by cases, $n^2+n$ even) was the strongest write-up in the batch: both cases correctly concluded "is even," explicit exhaustiveness statement at the close — exactly the habit missing in 2.1, called out directly as a contrast. Feedback in `problem-sets/01-proof-foundations/set_2_part2_feedback.pdf`.

### 2026-07-30 (cont.)
- **Topic:** Phase 1, Set 2 Part 2 — redo of 2.1(a)/(b), 2.2 gaps confirmed understood
- **Time:** —
- **Track:** foundations
- **Note:** Self-reported fix (no re-photographed submission, taken at face value): 2.1(a) and 2.1(b) now close with the explicit "therefore ... is even/odd, by definition" sentence that was missing, matching the complete write-ups already given in the feedback doc. Also confirmed understanding of both 2.2 gaps — 2.2(a)'s unnamed witness and 2.2(b)'s backward, assumes-the-conclusion proof structure — without a redo submission, since both final answers were already correct and only the justification/logic direction needed fixing. Discussed candidate new Anki cards for the "proof stops one sentence short of its own conclusion" pattern (now recurring 3x: 1.2b, 2.1a, 2.1b).

### 2026-07-31
- **Topic:** Phase 1, Set 2 Part 3 (contrapositive) submitted and reviewed
- **Time:** —
- **Track:** foundations
- **Note:** All three problems correctly choose and execute contrapositive, including 3.3(b)'s tricky De Morgan negation of an "or" into an "and" (Set 1 material paying off as intended). 3.1's direct attempt is a genuine, productive "feel the jam" moment: factoring into $(x-1)(x-5)=2a$ forces a case split on $x$'s parity to go anywhere — functionally the contrapositive already, just not labeled — and a crossed-out false start (testing $x=2a+1$, i.e. the converse) was self-corrected to the right setup ($x=2a$) before the final write-up. But a single gap now recurs in all three sub-questions, in a new form: after correctly deriving the contrapositive's conclusion, the write-up never states the final sentence translating that back into the *original* claim — 3.1 cites the abstract rule $P\Rightarrow Q\iff\lnot Q\Rightarrow\lnot P$ symbolically without applying it to its own $P,Q$; 3.2 and 3.3(b) both stop at the contrapositive's conclusion without the closing "therefore [original statement]" sentence. This is the "proof stops one sentence short of its own conclusion" habit from Part 2 (1.2b, 2.1a, 2.1b) showing up in a new guise — six occurrences across two parts now. Secondary, smaller gaps also recur: unjustified closure steps (2.2's pattern) in all three, and 3.3(b) additionally omits the nonzero-denominator clause ($b\neq0,d\neq0$) from the definition of rational. 3.2 also included a correct but unrequested extra case (the converse) whose key step ($a\bmod3\neq0\Rightarrow a^2\bmod3\neq0$) was asserted rather than checked for $a\in\{1,2\}$. Feedback in `problem-sets/01-proof-foundations/set_2_part3_feedback.pdf`. Set 2 is now fully reviewed (Parts 1–3 all done).
