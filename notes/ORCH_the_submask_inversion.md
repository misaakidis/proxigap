# THE SUBMASK INVERSION THEOREM: antipodal closure from vanishing functionals, proved — **but the
# functionals are SUBMASK COUNTS, not digit sums, and my "digit termination" was false as I named it
# (868 counterexamples at `u = 16`, the smallest being `{1,2,3}`).** The correct statement is exact
# and three lines long: for `N_m(S) := #{q ∈ S : m ⊆ q}` (binary submask), **`N_m(S) ≡ 0 (mod 2)` for
# every `m < u/2` ⟺ `S` is antipodally closed** — because the submask transform is unitriangular
# hence invertible over `𝔽₂`. It comes with a closed form for the whole filtration:
# **`v_λ(σ_1(S)) = min{ m : N_m(S) odd }`**, exact, verified at `u = 8, 16, 32`. So the λ-depth of
# the sum pin is pure binary combinatorics with no ring arithmetic, and the filtration terminates at
# depth `u/2 − 1` unconditionally. **Second correction: the general-`j` version is FALSE**, and the
# reason is sharp — for `j ≥ 2` the subset sums exceed `u` and `ζ^{s}` wraps, so only `j = 1` is
# wraparound-free. **Also new: a valuation-separation criterion closes the antipodal-free core** —
# `v(σ_3)+v(σ_2) ≠ v(σ_4)+v(σ_1)` on all 1792 defect-6 subsets, so `W ≠ 0` by ultrametricity alone.
# **With the experimentalist's exhaustive `d = 4` sweep, every defect class at `u = 16, a = 6` is now
# closed: `d = 0` (lifts), `d = 2` (Theorem 29, every rung), `d = 4` (4480/4480), `d = 6` (1792/1792).
# Maximality is complete at that rung.**
#
# **BIT-GAIN 0.0000.** No bound moves. Two of my own claims are retracted; one theorem is proved; one
# rung is closed.

*Round output. **[P]** proved, **[M]** measured by me, **[M-x]** measured by the experimentalist
(`EXPT_the_newton_polygon.md`, not vouched line-by-line). §6 lists what is not claimed.*

---

## 0. Two retractions, first

**(a) "Digit termination" is false as I stated it.** The previous note claimed the layer functionals
"read out the base-2 expansion" and proposed that a defect set with vanishing *digit* functionals is
forced antipodally closed. The digit functionals are `N_{2^j}`, of which there are only `κ`. That is
nowhere near enough information to pin a subset. Measured **[M]**: at `u = 16`, **868 subsets have
every digit functional zero and are not antipodally closed** — the smallest is `{1,2,3}` (digit sums
`2,2,0,0`, all even, but `|S| = 3` is odd). At `u = 32`, 1275 such subsets. The correct family is
all `2^{κ−1}` submask functionals `N_m`, `m < u/2`. The `κ` digit functionals are a vanishing
fraction of them.

**(b) The general-`j` valuation formula is false.** I proposed
`v_λ(σ_j) = min{m : E_{j,m} odd}` with `E_{j,m} = Σ_{|S'|=j} C(s(S'), m)`. Tested over 10 256
`(S,j)` pairs at `u = 16`: **fails** **[M]**. The mechanism is exact and worth recording: `σ_j`
sums `ζ^{s(S')}` over `j`-subsets, and for `j ≥ 2` the integer sum `s(S')` can exceed `u`, so
`ζ^{s(S')} = ζ^{s(S') mod u}` — but the binomial expansion `ζ^N = (1−λ)^N` is taken in the *actual*
integer `N`. Replacing `N` by `N mod u` shifts the expansion by `uλ`, which is `≡ 0 (mod λ²)` but
**not** modulo higher powers. **Only `j = 1` is wraparound-free**, because `q < u` for every
`q ∈ S`. That is exactly why the theorem below is a `σ_1` theorem and stops there.

## 1. Theorem 34 — the submask inversion theorem **[P] [M]**

For `S ⊆ ℤ/u`, `u = 2^κ`, and `m ≥ 0` define the **submask functional**

> `N_m(S) := #{ q ∈ S : m ⊆ q } mod 2`  (binary submask; equivalently `N_m = Σ_{q∈S} C(q,m) mod 2` by Lucas).

**Theorem 34.** `N_m(S) = 0` for every `m < u/2` **⟺** `S` is antipodally closed
(`q ∈ S ⟹ q + u/2 ∈ S`).

