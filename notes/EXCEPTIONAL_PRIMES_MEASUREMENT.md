# EXCEPTIONAL PRIMES, MEASURED: the class-level inflation formula is NOT exact, the
# "clustering" is ENTIRELY the rotation-orbit multiplicity 2m, the worst primes are
# SCATTERED not closure-saturated, and m = 8's total repulsion is a HEIGHT theorem that
# does not transfer to the prize

*My own work as experimentalist, answering the four delegations of
`notes/ORCH_exceptional_primes_analysis.md` §5. Tool:
`experiments/exceptional_primes_batch.py` (`--verify`, `--formula`, `--moments`,
`--anatomy`, `--big`). Raw output: `notes/data_exceptional_primes.txt`. Exact integer
arithmetic throughout; no sampling, no fitting.*

**BIT-GAIN 0.0000.** Nothing here bounds `Λ_max` and `δ*` is not moved. Three of the four
answers contradict the analysis note; the note's headline (the λ normalization) survives,
but the object it names as the agent does not.

---

## 0. Setup and verification

For `m` a power of two, `p ≡ 1 mod 2m`, `x` of exact order `2m` in `F_p`:

  `L_p = {v ∈ Z^m : Σ v_i x^i ≡ 0 mod p}`, `det = p`, `dim m`;
  `X_p = #(L_p ∩ {−1,0,1}^m ∖ 0)`.

The reduced instance is the comb reduction one octave down: subsets `S ⊆ μ_{2m}` with
`|S| = m+1`. The `2m` labels split into `m` antipodal pairs; a subset is described by a
**class** `c ∈ {−1,0,1}^m` and

  `σ(c) = Σ c_i x^i`,  `f_c = C(m − t, (m+1−t)/2)` for `t = wt(c)` **odd**, else `0`.

**Verified before anything was measured** (`--verify`):

| check | result |
|---|---|
| `Σ_{t odd} C(m,t) 2^t f_t = C(2m, m+1)` at `m = 4, 8, 16` | exact (56, 11440, 565,722,720) |
| class decomposition vs **brute-force** subset-sum histogram, `m=4` (`C(8,5)=56` subsets), `p = 233, 241` | full histograms identical |
| class decomposition vs brute force, `m=8` (`C(16,9)=11,440` subsets), `p = 241, 257` | full histograms identical |
| meet-in-the-middle enumerator vs direct `3^m` scan, `m=8`, `p = 337, 577, 881, 1009` | identical vector sets (16, 16, 16, 0) |
| sorted-merge counter vs enumerator | identical |
| every fibre histogram sums to `C(2m, m+1)` | asserted in code at every prime |

---

## 1. (a) THE CLASS-LEVEL INFLATION FORMULA IS NOT EXACT — 0/20 primes

The formula under test, from §1 of the analysis note: *"The fibre at the extremal sum is
**exactly** `Σ_{v ∈ Rel_𝔭} f_{c₀+v}`."* At `m = 16`, `c₀ = e₀` (`t = 1`,
`f_{c₀} = C(15,8) = 6435`), 20 supercritical primes in `[2×10⁶, 2.6×10⁶]` (`λ ≈ 21.5`):

> ### **FORMULA EXACT AT 0 OF 20 PRIMES.** Summed over the twenty it gives **130,542**
> against a true fibre of **132,395** — short by **1,853**, i.e. **1.400%** of the truth.

**The mechanism, and it is structural rather than numerical.** Two ternary classes `c, c′`
with the same syndrome satisfy `c − c′ ∈ L_p` — but `c − c′` is a **QUINARY** vector,
entries in `{−2,…,2}`, because a coordinate can flip `+1 → −1`. Restricting the sum to
**ternary** relations `v` drops exactly the colliding classes that flip a sign against
`c₀`. Measured: every prime loses between 13 and 194 of fibre this way, always at high
weight (`t = 7, 9, 11, 13, 15`, i.e. `f = 126, 35, 10, 3, 1`), which is why the error is
1.4% and not larger.

**Two consequences that matter more than the 1.4%.**

> **(i) Ternary relations are neither necessary nor sufficient for fibre inflation.** At
> **7 of the 20 primes `X_p = 0`** — the lattice contains no nonzero ternary vector at all
> — and the fibre at `σ(c₀)` is *still* inflated, by 20 to 181 over the characteristic-zero
> 6435. Conversely at `p = 2001697` and `p = 2003681` the formula's ternary sum contributes
> nothing while the truth is inflated.

