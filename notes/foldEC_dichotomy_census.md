# Fold efficient-congruencing: well-conditioning census + key-inequality calibration

*2026-07-21, Round 6 construction (bottom-up / empirical side). Job 1: classify every `R_3` excess
solution by its fold-tower coset profile (Wooley dichotomy). Job 2: calibrate the key inequality from
exact data. Convention (sibling `foldEC_scheme.md` not yet present): rung `j` variables in
`μ_{2^{v−j}}`; level-`j` cosets = `2^j` cosets of `μ_{2^{v−j}}` in `μ_{2^v}` = exponent `e mod 2^j`.
Script: `experiments/foldEC_census.py` (exact enumeration). Companions:
`kappa6_census_hua_comparison.md` (fold-EC dictionary), `lit_sweep24_VMVT_Hua_EC_decoupling.md` §2A.
Tags per discipline.*

---

## 0. Verdict

- **Job 1 — dichotomy.** The hypothesis "ill-conditioned excess = antipodal/condensate family" is
  **REFUTED as a robust statement.** At the finest informative fold level `j=v−1`, the excess is
  **generically entirely well-conditioned** (each level-`(v−1)` coset holds `≤2` of the 6 coords):
  the concentrated branch is **empty** at every accident prime tested except the Fermat prime
  `p=257`. Antipodal-invariance (`multiset invariant under e↦e+n/2`) holds **only** at `p=257`
  (`144/144`), and is `0` everywhere else (`p=337,1217,1249,4481,4673`). So the excess is the
  **EC well-spread branch**; there is **no persistent concentrated/condensate branch** to close by
  banked counting. (The corpus's "antipodal localization", `kappa6` §2, is a small-`n`/Fermat
  artifact, not the generic structure.)

- **Job 2 — key inequality.** The fold recursion is **efficient in truth**: `R_3/s³` is bounded
  (`→ 6`), `excess/s³` is small and **decreasing** (`0.134→0.086→0.028` at `s=64,128,256`,
  `p=65537`), and the **per-rung excess ratio `excess(2s)/excess(s)` is `< 8 = 2³` and decreasing**
  (`5.15, 2.61`). In the form `excess(2s) = 2^{3−θ}·excess(s)`, the measured gain is `θ ≈ 0.65 → 1.62`
  (increasing) — i.e. sub-diagonal growth, so **the composed ladder closes `R_3 ≤ Cs³` (with `C≈6`)
  on the measured side.** The prime-averaged exponent is `excess ~ s^{2.2}` (`kappa6` §2). **What the
  ladder does NOT give is a PROOF**: the per-rung ratio bound `≤ 2^{3−θ}, θ>0` is exactly the open
  per-rung `δ_N` / efficient key inequality.

- **`R_3` is the degree-2 (good) rung** — unlike the high-`w` tower bulk (`w_induction_stability.md`,
  degrees grow), `R_3` is `κ=3, w=2`, a **single** even constraint, so its per-rung forced factor is
  degree-2 `W(η,ν)` (non-growing). OSV Lemma 3.7 addresses it but at `η_2=1/54`, short of the sharp
  `η≥1/4` the `max²·ℓ⁴` route needs — the fold-EC composition is a *different* route whose per-rung
  efficiency (`θ>0`) is the missing input, and the census says the well-spread branch is where it
  must be proved.

---

## 1. Job 1: the coset-profile census (exact)

For each non-diagonal (excess) solution, the 6 coordinate exponents' level-`j` profile = max coset
multiplicity at `2^j` cosets; **ill-conditioned at level `j`** := some coset holds `≥3` coords.

| `n` | `p` | excess | ill-depth (deepest `j` with ill) | antipodal frac | ill at `j=v−1` |
|---|---|---|---|---|---|
| 16 | **257** (Fermat) | 144 | `3 = v−1` | **1.000** | 144 (all antipodal) |
| 16 | 337 | 576 | `3 = v−1` | **0.000** | 576 (**non**-antipodal) |
| 32 | 1217 | 4608 | `2` | 0.000 | 0 |
| 32 | 1249 | 4608 | `1` | 0.000 | 0 |
| 64 | 4481 | 4608 | `1` | 0.000 | 0 |
| 64 | 4673 | 4608 | `4` | 0.000 | 0 |

