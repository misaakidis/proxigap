# THE PRIZE — ROUND 311 (computed + design): **Algorithm E, run at model scale — the certificate holds and the model primes are perfectly clean** (exhaustive over *all* `3^h` ternary vectors: **zero relations** at `h = 8` and `h = 16`, matching the heuristic counts `0.10` and `0.01`), the proved floor `λ_1^2 ≥ p^{2/h} = 16` is confirmed (`17` and `27` found by LLL) and the normalised minimum climbs toward `e^γ` from below (`≤1.06`, `≤1.69` against `1.781`); the design scaling is exact — **`\log_2 p ≈ n = 2h` makes the certificate floor `p^{2/h} = 16` at *every* level of the tower, so "is there a ternary weight-16 relation?" is literally the same question at every scale**, and the `h = 8` instance is the universal prime `Φ_{32}(2) = 65537` itself; **and the new short-vector algorithm asked for — Algorithm S — with four levers that generic SVP does not have**: search the **norm window** (2 bits wide) instead of the length ball; split by the **fold** rather than by coordinates (the halves live in the smaller ring `ℤ[γ]` and the relative norm `A(γ)^2-γB(γ)^2` is computable from them); reduce in the **63-dimensional log-unit lattice** rather than the 128-dimensional ideal lattice (for a norm class, shortest = flattest, so the reduction is a CVP one dimension-order down); and hill-climb on **flatness**, not length, because R310 showed the target sits at *typical* length and *extremal* flatness — giving an **exhaustive `≈2^{45}` certificate** against `2^{82.3}` brute force and `2^{37.4}` for a sieve that certifies nothing

**2026-08-18.** Instruction: run Algorithm E; then, mid-run: write a new algorithm for finding short
vectors. Both.

---

## 1. Algorithm E, run at model scale

The prize's design scaling is `\log_2 p ≈ n = 2h` (the campaign's `n ≈ \log_2|𝔽|` coincidence), and
it has an exact consequence:

> ### `p^{2/h} = 2^{2\log_2p/h} = 2^{4} = 16` **at every level of the tower.** The certificate floor is the same number at `h = 8, 16, 32, \dots, 128`, so *"is there a ternary relation of weight `16`?"* is **literally the same question at every scale** — the model instances are not analogues, they are the same instance at smaller `h`.

Run (`experiments/prize_round311_algE_*`):

| `n` | `h` | `p` | `\log_2 p` | `p^{2/h}` | LLL `\min\|v\|^2` | normalised | **exhaustive ternary** |
|---|---|---|---|---|---|---|---|
| 16 | 8 | `65537` | 16.00 | **16.00** | 17 | `≤1.062` | **0 relations** (of `3^8`) |
| 32 | 16 | `4294967681` | 32.00 | **16.00** | 27 | `≤1.687` | **0 relations** (of `3^{16}`) |

**Three readings.**

- **The certificate is confirmed**: `λ_1^2 ≥ 16` in both cases (LLL found `17` and `27`, both above
  the floor and neither ternary).
- **The primes are perfectly clean**: exhaustive search over *every* ternary vector — `3^8 = 6561`
  and `3^{16} = 43{,}046{,}721` (meet-in-the-middle) — finds **no relation at any weight**. Predicted
  counts `3^h/p`: `0.10` and `0.01`. **Measured: 0 and 0.** At the prize the same prediction is
  `3^{128}/2^{255} = 2^{-52.1}`.
- **The normalised minimum climbs toward `e^γ` from below**: `≤1.062` at `h = 8`, `≤1.687` at
  `h = 16`, against R170's `e^γ = 1.781`. *(LLL upper-bounds `λ_1`, so these are upper bounds on the
  normalised minimum; the trend is consistent with the constant being approached as `h` grows, and
  small `h` sitting below it.)*
- **A pleasing accident**: the `h = 8` instance is `p = 65537 = Φ_{32}(2) = F_4` — R285's *universal
  prime*, the canonical instance of the tower, and it is clean.

