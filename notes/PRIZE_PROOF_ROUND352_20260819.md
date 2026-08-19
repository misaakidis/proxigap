# THE PRIZE — ROUND 352 (proved): **the radical law, in three lines of Galois theory** — **Theorem 352-A**: for `r = \mathrm{rad}(n)`, `m = n/r`, restriction to the `m` cosets of the order-`r` subgroup is a **bijection `𝒦(μ_n) \;≅\; 𝒦(μ_r)^m`**, because `\{1, ζ_n, \dots, ζ_n^{m-1}\}` is a `ℚ(ζ_r)`-basis of `ℚ(ζ_n)` (`[ℚ(ζ_n):ℚ(ζ_r)] = φ(n)/φ(r) = m`, and `ζ_n` kills `X^m - ζ_r`) — so a vanishing sum **cannot borrow across cosets** and each coset must vanish on its own; the law upgrades from counts to the **size-enumerator identity `𝒦_n(x) = 𝒦_{\mathrm{rad}\,n}(x)^{\,n/\mathrm{rad}\,n}`**, verified exactly on **thirteen** orders; **it needs no Lam–Leung, no Rédei–de Bruijn–Schoenberg, no combinatorics at all**; and four corollaries follow — (C1) the campaign's entire crystal combinatorics is the `r = 2` case (`𝒦_n(x) = (1+x^2)^{n/2}`, whence `\binom{n/2}{s/2}`, Sperner, Pascal, and the loop), (C2) the crystal problem **reduces completely to squarefree `n`**, (C3) two primes have the closed form `\|𝒦(μ_{pq})\| = 2^p + 2^q - 2` (no two blocks of different species are ever disjoint — proved here), and (C4) **among domains with an involution, the two-power domain has the sparsest crystal**, so FRI's design choice minimizes the adversary's free-structure entropy; plus the tie back to the prize: **the radical law is characteristic zero, and its failure mod `𝔭` is exactly the accident set** — the seam is the law breaking

**2026-08-19.** Proved + verified. Definition: `INFORMATION_CRYSTALS.md`. Census: R351. Check:
`experiments/radical_law_check_20260819.py`. Notation: `𝒦(μ_n) = \{T ⊆ ℤ/n : \sum_{j∈T}ζ_n^j = 0
\text{ in } ℤ[ζ_n]\}`; `𝒦_n(x) = \sum_{T∈𝒦(μ_n)} x^{|T|}`; `\mathrm{rad}(n) = \prod_{p \mid n} p`.

---

## 1. Theorem 352-A (the radical law)

> **Theorem.** Let `n ≥ 1`, `r = \mathrm{rad}(n)`, `m = n/r`, and let `H = ⟨m⟩ ≤ ℤ/n` be the
> subgroup of order `r`. For `T ⊆ ℤ/n` and `t = 0,\dots,m-1` put
> `S_t := \{i ∈ ℤ/r \;:\; t + im ∈ T\}`. Then
>
> ### `\;T ∈ 𝒦(μ_n) \iff S_t ∈ 𝒦(μ_r) \text{ for every } t,\;`
>
> so `T \mapsto (S_0,\dots,S_{m-1})` is a bijection `𝒦(μ_n) ≅ 𝒦(μ_r)^m`. Consequently
> `𝒦_n(x) = 𝒦_r(x)^m` and `\;|𝒦(μ_n)| = |𝒦(μ_r)|^{\,n/\mathrm{rad}(n)}`.

**Proof.** Write `ζ = ζ_n` and `ζ_r := ζ^m`; the order of `ζ^m` is `n/\gcd(n,m) = r`, so `ζ_r` is a
primitive `r`-th root of unity. Since `m \mid n`, the map `i \mapsto im` embeds `ℤ/r` onto `H`, and
`ℤ/n = \bigsqcup_{t<m}(t+H)`, so `T \mapsto (S_t)_t` is a bijection of *all* subsets onto
`m`-tuples of subsets. Group the sum by coset:

