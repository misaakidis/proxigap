# The `h ⩾ 3` syndromes do **not** sit in the residue — they sit on a **quadrature pair**, and the reason is a cap theorem

*2026-07-27. I predicted that the `h ⩾ 3` syndromes would be residue, on the strength of a
"families pair, they don't triple" heuristic. **The prediction is refuted: 5/5 independent events sit
on a family pair.** But the heuristic was half right, and the half that survives is now a theorem
with an exact constant. Along the way this corrects my Poisson tail ladder **and my refutation of
it** — both were computed at the wrong level, and the corrected version reverses the sign of the
effect.*

---

## 1. `[THM — the quadrature cap]` a syndrome carries **at most two** quadrature multisets, and they are automatically related

Let `4 | n` and let `i ∈ μ_n` have order 4. Call `A ⊆ μ_n` a **quadrature multiset** if two of its
elements satisfy `u² + v² = 0`, i.e. `A = {u, iu, α}`.

**(a) `p₂(A) = α².`** With `e₁ = u(1+i) + α` and `e₂ = iu² + αu(1+i)`,

```text
      p₂ = e₁² − 2e₂ = u²(1+i)² + 2αu(1+i) + α² − 2iu² − 2αu(1+i) = 2iu² − 2iu² + α² = α² .
```

**(b) The cap.** The syndrome fixes `p₂`, hence `α = ±√p₂` — **two** choices; and then `e₁` fixes
`u = (e₁ − α)/(1+i)`. (The labelling `v = −iu` gives the same multiset under `u ↦ iu`.) So

> ### a syndrome carries **at most 2** quadrature multisets.

**(c) When it carries two they are automatically family-related.** Write `A = {u, iu, α}`,
`A′ = {u′, iu′, −α}`; matching `e₁` gives `u′ = u + α(1−i)`. Singling out `α` and `−α`, so that
`P = {u, iu}` and `Q = {u′, iu′}`:

```text
      ratio          x w = u·(iu′) = i·uu′ = (iu)·u′ = y z                      ALWAYS
      signed ratio   x z + y w = uu′ + (iu)(iu′) = uu′ − uu′ = 0                ALWAYS
      negation       α ∈ A  and  −α ∈ A′                                        ALWAYS
      product        x y = iu² ,  z w = iu′²  — equal only if u′ = ±u           GENERICALLY NOT
```

> ### Two quadrature multisets over one syndrome are **forced** to be ratio-, signed-ratio- and
> negation-related, and **forced not** to be product-related.

**(d) Existence.** Dividing by `u`, a partner exists iff `∃ a = α/u ∈ μ_n` with `1 + a(1−i) ∈ μ_n`.
Two solutions are always present and **trivial** (`a = −1` and `a = −i` both return `A′ = A`); a
genuine partner needs a third.

`[VERIFIED — 42/42 (n,p) pairs]` `n = 16, 32, 64, 128, 256, 512, 88, 112, 40, 80, 20, 44, 56, 104`,
three primes each: `p₂ = α²` on every quadrature multiset, and **max quadrature multisets per
syndrome `= 2` in every case.** Solution counts of (d): `2` at most primes, `4`/`6`/`9` at the rest.

---

## 2. `[MEASURED]` every `h ⩾ 3` event has the same architecture

`experiments/h3_family_classification.py`, full windows, `4 | n`, `3 ∤ n`, `16 ⩽ n ⩽ 200`, plus the
banked `n = 1024` witness. Classification uses **pair-level** relations only — quadrature is a
property of *one* multiset, so it is reported separately (my first pass conflated the two and made
every pair look family-related).

| quantity | value |
|---|---|
| independent `h ⩾ 3` events (**rotation orbits**) | **5** — `n=88` (2), `n=112` (1), `n=1024` (2) |
| raw syndromes (9 sightings per orbit) | 27 + the witness |
| `h` distribution | `h = 3` in every case |
| **family pairs per syndrome (out of 3)** | **exactly 1, in 27/27** |
| family labels seen | **`negation, ratio, signed_ratio`** — that set, always; **product never** |
| quadrature multisets per syndrome | **2 of 3, in 27/27** |
| **is the family pair exactly the quadrature pair?** | **27/27 yes** |
| `p₂ ∈ μ_{n/2}` | **27/27** (random rate `≈ 1/(2n)`) |
| `e₁ ∈ μ_n` | 0/27 |

> ### An `h = 3` syndrome is: **a quadrature pair — capped at 2 by §1 — plus one residue arrival.**
> The third multiset is residue with respect to *both* others. Every label in the table is a
> consequence of §1(b),(c): "exactly 1 of 3", "always those three labels", "never product", "2 of 3
> quadrature", "`p₂ ∈ μ_{n/2}` always".

`[MATCHED BASELINE]` Under the identical pair-level classifier, at the same `(n,p)`: **488** ordinary
`h = 2` collisions, **376 family-related (77.0 %)**. The internal pairs of `h ⩾ 3` syndromes are
`33.3 %` family — but that `1/3` is *forced* by the cap, not evidence of a residue preference.

---

## 3. `[CORRECTION — twice]` my tail ladder and my refutation of it were both at the wrong level

`h` is **constant on rotation orbits** of size `n` (Lemma 6 — established earlier in this same
session). So the independent unit is the **orbit**, not the syndrome, and a single `h ⩾ 3` event
occupies `n` syndromes at once. The correct Poisson statement is

