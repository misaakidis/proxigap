# THEOREM B — the Galois/norm descent. S-B is PROVED in an explicit range, and the ceiling moves below `r_E`
**2026-08-12.** Attacks `notes/STEP_SB_is_KKH_lemma1_20260812.md` §5 (the open zero-fibre).
Code `experiments/theoremB_norm_descent.py`, `experiments/theoremB_coset_saturates_rE.py`;
data `notes/data_theoremB_norm_descent.txt`, `notes/data_theoremB_coset_rE.txt`.

**Two results.**

> **(I) [PROVEN]** S-B — the last open link — holds unconditionally whenever
> `h·log₂p > (n/2)·log₂ min(j, n−j, n/2)`. In that range the mod-`p` solution set is
> *exactly* the char-0 one, so **S-A + S-B = THE STEP is closed there**. Verified at
> **0 failures / 108 cells**, and the key inequality is **attained**, so the method is sharp.
>
> **(II) [PROVEN modulo one named input]** The char-0 solutions are not a curiosity — they
> are an explicit **attack ladder**, and at `ρ = 1/4, 1/8, 1/16` its first biting rung sits
> **strictly below `r_E`**. The program's headline `δ* = r_E − Θ̃(1/n)` is therefore **wrong
> below rate 1/2**: `δ*` is at least 640–1840 grid steps under `r_E` there.

---

## 1. The second moment: priced, and closed out

The finished run (`data_step_SB_second_moment.txt`, parts (1)+(2)) settles the instrument
question. At `p = 1153, j = 8, h = 1`:

| quantity | value |
|---|---|
| `R = Σ_v f(v)²` (exact) | 180 324 |
| `√R` — the Cauchy–Schwarz bound on `f(0)` | 424.6 |
| `f(0) = N` (truth) | **70** |
| equidistributed prediction `p·(C(n,j)/p)²` | 143 646 |
| share of `R` contributed by the zero fibre | **2.7 %** |

`R` is within 25 % of its equidistributed value, and the fibre we care about supplies 2.7 %
of it. **The second moment is not merely lossy on the zero fibre — it is blind to it**: any
bound of the form `f(0) ≤ √R` must pay `√(#fibres)`, and no sharpening of `R` can help while
`R` is dominated by fibres other than `0`. Closed. The instrument below is different.

## 2. Theorem B

Setup as always: `ℒ = μ_n ⊂ 𝔽_p^×`, `n = 2^b'`, `p ≡ 1 (mod n)`, `w ∈ 𝔽_p` of order `n`,
`ζ ∈ ℂ` a primitive `n`-th root of unity. For `S ⊆ ℤ/n` with `|S| = j`, put
`F(x) := Σ_{α∈S} x^α ∈ ℤ[x]`, so that `Â(i) = F(w^i)` in `𝔽_p`.

**Lemma B1 (splitting).** `p` splits completely in `ℚ(ζ_n)`. Fix the prime `𝔭₀` over `p` with
`ζ ↦ w`. For `i` coprime to `n`, `σ_i : ζ ↦ ζ^i` is a Galois element and
`F(w^i) ≡ 0 (mod p) ⟺ F(ζ) ∈ σ_i^{-1}(𝔭₀) =: 𝔭_{(i)}`, and the `𝔭_{(i)}` are **distinct**
primes of norm `p`. ∎

Hence with `I := {i odd, 1 ≤ i ≤ h}`, `|I| = ⌈h/2⌉`:

> `∏_{i∈I} 𝔭_{(i)}` divides the ideal `(F(ζ))`, so **either `F(ζ) = 0` in char 0, or
> `p^{⌈h/2⌉} ≤ |N_{ℚ(ζ_n)/ℚ}(F(ζ))|`.**

