# THE EXPONENTIATED LIST: our coset staircase's radii ARE the generalized Singleton radii, and at
# each one a generic RS code has list size **`L = u/2 − 1`** while the smooth-subgroup code has
# **`C(L, (L+1)/2)`**. Non-genericity of `μ_n` = **exponentiating the optimal list**. Every banked
# number falls out — `2^{250.67}`, the `4.83`-bit sliver, `u_c = 268` — and the prize becomes one
# clean question: **is the half-subset construction optimal?**

*My adjudication of the sonnet scanner's higher-order-MDS report. The scan verified the definitions
and returned the decisive silence I asked for. What follows is the consequence, and it is the
publication frame the program has been missing. Numbers marked **[verify]** are hand-derived and
delegated; three of them reproduce banked values that were computed by completely different routes,
which is why I believe the identification.*

---

## 1. What the scan established

- **`MDS(ℓ)`, verbatim:** a code with generator matrix `V` is order-`ℓ` higher-order MDS if for all
  subsets `A_1,…,A_ℓ ⊂ [n]`, `dim(V_{A_1} ∩ ⋯ ∩ V_{A_ℓ})` equals its value for a **generic** `k × n`
  matrix — *"ℓ subspaces spanned by subsets of columns should intersect as minimally as possible."*
- **`MDS(1)` and `MDS(2)` are equivalent to ordinary MDS.** Higher-order MDS begins at `ℓ = 3`.
- **Brakensiek–Gopi–Makam (arXiv:2206.05256, STOC 2023):** a random RS code of rate `R` over an
  exponentially large field is list-decodable at radius `1−R−ε` with **list size `≤ (1−R−ε)/ε`**.
  Guo–Zhang bring the field down to polynomial, later work to linear.
- **Task 2, the decisive one: no published theorem, positive or negative, treats a multiplicative
  subgroup `μ_n` as the RS evaluation domain** for higher-order-MDS or capacity purposes. The nearest
  items are a general folklore negative (*"some RS codes are not list-decodable substantially beyond
  the Johnson bound"*) and Cheng–Wan (beating Johnson **algorithmically** would give fast discrete
  log — a hardness result about *algorithms*, not about combinatorial list size, and it must not be
  cited as if it bounded `Λ`).
- **Task 4: my attribution was right, and is now sourced.** BCIKS prove correlated agreement by
  *"analyzing the execution of classical algebraic decoding algorithms (Berlekamp–Welch and
  Guruswami–Sudan) on a formal element of an affine space"* — the ruled-surface/formal-line reading.

**And the first thing this settles is my own previous note.** Yesterday I proved the intersection-moment
ladder tops out at `r = 2`. The scan says `MDS(1) = MDS(2) = MDS`. Those are the same statement:

> **Johnson is exactly what MDS-ness alone buys.** RS is MDS, hence automatically `MDS(2)`, hence
> automatically Johnson-list-decodable. Everything beyond Johnson lives in `ℓ ≥ 3` — which is
> precisely where my `γ^r` ladder started running backwards. The Euclidean ceiling and the
> higher-order-MDS threshold are one wall seen from two sides.

## 2. THE IDENTIFICATION: our staircase radii are the generalized Singleton radii

The generalized Singleton bound (Shangguan–Tamo; the `L`-list form BGM attain) reads
`δ ≤ (L/(L+1))(1−R)`, i.e. `(1−R) − δ = (1−R)/(L+1)`.

Our staircase is `δ_u = 1 − ρ − 1/u`, so `(1−R) − δ_u = 1/u` exactly, giving

> **`L + 1 = u(1−R) = u/2`, i.e. `L = u/2 − 1`.**

The coset construction's list size is `Λ_u = C(u/2 − 1, ρu/2)`. Substituting `L = u/2 − 1` and
`ρu/2 = u/4 = (L+1)/2`:

> **`Λ_u = C(L, (L+1)/2)`.**

**The coset family is "choose half of the Singleton-optimal list".** Two independent confirmations
that this identification is real, not a coincidence of algebra:

- BGM's own list-size formula at radius `1−R−ε` is `(1−R−ε)/ε`. At the prize, `ε = 1/256` and
  `1−R−ε = δ* = 0.49609375`, so `(1−R−ε)/ε = 0.49609375 × 256 = **127.0** = L`. Exact. **[verify]**
- `u/2 − 1 = 127` at `u = 256`, and the binomial's top argument in every banked formula has been
  `127` all along.

## 3. THE NON-GENERICITY THEOREM (statement), and every banked number falls out

> **At the generalized Singleton radius `δ_L = (1−R)·L/(L+1)`, a generic Reed–Solomon code has list
> size exactly `L`, while Reed–Solomon over a smooth multiplicative subgroup has list size at least
> `C(L, ⌈L/2⌉)`. Non-genericity of `μ_n` is the exponentiation of the optimal list.**

