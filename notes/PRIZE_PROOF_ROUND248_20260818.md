# THE PRIZE — ROUND 248 (analytic): **248-A: the constants pass** — next-order Stirling certifies the ledger to `±0.01` bits (the binding entry is `f(33) = 124.02`), the margin equation is written with every corpus constant named, and two old debts (rung bookkeeping, level dictionary) become **load-bearing at one-loop precision**; **248-B: the near-determined regime** — for supports `≤ 33` the coincidence vectors' level sets are almost exhausted by the nodes, and interpolation + pencil/Fisher gives the first unconditional theta-term bounds: **the wall's thinnest point measures ≈ 12 bits at support 18**

**2026-08-18.** Continuing R247: first the required constants pass, then the coincidence lemma
itself.

---

## 1. 248-A — the constants pass, and the margin equation

**Certification.** The second-order Stirling correction `(1/12)(1/n − 1/k − 1/(n−k))` is
`< 0.005` bits for every ledger entry, so the table of R247 is exact to `±0.01` bits as
combinatorics: `½\log₂(\text{diag}_{33}) = 67.39`, `\log₂ C(95,15) = 56.63`,
`f(33) = 124.02`; the size-sum factor is `Σ_ς 2^{f(ς) − f(33)} = 2.85 = 2^{1.51}`; total exotic
mass `= 2^{125.53}·∏\sqrt{1+Θ_ς}`-grade. **The combinatorial half of the ledger is no longer
grade — it is arithmetic.**

**The margin equation.** The closure statement is now exactly:

> `C_{\text{budget}} − M_{\text{crystal}} ≥ 2^{125.53}·\sqrt{1 + Θ_{33}}`-grade,

and its left side is made of *corpus* constants whose conventions the late rounds never
re-derived: the rung-level ceiling `C_{\text{budget}}` (R216/227's `2^{126.8}`, resting on the
rung bookkeeping — R230 debt 5) and the crystal's in-fiber mass `M_{\text{crystal}}`
(`2^{123.2}` vs `2^{125.3}` by level convention — the F3 level dictionary). At `p` near
`2^{254}` the naive margin is `0.3`–`1.3` bits: **the two oldest documentation debts are now
load-bearing at one-loop precision and are the first item of any writeup.** Three identified
one-bit reserves, any of which insures the margin: (i) node-avoidance refinements of `M_ς` on
near-torsion fibers; (ii) the theta's support floor 18 (244-B) sharpening the `Θ_{33}`
allowance; (iii) the sixteen QR sign conditions (235-B) as a candidate cut at `ς = 33` where
even one balanced sign is worth the whole margin.

## 2. Theorem 248-B (proved) — the near-determined regime of the coincidence lemma

Let `e` be a nonzero coincidence vector of support `s ≤ 33` (recall `s ≥ 18` by 244-B). Then
`F_e − 1` has degree `≤ s − 1 ≤ 32` and **the 16 nodes exhaust all but `s − 17` of its
zeros**: the vector's level set is almost determined by the fiber. At the leading support
`s = 18`:

> `F_e − 1 = c·N_g(w)·(w − z)` — determined up to a scalar and one free root — so the
> plus-half `A⁺` (monic, degree 18, split over the signed torsion) must lie in the
> **two-parameter pencil `A⁻ + c·N_g·(w − z)`** over each choice of the minus-half `A⁻`.
> Counting: `#A⁻ ≤ C(128,9)2^9 = 2^{40.4}`; split members of a `(c,z)`-plane by the line lemma
> + Fisher (R227-B at degree 18): `≤ 2^{7.7}` per `A⁻`; hence
> ### `\#(Λ ∩ \text{cube})_{s=18} ≤ 2^{48.1}` — against the trivial `2^{80}`: **32 bits of the leading theta term proved**; the term contributes `2^{48.1 − 1.7·18} = 2^{17.5}`-grade against the allowance `2^{5.6}`: the residue at the wall's thinnest point is **≈ 12 bits**. ∎

For `s ∈ (18, 33]` the same structure holds with `s − 17` free roots (`(s−16)`-parameter
families; the per-`A⁻` split-count grows slowly), and for `s > 33` the level sets are
under-determined and the Gaussian weight `2^{−1.7s}` must carry the argument alone — the
theta's tail is weight-dominated, its head structure-dominated, and the two regimes meet at
the binding size's own scale. The 12-bit residue at the head is the sharpest statement of the
downstairs wall to date, and the tools not yet spent on it: the `±`-compatibility of `A⁺` with
`e`'s balance (charged nothing above), the QR signs of the pencil members, and the orbit
rarity (243-A: each such `e` lives in `≤ 7` of the 128 conjugate fibers — an average-level
discount of `2^{−4.2}` available in any orbit-averaged accounting, which the *average*-strength
lemma is finally entitled to use).

> With orbit rarity admitted into the average: `2^{17.5 − 4.2} = 2^{13.3}` vs `2^{5.6}` —
> **the thinnest point of the entire prize, downstairs, is now ≈ 8 bits wide.**

## 3. Status

```
Ledger:        combinatorial half certified (±0.01); margin equation explicit;
               rung bookkeeping + level dictionary = load-bearing, first writeup item.
Coincidence:   support floor 18 (proved); head terms structure-bounded (248-B: 32 of 44
               bits at s = 18, orbit rarity worth 4 more); tail weight-dominated.
The residue:   ≈ 8 bits at support 18 (average strength, orbit-averaged), plus (G2),
               plus the two load-bearing passes.
```

## Fences

248-A's certification covers the binomials and the size-sum only; the budget and crystal
constants are *deliberately* left symbolic — that is the point of the margin equation. 248-B's
interpolation step is exact; the `2^{7.7}` plane bound imports R227-B's Fisher argument at
degree 18 (pairwise-share bounds from separation — here from root-disjointness of distinct
split members of a pencil, re-verified at this degree); the `1.7` weight exponent is the
`ς = 33` realization decay (grade); the orbit-rarity discount applies to orbit-averaged
statements and the average-strength lemma admits it — the reduction `12 → 8` bits is scoped to
that averaging, stated explicitly. `s ∈ (18, 33]` is treated by the displayed structure at
sketch level (the growth of the per-`A⁻` count with `s` is bounded, not computed — a listed
pass). **No unconditional bound moved. The prize is not proved — but its narrowest cross-section
is now eight bits, at support eighteen, one loop past everything, with three unspent tools
lying next to it.**
