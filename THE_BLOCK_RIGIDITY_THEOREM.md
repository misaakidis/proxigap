# The block rigidity theorem (affine branch)

*A self-contained statement and proof of NS1002 §24 (2026-09-06). This is the characteristic-zero core `(E3)` of the
Proximity Prize's safety half, in the affine branch. Full context: `notes/PRIZE_PROOF_NS1002_20260906.md` §§21–25,
`notes/PRIZE_PROOF_NS1001_20260906.md` §§15–20. Harnesses: `experiments/ns1002d_galois_dilation.py` (the dilation lemma,
exact in `ℚ(ζ_n)`), `experiments/ns1002e_pencil_rd_census.c` (the `(r,d)` census). **The prize is not proved.**
The one-line reason this document matters: it removes the fold tower, the `2`-adic profile law, the strong antichain and
the Poonen–Rubinstein citation from one of the two branches of block rigidity, and closes that branch at the prize.*

---

## 0. Setting

`n = 2^m`, `μ_n ⊂ ℂ` the `n`-th roots of unity ("the polygon"), `M \mid n` (so `M` is a power of two). For a finite
`B ⊂ μ_n` write `V_B(X) := ∏_{b∈B}(X−b)`, `e_i(B)` for the elementary symmetric functions, and for `P` of degree `≤ D`
write `P^{*}(X) := X^{D}\overline P(1/X)` (conjugate the coefficients and reverse), so `P^{**} = P`.

> **Data.** Pairwise disjoint `M`-element subsets `B_1, …, B_r ⊂ μ_n` (`r ≥ 2`) whose locators `V_{B_j}` lie in a
> `2`-dimensional space (a **pencil**), with pairwise distinct block products `ω_j := e_M(B_j) ∈ μ_n` (**the affine
> branch**). No tiling is assumed: `⊔_jB_j` need not be all of `μ_n`.

## 1. Theorem

> **Theorem.** Write the pencil in the normal form of §2 below, `V_{B_j} = X^sG + (−1)^Mω_j\,G^{*}`, with `G` monic of
> degree `d = M − s`, `G(0) ≠ 0`, `s ≥ 1`. Then:
>
> **(i)** for every odd integer `a ≥ 3` with `2ad < rM`, `\;G(X)^a = σ_a(G)(X^a)`, where `σ_a ∈ \mathrm{Gal}(ℚ(ζ_n)/ℚ)`
> is `ζ_n ↦ ζ_n^a`; consequently `a \mid d` and `G ∈ ℂ[X^a]`;
>
> **(ii)** if `d ≥ 1` then `rM ≤ 2\,a_0(d)\,d`, where `a_0(d)` is the least odd `a ≥ 3` with `a ∤ d`;
>
> **(iii)** hence, if `r ≥ 2a` for every `a` in a set `A` of odd numbers with `\mathrm{lcm}(A) > M − 1`, then `d = 0`,
> `V_{B_j} = X^M + (−1)^Mω_j`, and **every `B_j` is a coset of `μ_M`**. Concretely `A = \{3,5,7,11,13\}` works whenever
> `r ≥ 26` and `M ≤ 15015`; asymptotically `d ≥ 1` forces `r = O(\log M/\log\log M)`.
>
> **At the prize** (`n = 2^{20}`, `k = 2^{19}`, rung `8193`, so `M = 2^{13}` and a census-bearing family uses `r = 63` of
> the `N = 128` fibres) the hypotheses hold with room: **the blocks are the cosets of `μ_{2^{13}}`.**

## 2. Normal form

`e_M(B_j) = (−1)^MV_{B_j}(0)`, and `V_{B_j} = F + λ_jE` for a basis `(F, E)` of the pencil with `λ_j` distinct, so
`ω_j` is an injective affine function of `λ_j` **iff** `E(0) ≠ 0`; the alternative `E(0) = 0` makes all `ω_j` equal (the
*first branch*, treated in NS1002 §22). So in the affine branch we may index the pencil by the product:
`V_ω = F̂ + ωÊ` with `e_M(V_ω) = ω`, and comparing constant terms at two distinct `ω` gives `F̂(0) = 0`,
`Ê(0) = (−1)^M`. A monic polynomial of degree `M` whose roots lie on the unit circle with product `ω` satisfies
`V^{*} = (−1)^M\overlineω\,V`; applying this to `V_{ω_1}, V_{ω_2}` and subtracting gives `Ê^{*} = (−1)^MF̂`, i.e.
> `Ê = (−1)^MF̂^{*}`, and with `F̂ = X^sG` (`s := \mathrm{ord}_0F̂ ≥ 1`, `G` monic of degree `d = M−s`, `G(0) ≠ 0`)
> one has `F̂^{*} = G^{*}` and **`V_{B_j} = X^sG + (−1)^Mω_jG^{*}`**.
Two further facts: `\gcd(X^sG, G^{*}) = 1` (a common factor divides every `V_{B_j}`, and the `B_j` are disjoint), hence
`\gcd(G,G^{*}) = 1` and `G^{*}` has no zero on `μ_n`; and all coefficients lie in `ℚ(ζ_n)`, because
`G^{*} = (−1)^M(V_{B_1}−V_{B_2})/(ω_1−ω_2)` and `F̂ = (ω_1V_{B_2}−ω_2V_{B_1})/(ω_1−ω_2)`.
Set `ρ := (−1)^{M+1}X^sG/G^{*}`; then `ρ(x) = ω_j` for every `x ∈ B_j`.