**Lemma B2 (the norm is small — the new ingredient).** `Φ_n(x) = x^{n/2}+1`, so reducing `F`
in the `ℤ`-basis `{ζ^β}_{β<n/2}` gives `F(ζ) = Σ_{β<n/2} ε_β ζ^β` with
`ε_β = 1_S(β) − 1_S(β+n/2) ∈ {−1,0,1}` — **the same `ε`, and the same map `Ψ`, as
`STEP_SB_is_KKH_lemma1` §1.** For `|d| < n/2`, `Σ_{u odd} ζ^{ud} = (n/2)·[d=0]`, so Parseval
*on the primitive roots alone* reads

> **`Σ_{u odd} |F(ζ^u)|² = (n/2)·‖ε‖₂²`**,  and AM–GM gives
> **`|N(F(ζ))| = ∏_{u odd} |F(ζ^u)| ≤ (‖ε‖₂²)^{n/4}`.**

Finally `‖ε‖₂² = #{β < n/2 : exactly one of β, β+n/2 lies in S} ≤ min(j, n−j, n/2)`. ∎

> ### THEOREM B [PROVEN]
> Let `S ⊆ ℤ/n`, `|S| = j`, with `Â(i) ≡ 0 (mod p)` for `i = 1,…,h`. If
> > **`p^{⌈h/2⌉} > ( min(j, n−j, n/2) )^{n/4}`,  equivalently  `h·log₂p > (n/2)·log₂ min(j,n−j,n/2)`,**
>
> then `Â(i) = 0` in **characteristic zero**, and Theorem A applies verbatim: `S` is a union of
> cosets of the subgroup of order `M = 2^{ν+1}` (`2^ν ≤ h < 2^{ν+1}`), and the solution count is
> exactly `C(n/M, j/M)`.

*The descent through even `i` survives the same hypothesis.* At level `ℓ` the parameters are
`n_ℓ = n/2^ℓ`, `j_ℓ = j/2^ℓ`, `h_ℓ = ⌊h/2^ℓ⌋`, and the condition reads
`h_ℓ log₂p > (n_ℓ/2) log₂(min/2^ℓ)` — the level-0 condition divided by `2^ℓ` **and** with a
strictly smaller right-hand side. So level 0 implies every level. ∎

### 2.1 Verification — 0 failures / 108 cells, and the bound is *attained*

`experiments/theoremB_norm_descent.py`, exact integer arithmetic (the norm computed as the
determinant of the negacyclic circulant of `ε` over `ℤ`, cross-checked against
`∏_u |F(ζ^u)|`):

| check | result |
|---|---|
| AM–GM bound violated on any of the `3^8−1` vectors `ε` | **0** |
| Theorem B contradicted on any `(p, j, h)` cell | **0 / 108** |
| `max_{ε≠0} |Norm|` | **2401 = 7⁴**, at `ε = (−1,−1,−1,0,−1,1,−1,−1)` |
| the AM–GM surrogate `(n/2)^{n/4} = 8⁴` | 4096 |
| **tightest case `|Norm|/bound`** | **1.0000** |

The bound is **exactly attained** at `‖ε‖² ∈ {1,2,3,7}`. So Lemma B2 cannot be improved by
more than the `‖ε‖² ≤ n/2` versus `n/2 − 1` slack — **0.77 bits of `p` at `n = 16`**. *This
method is sharp; its range is its range.*

Cells where the hypothesis fires and confirms include `(p,j,h) = (17,8,6)`: `N = N₀ = 2`, and
`(3169,6,1)`: `N = N₀ = 56`. Cells where it is silent and accidentals really do exist —
`(17,8,1)`: `N_acc = 688` — are exactly the ones where `p^{⌈h/2⌉} < (min)^{n/4}`.

### 2.2 What Theorem B gives at the prize — in the model case

With `j = n(1−δ)`, `h = j − k = n(1−δ−ρ)`, `min(j,n−j) = n·min(δ,1−δ)`, the hypothesis is

> **`1 − δ − ρ > log₂( n·min(δ,1−δ) ) / (2 log₂|𝔽|)`.**

