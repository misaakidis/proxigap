# THE PRIZE, RIGOROUSLY — ROUND 31: the instrument bench, and rigidity as a finite line spectrum
**2026-08-15.** Requested work: *build instruments inspired by physics — goniometer, spectrometer,
tomographer, crystallography, interferometry — to study a rigidity theorem for band-vanishing PTE
pairs*, reusing what the repository already owns, and using the **dots-and-rays** technique
(vanishing sums of roots of unity).

> **The prize is not proved.** What this round produces is a **rigidity theorem that is exact,
> effective, and verified twice over**:
>
> > For every `(n, w, a)` the sporadic (non-crystal) band-vanishing pairs on `μ_n` form a **finite
> > line spectrum in `p`**, computable **in characteristic zero without any prime sweep**, with an
> > effective threshold `P(n,w,a) ≤ (4a)^{φ(n)/2}` beyond which **only crystals exist**.
>
> Measured: `P(16,2,4) = 577` and `P(16,1,2) = 337`. The char-0 prediction reproduces the mod-`p`
> census **prime for prime, including its gaps** — at `(16,1,2)` the predicted lines are
> `{17, 97, 113, 257, 337}` and the sweep finds sporadics at exactly those five primes and at none
> of `193, 241, 353, 401, 433, 449`. Zero false positives, zero misses, two cells.

`HANDOFF.md` untouched per instruction.

---

## 1. The bench, and why it is the missing instrument

The repository already owns every modality as a separate one-off script:

| modality | existing tool | what it reads |
|---|---|---|
| goniometer | `orbit_census`, `orbit_quantization`, `critical_pairs_mod_symmetry` | angles: rotation / affine stabiliser and orbit |
| spectrometer | `pte_vanishing_stratum` | systematic absences: `S(F) = {d ∣ n : Φ_d ∣ F}` |
| diffractometer | `vanishing_sums_census` | dots and rays: Lam–Leung / Conway–Jones decomposition |
| interferometer | `resultant_dichotomy_check`, `nsp_bound_via_resultant_census` | the archimedean fringe: conjugates, norms, heights |
| crystallographer | `r103_homometry_vs_fibre` | Patterson autocorrelation, homometry |
| tomograph | `prize_overnight_structure`'s `fold_profile` | projections down the fold tower |

What it does **not** own is a *bench* — the same specimen through every instrument, so that readings
can be cross-correlated. Each script answers "is modality X interesting?". Only a bench can answer
the rigidity question, which is: **is there one invariant that determines the others?**

`experiments/pte_bench_20260815.py` is that bench. One specimen `F = 1_A − 1_B`, six readings, one
line of output. It adds one instrument the repository did not have — §5's **mass spectrometer** —
and that is the instrument that produces the theorem.

## 2. Dots and rays: the diffractometer

For `n = 2^ν` the only prime dividing `n` is 2, so by **Rédei–de Bruijn–Schoenberg / Lam–Leung** the
only minimal vanishing sums of `n`-th roots of unity are the **antipodal pairs** `x + (−x)`. Made
exact, with the plain fold `G^{(ℓ)}_j := Σ_{i ≡ j mod n/2^ℓ} F_i`:

> **Theorem R-D (the ray criterion).** For `v₂(r) = ℓ`, the row `f_r := F(ζ^r)` vanishes
> **identically in `Z[ζ_n]`** iff `Φ_{n/2^ℓ} ∣ G^{(ℓ)}`, iff
>
> > `G^{(ℓ)}_{j + n/2^{ℓ+1}} = G^{(ℓ)}_j` for every `j`
>
> — i.e. after `ℓ` folds the dots carry **equal charge at the two ends of every ray**, and cancel
> because `ζ^{j+m/2} = −ζ^j`.

*Proof.* `f_r = Σ_j G^{(ℓ)}_j ω^j` with `ω = ζ^{r}` of order `m = n/2^ℓ`; the `m/2` powers
`ω^0..ω^{m/2−1}` are a `Q`-basis of `Q(ζ_m)`, and reducing mod `Φ_m(X) = X^{m/2}+1` sends the
coefficient at `j` to `G_j − G_{j+m/2}`. ∎

So the corpus's cyclotomic stratum (`pte_vanishing_stratum`'s locus) **is** the ray picture: the
free rows are exactly the fold levels at which the configuration is antipodally balanced. The bench
reports the **ray defect** `D_ℓ = Σ_j |G^{(ℓ)}_j − G^{(ℓ)}_{j+m/2}|`, zero iff level `ℓ` is a
characteristic-zero identity.

## 3. The goniometer theorem: symmetry forces crystallinity

> **Theorem R-G.** If the rotation stabiliser `{t : A+t = A, B+t = B}` has order `m > w`, then
> `A` and `B` are unions of cosets of `μ_m` and `p_r(A) = p_r(B) = 0` identically for `1 ≤ r ≤ w`.
> Hence the pair is a **crystal** (char-0 band-vanishing at every prime). Contrapositive: **every
> sporadic pair has rotation stabiliser of order `≤ w`**, so it sits in a rotation orbit of size
> `≥ n/w`.

*Proof.* `Σ_{x ∈ cμ_m} x^r = c^r Σ_{ζ ∈ μ_m} ζ^r = 0` whenever `m ∤ r`, which holds for all
`1 ≤ r ≤ w < m`. ∎