> `\displaystyle \sum_{j∈T} ζ^j \;=\; \sum_{t=0}^{m-1}\;\sum_{i∈S_t} ζ^{\,t+im} \;=\; \sum_{t=0}^{m-1} ζ^{t} A_t, \qquad A_t := \sum_{i∈S_t} ζ_r^{\,i} \;∈\; ℤ[ζ_r].`

Now the only input: **`\{1, ζ, \dots, ζ^{m-1}\}` is a `ℚ(ζ_r)`-basis of `ℚ(ζ_n)`.** Indeed
`ζ^m = ζ_r`, so `ζ` is a root of `X^m - ζ_r ∈ ℚ(ζ_r)[X]`, a polynomial of degree `m`; and writing
`n = \prod p_i^{a_i}`, `r = \prod p_i`,

> `φ(n) = \prod p_i^{a_i-1}(p_i-1) = m\prod(p_i-1) = m\,φ(r)`, hence
> `[ℚ(ζ_n):ℚ(ζ_r)] = φ(n)/φ(r) = m`.

So `X^m - ζ_r` *is* the minimal polynomial of `ζ` over `ℚ(ζ_r)` and its powers `1,\dots,ζ^{m-1}`
are a basis. Therefore `\sum_t ζ^t A_t = 0` with `A_t ∈ ℚ(ζ_r)` forces every `A_t = 0`; the
converse is immediate. Finally `|T| = \sum_t |S_t|`, giving the enumerator identity. `∎`

> ### The content in one sentence: **a vanishing sum cannot borrow across cosets of the radical
> subgroup**, because the cosets are the `ℚ(ζ_r)`-basis directions of `ℚ(ζ_n)`. Everything above
> the squarefree kernel is a **free product** of copies of the kernel's crystal — and the proof
> uses no combinatorics, no Lam–Leung, no Rédei–de Bruijn–Schoenberg: only a degree count.

## 2. Verification (exact, thirteen orders)

`𝒦_n(x) = 𝒦_{\mathrm{rad}\,n}(x)^{n/\mathrm{rad}\,n}` — **IDENTITY OK** at
`n = 2,3,6,15,8,16,9,27,12,18,24,36,30`, coefficient by coefficient, by exhaustive exact census.
Sample: `𝒦_6(x) = 1+3x^2+2x^3+3x^4+x^6` and `𝒦_{24}(x) = 𝒦_6(x)^4` reproduces the measured
`1, 12, 8, 66, 72, 244, 288, 639, 704, 1152, 1104, \dots` exactly.

## 3. Corollaries

**C1 — the prize's crystal is the `r = 2` case.** `\mathrm{rad}(2^v) = 2` and
`𝒦_2(x) = 1 + x^2`, so

> `𝒦_{2^v}(x) = (1+x^2)^{n/2}`, i.e. `\#\{T ∈ 𝒦 : |T| = s\} = \binom{n/2}{s/2}`.

**The entire crystal combinatorics of the campaign — the Boolean lattice on the antipodal pairs,
Sperner's middle layer, Pascal, the central binomial and hence the loop `\sqrt{πn/4}` — is a
corollary of 352-A at the smallest possible radical.** (Verified: `n = 8, 16` reproduce
`\binom{4}{s/2}`, `\binom{8}{s/2}`.)

**C2 — complete reduction to squarefree.** `𝒦` at any `n` is determined by `𝒦` at
`\mathrm{rad}(n)`. All content lives on squarefree orders.

**C3 — two primes, closed form.** For `r = pq` squarefree, no block of one species is ever
disjoint from a block of the other: a `μ_q`-coset `\{j+ip\}_i` runs over **all** residues mod `q`
(as `p` is invertible mod `q`), while a `μ_p`-coset is constant mod `q`; so they always meet
*(proved here)*. With the classical input that every zero-sum set at `≤ 2` primes decomposes into
prime-cosets **[flagged: Lam–Leung/de Bruijn]**, `𝒦(μ_{pq})` is the union of the two pure
families, intersecting in `\{∅, \text{all}\}`:

> `\;|𝒦(μ_{pq})| = 2^{p} + 2^{q} - 2.` Verified: `r=6 \to 10`, `r=15 \to 38`.

