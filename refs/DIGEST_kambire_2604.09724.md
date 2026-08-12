# DIGEST — A. Kambiré, *Proximity Gaps Conjecture Fails Near Capacity over Prime Fields*,
# arXiv **2604.09724v1**, 9 Apr 2026 (dated 1 April 2026)

Local: `refs/kambire_2604.09724.pdf` (6 pp.). Read in full.

**What it is.** By its own abstract: *"we flesh out a sketch by Krachun and Kazanin to prove
that for a certain family of Reed–Solomon codes, proximity gaps fail at radii that are
`O(1/log n)` below the capacity rate."* **It is the explicit companion to KKH 2026/782** — same
construction, all constants and parameter choices written out. Its ref [4] is *"Krachun and
Kazanin, personal communications, 2026."*

> **Standing warning, earned the hard way.** `ACC.KKHSIZE` was built on this paper *alone* and
> four of its conclusions were wrong once KKH proper was read (§4). **A companion paper is not
> the theorem.**

---

## Theorem 1 (the whole result)

For every constant `C > 0` and rate `ρ ∈ (0, ½)` there are infinitely many block lengths `n`,
dimensions `k`, such that with `δ = (1 − k/n) − Ω(1/log n)`:

- a prime `p < n^A` with `p ≡ 1 (mod n)`, for a constant `A = A(ρ,C)`;
- `ω` a primitive `n`-th root of unity in `𝔽_p^×`, `𝒟 = ⟨ω⟩`, `𝒞 = RS[𝔽_p, 𝒟, k]`;
- `f, g ∈ 𝔽_p^𝒟` with

> **`|{ z ∈ 𝔽_p : Δ(f + zg, 𝒞) ≤ δ }| ≥ n^C`  while  `Δ([f,g], 𝒞²) > δ`.**

**Two components**, in the author's own division: (i) a coding-theoretic argument producing an
explicit line with many near-codewords, "following the same multiplicative-subgroup and sumset
template as Theorem 7.1 of [BCH⁺25]"; (ii) a quantitative number-theoretic argument based on a
quantitative **Linnik** theorem producing primes `p ≡ 1 (mod n)` for which the relevant
subset-sum values stay **distinct** in `𝔽_p`.

## Parameter setting (§"Setting parameters")

- `C > 0` controls how many different sums; `ρ := u/2^v ∈ (0,½)` with **`u < 2^{v−1}`** —
  this is where `ρ < ½` is *forced*, and it is Kambiré's restriction, not a feature of the
  construction (KKH covers `δ ∈ (0,1)`).
- `L(ρ,C) = max{C/(ρ log(1/2ρ)), 9/(2 log 8)}`; `K` a power of two in `[L, 2L]`.
- `s := 2^α`, `α ≥ v`, `α ≥ log₂K`, `K ≤ 2^α/α` — so `K | 2^α` and `m` below is a power of two.
- `r := ρs + 2 = u2^{α−v} + 2`.
- `m := 2^{2^α/K−α}`, then **`n := sm`, `k := (r−2)m`**.

Identities: `ρ = (r−2)/s = k/n`, and `K log₂ n = 2^α = s`. Setting `δ := 1 − r/s` gives
**`η := (1−ρ) − δ = 2/s ∈ Ω(1/log n)`.**

> **Consequence the corpus should note:** `log₂ n = s/K` with both `s` and `K` powers of two, so
> **`log₂ n` is itself a power of two** in this family. `n = 2^20` is therefore *not* a member of
> Kambiré's stated family (20 is not a power of two) — the construction can still be
> instantiated at other `n`, but his *theorem* does not cover the flagship.

## The construction (§2.1)

`ξ` a primitive `s`-th root of unity, `H := ⟨ξ⟩ ⊂ 𝒟`, and

> `H^{(+r)} = { Σ_{i=1}^r e_i : e₁,…,e_r ∈ H distinct }`.

Take `f := X^{rm}`, `g := X^{(r−1)m}`, `L := {f + λg : λ ∈ 𝔽_p}`. `H` has `m = n/s` cosets in
`𝒟`; pick `r` of them, `H_j := {a ∈ 𝒟 : a^m = ξ_j}`. Then

