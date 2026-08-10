# VERIFYING AT-MOST-ONE-PRIME AND THE SYMMETRY DIVIDEND: (a)–(c) and every number in (f)
# CONFIRMED — with the orbit count now EXACT at m = 128 by Burnside, so 1 − 2^−34.19 needs
# no negligibility assumption; (d) is off by ONE BIT in the note's favour (φ(2^20) = 2^19);
# and, against the note's scope claim, the lemma IS testable at toy scale and passes 200/200

*My own work as experimentalist: the follow-up batch to the double report — item 1 (a)–(e)
of `notes/ORCH_at_most_one_prime.md`, the amendment's item (f) (the symmetry dividend of
commit e3b6da0), item 2 (the m = 32 census, still running, honest status in §4), and
item 4 (closure defect under conditioning). Item 3 (the asymmetric packing bound) was
DROPPED by the amendment after `notes/ORCH_the_gate_is_minkowski.md`; what I had already
measured before the drop arrived is recorded in §5 for the negative ledger only. Tool:
`experiments/at_most_one_prime.py` (`--lemma`, `--symmetry`, `--closure`, `--packing`).
Raw output: `notes/data_at_most_one_prime.txt`. Exact integer arithmetic throughout.*

**BIT-GAIN 0.0000.** No banked bound moves. One number in the note is corrected by one bit
in the note's favour, one scope claim is refuted (in the lemma's favour), and the (f)
soft spot is closed by exact counting rather than estimate.

---

## 1. ITEM 1 (a)–(e): the lemma's arithmetic

The exponent, restated so it is visible: `|N(σ_d)| ≤ S^{φ/2}`; two distinct family primes
dividing the norm give `p₁p₂ ≤ S^{φ/2}`; so both cannot exceed `S^{φ/4}`. The threshold is
`S^{φ/4}` — `S^32` at the prize, but `S^4` at `m = 16` (see §2).

| item | note claims | measured/computed | verdict |
|---|---|---|---|
| (a) `S ≤ 131`, `131^32` | `2^225.07`, margin 30 bits | `131^32 = 2^225.070`, margin `30.43` | **CONFIRMED** |
| (b) typical `S = e^γ p^{2/φ} = 28.34` | `2^154.3`, margin 101 | `28.343^32 = 2^154.398`, margin `101.10` | **CONFIRMED** |
| (c) agent count `3^128`, not `5^128` | `2^202.87` | `2^202.8752`, and it is a **bijection** (agents are `d = c − e₀`, `c` ternary `≠ e₀`), not a bound | **CONFIRMED** |
| (d) family `π(2^256)/φ(2^20)` | `2^248.5/2^20 = 2^228.5` | `π(2^256) ≈ 2^248.529`, but **`φ(2^20) = 2^19`, not `2^20`** → family `= 2^229.529` | **OFF BY ONE BIT** |
| (e) density | `2^−25.63` | `2^202.875 − 229.529 = 2^−26.654` | **CORRECTED — one bit STRONGER than claimed** |

Sharpening of (a), free: `S = 131` needs `c₀ = −1` and all 127 other coordinates nonzero,
i.e. `wt(c) = 128` — even, so `f_c = 0` and it is not a contributing agent. Over agents
with `f_c > 0`: `S ≤ 130`, threshold `2^224.716`, margin `30.78` bits.

## 2. AGAINST THE NOTE'S SCOPE CLAIM: the lemma is testable at toy scale, and it passes

The note says the lemma is vacuous at toy scale. That is true of the m = 32 census window
but NOT of `m = 16`: the threshold is `S^{φ/4} = S^{16/4} = 19^4 = 130,321` at typical
`S = 19`, and the census primes near `2.3 × 10^6` are **15.3× above it** — the lemma's
hypothesis holds and its conclusion is falsifiable. Two tests
(`experiments/at_most_one_prime.py --lemma`, TEST A/B blocks of the data file):

- **TEST A (collisions).** All 2,563 family primes in `[2.0, 2.6] × 10^6`, 49,121 agent
  incidences over `3^16 = 43,046,721` candidate agents. Agents claimed by more than one
  prime: **0**. Under independent assignment the expected collision count is
  `C(49121, 2)/3^16 = 28.03` — the test has real power, and the lemma holds.
- **TEST B (factorisation, decisive).** 200 real agents' norms factored completely
  (trial division + Pollard rho); count of prime factors exceeding the threshold `S^4`:
  distribution `{1: 200}` — never two. **200/200, zero violations.**

## 3. ITEM (f): THE SYMMETRY DIVIDEND — all numbers confirmed, and the soft spot closed EXACTLY

Group `G = ⟨ρ⟩ ⋊ Gal`, `ρ` = multiplication by `ζ` (order `2m = 256`),
`Gal = {σ_u}` (order `φ(2m) = 128`), `|G| = 2^15`. The incidence set
`{d ∈ A* ∖ 0 : p | N(σ_d)}` is `G`-stable (`N` is Galois-invariant, `N(ζd) = ±N(d)`), the
height gate `S ≤ 131` holds on all of `A*` (127 ternary coordinates + one `(±2)² = 4`), so
At-Most-One-Prime applies verbatim on `A*` and
**#{family primes carrying an agent} ≤ #G-orbits on `A* ∖ 0`.**

