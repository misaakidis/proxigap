# THE PRIZE — ROUND 151: Theorem 151-A — the first unconditional all-words theorem above Johnson: low-Prony-rank words have trivial lists, at every rung, sharply at the border-rank ladder

**2026-08-16.** "Prove the prize": the strongest provable piece today is the stratum theorem that
147-A left as a candidate. Recast in Prony/moment language the normalization ambiguity that
stalled it disappears, the proof is eight elementary lines, and the verification table confirms
every case — including the nontrivial one (words *far* from the code with provably empty lists
above Johnson).

> ## Theorem 151-A
> For `w ∈ 𝔽_p^{256}` let `m_j = Σ_{x∈μ_{256}} w_x x^j` (`j = 1..128`) be its moment (syndrome)
> sequence, and suppose `m` admits a representation
> `m_j = Σ_{i=1}^{r} γ_i ξ_i^{j}` with `r ≤ a`, all `γ_i ≠ 0`, `ξ_i ∈ 𝔽̄_p` distinct
> (confluent/derivative terms allowed with the obvious modification). Then for the rung-`a` list
> (agreement `≥ 128 + a`, i.e. error support `≤ 128 − a`):
> - **(i)** if all `ξ_i ∈ μ_{256}`: `|Λ| = 1` — the single codeword `w − Σγ_iδ_{ξ_i}` at distance
>   `r ≤ a` (agreement `≥ 256−a`, deep inside unique decoding);
> - **(ii)** otherwise (any atom off `μ_{256}`, or any confluent term): `|Λ| = 0` — the list is
>   **empty**, even though `w` may be far from the code.
>
> In particular at the prize's binding rung `a = 3`: **every word whose syndrome is a genuine
> `≤3`-atomic sequence has a trivial list at `δ = 125/256`** — an all-words statement above the
> Johnson radius, unconditional, for a fixed smooth domain.

### Proof.

**1 (moments see only the error).** For any codeword `c` (`deg < 128`) and `1 ≤ j ≤ 128`:
`Σ_x c(x)x^j = Σ_d c_d Σ_x x^{d+j} = 0` since `0 < d+j < 256`. So `m(w) = m(w − c)`, and the
rung-`a` list is exactly the set of representations of `m` as a `t`-atomic measure supported on
`μ_{256}` with `t ≤ 128 − a`, distinct atoms, nonzero weights.

**2 (every support-annihilator is divisible by `g`).** Let `T` (|T| = t) support such a
representation and `h_T(z) = ∏_{τ∈T}(z − τ)`. Prony: `Σ_{l=0}^{t} (h_T)_l\, m_{j+l} = 0` for
`1 ≤ j ≤ 128 − t` — a window of length `128 − t ≥ a ≥ r`. Substituting the `r`-atomic form:
`0 = Σ_i γ_i\, h_T(ξ_i)\, ξ_i^{j}` for `r` values of `j`; the `r×r` Vandermonde in the distinct
`ξ_i` is invertible, so `γ_i h_T(ξ_i) = 0`, so `h_T(ξ_i) = 0` for every `i`:
### `g(z) := ∏_i (z − ξ_i)` divides `h_T`.
(Confluent term at `ξ`: the same argument yields `h_T(ξ) = h_T'(ξ) = 0`, i.e. `(z−ξ)² | h_T`.)

**3 (conclusion).** `h_T` is squarefree with all roots in `μ_{256}`. If some `ξ_i ∉ μ_{256}`,
or a confluent factor is required, no such `h_T` exists — the list is **empty**. If all
`ξ_i ∈ μ_{256}` and distinct: `T ⊇ {ξ_i}`, and the weight system on `T` (`t ≤ 125 < 128` points,
Vandermonde) has the **unique** solution `γ` on the atoms and `0` elsewhere — every
representation is the `r`-atomic one padded, i.e. one codeword. ∎

### Verification (`n = 16, k = 8, p = 1153`; rung analog `a = 3`, agreement `≥ 11`):

| case | `r` | max agreement | theorem's claim | verdict |
|---|---|---|---|---|
| atoms in `μ` (`c` + weight-`r` error) | 1,2,3 | 15, 14, 13 | list = 1 (the codeword) | ✓ |
| atoms **off** `μ` | 1,2,3 | 8, 9, 9 | **empty** at ≥ 11 | ✓ (and the words are at distance 7–8 from `𝒞` — far) |
| confluent (`m_j = jξ^j`) | 2 | 9 | empty | ✓ |
| `r = 4` off-`μ` (no theorem) / generic | — | 9 / 9 | — | scale too small to probe sharpness |

### Remarks.

1. **The window arithmetic is R147's availability threshold, re-derived**: step 2 needs
   `128 − t ≥ r ⟺ r ≤ a` — precisely "border rank `≥ a+1` is required to attack rung `a`". Two
   independent derivations (apolar CI degrees; Prony windows) now agree, which is what the
   147-A candidate was missing.
2. **Sharp at the ladder**: at `r = a + 1` the theorem must fail — and does, constructively: the
   C.5/R125 words are exactly the rank-`(a+1)` sequences (with boundary/degenerate structure),
   carrying the `2^{243.66}`-scale families. The excluded degenerate case in the hypothesis
   ("genuine recurrence") is exactly where R125 lives: its sequence
   (`m_j = 0` for `j < 128`, `m_{128} ≠ 0`) satisfies **no** short recurrence on the full window.
3. **Scope, honestly**: the stratum has dimension `~2r ≤ 6` in the 128-dimensional syndrome
   space — thin. Generic words have rank ≈ 64. The value is (a) it is, to this programme's
   knowledge, the **first unconditional every-word statement above Johnson for a fixed smooth
   evaluation domain** (literature check queued for the next permitted subagent); (b) it proves
   the base case of the stratified program (R147 §4): the safety half = the same statement at
   every rank `r`, with the conclusion weakening from "≤ 1" to "≤ the stratum's family count" as
   `r` crosses each availability threshold; (c) its mechanism (window + Vandermonde + squarefree
   divisibility) is exactly the elementary, generalized kind the endgame wants.
4. The generalization to all rungs is stated and proved above (`r ≤ a` uniformly); at `a = 64`
   it degrades to unique decoding, at `a = 1` it covers rank-1 sequences at `δ = 127/256`.

## Fences

The proof is complete as written; the only conventions used are `Σ_{x∈μ_n}x^s = n·[n|s]` and
invertibility of Vandermonde/binomial objects (all fine, `p > n`). Verification: one prime, one
`n`, several random draws per case; the off-`μ` cases were also checked to be far from the code.
Sharpness at `r = a+1` is by the existing attack constructions, not new measurement. The
"first above Johnson" claim is a literature-priority claim, unverified. **This proves a stratum
of the prize's safety half, unconditionally. The prize — all words, given field — is not
proved.**
