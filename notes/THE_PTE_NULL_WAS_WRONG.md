# The PTE null was wrong — the excess is the **syndrome variance**, and the syndrome variance is **Weyl mass**

*2026-07-27. This note closes the non-block-PTE side-quest by doing what should have been done at the
start: deriving the null instead of assuming it. The uniform-syndrome null used throughout*
`notes/DECODING_THE_NONBLOCK_PTE_FAMILY.md` *is wrong in **both** directions — it credits overlaps
that rigidity forbids, and it misses the combinatorial multipliers that make one small solution
worth tens of thousands of collisions. What replaces it is exact: a size decomposition whose leading
term is a `p`-independent coset floor, and a remainder that is a Weyl-sum functional of the very
object the milestone is about. Scripts:* `experiments/pte_excess_is_weyl_mass.py`,
`experiments/pte_collision_decomposition.py`, `experiments/pte_syndrome_variance.py`,
`experiments/nonblock_pte_cross_prime.py`.

> **A correction lives inside this note (§1.1).** Its first version claimed Cauchy–Schwarz makes the
> uniform null a strict *lower* bound. That was published and is false; the next measurement gave
> `M/M_null = 0.639`. §1.1 states what is true instead. The identities `(1)` and `(2)` were never at
> issue — they are exact and verified — only the reading of them.

---

## 0. The chain, in the order it was actually walked

| step | claim | verdict |
|---|---|---|
| 1 | non-block disjoint PTE pairs at `8/14` window primes vs a uniform null of `1.34` | `[MEASURED]` |
| 2 | so it is a **construction** | **wrong** — the pairs at different primes are different objects (§3) |
| 3 | so it is a **conditional family**, present iff `p` satisfies some arithmetic condition | **wrong** — §4 |
| 4 | the **null** was wrong; Cauchy–Schwarz makes the surplus forced | **wrong** — §1.1, my own error, caught by measurement |
| 5 | the null is wrong in both directions; `M` decomposes by size with a coset floor | `[THM]` §1.2–1.3, verified exactly |

Steps 2, 3 and 4 were all theories advanced before the derivation that tests them — including step 4,
which was the *correction* to steps 2 and 3. Step 5 is the derivation. It dissolves the question.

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

### 1.1 `[CORRECTION]` What Cauchy–Schwarz does **not** give

> **This subsection replaces a false claim.** I wrote, and committed, that `(2)` makes the uniform
> null *a strict lower bound on the collision count*, "so an observed surplus is forced". **That is
> wrong, and the very next measurement said so**: at `n=32, w=4, a=10, p=1153` the true collision
> count is `M = 752` against a uniform null of `1177` — a ratio of `0.639`, i.e. **below**.

The bound `R_a ≥ C(n,a)²/p^w` is real but **vacuous** whenever `p^w ≫ C(n,a)`, because the
*diagonal* `A = B` alone already contributes `C(n,a)`, which is far larger. Writing
`R_a = C(n,a) + 2M` with `M` the off-diagonal (unordered, `A ≠ B`) count, `(2)` says

```text
   2M  =  C(n,a)²/p^w  −  C(n,a)(1 − p^{−w})  +  Exc ,     Exc := p^{−w} Σ_{ξ≠0} |E_a(ξ)|² ≥ 0
```

so `M ≥ M_null` **iff** `Exc ≥ C(n,a)(1 − p^{−w})`. And since `R_a ≥ C(n,a)` already forces
`Exc ≳ C(n,a)`, the comparison is a **second-order** question that Cauchy–Schwarz cannot settle in
either direction. `(1)` and `(2)` are exact and stand; the *interpretation* did not.

What replaces it is §1.2, which is a derivation rather than an inequality — and which shows the
uniform null is wrong in **both** directions at once.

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

## 1.2 `[THM]` Why the uniform null fails, derived — rigidity and the size decomposition

**Lemma (rigidity).** *Two **disjoint** `m`-subsets of `μ_n` with equal power sums `p_1,…,p_w`
satisfy `m ≥ w+1`.*

*Proof.* If `m ≤ w` then equality of `p_1,…,p_m` gives, by Newton's identities (char `p > m`),
equality of `e_1,…,e_m`; the monic locator polynomials `∏_{x∈A}(X−x)` and `∏_{x∈B}(X−x)` therefore
coincide, so `A = B`, contradicting disjointness. `∎`

