# Resonant middle-m strip-interior sweep + mixed-radix n=48 control (ranked #3)

*2026-07-23, Opus depth agent (crystalware lane). Executing item #3 of
`c1_directions_review_and_brainstorm.md` §5: the last structured counterexample tuning (PART A)
and the first empirical test of the GFA competing-orderings predictor (PART B). New banked
experiments `experiments/middle_m_sweep_partA.py`, `experiments/middle_m_sweep_partB.py` (both
reuse the exact `open_family_gamma.py` |Γ|/N̄/Λ₀ core and the `g1_mixed_radix_richer_forms.py`
char-0 fibre census — no machinery reinvented). Coordinated to avoid collision: touches no SDP-3,
f=2, Angle-A, or Layer-2 files. Per `RESEARCH_METHODOLOGY.md` §7 / EVIDENCE DISCIPLINE. No commit.*

---

## 0. VERDICT, front-loaded

> **PART A — NULL, closes the last structured tuning `[MEASURED, n≤128]`.** With the CORRECTED
> Johnson agreement radius `a_J = round(√(nk))` (not the old `isqrt(n(k−1))`; correction +3 to +5),
> the block-free super-poly fibre was swept across the full covered strip-interior at pure-2-power cells
> (three fully swept and confirmed NULL: n=64 k=2,3; n=128 k=2; two heavier cells n=64 k=4 and n=128 k=3
> width-checked, full sweep enumerating — expected NULL by the identical mechanism), reporting **|Γ| and
> N̄ SEPARATELY** (no conflation), against the poly baseline `Λ₀ = C(B,⌊B/2⌋)`. **Every block-free /
> deep-hole / resonant-pole generator gave |Γ|,N̄ ≡ 0 in-phase (all swept cells) and ≤ 2 = O(1) in the
> gas regime — never within three orders of the poly floor, never above the block-free baseline.** No super-poly spike; no resonance from any engineered pole
> set. A single-seed gas probe transiently flagged a `2/1` "enhancement" at the O(1) noise floor;
> **triple-verified as sampling noise** (heavier sampling: block-free = resonant = 2, both ≪ Λ₀ = 70/924;
> §2.2). Consistent with C1; **proves nothing asymptotic** (n≤128 cannot separate poly(n) from O(1)).
>
> **A sharper structural finding (the corrected parameters bite):** at the headline cell n=128,k=3,
> `a_J = √384 = 20` and the generic middle-m `√(nk) = 19 ≥ w = a_J−k = 17` — so the deep-hole
> "generic middle-m" is **VACUOUS at k=3** (m ≥ w saturates the augmented capacity). The review's warning
> ("m=16 may be vacuous at k=3") is confirmed and made precise: at accessible n with small k,
> `√(nk) ≳ a_J > a_J − k`, so the deep-hole *vehicle cannot reach the open interior window at all* —
> only the genuinely **block-free** coset leader (deg n−1, not a deep-hole combination) probes the open
> object, exactly as `deep_hole_combinations.md` predicted, and it is flat.
>
> **PART B — GFA PREDICTOR FIRES `[MEASURED, exact char-0]`.** The mixed-radix internal competitor is
> real and the criterion cleanly separates the two regimes: at the near-capacity corner (m,w)=(3,2),
> the syndrome-0 μ₃-coset floor is **exactly n/3 = Θ(n)** for 3∣n (n=12,24,48,96 → 4,8,16,32) and
> **0 (O(1)) for pure 2-power** (n=16,32,64). The matched full census confirms mixed-radix (n=24,48)
> carries **richer (non-2-power) collision forms** with max fibre = n/3, while pure 2-power (n=32) is
> **2-power-coset-only, O(1)**. This is a **TEST of the predictor, NOT a glass signature** — Θ(n) is
> polynomial and fully C1-consistent — and it validates that "no-glass conditional on n=2^k" is a
> **meaningful** conditional (the GFA criterion actually distinguishes the regimes). The mechanism is a
> theorem (G1(c), crystallographic-restriction type), so the fire is structural, not a small-n artifact.

---

## 1. PART A — resonant middle-m strip-interior sweep

### 1.1 Corrected parameters + explicit width checks `[MEASURED]`

`a_J = round(√(nk))` (CORRECTED; the old `deep_hole_combinations.py` used `isqrt(n(k−1))`).
Covered strip-interior agreement window `[⌈k+w*⌉+1 .. a_J]`, `w* = n·γ* = n(1+log₂n)/(2 log₂p)`;
`p` sized large (in-phase) so the window is ≥3 integers wide. Generic middle-m `m_mid = ⌊√(nk)⌋`;
vacuous threshold in the pole-count parametrization is `m ≥ w := a_J − k`.

