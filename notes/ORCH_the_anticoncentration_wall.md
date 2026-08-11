# THE ANTI-CONCENTRATION WALL: the equidistribution crux, descended to its most elementary explicit form,
# and MEASURED. **The accident count is an anti-concentration probability, exactly:**
# `N(p, ω) = 3^{u/2} · Pr_{v ∈ {0,±1}^{u/2}}[ Σ_j v_j ω^j ≡ 0 mod p ]`, `ω` a primitive `u`-th root in
# `𝔽_p`. Fourier-exactly, with `φ(s) := (1 + 2cos(2πs/p))/3`:
# `N(p, ω) = (3^{u/2}/p) · [ 1 + Σ_{t=1}^{p−1} ∏_{j=0}^{u/2−1} φ(t ω^j) ]`. **The bracket is the
# worst-case ratio `R(p) := N·p/3^{u/2}`; the whole wall is: bound `R(p)`. The trivial Cauchy–Schwarz /
# additive-energy bound gives `R(p) ≤ √p` (this IS the banked `X_p ≤ √Q_p` per-prime handle). The TRUTH,
# measured, is `R(p) = O(1)`: max `R = 2.15` over EVERY order-16 subgroup and every prime `< 4000`, and it
# does NOT grow with `p` (trivial bound there permits `√p ≈ 30`). The `√p` gap between provable and true is
# exactly the `56.4`-bit wall — and it is now seen to be a demand for SQUARE-ROOT CANCELLATION in an
# explicit character sum over the multiplicative-subgroup orbit `{tω^j}`, i.e. a Weil/Deligne-shaped
# statement (hence "Katz-level"), NOT a mysterious equidistribution.**
#
# **Two clean by-products.** (i) **Vanishing-sums identity:** `{±ω^j : 0 ≤ j < u/2} = μ_u` exactly (since
# `ω^{u/2} = −1`), so an accident is an *antipode-free* subset of `μ_u` summing to `0 mod 𝔭`; over char 0
# the only vanishing sums of 2-power roots of unity are antipodal pairs (Mann/Conway–Jones, prime 2), which
# antipode-freeness forbids — recovering "structured = lifts" in one line, and identifying accidents as the
# PURE mod-`p` defect. (ii) **Owned self-correction:** I predicted the adversary was a *concentrated* orbit
# (`ω` a small integer). MEASURED FALSE and backwards — `p = 257, ω = 2` (orbit `1,2,…,128`) gives `N = 0`,
# because the signed sum's range stays `< p`, so it can only vanish trivially, which is forbidden.
# Concentration SHRINKS the range and KILLS accidents; the count is governed by field SIZE, `≈ 3^{u/2}/p`,
# robustly across `ω`.
#
# **Well-posedness of reading A, confirmed by the measurement.** If `R(p) = O(1)` (measured), then
# `N ≤ C·3^{u/2}/p ≤ ε*·p = ` budget for every admissible field with `p ≳ 3^{u/4}/√ε*` — which every
# admissible prize field satisfies. So reading A is NOT refuted; the challenge is well-posed; the gap is a
# PROOF gap (`√p` vs `O(1)`), not a truth gap. **BIT-GAIN 0.0000 — no proof of the `O(1)` — but the crux is
# now an explicit, elementary, measured square-root-cancellation problem instead of an abstract
# equidistribution.**

*Round output. **[P]** identity/analytic, **[M]** measured (`experiments/wall_anticoncentration.py`,
`experiments/wall_worstcase.py`, exact, `u = 16`). This descends `ORCH_the_first_moment_bypass.md` /
`ORCH_the_surface_tension.md` / `ORCH_the_mean_not_the_max.md` to the single explicit sum whose bound is
the prize's remaining obligation (reading A).*

---

## 1. The reduction to anti-concentration **[P]**

