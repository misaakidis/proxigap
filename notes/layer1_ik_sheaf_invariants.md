# Local invariants of the `(i,k)` sheaf — partial, and the `r = 2` reduction is still not a theorem

*2026-07-20. `notes/layer1_axis_and_sparsity.md` §2 showed the `r = 2` strata are
one-parameter (curve) problems at every `w`, and flagged that this is a
**reduction, not a theorem**, until the monodromy package is recomputed for*

    𝓕^{(i,k)}_j :  t ↦ ∑_{a∈𝔽_p^×} ρ^j(a)·ψ(a^i + t·a^k).

*This note reports what I could establish. **The package is not done.** Rank is
derived and confirmed at `k = 2, 3`; `Swan_∞` is **not determined at all**, and
without it there is no `C₀` for these sheaves, so the `r = 2` reduction stands
exactly where it did.*

---

## 1. Structure

    𝓕^{(i,k)}_j = FT_ψ(M),   M = [k]_*(L_{ρ^j} ⊗ L_{ψ(x^i)}),

with, for `p ∤ ik` and `ρ^j` nontrivial:

| invariant of `M` | value | why |
|---|---|---|
| rank | `k` | `[k] : 𝔾_m → 𝔾_m` is finite flat of degree `k` |
| at `0` | tame, **drop `k`** | `L_{ψ(x^i)}` lisse at `0`; `[k]_*L_{ρ^j} = ⊕_{χ^k = ρ^j} L_χ`, all `χ` nontrivial |
| `Swan_∞` | `i` | pushforward preserves Swan; `k` breaks of `i/k` each |

These are solid. The `(i,k) = (1,2)` case reproduces
`a0_monodromy_family.md:12`'s `N_j = [2]_*(L_{ρ^j} ⊗ L_ψ)`, rank 2, tame at 0,
`Swan_∞ = 1`, breaks ½. ✓

## 2. Rank of `𝓕^{(i,k)}` — derived, and confirmed at `k = 2, 3`

Katz's FT rank formula,

    rank(FT_ψ M) = ∑_{x finite}(drop_x M + Swan_x M) + ∑_{∞-breaks λ > 1}(λ − 1),

calibrated on two cases I can check independently — Kummer `L_χ` (`drop_0 = 1`
→ rank 1 ✓) and `L_{ψ(x²)}` (break 2 → rank 1 ✓) — gives, for `i < k` (so all
breaks `i/k < 1` contribute nothing):

> **`rank 𝓕^{(i,k)} = k`.**

**Test.** `max_t|T|/√p` is a *bad* rank estimator (it approaches the rank far too
slowly). The **moments** of the normalised trace separate ranks cleanly: for
equidistributed `SU(r)`, `E|K|² = 1`, `E|K|⁴ = 2` (any `r ≥ 2`), and

    E|K|⁶ = 5 (r=2) vs 6 (r≥3);   E|K|⁸ = 14 (r=2), 23 (r=3), 24 (r≥4).

| `(i,k)` | `p` | `m₂` | `m₄` | `m₆` | `m₈` | read-off |
|---|---|---|---|---|---|---|
| **(1,2)** | 1009 / 2017 / 4093 | 0.998 / 0.999 / 1.000 | 1.99 / 2.00 / 2.00 | **4.92 / 4.94 / 5.03** | **13.6 / 13.7 / 14.2** | **rank 2 — CALIBRATION, known** ✓ |
| (1,3) | 1009 / 2017 / 4093 | 0.997 / 0.999 / 0.999 | 1.98 / 1.99 / 2.00 | **5.83 / 5.91 / 5.96** | **21.4 / 22.2 / 22.5** | rank 3 ✓ `= k` |
| (1,4) | 1009 / 2017 | 0.996 / 0.998 | 2.05 / 1.98 | 6.47 / 5.73 | 27.6 / 21.1 | ≥3, **inconsistent** |
| (1,5) | 1009 | 0.999 | 2.04 | 6.55 | 28.7 | ≥4 |
| (2,3) | 1009 / 2017 | 0.934 / 0.954 | 1.76 / 1.78 | 4.98 / 4.79 | 17.6 / 15.9 | ≥2, unresolved |
| (3,4) | 1009 | 0.966 | 1.92 | 5.51 | 19.5 | ≥3, unresolved |
| (2,5) | 1009 | 0.999 | 1.98 | 5.85 | 22.3 | ≥3, unresolved |

**Reading, conservatively.** The calibration row lands on `5 / 14` exactly, so the
estimator works. `(1,3)` converges to `6 / 23` in `p`, confirming `rank = k = 3`.
Everything else is **not resolved**: at `k ≥ 4` the 6th and 8th moments need far
more than `p ≈ 10³` samples, and `(1,4)` gives contradictory read-offs at two
primes — which is the estimator failing, not the sheaf changing.

The `m₂ < 1` entries for `i > 1` are **not** evidence of reducibility: the deficit
tracks `1 − 2/√p` (`0.066` vs `0.063` at `p=1009`; `0.046` vs `0.045` at
`p=2017`), i.e. the expected finite-field correction. Irreducibility is
*consistent*, not established.

## 3. What is NOT established — the honest ledger

| needed for the `r = 2` package | status |
|---|---|
| rank | derived `= k` (`i<k`); confirmed `k=2,3`; **open for `k ≥ 4`** |
| tameness / singular locus of `𝓕^{(i,k)}` | **not determined** |
| **`Swan_∞(𝓕^{(i,k)})`, max break `β`** | **not determined at all** |
| geometric irreducibility (A0(1) analogue) | consistent, not proved |
| `G_geom ⊇ SL_r` (A2 analogue) | not attempted |
| no rank-1 twist isomorphism (A0(5) analogue) | not attempted |
| determinant / selection rule (A0(4) analogue) | not attempted |

**`Swan_∞` is the blocking item.** I can compute `Swan_∞(M) = i` solidly, but
transferring it through the Fourier transform requires Laumon's local FT
(`FT(x,∞)` for the finite singularity, `FT(∞,·)` for the breaks `i/k`), and I
could not reconstruct those correctly — my first attempt produced `Swan_∞(𝓕) = 2`
at `(i,k) = (1,2)` where the true value is `1`. Rather than pick whichever
candidate formula reproduces the one known case, I am recording it as **unknown**.

**Consequence.** `notes/layer1_explicit_C0.md`'s `C₀ = 4` came from
`rank = 2, β = ½` via `Swan_∞(𝓣) ≤ β·rank(𝓣)`. For `𝓕^{(i,k)}` we have neither
`β` nor a confirmed rank beyond `k = 3`, so **there is no `C₀` for the `r = 2`
strata**, and the reduction of `layer1_axis_and_sparsity.md` §2 remains a
reduction. Nothing in Layer 1 has moved.

## 4. Method note — the same failure, fourth time

The first version of this measurement guarded with `p % i == 0` instead of
`i % p == 0`. For `i = 1` that is *always true*, so **every `i = 1` row was
silently dropped — including `(1,2)`, the one case with a known answer.** The run
completed, printed a full table, and reported that my rank prediction had failed.
It had not been tested at all.

That is the fourth instance today of a check that was empty rather than negative
(the `w ≥ 4` converse rows; the `s = 24` void rows; the P1 stabiliser census; this).
The rule from `zero_fiber_recursion.md` — *compute what the check would show if
the claim were false, before running it* — should be extended: **a run whose
control row is absent is not a run.** Print the calibration case first and fail
loudly if it is missing.

---

*Reproduction:* `experiments/layer1_ik_invariants.py`.
