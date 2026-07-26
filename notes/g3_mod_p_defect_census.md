# Can (G3) be repaired mod `p`? — No, and the census says why: the char-0 classification has **zero** overlap with the gas

*2026-07-26. `ghost_dichotomy.md` closes a geometric reductio in char 0 on (G1) ghosts disjoint,
(G2) not both antipodal-type, (G3) Lam–Leung's antipodal decomposition of vanishing sums — and
records that **(G3) fails mod `p`** in the completely-split case. This note measures *how* it fails,
across every hot prime at `n = 16, 32, 64`. Script: `experiments/g3_antipodal_defect.py`.*

---

## 0. Set-up

A collision is `A = {x₁,x₂,x₃}`, `B = {y₁,y₂,y₃} ⊂ μ_n`, `A ≠ B`, with `Σx = Σy` and `Σx² = Σy²`.
Its 6-term signed sum `+x₁+x₂+x₃−y₁−y₂−y₃ = 0` has exactly three kinds of **vanishing pair**:

```text
(+x_i, −y_j)  with  x_i = y_j        "diagonal"  — a shared element
(+x_i, +x_j)  with  x_j = −x_i       antipodal inside A
(−y_i, −y_j)  with  y_j = −y_i       antipodal inside B
```
(G3) says all three pairs exist. Define the **antipodal defect** `= 3 − (max # disjoint vanishing
pairs)`. (G3) ⟺ defect `0`.

> **`[THM, one line]` The defect is never `1`.** If two disjoint pairs vanish, the third sums to
> `0 − 0 − 0 = 0` and vanishes too. So `defect ∈ {0, 2, 3}` — *exactly* what the census returns,
> which is the arithmetic check that the enumeration is correct.

---

## 1. The census `[MEASURED, exhaustive over all hot window primes]`

`n = 16, 32, 64`; **28 hot primes; 2 464 collisions.** Every collision, no sampling.

| | result |
|---|---|
| **defect 0 — (G3) holds** | **0 / 2 464.** Not one. At every prime, at every `n`. |
| defect 1 | 0 (forced, §0) |
| defect 2 — exactly one antipodal pair | prime-dependent, see §2 |
| defect 3 — no vanishing pair at all | the bulk |
| **shared element `A ∩ B ≠ ∅`** | **0 / 2 464** → **(G1) confirmed mod `p`** |
| **antipodal in `A` + antipodal in `B`** | `= #(defect 2)` in **every** row → **(G2) confirmed mod `p`**: at most one antipodal pair, so never both triples antipodal-type |

Representative rows (`n = 64`):

| `p` | #coll | d2 | d3 | anti-in-`A` | anti-in-`B` | shared |
|---|---|---|---|---|---|---|
| 4481 | 64 | 0 | 64 | 0 | 0 | 0 |
| **4673** | 64 | **64** | 0 | 43 | 21 | 0 |
| **7873** | 64 | **64** | 0 | 35 | 29 | 0 |
| **7937** (the exceptional prime) | **1088** | **256** | **832** | 93 | 163 | 0 |
| 14657 | 160 | 0 | 160 | 0 | 0 | 0 |
| 15809 | 224 | 0 | 224 | 0 | 0 | 0 |

---

## 2. What this settles

### 2a. No classification-style repair exists — the overlap is **zero**, not thin

`ghost_dichotomy.md:112–116` says a repair of (G3) would need a mod-`p` classification thin enough
that only `O(n³)` of the `≈ n⁴` gas members survive, "**which *is* Conj:SA**". The census sharpens
that from an equivalence to an emptiness:

> **The char-0 classification does not partially survive mod `p`. It has *zero* overlap with the
> gas: `0 / 2 464` collisions decompose into antipodal pairs.**

So there is nothing for a repaired classification to classify. Any repair must be a **counting**
statement on the defect-`≥2` stratum — and that stratum is the entire gas. This is the strongest
available confirmation of the ghost note's "no shortcut", and it closes the question in the form it
was asked.

### 2b. (G1) and (G2) are now *measured* mod `p`, not merely asserted

The note says (G1) and (G2) "survive verbatim". They do: `A ∩ B = ∅` in all 2 464 cases, and the
one-antipodal-pair bound holds in all 2 464. That is worth banking — the surviving half of the
reductio is no longer a char-0 inheritance argument but a mod-`p` measurement.

### 2c. The repair **does** exist — it is T1 — and its range is `n ≤ 8`

This is the honest quantitative form of the question. **T1 *is* a mod-`p` Lam–Leung**: above its
threshold every collision difference is `μ_{d₀}`-coset-constant, i.e. the char-0 classification
holds mod `p`. So (G3) is repairable; the only question is how far down in `p` it reaches.

At the `Exc` corner (`w = 2`, `m = 3`, so `γ = w/n = 2/n`, `K = min(2m,n) = 6`), T1's stated
sufficient condition `log₂ p > (1/(2γ))(1 + log₂ K)` reads