```text
      E[ #ORBITS with h ⩾ k ]  =  (p²/n)·λ^k/k! ,      λ = M/p² ,   M = C(n+2,3) ,
```

which is `1/n` times what I wrote. Both my original prediction **and** the "refutation" I committed
after the `n = 512` scan used the syndrome-level figure and treated `n`-fold-correlated syndromes as
independent trials.

| `n` | expected **orbits** with `h ⩾ 3` | observed | (syndrome-level figure I used) |
|---|---|---|---|
| 32 | 0.0027 | 0 | 0.09 |
| 64 | 0.0047 | 0 | 0.30 |
| **88** | 0.0055 | **2** | 0.48 |
| **112** | 0.0072 | **1** | 0.81 |
| 128 | 0.0061 | 0 | 0.79 |
| 256 | 0.0122 | 0 | 3.13 |
| 512 | 0.0208 | 0 | 10.67 |
| **1024** | 0.0429 | **2** | 43.89 |

**Two consequences, and the second reverses what I reported:**

1. `[THE REFUTATION EVAPORATES]` For 2-power `n = 32…512` the expectation is **0.047 orbits** and we
   observed `0`: `P(0) = 0.95`. **Entirely consistent.** My `P = 2.4 × 10⁻⁷` came from exponentiating
   a syndrome count. There was never a `k = 3` deficit.
2. `[AND THE SIGN FLIPS]` Cumulative expectation **0.102 orbits**, observed **5** — a **49×
   enrichment**, `P(⩾5) = 1.6 × 10⁻⁴`. **`h ⩾ 3` is *super*-Poisson, not sub-Poisson.**

> ### So there is no "families inflate pairs but deflate triples" tension to explain. The families
> inflate **both** — `Σ_z C(h,2)` above Poisson, and `h ⩾ 3` above Poisson by `49×` — and §1 names
> the mechanism: the quadrature pair is a cheap structured way to get two thirds of the way to
> `h = 3`, leaving only one residue arrival to pay for.

---

## 4. The corrected orbit-level ladder

```text
      Σ_{p ∈ window} E[#orbits with h ⩾ k]   ≍   c_k · n^{4−k} / ln n .
```

| `k` | window total | behaviour |
|---|---|---|
| 3 | `≍ n/ln n` | crosses 1 near `n = 2^{16}` (raw); sooner with the `49×` enrichment |
| 4 | `≈ 10^{−6}`, decaying like `1/ln n` | `Σ_v` diverges **logarithmically** — infinitely often, but needs `v ≈ e^{7×10⁵}` |
| 5 | `≍ n^{−1}/ln n` | `Σ_v` **converges** ⟹ finitely often |
| 6 | `≍ n^{−2}/ln n` | converges fast |

> ### `h_max = 3` is the ceiling in any computable range, and `h_max ⩾ 4` is heuristically infinitely
> often but astronomically out of reach. `h_max = O(1)` remains **true and Borel–Cantelli-shaped**,
> now with a much smaller predicted constant.

`[THE `k=4` QUESTION THE CAP RAISES]` Since quadrature caps at **2**, an `h = 4` syndrome cannot be
built from one quadrature pair plus one more of the same kind — it needs either two residue arrivals
or a *second, different* family pair on the same syndrome. Whether the product/ratio families admit
their own caps is now the sharp question, and it is exactly the question of how far `h_max` can be
pushed by structure alone.

---

## 5. Status

| item | tag |
|---|---|
| **`p₂(A) = α²` for a quadrature multiset `A = {u,iu,α}`** | **[THM + VERIFIED 42/42]** |
| **a syndrome carries at most 2 quadrature multisets** | **[THM + VERIFIED 42/42]** |
| two quadrature multisets are **forced** ratio + signed-ratio + negation, **forced not** product | **[THM]** |
| partner exists iff `∃a ∈ μ_n : 1 + a(1−i) ∈ μ_n`; `a = −1, −i` trivial | **[THM]** |
| **`[PREDICTION REFUTED]` `h ⩾ 3` syndromes are NOT residue — 5/5 sit on a quadrature pair** | **[MEASURED]** |
| family pair **is** the quadrature pair, 27/27; exactly 1 family pair of 3; `p₂ ∈ μ_{n/2}` 27/27 | **[MEASURED — all explained by §1]** |
| matched baseline: ordinary `h=2` collisions are `77.0 %` family (488 → 376) | **[MEASURED]** |
| **`[CORRECTION]` the tail ladder must be counted in ORBITS, not syndromes (`h` is orbit-constant)** | **[CORRECTION]** |
| ⟹ the `n ⩽ 512` zeros are **consistent** (`P(0) = 0.95`); my `2.4×10⁻⁷` refutation was invalid | **[CORRECTION]** |
| ⟹ **`h ⩾ 3` is `49×` ENRICHED over Poisson, not deficient** (`0.102` expected, `5` observed) | **[MEASURED — sign reversed]** |
| orbit ladder `c_k n^{4−k}/ln n`: `k=4` log-divergent over `v`, `k=5,6` summable | **[DERIV]** |
| ⟹ `h_max = 3` in any computable range; `h_max = O(1)` still Borel–Cantelli-shaped | **[DERIV]** |
| effective sample is **5 independent orbits** — the structure is proved, the frequency is not | **[CAVEAT]** |