At `n = 2^20`, `log₂|𝔽| = 255`:

| `ρ` | Johnson (old floor) | **Theorem B** | `r_E` | remaining |
|---|---|---|---|---|
| 1/2 | 0.29289 | **0.46296** | 0.49608 | 0.03312 |
| 1/4 | 0.50000 | **0.71433** | 0.74680 | 0.03247 |
| 1/8 | 0.64645 | **0.84099** | 0.87284 | 0.03186 |
| 1/16 | 0.75000 | **0.90494** | 0.93616 | 0.03122 |

**Fence — read this before quoting the table.** This is a theorem about *Fourier vanishing*,
i.e. the model received word `f₁ = x^j` with `deg f₁ = |A|`. It is an unconditional
**beyond-Johnson list-size theorem at that received word** — for `f = x^j` the list is exactly
`C(n/M, j/M)·[M | j]`, computed, not bounded. It is **not yet** a bound on `ε_mca`, because
the general line still needs the Fiber-Rigidity reduction (`DERIVATION` §5) to get there. The
column is "the floor for the structured/extremal frame", not "the proved floor for the prize".

### 2.3 Why it stops where it stops — the one-line diagnosis

Theorem B is a **determinant** bound: it says a nonzero element of an ideal of norm
`p^{⌈h/2⌉}` cannot have all conjugates small. The truth is a **counting** bound: the ideal,
viewed as a sublattice of `ℤ^{n/2}` of index `p^{⌈h/2⌉}`, is expected to meet the box
`{−1,0,1}^{n/2}` in `≈ 3^{n/2}/p^{⌈h/2⌉}` points, empty once `h·log₂p > n·log₂3`. Compare:

> | | threshold on `h·log₂p` | at the prize |
> |---|---|---|
> | determinant (Theorem B, **proved**) | `(n/2)·log₂(δn) ≈ 9.4 n` | `δ ≤ 0.4630` |
> | counting (Gaussian heuristic, **open**) | `n·log₂3 ≈ 1.585 n` | `δ ≤ 0.49378` |

**The whole residual gap is the factor `log₂(δn)/(2·log₂3) ≈ 6`** between a determinant bound
and a lattice-point count, for a lattice that is not arbitrary but **negacyclic-invariant**
(an ideal of `ℤ[x]/(x^{n/2}+1)` — the NTRU/Ring-LWE shape). That is the sharpest statement of
"the step" this program has produced: *not* a decoding question, *not* an equidistribution
slogan, but **lattice points of an ideal lattice in a `{−1,0,1}` box**.

---

## 3. The coset ladder — the char-0 solutions ARE the attack, and they bite below `r_E`

Theorem A's char-0 solutions are not a residue to be discarded. Made explicit they are a
clean attack, and it is **[KKH26]'s attack in Theorem A's language.**

### 3.1 The construction [PROVEN]

Fix a power of two `m | k`, put `N := n/m`, `r := k/m + 1`, `j := mr = k + m`, `h = m`, and

> **`f₁ := x^j`,  `f₂ := x^{j−m}`,  `δ := 1 − j/n = 1 − ρ − 1/N`.**

For each `B ⊆ μ_N` with `|B| = r`, set `A := {x ∈ μ_n : x^m ∈ B}` (`|A| = mr = j`) and
`z_A(x) = ∏_{b∈B}(x^m − b) = Q(x^m)`. Writing `Q(y) = Σ_i (−1)^i e_i(B) y^{r−i}` gives
`z_A = Σ_i (−1)^i e_i(B) x^{j−mi}`, so with

> **`γ_B := −e₁(B) = −Σ_{b∈B} b`**