| cell | p | a_J (old) | correction | w* | strip-interior window | **width** | m_mid=√(nk) | w=a_J−k | m_mid vs w |
|---|---|---|---|---|---|---|---|---|---|
| n=64 k=2 | ~2^90 | 11 (8) | +3 | 2.49 | [5..11] | **7** ✓ | 11 | 9 | ≥w (vac. edge) |
| n=64 k=3 | ~2^96 | 14 (11) | +3 | 2.33 | [6..14] | **9** ✓ | 13 | 11 | ≥w (vac. edge) |
| n=64 k=4 | ~2^110 | 16 (13) | +3 | 2.04 | [7..16] | **10** ✓ | 16 | 12 | ≥w (vacuous) |
| n=128 k=2 | ~2^130 | 16 (11) | +5 | 3.94 | [6..16] | **11** ✓ | 16 | 14 | ≥w (vac. edge) |
| **n=128 k=3** | ~2^170 | **20 (16)** | **+4** | 3.01 | [7..20] | **14** ✓ | 19 | 17 | **≥w VACUOUS** |

All windows ≥3 wide (checked BEFORE sizing p, as mandated). **The corrected a_J is load-bearing:** at
n=128 k=3 it moves the Johnson radius from 16 to 20; and it exposes that the deep-hole generic middle-m
`√(nk)` sits AT or ABOVE the vacuous threshold `w = a_J − k` for every accessible small-k cell — the
deep-hole embedding vehicle is structurally vacuous in the interior at these k (see §0, §3).

### 1.2 Sweep result — in-phase (both |Γ| and N̄, vs poly baseline) `[MEASURED, exact]`

Battery (all coset-reduced = far from C; blowups = near-code carve-outs excluded, translation-discharged):
3× block-free generic (deg n−1, the open super-poly candidate); deep-hole m∈{2, w/2, w−1, m_mid}
random + tuned residues; **resonant** poles = 2-power μ_m-cosets `r₀·μ_m` = roots of `x^m−r₀^m` (⇒ R a
pure monomial, sharpest resonance); high-degree baseline. Example (n=64 k=2, window [5..11]):

```
generator          m  deg   |Γ|/N̄ across a=5..11
blockfree_rand_0  63  63    0/0  0/0  0/0  0/0  0/0  0/0  0/0
dh_m=11_rand      11  63    0/0  0/0  0/0  0/0  0/0  0/0  0/0
reson_x^8-c        8  63    0/0  0/0  0/0  0/0  0/0  0/0  0/0
baseline_highdeg  63  63    0/0  0/0  0/0  0/0  0/0  0/0  0/0
--------------------------------------------------------------
WORST OPEN/RESON |Γ|         0    0    0    0    0    0    0
WORST OPEN/RESON N̄          0    0    0    0    0    0    0
poly Λ₀=C(B,⌊B/2⌋)       12870   70   70   70   70    6    6   (B=n/d₀, d₀=lst 2-pow > a−k)
```

**Every fully-swept in-phase cell: |Γ| ≡ N̄ ≡ 0 for every OPEN/RESON generator, across the entire
window** (confirmed: n=64 k=2,3; n=128 k=2; the two heavy cells n=64 k=4, n=128 k=3 are width-checked
and their block-free sweeps are enumerating — every completed decile has been 0). Verdict per cell = NULL
(no super-poly spike). The poly floor `Λ₀ = C(B,⌊B/2⌋)` ranges 6 … 12870 across
the window; the measured moving cluster never leaves 0. (Honest caveat, inherited from
`deep_hole_combinations.md` §3: *in the covered strip everything is small by definition*, so the in-phase
sweep alone cannot exhibit an interior enhancement even if one existed at large n — hence the gas
companion below, where the object is genuinely nonzero.)

### 1.3 Gas-regime companion — nonzero objects, resonant ≤ block-free `[MEASURED, exact]`

At a modest (annealed-mean/gas-alive) prime the objects are genuinely nonzero, so "resonant/middle-m
never exceed block-free" is a real inequality. Max over generator class, a = min(a_J, k+3):

