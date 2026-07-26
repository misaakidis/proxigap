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

> ### `[NOVELTY CHECK — three of the four items below are ALREADY BANKED. Credit corrected.]`
> `PROOF_PATH_conj_SA.md` §0 reports only the max, which is what sent me looking — but
> **`targetE_excess.md` carries the distribution and had all three facts first**:
> - **zero-majority:** `:60–66`, "**Most primes in the window have excess exactly zero; a few carry
>   all of it**" — fractions `0.77, 0.62, 0.68, 0.22, 0.39, 0.27` at `s = 24…64`. Corroborated in
>   `avg_over_p_gcd_attempt.md:36`, `paper_background_pre_session.md:708`,
>   `anchored_ladder_field_design.md:155`. Only the word *median* is new.
> - **mean `≍ n²`:** `:39–57`, and with the **mechanism** — `E_p[excess] ≍ N₃ = n⁶/p²`, the corpus's
>   own annealed term, 12 measured values. My `0.9n²` matches; but the ratios there swing `0.46–2.67`,
>   so the honest relation is **`≍`, not `∼`** — I should not have written `≈ 0.9n²` as if it were an
>   asymptotic.
> - **quantisation:** `:68–72` **`[THM]`**, modulus `72n` from the `μ_n`-orbit action, cross-validated
>   independently in `excess_reconciliation.md:9–19`, **with the sub-integer values already explained
>   as a stabiliser effect**. My "`36n`" is exactly `72n/2` — the stabiliser-halved case, not a new
>   modulus. Corrected.
>
> `[DISCREPANCY — unresolved, do not quote either number until settled]` At `n = 64` I measure **65 %**
> zero, the corpus reports **27 %**. The windows differ: mine `[n², 4n²]`, `targetE_excess.md:43` uses
> `[0.5n², 2n²]`. A direct re-run on both windows is needed.
>
> `[BURNED WORD]` `route1_character_attack.md:82–86` retracts an earlier reading that called the
> excess "**sporadic**" — it was a sampling artifact from primes far above `n²`. Say "median zero on
> the window", never "sporadic".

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

### 3a. Removing the max over `p` is free — and that is a **diagnostic, not a shortcut** `[DERIV; novelty checked]`

Trivially `max_{p∈W} Exc(p) ≤ Σ_{p∈W} Exc(p)`, so

```text
Conj:SA   ⟸   Σ_{p ∈ W} Exc(p)  =  O(n³) ,
```
an object with **no maximum in it** — purely annealed. `[NOVELTY: the step is ABSENT from the
corpus and is not contradicted by anything.]` The corpus's only average→pointwise move is Markov,
which gives *almost all* primes, not all (`avg_over_p_gcd_attempt.md:111`). Also confirmed: the
standing "the mean→max gap is THE obstacle" line (`self_averaging_gate_after_two_tracks.md:13,42–47`)
is about **`max_z` inside one prime** (`~p²` syndrome fibres at fixed `p`) — it does **not** block
the max-over-`p` direction.

> ### But it buys almost nothing, and that is the finding `[MEASURED]`
> At `n = 64`: `Σ_p Exc = 0.66n³` against `max_p Exc = 0.28n³` — **a ratio of 2.4**. One prime
> carries ~40 % of the whole window sum. (Independently recorded as heavy-tail condensation:
> `PROOF_PATH_conj_SA.md:454–456`, "one term dominating at `n=64`, bulk-dominated at `n=128`".)
> So bounding the sum is the *same* target with a constant of order 2, **not an easier one.**
>
> **What that actually tells us is worth more than a shortcut would have been:** there is **no
> meaningful quenched-vs-annealed gap over the primes.** The worst case over `p` costs a factor
> `≈ 2.4`, not a factor `n` and not a factor `log n`. So the difficulty of C1 is **not** in the
> quantifier over `p` at all — it is entirely inside a single prime's annealed value. The name
> "arithmetic self-averaging / no glass phase" points at the wrong coordinate.

`[RETRACTION of my own suggestion]` I proposed reading `Σ_p Exc(p)` as "how often two sparse
cyclotomic integers share a window prime" and pointing it at Corvaja–Zannier. **That is already
done, and exhausted** — `avg_over_p_gcd_attempt.md` is exactly that note: `p | gcd(N₁,N₂)` with
`N_i = Norm(F_i(ζ))`, BCZ/CZ/Levin swept. It fails for a specific reason worth remembering: the
measured gcd smallness (`log gcd / log|N| → 0`, ratios `0.416 … 0.030` for `n=16…256`) is about
**small** primes, whereas the accident primes sit at `p ≍ n²`; the tail actually needed is
`Σ_ζ log gcd ≤ Cn⁴` and it is measured at `≈ 1.6n⁶`. The note's own verdict is **CIRCULAR**: the
bound reduces to `Σ_p excess ≤ φ(n)·Σ_p excess`.

The other known route to the window sum is also dead: double counting
(`targetE_resultant_and_fold.md:31–35`) gives `Σ_p excess ≲ n⁷/log n`, **vacuous** against the
measured `0.66n³`.

> **Net.** The step is new and free; the object it reduces to is old, measured, only `2.4×` above
> the max, and has two dead routes. Bank it as a **localisation of the difficulty**, not as a lead.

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
| median `Exc = 0`; 61–87 % of window primes have no collisions | **[MEASURED — but ALREADY BANKED**, `targetE_excess.md:60–66`; `n=64` fraction conflicts 65 % vs 27 %, different windows, **unresolved]** |
| `Exc(p) = 36n·T(p)` | **[ALREADY THM]** as modulus `72n` (`targetE_excess.md:68–72`); my `36n` is the known stabiliser-halved case |
| mean `Exc ≍ n²` — a full factor `n` of slack on average | **[ALREADY MEASURED + MECHANISM]** `= N₃ = n⁶/p²` (`targetE_excess.md:39–57`); relation is `≍`, not `∼` |
| `max_p ≤ Σ_p` removes the max quantifier | **[NEW step, ABSENT from corpus]** — but the ratio is only `2.4`, and both routes to `Σ_p` are dead (double-count **vacuous**, norm-GCD **circular**) |
| **the worst case over `p` costs a factor `2.4`, not `n` — so C1's difficulty is NOT in the `p` quantifier** | **[DERIV + MEASURED]** — the useful finding |
| the `p`-level bad set is **sparse**, correcting my §4a over-extension | **[CORRECTION, MEASURED]** |
| `ζ`/prime-thermodynamics remains **fenced** — it appears only on the `ℤ` side of the contrast | **[FENCE respected]** |