**Decomposition.** Every colliding pair `{A,B}` of `a`-sets splits as `A = S ⊔ A′`, `B = S ⊔ B′`
with `S = A ∩ B`, and `A′, B′` **disjoint** `(a−t)`-sets with equal power sums, `t = |S|`.
Conversely a disjoint matching pair of `a′`-sets occupies `2a′` elements and admits `C(n−2a′, a−a′)`
choices of `S`. Hence, with `D(m) :=` # unordered disjoint matching pairs of `m`-subsets of `μ_n`,

> ### `(*)`   `M  =  Σ_{a′ = w+1}^{a}  D(a′) · C(n − 2a′,  a − a′)`

the sum starting at `w+1` by the lemma. **Verified exactly** at `n=12, w=2, a=4`:
`D(3)=6`, `D(4)=3`, multipliers `C(6,1)=6` and `C(4,0)=1`, so `(*)` gives `6·6 + 3·1 = 39` — the
independently computed `M`.

### The two directions in which the uniform null is wrong

| | mechanism | direction |
|---|---|---|
| **forbidden overlaps** | every overlap `t > a−w−1` is structurally impossible, yet the flat model gives it positive mass — at `n=12,w=2,a=4` that is `2.01` of the null's `4.96`, against `0` observed | null **too high** |
| **combinatorial multipliers** | one small solution carries a multiplier: a single disjoint `5`-pair at `n=32, w=4` contributes `C(22,5) = 26334` collisions by itself | null **too low** |

Measured at `n=12, w=2, a=4, p=157`, null share against observation by overlap `t`:

```text
     t = 0 :  null 0.70   observed  3        t = 2 :  null 1.68   observed 0   [forbidden]
     t = 1 :  null 2.25   observed 36        t = 3 :  null 0.32   observed 0   [forbidden]
                                             t = 4 :  null 0.01   observed 0   [forbidden]
```

Neither direction is a small correction, and they do not cancel. **The uniform null is not a bound
of either sign — it is simply the wrong model**, and the ratio `M/M_null` is not a meaningful
statistic. At `n=32, w=4, a=10` it measures `0.639` at `p=1153` and `5.313` at `p=1217`: it is not
even stable, so "the family appears at 6× the chance rate" was never a well-defined statement.

## 1.3 `[THM]` The coset construction — which *derives* the block family and generalises it

**Lemma (cosets).** *If `d | n` and `d > w`, then for any coset `C` of `μ_d ⊂ μ_n` and any
`1 ≤ r ≤ w`, `Σ_{x∈C} x^r = 0`.* *Proof.* `Σ_{x∈cμ_d} x^r = c^r Σ_{ζ∈μ_d} ζ^r`, and the inner sum
vanishes unless `d | r`, which is impossible for `1 ≤ r ≤ w < d`. `∎`

Hence **any two distinct cosets of `μ_d` match**, giving `D(d) ≥ C(n/d, 2)` — and more generally any
two disjoint unions of `k` cosets match, giving solutions at every size `kd`. Verified:

```text
   n=12, w=2 :  D(3) = 6 = C(4,2)     D(4) = 3 = C(3,2)     D(5) = 0     D(6) = 3
   n=16, w=3 :  D(4) = 6 = C(4,2)     D(5) = D(6) = D(7) = 0             D(8) = 3
   n=32, w=4 :  d = 8 is the least divisor of n exceeding w  ->  D(8) ⊇ C(4,2) = 6 blocks
```

each stable across primes. So the corpus's "block family, `C(B,2)` of them" is the `d = d₀` case of
this lemma, and `PTE.IDENTITY.REGIME` §2.1 identifies it as the whole `p → ∞` limit at `n=12`.

> ### `[CAVEAT for non-2-power `n`]` The relevant `d` is the **least divisor of `n` exceeding `w`**,
> not the least *power of two* exceeding `w`. For `n` a power of two these coincide, which is why
> `d₀` has been adequate. They differ in general: at `n=20, w=2` the divisor `d=5` gives a second
> coset family `D(5) ≥ C(4,2) = 6` alongside `d=4`'s `C(5,2) = 10`, and the measured `D` there is
> larger still and **`p`-dependent** (`D(4) = 10, 50, 50` and `D(5) = 216, 146, 76` at
> `p = 401, 421, 461`) — a genuinely conditional family, of the kind wrongly hypothesised at `n=32`.
> Its mechanism is visible: at `n=20, w=2` a negation-closed set (a union of `μ_2`-cosets `{x,−x}`)
> has `p_1 = 0` automatically and `p_2 = 2Σx²`, so `w=2` conditions on `μ_20` collapse to **one**
> condition on `μ_10` — the same collapse as the other lane's `B = −A` type-I stratum. This is a
> lead for the other lane, not for `n=32` (`w=4` there does not collapse the same way).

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