> **(ii) `X_p` measures the one coset that cannot contribute to any fibre.** The agents for
> the fibre at `σ(c₀)` are the ternary classes in the coset `c₀ + L_p`; `X_p` counts the
> ternary points in the coset of `0`, and the class `0` has weight 0, which is **even**, so
> `f_0 = 0`. The two cosets have the same expected occupancy `(3^m − 1)/p`, which is why
> the λ normalization is right on average, but they are different random variables at a
> given prime — and the data separates them cleanly.

Measured over the same 20 primes:

| quantity | mean | range |
|---|---|---|
| `λ = (3^16 − 1)/p` | 21.50 | 21.47–21.52 |
| `X_p` — ternary points in the coset of `0` | **30.40** | 0–128 |
| ternary classes in the coset `c₀ + L_p` | **27.85** | 6–87 |
| …of them **odd weight**, i.e. actually contributing `f > 0` | **10.80** | 3–26 |

The two coset counts track λ to within the same 1.3 factor, confirming the normalization —
but they are visibly different variables: at the seven primes with `X_p = 0` the coset
`c₀ + L_p` still holds 6 to 11 ternary classes. Note also that the coset occupancy carries
**no** orbit structure (values 6, 7, 8, 9, 9, 10, 11, 23, 26, …), unlike `X_p`, which is
always a multiple of 32 — see §4.1. The rotation maps the coset `c₀ + L_p` to a *different*
coset, so it inflates `X_p` and not the fibre.

**What survives of the audit.** The headline — *the doubling agents are class-level, not
subset-level, so `λ_rel ≈ (3^m − 1)/p` and not `2^{2m}/p`* — **survives**, because the
expected number of ternary classes colliding with `c₀` is exactly `(3^m − 1)/p` under the
uniform heuristic. §1's conclusion (`λ_rel = 2^{−52.6}` at the prize, the dissolution of
the prime-dependence dichotomy) is unaffected in order of magnitude. What does **not**
survive is the identification of the agents with `L_p ∩ {−1,0,1}^m`, and therefore any
diagnostic built on `X_p` — see §3.

**And a positive, at every prime measured.** Computing the fibre at **all `p ≈ 2×10⁶`
syndromes** exactly (one `bincount` over all `3^16 = 43,046,721` classes, checked to sum to
`C(32,17)`):

> **At all 20 primes the mod-`p` MAXIMUM fibre is attained at the characteristic-zero
> extremal syndrome `σ(c₀)`, and the inflation is only 1.0031× to 1.0802×.** No sporadic
> syndrome overtakes the comb class at this scale.

---

## 2. (b) THE λ AND m TRENDS — and m = 8 is repulsive for a reason that does not transfer

### 2.1 m = 8 is HEIGHT-limited, and that is a theorem

`Σ_u |σ_u(α)|² = m · Σ_i v_i² = m · wt(v)` over the `m` embeddings (for `2m` a power of
two, the cross terms cancel), so by AM–GM

> **`|N(α)| ≤ wt(v)^{m/2}` for every nonzero ternary `v`.**
> A relation needs `p | N(α)` with `N(α) ≠ 0`, hence **`wt(v) ≥ p^{2/m}`** and
> **`p ≤ m^{m/2}`**.

| `m` | ternary count `3^m − 1` | height cap `m^{m/2}` | regime |
|---|---|---|---|
| 8 | `6.56e3` | **`4.10e3`** | **HEIGHT-limited** |
| 16 | `4.31e7` | `4.29e9` | count-limited |
| 32 | `1.85e15` | `1.21e24` | count-limited |
| **128 (prize)** | `1.18e61` | `7.27e134` | count-limited, by `2^245` |

The crossover is `3^m` vs `m^{m/2}`, i.e. `m = 9`. Confirmed exhaustively: scanning **all
68 primes ≡ 1 mod 16 below the cap 4096**, relations exist only at
`p ∈ {17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881}`, and the sweep over
`[2000, 60000]` (718 primes) gives **`X_p = 0` at every single one**.

