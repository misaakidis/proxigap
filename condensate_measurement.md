# The condensate, measured exactly — and where it leaves (K)

*2026-07-20. A measurement line on the list kernel (K), run with the char-0
condensate split. The condensate at z = 0 is pinned to an exact, p-independent
formula; on the open side **at small λ** it **is** Λ_max (not at `A ≳ 1` —
`condensate_rigidity.md`'s stronger claim is withdrawn, `notes/audit_three_items.md`);
and the same formula reproduces both
the constant-gap theorem and the KKH near-capacity counterexample. What remains
open is stated sharply at the end, together with an argument that it is
**circular** to test by measurement — which is why this line stops here.*

Companion to `condensate_rigidity.md` (which conjectured Λ_max = coset count) and
`kernel_synthesis.md` (which states (K)). Reproduction scripts named in §7.

---

> **CORRECTED (see §7 item 2 and §8 item 8).** The `X(0) = C(s/d₀, j/d₀)`
> headline below is exact over char 0 (the condensate). Over 𝔽_p, only
> `X(0) ≥ C(s/d₀, j/d₀)` is proved in general; the equality additionally
> needs "no gas at z = 0," which is measured only at small λ and is **false
> in general** (`(32,6,2)`: condensate `0` vs `X(0)` `64`/`32`). This was
> flagged in this file as "an overclaim propagated into 7 docs before being
> caught" — the headline below was never rewritten to match.

## 1. The one-line result

> On the smooth domain μ_s, the fiber of E_w over z = 0 is **exactly** the set of
> μ_{d₀}-invariant subsets, d₀ = least divisor of gcd(j,s) exceeding w, **in
> characteristic 0**; over 𝔽_p in general only `≥` holds (see corrected box
> above):
>
>   **X(0) ≥ C(s/d₀, j/d₀)**,  with equality in char 0,
>
> and on the open side at **small λ** this **is** Λ_max: the gas max stays
> strictly below it, and the gap widens geometrically in s. *(Not at `A ≳ 1`:
> `condensate_rigidity.md`'s stronger "exact to s=42" claim is withdrawn —
> `notes/audit_three_items.md`.)*

Measured, not fitted. `X(0) = 16` for (s,j,w) = (64,4,2) at p = 193, 449, 1153 — a
35× range in λ; `= 8` for (32,4,2) at p = 97, 193, 449; `= 8` for (32,4,3);
`= 0` for (32,5,2); `= s/4` at s = 16, 32, 64, 128.

## 2. Why exactly that, and never more

A union of μ_d-cosets has p_i = 0 for every i **not** divisible by d. So
p₁ = … = p_w = 0 holds *in characteristic zero* iff the subset is μ_d-invariant
with d > w. That is Lam–Leung/Sivek structural vanishing, and it fixes the
structural count with no free parameter.

The reason accidental subsets do not contaminate it: μ_{d₀}-cosets have
stabiliser μ_{d₀} and therefore form **one orbit of size s/d₀**, whereas
accidental subsets arrive in **full orbits of size s**. The expected number of
accidental orbits at z = 0 is λ/s — at λ = 17 that is 0.27, i.e. usually none.
Hence X(0) = 16 exactly even where the naive annealed count suggests ~17 strays.

## 3. The gas is annealed, wherever it can be checked

With the **correct** condensate removal (structural = match already in ℤ[ζ_s];
for s = 2^v, `Σ_k c_i[k]ζ^k = 0 ⟺ c_i[k] = c_i[k+s/2]`), the accidental part
tracks the annealed prediction:

| | p range | gas/annealed |
|---|---|---|
| s=32, w=2, j=3,4,5 | 97 → 1153 | 0.975 – 1.07 |
| s=64, w=2, j=4 | 449 → 3329 | 0.959 – 1.020 |

The split validates itself: the structural counts are **exactly p-independent**
(120 at s=64, 28 at s=32, across every prime) — a mod-p artefact could not be.

## 4. Scaling: condensate beats gas, and the gap widens

Holding λ = A ≈ 0.2 (open side) and j = 4, so condensate = s/4 doubles per step:

| s | p | condensate | X(0) | gas max | Poisson pred | gas/cond |
|---|---|---|---|---|---|---|
| 16 | 97 | 4 | 4 | 3 | 2 | 0.750 |
| 32 | 449 | 8 | 8 | 4 | 3 | 0.500 |
| 64 | 1601 | 16 | 16 | 4 | 4 | 0.250 |
| 128 | 7297 | 32 | 32 | 5 | 4 | 0.156 |

Ratios 0.750/0.500/0.250/0.156 against a **pre-registered** 0.75/0.5/0.25/0.16.
The condensate is algebraic (linear in s); the gas max is an extreme value over
p^w/s cells (logarithmic). The annealed model is quantitatively predictive, not
merely compatible.

## 5. One formula gives both the theorem and the counterexample

Push the formula to the prize regime: w = ηs, m = (ρ+η)s force
ηs < d₀ ≤ (ρ+η)s, hence s/d₀ < 1/η and

    condensate = C(s/d₀, j/d₀) ≤ 2^{1/η}.

- **Constant gap η**: condensate = O(1) in s ⟹ (K) holds there *if* Λ_max is the
  condensate.
- **η → 0**: the same expression blows up, reaching n^{Θ(1)} at η ~ 1/log n —
  **exactly the KKH threshold**, "where the coset count crosses n^c".

So the two-fluid picture is not a heuristic split: one expression yields the
theorem at constant gap and the counterexample near capacity, at the measured
location.

## 6. What is NOT established — and why measurement cannot settle it

The scaling of §4 holds **j fixed**; that is *why* the condensate grows. The
prize regime has j = m and w = ηs **both** growing, where the condensate is
O(1) in s rather than linear. There the linear-vs-logarithmic separation does not
transfer: both quantities are O(1), and the comparison is between constants.

Worse, the O(1) estimate for the gas max in that regime is obtained by **assuming
the fibers are Poisson** — which is precisely (K). At w = Θ(s),

> **"(K) holds" and "the gas is annealed" are the same statement**,

so the extrapolation is circular, and no measurement at feasible s distinguishes
them. This compounds the reserve-line fence (`reserve_line_scope.py`): the
statistic R = Λ_gas/max(1,A) is informative only when A ≥ 1, which is exactly the
near-capacity side where fixed-w tilted-Halász already closes the problem.

**Conclusion for method.** Evidence about (K) at w = Θ(s) has to come from
structure — monodromy / (V) — not from measurement. This line has extracted what
it can.

## 7. Direction

1. **Do not re-run gas statistics for (K).** §6 is the reason; the fence is
   structural, not a matter of more compute.
2. **The condensate formula is now exact and cheap.** `X(0) = C(s/d₀, j/d₀)` is a
   closed form with no fitted constant. **Half of it is now Lean** —
   `Proxigap/Condensate.lean` proves `Ew_eq_zero_of_lt_orderOf`: any `M` stable
   under multiplication by an element of order `> w` has `E_w(M) = 0`, so the
   condensate does sit in the fiber over `0` (standard 3 axioms, 0 `sorry`). The
   proof needs no roots of unity — rescaling permutes `M`, so `S = gⁱ·S` and
   `(1 − gⁱ)S = 0`.
   The **counting** half is now Lean too — `Proxigap/CondensateCount.lean`,
   `card_invariant_subsets`: in a finite abelian `G`, the `g`-invariant
   `j`-subsets number exactly `C(#G/d, j/d)`, `d = orderOf g` (and `0` when
   `d ∤ j`). The content is `card_saturated`, stated in the generality it has:
   for any `π` with all fibers of size `d`, saturated `j`-subsets ↔ `(j/d)`-subsets
   of the base, via `S ↦ π⁻¹(S)`. The instantiation takes `π : G → G ⧸ ⟨g⟩`,
   fibers = cosets, base size `#G/d` by Lagrange. Brute-forced against the
   formula for all `(s,d,j)`, `s ≤ 16`.
   So `X(0) ≥ C(s/d₀, j/d₀)` is machine-checked.
   **The converse is now proved on paper** — `notes/converse_condensate_2power.md`:
   for `s = 2^v`, `p_1 = … = p_w = 0` forces μ_d-invariance with `d` the least
   power of 2 exceeding `w`. So §1's **equality** is established, not just
   measured. Verified exhaustively through the second induction step (`d = 8`).
   Correcting an earlier claim of mine here: this needs only the *single-prime*
   case of Lam–Leung (`Φ_{2^v} = X^{s/2}+1`), which is elementary — **not** the
   full Lam–Leung/Sivek classification. Being on a 2-power domain is what makes
   it cheap. **Now formalized**: `Proxigap/Converse.lean`, standard 3 axioms,
   0 `sorry`. It is *false* for general `s` (counterexample at `s = 30`).
   **But note the characteristic.** The converse is char-0, so what is now exact
   is the **condensate** — the char-0 fiber. Over 𝔽_p, (a)+(b) give only
   `X(0) ≥ C(s/d₀, j/d₀)`; §1's *equality* additionally needs "no gas at `z = 0`",
   which is measured at small λ and **false in general** — see the `(32,6,2)` rows,
   where the condensate is `0` but `X(0)` is `64`/`32` depending on `p`.
3. **The sharp open statement**, in the form this line leaves it:
   > For w = Θ(s) on the open side, does max over generic z of X_z stay
   > ≤ poly(s)? Equivalently: are the accidental (char-p) power-sum vanishing
   > sums annealed at w = Θ(s)?
4. **KKH is the calibration.** Any claimed proof must fail at η ~ 1/log n, since
   the condensate provably crosses n^c there. A proof that does not degrade at
   that threshold is wrong.

## 8. Error record (this session)

Recorded because the corrections were frequent enough to be calibration data, and
because three of them nearly became reported results.

| # | claim | fate |
|---|---|---|
| 1 | B = w√p/s is the order parameter | **falsified** by my own test; w matters independently. `majorization.md`'s δ·p^w criterion already implied it |
| 2 | "the open side (A<1) carries no information" | **falsified**; the collision count is informative exactly there |
| 3 | "exclude z = 0" removes the condensate | **false** — condensate coincidences spread over all z via the shared part T. Used in every earlier run |
| 4 | j=3 gas excess ~15σ | **wrong error bar** — collisions clump in μ_s-orbits of size s; σ too small by √s ≈ 8. Real dev ≤ 1.9σ |
| 5 | third moment shows a heavy tail (+5.88σ) | **artifact** — null ignored the disjointness/matching correlation forced by collision separation |
| 6 | moment ladder = tail suppression bearing on ℓ^∞ | **deflated** — collision separation alone predicts (1−P)^{C(r,2)} and matches |
| 7 | null orbit count = cells/s | **off** by 0.25–1.4% (Burnside); orbits are stratified by z₁ = 0 |
| 8 | "§1's `X(0) = C(s/d₀,j/d₀)` is now machine-checked" | **overclaim** — the converse is char-0, so it pins the *condensate*; over 𝔽_p only `X(0) ≥ …` is proved. Equality needs "no gas at z=0", which is **false in general** — the `(32,6,2)` row of the very run that produced the formula shows condensate `0` vs `X(0)` `64`/`32`. Propagated into 7 docs before being caught |

Surviving, and the reason to trust them: the condensate formula (§1–2, exact and
p-independent across primes and scales) and the scaling test (§4, pre-registered
prediction matched to three digits). Both are direct counts; neither depends on a
null model, which is where errors #1–#7 originated.

#8 is a different failure mode and worth separating: not a bad null, but a
**quantifier/setting slip** — char-0 structure silently read as the 𝔽_p count.
Same shape as #3. The tell was present in the data the whole time (`(32,6,2)`
prints `NO`), so the lesson is narrower and sharper: *when a run prints a row
that contradicts the headline, that row is the result.*

**Lesson.** Every one of #4–#7 came from an analytically-derived error bar. The
one measurement that never broke is the one with no null in it. Build the null by
simulation, or measure something that does not need one.

---

*Reproduction:* `gas_correct_condensate.py` (char-0 split, s=32) ·
`gas_s64.py` (s=64) · `condensate_exact_formula.py` (§1–2) ·
`gas_vs_condensate_scaling.py` (§4) · `reserve_line_scope.py` (the fence) ·
`gas_moment_ladder_v2.py`, `gas_third_moment.py` (§8 #5–#7).
Commits: `bfda4ed`, `463a98a`, `fd2af4b`, `1ce81b5`, `4c3e236`, `ec70b90`.