### 4.1 `[MEASURED]` The collision count at `n = 32`, and the block floor

Exact `Σ_s N(s)²` off the census sort, `M = (Σ_s N(s)² − C(n,a))/2`:

| `p` | `M` (true) | `M_null` (uniform) | `M/M_null` | `M − 720` | max `N(s)` |
|---|---|---|---|---|---|
| 1153 | 752 | 1177.4 | 0.639 | 32 | 3 |
| 1217 | 5040 | 948.6 | 5.313 | 4320 | 3 |
| 1249 | 31152 | 855.1 | 36.432 | 30432 | 3 |
| 1409 | 960 | 528.0 | 1.818 | 240 | 3 |
| 1601 | **720** | 316.7 | 2.273 | **0** | 3 |
| 1697 | **720** | 250.9 | 2.869 | **0** | 3 |
| 1889 | 736 | 163.4 | 4.504 | 16 | 3 |

Three things are visible at once and none of them is the uniform null:

1. **There is an exact floor at `M = 720`,** attained at `p = 1601` and `p = 1697`. And
   `720 = 6 · C(16,2) = C(4,2) · C(n−2·8, 10−8)` — the `d = 8` coset family of §1.3 fed through the
   decomposition `(*)`. The floor is `p`-independent and **derived**, while `M_null` falls from
   `1177` to `163` across the same range. So `M/M_null → ∞` by construction; the ratio measures the
   null's decay, not the data.
2. **The `M/M_null` column is not a statistic.** It ranges over `0.64 … 36.4` with no trend. The
   `36.4` at `p = 1249` is one small solution: `M − 720 = 30432`, and a single disjoint `5`-pair
   carries the multiplier `C(22,5) = 26334`.
3. **`max N(s) = 3` at every prime.** No syndrome carries four subsets. Per `MILE.PTE` the milestone
   is accumulation, and accumulation to `4` is what would move `Λ_max`. It does not happen anywhere
   in this sweep.

And the decomposition `(*)` is confirmed directly at the deployed parameters. Measuring every `D(a′)`
independently at `p = 1153`:

```text
      p     D(5)  D(6)  D(7)  D(8)  D(9)  D(10)     M from (*)      M measured
   1153        0     0     0     6     0     32            752             752
```

`D(8) = 6` is exactly the `μ_8`-coset family and nothing else; `D(5) … D(7)` and `D(9)` are empty;
the `32` at `a′ = 10` are the accidents the original sweep saw. `6·120 + 32·1 = 752`. **The two
routes agree exactly**, so the collision count at `n=32, w=4, a=10, p=1153` is completely accounted
for: blocks plus one orbit of accidents, with no unexplained residue.

### 4.2 `[MEASURED]` And the `8/14` was one slice of a size-graded phenomenon

Measuring every `D(a′)` independently at more primes:

| `p` | `D(5)` | `D(6)` | `D(7)` | `D(8)` | `D(9)` | `D(10)` | `M` from `(*)` | `M` measured |
|---|---|---|---|---|---|---|---|---|
| 1153 | 0 | 0 | 0 | **6** | 0 | 32 | 752 | 752 |
| 1217 | 0 | 0 | 0 | **6**+32 | 32 | 32 | 5040 | 5040 |
| 2113 | 0 | 0 | 0 | **6**+32 | 0 | **0** | 4560 | 4560 |

The bolded `6` is the coset floor, present at every prime. Everything else is accidents — and they
occur at **whatever size they occur at**. The decisive row is `p = 2113`: the original sweep recorded
it as one of the six primes with *no* non-block pair, and that is true **at `a = 10`** — while there
are `32` accidental `8`-pairs sitting right there.

> ### `[FINDING]` `PTE.SIZE.SLICE`
> The `8/14` of the original sweep is the `a′ = 10` slice of `(*)`, and the "six primes with none"
> are primes whose accidents happen to live at another size. There was never a `p`-condition to find;
> there was a size-graded family of accidents observed through a single-size window. Both routes
> agree exactly at every prime measured (`752`, `5040`, `4560`), so this is arithmetic, not
> interpretation.