> **So the analysis note's parenthetical — "the `m = 8` total-repulsion regime is the
> prize's nearer analogue on this axis" — is backwards.** `m = 8` is repulsive because the
> archimedean height cap sits *below* the ternary count, a small-`m` artifact that the
> prize does not have: at `m = 128` the cap exceeds `p` by `2^245`. The prize is
> count-limited, so its toy analogue must be a count-limited `m` run *below* count
> criticality — which is `m = 16` at `λ < 1`, not `m = 8`.

**The prize's true toy analogue, run:** `m = 16`, `λ = 0.5` (`p ≈ 8.61×10⁷`), 40 primes.
`X_p = 0` at all 40 — and the orbit rate `λ/2m = 0.0156` predicts `0.625` orbits over the
40 primes, so `P(all zero) = e^{−0.625} = 0.535`. **Unremarkable, exactly as Poisson orbits
predict.** No anomaly on the count axis where the prize actually lives.

### 2.2 The λ trend at m = 16, and why the "clustering exponent" is not one

Naive-Poisson ratios `Σ_p X^{(k)} / Σ_p λ^k` at `m = 16`, 40 primes per regime:

| λ | k=1 | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|
| 0.5 | — (all zero) | — | — | — | — |
| 2.0 | 0.40 | 6.20 | 93.1 | 1,350 | 18,903 |
| 21.5 | 1.19 | 2.83 | 9.21 | 39.4 | 197 |
| 49.7 | 1.35 | 2.21 | 4.26 | 9.35 | 22.5 |

> **The naive ratio DECREASES with λ at every `k`.** That is the opposite of a clustering
> exponent and the immediate tell that the excess is a fixed multiplicity divided by λ, not
> a dependence. §4 identifies the multiplicity exactly.

---

## 3. (c) THE WORST PRIMES ARE SCATTERED, FULL-RANK AND CLOSURE-FREE

Top-10 `X_p` over all 2,563 primes `≡ 1 mod 32` in `[2×10⁶, 2.6×10⁶]` (mean `X = 19.54`,
max `X = 160`):

| p | X | orbits `X/2m` | rank `r` | `X/(3^r−1)` | `X/2^r` | supp min | supp mean | height floor `p^{2/m}` | sum-ternary % | disjoint % |
|---|---|---|---|---|---|---|---|---|---|---|
| 2444161 | 160 | 5 | **16** | 0.000004 | 0.0024 | 7 | 11.80 | 6.29 | 3.02 | 0.50 |
| 2004001 | 128 | 4 | **16** | 0.000003 | 0.0020 | 11 | 12.00 | 6.13 | 0.00 | 0.00 |
| 2032417 | 128 | 4 | **16** | 0.000003 | 0.0020 | 8 | 11.50 | 6.14 | 3.54 | 0.00 |
| 2042657 | 128 | 4 | **16** | 0.000003 | 0.0020 | 8 | 11.50 | 6.15 | 3.54 | 0.00 |
| 2313889 | 128 | 4 | **16** | 0.000003 | 0.0020 | 11 | 13.00 | 6.25 | 0.00 | 0.00 |
| 2016193 | 96 | 3 | **16** | 0.000002 | 0.0015 | 8 | 10.67 | 6.14 | 4.21 | 0.00 |
| 2035681 | 96 | 3 | **16** | 0.000002 | 0.0015 | 7 | 10.00 | 6.15 | 6.32 | 0.00 |
| 2042849 | 96 | 3 | **16** | 0.000002 | 0.0015 | 10 | 12.00 | 6.15 | 0.00 | 0.00 |
| 2080961 | 96 | 3 | **16** | 0.000002 | 0.0015 | 7 | 11.00 | 6.16 | 4.21 | 0.70 |
| 2083009 | 96 | 3 | **16** | 0.000002 | 0.0015 | 7 | 10.33 | 6.16 | 4.21 | 0.70 |

> ### VERDICT: SCATTERED. `X/(3^r − 1) ≈ 3×10⁻⁶`, not `≈ 1`.
> The rank is **full (`r = m = 16`) at every worst prime**, so `3^r − 1` is the entire
> ternary box and the closure-saturation ratio is meaningless-small. Support-disjoint pairs:
> **0–0.7%**. Pairs whose sum is even ternary: **0–6.3%**.

