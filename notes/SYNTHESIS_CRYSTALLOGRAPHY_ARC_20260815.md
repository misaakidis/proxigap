# SYNTHESIS — the crystallography arc, Rounds 30–44
**What it produced, what it closed, what it got wrong, and where the prize stands.** Written to hand
this arc over. Read this, then `LANDING.md` (the published picture), then the round notes.

> **The prize is not proved.** The arc's net effect: **eleven theorems**, of which one settles a
> statement the corpus carried as open; **the attack half of the prize evaluated exactly** at the
> deployed parameters; **five technique classes closed** with numbers rather than descriptions; and
> the sporadic sector — the programme's central object of suspicion — **exhausted**.

---

## 1. The theorem ledger

Everything proved in this arc, with the verification each carries.

| id | statement | round | verification |
|---|---|---|---|
| **R-D** | ray criterion: the row with `v₂(r)=ℓ` vanishes in `Z[ζ_n]` iff the `ℓ`-fold is antipodally symmetric | R31 §2 | proof |
| **R-G** | rotation stabiliser of order `> w` ⟹ crystal | R31 §3 | proof; measured stabiliser 1 on every sporadic |
| **R-F** | band ideal is zero, or the sporadic sector is a **finite line spectrum in `p`** with `P(n,w,a) ≤ (4a)^{φ(n)/2}` | R31 §5 | proof; **exact at 2 cells including the gaps** |
| **R-S** | tower of shape-restricted SVPs: `p^{d_ℓ} ∣ N_{K_ℓ}(G^{(ℓ)})`, so `p ≤ ‖g^{(ℓ)}‖^{φ(n)/(2^ℓ d_ℓ)}` | R31 §7c | proof; **85/85 classes, 0 violations** |
| **R-E** | level energies `E_ℓ = (n/2^{ℓ+1})‖g^{(ℓ)}‖²`; ledger `Σ_ℓ ‖g^{(ℓ)}‖²/2^{ℓ+1} = 2a` | R31 §7d | proof; identity to `2·10^{−14}`, ledger **exactly 0** |
| **R-A** | Neumann: `x_u = σ_u(x_1)` for odd `u`, so `d_ℓ ∈ {0, D_ℓ}` | R31 §8b | proof; **1760/1760** |
| **R-X** | space groups: every pair is a pullback from a unique level `L`; crystal iff `2^L > w` | R32 §2 | proof; **2700/2700** |
| **R-P** | superspace: `π : Z_N → Z_n` maps cosets to cosets, so no higher crystal projects to a sporadic | R34 §1.2 | proof (one line) |
| **R-Y** | antisymmetry selection rule: one layer line; `B = A + t₀`; bispectrum ≡ 0 | R39 §2, R40 §2.2 | proof; exact on every antisymmetric specimen |
| **R-C** | **confinement in char 0**: neutral sets are exactly the `2^{n/d₀}−1` coset unions; `min|S| = d₀` | R42 §1 | proof; **22/22 exhaustive**, and **96/96 mod `p`** at `n = 16, 32` |
| — | the **attack half** of the prize, evaluated at `n = 2^20`, `b = 255` | R41 §1 | exact arithmetic, all four rates |

**R-C is the one that settles something open.** It is the corpus's `harith_conf` — its *"smallest
nontrivial rigidity statement"* — proved in three lines by composing R-D with nonnegativity, and it
also proves in char 0 what `CENSUS.GAS.VERDICT` measured at 12 cells (the zero-syndrome bucket holds
precisely the pure blocks). Its mod-`p` form is now measured `96/96` across `n = 16, 32` and nine
primes, never below `d₀`, and remains unproved.

## 2. Where the prize stands

The challenge is two-sided ([ABF26] §1.1): specify `δ*` **and** prove `ε_mca > ε*` for every
`δ > δ*`.

| half | status |
|---|---|
| **attack** — `ε_mca(δ) > 2^{−128}` for all `δ > δ*` | **evaluated exactly**, R41 §1: `log₂B(t*+1) = 214.1, 205.1, 138.2, 172.8` at the four rates, all above the required `127`; monotonicity of `B` in `t` closes the quantifier |
| **safety** — `ε_mca(δ*) ≤ 2^{−128}` | **open**, and gated on an upper bound for `\|Λ(𝒞,δ)\|` on smooth domains beyond Johnson — `[BCHKS25]` Thm 1.9's named prerequisite |

So `δ* = t*/n` is established as an **upper bound** on the true answer; equality needs the safety
half. And R36 §3 found the candidate sits exactly where the literature expects: `t*/n = 0.49608`
against `LANDING` §4's Elias radius `0.4961` at rate 1/2, four decimals.

## 3. Five closures, each with a number

The arc's discipline was to kill routes with computed factors rather than adjectives.

