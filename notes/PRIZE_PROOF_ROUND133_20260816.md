# THE PRIZE — ROUND 133: the incidence formulation of the safety half is degenerate, and the degenerate locus is exactly the code

**2026-08-16.** Trying to attack §8 of THE_REDUCTION with R125's criterion — which is *linear in the
spectrum* `Ĝ`, so the safety maximum looks like a clean incidence problem — the search returned the
ceiling at every rung and every prime. That is not a bug in the search. It is a defect in the
statement.

> **A. THE CORRECTION.** THE_REDUCTION §8 says:
>
> > *"So `max_w|Λ|` is **the maximum number of the `C(n,b)` points `(e_1(B),…,e_b(B)) ∈ 𝔽_p^b` on a
> > codimension-`j` affine subspace**."*
>
> **False.** The criterion counts *subsets*, and
>
> ### `#subsets = Σ_{c ∈ Λ} C(agree(w,c), k+j) ≥ |Λ|`,
>
> with the maximum of the left side attained at its ceiling `C(n,b)` — **by any codeword**, where the
> right side is `1`.
>
> **B. THE MECHANISM, EXACT.** For `w = P ∈ 𝒞` (deg `P < k`), `g_x = xP(x)` and
> `Ĝ(m) = Σ_x P(x)x^{m+1} = n·P_{n−m−1}`, so
>
> > `supp(Ĝ) ⊆ {n−k, …, n−1}` — **exactly the complement of the window `{b−l+i} = {0,…,n−k−1}`
> > that the criterion reads.** Every condition is then vacuous, for every `B`.
>
> **C. MEASURED** (`n=16, k=8, p=1153`, `w` a random codeword):
>
> | `j` | `|A|` | subsets found | ceiling `C(16,b)` | `|Λ|` | `supp(Ĝ)` |
> |---|---|---|---|---|---|
> | 1 | 9 | **11440** | 11440 | **1** | `{8,…,15}` |
> | 2 | 10 | **8008** | 8008 | **1** | `{8,…,15}` |
> | 3 | 11 | **4368** | 4368 | **1** | `{8,…,15}` |
>
> predicted `supp(Ĝ) = {n−k,…,n−1} = {8,…,15}` ✓.

---

## 1. The degenerate locus is *exactly* `𝒞`

Suppose all `C(n,b)` conditions hold for some `Ĝ`. The conditions are
`Σ_l (−1)^l e_l(B)·Ĝ(b−l+i) = 0`, linear in `Ĝ`, with coefficient vector
`((−1)^l e_l(B))_{l=0..b}`. These vectors, over all `B`, span `𝔽_p^{b+1}` (they include `e_0 = 1`
identically and the `e_l` are algebraically independent enough — verified by rank at `n = 16`), so
`Ĝ` must vanish on the whole window `{0,…,b+j−1} = {0,…,n−k−1}`, i.e. `supp(Ĝ) ⊆ {n−k,…,n−1}`, i.e.
`w ∈ 𝒞`. **So the incidence maximum `C(n,b)` is attained on the code and nowhere else.**

> **Consequence.** The incidence formulation is only meaningful *with the constraint `w ∉ 𝒞`*, and
> with that constraint it is exactly the safety question again — no reduction has occurred. The
> route "bound the incidence, get safety" is **closed**: its unconstrained optimum is the trivial
> ceiling.

This also explains why the dense-`Ĝ` search of open problem 4 returns `#B` at every rung: **best
improvement walks straight into the code**, which is a global maximum of the wrong objective.

## 2. R125's family survives the same test — its 715 are genuine codewords

The obvious worry is that R125's `715` is the same overcount. It is not.

> `w_x = x^{n−1} + c·x^k` at `n=16, k=8, p=1153`, `|A| = k+1 = 9`:
>
> | `c` | `0` | `1` | and all 16 values `c ∈ μ_n` |
> |---|---|---|---|
> | subset count | 0 | **715** | **715** each |
> | `|Λ|` (distinct codewords) | 0 | **715** | **715** each |
>
> **Subset count = codeword count = `C(16,7)/16 = 715` exactly**, so every one of the 715 sets `A`
> carries a *distinct* interpolant with agreement exactly `9`. R125, R124's `715` and the subagent's
> M6 verification are all sound, and `c = 0` correctly gives the empty list (the word degenerates).

So the defect is in §8's *identification*, not in the family it identifies.

## 3. What the corrected statement is

> **`max_w |Λ(w, δ)| = max` over `Ĝ` with `supp(Ĝ) ⊄ {n−k,…,n−1}` of the number of `B`-points on the
> corresponding codimension-`j` subspace whose interpolants are distinct** — and `#points ≥ |Λ|`
> always, with equality iff every list element has agreement exactly `k+j` (which held for R125's
> word, and fails as soon as some codeword agrees on `k+j+1` positions).

## 4. Fences

§A/B/C are exact: the mechanism is a two-line computation and the measurement matches it at three
rungs with `supp(Ĝ)` identical to the prediction. §1's spanning claim is verified by rank at `n = 16`
and argued, not proved, in general — but the conclusion it supports (that codewords are degenerate)
is measured directly and does not depend on it. §2 is exact enumeration over all `C(16,8) = 12870`
interpolants for all 18 values of `c` at one prime. My own hill-climb in §133b found only `38` at
`j=1`, `3` at `j=2`, `1` at `j=3` — far below R125's constructed `715`, so **that search is weak and
its numbers are lower bounds only**; they are reported to show the search does not find the
construction, not to bound anything. **No bound on the prize is affected. The prize is not proved.**