**Why the 242 law cannot fire, and it is the height bound again.** The clean configuration
of §3 needs five relations with **disjoint supports**. Measured mean support is **10.0–13.0
of 16 coordinates** — and it cannot be smaller, because `wt(v) ≥ p^{2/m} = 6.13–6.29` is
forced by the height bound. The measured minimum support is 7–11 against that floor of
≈6.2, so **the bound is nearly tight at the minimum and it forbids sparse relations
outright**. Five relations of support ≈12 in 16 coordinates cannot be pairwise disjoint;
they cannot even be pairwise sum-ternary more than 6% of the time.

> **`X_𝔭 ≥ 242` is therefore not a useful detector: its premise (disjointly supported
> generators) is empirically false at `m = 16`, and — by §1(ii) — `X_𝔭` is not the
> observable that governs fibre inflation in the first place.**

One bookkeeping correction to the diagnostic itself: in the raw output "closure %" and
"sum-ternary %" are **equal in every row**, and necessarily so — `L_p` is a lattice, so
`v + w ∈ L_p` automatically, and the only question is whether `v + w` is ternary. The
closure diagnostic measures support compatibility and nothing else.

---

## 4. (d) THE MOMENTS: IT IS THE ROTATION ORBIT, NOT THE ± PAIR

### 4.1 The structural fact, which is a theorem and not a model

If `v ∈ L_p` is ternary then so is its **twisted cyclic shift** `w`, with `w_{i+1} = v_i`
and `w_0 = −v_{m−1}`: multiplying `Σ v_i x^i ≡ 0` by `x` and using `x^m = −1` gives exactly
that. The shift generates a group of order `2m` acting on the ternary relations, and `−v`
is its `m`-th power — **so the ± pairing the brief proposes is a subgroup of index `m` in
the actual symmetry.**

> **Measured: `X_p` is divisible by `2m` at 100% of primes in every sweep** — 718 primes at
> `m = 8`, 160 primes at `m = 16` across four λ regimes, and the `m = 32` runs. Observed
> values at `m = 16` are exactly `0, 32, 64, 96, 128, 160`. The action is free in every case
> measured.

### 4.2 Four models, same mean, against the measurement