```text
log₂ p  >  (n/4)(1 + log₂ 6)  =  0.896 n ,        versus the window   log₂ p ≈ 2 log₂ n .
```
`0.896n < 2 + 2log₂ n` holds only for **`n ≤ 8`** (at `n = 8`: threshold `2^{7.17} ≈ 144`, and the
window primes `193, 233, 241` clear it — consistent with `Exc(8,73) = 0`). At `n = 16` the threshold
is `≈ 2^{14.3} ≈ 20 800` against a window of `[256, 1024]`: **out of reach already.**

> **So the answer is not "(G3) cannot be repaired" but "(G3) *is* repaired, by T1, for `p` above an
> exponential threshold — and we need it at `p ≈ n²`."** The gap is `exp(Θ(n))` vs `poly(n)`, and
> bringing the threshold down is a quantitative target on an existing theorem rather than a demand
> for a new classification. That is a better-shaped open problem than "repair Lam–Leung mod `p`".

### 2d. The one constructive residue: the defect-2 stratum is real and prime-dependent

The gas is **not** homogeneous. It stratifies:

- **defect 3** — no vanishing pair at all, fully char-0-inexplicable;
- **defect 2** — exactly one antipodal pair, so *one third* of the relation is char-0-explicable.

And the split is a property of the prime, not of the collision: `p = 4673, 7873` are **100 %
defect-2**; most hot primes are **100 % defect-3**; and `p = 7937` — the one genuinely exceptional
prime, clustering `30.8` — is the only **mixed** one at `n = 64` (`256 / 832`, i.e. `4·64` and
`13·64`, both multiples of `n`).

> **Cheap next step, and the only actionable one here:** is the defect-2 fraction predictable from
> `p`? If defect-2 collisions can be bounded separately (they carry a char-0 antipodal pair, so the
> `μ_{d₀}`-coset machinery may reach them), that peels a named piece off `Exc` without touching the
> hard stratum. If the fraction is arithmetically structureless, it joins the counting-generic pile.
>
> `[FENCE]` `p = 7937` being the *only* mixed prime at `n = 64` is suggestive and is exactly the kind
> of pattern this corpus has retracted four times (`BRAINSTORM` §0.1). One prime is not a pattern.

---

## 3. Is the defect-2 fraction predictable from `p`? — **No** `[MEASURED, 155 primes]`

`experiments/defect2_predictors.py`. The question is answerable much more cheaply than the full
census, because defect-2 collisions have closed-form invariants.

### 3a. Exact structure — `n/2` candidates per prime, `O(n²)` to decide

`A = {x,−x,z}` gives `e₁(A) = z` and `e₂(A) = −x² + xz − xz = **−x²**` — `e₁` depends only on `z`,
`e₂` only on `x²`, **completely decoupled**. Scaling by `λ ∈ μ_n` sends `(e₁,e₂) ↦ (λe₁, λ²e₂)`, so
normalise `z = 1` and set `w = (x/z)² ∈ μ_{n/2}`:

> ```text
> defect-2 orbits  ⟷  { w ∈ μ_{n/2} : the fibre over (e₁,e₂) = (1, −w) contains a
>                        triple other than {√w, −√w, 1} } .
> ```
> Equivalently: the cubic pencil `g_w(Y) = Y³ − Y² − wY` has a **second** totally-`μ_n`-split fibre
> beyond the guaranteed antipodal one `g_w^{-1}(−w) = {1, √w, −√w}`.

That is `n/2` candidates per prime at `O(n²)` cost — so **full windows to `n = 128`, 155 primes**,
against the 28 of §1.

### 3b. The census: 12 orbits in 155 primes, and **flat in `n`**

| `n` | 16 | 32 | 64 | 128 | all |
|---|---|---|---|---|---|
| window primes | 15 | 23 | 49 | 68 | 155 |
| primes with ≥1 defect-2 orbit | 0 | 2 | 3 | 4 | **9** |
| defect-2 **orbits** per prime | 0.000 | 0.087 | 0.122 | 0.059 | 0.077 |

**No growth.** `O(1)` orbits per prime, i.e. `O(n)` collisions — so the defect-2 stratum is ~15 % of
the gas by collision count at `n = 64` and is *not* where `Exc` lives.

### 3c. `[RETRACTION of my own would-be finding]` The "lower half of the window" signal is an artifact

9 of 9 hit primes lie in the lower half `[n², 2.5n²)`. Against a **uniform** null that is
`P = 0.00024` and looks decisive. **The uniform null is wrong.** `Exc ∼ baseline/p²`
(`PROOF_PATH_conj_SA.md` §0, the documented window bias), so the `1/p²`-weighted null predicts a
lower-half share of **0.807**, giving