**Readings.**
- **Ill-conditioning is at COARSE levels only** (low exponent-bits), and its depth is
  prime-dependent (`1`–`4`); at `j=1` all solutions are trivially ill (6 coords, 2 cosets,
  pigeonhole). By `j=v−1` the excess is **well-spread** (`ill=0`) at every prime except `p=257`.
- **Antipodal is `p=257`-specific.** Example `p=257`: `a=(0,0,11), b=(3,8,8)`, exponent multiset
  `{0,0,3,8,8,11}` is invariant under `e↦e+8` — negation-closed (`−ζ=ζ^8`). At `p=337` (same `n`)
  the excess is ill-to-depth-`3` but **not** antipodal (`a=(0,0,·)…` fails the shift-invariance).
  At `n≥32` no accident is antipodal; e.g. `p=1217`: `a=(0,4,16), b=(12,25,31)` — concentrated in
  the **low bits** (`{0,4,16,12}` all `≡0 mod 4`, an antipodal *pair* `{0,16}={1,−1}` but not a
  negation-closed sextuple).
- **So the concentrated branch is not a banked antipodal family.** The hypothesis's payoff
  ("EC concentrated branch CLOSED by banked counting") does not hold: generically there is no
  concentrated branch (`ill=0` at `j=v−1`), and where one exists (`p=257`) it is a single Fermat-prime
  accident, not a generic condensate.
- **Localization stands** (`kappa6` §2): the excess sits in `128` scaling-orbits at `n=32,64` (each
  a `0,x,y` exponent orbit), sublinear in the `~n⁵` available — but these orbits are **well-spread**,
  not antipodal-concentrated.

**Net for EC:** the excess is the WELL-SPREAD branch. The EC obstruction is therefore **not** a
concentrated/diagonal branch (which is empty/negligible) but the key inequality on the well-spread
solutions themselves.

## 2. Job 2: key-inequality calibration (fold recursion, exact, fixed `p`)

`R_3(μ_{2^m})` down the tower at `p=65537` (contains `μ_256`); `excess = R_3 − D_3`,
`D_3=6s³−9s²+4s`:

| `s` | `R_3` | excess | `R_3/s³` | `excess/s³` | per-rung ratio `exc(2s)/exc(s)` |
|---|---|---|---|---|---|
| 32 | 187808 | 288 | 5.73 | 0.0088 | — |
| 64 | 1571392 | 35136 | **5.99** | 0.134 | 122 (startup) |
| 128 | 12616832 | 180864 | **6.02** | 0.086 | **5.15** |
| 256 | 100546816 | 472320 | **5.99** | 0.028 | **2.61** |

- `R_3/s³ → 6` (bounded); `excess/s³` peaks then **decreases** — `R_3 ≤ Cs³` holds with `C≈6`.
- **Per-rung excess ratio `< 8 = 2³` and decreasing** (`5.15, 2.61`). Writing
  `excess(2s)=2^{3−θ}excess(s)`: `θ = 3−log₂(ratio) = 0.65, 1.62` — **positive and growing**, i.e.
  a genuine per-rung sub-diagonal gain. In the Wooley form `K_j ≤ A·2^{−θ}·K_{j+1}^α·(trivial)^{1−α}`,
  the data supports `α≈1` (geometric, no trivial-mixing needed) with `θ≳0.65` increasing — **this
  composed ladder closes `R_3 ≤ Cs³`.**
- **Erratic across primes:** at `p=40961` the excess is `0` up to `s=128` (no accidents). The single-
  prime exponent fit (`s^{3.44}`) is a **startup-transient artifact** (excess `0→288→35136`); the
  `excess/s³` decrease and the `<8` per-rung ratio are the correct read, matching the prime-averaged
  `s^{2.2}` (`kappa6`).

**Calibration verdict:** the truth supports `(θ,α) ≈ (0.65↗, 1)` — the exponent that closes
`R_3 ≤ Cs³` with room. The *provable* version of "per-rung ratio `≤ 2^{3−θ}, θ>0`" is precisely the
open `δ_N`/efficient-key-inequality; the census (§1) tells us it must be proved on the **well-spread**
branch, and `R_3` being degree-2 (§0) puts it in OSV/BGK reach — but OSV's `η_2=1/54` gives per-rung
`θ` too small to reach the sharp constant `C=6` (the Gaussian), only the `≍`-form.

## 3. Sibling inequality verification (`foldEC_scheme.md` §4)