**On the brief's own sweep** — all **2,563** primes `≡ 1 mod 32` in `[2×10⁶, 2.6×10⁶]`,
which reproduces the reported ratios to the digit (naive `2.43 / 6.75 / 22.88 / 94.20`
against the brief's `2.4 / 6.8 / 22.9 / 94`):

| model | definition | k=1 | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|---|
| **A** naive Poisson | `X ~ Poisson(λ)` | 1.04 | 2.43 | 6.75 | 22.88 | **94.20** |
| **B** ± pairs | `X = 2Y`, `Y ~ Poisson(λ/2)` | 1.04 | 2.31 | 5.83 | 17.31 | 60.37 |
| **C** closure-saturated | `X = 3^R − 1`, `R ~ Poisson(ν)` | 1.04 | 0.01 | 0.00 | 0.00 | 0.00 |
| **D** rotation orbits | `X = 2m·Z`, `Z ~ Poisson(λ/2m)` | **1.04** | **0.92** | **0.80** | **0.70** | **0.64** |

> **The `k = 5` ratio goes from 94.20 to 0.64 when the orbit is divided out.** The ± pairing
> alone takes it only to 60.37 — it is 1/16th of the symmetry and it removes about a third
> of the excess. The closure model over-predicts by fifty orders of magnitude.

The same picture at fixed λ with 40 primes per regime: at `λ ≈ 49.7` the ratios are
A `1.35 / 2.21 / 4.26 / 9.35 / 22.45`, B `1.35 / 2.16 / 4.02 / 8.33 / 18.59`,
**D `1.35 / 1.36 / 1.31 / 1.23 / 1.10`**; at `λ ≈ 21.5`,
A `1.19 / 2.83 / 9.21 / 39.4 / 197` against **D `1.19 / 1.16 / 1.25 / 1.47 / 1.74`**.

> ### VERDICT: MODEL D. The "clustering" is orbit multiplicity, essentially in full.
> Naive Poisson is wrong by a factor growing like `(2m/λ)^{k−1}`; the ± pairing (block 2
> out of a true block of 32) removes about a third of the excess; the closure model
> over-predicts by fifty orders of magnitude. **Dividing out the `2m`-orbit leaves a
> residual between 0.64 and 1.7, roughly flat in `k`** — the orbit counts `Z` are Poisson to
> within a small constant.
>
> **And on the largest sweep the residual runs slightly BELOW one and decreasing in `k`
> (1.04, 0.92, 0.80, 0.70, 0.64).** That is mild *sub*-Poisson behaviour between distinct
> orbits — repulsion, not clustering — which is a stronger form of the independence the
> `r ≥ 3` patterns need than the architecture assumes. Stated as an observation at one
> `(m, λ)` window, not as a law.

**And the closed form matches the brief's own numbers with nothing fitted.** For
`X = b·Z`, `Z ~ Poisson(λ/b)`:

  `E[X^{(2)}] = λ² + (b−1)λ`,  `E[X^{(3)}] = λ³ + 3(b−1)λ² + (b−1)(b−2)λ`, …

so the naive-Poisson `k = 2` ratio is **`1 + (2m−1)/λ`**. At `m = 16`, `λ = 21.5`:
**`1 + 31/21.5 = 2.44`**, against the brief's reported measured **2.4**. The `k = 3`
prediction `1 + 93/λ + 930/λ² = 7.34` sits against the reported 6.8.

> **So yes — and more strongly than the brief hoped: the clustering is not "mostly the
> trivial pairing", it is ENTIRELY the trivial ORBIT, of which the pairing is 1/16th.**
> There is no measured evidence of genuine dependence between distinct relation orbits;
> on the largest sweep there is measured evidence of mild repulsion between them.

### 4.3 Why the block is `2m` and not `2` — and what that does to the audit's arithmetic

`L_p` is not a generic lattice: it is the **ideal lattice** of a prime `𝔭` above `p` in
`Z[ζ_{2m}]`, written in the power basis. Multiplication by `ζ` preserves `𝔭` because `𝔭` is
an **ideal**, and it is an isometry in the canonical embedding — so the unit subgroup
`⟨ζ⟩ ≅ μ_{2m}` acts on the short vectors. The `±` pairing is the subgroup `⟨ζ^m⟩ = {±1}`.

This lands exactly on the scanner's addendum (§5b of the analysis note): Södergren's
random-lattice short-vector process has **intensity ½**, and the note records that *"the ½
is the antipodal pairing"*. That is correct for a **generic** lattice. For an **ideal**
lattice the automorphism group is `2m` times larger, so:

> **Rogers/Södergren must be corrected by `2m`, not by `2`, before any transfer to the thin
> family `{L_𝔭}`.** The measured intensity here is `λ/2m`, not `λ/2`, at every `m` and every
> λ tested. Any Rogers-type transfer that imports the `½` unchanged will be off by a factor
> `m` in the first moment of the orbit process and by `m^{k−1}` at the `k`-th.

**What this does, and does not do, to §1's arithmetic.** The `2m` factor applies to `X_p`
(points of `L_p` itself), **not** to the occupancy of `c₀ + L_p`, because the rotation moves
that coset elsewhere — measured above, and visible in the raw data as the absence of any
`32 |` pattern in the coset counts. So:

- `P[X_𝔭 > 0]` at the prize is `λ/2m = 2^{−52.6}/256 = 2^{−60.6}`, **8 bits smaller** than
  the note's `2^{−52.6}`;
- but `P[the extremal fibre is inflated at all]` keeps the note's `λ ≈ 2^{−52.6}`, because
  that is a coset-occupancy question and carries no orbit factor.

§1's headline conclusion is therefore **unaffected**; only the `X_𝔭`-based diagnostic moves,
and it moves in the direction of "even rarer".

### 4.4 m = 32, and an honest not-done

`m = 32` (`μ_64`) is reachable by meet-in-the-middle over `3^16 = 43,046,721` half-sums per
side (~20–25 s and ~1.8 GB per prime). Two regimes were queued.

- **`λ ≈ 2`, the briefed one, 20 primes** (`p ≈ 9.265×10^14`): `X_p = 0` at **all 20**, and
  the divisibility law holds at the new `m` — `2m = 64` divides `X_p` at 20/20 (trivially,
  since all are zero). This is a **null, and an expected one**: the orbit rate is
  `λ/2m = 1/32`, so 20 primes buy `0.625` expected orbits and `P(all zero) = 0.535`. The
  briefed λ was chosen on the naive count, and on the orbit count it has no power.
- **`λ ≈ 64`, 30 primes** (orbit rate ≈ 1 per prime — the regime where the model can
  actually be tested at `m = 32`): **NOT COMPLETED WITHIN BUDGET.** 30 primes did not
  finish inside the 3400 s cap while sharing the machine. A stated omission, not a silent
  cap; it is the obvious next run and it is ~15 minutes of dedicated CPU.

So the `m`-trend of the orbit law rests on `m = 8` (718 primes), `m = 16` (2,563 + 160
primes across four λ) and the divisibility check at `m = 32` (20 primes). The *moment*
comparison at `m = 32` is not claimed.

---

## 5. What contradicts the analysis note

Listed plainly, because the brief asked for this above everything else.

1. **§1's exactness claim is false.** *"The fibre at the extremal sum is exactly
   `Σ_{v ∈ Rel_𝔭} f_{c₀+v}`"* — 0/20 primes, 1.4% short. The agents' differences are
   quinary, not ternary.
2. **§1's agent identification is false, and `X_𝔭` is the wrong observable.** Fibre
   inflation occurs at primes with `X_p = 0` (7 of 20). The inflating classes live in the
   coset `c₀ + L_p`; `X_p` counts the coset of `0`, whose own class has `f_0 = 0`.
   *(The λ normalization headline survives — both cosets have mean occupancy
   `(3^m−1)/p` — so §1's `2^{−52.6}` and the dissolution of the dichotomy stand.)*
3. **§3's closure detector rests on a false premise.** Relations are dense (support
   10–13 of 16), forced dense by `wt ≥ p^{2/m}`; disjointness is 0–0.7%; the measured
   saturation ratio is `3×10⁻⁶`, not `≈1`. Exceptional configurations at this scale do
   **not** announce themselves as closure-saturated — they are scattered and full-rank.
4. **§1's parenthetical on which toy `m` models the prize is backwards.** `m = 8` is
   height-limited (`m^{m/2} = 4096 < 3^8`), an artifact absent at `m = 128` where the
   height cap exceeds `p` by `2^245`. The prize's analogue on the count axis is `m = 16`
   below count-criticality — measured at `λ = 0.5`, and it behaves like Poisson orbits with
   no anomaly.
5. **A model the note does not consider is the one that fits.** The `2m` rotation orbit is
   a theorem about `L_p` (from `x^m = −1`, i.e. `L_p` is an IDEAL lattice and `⟨ζ⟩` acts on
   it), it accounts for essentially all of the measured super-Poisson behaviour, and it
   reproduces the brief's own `k = 2` ratio of 2.4 as `1 + (2m−1)/λ` with nothing fitted.
6. **§5b imports Södergren's `½` unchanged, and it must not be.** The addendum records that
   the random-lattice short-vector process has intensity `½` and that *"the ½ is the
   antipodal pairing"* — true for a **generic** lattice. `{L_𝔭}` is a family of **ideal**
   lattices whose automorphism group contains `μ_{2m}`, so the intensity is `1/2m`. Measured
   at every `m` and every λ tested. **Rogers/Södergren must be corrected by `2m`, not by
   `2`, before transfer to the thin family** — a factor `m` at the first moment and
   `m^{k−1}` at the `k`-th, i.e. `2^{7(k−1)}` at the prize.

**What is confirmed.** The λ normalization is class-level (2 above); the reduced-instance
class decomposition is exact (verified against brute force); and at every prime measured
the characteristic-zero extremal class remains the mod-`p` maximum, with inflation under
1.09×.

---

## 6. Standing

**BIT-GAIN 0.0000.** No bound on `Λ_max`, no movement in `δ*`, no route minted. Every cell
is `m ≤ 32` and `p ≤ 10^{15}`; the prize is `m = 128`, `p ≈ 2^{255.5}`, and nothing here is
claimed to transfer except the two statements that are theorems rather than measurements
(the AM–GM height cap `|N(α)| ≤ wt^{m/2}`, and the `2m` rotation orbit).

**Owned.** Four exact measurements against the analysis note's four delegations, each
verified against brute force before use; one refuted exactness claim with its mechanism
named; one misidentified observable; one detector whose premise is empirically false; one
backwards analogy corrected with the theorem that corrects it; and one generative model,
absent from the note, that fits the data flat in `k` and reproduces the note's own reported
ratio from first principles.

**Not claimed.** Nothing about `m` between 32 and 128. The residual factor 1.1–1.7 in model
D is unexplained — it is small, it does not grow with `k`, and it may be the Rogers
sublattice correction the note anticipated, but I have not computed Rogers' terms and do
not claim it.