the `x^{j−m}` coefficient of `w := f₁ + γ_B f₂ − z_A` cancels and the next surviving term is
`x^{j−2m}`. Hence `deg w ≤ j − 2m = k − m < k`, so **`w ∈ 𝒞`**, and `w` agrees with
`f₁ + γ_B f₂ on all of `A`. Therefore

> **`ε_mca(𝒞, δ) ≥ |{γ_B : B ⊆ μ_N, |B| = r}| / q`.**

**There is no correlated agreement to explain it away [PROVEN].** Correlated agreement at `δ`
would need one set `T`, `|T| ≥ j`, on which *both* `f₁` and `f₂` match codewords. But
`f₂ − w' = x^{k} − w'` is a nonzero polynomial of degree exactly `k` (as `deg f₂ = j−m = k`),
so it has at most `k < j` roots. No such `T` exists. The family is a genuine **mca** violation,
not a list-decoding artefact.

### 3.2 The ladder, priced at the prize

`experiments/theoremB_coset_saturates_rE.py`. Rung `N` is **unsafe** iff its list
`C(N, ρN+1)` exceeds `ε*·q = 2^{b−128} = 2^{127}`.

| `ρ` | last safe rung | **first UNSAFE rung** | its `log₂ε_mca` | `r_E` | rung vs `r_E` |
|---|---|---|---|---|---|
| 1/2 | `N=128`, δ=0.4921875 (`2^{−131}`) | `N=256`, **δ=0.4960938** | **−3.3** | 0.4960786 | **+16 steps (above)** |
| 1/4 | `N=128`, δ=0.7421875 (`2^{−153}`) | `N=256`, **δ=0.7460938** | **−49.9** | 0.7467988 | **−739 steps (BELOW)** |
| 1/8 | `N=128`, δ=0.8671875 (`2^{−186}`) | `N=256`, **δ=0.8710938** | **−116.8** | 0.8728448 | **−1836 steps (BELOW)** |
| 1/16 | `N=256`, δ=0.9335938 (`2^{−168}`) | `N=512`, **δ=0.9355469** | **−82.2** | 0.9361568 | **−640 steps (BELOW)** |

`ε_mca` is monotone in `δ`, so an unsafe rung is an upper bound on `δ*`:

> ### CONSEQUENCE [modulo §3.3]
> **`δ* < 1 − ρ − 1/N*`**, `N*` the first power of two with `C(N*, ρN*+1) > ε*q`. **At
> `ρ = 1/4, 1/8, 1/16` this is strictly below `r_E`.** The program's `δ* = r_E − Θ̃(1/n)`
> survives only at `ρ = 1/2`, and there only because the power-of-two quantization of `N`
> happens to overshoot by 16 grid steps.

**Why, structurally.** Dropping the quantization, the ladder's deficit from `δ_min = 1−ρ` is
`H₂(ρ)/(b−128)` against Elias's `H₂(δ)/b`, and `H₂(δ) ≈ H₂(1−ρ) = H₂(ρ)`. So

> **the ladder's deficit is `b/(b−128) = 2.008×` the Elias deficit — the explicit attack beats
> the annealed one by a factor of two at every rate**, and only the rounding of `N` to a power
> of two hides this at `ρ = 1/2`.

The reason there is no contradiction with "annealed is optimal among first-moment arguments":
the annealed count is the expected list at a **random** received word, while `x^j` is an
**extremal** one. `ε*= 2^{−128}` is what converts that difference into `b` versus `b−128`.

### 3.3 The one named input — and it is the same object again

`ε_mca ≥ |image of B ↦ Σ_{b∈B} b| / q`, so the attack needs the subset sums of `μ_N` not to
collapse. That is **[KKH26] Lemma 1**, whose sufficient condition (Theorem B at `h=1`, `n→N`)
is `p > (N/2)^{N/4}`:

| `N` | `log₂p` needed for distinctness | prize has |
|---|---|---|
| 128 | 192 | 255 ✓ **proved** |
| 256 | 448 | 255 ✗ |
| 512 | 1024 | 255 ✗ |

> **The largest rung whose distinctness is proved is `N = 128` — and every `N = 128` rung is
> safe. The first unsafe rung is the next one. "The step to capacity" is literally ONE RUNG.**

> ### ⚠ UPDATE — L2 is now PROVED at `ρ = 1/2, 1/4`. See `notes/L2_gamma_distinctness_20260812.md`.
> The table above prices *pointwise* distinctness. **Theorem C** replaces it: instead of asking
> every norm to exceed `p`, count the **bad fields**. For a family `E` whose difference set `D`
> has `‖η‖² ≤ W`, at most `|D|·(d/2)log₂W/(B−1)` primes in `(2^{B−1},2^B)` can fail — a union
> bound that beats the pointwise condition by `~2^{200}`. Result: at `ρ = 1/2` and `ρ = 1/4` the
> `N = 256` rung fires for all but a `2^{−8}` fraction of admissible fields, across the whole
> range `|𝔽| < 2^{256}`, with 8.5–10 bits to spare. `ρ = 1/8, 1/16` remain short by 13 and 46
> bits — and for a *different* reason (sparsity of `ε` at low rate, not the determinant bound).

**But the margin is enormous, and this is the opening.** At the first unsafe rung the list is
`≈ 2^{251}` while only `2^{127}` *distinct* `γ`'s are needed. **We do not need injectivity —
only that the fibres of `B ↦ Σ_B` stay below `2^{124}`,** a factor-`2^{124}` collapse of
slack. Contrast the bound side (S-B), which needs the zero fibre small *pointwise*. Same map
`Ψ`, opposite directions, wildly different margins:

| | needs | slack | status |
|---|---|---|---|
| **attack (§3.3)** | image of `Ψ`-classes `> 2^{127}` out of `2^{251}` | `2^{124}` | **the soft one — attack here** |
| **bound (S-B)** | zero fibre of `Ψ` `≤ poly` | none | hard |

---

## 4. Where the program stands after this note

```
STEP = S-A [PROVEN, Theorem A]  +  S-B [PROVEN by Theorem B when h·b > (n/2)log₂min(j,n−j)]
                                        [OPEN in the residual factor-6 window]
