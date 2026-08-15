# THE PRIZE — ROUND 73: the operating point, composed — and the open half is one theorem's mod-`p` transfer

> **⚠ CORRECTED BY R75.** `m = k+q` sits **above** the Elias radius (`0.49609375` vs `0.49607861`),
> so this is an **attack-side** ledger, not the safety half. §2's reading of `C(127,64)` as `Λ_max`
> with "4.83 bits of headroom" and §5's "the safety half ⟸ the mod-`p` transfer" are **retracted**.
> §3 (block-freeness = fold survival) and §4's composition stand. See
> `notes/PRIZE_PROOF_ROUND75_20260815.md`.
**2026-08-15.** R72 ended on a pointer: at the prize's own size the crystal is sub-average. Following
it composes the whole thing, and the remaining gap turns out to be a single statement.

> **1. THE CRYSTAL IS STRUCTURALLY ABSENT AT THE OPERATING SIZE — at all four rates, and by force.**
> `q` is a power of two, so `d₀ = 2q` exactly; `k` is a multiple of `d₀`; hence
> `m/d₀ = k/d₀ + 1/2` is **always half-integral** (`64.5 / 32.5 / 16.5 / 8.5`). `d₀ ∤ m`, so **no
> union of `μ_{d₀}`-cosets has the operating size.** The crystal is not the thing to exclude here.
>
> **2. SO `Λ_max` IS CARRIED ENTIRELY BY THE BLOCK-FREE SEED**, and the number falls out:
> `C(B−1, 64) = C(127,64) = 2^{123.17}` against a budget of `2^{128}` — **a 4.829-bit shortfall**,
> which is the corpus's Stirling sliver, now *derived from the operating point* rather than quoted.
>
> **3. BLOCK-FREENESS IS A FOLD-SURVIVAL CONDITION.** `fold^j(S)` is **exactly** the set of full
> `μ_{2^j}`-cosets contained in `S` (**verified 2400/2400**), so `τ(S)` from R65 is the largest `j`
> with a full `μ_{2^j}`-coset inside `S`, and **`S` is block-free ⟺ `τ(S) < log₂d₀`.** The corpus's
> central decomposition is a CA runtime, computable in `O(n log n)` with no enumeration.
>
> **4. AND THE COMPOSITION CLOSES THE CHARACTERISTIC-ZERO CASE.** Two block-free seeds `S, S'` share
> a syndrome ⟺ `(S∖S', S'∖S)` is a **band-vanishing PTE pair**. In characteristic zero every PTE move
> on a 2-power domain is a **swap of unions of full blocks** (corpus `PTE.TWOPOWER.RIGIDITY`) — which
> is incompatible with both seeds being block-free. **So in characteristic zero the syndrome map is
> injective on block-free seeds and `Λ_max = C(B−1, k/d₀)` exactly.**
>
> **5. THEREFORE: the open half at the operating point is the mod-`p` transfer of that one theorem.**
> Verified at 7 small cells: **every collision between block-free seeds is witnessed by a PTE pair
> that is not a block swap** — i.e. by a mod-`p` sporadic, and by nothing else.

---

## 1. The crystal is not present at the operating size

| `ρ` | `k` | `q` | `d₀ = 2q` | `m = k+q` | `m/d₀` | crystal? |
|---|---|---|---|---|---|---|
| 1/2 | 524 288 | 4096 | 8192 | 528 384 | **64.5** | **no** |
| 1/4 | 262 144 | 4096 | 8192 | 266 240 | **32.5** | **no** |
| 1/8 | 131 072 | 4096 | 8192 | 135 168 | **16.5** | **no** |
| 1/16 | 65 536 | 4096 | 8192 | 69 632 | **8.5** | **no** |

Not a coincidence: `q` is a power of two, so `d₀`, the least power of two exceeding `q`, is exactly
`2q`; and `k = ρn` is a multiple of `d₀` at every prize rate. Hence `m = k + d₀/2` and `m/d₀` is
half-integral **always**. This is the exact form of the corpus's remark that *"the crystal is EMPTY
at 520192"*, generalised to all four rates and given its reason.

## 2. So the count is the seed's, and the sliver is derived

By `MILE.SEED.SANDWICH`, every agreement set factors uniquely as `(t full blocks) ‖ S` with `S`
block-free and `syn(M) = syn(S)`. With `m ≡ q mod d₀` the seed has size `≥ q = 4096` and must occupy
at least one coset partially, so `t ≥ 1` and

> `Λ_max = C(B − 1, (m − 4096)/d₀) = C(127, 64) = 2^{123.17}`,  budget `2^{128}`,
> **shortfall `4.829` bits.**

(`C(128,64) = 2^{124.17}` is the `t = 0` term and is unattainable.) The `4.83`-bit sliver is usually
quoted as a Stirling defect; here it arrives as *the price of the seed occupying a coset*.