**Measured** (bench, `n=16, w=2, a=4`, primes 97/113/193/257): every one of the 56/64/16/16 sporadic
pairs has rotation stabiliser of order **1**, against the permitted `≤ 2`. Their counts are
correspondingly multiples of the orbit size — `56 = 32+16+8`, `64 = 32+16+16`, `16 = 16` — with the
size-8 orbits being those where a rotation by `n/2` swaps `A` and `B`.

## 4. The spectrometer: rigidity is graded by the defect

`S(F) = {d ∣ n : Φ_d ∣ F}` and `δ = #{r ≤ w : n/gcd(n,r) ∉ S}` — the number of band rows that are
genuine mod-`p` congruences rather than char-0 identities. `δ = 0` is a crystal; `δ = w` is a
full-codimension accident. The bench's census at `(16,2,4)`:

| `p` | sporadics | `δ = 2` | `δ = 1` |
|---|---|---|---|
| 97 | 56 | 32 | 24 |
| 113 | 64 | 16 | 48 |
| 193 | 16 | 0 | 16 |
| 257 | 16 | 0 | 16 |
| 353, 577 | 16 | 0 | 16 |
| ≥ 593 | 0 | 0 | 0 |

> **The higher-defect strata die first.** Full-codimension accidents are gone by `p = 193`; what
> survives to the very end is the codimension-1 stratum, where all but one row is a char-0 identity.
> **Rigidity fails last on the `δ = 1` stratum** — so a rigidity proof must handle that stratum, and
> nothing else, at the end.

## 5. The mass spectrometer, and the theorem

> **Theorem R-F (finite line spectrum; effective rigidity).** Fix `n = 2^ν`, band `[1,w]`, size `a`.
> For a disjoint pair `(A,B)` put `x_r = F(ζ_n^r) ∈ Z[ζ_n]` and let `I = (x_1,…,x_w)` be the **band
> ideal**. Then exactly one of:
> 1. `I = 0` — the pair is a **crystal** and is band-vanishing at *every* admissible prime; or
> 2. `I ≠ 0` — the pair is band-vanishing at `(p, ω)` only if the degree-one prime
>    `𝔭 = ker(Z[ζ_n] → F_p, ζ ↦ ω)` contains `I`, whence
>
>    > **`p ∣ N(I) ∣ gcd_r N(x_r) ≠ 0`.**
>
> Since there are finitely many pairs, the sporadic sector is a **finite set of primes**, and
>
> > **`P(n,w,a) := max{p : some non-crystal pair is band-vanishing mod p} ≤ max_{(A,B)} |N(x_{r₀})| ≤ (4a)^{φ(n)/2}`,**
>
> `r₀` being the pair's **first accident row** (`x_{r₀} ≠ 0`). **For every `p > P(n,w,a)` the only
> band-vanishing pairs are crystals.**

*Proof of the bound.* For `n = 2^ν` and `x = Σ_{j<h} c_j ζ^j` with `h = φ(n) = n/2`, the Ramanujan
sum `Σ_{u odd mod n} ζ^{ud}` vanishes for `0 < |d| < h`, so `Σ_u |σ_u(x)|² = h‖c‖²`; AM–GM on the
`h` conjugates gives `|N(x)|² ≤ ((1/h)Σ_u|σ_u|²)^h`, i.e. **`|N(x)| ≤ ‖c‖^{φ(n)}`**. For `r₀ = 1`
the reduced vector is `c_j = F_j − F_{j+h}`, so `‖c‖² = 2a − 2Σ_j F_jF_{j+h} ≤ 4a`. For
`r₀ > 1` the row lives in the subfield `Q(ζ_{n/2^{ℓ}})`, `ℓ = v₂(r₀)`, of degree `φ(n)/2^ℓ`, and the
same computation on the folded configuration gives a **smaller** bound — so `ℓ = 0` is the extreme
case and `(4a)^{φ(n)/2}` covers every pair. ∎

**The bound is nearly sharp as a bound on norms and very loose as a bound on `P`.** Over all
`(16,·,4)` pairs, `max|N(x_1)| = 50176` against the bound `65536` (24% slack); but
`P(16,2,4) = 577`, smaller by a factor of 87. The gap is *arithmetic, not archimedean*: a usable
prime must not merely be small enough, it must **divide** the gcd of the norms and lie in the
progression `1 mod n`. Size is necessary; divisibility is what actually decides.

The point is not the existence of the bound — it is that `gcd_r N(x_r)` is a **characteristic-zero
computation on a finite list**, so the entire mod-`p` sporadic sector can be predicted, primes and
all, without ever running a census. That is what a mass spectrometer does: it measures the mass of
the specimen and reads the lines off the factorisation.

## 6. Verification: the char-0 prediction reproduces the sweep exactly

Two independent computations — the char-0 mass spectrometer over all combinatorial pairs, and the
mod-`p` Zeeman scan over every prime `p ≡ 1 mod n` in range:

| cell | predicted lines (char 0, no sweep) | observed sporadic primes (census) | verdict |
|---|---|---|---|
| `(16,1,2)` | `17, 97, 113, 257, 337` | `17, 97, 113, 257, 337`; **zero** at `193, 241, 353, 401, 433, 449` | exact |
| `(16,2,4)` | `17, 97, 113, 193, 257, 353, 577` | `17, 97, 113, 193, 257, 353, 577`; **zero** at `241, 337, 401, 433, 449, 593, …, 2417` | exact |

