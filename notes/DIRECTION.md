# Session direction (updated 2026-07-17, late — descent pivot)

**OPERATIVE ROADMAP: [descent_certificate_roadmap.md](descent_certificate_roadmap.md).**
The north star is upgraded from "tower recursion → T3-weak" to the joint
proxigap × rs-mca **Descent Certificate** path: close one adjacent
staircase `U(a0+1) <= B* < L(a0)` for a deployed row via the rung theorem
`RS_n -> RS_{n/2} (+) Curve_{n/2}` (exact identity for even words) plus
per-rung curve certificates at the deployed prime. The stack below is
retained for the sub-tracks it still governs.

*One page. Read by all tracks working in this worktree. Supersedes ad-hoc
priorities in older notes; falsifiable milestones only.*

## North star

**Turn the tower recursion into a proven quenched ceiling for fiber words
(T3-weak).** Rationale: it is the only live thread that (i) touches the
prize object (worst-case list sizes) directly, (ii) has a proof-shaped
structure already discovered (condensate renormalizes down the
Z₂-tower: even sector of level n = full problem at level n/2; quarter
sector gated by level-2n arithmetic; cap 122 / floor 70 derived exactly),
and (iii) composes with the Lean track's pre-wired seam
(`batchSoundnessGE_of_line`, below-Johnson duals, m-way lift).

## Priority stack

1. **Primary — T-C tower recursion** (Link A note; targets T-A..T-D).
   Status: (16,5,1) Cond 122/70 PASS; n=32 is **gas-dominated**
   (\(\theta=\Lambda_{\max}/(C(32,6)/p)\approx0.98\)–\(1.14\) at 193/353;
   p=97 outlier \(\theta\approx0.82\)). Tight clean band \(\theta\le1.08\)
   mildly FAIL at 353 (got 1.14); qualitative gas law PASSES.
   M1: closed-form 8-pt profiles + gas remainder with
   \(\theta\in[0.9,1.15]\). Lit: Jo 2026/1432 (post-J MCA poly/q);
   KKH 2026/782 (near-capacity condensate).
2. **Background agents (do not block on them):** (b) the ‖c‖_∞ √s-gap
   attack (Lemma A.5.3.8 → census scaling); (c) the s=128 census
   (P1–P5 predictions recorded in the prompt). They feed the κ-ladder;
   the ladder does not gate the north star.
3. **Lean track:** formalize the T1 statement (split-tuple relation
   extraction, Finset/Vieta style) once T-A stabilizes the algebra;
   do not start proving before the paper-level statement freezes.
4. **Submission draft:** §A.5.3 is frozen except verified additions.
   Link A stays in its working note until M1 lands; then it becomes a
   top-level section with the two-fluid-at-list-level evidence.

## Standing discipline

- Predict-then-run for every new configuration; contradictions are
  headlines, not footnotes.
- Every claim tagged; every computation a `notes/verify_*.py`;
  one commit per completed step, verdict-first messages.
- Parallel sessions: `git status`/`log` before editing; `git add` own
  files only; number-theory sections (§A.5.3.x) and Link A sections are
  separate ownership until M1.

## Kill / pivot criteria

- If the recursion fails at m=3 beyond what gas contamination
  quantitatively explains → pivot primary to T-B (stratification law)
  and record the failure as the finding.
- If agent (b) hits a wall equivalent to the known Q2/Q3 absences →
  park it; do not grind. κ = 9/20 stands on its own.
- If s=128 falsifies P2 (a genuine Poisson accident appears) → that
  outranks everything; re-open the accident channel immediately.

## What "done" looks like for this session arc

A statement of the form *"for all fiber words over p ≡ 1 (mod 2n),
Λ_{m+g} ≤ Cond(n,m,g) computed by tower recursion, with strata weights
determined by v₂(p−1), plus a gas term vanishing for certified primes"* —
proved at the level of rigor of the submission's §A theorems, verified
at every measured configuration, and consumable by the Lean seam.