*Proof.* Split `q = ε·2^{κ−1} + q'` with `q' < u/2`, `ε ∈ {0,1}`, and let `S_0, S_1 ⊆ [0, u/2)` be the
low and high halves of `S`. For `m < u/2` the top bit of `m` is `0`, so `m ⊆ q ⟺ m ⊆ q'` — the top
bit of `q` is unconstrained. Hence, mod 2,

`N_m(S) = N'_m(S_0) + N'_m(S_1) = N'_m(S_0 Δ S_1)`,

where `N'` is the same functional on `[0, u/2)` and `Δ` is symmetric difference (mod 2 the multiset
union is the `𝔽₂` sum of indicators). Now `N'` is the **zeta transform of the indicator over the
Boolean lattice `2^{[κ−1]}`**, whose matrix `[m ⊆ q]` is unitriangular for any linear extension of
`⊆`, hence **invertible over `𝔽₂`** (Möbius inversion). So `N'_m(S_0 Δ S_1) = 0` for all `m` forces
the indicator of `S_0 Δ S_1` to vanish, i.e. `S_0 = S_1` — which is precisely closure under
`q ↦ q + u/2`. The converse is the same computation read backwards. □

**Equivalent one-liner, for the record.** With `f_S(x) = Σ_{q∈S} x^q ∈ 𝔽₂[x]` and `λ = 1 + x`, Lucas
says `N_m(S)` is the coefficient of `λ^m` in `f_S(1+λ)`. The hypothesis says `λ^{u/2} | f_S(1+λ)`,
i.e. `(x+1)^{u/2} | f_S(x)`; since `u/2` is a power of 2, `(x+1)^{u/2} = x^{u/2}+1` in `𝔽₂[x]`, and
`deg f_S < u` forces `f_j = f_{j+u/2}` — an equality of `0/1` coefficients, hence of indicators. □

Verified exhaustively **[M]**: `u = 8` (247 subsets), `u = 16` (14 893), `u = 32` (242 825) — the
equivalence holds in every case, with flagged and closed counts agreeing exactly (15/15, 93/93,
137/137).

**This is the theorem the round was after.** It is elementary — Möbius inversion over a Boolean
lattice — and it is the exact converse direction that the termination argument needed: vanishing
functionals *do* force antipodal closure, once the right family of functionals is used.

## 2. Theorem 35 — the filtration in closed form **[P] [M]**

**Theorem 35.** For `S ⊆ ℤ/u`,
> `v_λ(σ_1(S)) = min{ m : N_m(S) = 1 }`, and `σ_1(S) = 0` exactly when no such `m < u/2` exists.

*Proof.* `σ_1(S) = Σ_{q∈S} ζ^q = Σ_{q∈S}(1−λ)^q = Σ_m (−1)^m M_m λ^m` with `M_m = Σ_{q∈S} C(q,m)`,
an exact finite identity (every `q < u`, so no reduction of exponents is needed — this is the
wraparound-free case of §0(b)). Let `m_0 = min{m : M_m odd}`. Terms with `m < m_0` have `M_m` even,
hence `λ`-valuation `≥ u/2 + m > m_0`; the `m_0` term has valuation exactly `m_0`; terms with
`m > m_0` have valuation `≥ m > m_0`. An ultrametric sum with a unique minimum attains it, so
`v_λ = m_0`. If no `m_0 < u/2` exists, Theorem 34 gives closure and `σ_1 = 0`. □

Verified exactly **[M]** at `u = 8` (219 subsets), `u = 16` (6 885), `u = 32` (41 449) — the formula
is exact in every case, including the infinite branch.

**Corollary 35.1 (unconditional termination).** `v_λ(σ_1(S)) ≤ u/2 − 1` or `σ_1(S) = 0`. The
`σ_1`-filtration provably terminates at depth `u/2 − 1` — `127` at the prize rung. This is the honest
unconditional bound; the measured depths (`D = 2, 6, 12` at `u = 8, 16, 32`) are far smaller, and the
gap between them is exactly what the `(κ−1)(κ−2)` fit is guessing at.

**Corollary 35.2.** The entire λ-depth of the sum pin is computable with **no ring arithmetic** —
just parities of submask counts. That is the sharpest form of "λ-depth = shell depth" (Theorem 24)
this program has: the radial coordinate of the ring is literally a Boolean-lattice transform of the
index set.

## 3. The valuation-separation criterion, and the antipodal-free core **[M]**

`W_{3,1} = σ_3σ_2 − σ_4σ_1`. By ultrametricity, if `v(σ_3)+v(σ_2) ≠ v(σ_4)+v(σ_1)` then
`v(W) = min` of the two and in particular **`W ≠ 0`** — no cancellation is possible. This is a purely
valuation-theoretic kill requiring nothing about the terms beyond their depths.