```text
P(all 12 orbits in the lower half)  =  0.807^12  =  0.076 .
```
**Not significant.** This is precisely the trap `PROOF_PATH` §0 records ("the raw max over a window
is biased toward the smallest prime in it"), and it caught me. Any window-position statistic here
must be tested against the `1/p²` null, never a uniform one.

### 3d. Predictor tests — all null

Base rate over all 155 window primes vs rate among the 9 hit primes:

| predictor | base | among hits | `P(≥obs)` |
|---|---|---|---|
| `p ≡ 1 (3)` | 0.46 | 0.44 (4/9) | 0.66 |
| `p ≡ 1 (2n)` | 0.48 | 0.67 (6/9) | 0.22 |
| `(3\|p) = +1` | 0.46 | 0.44 | 0.66 |
| `(5\|p) = +1` | 0.49 | 0.11 | 1.00 |
| `(7\|p) = +1` | 0.50 | 0.44 | 0.74 |
| **2 is a cube mod `p`** | 0.14 | **0.44 (4/9)** | **0.028** |
| 3 is a cube mod `p` | 0.14 | 0.00 | 1.00 |

The only survivor is "2 is a cubic residue" — and restricted to `p ≡ 1 (3)` it is **4/4** against a
base of `0.31`, `P = 0.0092`. **This is not a signal:** it rests on 4 points, and 8 predictors were
tested, so the family-wise rate is `≈ 1 − (1−0.0092)^8 ≈ 0.07`. Recorded as a *candidate to re-test
at `n = 256, 512`*, not as structure. `[FENCE]` this corpus has retracted four patterns of exactly
this shape.

The `w`-exponent `j` is also structureless: `gcd(j, n/2) ∈ {1,1,1,1,4,1,1,2,16,8}` and `j mod 2` is
mixed.

### 3e. Enrichment over the naive model, and why it is not evidence

Poisson baseline `= M₁·(n/2)/p` summed over the window (`M₁` = non-antipodal multisets with
`e₁ = 1`): predicted **2.63**, observed **12** — a `4.56×` enrichment, consistent across `n`
(`4.29 / 7.48 / 3.34`). **The naive model is known-wrong**, so this is not a finding: the source
(`p₂` = a sum of three elements of `μ_{n/2}`) and the target (`p₂ ∈ 1 + 2μ_{n/2}`) are built from the
*same* subgroup, so a constant-order correlation is expected. What matters is that the ratio is
**flat in `n`**, not that it exceeds 1.

### 3f. Verdict — and a retraction of §2d's optimism

> **The defect-2 stratum is counting-generic.** `O(1)` orbits per prime, no arithmetic predictor
> among eight tested, no structure in the `w`-exponent, flat enrichment. It joins the pile.

§2d suggested that bounding defect-2 separately "peels a named piece off `Exc`". **Retracted**: the
piece is `O(n)` collisions per prime against a mean `Exc ≍ n²`, so even a perfect bound on it changes
nothing. The `p = 7937` observation that motivated it (the only mixed prime at `n = 64`) survives
only as a restatement of that prime's already-known exceptionality, not as a new handle.

---

## 4. Status

| item | tag |
|---|---|
| defect `∈ {0,2,3}`, never `1` | **[THM, one line]** — and the census's arithmetic check |
| **defect 0 occurs `0 / 2 464` times, 28 hot primes, `n = 16,32,64`** | **[MEASURED, exhaustive]** |
| ⟹ no classification-style repair of (G3) exists; the overlap is **zero** | **[MEASURED-backed exclusion]** |
| (G1) `A ∩ B = ∅` — measured `0/2 464` shared | **[MEASURED]** — confirms the char-0 inheritance |
| (G2) at most one antipodal pair — `antiA + antiB = #d2` in every row | **[MEASURED]** |
| **T1 is a mod-`p` Lam–Leung; at `w=2` it reaches only `n ≤ 8`** | **[DERIV]** — reframes the open problem as a threshold, not a classification |
| gas stratifies into defect-2 / defect-3, split is prime-dependent | **[MEASURED]** — `p=4673, 7873` all-d2; `p=7937` uniquely mixed |
| defect-2 orbits: 12 in 155 window primes, rate `0.000/0.087/0.122/0.059` — **flat in `n`** | **[MEASURED, full windows `n ≤ 128`]** |
| defect-2 ⟺ the cubic pencil `Y³−Y²−wY` has a second totally-`μ_n`-split fibre | **[THM]** — `n/2` candidates, `O(n²)` to decide |
| **"lower half of window" signal** | **[RETRACTED]** — artifact of a uniform null; `1/p²` null gives `P = 0.076` |
| eight arithmetic predictors tested | **[all NULL]**; best is "2 a cubic residue", `P = 0.0092` on 4 points, family-wise `≈ 0.07` |
| **defect-2 stratum is counting-generic** | **[MEASURED]** — joins the pile |
| §2d's "peel a named piece off `Exc`" | **[RETRACTED]** — the piece is `O(n)` against a mean `≍ n²` |