**The gaps are the strong part.** A counting law can predict decay; only a structural law predicts
that `241` and `337` are empty while `257` and `353` are not. The line spectrum is not a rate — it
is a list, and the list is right.

## 7. The threshold table

`P(n,w,a)`, computed in characteristic zero (batch still running at the time of writing):

| `n` | `w` | `a` | `d₀` | `P(n,w,a)` | scale `(2a)^{φ(n)/2}` | `P/scale` |
|---|---|---|---|---|---|---|
| 8 | 1 | 2 | 2 | **17** | 16 | 1.06 |
| 8 | 1 | 3 | 2 | **17** | 36 | 0.47 |
| 8 | 2 | 3 | 4 | **none — rigidity at every prime** | 36 | — |
| 8 | 2 | 4 | 4 | **none** | 64 | — |
| 8 | 3 | 4 | 4 | **none** | 64 | — |
| 16 | 1 | 2 | 2 | **337** | 256 | 1.32 |
| 16 | 1 | 3 | 2 | **4049** | 1296 | 3.12 |
| 16 | 1 | 4 | 2 | **15761** | 4096 | 3.85 |
| 16 | 2 | 3 | 4 | **97** | 1296 | 0.075 |
| 16 | 2 | 4 | 4 | **577** | 4096 | 0.141 |
| 16 | **3** | 4 | 4 | **577** | 4096 | 0.141 |
| 16 | 2 | 5 | 4 | **1409** | 10000 | 0.141 |
| 16 | **3** | 5 | 4 | **1409** | 10000 | 0.141 |
| 16 | 3 | 6 | 4 | **4049** | 20736 | 0.195 |
| 16 | 4 | 5 | 8 | **433** | 10000 | 0.043 |
| 16 | 4 | 6 | 8 | **577** | 20736 | 0.028 |
| 16 | **5** | 6 | 8 | **577** | 20736 | 0.028 |
| 16 | 6 | 7 | 8 | **881** | 38416 | 0.023 |
| 16 | 7 | 8 | 8 | **17** | 65536 | 0.0003 |
| **32** | 1 | 2 | 2 | **194977** | 65536 | 2.97 |

Three laws, all exact on this table.

**(L1) `P` depends on the band only through the crystal scale `d₀`.** `P(16,2,4) = P(16,3,4) = 577`,
`P(16,2,5) = P(16,3,5) = 1409`, `P(16,4,6) = P(16,5,6) = 577` — three independent coincidences, no
exceptions. The reason is Theorem R-D plus Galois: in characteristic zero the rows are distinguished
only by their **fold level**, and `{v₂(r) : r ≤ w} = {0,…,⌊log₂w⌋}` depends on `w` only through
`d₀ = 2^{⌊log₂w⌋+1}`. Adding a row inside a level already covered adds no char-0 condition.

**(L2) `P ≍ c(d₀)·(2a)^{φ(n)/2}`,** with `c ≈ 1–4` at `d₀ = 2`, `≈ 0.14` at `d₀ = 4`, `≈ 0.03` at
`d₀ = 8`. **Each doubling of the crystal scale — one more fold level in the band — costs about a
factor 5 in the threshold.** (§7's earlier reading, "one extra band row costs ~25×", was the wrong
unit: it is levels, not rows, and the factor is ~5 per level.)

**(L3) The registered prediction holds at `n = 32`.** §7a registered `P(32,1,2) ∈ [2^13, 2^18]`
before the batch reached it. Measured: **`P(32,1,2) = 194977 = 2^{17.57}`**, against the empirical
scale `2^{16}` and the hard bound `(4a)^{φ(n)/2} = 2^{24}`. The `φ(n)` exponent law survives a
doubling of `n`.

### 7a. The extremal specimen, and a scaling law

The last pair to die — the one carrying the largest prime — is exhibited by the bench:

| cell | `P` | `A` | `B` | defect | rot. stabiliser | fringe spread `max|σ_u|/min|σ_u|` |
|---|---|---|---|---|---|---|
| `(8,1,2)` | 17 | `{0,1}` | `{2,4}` | 1 | 1 | 1.272 |
| `(16,1,2)` | 337 | `{0,1}` | `{4,8}` | 1 | 1 | 1.891 |
| `(16,2,3)` | 97 | `{0,1,3}` | `{5,13,15}` | 2 | 1 | 1.648 |
| `(16,2,4)` | 577 | `{0,1,2,4}` | `{3,9,10,15}` | 1 | 1 | 1.375 |

Every extremal specimen has **trivial rotation stabiliser** (as Theorem R-G requires) and a fringe
spread near 1 — a comparatively **flat** interference pattern, which is what maximises the norm at
fixed mass and therefore what buys the largest prime. That is the same extremal shape the corpus's
height round (`HEIGHT.FAMILY.IS.DIRECTION.WRONG`) identified as attaining its archimedean estimate:
**the flattest fringe is the last sporadic to die.**

Across the computed cells the thresholds track `(2a)^{φ(n)/2}` — `17` vs `16` at `(8,1,2)`, `337`
vs `256` at `(16,1,2)`, `4049` vs `1296` at `(16,1,3)` — i.e. the *typical* rather than worst-case
norm `‖F‖² = 2a`. **Registered before the batch reaches it: `P(32,1,2) ∈ [2^13, 2^18]`**, against
`(2a)^{φ(n)/2} = 4^8 = 65536` and the hard bound `(4a)^{φ(n)/2} = 8^8 = 1.7·10^7`.