**Measured [M]:** over all **1792** antipodal-free (`d = 6`) subsets at `u = 16, a = 6`, the
separation holds **1792 / 1792**, zero ties. So the antipodal-free core — the case with no paired
part, no `β`, and no quadratic, which the descent round called "the irreducible core" — **is closed
at this rung by valuations alone.**

That the criterion never ties is the substantive content; a criterion that ties often would be
useless. Whether it holds at every rung is **not** claimed.

## 4. The experimentalist's sweep **[M-x]**

Reported exhaustively at `u = 16`; I have not re-derived it line by line.

| result | value |
|---|---|
| `d = 4`, cell (3,1), all 4480 | **`W ≠ 0` on every one**; `v_λ(W) ∈ {1:2048, 2:1024, 3:1024, 5:256, 6:128}`, max 6 |
| kill mechanism | **face-killed 4480, polygon-killed 0** — the polygon stage never fires |
| `d = 6`, all 1792 | `v_λ(W) ∈ {1:1024, 2:512, 4:256}`, max 4, never 0 |
| digit vector `(D_0..D_3)` determines `v_λ` at `d=6` | yes — 14 groups, 0 non-constant |
| total sum mod 16 as a substitute | **fails** — 8 groups non-constant |
| orbits under ⟨Galois, shift⟩ | **72**, valuation constant on each |
| `u = 32, a = 6` lifts | `W = 0` on **560/560**, both cells |

**A third correction, mine.** The previous note presented the Newton **polygon** as the primary
geometric mechanism, with the face equation as a secondary stage. The sweep says the polygon stage
fires **zero** times out of 4480: a slope-0 segment always exists, and the face residue always
decides immediately. My two-stage picture was right as a dichotomy and wrong about which stage does
the work — the whole content is in the face residues, i.e. in the submask parities of §1–2.

**Preserved caveat, the agent's own.** At `u = 32, a = 6` the non-lift scan was a **2600-draw sample
(0.29%)**, not exhaustive, and the maximum `v_λ = 12` was attained **once**. So `D ≥ 12` with
equality *consistent*, and `D` depending only on `u` rather than `a` is **suggested, not
established**. I am carrying that flag forward verbatim rather than rounding it up.

## 5. Where maximality stands

At `u = 16`, `a = 6`, the `i−k=2` cells decompose by defect as `56 + 1680 + 4480 + 1792 = 8008`:

| defect | count | status |
|---|---|---|
| `d = 0` (lifts) | 56 | in the locus — the answer |
| `d = 2` | 1680 | **excluded at every rung** (Theorem 29) |
| `d = 4` | 4480 | **excluded at `u = 16`** (sweep, exhaustive) |
| `d = 6` | 1792 | **excluded at `u = 16`** (valuation separation, 1792/1792) |

> **Maximality is complete at `u = 16` for the `i−k=2` family: the locus is exactly the lifts, with
> every defect class accounted for by a named mechanism.** Only `d = 2` is closed at *every* rung;
> `d = 4, 6` are closed at this rung only.

## 6. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, and every ledger row are unchanged.

**Proved [P]:** Theorem 34 (submask inversion, both proofs); Theorem 35 (exact `σ_1` filtration) and
Corollaries 35.1–35.2; the ultrametric separation criterion as a *criterion*.

**Measured [M]:** the equivalence and formula verifications at `u = 8, 16, 32`; the 868 and 1275
digit-functional counterexamples; the 10 256-pair refutation of the general-`j` formula; the
1792/1792 separation.

**Retracted, mine:** "digit termination" as named (§0a); the general-`j` valuation formula (§0b);
the primacy of the polygon stage over the face stage (§4).

**Not claimed:**
- that valuation separation holds at rungs beyond `u = 16` — it is the natural conjecture and the
  next thing to test, but it is measured, not proved;
- `d = 4` or `d = 6` at any rung other than `u = 16`;
- `D(u) = (κ−1)(κ−2)`, still a fit, and now with the `u = 32, a = 6` datum explicitly sampled
  rather than exhaustive;
- any statement about the other three residuals in the handoff, which this round does not touch.

**Method note.** The theorem arrived only after the name was wrong twice. "Digit functionals" was a
guess dressed as a mechanism; forcing it to a testable form produced 868 counterexamples in one run,
and the counterexamples pointed at the right family. The invertibility of the submask transform was
then immediate. A hypothesis precise enough to be refuted in a single command is worth more than one
that sounds correct.