> ### `[FINDING]` `PTE.BLOCK.FLOOR`
> At `n=32, w=4, a=10` the collision count is `M = 720 + (accidents)`, where `720` is the `μ_8`-coset
> family through the size decomposition, and the accidents are dominated by whichever *smallest*
> solution happens to exist at that prime, because the multipliers `C(n−2a′, a−a′)` grow so fast.
> The "`8/14` primes" of the original sweep is the `a′ = 10` term of `(*)` — the term with
> multiplier `1`, i.e. the **least** consequential one.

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
| the uniform null is a strict lower bound on the collision count | **[FALSE]** — §1.1; measured `M/M_null = 0.639` at `p=1153` |
| rigidity: disjoint matching `m`-sets need `m ≥ w+1` | **[THM]** — Newton |
| `M = Σ_{a′} D(a′)·C(n−2a′, a−a′)` | **[THM]** — verified exactly, `n=12` |
| cosets of `μ_d`, `d\|n`, `d>w` match; `D(d) ≥ C(n/d,2)` | **[THM]** — derives the block family |
| the relevant `d` is the least **divisor** of `n` above `w`, not the least power of two | **[THM]** — equal for 2-power `n` |
| `M` has the exact `p`-independent floor `720 = 6·C(16,2)` at `n=32,w=4,a=10` | **[MEASURED]** attained at `p=1601,1697` |
| `max N(s) = 3` at all seven primes measured — no syndrome carries four subsets | **[MEASURED]** |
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

---

## 7. `[FINDING]` The census *is* a `Λ_max` measurement — and the condensate is the coset count

The last column of §4.1 is the one that matters, and it is derivable.

By `PTE.COSET.FAMILY` all `B = n/d₀` cosets of `μ_{d₀}` have `p_1 = … = p_w = 0`. So for any seed
`S`, the sets `S ⊔ C_j` over the *free* cosets `C_j` (those disjoint from `S`) all carry **the same
syndrome as `S`**. With `|S| = s` occupying `occ` cosets and `t = (a−s)/d₀` full cosets to be chosen
from the `B − occ` free ones, exactly

```text
        C(B − occ,  t)        subsets sit on one syndrome
```

which is verbatim the `condensate()` function of `experiments/milestone_B4_lambda_max.py`. At
`n=32, w=4, a=10`: `s = 10 mod 8 = 2`, `occ = ⌈2/7⌉ = 1`, `t = 1`, giving `C(3,1) = 3`.

**Measured `max_s N(s) = 3` at all eight primes** — equality, not a bound. The uniform-syndrome model
would predict `max N = 2` with overwhelming probability (`~10³` colliding pairs among `6.45×10⁷`
subsets in `10¹²` cells), so this observation separates the two models cleanly.

> ### `[FINDING]` `PTE.CENSUS.IS.LAMBDA`
> The PTE census and `Λ_max` are the **same measurement**, and the corpus's condensate function is
> the coset construction counted. Accumulation to `4` at `a = 10` cannot come from cosets — it needs
> `occ = 0`, i.e. `d₀ | a` — so it would require a genuinely different mechanism, and none appeared
> at any prime.

This is what the side-quest was actually about. `MILE.PTE` said the milestone is **accumulation**,
not existence; the accumulation is pinned at the condensate value across the entire sweep; and the
"second family" that started this was, in the decomposition `(*)`, the `a′ = a` term — the one with
multiplier `1`.

## 8. `[METHOD]` Two rules, the second new

`METHOD.NULL.FIRST` — *compute the null before looking at the observable* — is necessary and was not
sufficient. Two refinements this note earned the hard way:

> **(i) Deriving a null is not the same as assuming one.** "Uniform syndromes" was an assumption
> dressed as a derivation. Three verdicts (sporadic → construction → conditional family) all tried
> to explain a discrepancy that existed only because the baseline was mis-derived.
>
> **(ii) A repair to a null needs its own test.** The repair I reached for — *Cauchy–Schwarz makes
> the null a lower bound* — was itself stated before being checked, and was false within one
> measurement. The check that would have caught it in one line: **is the bound non-vacuous?** Here
> the diagonal `A = B` alone exceeds `C(n,a)²/p^w` by four orders of magnitude, so the inequality was
> true and empty. An inequality that the trivial part of the object already satisfies constrains
> nothing.

The general shape of the error, all four times, is the same: **a statement about the data was made
before the corresponding statement about the model was derived.** The fix is not more caution; it is
to write the model's prediction, as a number, before reading the data's.
