# PRIZE ROUND 478 — K1's operative content: the valuation profile of a pair-free set is **Pascal row `w−1`**, and the general kill

**2026-08-24. Proof + validation.** R477 reduced the general depth law to one self-contained object:
the `𝔮`-valuation profile `\{v(ε_r(U))\}` of a pair-free set. This round computes it. The answer is a
row of Pascal's triangle read mod 2 — a slice of the Sierpiński gasket — and it converts directly
into a **general kill theorem** that subsumes both of R474's cases.

Tools: an exact cheap valuation formula, and exhaustive measurement
(36,624 pair-free sets; 58 strata).

---

## 0. An exact valuation formula `[P]`

`1, u, u², …, u^{h−1}` (`u = x−1`) is a `ℤ`-basis of `ℤ[x]/(x^h+1)`, and for `0 ≤ i < h` the values
`i + h·v_2(c_i)` are **pairwise distinct**. Hence the minimum is attained uniquely and

> ### `v_𝔮(y) = \min_{c_i ≠ 0}\big(i + h·v_2(c_i)\big)`,  `y = Σ_{i<h} c_i u^i`,  `c_i = Σ_k y_k\binom ki`.

Exact, `O(h²)`, no norms or determinants. (Sanity: `v(2) = h`, `v(ζ^a−1) = 2^{v_2(a)}`.)

## 1. The profile law `[P + M]`

Let `U` be pair-free, `w := |U|` **even**, `δ_i := u_i − 1`, `D := Σδ_i = e_1(δ)`. Then
`E_U(z) = ∏(1+u_iz) = (1+z)^w·Σ_k e_k(δ)\big(\tfrac{z}{1+z}\big)^k`, so exactly

> `ε_r(U) = Σ_k \binom{w−k}{r−k} e_k(δ)`,  and **to first order in `δ`**, `ε_r ≡ \binom wr + D·\binom{w−1}{r−1}`.

For `r` odd and `w` even, `\binom wr` is **always even** (Kummer: an odd number is never a submask of
an even one), so `v(\binom wr) ≥ h`. The `k ≥ 2` terms have valuation `≥ 2\min_iv(δ_i)`. Hence the
`k = 1` term governs, and:

> ### **Profile law.** For odd `r`: `v(ε_r(U)) = v(ε_1(U))` **iff** `\binom{w−1}{r−1}` is **odd**; otherwise `v(ε_r(U)) > v(ε_1(U))`.

*The leading-order valuation profile of a pair-free set is Pascal's row `w−1`* — and its tie pattern
is that row read mod 2, i.e. **a slice of the Sierpiński gasket** (the same gasket that is the
census's first digit, R476 §3 / the RD note §2).

`[M]` **exhaustive, 0 violations**, at `(n,w) = (16,2),(16,4),(16,6),(16,8),(32,2),(32,4),(32,6),(32,8)`
— 36,624 sets in total, including the law's non-obvious prediction that at `w = 8` **every** odd
index ties (because `w−1 = 7 = 111₂`).

Tie sets: `w=2 → R=\{0\}`; `w=4 → \{0,1\}`; `w=6 → \{0,2\}`; `w=8 → \{0,1,2,3\}`; `w=10 → \{0,4\}`;
`w=12 → \{0,1,4,5\}`, writing `R := \{i : \binom{w−1}{2i}\ \text{odd}\}` for the tying set of the
condition's terms.

*Proof status:* the argument above is complete whenever `v(e_k(δ)) > v(D)` for `k ≥ 2`, which holds
automatically when the minimal `δ`-shell has odd cardinality (then `v(D) = \min_iv(δ_i)` and
`v(e_k) ≥ 2v(D)`). Under leading-order cancellation it is not proved here, but no violation occurs in
any of the 36,624 tested sets.

## 2. The general kill `[P, modulo §1]`

R477's condition is `Σ_{i=0}^{L} ±(−1)^iε_{2i+1}(U)·e_{j_1−i}(T_1) = 0`, `L = w/2 − 1`,
`j_1 = (j−1)/2`, `p_1 = (m−w)/2`. A vanishing sum attains its minimum valuation **at least twice**.
By §1 the `ε`-valuations are minimal exactly on `R`; by the digital theorem
`v(e_s(T_1)) = 0 ⟺ \binom{p_1}{s}` odd. So a term has valuation `v(ε_1)` exactly when `i ∈ R` **and**
`\binom{p_1}{j_1−i}` is odd; every other term is strictly larger (either `v(ε) > v(ε_1)` by §1, or
`v(e) ≥ 1`). Hence:

> ### **General kill.** If **exactly one** `i ∈ R` has `\binom{p_1}{\,j_1−i\,}` odd, then `ℱ_j^{(t)} = ∅`.

**It subsumes both earlier cases.** `w = 2`: `R = \{0\}`, so the criterion reads "`\binom{p_1}{j_1}`
odd ⟹ empty" — R474's `t = 1` kill. `w = 4`: `R = \{0,1\}`, so "exactly one of
`\binom{p_1}{j_1}, \binom{p_1}{j_1−1}` odd ⟹ empty" — R474's `t = 2` kill, verbatim.

`[M]` **58 strata checked** (`n = 16`: 9; `n = 32`: 49), against the exhaustive counts:

> **false positives: 0.** Emptiness correctly predicted in **32 of the 46** empty strata.

## 3. What this does, and what it does not

**Does.** It removes the case-by-case structure: one criterion, every symmetry type, every pencil,
every length, derived from two Lucas evaluations (`\binom{w−1}{2i}` and `\binom{p_1}{j_1−i}`) with no
arithmetic hypothesis and no genericity. It is the first statement in this program that covers all
`t` at once.

**Does not.** It is **sufficient, not necessary** — it misses 14 of the 46 empty strata (e.g.
`n=32, j=3, t=3`, where *no* `i ∈ R` has an odd binomial, so the criterion is silent and the
emptiness comes from a deeper digit). So it does not yet prove the depth law, which needs the
converse direction.

**And it weakens exactly where the mass is.** `|R|` = the number of odd entries in Pascal row `w−1`
restricted to even positions; when `w` is a power of two, `w−1` is all-ones and `R` is *everything*,
so "exactly one odd" almost never fires. The criterion is sharpest at small `w` and blunt at
`w = 2^k` — and the census's mass sits at middling `t`. This is the honest limit of the first-digit
argument, and it points where R476 already pointed: **to the second digit of the ε-profile.**

## 4. Owed

1. The converse direction (a lower bound on what survives), which is what upgrades §2 into the depth
   law.
2. The **second-order profile**: §1 is first order in `δ`. The next term is
   `\binom{w−2}{r−2}e_2(δ)`, so the second-order tie pattern is Pascal row `w−2` — the criterion
   should refine level by level exactly as the cascade does.
3. Remove §1's non-degeneracy hypothesis (leading-order cancellation in `D`).

## Fences

§0 is proved. §1 is proved under a stated non-degeneracy hypothesis and verified exhaustively
without it (36,624 sets, 0 violations). §2 follows from §1 by the ultrametric principle and is
validated with **0 false positives** on 58 exhaustively-counted strata; it is a *sufficient*
condition for emptiness only. The general depth law is **not** proved. **The prize is not proved.**