### 7b. The line spectrum is a shortest-vector statistic — and A184982 is the same statistic one fold down

The user identified the small-cell line spectra with **OEIS A209078 / A184982**: `n` such that
`x⁴ + y⁴ = n z²` has infinitely many solutions. There is a structural reason, and it is exact:

> **`x⁴ + y⁴ = N_{Q(ζ_8)/Q}(x + ζ_8 y)`** (since `∏_{u odd}(T − ζ_8^u) = T⁴+1`).

So A184982 is *"primes whose ideal in `Z[ζ_8]` has a **two-term** generator, up to squares"*, and
Theorem R-F's spectrum is *"primes whose ideal in `Z[ζ_{16}]` has a generator that is a **ternary
difference of two `a`-sets**"*. **Both are shortest-vector statistics of the same index-`p` ideal
lattice `Λ₁(p) ⊂ Z[ζ_{2^k}]`, differing only in the required SHAPE of the short vector** — and the
two lattices are one fold level apart. (`Λ₁` and its minimal vectors are the corpus's own object,
`LAMBDA.ONE.IS.PRINCIPAL…`.)

**Tested, with the null computed first.** Of my 154 lines below 4546, **98 lie in A184982** against a
null density of `37/74 = 0.500` for primes `≡ 1 mod 16` in that range — binomial tail
`4.5·10^{−4}`. But the agreement is **entirely carried by the small cells** and is not an equality:

| cell | lines in A184982 |
|---|---|
| `(8,1,2)`, `(8,1,3)`, `(16,1,2)`, `(16,2,3)` | **5/5, 1/1, 1/1, 2/2 — perfect** |
| `(16,2,4)`, `(16,3,4)` | 6/7 — the miss is **353** |
| `(16,2,5)`, `(16,3,5)` | 11/15 |
| `(16,1,4)` | **34/67 = 0.51 — exactly the null** |

And even at `a = 2` it is **containment, not equality**: `193 ∈ A184982` is *not* a line of
`(16,1,2)`. Direct computation of `λ₁(p)² = min‖c‖²` over `c ∈ {−2..2}^8` with `c(ω) ≡ 0 (p)`
shows why — length alone does not decide:

| `p` | 17 | 97 | 113 | 193 | 241 | 257 | 337 | 353 | 401 |
|---|---|---|---|---|---|---|---|---|---|
| `λ₁²` | 3 | 4 | 5 | 5 | 5 | 5 | 6 | 6 | 5 |
| line of `(16,1,2)`? | ✓ | ✓ | ✓ | — | — | ✓ | ✓ | — | — |
| in A184982? | ✓ | ✓ | ✓ | ✓ | — | ✓ | ✓ | — | — |

At `λ₁² = 5` the four primes `113, 193, 241, 257` split two–two between the two sequences. **So the
common object is the ideal lattice, and each sequence is a different shape-restricted shortest-vector
question on it.** The identification is real, the mechanism is derived, and the sequences are *not*
the same sequence — which is the useful outcome, because it says the prize's sporadic sector is
governed by a **shape-restricted** SVP in `Z[ζ_n]`, not by a length threshold.

### 7c. The shape-restricted SVP is a TOWER, and the exponent halves at every fold

Band-vanishing mod `p` is a **shortest-vector problem with a shape constraint**: the lattice is the
index-`p` ideal `Λ(p) = {c : c(ω) ≡ 0 mod p} ⊂ Z[ζ_n]`, and the shape is
`𝒮 = {1_A − 1_B : A,B disjoint a-sets}`. Unrestricted SVP always has a solution of norm `≈ p^{1/φ(n)}`
(Minkowski); the content is entirely in the shape. What the bench shows is that the shape and the
lattice **both** decompose over the fold tower, and the decomposition is what governs rigidity.

> **Theorem R-S (the tower of shape-restricted SVPs).** Let `G^{(ℓ)}` be the `ℓ`-fold of `F`, an
> element of `K_ℓ = Q(ζ_{n/2^ℓ})` of degree `φ(n)/2^ℓ`, and let
> `d_ℓ = #{r ≤ w : v₂(r) = ℓ, row r an accident}`. The accident rows at level `ℓ` are **Galois
> conjugates of one another** (`σ_u` for `u` odd permutes rows of equal `v₂`), so they place
> `G^{(ℓ)}` in `d_ℓ` **distinct** primes above `p` in `K_ℓ`. Hence
>
> > **`p^{d_ℓ} ∣ N_{K_ℓ/Q}(G^{(ℓ)})`  and therefore  `p ≤ ‖g^{(ℓ)}‖^{φ(n)/(2^ℓ d_ℓ)}` for every `ℓ`,**
>
> `g^{(ℓ)}` being `G^{(ℓ)}` reduced mod `X^{φ(K_ℓ)}+1`. Band-vanishing is thus a **tower** of
> shape-restricted SVPs — one per fold level, the ambient degree halving at each step and the
> exponent divided again by the number of accident rows at that level.

