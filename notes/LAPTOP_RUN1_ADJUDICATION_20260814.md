# LAPTOP RUN 1, ADJUDICATED: all four forks resolved — and the two-population law lands
**2026-08-14.** The user ran all four decisive experiments at full scale (`--big` on EXP1/EXP3);
report banked verbatim at `notes/data_laptop_run1_20260814.txt`. Every pre-registered fork
resolved, one of them by exposing a design error of mine that turned into the round's best
theorem-shaped finding. Headlines: **(1)** the comb transition is sharp and two-sided on the
2-power lattice, and the apparent blow-ups at `M = 24, 40` are the **characteristic-0 floor
itself** — verified *exactly* today (`char0(24) = 10,000`, `char0(40) = 1,336,336`,
`experiments/char0_floor_20260814.py`) — which **measures why the prize's smoothness condition
matters**; **(2)** the harvest factor does **not** grow with `n` (1.33, 1.88, 1.00–1.18, 1.04) —
the banked pin survives as the attack anchor; **(3)** the skeleton channel needs multiplicative
structure (packet 17 vs clean-random 2–4), but a domain-independent generic background reaches
10–18 by search alone; **(4)** rich lines are made of poor points at every scale — naive
points-before-lines is dead; **(5)** the **bicrystal holds at full scale: 48/48**, the richest
structure measured, 1.7× the packet. HANDOFF untouched.

---

## 1. EXP3 (S1, two-population exactness): resolved FOR, in a corrected and stronger form

The grid mixed 2-power and non-2-power `M` — my design error, and the most informative thing in
the run. On the **2-power lattice** (`M = 16, 32`), the registered law is clean and *sharper*
than registered: below the crossover `b* = M/2D` the suppression factor `supp = (W−comb)/gas`
sits at 0.94–1.00 (pure gas); **above it, `supp = 0` at almost every prime** — `W = comb`
**exactly** — with sporadic accident primes (`p = 577` at `M=16`, `+64`; `p = 262,337` at
`M=32, b=18`, `+8,192 = 2^13`) and nothing else. The transition is sharp at `b*`, two-sidedly.

At `M = 24, 40, 48` the count refuses to fall to the comb (`10,000`; `1,336,336`;
`100,000,000` at `b=28`) — and this is **not a third population**. The comb theorem
(Redéi–de Bruijn–Schoenberg at the prime 2) only applies to 2-power `M`; for `M = 8·3, 8·5, 16·3`
the vanishing sums also carry the prime rotations `R₃, R₅`, so the characteristic-0 solution set
is strictly larger than the comb. Verified **exactly** today by integer meet-in-the-middle in
`ℤ[ζ_M]`:

| `M` | comb `2^{M/2}` | char-0 count (exact) | EXP3 plateau | match |
|---|---|---|---|---|
| 16 | 256 | **256** | 256 | ✓ |
| 24 | 4,096 | **10,000** | 10,000 | ✓ |
| 32 | 65,536 | **65,536** | 65,536 | ✓ |
| 40 | 1,048,576 | **1,336,336** | 1,336,336 | ✓ |

**The corrected law**, now supported at every measured cell:

> `W(M, D, p) = char0(M) + gas·(1+o(1))` below `b*`; `= char0(M) + sporadic prime accidents`
> above `b*`; and **`char0(M) = 2^{M/2}` (the minimal possible) iff `M` is a 2-power.**

That last clause is the prize's smoothness condition (Def 2.12), *measured*: 2-power domains are
exactly the domains with the smallest characteristic-0 attack floor. Two leads: **(L1)** all four
`char0` values are perfect squares (`16², 100², 256², 1156²`), and the measured
`W(48,1,b=28) = 100,000,000 = 10,000²` is almost certainly `char0(48)` already reached —
predict it, and find the closed form of `c(M)` where `char0(M) = c(M)²` (an elementary RDS
computation); **(L2)** the accident prime 577 at `M=16` is the same 577 the program met as the
R173 numerator — the accident-prime dossier should absorb these new specimens.

## 2. EXP1 (S3, harvest scaling): resolved FOR the basin — H does not grow