The accident channel at a shell rung `u` over the given field `𝔽_p` (`u ∣ p−1`, `ω ∈ 𝔽_p^*` of order `u`):
an accident vector is `v ∈ {0,±1}^{u/2}` with `V(ζ) ≡ 0 mod 𝔭`, `V(z) = Σ_j v_j z^j`. Reducing `ζ ↦ ω`,
this is `Σ_j v_j ω^j ≡ 0 mod p`. Hence the count is literally an anti-concentration probability:

> **`N(p, ω) = 3^{u/2} · Pr_{v}[ Σ_{j=0}^{u/2−1} v_j ω^j ≡ 0 mod p ]`,  `v_j` iid uniform on `{0, ±1}`.**

The uniform baseline is `Pr = 1/p` (mass `3^{u/2}/p`, the "annealed" / mean count). The wall is how far the
worst `(p, ω)` pushes the mass above `1/p`.

## 2. The Fourier-exact form, and the canonical wall **[P]**

With the single-coordinate character `φ(s) := E_v[e_p(s v)] = (1 + 2\cos(2πs/p))/3 ∈ [−1/3, 1]`:

> **`N(p, ω) = \dfrac{3^{u/2}}{p} \Big[\, 1 + \displaystyle\sum_{t=1}^{p−1} \prod_{j=0}^{u/2−1} φ(t ω^j) \,\Big]`.**

Define the **worst-case ratio** `R(p, ω) := N·p / 3^{u/2} = 1 + Σ_{t≠0} ∏_j φ(tω^j)`. The entire remaining
obligation (reading A) is: **bound `R(p, ω)` uniformly over admissible `(p, ω)`.**

- **Trivial bound (Cauchy–Schwarz / Parseval):** `Σ_{t≠0} ∏_j |φ(tω^j)| ≤ √p·(…) ⟹ R ≤ √p`. This is
  *exactly* the banked per-prime handle `X_p ≤ √Q_p = 3^{u/2}/√p` (`ORCH_the_mean_not_the_max.md` §1,
  physics-session `ORCH_the_energy_floor.md`): `R ≤ √p` ⟺ `N ≤ 3^{u/2}/√p`. Floors `56.4` bits above the
  prize at the flagship.
- **Truth (measured, §4):** `R = O(1)`.

The product `∏_j φ(tω^j)` is large only when the orbit `{tω^j mod p}` sits near `0` (circularly) for most
`j` — i.e. when the multiplicative-subgroup coset `t·μ_u` is additively concentrated. Bounding
`Σ_{t≠0}∏_j φ` by `O(1)` is **square-root cancellation for a character sum over the subgroup orbit** — the
canonical Weil/Deligne shape, which is why the worst-case (`∀p`) statement is Katz-level. But it is now an
*explicit, named* sum, not an abstract equidistribution.

## 3. The vanishing-sums identity **[P]**

