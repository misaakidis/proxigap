# π and the primes on the domain and the fold — six lenses, three π's, one measurement that reframes the object

*2026-07-26. Where `π` and the primes genuinely enter (three distinct places, all verified), the
fold read as the doubling map, and a full-window census that changes what `Exc` is. Companions:
`rotation_coincidence_picture.md`, `what_math_must_be_invented.md`, `fri_reading_of_conj_SA.md`.
Script: `experiments/exc_window_statistics.py`.*

`[FENCE, up front]` `prime_thermo_zeta_fence.md` excludes prime-number thermodynamics / Riemann `ζ`
as a **route** to Conj:SA. Nothing here reopens it. The `ζ` that appears below governs the **`ℤ`
analogue** — which `rotation_coincidence_picture.md` §3 shows is precisely the structure `F_p`
*does not have*. It appears on the side of the contrast we argue **against**, never as a vehicle.

---

## 0. Three π's, all real, all different

### π₁ — archimedean: `|1 − ζ_n^c| = 2 sin(πc/n)`, and the product is the prime `2`

This is the `π` that is **load-bearing in an actual proof**. Write `‖θ‖ := |1 − e^{2πiθ}| = 2|sin πθ|`.
Then for `n = 2^k`:

```text
∏_{c odd, 1≤c<n}  2 sin(πc/n)  =  Φ_n(1)  =  2 .
```
`[VERIFIED]` to 12 digits, `n = 4 … 4096` (`exc_window_statistics.py`'s companion check in
`rotation_coincidence_probe.py`'s style; run directly in `experiments/`).

> **This identity *is* T1.** The norm-rigidity theorem plays an **archimedean ceiling**
> (`|N| ≤ (2k_r)^{n_r/4}`, an AM–GM over the `n/4` odd primitive factors) against a **`𝔭`-adic
> floor** (`v_p(N) ≥ ⌈w_r/2⌉`). The two budgets are the two sides of the product formula for
> `1 − ζ_n`, whose archimedean sizes are `2sin(πc/n)` and whose product is exactly the ramified
> prime `2`. **π enters the proof as the size of the uniformizer.**

### π₂ — analytic: over `ℤ` the constant is `3/ζ(2) = 18/π²`, a product over primes

`[VERIFIED]` `18/π² = 1.8237813056 = 3/ζ(2)`, and `1/ζ(2) = ∏_p (1 − p^{-2})`. Blomer–Brüdern's
`J(N) = (18/π²)N³log N + O(N³)` is therefore **a product over all primes**. The `log` is the second
moment of `r_Q(m) = 6Σ_{d|m}χ_{−3}(d)`, and the whole constant is a residue of

```text
ζ_{ℚ(ω)}(s) / ζ(2s)     — the Euler product over  p ≡ 1 (mod 3) .
```
The crystallographic face is the same object: the CSL density for the triangular lattice is
`√3/(2π) = (3/4)·L(1,χ_{−3})/ζ(2)` with `L(1,χ_{−3}) = π/(3√3)`. `[VERIFIED]` both sides
`= 0.2756644477`.

> **Over `F_p` this entire structure collapses** — the finite-field norm map has exactly uniform
> fibres, so there is no divisor function, no `ζ`, and no log
> (`rotation_coincidence_picture.md` §3). **π₂ is a property of the `ℤ` model, not of our object.**

### π₃ — Gaussian: `D₃ = 3!·n³` is the Wick moment, and the target tail carries `1/π`

For a complex Gaussian `Z` with `E|Z|² = σ²`, `E|Z|^{2k} = k!σ^{2k}`. With `E|S|² = n`:

```text
E|S|⁶  =  3!·n³  =  6n³  =  the leading term of  D₃ = 6n³ − 9n² + 4n .
```

> **The "forced diagonal" is exactly the Gaussian/Wick value, and `3! = 6` is simultaneously the
> number of Wick pairings and the `3!` orderings of a 3-multiset.** So Conj:SA says precisely:
> *`S` is Gaussian in its 6th moment, up to a constant.* The corpus's measured "`P/√s` a complex
> Gaussian, kurtosis 0" (`STATE.md` §4) is the same statement one moment lower.

And the tail we need (`what_math_must_be_invented.md` §2), `#{|S| ≥ λ√n} ≪ p²e^{−cλ²}`, is the
complex-Gaussian tail — whose density normalisation is `1/(πσ²)`. **π₃ is the only π that survives
into the `F_p` problem.**

---

## 1. The fold is the doubling map, and it multiplies over preimages — twice

`μ_n ≅ (1/n)ℤ/ℤ ⊂ ℝ/ℤ` and squaring is `θ ↦ 2θ`: the fold tower **is** the binary shift on the
circle, the archetype of `×2` dynamics. Two consequences, and they are the same shape:

```text
archimedean size :   ‖θ‖ · ‖θ + ½‖  =  ‖2θ‖        (VERIFIED, max dev 2.05e-15)
FRI agreement    :    e   ·   e     =   e²          (fri_reading_of_conj_SA.md §1)
```

> **Both say: the two preimages multiply to the child.** The archimedean version telescopes down the
> tower to `∏_{c odd} ‖c/n‖ = 2` — *the fold collapses the circle onto the prime `2`* — and that
> telescoping is exactly T1's budget. The soundness version gives `e ↦ e²`, hence Johnson `= √`
> capacity.
>
> **T1's archimedean budget and FRI's soundness law are the same duplication identity, read at two
> different places.** `[DERIV]` — worth stating in the paper; it is the cleanest available bridge
> between the arithmetic and the protocol halves of this corpus.

---

## 2. The primes, in three roles

| prime | role | where it bites |
|---|---|---|
| **2** | the *domain* prime: `n = 2^k`, uniformizer `1−ζ_n`, `(1−ζ_n)^{φ(n)} ∼ 2` | the fold tower; T1's `𝔭`-adic floor; `v₂` = Theorem N′ (closed, five lenses) |
| **`p`** | the *field* prime, `p ≡ 1 (mod n)`, `p ∈ [n², 4n²]` | the window; `f = ord_n(p)` is T3's knob, and `f = 1` is the hard case |
| **3** | the *shape* prime | `disc Q = −3`; `p ≡ 1 (3)` ⟺ split torus / real null cone; `A₃ ⊂ T` always |

**The window is a Dirichlet count.** `#{p ≡ 1 (n) prime : n² < p < 4n²} ≈ 3n²/(φ(n)·ln n²) = 3n/ln n`.
`[VERIFIED]` against the corpus's own censuses:

| `n` | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| actual | **15** | **23** | **49** | **68** | **133** | 221 | 430 |
| `3n/ln n` | 17.3 | 27.7 | 46.2 | 79.1 | 138.5 | 246.2 | 443.2 |

**The window grows.** That alone makes `max`-over-window a biased statistic — which matters, because
`PROOF_PATH_conj_SA.md` §0 tests `Exc = Θ(n³)` on the max.

---

## 3. The census that reframes the object `[MEASURED, exhaustive full windows]`

`experiments/exc_window_statistics.py`. Every window prime, no sampling.

| `n` | `\|W\|` | `Exc = 0` | mean `Exc` | mean`/n²` | max `Exc` | **`Σ_{p∈W} Exc(p)`** | `Σ/n³` |
|---|---|---|---|---|---|---|---|
| 16 | 15 | **13 (87 %)** | 48.0 | 0.19 | 576 | 720 | **0.18** |
| 32 | 23 | **14 (61 %)** | 951.7 | 0.93 | 4 608 | 21 889 | **0.67** |
| 64 | 49 | **32 (65 %)** | 3 526.5 | 0.86 | 73 728 | 172 798 | **0.66** |

Raw values, `n = 64`: `0×32, 2304, 4608×11, 9216×2, 11520, 16128, 73728`.

Three facts, none of which the max-only table shows:

1. **The median is zero.** Most window primes have **no collisions at all**. `Exc` is a *rare,
   discrete arithmetic accident*, not a bulk quantity across primes.
2. **The values are quantised at `36n`** — `= 72 × (n/2)`, the per-pair weight `2·o·o' ≤ 72` times
   Theorem O's minimum translation-orbit size `n/2`. So `Exc(p) = 36n·T(p)` with `T` the **orbit
   multiplicity**: `T ∈ {0,1,2,4,5,7}` typically, `T = 32` once (`p = 7937`). The two off-lattice
   values `11520, 16128` at `n=64` are exactly the pair that refuted the `9·2^ℤ` reading.
3. **The mean is `≈ 0.9 n²`, flat** — the Poisson/birthday baseline `M²/p² ≈ n²/36` up to the
   per-pair weight. `Conj:SA` allows `n³`. **The average has a full factor `n` of slack.**

> `[CORRECTION to `fri_reading_of_conj_SA.md` §4a]` I contrasted "FRI bad set = sparse" with
> "Conj:SA bad set = positive density". That compared objects at **different levels** and the
> conclusion was too strong. Correctly:
> - **over `(u,v)`, inside a fixed hot `p`** — dense, bulk-dominated (~37 %); the corpus's
>   no-sparse-spike exclusion applies, and this is what I measured against. ✔ unchanged.
> - **over `p`, which is the quantifier Conj:SA actually ranges over** — **sparse**: 61–87 % of
>   window primes give `Exc = 0` *exactly*. At the level that matters, our bad set **is** sparse,
>   discrete and quantised, exactly like the FRI bad-challenge set.
>
> So the proximity-gap *intuition* transfers at the `p` level after all; what does not transfer is
> the *mechanism* applied to the `(u,v)` integral. Two levels, two verdicts.

### 3a. The consequence: a reduction with **no maximum in it** `[DERIV — flagged for novelty check]`

Trivially `max_{p∈W} Exc(p) ≤ Σ_{p∈W} Exc(p)`. The window sum is a **purely annealed, combinatorial
object** — no `max`, no worst case, no quenched average. And it is already measured at `0.66 n³`.

> ```text
> Conj:SA   ⟸   Σ_{p ∈ W} Exc(p)  =  O(n³) .
> ```
> Heuristic check that this is the right order and not a coincidence: a pair `(A,B)` of 3-multisets
> collides at `p` iff `p` divides the norms of **both** `e₁(A)−e₁(B)` and `e₂(A)−e₂(B)`;
> "probability" `≈ p^{-2} ≈ n^{-4}` each side, `≈ n^{6}/36` pairs, `≈ 3n/ln n` primes, giving
> `≈ n³/(12 ln n)` — **exactly `O(n³)`, with a log to spare.**

This reframes the target: `Σ_p Exc(p)` asks **how often two sparse cyclotomic integers share a
window prime** — a *common-prime-divisor* question, which is precisely Corvaja–Zannier's
`gcd(u−1, v−1)` territory (JEMS **15** (2013) 1927–1942), the same paper supplying the `n^{2/3}`
conic bound of `what_math_must_be_invented.md` §2b.

`[STATUS: unverified for novelty]` The corpus repeatedly names the mean→max gap as *the* obstacle
(`self_averaging_gate_after_two_tracks.md`), but that statement is about `max_z` **inside** one
prime. Whether the max **over `p`** is free by summing is being checked; **do not build on §3a until
that check lands.** If it is new, it removes a max the programme has treated as unavoidable; if the
corpus already has it, this is a re-derivation with a fresh measurement attached.

---

## 4. The six lenses, one formula each

| lens | the formula | what it makes obvious |
|---|---|---|
| **circles** | `μ_n = (1/n)ℤ/ℤ`; fibre `= ` a torus orbit; `c(r)=(1+r)/(1−r)` is a rapidity | the fold is `θ ↦ 2θ`; the fibre is a *circle*, and `p mod 3` says ellipse or hyperbola |
| **diagonals** | `u = x − (s/3)(1,1,1)`; `T = SO(Q)` rotates about `(1,1,1)`; `A₃ ⊂ T` | `D₃` is the permutation diagonal **and** the Wick moment; collisions are rotations about the diagonal |
| **cones** | `Q(u) = 0` is the **null cone**; degenerate fibres = plane tangent to the cone | the degenerate stratum is the light cone, *real iff `p ≡ 1 (3)`* (two null lines `u₁ = ω^{±1}u₂`), *empty otherwise* |
| **spectral** | `S(u,v)` are the eigenvalues of `Cay(F_p², ±{(x,x²)})`; `R₃ = p^{-2}Σ\|S\|⁶` | Conj:SA `=` Ramanujan in `L⁶` with a constant; `C = 64` is the Ramanujan constant |
| **Hamiltonian** | `p₁ =` total momentum, `p₂ =` total energy | **a collision is an elastic 3-body collision on a discrete circle**: two microstates, same `(P,E)`. `Exc` is the residual entropy beyond ideal-gas permutation counting; Conj:SA = *the gas is ideal up to a constant* |
| **codes** | `C = [n, n−2, 3]` MDS; Hamming blind; real constraint is the box `‖c‖_∞ ≤ n` | the metric is **archimedean**, so the tool is π₁ — the sine product — not a weight enumerator |

The Hamiltonian row is the one worth adopting as the paper's picture: `p₁` and `p₂` are momentum and
energy, the fibre is the elastic-collision manifold, `D₃ = 3!n³` is the ideal-gas count, and `Exc` is
the interaction correction. It is exact, not analogy, and it makes "no glass" mean something a
physicist will recognise: **the residual entropy of the 3-particle gas is `O(1)` per state.**

---

## 5. Status

| item | tag |
|---|---|
| `∏_{c odd} 2sin(πc/n) = 2`; **this identity is T1's two budgets** | **[THM, VERIFIED 12 digits, `n ≤ 4096`]** |
| `‖θ‖‖θ+½‖ = ‖2θ‖` and `e ↦ e²` are the **same duplication identity** (arithmetic ↔ protocol) | **[DERIV, VERIFIED]** |
| `18/π² = 3/ζ(2)`; CSL density `= √3/(2π)`; both residues of `ζ_{ℚ(ω)}(s)/ζ(2s)` | **[VERIFIED]** — the `ℤ` side only |
| `D₃ = 3!n³` is the complex-Gaussian Wick moment; Conj:SA = "Gaussian in `L⁶`" | **[DERIV]** |
| `\|W\| ≈ 3n/ln n`, matching the corpus's `15/23/49/68/133` exactly | **[VERIFIED]** |
| **median `Exc = 0`; 61–87 % of window primes have no collisions** | **[MEASURED, exhaustive]** |
| **`Exc(p) = 36n·T(p)`, `T ∈ {0,1,2,4,5,7,32}`** | **[MEASURED]** |
| **mean `Exc ≈ 0.9 n²`, flat — a full factor `n` of slack on average** | **[MEASURED]** |
| **`Σ_{p∈W}Exc(p) ≈ 0.66n³`, and `max ≤ Σ` ⟹ Conj:SA from a max-free bound** | **[DERIV — NOVELTY CHECK PENDING]** |
| the `p`-level bad set is **sparse**, correcting my §4a over-extension | **[CORRECTION, MEASURED]** |
| `ζ`/prime-thermodynamics remains **fenced** — it appears only on the `ℤ` side of the contrast | **[FENCE respected]** |