**Verified: 85 (level, shape) classes across `(16,1,2), (16,2,4), (16,3,4), (16,2,5)` and every
prime `≤ 700` carrying a sporadic — `p^{d_ℓ} ∣ N` in all 85, and `p ≤ bound` in all 85, zero
violations.** And the slack column reads the mechanism off directly:

| stratum | level | `d` | degree | bound | slack `bound/p` at the last prime it survives |
|---|---|---|---|---|---|
| `(16,2,4)` row-2 accident | 1 | 1 | 4 | `‖g‖^4` | **2.02** at `p=97`, **2.87** at `p=113`, then dead |
| `(16,3,4)` rows-{1,3} accident | 0 | **2** | 8 | `‖g‖^{4}` | **2.12** at `p=17`, then dead |
| `(16,2,4)` row-1 accident | 0 | 1 | 8 | `‖g‖^8` | 35.9 at `p=577` — **not saturated** |

> **The archimedean bound is saturated (slack ≈ 2) exactly for the strata that are about to die, and
> loose for the one that survives longest.** Deep accidents and multi-row accidents die *because of
> geometry*; the last surviving stratum dies for an *arithmetic* reason — no prime of the right size
> happens to divide the norm. Two different mechanisms, separated by the instrument.

Note the two ways the exponent shrinks, both visible in the table: **one fold halves it** (degree
`φ(n)/2^ℓ`), and **one extra accident row at the same level halves it again** (`d_ℓ`), because odd
rows are one Galois orbit — the corpus's `GALOIS.BAND.ORBIT.UNGATED`, here in quantitative form.

### 7d. The energy ledger, and what it would take to close the prize

Theorem R-S needs one input: `‖g^{(ℓ)}‖`. There is an exact ledger for it, and it is a Parseval
identity on the tower.

> **Theorem R-E (the level-energy identity and the ledger).** For every `ℓ`,
>
> > **`E_ℓ := Σ_{r : v₂(r)=ℓ} |F̂(r)|²  =  (n/2^{ℓ+1})·‖g^{(ℓ)}‖²`,**
>
> and summing over `ℓ` with `F̂(0) = 0` (balanced pairs) gives
>
> > **`Σ_{ℓ=0}^{ν−1} ‖g^{(ℓ)}‖² / 2^{ℓ+1}  =  2a`.**

*Proof.* `Ĝ^{(ℓ)}(s) = F̂(2^ℓ s)` on `Z_{n/2^ℓ}`; for `s` odd, `ν^{m/2} = −1` folds the second half
with a sign, so `Ĝ(s) = ĝ(s)`; and `Σ_{s odd mod m} ν^{s(j−j')} = (m/2)[j=j']` for `|j−j'| < m/2`
(Ramanujan), giving `Σ_{s odd}|Ĝ(s)|² = (m/2)‖g‖²`. The frequencies `2^ℓ s` with `s` odd are exactly
`{r : v₂(r)=ℓ}`. Parseval over all `r ≠ 0` gives the ledger. ∎

**Verified:** identity to `2.3·10^{−14}` (floating point) and ledger to **exactly 0** over 24 random
configurations at `n = 8, 16, 32`. This is the corpus's `THE.BOCHNER.IDENTITY.IS.PARSEVAL` energy
telescope, here in the exact form Theorem R-S needs.

Feeding the ledger cap `‖g^{(ℓ)}‖² ≤ 2a·2^{ℓ+1}` (and the Newton floor `a ≥ w+1`) into R-S and
minimising over levels gives, at `n = 2^20` and `b = 255`, the **bits of field needed for
unconditional rigidity** as a function of band width:

| `w` | 64 | 256 | 1024 | 2048 | **4096** | 8192 | 16384 | **32768** | 65536 |
|---|---|---|---|---|---|---|---|---|---|
| bits needed | 57436 | 18438 | 5632 | 3072 | **1664** | 896 | 480 | **256** | 136 |
| shortfall vs `b=255` | 225× | 72× | 22× | 12× | **6.5×** | 3.5× | 1.9× | **1.00×** | 0.53× |

The binding level is always the deepest (`ℓ = log₂w`, `d_ℓ = 1`, exponent `φ(n)/2^ℓ = n/(2w)`).
Solving for the crossover:

> **The tower rigidity theorem closes the problem outright at band width `w* ≈ 2^{15.1} = 35161`
> (`2^{14.6}` if `‖g‖` takes its typical rather than worst-case ledger value). The prize's band at
> rate 1/2 is `w = 2^{12}`. The route is short by a factor of `6–9` in band width — about
> **3 bits of `log₂ w`**.**

That is the round's most important placement, and it should be compared with what the season had.
Every technique in `SESSION_SYNTHESIS` §3 missed by `2^{180683}`, a ratio of two entropies. **This
one misses by three bits of band width.** It is the first route whose gap is a small number, and it
identifies exactly what would close it: any improvement of the deepest-level bound
`‖g^{(ℓ_max)}‖² ≤ 2a·2^{ℓ_max+1}` by a factor `2^{18}` — or, equivalently, any argument that the
deepest fold of an adversarial witness cannot carry its full share of the energy.

### 7e. The shortfall is linear in tower depth: `n/(2w)` bits per level

§7d's "short by a factor 6.5" is a single number for a graded situation. Grading it identifies
exactly which adversaries Theorem R-S **already kills** at prize parameters.

