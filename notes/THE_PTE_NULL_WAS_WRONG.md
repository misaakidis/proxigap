# The PTE null was wrong — the excess is the **syndrome variance**, and the syndrome variance is **Weyl mass**

*2026-07-27. This note closes the non-block-PTE side-quest by doing what should have been done at the
start: deriving the null instead of assuming it. The uniform-syndrome null used throughout
`notes/DECODING_THE_NONBLOCK_PTE_FAMILY.md` is **provably a strict lower bound**, and the exact
correction term is a Weyl-sum functional of the very object the milestone is about. Scripts:*
`experiments/pte_excess_is_weyl_mass.py`, `experiments/pte_syndrome_variance.py`,
`experiments/nonblock_pte_cross_prime.py`.

---

## 0. The chain, in the order it was actually walked

| step | claim | verdict |
|---|---|---|
| 1 | non-block disjoint PTE pairs at `8/14` window primes vs a uniform null of `1.34` | `[MEASURED]` |
| 2 | so it is a **construction** | **wrong** — the pairs at different primes are different objects (§3) |
| 3 | so it is a **conditional family**, present iff `p` satisfies some arithmetic condition | **wrong** — §4 |
| 4 | the **null** was wrong; the excess is forced, exact, and equal to the syndrome variance | `[THM]` §1–2 |

Steps 2 and 3 were both theories advanced before the derivation that tests them. Step 4 is the
derivation. It takes half a page and it dissolves the question.

## 1. `[THM]` The exact identity

Fix `n, w, a`. For `ξ ∈ F_p^w` put

```text
   Q_ξ(x) = Σ_{r=1}^{w} ξ_r x^r ,      ε_ξ(x) = e_p(Q_ξ(x))   for x ∈ μ_n ,
   E_a(ξ) := e_a( ε_ξ(x) : x ∈ μ_n )        the a-th elementary symmetric function.
```

For an `a`-subset `A ⊂ μ_n` write `p_r(A) = Σ_{x∈A} x^r`. Then

```text
   Σ_{|A|=a} e_p( Σ_r ξ_r p_r(A) )  =  Σ_{|A|=a} ∏_{x∈A} ε_ξ(x)  =  E_a(ξ) ,
```

so orthogonality over `ξ ∈ F_p^w` gives, with `R_a := #{ordered (A,B) : p_r(A)=p_r(B), r=1..w}`,

> ### `(1)`   `R_a  =  p^{−w} · Σ_{ξ ∈ F_p^w} |E_a(ξ)|²`   — **exact**

and, splitting off `ξ = 0` where every `ε` is `1` and `E_a(0) = C(n,a)`,

> ### `(2)`   `R_a  =  C(n,a)²/p^w  +  p^{−w} Σ_{ξ ≠ 0} |E_a(ξ)|²`

**Verified**, two independent routes (subset enumeration vs. the `ξ`-sum), at `n=12, w=2, a=4,
p=37`: both give `R_a = 597`, integer agreement, difference `0.000e+00`.

### 1.1 Two consequences, neither of them guessed

**(a) The uniform null is a strict lower bound.** The second term of `(2)` is a sum of
non-negative terms. Equivalently and more transparently: `R_a = Σ_s N(s)²` where `N(s)` counts
`a`-subsets with syndrome `s`, and by Cauchy–Schwarz *any* non-uniformity of the syndrome
distribution **increases** collisions. So

```text
   R_a  ≥  C(n,a)² / p^w      always,   with equality iff the syndrome distribution is exactly flat.
```

**An observed surplus of PTE solutions over the random-syndrome count is therefore not evidence of
anything. It is forced.** Every PTE census in this corpus has been compared against a null that is
provably too small.

**(b) The excess is a Weyl functional — the same Weyl sums as the milestone.** Newton's identities
give `a·E_a = Σ_{j=1}^{a} (−1)^{j−1} E_{a−j} · p_j` with power sums

```text
   p_j(ξ) = Σ_{x∈μ_n} ε_ξ(x)^j = Σ_{x∈μ_n} e_p( Q_{jξ}(x) ) = P(jξ) ,
```

where `P` is **the** Weyl sum over `μ_n` whose large values `Λ_max`, `R₃` and `Conj:SA` are about. So
`E_a(ξ)` is an explicit polynomial in `P(ξ), P(2ξ), …, P(aξ)` — the Weyl sums along the line through
`ξ`. **Verified**: `E_a` rebuilt from `P(ξ),…,P(aξ)` alone agrees with the direct product to
`5.0×10⁻¹⁴` over 200 random `ξ`.

> ### `[FINDING]` `PTE.EXCESS.IS.WEYL`
> The PTE side-quest and the main object are **one object**. The PTE excess over the uniform null
> *is* a measurement of the non-randomness of `P` on `μ_n`. There was never a separate "second
> family" question to answer — the surplus is the milestone's own object seen from the other side.