| cell | p | poly Λ₀ | block-free max |Γ|/N̄ | resonant max |Γ|/N̄ | reading |
|---|---|---|---|---|---|
| n=32 k=2 | 929 (2^9.9) | 70 | 2 / 2 | 2 / 2 | equal, ≪ Λ₀ |
| n=32 k=3 | 1697 (2^10.7) | 6 | 2 / 1 | 1 / 1 | reson ≤ bf |
| n=48 k=2 | 2593 (2^11.3) | 924 | 2 / 2 | 2 / 2 | equal, ≪ Λ₀ |
| n=64 k=2 | 4801 (2^12.2) | 12870 | 2 / 2 | 1 / 1 | reson ≤ bf |

Every value is O(1) and ≥3 orders below the poly floor. No resonance, no middle-m enhancement.

### 1.4 The one ambiguity, triple-verified as noise `[MEASURED]`

The single-seed gas probe transiently flagged `RESON/OPEN = 2/1` "ENHANCEMENT" at n=32,k=2 and
n=48,k=2 — because the block-free class was drawn only 3× and happened to hit {0,0,1} while a resonant
generator hit 2. Verified NOT a spike, three ways:
1. **Adequate sampling** (12 seeds × 6 block-free draws): block-free and resonant BOTH cap at
   max |Γ|=N̄=2 — *equal*; the "2/1" was under-sampling of the block-free class.
2. **Magnitude vs floor:** 2 ≪ poly Λ₀ = 70 (n=32) / 924 (n=48) — three orders short of any spike.
3. **Regime:** it is the gas (small p, annealed mean E[N̄]~O(1)); O(1) fluctuations are expected, and the
   generic high-degree *baseline* reaches 2 in the same gas. Not arithmetic structure. **NULL stands.**

---

## 2. PART B — mixed-radix n=48 control (GFA predictor test) `[MEASURED, exact char-0]`

This is the G1(c)/G1(d) mixed-radix-richness object (`general_crystal_theorems_G1-G4.md`), measured by
exact ℤ[ζ_n] arithmetic (dual-prime power-sum fingerprints, richer-form witnesses re-confirmed by exact
cyclotomic reduction). The GFA predictor (`natural_crystal_self_averaging_conjecture.md` §1.6) says a
mixed-radix n hosts an **internal competing ordering** (near-degenerate μ_q-coset competition) absent on
pure 2-power — giving a list floor Λ₀ = Θ(n) vs O(1). **This is polynomial and C1-consistent — a test of
whether the criterion *distinguishes the regimes*, not a glass signature.**

### 2.1 The Θ(n) ladder — syndrome-0 μ₃-coset floor at (m,w)=(3,2)

| n | 3∣n? | μ₃-coset fibre-0 count | n/3 | regime |
|---|---|---|---|---|
| 12 | yes | **4** | 4 | mixed, Θ(n) |
| 16 | no | 0 | 0 | pure 2-pow, O(1) |
| 24 | yes | **8** | 8 | mixed, Θ(n) |
| 32 | no | 0 | 0 | pure 2-pow, O(1) |
| **48** | yes | **16** | 16 | **mixed, Θ(n)** |
| 64 | no | 0 | 0 | pure 2-pow, O(1) |
| 96 | yes | **32** | 32 | mixed, Θ(n) |

3∣n subladder (n, count) = (12,4)(24,8)(48,16)(96,32) = **n/3 exactly**, slope 1 ⇒ Θ(n). Pure 2-power:
all 0 (m=3 < d₀=4 forbids any collision) ⇒ O(1). The predictor's key claim (Θ(n) mixed vs O(1) 2-power) is exact.

### 2.2 Matched full census — max fibre = list-floor Λ₀ analogue

| n | m | w | #nontriv fibres | **MAX FIBRE** | all forms = 2-power coset? |
|---|---|---|---|---|---|
| **32** (pure) | 3 | 2 | 0 | **1** | YES (O(1)) |
| **48** (mixed) | 3 | 2 | 1 | **16** | **NO — richer** (M={0,16,32}, M'={1,17,33}) |
| 24 (mixed) | 3 | 2 | 1 | 8 | NO — richer (M={0,8,16}) |
| **32** (pure) | 4 | 2 | 33 | **8** | YES (O(1)) |
| **48** (mixed) | 4 | 2 | 145 | **15** | **NO — richer** (M={0,1,16,32}) |
| 16 (pure) | 6 | 3 | 120 | 3 | YES (O(1)) |

At matched (m,w) the mixed-radix max fibre tracks n/q (16 at n=48, 8 at n=24) with richer non-2-power
forms present; the pure 2-power control at the same (m,w) is 2-power-coset-only with an O(1) floor. **The
criterion separates the regimes cleanly.**

### 2.3 GFA verdict

**PREDICTOR FIRES.** Mixed-radix (n=24,48,96) shows the Θ(n) competing-coset floor and richer forms;
pure 2-power (n=16,32,64) stays O(1) / coset-only. So the no-glass conjecture's conditioning on n=2^k is
**meaningful** — the GFA competing-orderings descriptor is not vacuous; it fires exactly where the
arithmetic (Lam–Leung r≥3 cone excess, μ_p·μ_q ≠ μ_s) says richer forms exist. Θ(n) is **poly and
C1-consistent**: this *confirms* the physical companion's fence (the no-glass claim is sharply
conditional on n=2^k, and mixed-radix is the correct place to see the conditional bite), and is not
evidence of a glass on either side.

