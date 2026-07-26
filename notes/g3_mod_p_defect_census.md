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

## 3. Status

| item | tag |
|---|---|
| defect `∈ {0,2,3}`, never `1` | **[THM, one line]** — and the census's arithmetic check |
| **defect 0 occurs `0 / 2 464` times, 28 hot primes, `n = 16,32,64`** | **[MEASURED, exhaustive]** |
| ⟹ no classification-style repair of (G3) exists; the overlap is **zero** | **[MEASURED-backed exclusion]** |
| (G1) `A ∩ B = ∅` — measured `0/2 464` shared | **[MEASURED]** — confirms the char-0 inheritance |
| (G2) at most one antipodal pair — `antiA + antiB = #d2` in every row | **[MEASURED]** |
| **T1 is a mod-`p` Lam–Leung; at `w=2` it reaches only `n ≤ 8`** | **[DERIV]** — reframes the open problem as a threshold, not a classification |
| gas stratifies into defect-2 / defect-3, split is prime-dependent | **[MEASURED]** — `p=4673, 7873` all-d2; `p=7937` uniquely mixed |
| defect-2 stratum bounded separately | **[OPEN]** — the one constructive lead here |