`H(8) = 1.33`, `H(16) = 1.88` (harvest 32 — above even the 28 found in the symmetrization
round), `H(32) = 1.00` and `1.18`, `H(64) = 1.04`. **The halo factor peaks at `n = 16` and
declines**; at `n = 32, t = 25` and `n = 64` the search never meaningfully beat the skeleton.
S3 is viable: skeleton counts × O(1) harvest, and the banked pin `[0.40625, 0.49608]` survives
as the attack-side anchor at every measured scale. *Caveat, stated when registered: annealing
power per degree of freedom falls with `n`, so large-`n` H values are floors; but even the sign
of growth is absent, and three independent `n=64` runs converged to the same 26.* Also useful:
skeleton max itself grows cleanly just above Johnson (9 → 17 → 33), and the `n=32, t=25` cell is
a textbook gas (random mean 0.028 vs annealed 0.030).

## 3. EXP4 (S2, points before lines): naive form dead; the coupling is the content

Ratios line-max/point-max: 4.50, 9.33, 6.25, 9.50 — no drift, but the composition column decides
it: **rich lines are made of poor points at every cell** (close-point lists mean 1.09–2.00, max
4; point lists cap at 4 everywhere while lines reach 39). The Lemma-3 aggregation statistic is
saturated (measured spread ≈ list size, ~2× the bound). So MCA richness exists essentially
*without* rich points at `k = 2`: the phenomenon is the **coupling of many one-codeword
agreements across the pencil**, and any points-first proof must carry that coupling — which is
just MCA restated. S2 survives only as a transfer tool, not as a reduction.

## 4. EXP2 (S4, domain structure): the skeleton channel is structural; the background is not

- **Gauge check exact**: D1 `μ16` and D2 coset both 17/28 — identical, as the toric picture
  requires.
- **Skeleton needs multiplicative structure**: packet 17 vs clean-random (`q=107`,
  `q−1 = 2·53`) **2–4** and clean-AP **3**. The `q=97` "random" controls (up to 16, always via
  pencils like `(13,12)`) are confirmed to be ambient-`C_96` leakage, exactly as flagged.
- **But a domain-independent background exists**: clean-random domains harvest to 10–18 by
  annealing alone — up to 6× their own skeleton — the support-overlap/engineering mechanism of
  the symmetrization round, available everywhere. The packet's 28 = background ≈ 18 × ≈ 1.55.
- **Two populations, visible in a histogram**: the packet's random-line tail contains a CA-6
  line (~100× the Poisson(0.42) expectation); every clean-random tail is Poisson-consistent.
- **D6 bicrystal: 48/48 at full scale.** Two `μ₈`-cosets out-richen the `μ16` packet by 1.7×
  (harvest) and 2.8× (skeleton) — the richest structure measured in the entire program. D7
  (GP of order-48 ratio) harvests 29 ≈ the packet's 28, but sits in `q=97` and is
  leakage-contaminated; rerun in a clean field before believing it.

**S4 verdict: confirmed with an amendment.** Excess-over-background ⟸ multiplicative structure
(the ledger form stands); but the elementary proof must price *two* terms — the generic
background (dimension-count/engineering, domain-independent) and the structure ledger on top.

## 5. The composite proof direction (the answer to the round's question)

The four forks compose into one candidate elementary theorem shape:

> **The two-population theorem.** Max-line incidence = **generic background** (domain-independent,
> dimension-count capped — the budget identity `s·b ≥ nH₂(δ) + 128` with an O(1)-harvest
> constant) **+ structure term** (the domain's characteristic-0 floor — minimal `= 2^{M/2}`
> exactly for 2-power domains — plus sporadic, prime-indexed accidents that vanish above the
> crossover). The answer shape on smooth domains is `δ_comb = 1 − ρ − 1/log₂p`, entering through
> the crossover of the two populations.

Every measured cell in this run is consistent with it; nothing measured contradicts it. The
named open legs, in order of leverage: **(a)** the closed form of `char0(M)` (L1 — elementary,
laptop-checkable, `char0(48) = 10⁸` predicted); **(b)** the sporadic-accident bound above the
crossover (the divisibility half, unchanged); **(c)** the background-harvest constant's scaling
(EXP1 says O(1) at these scales); **(d)** the bicrystal/coset-union mechanism — the prize code is
a single coset, but FRI's fold levels manufacture coset unions, so leg (d) bears on the
protocol's round-by-round accounting rather than the headline `δ*`.

**Fences.** All line/point searches are lower bounds (annealing), all cells are `k = 2`, and the
`W`-model's transfer to the prize's `(j,h,level)` bookkeeping remains the standing caveat.
`char0` verification is exact integer arithmetic (no floats). The `(56,1)` EXP3 row never
sampled above its crossover, so it neither confirms nor contradicts. Nothing here advances the
prize; the strip remains open — but the candidate theorem now has a measured shape on every
face. HANDOFF untouched per instruction.