| claim | note | computed | verdict |
|---|---|---|---|
| `\|A*\| = 3^127·259` | `2^209.31` | `2^209.3070` (and `3^128 + 128·2·3^127 = 3^127·259` exactly) | **CONFIRMED** |
| rotation orbits exactly `2m`, no stabilizers | asserted via `(ζ^j−1)d = 0` in the domain | proof checked; consistency `2m \| \|A*\|−1` holds; exhaustive at `m = 8`: **all 41,552 nonzero elements have orbit exactly 16** | **CONFIRMED** |
| #rotation-orbits | `2^201.31` | `(3^127·259 − 1)/256 = 2^201.3070` exactly | **CONFIRMED** |
| with Galois | `2^194.31` | **exact Burnside count over all 32,768 group elements: #G-orbits = `2^194.3070`**, excess over `\|A*\|/2^15` a factor `1.000000` | **CONFIRMED** |
| clean fraction (rotation) | `1 − 2^−27.19` | `1 − 2^−27.19` with the note's family; `1 − 2^−28.22` with the corrected family of §1(d) | **CONFIRMED (+1 bit)** |
| clean fraction (Galois) | `1 − 2^−34.19` | `1 − 2^−34.19`; corrected family `1 − 2^−35.22` | **CONFIRMED (+1 bit)** |

**The soft spot is not soft.** The note asked how often `σ_u(d)` coincides with `±ζ^j d`.
Answer, exactly: `Σ_{g ≠ e} Fix_{A*}(g) = 2^110.76`, so the symmetric elements are a
fraction `≤ 2^−98.54` of `A*`. But more importantly **the Burnside count above is exact**,
so the bound `#primes ≤ #orbits = 2^194.31` is rigorous with NO negligibility step at all
— the fallback to `2^−27.19` is unnecessary. At `m = 8`, exhaustively: the enumerated
orbit census (354 orbits, sizes {16: 3, 32: 7, 64: 43, 128: 301}) matches Burnside
exactly; 7.28% of elements there are symmetric — the symmetric fraction dies off from
`m = 8`'s 7.28% to `2^−98.54` at `m = 128`.

Every group-theoretic ingredient was verified exhaustively at `m = 8`: the 128 group
elements act faithfully and distinctly, `A*` is closed under `G`, and `|A*| = 3^7·19`.

## 4. ITEM 2: the m = 32 census — status, and one data-integrity incident

**Incident, reported plainly.** The `count_fast` shortcut (x^16 half-relation) SILENTLY
OVERFLOWED int64 (`((-vals) % p) * winv` multiplies two ~2^45 numbers) and produced
near-random undercounts. I had withdrawn it before launching, but a container restart
reverted the file to the committed version (commit e3b6da0 checkpointed the pre-withdrawal
code) and the relaunched process used the buggy routine. **Detected by the proven law
`64 | X_p`: 26 of 49 state-file records violated it (values 62, 75, 49, 41…).** All 26
purged; records 0–22 (computed with the verified `count_ternary`) all satisfy the law and
were kept. The withdrawn routine now raises `NotImplementedError` with the autopsy in its
docstring, and `run()` refuses to record any `X` with `64 ∤ X`. The census was relaunched
3-way-sharded on the general routine (verified against records 0–2 exactly).

Status at the time of writing is in the data file (`--report` block): the census is
running toward 1000 primes; the jackknife stability criterion (no single prime above ~5%
of the k = 5 moment) is evaluated there on whatever count has accumulated. The k = 2, 3
moments the program relies on are already stable in the current sample.

## 5. ITEM 3 (RETIRED) — for the negative ledger only

Measured before the drop instruction arrived, recorded per house rule that negative
results are results: the exact sphere-packing computation gives `X_max ≤ 2^184.46`, not
the note's `2^134.9` (49.6 bits apart); reverse-engineering shows `2^134.9` corresponds to
a ball `Σ_{j≤12,13} C(128,j)2^j`, i.e. a radius bookkeeping error. Moot since
`ORCH_the_gate_is_minkowski.md` retired the whole packing route (the Parseval gate IS the
Hadamard floor; the metric was never asymmetric). Do not build on either number.

## 6. ITEM 4: closure defect under conditioning — conditioning does NOT inflate it

Three λ regimes at `m = 16` (`m = 20, 24` are not clean substitutes: `φ(40) = φ(48) = 16`;
see the Fourier-frame note §5 for what torsion does there). Against the uniform-ternary
model evaluated at the MEASURED density:

| λ | primes | relations | P[v+w ternary]/model, cross-orbit | all-pairs ratio | full pair closure obs/model |
|---|---|---|---|---|---|
| 18.7 | 33 | 1,280 | **1.053** | 0.538 | 0 / 2.43 (P = 0.088) |
| 38.1 | 58 | 3,936 | **0.917** | 0.839 | **0 / 24.64 (P = 2.0 × 10⁻¹¹)** |
| 1.96 | 2 | 64 | (no cross-orbit pairs) | — | 0 / 0.01 |

Reading: the apparent all-pairs deflation is entirely same-orbit pairs (supports are
rotations of one another); cross-orbit pairs — the independent ones — match the uniform
model to ±8%. And FULL pair closure was observed **zero** against 24.64 expected at the
denser cell. **The closure defect is, if anything, STRONGER than the model, not weaker.
Conditioning does not weaken the closure-defect argument.**

## 7. What contradicts the coordinator

1. **(d) does not land as written**: `φ(2^20) = 2^19`, so the family is `2^229.53` and the
   density `2^−26.65` — one bit in the lemma's favour, but the note's number is wrong.
2. **The scope claim "vacuous at toy scale" is false at m = 16** — and that is good news:
   the lemma survived a test with real power (expected 28 collisions under the null,
   observed 0; 200/200 factorisations single-prime).
3. **The (f) fallback structure is unnecessary**: no "if symmetric d are negligible" step
   is needed — Burnside gives the orbit count exactly at `m = 128`, so `1 − 2^−34.19`
   (note's family) / `1 − 2^−35.22` (corrected family) is rigorous outright.
4. **A process-level warning**: checkpoint commits of in-flight agent code can resurrect
   withdrawn-buggy routines after container restarts. The `64 | X_p` law caught it; a
   weaker invariant would not have.