## 2. `[MEASURED]` What `p → ∞` actually does: the count tends to the BLOCKS

At fixed `(n,w,a)` the uniform null `C(n,a)²/p^w → 0`, so `(2)` says the limit of `R_a` is carried
entirely by the excess term. Measured at `n=12, w=2, a=4` over thirteen primes:

```text
      p     R_a (true)     uniform null     excess     excess/null    M(A≠B)   M_disjoint
     37          597          178.98        418.02          2.34         51        15
     61          573           65.85        507.15          7.70         39         3
     73          573           45.98        527.02         11.46         39         3
     97          573           26.04        546.96         21.00         39         3
    109          573           20.62        552.38         26.78         39         3
    157          573            9.94        563.06         56.64         39         3
    181 … 349    573        7.48 … 2.01   565.5 … 571.0   75.6 … 283.8    39         3
```

`R_a` is **constant at 573 for every prime `p ≥ 61`** — thirteen primes, `p` up to `349`, no drift.
The uniform null falls by a factor `33` across that range and predicts nothing.

### 2.1 And the stable set is exactly the block family

Intersecting the solution sets across eight primes leaves `39` pairs present at all of them, of which
exactly **`3` are disjoint**:

```text
   A = {0,3,6,9}   B = {1,4,7,10}
   A = {0,3,6,9}   B = {2,5,8,11}
   A = {1,4,7,10}  B = {2,5,8,11}
```

These are the cosets of `μ_4 ⊂ μ_12` — and `d₀ = 4` is the least power of two exceeding `w = 2`,
`B = n/d₀ = 3`, `C(B,2) = 3`. **The identity regime is the block construction, exactly, with the
corpus's own `C(B,2)` count.** (The other `36` stable pairs are non-disjoint.)

> ### `[FINDING]` `PTE.IDENTITY.REGIME`
> `R_a(p)` stabilises past a threshold in `p` to the number of PTE identities in `Z[ζ_n]`, and among
> **disjoint** pairs those identities are precisely the blocks. So the slogan *"the blocks are the
> only structured family"* is **true as a statement about the `p → ∞` limit**, and the corpus's
> `C(B,2)` is that limit. What it was never a statement about is finite `p`.

## 3. `[MEASURED]` The `n = 32` solutions are accidents — and each belongs to one prime only

Two tests, both with their nulls fixed first.

**Test A — same object across primes?** The intrinsic object is a pair of subsets of `μ_n`; exponent
coordinates are defined only up to the **affine group** `i ↦ u·i + t` (`PTE.AFFINE.SYMMETRY`).
Comparing affine-canonical representatives, the null is a birthday collision among
`C(32,10)·C(22,10)/512 ≈ 8×10¹⁰` classes, i.e. `≈3×10⁻¹⁰` — any coincidence would be decisive.

```text
   1153   [0,1,2,4,5,6,9,13,14,26] | [10,15,16,18,19,20,22,23,27,30]
   1217   [0,1,2,4,5,8,10,13,25,28] | [3,11,12,16,18,20,23,24,26,31]
   1249   [0,1,2,3,4,6,13,15,17,29] | [9,10,12,16,18,21,22,24,28,30]
   1409   [0,1,2,4,5,16,17,18,20,21] | [3,9,10,13,15,19,25,26,29,31]
   2273   [0,1,2,4,5,6,9,12,13,16] | [3,8,10,11,15,19,23,28,30,31]
   2593   [0,1,2,3,6,12,15,21,22,26] | [5,8,9,16,20,25,27,28,29,31]
   2689   [0,1,2,3,4,9,12,16,19,21] | [8,10,11,13,17,18,25,27,28,30]
```

**Seven distinct affine classes at seven primes. No coincidence.** (`p=1889` was OOM-killed and is
not needed for the verdict.)

**Test B — is any of them a cyclotomic identity?** An identity in `Z[ζ_32]` solves at *every*
`p ≡ 1 mod 32`; an accident passes an unrelated prime with probability `≈ p^{−4} ≈ 10^{−13}`. Taking
each solution and testing it (over all `16` relabellings `i ↦ ui`) at all fourteen primes:

```text
    found at |  1153  1217  1249  1409  1601  1697  1889  2017  2081  2113  2273  2593  2657  2689
        1153 |  yes    .     .     .     .     .     .     .     .     .     .     .     .     .
        1217 |   .    yes    .     .     .     .     .     .     .     .     .     .     .     .
        1249 |   .     .    yes    .     .     .     .     .     .     .     .     .     .     .
        1409 |   .     .     .    yes    .     .     .     .     .     .     .     .     .     .
```

Perfectly diagonal. **Every solution belongs to exactly one prime.**

### 3.1 Why the identity regime is empty here, derived