| route | why it dies | factor |
|---|---|---|
| **symmetry-based entropy reduction** (Voigt's constant counting) | `|G| = 2nφ(n) = 2^{40}`, so quotienting removes ≤ 40 bits | **2200×** short (R32 §3) |
| **packing / kissing** (Barlow's extremal principle) | a forced orbit buys `log₂(n/w) = 8` bits | **11002×** short (R33 §1.1) |
| **sharpening the archimedean bound** | AM–GM is **saturated** by real specimens, `min S = 1.028` | irreducible (R33 §1.2) |
| **direct methods** (positivity + atomicity) | cannot forbid the flat fringes that atomic configurations achieve; and the triplet data is empty | closed on magnitudes and phases (R33 §1.3, R38 §2) |
| **cut-and-project / superspace** | every char-0 band-vanishing AP-pair is a block, `0` exceptions in 17 cells; and `π` maps cosets to cosets | closed both directions (R34 §1) |

The unifying reason: **every gain derived from a group order or an orbit size is `O(log n)`, while the
deficit is `Θ(n)`.**

## 4. The sporadic sector, exhausted

Six probes, then a stratification that changed the reading, then a seventh with an external answer
key.

- **Six probes null on the majority**: fold alignment, homometry, level energy, `τ`, `σ²(R)`,
  bispectrum. R38 §3 explains all six at once by **maximum entropy** — the band carries `w·log₂p`
  bits and nothing else, so any statistic not determined by those bits must null. R44 §1 gives the
  crystallographic version: **the band is a missing resolution shell, and a hole in the data carries
  no information about the structure.**
- **Stratification found what pooling hid** (R39): the sector is exactly three Shubnikov strata. The
  generic `(1,1)` majority (`96.7–99.5%`) is white noise — its spectral weight per level matches the
  *reflection count* per level (`0.519, 0.274, 0.140, 0.067` against `1/2, 1/4, 1/8, 1/16`). The two
  minorities are structured and **both are consequences of theorems already proved** — `(1,2)` of
  R-Y, `(2,2)` of R-X.
- **An external check confirms it** (R44 §3): `⟨|E²−1|⟩` with reference values derived here
  (`acentric 0.7335`, `centric 0.9688`) orders every class — `0.71, 0.67, 1.09, 1.14, 1.52` — and
  reads the two structured strata as **pseudo-translational**, which they provably are.

**Verdict: no probe remains that the symmetry classification does not already predict.**

## 5. Eleven corrections

The arc's error rate was high and every correction was caught internally, most by a control that was
built for the purpose. Recorded because the pattern matters more than the individual slips.

1. **R30 first draft** measured a *construction* against *random* pairs — the wrong ensemble entirely.
2. **R31 §5** stated the archimedean bound without naming the **first accident row**; the norm over the
   full field is not the norm over the subfield where the row lives.
3. **R31 §8** put the prize `2^{14}` bits away using the level-0 bound; the **tower** minimisation
   brings it to `6.53×`.
4. **R33 §1.2** first reported saturation `S < 1`, which is impossible — same subfield error as (2).
5. **R34 §2** withdrew R33 §2's identification of the sporadics as **quasicrystals**; their diffraction
   is flat, so they are **glasses**.
6. **R35 §1** corrected R34 §3's `χ` mapping — the wrong particle count (`a` for `2a`).
7. **R38 §2** computed bicoherence *per configuration*, which is trivially 1; the statistic must be
   **ensemble**-averaged.
8. **R38 §2** raised a candidate three-point signal and **refuted it in the same round** with a
   band-matched control.
9. **R39 §3** withdrew "the sporadic sector is structureless" from R34, R37 and R38 — it was a
   population mean hiding a `0.4–3%` structured stratum.
10. **R41 §1** checked monotonicity on the *model* rather than on `B`, and found an artifact.
11. **R44 §1** corrected R32 §1's identification of the band with **systematic absences**; it is a
    resolution shell.

Plus two classifier bugs in the Rietveld bench, both caught by its `R_free` control — which is
exactly what that control exists for.

## 6. Instruments

`pte_bench_20260815.py` (six modalities + the mass spectrometer) · `fast_cell_20260815.py` (closed-form
GRS syndrome, bad-sets identical to the reference engine, 14–21× faster) ·
`pte_thermo_bench_20260815.py` (stealthy-hyperuniform observables) · `pte_bispectrum_20260815.py`
(three-point) · `prize_rietveld_20260815.py` (fitting, with an `R_free` control) ·
`prize_round30_partial_pullback_20260815.py` · `prize_johnson_window_sweep_20260815.py` (56 cells,
closed) · `figures/code_crystal_atlas_20260815.html` (the plates).

## 7. What is left

1. **The safety half is the whole problem**, and it is not reachable from this machinery: every
   theorem in §1 classifies *which configurations can be band-vanishing*, i.e. the **lower-bound**
   side. R43 established that crystallography's upper-bound technique — overdetermination — **is** the
   Johnson bound, reproducing `1−√ρ` to six decimals at all four rates. There is no import left to
   make.
2. **Prove the mod-`p` form of R-C** (`min|S| = d₀` for all admissible `p`). Measured `96/96`;
   char-0 is proved; R-F says exceptions are finite in number. This is the corpus's `harith_conf` and
   the smallest genuinely open statement in reach.
3. **Do not re-attempt**: the five closures of §3, probing the sporadic sector (§4), or further
   crystallographic imports (R43, R44 both landed on results already held).

**The prize is not proved.**