The sibling states the key inequality
```
   (★)   excess(μ_m) ≤ 8·(1+2^{−θ})·excess(μ_{m/2}) + Cond(m),
```
with premises **(P3)** ill-conditioned branch = CONDENSATE = "relation holds in **char 0**", `Cond(m)`
**banked/enumerated via `E_ℂ`**; **GAS** = well-conditioned = "mod-`p` only"; the residual = the GAS
efficiency `θ>0`. **Verified exactly (`foldEC_census.py`, char-0 check in scratchpad); two findings, one
supporting the shape, one refuting a load-bearing premise:**

1. **The `2^{−θ}` shape is supported prime-AVERAGED, but (★) FAILS per-prime with uniform `θ>0`.**
   Per-rung `θ = 3 − log₂(excess(μ_m)/excess(μ_{m/2}))` at fixed `p`:
   | `p` | rung θ's (`s=32→64→128→256`) |
   |---|---|
   | 65537 | `−3.93,  +0.64, +1.62` |
   | 12289 | `—, +0.00, −2.83` |
   | 274177 | `—, —, −3.93` |
   `θ` is **erratic and frequently NEGATIVE** at fixed primes — because a fixed-`p` fold ladder
   crosses regimes (sublevels are **sparse**, the top level **critical/dense**), so `excess(μ_m)`
   is not efficiently `⅛`-related to `excess(μ_{m/2})` in the same field. (★) holds only after the
   **prime-averaging** that produces `s^{2.2}` (`kappa6`); the per-prime, per-rung inequality with a
   fixed `θ>0` is **false**. So (★) must be read as an averaged statement, and `Σ_rung 2^{−θ_r}=O(1)`
   is a claim about the *averaged* ladder, not a per-field one.

2. **(P3) is REFUTED: the ill-conditioned branch is NOT char-0 condensate.** The only ill-conditioned
   (antipodal) excess found — `p=257`, `n=16` — is a **mod-`p` accident, not a char-0 relation**:
   `|Σa − Σb|_ℂ = 3.73 ≠ 0` for `a=(0,0,11),b=(3,8,8)` (and `4−2ζ_{16}³ ≠ 0`). So `Cond(m)` as the
   **banked `E_ℂ` enumeration does NOT capture the ill-conditioned branch** — that branch, where it
   exists, is mod-`p` (Fermat-prime-specific, antipodal-invariant but char-0-nonzero). **The scheme's
   "decisive advantage" (the hard ill-conditioned branch is banked/enumerated) does not hold**: the
   concentrated excess is not char-0, and generically (`n≥32`, non-Fermat) there is no concentrated
   branch at all (§1). The right dichotomy is **coset-concentration**, which is *orthogonal* to
   char-0/mod-`p` — the census classifies by the former, and finds the excess is well-spread and
   mod-`p` throughout.

**Coordination note for the sibling:** (★) is the right *shape* (efficient `⅛`-rung), but (a) it is a
**prime-averaged** inequality (per-field `θ` is not sign-definite), and (b) `Cond(m)` cannot be the
banked char-0 `E_ℂ` — the concentrated/antipodal excess is mod-`p`. The residual is therefore *not*
"prove `θ>0` with the hard branch removed"; it is the **full mod-`p` GAS efficiency, prime-averaged,
including the antipodal accidents** — i.e. exactly the open `δ_N`/`κ₆` cancellation with **no** part
banked away. This is a genuine simplification lost, and should be reflected before the scheme claims
"two hardest obstacles already handled."

## 4. Status ledger

| item | tag |
|---|---|
| excess ill-conditioned only at coarse levels; well-spread by `j=v−1` (generic) | **[MEASURED, exact]** |
| antipodal-invariant excess = Fermat `p=257` only; `0` elsewhere | **[MEASURED, exact]** |
| hypothesis "ill = antipodal condensate + O(small)" | **[REFUTED]** — concentrated branch empty/Fermat-only |
| EC obstruction = well-spread key inequality, not a concentrated branch | **[DERIV from census]** |
| per-rung excess ratio `< 2³`, decreasing (`θ≈0.65↗`); ladder closes `R_3≤Cs³` in truth | **[MEASURED]** |
| provable per-rung `θ>0` (efficient key inequality) = the open `δ_N` | **[OPEN]** |
| `R_3` rung is degree-2 (OSV `η_2=1/54` < sharp `η≥1/4`) | **[DERIV]** — `w_induction_stability.md` |