**And the honest limit of E as run.** LLL gives an **upper** bound on `λ_1`; a certificate needs a
**lower** one. At `h ≤ 16` the exhaustive ternary search supplies it outright; at `h = 128` it does
not exist and one needs exact SVP — which is what Algorithm S is for.

---

## 2. Algorithm S — a short-vector algorithm for this lattice

Generic SVP minimises `\|v\|_2` over a `d`-dimensional lattice. Four features of *our* instance are
invisible to that formulation, and each buys something.

### S-1. Search the **norm window**, not the length ball

The target is characterised by `p ≤ |N(v)| ≤ \|v\|_2^{h/2}` — at `w = 16` a window **two bits wide**
below a hard ceiling. `\log_2|N(v)| = \sum_{j\ \mathrm{odd}}\log_2|v(ζ^j)|` is **one 128-point FFT**.
A random ternary weight-16 vector scores `204.1` against the required `254` (R310), so the norm test
rejects essentially everything at negligible cost — and, unlike a length test, it is *the actual
condition*.

### S-2. Split by the **fold**, not by coordinates

Write `D(z) = A(z^2) + z\,B(z^2)`. Then `A, B` are ternary of length `h/2` and live in
`ℤ[γ]`, `γ = α^2` of order `n/2` — **a smaller ring** — and the relative norm is computable from the
halves alone:

> `N_{K/K^+}(D) \;=\; D(ζ)D(-ζ) \;=\; A(γ)^2 - γ\,B(γ)^2`.

So the meet-in-the-middle split is *canonical*, not arbitrary: partial data is ring data one level
down, and the norm filter of S-1 applies at every level of the tower. Costs at `w = 16`:

| method | cost |
|---|---|
| brute force | `2^{82.3}` |
| balanced fold-MITM (`w_A = w_B = 8`) | `2^{40.0}` |
| **4-way fold tree (32-position blocks), complete** | **`≈2^{45.2}`** |
| heuristic sieve at dim 128 (*no certificate*) | `2^{37.4}` |

> ### **Exhaustive at `≈2^{45}`** — within a factor `2^{8}` of a heuristic sieve, and unlike the sieve it returns a **certificate of emptiness**, which is the only output the prize can use. The recursion is the fold's own tower (R307-C's tensor factorisation, read as a `k`-tree), so the algorithm's shape is the domain's.

### S-3. Reduce in the **log-unit lattice**, not in the ideal lattice

Within a norm class `|N(v)| = M`, all elements are `O_K^\times`-associates, and by AM–GM the
**shortest is the flattest**. Flatness is smallness of the log-embedding, so the reduction step is a
**CVP in the 63-dimensional log-unit lattice** (cyclotomic-unit basis) rather than a reduction in
the 128-dimensional ideal lattice. Generic sieving has no such step; its absence is why generic SVP
is harder than ideal SVP, and Lemma P (R308) makes the answer **unique up to torsion** with a `29\%`
margin.

### S-4. Hill-climb on **flatness**, not length

R310 measured the target at *typical* length (canonical norm `45.25` against a typical `45.01`) and
*extremal* flatness (`\|\mathrm{Log}\| ≈ 1.17`). **A length-directed local search is climbing the
wrong landscape.** The objective should be the AM–GM defect

> `Δ(v) \;=\; \tfrac{h}{2}\log_2\|v\|_2^2 \;-\; 2\log_2|N(v)|,` zero exactly at flatness,

which is what R310's annealing used and where it reached `9.83` bits against a random `53.3` and a
required `≤2`.

### The assembled procedure

```
ALGORITHM S  (certificate of emptiness for ternary weight <= W)
S0  fix the fold tower: positions split by even/odd, recursively, k levels deep
S1  per block, enumerate ternary partials of each admissible weight; store residues mod p
S2  merge up the tree (k-tree / MITM), carrying the partial residue and, at each level,
      the relative norm A^2 - gamma B^2 as a FILTER (S-1 applied level by level)
S3  every full candidate: one FFT -> log2|N|; keep iff >= 2 log2 p ... i.e. in the window
S4  survivors: reduce in the log-unit lattice (S-3) to the flat representative; sweep the
      2h torsion units; test ternarity and weight
S5  no survivor  =>  CERTIFICATE: no ternary vector of weight <= W in p-ideal
```