## 3. Block-freeness is fold survival

> **`fold^j(S)` = the set of full `μ_{2^j}`-cosets contained in `S`.** Verified against direct
> enumeration at `n = 16, 32, 64, 128` over 200 random sets each and `j = 1,2,3`: **2400/2400.**

Hence `τ(S) := max{j : fold^j(S) ≠ ∅}` is the largest `j` for which `S` contains a full
`μ_{2^j}`-coset, and

> **`S` block-free w.r.t. `d₀ = 2^b` ⟺ `τ(S) < b`.**

R65 introduced `τ` as a CA-native statistic and asked what it was good for; this is the answer.
**The corpus's block-free/seed decomposition and the fold-survival filtration are the same object**,
and `τ` computes it in `O(n log n)` — no enumeration, no group theory.

## 4. The composition, and characteristic zero

Let `S, S'` be block-free of equal size with `syn(S) = syn(S')`. Then with `A = S∖S'`, `B = S'∖S`:
`|A| = |B|` and `p_r(A) = p_r(B)` for `r = 1..w` — **a band-vanishing PTE pair.**

Corpus `PTE.TWOPOWER.RIGIDITY` **[THM]**: *"every PTE-`q` move on a 2-power domain is a swap of
unions of full blocks — the move graph is crystalline outright, over `ℤ`."* But if `A` and `B` are
unions of full `μ_{d₀}`-cosets and `A ⊆ S`, then `S` contains a full block — contradicting
block-freeness (unless `A = B = ∅`, i.e. `S = S'`).

> **In characteristic zero the syndrome map is injective on block-free seeds.** Hence
> `Λ_max = C(B−1, k/d₀)` exactly, and the safety half holds at the operating point with `4.829` bits
> to spare.

**Verified, and the verification is the sharp part.** Enumerating all block-free sets at seven small
cells and finding every syndrome collision:

| `p` | `n` | `w` | `\|S\|` | block-free sets | collisions | witness |
|---|---|---|---|---|---|---|
| 97 | 16 | 2 | 3 | 560 | 16 | **all non-block (sporadic)** |
| 193 | 16 | 2 | 3 | 560 | **0** | — |
| 97 | 16 | 2 | 5 | 4320 | 984 | **all non-block** |
| 193 | 16 | 2 | 5 | 4320 | 168 | **all non-block** |
| 257 | 16 | 2 | 5 | 4320 | 128 | **all non-block** |
| 97 | 16 | 3 | 5 | 4320 | **0** | — |
| 769 | 16 | 2 | 5 | 4320 | **0** | — |

**Every collision, at every cell, is witnessed by a PTE pair that is not a block swap** — i.e. by
exactly the objects characteristic zero forbids and R50/R51 exhibit mod `p`. And three cells have no
collisions at all.

## 5. What is left, stated exactly

> **The safety half at the prize's operating point ⟸ the mod-`p` form of `PTE.TWOPOWER.RIGIDITY`:
> that every band-vanishing PTE pair on `μ_{2^m}` over `𝔽_p`, of the relevant size, is a swap of
> full blocks.**

That is one statement. It is a theorem over `ℤ`, it is **false in general mod `p`** (R50/R51's
witnesses, `|A| = |B| = 3` at `w = 4`), and the whole question is whether it can fail *at the
deployed size*. The two things the programme has to say about that:

- the orbit first moment at deployed parameters is `2^{−975103}` — and by `MILE.NO.COUNTING` that is
  not an argument about a fixed instance;
- the open residue of R-C′ is exactly the rounding gap `w+2 ≤ s ≤ d₀−1` (R66), which is where the
  witnesses live and where `s = w+2` is already reduced to trinomials (R48).

**So the two live routes named in R67 §4 are now visibly the same route**, approached from opposite
ends: bound the block-free collisions (analytic, with `114` bits of slack) or classify the PTE pairs
in the rounding gap (arithmetic, finite). They are the same question.

## 6. Fences

§1 is exact arithmetic and the half-integrality argument is complete. §2 quotes
`MILE.SEED.SANDWICH`'s factorisation from the corpus (machine-checked there, not re-derived here);
the `t ≥ 1` step assumes the seed of size `q` cannot be spread so as to leave all `B` cosets free,
which holds because a seed of size `4096 < d₀` must lie inside cosets it does not fill — stated, not
proved in general. §3's identity is verified 2400/2400 at `n ≤ 128`, `j ≤ 3`; the general statement
is immediate from the definition and is safe. **§4's composition is of two corpus theorems, and I
have not checked whether the corpus already composed them** — it should be treated as a
re-derivation until that is confirmed; the seven-cell verification is mine and is exhaustive at those
cells, but they are all `n = 16` with `w ∈ {2,3}`. §5's `2^{−975103}` is quoted from an earlier round
of this session. **The prize is not proved.**