**C4 — why a two-power domain is the safest.** Define the **crystal entropy**
`h(r) := \tfrac1r\log_2|𝒦(μ_r)|` (free-structure bits per domain element):

| `r` | 2 | 6 | 10 | 14 | 30 | 3 | 15 |
|---|---|---|---|---|---|---|---|
| `h(r)` | **0.500** | 0.554 | 0.509 | 0.502 | 0.572 | 0.333 | 0.350 |

Among radicals **containing 2** — i.e. domains with an involution, which FRI requires — `r = 2`
is the **minimum**, and `h(2q) \to 0.5^+` as `q \to ∞`. So:

> ### the two-power smooth domain minimizes the adversary's free-structure entropy subject to
> having a fold. FRI's design choice is the *sparsest crystal available*, and 352-A says why: the
> radical is as small as an involution permits, and the crystal is its free power.

## 4. Back to the prize: the law is characteristic zero, and the seam is its failure

352-A's proof is a linear-independence statement over `ℚ(ζ_r)`. Modulo `𝔭` there is no
independence at all — every `ζ^j` collapses to a scalar `α^j ∈ 𝔽_p` — so the coset-wise
conclusion has no analogue, and

> `𝒦_𝔭(μ_n) := \{T : \sum_{j∈T}α^j ≡ 0\} \;\supseteq\; 𝒦(μ_n)`, with the difference **exactly the
> accident set** `𝒜` of 281-C.
>
> ### **The prize's seam is the failure of the radical law mod `𝔭`.** Char 0: the crystal is a
> free power of its kernel, rigid and completely known. Char `p`: sums may borrow across cosets,
> and whether the named prime permits any such borrowing is `(H)`/287-B.

## 5. Status

```
352-A   PROVED (Galois, 3 lines): K(mu_n) ≅ K(mu_rad n)^{n/rad n}; enumerator form
        K_n(x) = K_rad(x)^{n/rad}; no combinatorial input whatsoever
verify  exact identity on 13 orders, coefficient by coefficient
C1      the campaign's crystal count C(n/2,s/2), Sperner, Pascal and the LOOP are the r=2 case
C2      complete reduction of the crystal problem to squarefree n
C3      |K(mu_pq)| = 2^p + 2^q - 2 (no cross-species disjointness -- proved; no-exotics flagged)
C4      crystal entropy h(2) = 0.5 is minimal among radicals with an involution: the two-power
        smooth domain is the sparsest crystal a fold permits
tie-in  the law is char 0; its mod-p failure IS the accident set; the seam is the law breaking
OPEN    unchanged: (H)/287-B; T3; T4; T5; PrizeFieldInhabited; and the >= 3-prime squarefree
        base (exotics) has no closed form
```

## Fences

352-A is proved in full above; its only inputs are `φ(n) = m\,φ(r)` for `r = \mathrm{rad}(n)` and
the tower law for field degrees — both standard. The enumerator verification is exhaustive and
exact (integer arithmetic modulo `Φ_n`, meet-in-the-middle over all `2^n` subsets; no floating
point, no sampling). C1 and C2 are immediate. **C3's closed form is conditional** on the classical
statement that at most two primes admit no exotic (non-decomposable) zero-sum *sets* — flagged,
from memory, and consistent with R351's measurement (`0` exotics in all eight `≤2`-prime cases);
the cross-species disjointness half is proved here. C4's table is computed from the census plus
C3's closed form at `r = 10, 14` (hence inherits C3's flag there); the limit `h(2q)\to0.5^+` is
`\log_2(2^q+2)/2q`. §4's identification of `𝒦_𝔭 \setminus 𝒦` with the accident set is 281-C's
dichotomy restated; it adds no bound. Nothing here bears on the prize's open items.

**The prize is not proved.** But the radical law is — and with it the campaign's own crystal, the
Boolean lattice, Pascal's triangle and the loop all become corollaries of a degree count, while
the seam acquires its cleanest description yet: *in characteristic zero a vanishing sum cannot
borrow across cosets, and the prize asks whether one prime lets it.*
