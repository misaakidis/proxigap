# Local invariants of the `(i,k)` sheaf — partial, and the `r = 2` reduction is still not a theorem

*2026-07-20. `notes/layer1_axis_and_sparsity.md` §2 showed the `r = 2` strata are
one-parameter (curve) problems at every `w`, and flagged that this is a
**reduction, not a theorem**, until the monodromy package is recomputed for*

    𝓕^{(i,k)}_j :  t ↦ ∑_{a∈𝔽_p^×} ρ^j(a)·ψ(a^i + t·a^k).

*The local invariants are now **derived** — rank `k`, tame at `∞`, `Swan_0 = i`,
max break `i/(k−i)` — from Katz, *Travaux de Laumon* (§2b), which also **corrected
an error** in `layer1_explicit_C0.md`. But the package is **still not done**: the
resulting `C₀ = k²` is **harmless** — the assembler's `16^κ(2κ)!` absorbs `k^{2κ}`
throughout the regime where (V) has content — but `H²_c = 0` needs the
irreducibility / `G_geom` / distinctness / determinant inputs, none of which is
established. The `r = 2` reduction remains a reduction, on that account alone.*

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

**Reading — REVISED after §2b.** Rank is now a *theorem* (Thm 2(3): `rank = k`),
so these moments are **not** measuring the rank. They measure the **monodromy**:
the `SU(r)` values apply only if `G_geom` is the full `SL_r`. Re-read that way:

- `(1,2)`: `m₆ → 5`, `m₄ → 2` — consistent with rank 2 and `G_geom = SL₂`. ✓ (known)
- `(1,3)`: `m₆ → 5.96`, `m₈ → 22.5` — consistent with rank 3 and `G_geom = SL₃`. ✓
- ~~**`(2,3)`: rank is 3, but `m₆ = 4.98 / 4.79` — the `SU(2)` value, *below* the
  `SU(3)` value 6, and *decreasing* in `p`.** This is not a rank read-off; it is
  evidence that **`G_geom ⊊ SL₃` for `(i,k) = (2,3)`** — i.e. the A2-analogue
  (big monodromy) may genuinely FAIL off `i = 1`.~~
  > **REFUTED 2026-07-20** — `notes/layer1_ik_moments_recheck.md`. Two errors.
  > (i) Only two primes: from `p = 4093` the raw `m₆` is `5.90, 6.50, 6.07`, not
  > `≈ 5`, and not decreasing. (ii) Unnormalised: this row has `m₂ = 0.934`
  > against `(1,3)`'s `0.997`, and `m₂ → 1`, so the deficit is finite-`p`. The
  > rank-*independent* check `m₄/m₂² = 2` fails raw (`1.76`) and passes
  > normalised (`2.02`), which is what says to read ratios. Scale-invariant
  > `m₆/m₂³` at `p = 4093, 8089, 12277` is `6.50, 6.09, 5.75`, every CI
  > **excluding 5**. `(2,3)` is *consistent* with big monodromy, not against it.
  > (This does not prove `G_geom = SL₃`; it removes the evidence against.)
- `(1,4)`, `(1,5)`, `(3,4)`, `(2,5)`: unresolved at these sample sizes;
  `(1,4)` gives contradictory values at two primes.

The `m₂ < 1` entries for `i > 1` are **not** evidence of reducibility: the deficit

The `m₂ < 1` entries for `i > 1` are **not** evidence of reducibility: the deficit
tracks `2/√p` (`0.066` vs `0.063` at `p=1009`; `0.046` vs `0.045` at `p=2017`),
i.e. the expected finite-field correction. Irreducibility is *consistent*, not
established.

## 2b. `Swan_∞` and `Swan_0` — NOW DERIVED (Katz, *Travaux de Laumon*)

The blocker is resolved, from the source rather than from memory. Sém. Bourbaki
691 gives, for `𝓕 = FT_ψ(M)` with `M` = our `[k]_*(L_{ρ^j} ⊗ L_{ψ(x^i)})`,
`i < k` (so all `∞`-breaks of `M` are `i/k < 1`):

- **Thm 3 (stationary phase):**
  `NFT_ψ(M)(∞) = FTloc(0,∞)(M(0)) ⊕ FTloc(∞,∞)(M(∞))`.
- **Cor. 7:** `FTloc(∞,∞)(N) = 0` iff `N` has all breaks `≤ 1`. Our `M(∞)` has
  breaks `i/k < 1`, so this term **vanishes**.
- **Prop. 6(1),(2) + Thm 13:** `FTloc(0,∞)(M(0))` has rank `Sw_0(M) + dim M = k`
  and all breaks `< 1`; `M(0)` tame (break `0`) maps to break `0`.

> **`𝓕^{(i,k)}` is TAME at `∞`: `Swan_∞ = 0`.**

The wildness moves to `0`. **Thm 13**'s slope rule — `FTloc(0,∞)` sends break
`a/b` with multiplicity `b` to break `a/(a+b)` with multiplicity `a+b`, with
quasi-inverse `FTloc(∞,0)` — inverted on `M(∞)` (break `i/k`, multiplicity `k`,
so `a = i`, `b = k−i`) gives break `i/(k−i)` with multiplicity `k−i`:

> **`Swan_0(𝓕^{(i,k)}) = i`, max break `i/(k−i)`, wild part of rank `k−i`.**

At `(i,k) = (1,2)`: `Swan_∞ = 0`, `Swan_0 = 1`, max break `1`. Cross-check:
`−χ_c(𝔾_m, 𝓕_j) = Swan_0 + Swan_∞ = 1`, so `dim H¹_c = 1`; and directly
`∑_{t≠0}T_j(t) = −g(ρ^j) ≠ 0`. ✓