CEILING = min( r_E [PROVEN],  coset ladder rung [PROVEN mod γ-distinctness] )
          — and the ladder wins at ρ = 1/4, 1/8, 1/16.
```

1. **`δ* = r_E − Θ̃(1/n)` is FALSE at `ρ = 1/4`** (unconditionally, for almost all admissible
   fields — `L2_gamma_distinctness`) **and believed false at `ρ = 1/8, 1/16`.** Correct headline:
   `δ* ≤ 1 − ρ − 1/N*`, i.e. `δ_min − δ* ≳ H₂(ρ)/(log₂|𝔽| − 128)`, roughly **twice** the
   Elias deficit. `DERIVATION_the_best_bound_20260812.md` §0 and `HANDOFF.md` §8 need this.
2. **The hardest prize cell is no longer `ρ = 1/4` on width alone.** `ρ = 1/2` is now the only
   rate where ceiling and ladder agree; `ρ = 1/8` shows the largest ladder-vs-Elias separation
   (1836 steps).
3. **The remaining mathematics is one question, asked twice.** Lattice points of the ideal
   lattice `∏_{i∈I}𝔭_{(i)} ⊆ ℤ[ζ_n]` in the box `{−1,0,1}^{n/2}`: *few* (bound side, S-B) and
   *the quotient is large* (attack side, distinctness). Both are blocked at exactly the same
   place — the determinant bound of Lemma B2 — and both would fall to a counting bound.

**Fences.** §2 is unconditional and characteristic-free in hypothesis; its verification is
exhaustive only at `n = 16`. §2.2's table is the model case `deg f₁ = |A|`, not `ε_mca`.
§3.1–3.2 are unconditional constructions with exact counts; §3.2's *consequence* for `δ*` is
conditional on §3.3, which is proved only for `N ≤ 128`. The `2.008×` claim in §3.2 ignores
the power-of-two quantization, which is real and is what saves `ρ = 1/2`.