Since `ω^{u/2} = −1`, `{±ω^j : 0 ≤ j < u/2} = {ω^0, …, ω^{u−1}} = μ_u` exactly. So an accident is an
**antipode-free subset `T ⊆ μ_u` with `Σ_{x∈T} x ≡ 0 mod 𝔭`.** Over char 0, every vanishing sum of
`2`-power roots of unity is a `ℤ`-combination of antipodal pairs `x + (−x)` (Mann / Conway–Jones; the only
prime dividing `u = 2^κ` is `2`). Antipode-freeness forbids all of them, so the only char-0 vanishing is the
empty one: **structured = antipodal lifts, recovered in one line, and accidents are exactly the mod-`p`-only
defect.** (This is the elementary root of Thm 34's antipodal-closure and of the "no char-0 accidents" fact.)

## 4. Measurement — the truth is `O(1)`, and my adversary guess was backwards **[M]**

`experiments/wall_worstcase.py`, `u = 16` (`3^8 = 6561` ternary vectors), exact, all primes `p ≡ 1 mod 16`
below `4000`, maximised over every generator of `μ_{16}`:

| `p` | `N_max` | `R = N·p/3^8` | `√p` (trivial cap) |
|---|---|---|---|
| 881 | 16 | **2.15** | 29.7 |
| 353 | 32 | 1.72 | 18.8 |
| 577 | 16 | 1.41 | 24.0 |
| 113 | 64 | 1.10 | 10.6 |
| 17 | 384 | 0.99 | 4.1 |

- **Max ratio `2.15`**, and it does **not grow with `p`** (mean `R` for `p > 2000` collapses toward the
  `3^8/p < 1` floor; the trivial bound there is `√p ≈ 60`). Worst-case `R = O(1)`; the provable bound is
  `O(√p)`; the gap is the whole wall.
- **Adversary correction [M].** Predicted spike from a *concentrated* orbit (`ω` small integer): FALSE and
  backwards. `p = 257, ω = 2`, orbit `{1,2,4,…,128}` — `N = 0`, because `|Σ v_j 2^j| < 2^8 < 257 = p`, so
  the sum can only vanish as an integer, which antipode-freeness forbids. Concentration shrinks the range
  below `p` and **kills** accidents. The count is set by field size, `≈ 3^{u/2}/p`, robustly across `ω`.

## 5. What this buys, and the honest gap

- **Reading A is well-posed / not refuted [M-supported].** `R = O(1)` ⟹ `N ≤ C·3^{u/2}/p ≤ ε*p` for every
  admissible field with `p ≳ 3^{u/4}/√ε*` (at `u = 256`: `p ≳ 2^{115}`, and admissible prize fields have
  `p ≥ 2^{128}`). The bound at `δ*` holds for all admissible fields **provided** the `O(1)` ratio is proved.
  The wall is a proof gap, not a truth gap.
- **The tool is triaged [P/analysis].** `N` is the *ternary additive energy* of the small multiplicative
  subgroup `μ_u`. Sum-product (Bourgain–Glibichuk–Konyagin) gives the mean for `|H| = μ_u > p^ε` with a
  power saving `δ(ε)`; but at `u = 256`, `p ~ 2^{252}`, `|H| = 2^8 = p^{0.03}` sits where `δ → 0` and the
  uniform bound degrades to trivial — pinpointing *why* `∀p` is hard, and confirming Katz-level. The
  flagship `u = 2^{20}` sits at `|H| = p^{0.08}`, less deep in the hard regime — a lever worth noting:
  **taking the accident analysis at the largest available rung `u` moves the subgroup out of the degenerate
  sum-product corner.**

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves; the `O(1)` ratio is measured, not proved.

**New [P]/[M]:** the exact anti-concentration reduction `N = 3^{u/2}Pr[Σv_jω^j≡0]` and its Fourier form; the
canonical wall `R(p,ω) = 1 + Σ_{t≠0}∏_jφ(tω^j)`, with the identification that the trivial `R ≤ √p` IS the
banked per-prime handle; the vanishing-sums identity `{±ω^j} = μ_u` and the one-line recovery of
structured = lifts; the MEASURED worst-case `R = 2.15 = O(1)`, not growing with `p`; the owned correction
that orbit concentration kills rather than creates accidents.

**Not claimed:** any proof that `R = O(1)` (the square-root cancellation) — this is the crux and remains
open; that `u = 16` worst-case `2.15` is the absolute constant (it is a small-rung measurement, indicative
not final); that the larger-`u` sum-product lever suffices (it relocates the subgroup, it does not by itself
prove the bound). Reading A's resolution still reduces to this one explicit character-sum bound — but the
sum is now written down.

**Next, concretely:** (i) measure `R` at `u = 32, 64` to see whether the worst-case constant is stable or
creeps — a creeping constant would be the first sign of a genuine adversary; (ii) attempt the square-root
cancellation directly on `Σ_t ∏_j φ(tω^j)` via the subgroup structure of `{ω^j}` (Weil for the completed
sum, or Bourgain sum-product at the flagship rung where `|H| = p^{0.08}`); (iii) check whether the
`u = 16` worst primes (`881, 353, 577`) share an arithmetic feature (e.g. small `ord_p(2)` beyond the
`μ_u` structure) that a proof must exclude or absorb.