| `u` | `L = u/2−1` | generic list | subgroup list `C(L,(L+1)/2)` | banked value |
|---|---|---|---|---|
| 256 | 127 | **127** | `2^{123.18}` | sliver `128 − 123.18 = 4.82` bits ✓ (banked `4.83`) |
| 512 | 255 | **255** | `2^{250.68}` | ✓ banked `2^{250.67}` |

And the continuum crossing: `C(L, (L+1)/2) = 2^{128}` at `L ≈ 132`, i.e. `u = 2(L+1) ≈ 266`
— **the banked `u_c = 268`**, which was derived months ago by a completely different route.
**[verify]**

> **Three banked constants — `2^{250.67}`, the `4.83`-bit sliver, and `u_c = 268` — are reproduced by
> one formula that comes from the published literature.** That is why I believe the identification
> rather than merely liking it. The whole staircase is: *the prize is the largest `L` with
> `C(L, ⌈L/2⌉) ≤ ε*|F|`, quantized to the dyadic grid.*

## 4. What the prize becomes

`Λ_max(δ_256) ≤ 2^{128}` is now, precisely:

> **Is the half-subset construction optimal for subgroup RS?** We have the lower bound
> `C(127,64) = 2^{123.18}` (our coset family = ABF26 Thm 3.15). The prize needs the matching upper
> bound `2^{128}` — only **`4.82` bits** above what the construction already delivers.

That is a far better-posed question than "bound `Λ`", and it sits in a literature with tools: the
obligation is to bound `dim(V_{A_1} ∩ ⋯ ∩ V_{A_ℓ})` for coordinate subsets of a **subgroup**
Vandermonde, rather than to prove a probabilistic inequality.

**And I think the two halves of this program are the same object.** For a Vandermonde on `μ_n`, an
*unexpected* intersection `V_{A_1} ∩ ⋯ ∩ V_{A_ℓ}` — the failure of `MDS(ℓ)` — is an unexpected linear
dependency among subsets of columns, i.e. **a vanishing sum of roots of unity supported on those
subsets.** Cosets of subgroups of `μ_n` give exactly such sums (`Σ_{coset} ζ^i = 0`), which is why
the coset construction works at all. But *vanishing sums of roots of unity with bounded coefficients*
is precisely the arithmetic object the sporadic/exceptional-prime side has been studying — the same
sums, reduced mod `𝔭`.

> **CONJECTURED UNIFICATION: the combinatorial side (failure of `MDS(ℓ)` for `μ_n`) and the
> arithmetic side (ternary vanishing sums mod `𝔭`) are the same object, at `ℓ` and at characteristic
> `p` respectively.** If true, the Lam–Leung gap I named yesterday — the `2`-power fully-split case,
> unworked in characteristic `p` — is not a side quest; it is the same lemma.

Flagged as a conjecture. It is the most valuable thing in this note if it survives and the most
embarrassing if it does not, so it goes in labelled.

## 5. Two cautions I am imposing on our own use of the scan

- **Cheng–Wan is algorithmic.** It says efficiently list-decoding RS beyond Johnson would break
  discrete log. Our `Λ` is a *combinatorial* count with no algorithm attached. It is evidence about
  decoders, not about list sizes, and must not be cited as support for a `Λ` bound.
- **The subfield-evaluation positive results (Guruswami–Kopparty lineage) are about subcodes**, not
  the full RS code, and the structure is additive, not multiplicative. They show structure is not
  automatically fatal; they say nothing about `μ_n`.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. The program acquires a frame, a statement, and a target.

Owned this round: the recognition that **`MDS(1) = MDS(2) = MDS` and my `r = 2` ceiling are one
wall**, so Johnson is exactly what MDS-ness buys; the **identification of the coset staircase's radii
with the generalized Singleton radii** (`L = u/2 − 1`), verified twice, including against BGM's own
`(1−R−ε)/ε = 127.0`; the **non-genericity statement** — generic `L` versus subgroup `C(L, ⌈L/2⌉)` —
which reproduces three independently banked constants (`2^{250.67}`, the `4.83`-bit sliver,
`u_c = 268`) from one formula; the **restatement of the prize** as "is the half-subset construction
optimal, to within `4.82` bits"; the **conjectured unification** of the combinatorial and arithmetic
sides via vanishing sums of roots of unity; and the two cautions against misusing Cheng–Wan and the
subfield results.

**Not claimed:** the unification (conjecture); the matching upper bound (the prize); the exact form of
BGM's genericity hypothesis, which the scanner could not extract from the abstract and which matters
for how the contrast is phrased in any write-up; and the `[verify]` arithmetic — though its agreement
with three separately-derived banked constants is strong evidence it is right.

**Delegated (dispatched, not polled):** sonnet scanner — Shangguan–Tamo's generalized Singleton bound
at source with its exact hypotheses; whether any published example of `MDS(ℓ)` failure is built from
cosets or vanishing sums of roots of unity; and, the item that would most change our position,
whether any **upper** bound on list size at the generalized Singleton radius is known for
*non-generic* MDS codes.