**This corrected an error in `notes/layer1_explicit_C0.md`**, which had used
"tame at 0, `Swan_∞ = 1`, breaks ½" for `𝓕_j`. Those are `N_j`'s invariants —
the parenthetical in `a0_monodromy_family.md:12` attaches to `N_j`, and I read it
as attaching to `𝓕_j`. The true structure is the mirror image. `C₀ = 4` survives
(bound `4^κ`, not `4^κ/2`); the note is corrected in place.

### `C₀` for the `r = 2` strata — `k²`, and it is **absorbed by the budget**

Repeating the Euler–Poincaré count with the corrected data, for
`𝓣 = ⊗^{2κ}` of `𝓕^{(i,k)}`/duals: `rank(𝓣) = k^{2κ}`, `Swan_∞(𝓣) = 0`, and
breaks at `0` are `≤ i/(k−i)`, so

    dim H¹_c ≤ Swan_0(𝓣) ≤ (i/(k−i))·k^{2κ},   i.e.   C(κ) ≤ (i/(k−i))·k^{2κ}.

> **`C₀ = k²`.**

At `(i,k) = (1,2)` this is `C₀ = 4` with prefactor `1`, reproducing the `w = 2`
value. ✓

> **RETRACTED 2026-07-20, same day.** This subsection originally concluded that
> `C₀ = k²` is *"a genuine obstruction to the `w > 2` programme that was not
> visible before."* **That is wrong**, and the error was comparing `C₀ = k²`
> against the number `16` instead of comparing `k^{2κ}` against the assembler's
> actual denominator `16^κ(2κ)!`.

`k` is indeed unbounded — on an `r = 2` stratum of support `{i,k}`, `k ≤ w`, and
`w = Θ(n)` in the prize band. But that does not matter, for a reason already in
the corpus:

**Newton triviality** (`fold_moment_recursion.md` §11.1, a theorem): if `w ≥ κ`
and `p > κ` then `R_κ = D(κ,n)` exactly, since `p_1..p_κ` determine `e_1..e_κ` by
Newton, hence the multiset. **So all of (V)'s content lives strictly at `κ > w`.**

On an `r = 2` stratum, `k ≤ w < κ`. And by Stirling,

    k^{2κ} ≤ 16^κ (2κ)!   ⟺   k ≲ 8κ/e ≈ 2.94 κ,

so `k < κ` clears it with a factor `≈ 2.94^{2κ}` to spare (checked numerically for
`κ = 3 … 80`: log-slack `10.7 … 178.2`). **The Halász assembler's own factorial
denominators absorb `C₀ = k²` throughout the regime where (V) has content.**

So `C₀ = k²` is *not* an obstruction. What remains blocking for `(i,k) ≠ (1,2)`
is the `H²_c = 0` package. ~~and there the `(2,3)` monodromy signal (§2) is the
real worry~~ — **corrected 2026-07-20**: that signal is refuted
(`layer1_ik_moments_recheck.md`), so the package is blocking because its four
inputs are *unproved*, not because there is evidence against any of them.

## 3. What is NOT established — the honest ledger

| needed for the `r = 2` package | status |
|---|---|
| rank | derived `= k` (`i<k`); confirmed `k=2,3`; ~~**open for `k ≥ 4`**~~ **`k=4` confirmed** 2026-07-20 (`layer1_rank_k4_settled.md`: rank 3 excluded at `p = 65537, 250013, 700001`); `k ≥ 5` **not confirmable by moments** — the rank-`N`-vs-`N+1` gap collapses `20%→4.35%→0.84%→0.14%` |
| tameness / singular locus of `𝓕^{(i,k)}` | **not determined** |
| `Swan_∞`, `Swan_0`, max break | **derived** §2b (Laumon/Katz): `Swan_∞ = 0`, `Swan_0 = i`, break `i/(k−i)` |
| geometric irreducibility (A0(1) analogue) | consistent, not proved |
| `G_geom ⊇ SL_r` (A2 analogue) | not proved — ~~`(2,3)`'s `m₆ ≈ 5` is *evidence against* it~~ **refuted** (`layer1_ik_moments_recheck.md` §5, §8); at `p ≥ 16193` `(2,3)`'s raw moments are `SU(3)` to three digits |
| no rank-1 twist isomorphism (A0(5) analogue) | not attempted |
| determinant / selection rule (A0(4) analogue) | not attempted |

**Resolved in §2b** by reading Katz's *Travaux de Laumon* rather than
reconstructing the local FT from memory — my from-memory attempts gave
`Swan_∞(𝓕) = 2` and then `0`-at-`∞`-with-wild-`0`, and only the source settled
it. The lesson is narrow and worth keeping: *local Fourier transform slope rules
are not reconstructible from one calibration point; cite them.*

**What remains blocking.** `C₀ = k²` is derived and, per §2b's retraction,
**harmless** — the assembler's `16^κ(2κ)!` absorbs it wherever (V) has content
(`κ > w ≥ k`). The blocker is now solely the `H²_c = 0` package —
irreducibility / `G_geom ⊇ SL_r` / distinctness / determinant — none established
for `(i,k) ≠ (1,2)`. ~~with `(2,3)`'s `m₆ ≈ 5` pointing *against* big
monodromy.~~ **Corrected 2026-07-20**: with more primes and normalised moments
that signal is gone (`layer1_ik_moments_recheck.md`), so nothing currently points
against big monodromy off `i = 1` — the four inputs are simply unproved.
So the reduction of `layer1_axis_and_sparsity.md` §2 remains a reduction, but for
a different reason than I gave this morning.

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
