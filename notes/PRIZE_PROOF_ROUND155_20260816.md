# THE PRIZE — ROUND 155: the all-words Banaszczyk, partially PROVED — Theorem 155-A: the pair-spread part of every list satisfies a Kraft inequality, by an explicit two-line positive-definite certificate

**2026-08-16.** Asked to prove the all-words Banaszczyk (`Σ_{c∈Λ} q^{H(c)} ≤` budget, every word).
The full statement resists (and the round shows exactly where); but a sharp piece is now a
theorem with an explicit certificate — the third unconditional all-words result of the session,
and the first obtained by pure positivity.

> ## Theorem 155-A (the pair-spread Kraft inequality; unconditional, every word)
> Classify each error pair-slot as full-zero (`n₀`), half-zero (`n₁ = H`), or doubly-nonzero
> (`n₂`). Call a list element **pair-spread** if its error hits no pair twice (`n₂ = 0`). Then
> for every `w ∈ 𝔽_p^{256}` and the rung-3 list (`agreement ≥ 131`):
> ### `Σ_{c ∈ Λ(w,≥131),\ n₂(w−c) = 0} q^{H(c)} ≤ (2q)^{128}`,
> in particular, at `q = 1/2` exactly:
> ### `Σ 2^{−H(c)} ≤ 1` — **the half-pair patterns of pair-spread list elements satisfy Kraft**,
> and converting at the worst `H = 125`:
> ### `#{pair-spread list elements} ≤ 2^{128}q^{3} = 2^{125.04} < 2^{127}`.

### Proof (five steps, all elementary; verified numerically at `n = 16`).

1. **The kernel.** On the pair-alphabet `𝔽_p²` take `φ = A·1_{type0} + B·1_{type1} + C·1_{type2}`
   with `(A,B,C) = (2q, q, 0)`. Its three Fourier eigenvalues (R144's table, closed form) are
   `A + 2(p−1)B + (p−1)²C > 0`, `A + (p−2)B − (p−1)C > 0`, and `A − 2B + C = 0` —
   **positive-definite, with exact equality on the type-2 dual** (the certificate is extremal).
2. **The product.** `f = ∏_{pairs} φ` is PD on `(𝔽_p²)^{128}`.
3. **Coset domination** (Banaszczyk-for-codes, R135 Lemma A): `Σ_{v∈w−𝒞} f(v) ≤ Σ_{v∈𝒞} f(v)`.
4. **The code side collapses to one term.** At `ρ = 1/2`, every nonzero codeword has a
   doubly-nonzero pair: its zeros number `≤ k−1 = h−1`, so
   `n₂ = h − n₀ − n₁ ≥ h − n₀ − (h−1−2n₀) = 1 + n₀ ≥ 1`. Hence `C = 0` kills every nonzero
   codeword and `Σ_𝒞 f = f(0) = A^{128} = (2q)^{128}`.
   *(Verified: 0 of 20,000 random nonzero codewords had `n₂ = 0`.)*
5. **The ball side majorizes.** On pair-spread errors, `f = (2q)^{n₀} q^{n₁} ≥ q^{n₁} = q^{H}`
   since `2q > 1`. Chain: weighted pair-spread list `≤ Σ_{coset} f ≤ (2q)^{128}`. ∎
   *(Verified on 60 corrupted words: max weighted pair-spread list `0.137` vs bound `1.086`.)*

### What it covers, in the session's coordinates

Pair-spread means `F = 128 − H`: for `H ≤ 62` these are coherent (already Theorem 153-A); for
`H ∈ [63, 125]` they are **incoherent elements not covered by anything before** — the theorem
takes a genuine new slice out of the open set, graded:
`#{pair-spread with H = h₀} ≤ (2q)^{128} q^{−h₀} = 2^{1.91 + 0.985h₀}`.

### Why the full all-words Banaszczyk resists — the product no-go, quantified

Extending the certificate to `n₂ ≥ 1` requires `C > 0`, and then the code side revives: the
minimum-weight codewords (`2^{507}` of them at weight 129, minimal profiles `n₂ = 1 + n₀`) force
`C ≲ 2^{−7.9}`, while the crystal-zone ball profiles (`n₂ ≈ 62`) need `C^{62} ≥ q/(A^{65}B)`,
i.e. `C ≈ 1`. **Product certificates provably cannot reach the crystal zone** — correctly so,
since that zone's mass is genuinely crystal-scale and belongs to the class/lattice side (Theorem
B + RSD). The remaining open region is exactly `n₂ ∈ [1, ~62]` incoherent elements — the same
residual zone as ever, now pinched from *both* sides (`n₂ = 0` by 155-A; `n₂` large by the class
machinery). Whether a **non-product** PD certificate covers the middle is the weighted pair-LP
question (running; R144's negative was for the *unweighted* LP, and the `q^H`-weighted
constraints are exponentially weaker exactly where that LP was losing).

### The ledger of unconditional all-words results after this round

| theorem | covers | bound |
|---|---|---|
| 151-A | genuine Prony rank `≤ 3` words | list `≤ 1` |
| 153-A | coherent elements (`F ≥ 66`) | `≤ 2^{126.67}` |
| **155-A** | **pair-spread elements (`n₂ = 0`), any coherence** | **`≤ 2^{125.04}`; weighted: Kraft** |
| 143-A | all classes, almost all fields | `δ* = 125/256` two-sided |

Open: `n₂ ∈ [1, 62]`-incoherent elements at the given field — plus the given-field residual
(RSD / 140-A′) upstairs.

## Fences

Steps 1–5 are complete; the `ρ = 1/2` hypothesis enters only in step 4 (`k = h`; at lower rates
`n₂ ≥ h−k+1+n₀` is even larger, so the theorem holds a fortiori). The numerical checks are as
stated (one prime, `n = 16`, random draws). The Kraft reading at `q = 1/2` is exact arithmetic.
The no-go computation is an order-of-magnitude argument pinned by the exact min-weight count
`2^{506.7}`; its conclusion (products blocked at `n₂ ≈ 62`) is robust to the constants. The
weighted pair-LP run had not returned at commit time; its result will be appended. **The prize
is not proved; its open set shrank again.**