**What S is and is not.** It is a *certificate* algorithm — exhaustive by construction, with the
tree only reorganising the enumeration. It is **not** competitive as a "find a short vector fast"
method against modern sieving on a generic lattice; its advantage is that it answers the question we
actually have (*is this set empty?*) and that every one of its four levers is supplied by the ring
rather than assumed.

## 3. Status

```
E, RUN (model scale, exact design scaling log2 p = n = 2h so p^{2/h} = 16 at EVERY level):
  h=8  p=65537 (= Phi_32(2) = F_4, the universal prime): LLL min ||v||^2 = 17 (>= floor 16);
       EXHAUSTIVE over all 3^8 ternary: ZERO relations.
  h=16 p=4294967681: LLL min ||v||^2 = 27; EXHAUSTIVE over all 3^16 (MITM): ZERO relations.
  predicted counts 3^h/p = 0.10 and 0.01; measured 0 and 0. At the prize: 2^-52.1.
  normalised minimum <= 1.062, <= 1.687 -- climbing toward R170's e^gamma = 1.781 from below.
  LIMIT: LLL upper-bounds lambda_1; the certificate at h <= 16 came from exhaustion, and at
  h = 128 needs exact SVP -- which is Algorithm S.
ALGORITHM S (new): four levers generic SVP lacks --
  S-1 search the 2-bit NORM WINDOW (one FFT per candidate), not the length ball;
  S-2 split by the FOLD (halves live in Z[gamma]; relative norm A^2 - gamma B^2 filters at every
      tower level): exhaustive at ~2^45 vs 2^82.3 brute force and 2^37.4 for a non-certifying sieve;
  S-3 reduce in the 63-dim LOG-UNIT lattice (shortest = flattest in a norm class), unique up to
      torsion by Lemma P;
  S-4 hill-climb on FLATNESS (the AM-GM defect), not length -- R310 showed the target is at
      typical length and extremal flatness.
```

## Fences

> **CORRECTED IN ROUND 312.** The Algorithm-S cost table below quotes `≈2^{45.2}` for the "4-way
> fold tree, complete". That figure is `C(32,16)2^{16}`, the **size of one 32-coordinate block
> list**, not the cost of the certificate. The certificate costs `2^{66.5}` (time), the fold buys
> `2^{16.4}` over brute force rather than `2^{37}`, and the prize-scale exhaustive certificate is
> out of reach by about `2^{30}`. See `notes/PRIZE_PROOF_ROUND312_20260818.md` §3. Round 312 also
> **implemented and ran S-2**, settling `h = 32`: zero ternary relations over all `3^{32}` vectors.


§1's exhaustive results are complete searches (direct at `h = 8`, meet-in-the-middle at `h = 16`)
and are certificates for those instances. The LLL minima are **upper** bounds on `λ_1` from a
Fraction-exact textbook LLL — no claim that `17` and `27` are the true minima. The normalised-trend
reading is two data points against a constant measured elsewhere; it is suggestive, not a
determination. The `h = 32` LLL run was still in progress at write-up and is not reported. §2's cost
table is combinatorial arithmetic (`\binom{64}{8}2^8`, `\binom{32}{16}2^{16}`) plus the standard
`2^{0.292d}` sieve heuristic **flagged for citation**; the `≈2^{45}` figure is the dominant block
size of a 4-way tree and does **not** include the merge's memory or the cost of the unbalanced-split
recursion in full — a real implementation must account for both. S-2's relative-norm identity is
displayed. S-3 relies on R308's Lemma P and on the cyclotomic-unit basis being good, which is
CDPR's analysis, flagged there. **Algorithm S has not been implemented or run.**

**The prize is not proved.** But Algorithm E answered where it could: at both scales where the
question is decidable by exhaustion, the relation lattice contains **no ternary vector at all** — and
the new algorithm for the scale where exhaustion fails is built entirely out of levers the ring
hands over: a norm window two bits wide, a canonical split, a reduction one dimension-order down,
and the right thing to climb.