An adversary whose accident sits at tower level `L` is a **pullback of depth `L`**: `F̂(r) = 0`
unless `2^L ∣ r`, so `F = π^*(F')` with `F'` on `μ_{n/2^L}`, `a' = a/2^L`, `w' = ⌊w/2^L⌋`. Applying
R-S at the descended level 0:

> `E = φ(m)/d'_0 = (m/2)/(w'/2) = n/w` — **the exponent is the same at every level** — while the cap
> `‖g'‖² ≤ 4a' = 4a/2^L` **halves at each level**. Hence
>
> > **`bits needed(L) = (n/(2w))·( log₂(4a) − L )`.**

At `n = 2^20`, `b = 255`, `a = w+1`:

| `L` | 0 | 2 | 4 | 6 | 8 | 10 | 11 | **12** |
|---|---|---|---|---|---|---|---|---|
| `w = 4096` (rate 1/2) | 1792 | 1536 | 1280 | 1024 | 768 | 512 | 384 | **128 — FORCED** |
| `w = 2048` (rate 1/16) | 3328 | 2816 | 2304 | 1792 | 1280 | 768 | **256 — misses by 1 bit** | — |

Three readings, all exact.

1. **The slope is `n/(2w)` = 128 bits per tower level at rate 1/2** (256 at rate 1/16). Every level of
   pullback depth the adversary is forced to have buys exactly that many bits of field.
2. **The deepest stratum is already closed.** At rate 1/2 the depth-12 adversary needs 128 bits and
   has 255: **Theorem R-S proves unconditionally that no band-vanishing pair at prize scale is a
   pullback of depth `ℓ_max`**. At rate 1/16 the deepest admissible depth needs **256 bits against
   255 — a one-bit miss**, which the *typical* rather than worst-case cap (`‖g‖² ≈ 2a'` instead of
   `4a'`) closes outright.
3. **So the route is short by exactly twelve tower levels**, not by an entropy ratio. The open
   region is `L ≤ 11`: adversaries that keep their accident near the **top** of the tower. That is
   the same object §4 measured as the last stratum to die (`δ = 1`) and §7c found *not*
   archimedean-saturated — three instruments agreeing on which configuration is hard.

Two readings. **(i) The band buys rigidity fast.** At `n = 8`, going from `w = 1` to `w = 2` takes
the threshold from 17 to *nothing at all*: at `(8,2,·)` the only band-vanishing pairs are crystals at
**every** prime, unconditionally, by finite computation. At `n = 16`, `w = 1 → 2` at `a = 3` takes
`4049 → 97`, a factor of 42 for one extra row. **(ii) Size costs rigidity**, but only polynomially:
`337 → 4049` for `a = 2 → 3` at `w = 1`. The effective bound `(4a)^{φ(n)/2}` is loose by one to two
orders of magnitude and is dominated by `φ(n)` in the exponent — which is where the prize's problem
lives.

## 8. What this says about the prize

Theorem R-F alone gives a level-0 criterion — rigidity when `b > (n/4)·log₂(4a)`, which at the prize
is `≈ 2^18·log₂(4a) ≈ 2^{22}` bits against a budget of `255`, hopeless by a factor `2^{14}`.
**Theorem R-S improves that enormously, and the improvement is the round's most useful number.**
Minimising over the tower, the binding level is the deepest one, `ℓ_max = ⌊log₂ w⌋`, where `d = 1`
and the exponent is

> **`E = φ(n)/2^{ℓ_max} ≈ n/(2w)`,   so rigidity is forced whenever  `b > E·log₂‖g^{(ℓ_max)}‖`.**

At the prize's own band (`n = 2^20`, `w = 4096` at rate 1/2, `b = 255`): `E = 2^{19}/2^{12} = 128`,
so the criterion is `255 > 64·log₂‖g^{(ℓ_max)}‖²`, i.e.

> **Every sporadic pair at prize scale must satisfy `‖g^{(ℓ_max)}‖² ≥ 16`** — its deepest-level ray
> defect cannot be small. Anything with a nearly-balanced deepest fold is **provably impossible**.

That is a genuine, unconditional, non-vacuous structural constraint on the adversary, and it is the
first one this programme has produced at prize scale. What it does *not* do is close the problem:
with the Newton floor `a ≥ w+1 = 4097`, mass `2a ≈ 8194` spread over the `2^8` coordinates of the
deepest level gives a typical `‖g‖² ≈ 2^{19}`, hence a bound of `2^{64·19} = 2^{1216}` against
`b = 255` — **short by a factor of **6.53** in the exponent (1409 bits), not by `2^{14}` — see §7d for
the exact computation and the crossover.