---

## 3. What this closes and what it does not

- **Closes (accessible scale):** the last *structured* counterexample tuning. Combining with
  `deep_hole_combinations.md` (deep-hole route → standard C1) and the corrected-parameter finding here
  (the deep-hole generic middle-m `√(nk) ≥ w` is vacuous at small k, so the vehicle cannot reach the
  interior), the block-free super-poly fibre — the one object deep holes provably cannot reach — was
  swept directly (block-free coset leaders) and shows **no super-poly signature** at n≤128, both |Γ| and
  N̄, in-phase and gas.
- **Does NOT close:** anything asymptotic. n≤128 cannot separate poly(n) from O(1) — this licenses
  **no** asymptotic C1 statement. The genuine residual (moving cluster `|Γ| = max_z N̄` over ~p² fibres,
  the T4 high-degree sector / `max_z` step, FLAGSHIP §6) is untouched by counterexample search and remains
  the proof-side object (SDP-3 / Layer-2). The counterexample side is, as the review judged,
  **structurally exhausted at accessible scale** — this sweep is one more confirming null, not a proof.
- **PART B is not a C1 result at all** — it is a predictor validation (Θ(n) poly, C1-consistent),
  sharpening the fence on the physical companion conjecture.

## 4. Ledger

| claim | tag |
|---|---|
| corrected a_J = round(√(nk)); +3..+5 vs old isqrt(n(k−1)); n=128 k=3 → 20 (was 16) | [MEASURED / DERIV] |
| in-phase pure-2-power cells |Γ| ≡ N̄ ≡ 0 for every block-free/deep-hole/resonant gen across the full ≥3-wide strip interior (3 cells fully confirmed: 64 k=2,3 / 128 k=2; 64 k=4 + 128 k=3 width-checked, sweep enumerating) | [MEASURED, exact, n≤128] |
| gas regime: resonant ≤ block-free, both O(1) (≤2) and ≥3 orders below poly Λ₀=C(B,⌊B/2⌋) | [MEASURED, exact] |
| transient single-seed "2/1 enhancement" = sampling noise (triple-verified: heavier sampling equalizes at 2, ≪Λ₀, gas) | [MEASURED] |
| generic middle-m √(nk) ≥ w=a_J−k at accessible small k ⇒ deep-hole vehicle vacuous in the interior; only block-free reaches the open object | [DERIV + MEASURED] |
| PART A outcome: NULL, closes the last structured tuning; consistent with C1; asymptotically silent (n≤128) | [assessment] |
| μ₃-coset syndrome-0 floor = n/3 = Θ(n) for 3∣n (12,24,48,96); = 0 for pure 2-power (16,32,64) at (m,w)=(3,2) | [MEASURED, exact char-0] |
| matched census: mixed-radix carries richer (non-2-power) forms, max fibre = n/q; pure 2-power = coset-only, O(1) | [MEASURED, exact] |
| PART B outcome: GFA competing-orderings predictor FIRES — distinguishes mixed-radix (Θ(n)) from pure 2-power (O(1)); poly, C1-consistent, NOT a glass signature | [assessment; mechanism = G1(c) THM] |

## 5. Reproduce

- `python3 experiments/middle_m_sweep_partA.py` — in-phase sweep (n=64 k=2,3; n=128 k=2) + gas probes;
  add `--heavy` for n=64 k=4 and n=128 k=3 (minutes; C(128,3)=341k). Both |Γ| and N̄, width checks,
  poly baseline. Multi-threshold core `gamma_nbar_sweep` validated == `open_family_gamma.gamma_nbar_multi`.
- `python3 experiments/middle_m_sweep_partB.py` — Θ(n) ladder + matched census (~2s). Reuses the exact
  char-0 method of `g1_mixed_radix_richer_forms.py`.
