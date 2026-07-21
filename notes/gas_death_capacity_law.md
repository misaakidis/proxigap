# The gas-death law is the capacity law, and the worst case lives in the deep sectors

*2026-07-21, measurement agent. Charges: (1) fit the gas-death prime against H(mu)/gamma across the measured cells (norm_per_rung_and_orbit_slices.md sec 3 Testable-next, sec 6 item 3); (2) check the max-in-deep-sector conjecture in the fibre tables. Scripts (NEW files): `experiments/gas_death_law_fit.py`, `experiments/max_in_deep_sector_check.py`. Raw JSON in scratchpad (`gas_death_law.json`, `max_in_deep_sector.json`). Self-contained recomputations (the cross-user paths in `sr_pair_search.py`/`poisson_gas_same_sector.py` do not run here); the z=0 bands reproduce `sieber_richter_measurements.md` exactly, which validates the reimplementation. p_min discipline throughout; w>=3 primary, w=2 excluded; n<=32.*

## 1. The gas-death law IS the capacity boundary [MEASURED]

**Reading under test (upstream, commit 6bdb7b7):** gas death = the uniform floor dropping below 1 *event* (orbit), not below 1 subset. Test: does the observed z=0 block-free orbit count track the uniform event-floor `E_ev(z0) = N_bf/(n*p^w)` (N_bf = block-free subset count by inclusion-exclusion; mean dilation-orbit size ~ n)?

| n=32 w=3 | E_ev(z0) floor, band [97,193,257,353,449,577] | observed orbits |
|---|---|---|
| m=8  | 0.35, 0.05, 0.02, 0.01, 0.00, 0.00 | 1, 0, 0, 0, 0, 0 |
| m=12 | 6.89, 0.87, 0.37, 0.14, 0.07, 0.03 | 9, 2, 0, 1, 0, 1 |
| m=16 | 12.94, 1.64, 0.70, 0.27, 0.13, 0.06 | 15, 4, 0, 0, 0, 0 |
| m=20 | 1.75, 0.22, 0.09, 0.04, 0.02, 0.01 | 3, 1, 0, 0, 0, 0 |

**The floor and the data agree to Poisson accuracy.** The m=12 non-monotone 'revivals' (a single orbit reappearing at p=353, 577) are shot noise around a floor of ~0.1-0.3, not structure - exactly the compound-Poisson prediction. The reading is confirmed: **gas death = uniform floor < 1 event.**

## 2. The fitted constant c brackets [1,2] by the number of entropy copies [MEASURED]

With mu=m/n, gamma=w/n, H(mu) the binary entropy, and p*_gas bracketed by (last-alive band prime, first-dead band prime):

**z=0 MEMBER gas** (sector = zero), event units:

| cell | H/gamma (b) | log2 C(n,m)/w (b) | p death | c vs H/gamma | c vs log2 C/w |
|---|---|---|---|---|---|
| n=32 w=3 m=8  | 8.65 | 7.78 | 97..193  | 0.76-0.88 | 0.85-0.98 |
| n=32 w=3 m=12 | 10.18| 9.25 | 577..641 | 0.90-0.92 | 0.99-1.01 |
| n=32 w=3 m=16 | 10.67| 9.72 | 193..257 | 0.71-0.75 | 0.78-0.82 |
| n=32 w=3 m=20 | 10.18| 9.25 | 193..257 | 0.75-0.79 | 0.82-0.87 |

**all-z PAIR gas** (sector-blended, dominated by zero/short), event units:

| cell | log2 C/w (b) | p death | c vs H/gamma | c vs log2 C/w |
|---|---|---|---|---|
| n=16 w=3 m=8 (exhaustive) | 4.55 | 17..97 | 0.77-1.24 | 0.90-1.45 |
| n=32 w=3 m=8 (recorded)   | 7.78 | 3041..12097 | 1.34-1.57 | 1.49-1.74 |

The member end sits at c~0.8-1.0, the pair end at c~1.5-1.7: **the model's [1,2] bracket is the one-vs-two copies of the source entropy** (member floor `N_bf/(n p^w)=1` -> c=1; pair floor `pairs/n=1` -> leading 2H/gamma). Sub-integer values are the computable finite-n corrections (Stirling on log2 C(n,m) vs nH, the /n event-quantisation, the block-free fraction). Against the fully-corrected event floor, c=1 by construction for members, and the pair event-floor `log2 p* = (2 log2 C - 1 - log2 n)/w` predicts p*~12002 for n=32 m=8 - matching the recorded death at 12097 to the band resolution. **Verdict: the capacity law holds.**

## 3. Consequence: the target exponent and the remaining distance [DERIV from MEASURED]

Because the gas dies at capacity, **the true phase boundary of (R*) is the capacity boundary** `log2 p ~ H(mu)/gamma` (leading; exactly log2 C(n,m)/w), and the conjectural target exponent for any proof is `c* = O(H)` in 1/gamma-coefficient units. Against the proved norm-per-rung threshold (`(1/(2gamma))(1+log2 k)`, k=n uniform), the remaining distance, one number per cell at n=32:

| cell | capacity H/gamma (b) | proved k=n (b) | ratio | = (1+log2 n)/(2H) |
|---|---|---|---|---|
| m=8  | 8.65 | 32.0 | 3.70 | 3.70 |
| m=12 | 10.18| 32.0 | 3.14 | 3.14 |
| m=16 | 10.67| 32.0 | 3.00 | 3.00 |
| m=20 | 10.18| 32.0 | 3.14 | 3.14 |

The proved threshold demands a prime 3.0-3.7x larger (in log2 p; a 21-23 bit gap) than where the gas actually dies. The ratio equals `(1+log2 n)/(2H)`, which grows like `(1/2) log2 n / H`: **this is exponent_race.md's 'one factor log n', now quantitative and pinned to a measured boundary.** The whole one-factor-log-n strip lives between H/gamma (where the gas is measured-dead) and the proved (1/(2gamma))(1+log2 n).

## 4. Max-in-deep-sector: HOLDS in all 38 cells [MEASURED]

Full dense fibre tables G(z) (ALL m-subsets, not just block-free) via block-aligned MITM; argmax_z G(z) and its dilation sector:

| cell | Lambda_max | sector | z=0 (G0) | Lambda_0 | max_short | max_bulk |
|---|---|---|---|---|---|---|
| n=32 w=3 m=16 p=97 | 894 | short | 870 | 70 | 894 | 772 |
| n=32 w=3 m=16 p=193| 230 | zero  | 230 | 70 | 146 | 134 |
| n=32 w=3 m=8 p=97  | 44  | zero  | 44  | 28 | 38  | 26  |
| n=32 w=3 m=6 p=97  | 13  | short | 0   | 0  | 13  | 8   |
| n=32 w=5 m=8 p=97  | 4   | zero  | 4   | 4  | 3   | 2   |
| n=16 w=3 m=8 p=17  | 7   | short | 6   | 6  | 7   | 5   |

**0 failures across 38 cells** (n=16 m in {4,6,8} full band; n=32 w=3 m in {6,8,16}; n=32 w=5 m=8; gas-alive and dead primes). The condensate is a z=0 object: a full mu_{d0}-coset has p_k=0 for every window k<d0, so all full-block unions land at z=0, giving Lambda_0=C(B,m/d0) there.

**Two honest caveats.** (i) The max sits in zero OR short, not always literally z=0: when m is not a multiple of d0 (m=6) z=0 has no condensate and the max is in the short sector; even at m=n/2=16, p=97 the short max (894) beats z=0 (870). (ii) In the dead-gas m-not-multiple cells the short and bulk maxima TIE at the w+1 accidental floor (n=32 m=6 p>=193: short=bulk=7) - the max is still *attained* in short, but not strictly. Neither is a failure; both are the sec-4 sector-depth picture.

## 5. What it buys, precisely [DERIV]

The conjecture reduces (R*) to the **deep-sector tower** (zero+short), with short descending one rung to z=0 by the sec-4 sector-depth mechanism (short members are forced antipodally symmetric, carrying z to its even part on mu_{n/2}). At the bottom the z=0 recursion is one-sided (a member is its own accident, f_M in {0,1}, ||f_M||^2=m), reaching threshold `(1/(2gamma))(1+log2 2m)`. **Scope correction:** this equals the pair threshold at k=2m, so for m<=n/2 it is not a numeric improvement over k=2m - the gain is a *pairing-free* argument plus free rotation n-quantisation; at the hard point m=n/2 it coincides with k=n (2m=n) and gives only structural simplification. The reduction's value is that it removes the pair machinery and lands the whole problem on the one sector where the compound-Poisson residue lambda_0(p) lives.

## Ledger

| # | claim | tag |
|---|---|---|
| 1 | Gas death = uniform event-floor N_bf/(n p^w) crossing 1; observed orbit counts Poisson-track the floor in every n=32 w=3 cell | [MEASURED] |
| 2 | c(member gas)=0.78-1.01 vs log2 C/w; c(pair gas)=1.49-1.74 - bracket [1,2] = one vs two entropy copies | [MEASURED] |
| 3 | z=0 bands reproduce sieber_richter_measurements.md exactly (480/128; 272/48/0/16/0/16; 96/32; 16); w=5 identically zero | [MEASURED, cross-validated] |
| 4 | Capacity law holds -> target exponent c*=O(H); remaining distance to proved = (1+log2 n)/(2H) = 3.0-3.7 at n=32 (the one-factor-log-n gap) | [DERIV from MEASURED] |
| 5 | Lambda_max(z) in zero/short in all 38 cells, incl. m=n/2=16 (894>772) and w=5 (=Lambda_0 at z=0) | [MEASURED] |
| 6 | Max is in zero-OR-short (m=6 -> short; m=16 p=97 -> short>zero); short=bulk ties at dead-gas m-not-multiple cells | [MEASURED, caveat] |
| 7 | Payoff (1/(2gamma))(1+log2 2m) = k=2m pair threshold; gain is pairing-free + rotation-quantised, not a numeric drop at m=n/2 | [DERIV] |
| 8 | Condensate Lambda_0=C(B,m/d0) is a z=0 object (full-coset power sums vanish in the window) | [DERIV, MEASURED] |