> **Correction to this note's own first draft**, which quoted the level-0 figure (`≈2^{12}` bits) as
> the distance to the prize. The tower reduces it to a factor of ~5. The archimedean route is far
> closer to the prize than the season has been assuming — and the remaining gap is not entropy
> against field size (Round 23's `W2`, a ratio of `2^{180683}`) but a **single small factor in one
> exponent**. That reframes what a rigidity proof at scale would have to supply: not a new currency,
> just a better handle on `‖g^{(ℓ_max)}‖` for the pairs that actually occur.

This is the same wall as Round 23's `W2` (`√q = 2^{127.5}` against `√C(n,t) = 2^{180810}`), now in
its sharpest and most local form: the comparison is between the **field size** and an
**archimedean norm of a ternary vector**, and the exponent is `φ(n)`, not anything about the code.
It also puts a number on Round 29's doubt: mechanism-completeness in the *strong, all-pairs* form is
not merely unproved at prize scale — the only unconditional route to it is short by a factor `2^12`
in bits.

## 8b. The attempt to close it, and exactly where it stops

Asked to prove the prize, the round produced one new theorem and one exact accounting of the
remaining deficit. **The prize is not proved.**

### 8b.1 What is new: the all-or-nothing level lemma

> **Theorem R-A.** For `u` odd, `x_u = σ_u(x_1)` — the Galois group permutes the row index with the
> pair held fixed. Hence within one fold level, a row is a characteristic-zero identity **iff every
> row of that level is**: the per-level accident count satisfies
>
> > **`d_ℓ ∈ {0, D_ℓ}` with `D_ℓ = #{r ≤ w : v₂(r) = ℓ} = ⌈w/2^{ℓ+1}⌉`.**

*Proof.* `F` has integer coefficients, so `σ_u(F(ζ^r)) = F(ζ^{ur})`; for `u` odd, `r ↦ ur` permutes
`{r : v₂(r) = ℓ}`. An automorphism sends 0 to 0. ∎

**Verified: 1760 (pair, level) instances across `(16,3,4), (16,3,5), (16,3,6), (32,3,4)`, zero
violations.**

Consequence: **the defect `δ` is not a free parameter.** A non-crystal pair with first accident
level `L` has `δ = Σ_{ℓ ≥ L} D_ℓ = ⌊w/2^L⌋` — so at prize scale the minimum defect is not 1 but
`⌊w/2^L⌋`, and the `δ = 1` stratum that §4 found last-to-die exists only when the accident sits at
the **top of the band** (`L = ⌊log₂w⌋`). Combined with §7e, which kills `L ≥ 12` outright at rate
1/2, the open window is `L ≤ 11`.

### 8b.2 The two routes, and their exact deficits

Both routes reduce to one inequality of the same shape — **field entropy versus configuration
entropy** — and both fall short by a computable factor.

| route | criterion for unconditional rigidity | at rate 1/2 | deficit |
|---|---|---|---|
| **archimedean** (R-S, §7c) | `b > (n/2w)·log₂(4a)` | 1792 bits vs 255 | **7.03×** |
| **first moment** (counting) | `w·b > n·H(α)`, `α = a/n`, `H` the ternary entropy | 1661954 vs 1044480 bits | **1.59×** |

The first-moment criterion is `L`-invariant — at first-accident level `L` the conditions number
`⌊w/2^L⌋` and the shape space is the pullbacks from level `L`, of entropy `(n/2^L)H(α)`, so the two
`2^L` cancel. It is therefore a single inequality for the whole tower, and it is the better of the
two by a factor of 4.4. Evaluated at all four rates with `a ≤ m = k+σ`:

| rate | `w` | `m = k+σ` | maximising `a*` | `n·H` bits | `w·b` bits | **deficit** |
|---|---|---|---|---|---|---|
| 1/2 | 4096 | 528401 | 349525 | 1661954 | 1044480 | **1.59×** |
| 1/4 | 4096 | 266241 | 265989 | 1580391 | 1044480 | **1.51×** |
| **1/8** | 4096 | 135169 | 134917 | 1132492 | 1044480 | **1.08×** |
| 1/16 | 2048 | 67585 | 67458 | 715587 | 522240 | **1.37×** |

> **The closest the prize comes to being provable is rate 1/8, where the first-moment criterion
> misses by 8%** — 88012 bits out of 1132492. At rate 1/2 the maximiser is interior
> (`a* = n/3`, the trinomial peak, `H = log₂3`) and the deficit is the clean constant
> `(n/w)·log₂3 / b = 256·1.585/255 = 1.59`. At rates 1/4, 1/8, 1/16 the constraint `a ≤ m` binds, the
> maximiser sits at the boundary `a* ≈ m`, and the deficit falls.

### 8b.3 Why the two routes do not combine

The natural move is to run the union bound only over shapes that survive the archimedean constraint.
It does not help: at `b = 255` the archimedean constraint at `L = 0` reads
`‖g^{(0)}‖² ≥ p^{2D₀/φ(n)} = 2^{1.99} ≈ 4`, i.e. *at least four coordinates fail antipodal pairing* —
a condition satisfied by all but an exponentially small fraction of ternary vectors. It removes
`O(log n)` bits from an entropy of `1.6·10^6`. The two currencies are not additive here, and the
season's `W2` reading survives in the new coordinates: the archimedean bound prices a *single*
configuration, the union bound prices the *space*, and neither prices what the other does.

### 8b.4 What would close it

The gap is now a single number per rate, and three things would move it:

1. **A better shape count.** `n·H(a/n)` counts all ternary vectors of that density. The pairs that
   actually arise are symmetric differences of two agreement sets of a *codeword-carrying* pair, and
   nothing in the count uses that. A factor `2^{88012}` at rate 1/8 is `0.084` bits per coordinate —
   **any structural restriction worth a twelfth of a bit per coordinate closes rate 1/8.**
2. **A second moment.** The first moment is an upper bound on the expected count; the milestone needs
   the count to be zero, and the corpus's own `SPORADIC.COLLAPSE.IS.CAPACITY` verifies the
   zero/nonzero dichotomy 20/20 at small cells, i.e. the first moment is *empirically sharp*. Making
   that rigorous is a concentration statement, not a new bound.
3. **Dependence between the rows.** The count treats the `w` congruences as independent. Theorem R-A
   says they come in `Galois orbits` of size `D_ℓ`, and the corpus measures the resultant-ideal
   dependence as an `O(1)` correction. If the true dependence were even mildly super-constant it
   would move the deficit — but nothing measured so far suggests it is.

**None of these is available now, and the prize is not proved.**

## 9. The three registered jobs from `SESSION_SYNTHESIS` §8

1. **Round 30 (partial pullback with `e = 2`, the MCA analogue of the corpus's non-block family) —
   ANSWERED, kill criterion met.** `experiments/prize_round30_partial_pullback_20260815.py`. For
   pullback (adversarial) pairs, the direction set witnessed by the `e = 2` stratum **equals** the
   level-`s` direction set in **40/40 trials** at `(q,n,k,m,a,e) = (97,32,8,4,3,2)` and
   `(193,…)`, with **zero** extra directions at either level. The `e = 2` shape adds nothing beyond
   the quotient functor; the corpus's non-block PTE family has **no MCA analogue at `n = 32`**.
   *A first draft of that script measured the wrong thing* — it ran the stratum against **random**
   pairs and compared with `N·q^{1−σ_s}`; but P-P3 is a construction whose descent needs
   `f₁+γf₂` constant on each full coset, which a random pair satisfies with probability
   `q^{−(m−1)a}`. Random pairs duly followed the **generic** law (measured 0 against a "pullback"
   prediction of 11.5/trial and a generic prediction of `1.3·10^{−5}`). Corrected and recorded in
   the script's docstring.
2. **The `image` rows — LANDED, prediction upheld.** All 12 rows present (`424/424`, 0 errors).
   `minvan_div = null` in **11 of 12**: no vanishing polynomial of degree `≤ 4` on the divisor image,
   exactly the registered prediction *"no invariant"*. The single exception is
   `(q,n,k,σ) = (97,16,8,3)`, which reports a **genuine degree-1** relation — one linear form
   vanishing on all 4368 image points. That cell has `t = 5` and `n−k = 8`, so the syndrome window
   is short; it is flagged, not explained, and is the one open row.
3. **The Johnson-window sweep — RUNNING.** `experiments/prize_johnson_window_sweep_20260815.py`,
   1198 cells sampled at random from `σ ∈ [1, σ_Johnson)` across `n ∈ {8,…,32}`, five processes,
   checkpointed to `notes/data_johnson_window.jsonl`, self-test green (reproduces the banked
   `B = 57` at `(97,16,4,2)`). It records `maxB/model`, the position `x = σ/σ_J` in the window, the
   2-adic valuations of `σ, t, k+σ`, and the coset/fold profile of the argmax witness, so that "an
   interesting radius" would show up as an outlier in the ratio. Report with `--report`.
   **Engine replaced mid-run** by `experiments/fast_cell_20260815.py`, which computes the syndrome
   from the closed form for the dual of a shortened RS code — `H_{j,i} = x_i^j/π'_A(x_i)`, the
   residue form of Round 24 `Y1` — instead of a Gaussian elimination per agreement set. Validated
   against `Cell`: **identical bad-direction sets** on five cells, 14–21× faster build; the sweep
   now runs on 7 processes.
   **First correction, on 21 rows:** the raw ratio appeared to rise monotonically with position in
   the window (`0.03` at `x ≈ 0.15` to `1.09` at `x ≈ 0.85`). That was an artifact — the five-term
   model omits the trivial cap `B ≤ q+1`, and at `σ = 1` the measured `B` saturates it *exactly*
   (`338 = q+1` at `q = 337`, `402` at `q = 401`, `114` at `q = 113`). That saturation is itself a
   clean confirmation of Corollary `P-P3′`: at surplus 1 the rank-`≤1` condition on a `2×1` matrix
   is vacuous, so every agreement set witnesses a direction and `B` fills the whole projective line.
   With the cap applied the window is **flat** — mean ratio `0.98–1.13` in every decile bin and at
   every `σ` and `v₂(σ)`. **On the evidence so far, no radius in the Johnson window is special.**

## 10. Fences

Theorem R-D and Theorem R-G are proved above. Theorem R-F is proved above; its **bound** uses AM–GM
and is loose (one to two orders of magnitude on the measured cells), and its **threshold values** in
§7 are the output of an exhaustive char-0 computation whose necessary condition (`p ∣ gcd_r N(x_r)`)
is a **superset** — so `P` as printed is an upper bound for the true threshold, and §6 shows it is
*attained* at the two cells where the sweep was run. The `0 ∈ A` gauge over-counts rotation classes
by a bounded factor; only the **set** of lines is claimed, never the multiplicities. The Zeeman
scans are exhaustive censuses at every prime `p ≡ 1 mod n` in the stated range, so their zeros are
genuine zeros. §8's bit ledger is arithmetic on the theorem, not a measurement. Round 30's Part B
(exhaustive at `n = 16`) is reported in the script but not used here: its witness-shape classifier is
too coarse at `m = 4` and needs the full occupancy profile before anything is read off it.
**The prize is not proved.** `HANDOFF.md` untouched per instruction.