## 3. The dilation lemma

Let `a ∈ (ℤ/n)^{×}` (so `a` is odd) and `σ_a ∈ \mathrm{Gal}(ℚ(ζ_n)/ℚ)`, `ζ_n ↦ ζ_n^a`. Since `σ_a(e_i(B)) = e_i(B^a)`
with `B^a := \{b^a\}`, applying `σ_a` to the normal form gives the normal form of the dilated blocks:
`σ_a(V_{B_j}) = V_{B_j^a} = X^sG_a + (−1)^Mω_j^a\,G_a^{*}`, where `G_a := σ_a(G)` — using `σ_a(G^{*}) = (σ_aG)^{*}`,
which holds because `*` is "conjugate and reverse" and `\mathrm{Gal}(ℚ(ζ_n)/ℚ)` is abelian, so `σ_a` commutes with
complex conjugation. Writing `ρ_a := (−1)^{M+1}X^sG_a/G_a^{*}`:

> **Lemma.** `ρ_a(x^a) = ρ(x)^a` for every `x ∈ B_1 ⊔ ⋯ ⊔ B_r`.

*Proof.* For `x ∈ B_j`, `ρ(x) = ω_j` and `x^a ∈ B_j^a`, whose block product is `ω_j^a`, so `ρ_a(x^a) = ω_j^a`. ∎

The content is that the fibre value is a **root of unity**: the field automorphism `σ_a` acts on it as the `a`-th power
map, so the dilation of the polygon intertwines `ρ` with `ρ_a`. (Verified exactly in `ℚ(ζ_n)` at `n ∈ \{16,32\}`,
`M ∈ \{2,4\}`, `a = 3,…,15`.)

## 4. Proof of the theorem

**(i)** Let `ε := (−1)^{M+1}`; `a` is odd so `ε^a = ε`. Neither `G^{*}(x)` nor `G_a^{*}(x^a)` vanishes for `x ∈ μ_n`, so the
Lemma, written out and cleared of denominators, says
`G_a(x^a)\,G^{*}(x)^a = G(x)^a\,G_a^{*}(x^a)` for all `x ∈ ⊔_jB_j` — that is, the polynomial
`R := G_a(X^a)G^{*}(X)^a − G(X)^aG_a^{*}(X^a)`, of degree `≤ 2ad`, vanishes at `rM` distinct points. If `2ad < rM` then
`R ≡ 0`. Now `G^a` divides `G_a(X^a)G^{*}(X)^a` and `\gcd(G,G^{*}) = 1`, so `G^a \mid G_a(X^a)`; both are monic of degree
`ad`, hence `G(X)^a = G_a(X^a)`.

The right-hand side lies in `ℂ[X^a]`, so for `ξ` a primitive `a`-th root of unity, `G(ξX)^a = G(X)^a`, hence
`G(ξX) = θG(X)` with `θ^a = 1`; comparing leading coefficients, `θ = ξ^d`; comparing the coefficient of `X^i`,
`g_i = 0` unless `a \mid (i−d)`. As `g_0 = G(0) ≠ 0`, `a \mid d`, and then `\mathrm{supp}(G) ⊆ aℤ`, i.e. `G ∈ ℂ[X^a]`.

**(ii)** If `d ≥ 1`, take `a = a_0(d)`. By definition `a ∤ d`, so the conclusion of (i) fails; therefore its hypothesis
fails: `2a_0(d)d ≥ rM`.

**(iii)** `s ≥ 1` gives `d ≤ M−1`, so `2ad < 2aM ≤ rM` whenever `r ≥ 2a`; thus (i) applies for every `a ∈ A` and
`\mathrm{lcm}(A) \mid d`. If `\mathrm{lcm}(A) > M−1 ≥ d` then `d = 0`, so `G = 1`, `G^{*} = 1`, `F̂ = X^M`, and
`V_{B_j} = X^M + (−1)^Mω_j` — whose roots form a coset of `μ_M`. ∎

## 5. Sharpness and scope

`experiments/ns1002e_pencil_rd_census.c` tabulates `(r, d)` over **all** pencils through two disjoint blocks with
distinct products. The bound (ii) is attained twice:

| `M` | `d` | `(ii)`: `r ≤ 2a_0(d)d/M` | observed max `r` |
|---|---|---|---|
| `2` | `1` | `3` | **`3`** |
| `4` | `1` | `1` | never occurs with `r ≥ 2` |
| `4` | `2` | `3` | **`3`** |
| `4` | `3` | `7` | `3` |

Conjecture **(BR4)**: `r ≥ 4` already forces `d = 0`. Not needed at the prize.

**What is *not* covered.** The **first branch** (all block products equal): there the fibre values are not roots of
unity, §3 degenerates to a tautology, and the classification "blocks are dihedral orbits" is conjecture (FB3) of
NS1002 §25 — exhaustively true at `(n,M) = (16,2), (16,4), (32,2), (32,4)`. Beyond block rigidity, the safety half still
needs **propagation** (NS1001 §14(b),(e)), the effectivity of the characteristic-zero transfer `(E2)`, and `(E4)`.
**The prize is not proved.**