`d₀ = 8` and `B = 4` at `n=32, w=4`, so a block-generated set is a union of full residue classes mod
`4`, each of size `8`. At `a = 10` that is impossible — `10` is not a multiple of `8`. Hence:

* the identity regime at `(n,w,a) = (32,4,10)` is **empty**, so `R_a → 0` and every solution seen at
  `p ≈ 10³` is an accident;
* and the `blockgen` filter in `decode_nonblock_pte.py` is **vacuous at `a=10`** — it can never fire,
  so "non-block disjoint pair" there means simply "disjoint pair". The block family lives at `a = 8`.

## 4. `[FINDING]` So what was the `8/14`?

Given §3, the solutions are accidents, so the uniform null *should* have applied — and it gave `1.34`
against `8` observed. By `(2)` the resolution is not an arithmetic condition on `p` but the size of
the syndrome variance, which is exactly what `experiments/pte_syndrome_variance.py` measures at the
deployed `n=32, w=4, a=10` without ever forming the `p⁴` grid: `Σ_s N(s)²` straight off the census
sort. `[RESULT: see §4.1]`

The reading to hold in the meantime, and the reason the "conditional family" story is dead
regardless of the number:

* a conditional family requires a **family** — a structure shared across the primes where it appears.
  §3 shows there is none: seven distinct objects, each living at one prime.
* the only thing shared across those primes is a *rate*, and `(2)` says the rate is the syndrome
  variance, which is a property of `μ_n` and `w` — **not** of `p`.

### 4.1 `[PENDING]` The inflation factor

`M/M_null` at each of the fourteen primes, including the six with no disjoint pair. If it is a smooth
factor of the same size everywhere, `8/14` is ordinary fluctuation around a correctly normalised
mean and nothing is left to explain. If it spikes at exactly the eight, it is not.

## 5. What this does and does not do to the milestone

**Does not** move `Λ_max`. `w=4` at `n=32` is `γ = 1/8`, the strip **edge**; `w=5,6,7` show zero
disjoint pairs; `Λ_max = Λ₀^gen` was measured at all `32` points including `w=4`; and per `MILE.PTE`
the milestone is about **accumulation** (four or more members on one syndrome), not existence.

**Does** three things:

1. **Corrects the null for every PTE census in the corpus.** `(2)` replaces `C(n,a)²/p^w`, which is
   provably too small. Any past "surprising surplus" needs re-reading against it.
2. **Proves the block slogan in the right regime and disproves it in the wrong one.** The blocks are
   exactly the `p → ∞` identity regime (`§2.1`, verified at `n=12`); at finite `p` there are always
   accidents on top, and their number is `(2)`'s second term.
3. **Identifies the accident rate with the milestone's own object.** By `1.1(b)` the excess is a
   polynomial in `P(ξ), P(2ξ), …, P(aξ)`. Bounding the PTE surplus and bounding the large values of
   `P` are the same problem — which is why the side-quest could never have been settled on its own
   terms, and why `Conj:SA`-type input is what it needs.

| claim | tag |
|---|---|
| `R_a = p^{−w} Σ_ξ \|E_a(ξ)\|²` | **[THM]** — verified exactly, two routes |
| the uniform null `C(n,a)²/p^w` is a strict lower bound on `R_a` | **[THM]** — Cauchy–Schwarz |
| `E_a(ξ)` is a polynomial in `P(ξ),…,P(aξ)` | **[THM]** — Newton; verified to `5×10⁻¹⁴` |
| `R_a(p)` stabilises past a threshold to the count of `Z[ζ_n]` identities | **[MEASURED]** `n=12`, 13 primes |
| among disjoint pairs that stable set is exactly the blocks, `C(B,2)` of them | **[MEASURED]** `n=12` |
| the `n=32,w=4,a=10` solutions are 7 distinct affine classes, each valid at one prime only | **[MEASURED]** |
| the identity regime at `(32,4,10)` is empty, since `8 ∤ 10` | **[DERIV]** |
| `blockgen` is vacuous at `a=10`; the block family lives at `a=8` | **[DERIV]** |
| the `8/14` is a **conditional family** | **[FALSE]** — no structure is shared across the primes |
| any of this moves `Λ_max` | **[FALSE]** — strip edge, no accumulation |

## 6. `[METHOD]` The rule this makes concrete

`METHOD.NULL.FIRST` said *compute the null before looking at the observable*. This note sharpens it:

> **Deriving the null is not the same as assuming one.** "Uniform syndromes" was an assumption
> dressed as a derivation, and it was wrong in a *provable direction* — Cauchy–Schwarz says it can
> only be too small. Three successive verdicts (sporadic → construction → conditional family) were
> all attempts to explain a discrepancy that existed only because the baseline was mis-derived.
>
> The check that would have caught it in one line: **is my null an equality or an inequality?**
> If the "expected value" is really a lower bound, an excess is not a finding.