`∏_{a ∈ H₁∪…∪H_r}(X − a) = ∏_{j=1}^r (X^m − ξ_j) = X^{rm} − (ξ₁+…+ξ_r)X^{(r−1)m} + R(X)`

with `deg R ≤ (r−2)m`. So for `λ = ξ₁+…+ξ_r ∈ H^{(+r)}`, the word `X^{rm} − λX^{(r−1)m}` agrees
with `R(X) ∈ 𝒞` on `H₁∪…∪H_r`, a set of size `rm = (1−δ)n` — hence `Δ(f+λg, 𝒞) ≤ δ`.

**No correlated agreement:** if it held there would be `𝒟' ⊂ 𝒟` of size `(1−δ)n` on which every
point of `L` agrees with a degree-`≤k` polynomial; but `X^{(r−1)m}` would then agree with such a
`q(X)` on `𝒟'`, forcing `|𝒟'| ≤ k = (r−2)m`, contradicting `|𝒟'| = rm`.

## Counting the sums (§"Counting the Number of Sums")

Quantitative Linnik (as stated): for `x ≥ n^L`, `L = max{4c₂, (4/c₁)log 8c, (4/c₃)(log 8c/|log c₁|)} < 3`,
`ψ(x;n,a) ≥ x/(φ(n)√n)`. Then with `θ(x;n,a) ≥ x/(φ(n)√n) + O(√x)`, and assuming `4^s ≥ n³`, the
count `T` of primes `p ≡ 1 (mod n)` in `[4^s, 8^s]` satisfies
`T ≥ 8^s/(2φ(n)√n log(8^s)) = 8^s/(n^{3/2}log 8^s)`, and with `s = K log n`, `n = e^{s/K}`:
**`T ≥ (1/(s log 8))·8^{s(1 − 3/(2K log 8))}`.**

Bad primes are those dividing `Res(P,Q,Φ_s)` for sum-polynomials `P,Q`; `|Res(P,Q)| ≤ (2r)^{s/2} ≤ s^s`,
and `p ≥ 4^s` forces `B ≤ log₄(s)` bad primes per pair. Total bad triples
`≤ log₄(s)·C(s,r)² ≤ log₄(s)(2^s)² ≪ T`, so a good prime exists with `p < 8^s = n^{K log 8}`,
i.e. **`A = K log 8`**. For that prime the number of distinct sums is

> **`a := |H^{(+r)}| = C(s/2, r) ≥ (s/2r)^r`**,

and with `r = ρs+2`, `a ≥ (1/(2ρ))^{ρK log n + 2} = n^{ρK log(1/2ρ)}·(1/2ρ)² > n^C` since
`K > C/(ρ log(1/2ρ))` and `1/2ρ > 1`. ∎

## Differences from KKH 2026/782 that matter

| | Kambiré | KKH proper |
|---|---|---|
| rate | `ρ ∈ (0,½)` **forced** by `u < 2^{v−1}` | `δ ∈ (0,1)`; Prop 1 covers `[½,1)`, Remark 1 the rest |
| count | `C(s/2, r)` | **`2^r·C(s/2, r)`** (Lemma 1 — each index carries a sign) |
| list size | not stated | **Thm 1 Item 1 / Prop 2**: a genuine codeword count |
| additive combinatorics | required | **Remark 5 removes it** — distinct subsets give distinct vanishing polynomials |
| second route | — | **Appendix A**: quotienting + KKH's Lemma 3 (attributed to BCI⁺20; proof in BCH⁺25 §6), no resultants, and Prop 4's `p/(2n)` |

## Standing in this corpus

- Cited by `ACC.KKHSIZE` (superseded on four points by `ACC.KKHPROPER`).
- Its `H^{(+r)}` is `BCH⁺25` Definition 1.10's `E^{(+ℓ)}` and the corpus's own sumset object.
- **Use it for concrete parameter arithmetic; use KKH 2026/782 for what is true.**
