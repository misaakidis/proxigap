# DIGEST — Guruswami & Sudan, *Improved Decoding of Reed–Solomon and Algebraic-Geometry Codes*

**Journal version dated 11 May 1999** (IEEE Trans. IT 45(6), 1999), 26 pp.
Local copy `refs/gs99_guruswami_sudan.pdf`. Text via `pypdf` (ligature-mangled but complete).
**This is `[GS99]` throughout the prize literature — the algorithm that defines the Johnson radius
as the operative frontier.** It is the *floor* our `DERIVATION` §3–§4 re-proves elementarily, and
the barrier that `THEOREM_B` and the tree-packing paper both aim past.

**Convention warning (important).** GS99 uses `k` = **degree** and codes `[n, k+1, n−k]`, so its
rate is `(k+1)/n`. All repo documents use ABF26's `k` = **dimension**, `ρ = k/n`. Every `k` below is
GS99's degree; translate as `k_GS = k_repo − 1`.

---

## 1. The problem, verbatim in GS99's framing

> "the list decoding problem for Reed-Solomon codes reduces to the following *curve-fitting* problem
> over a field `𝔽`: Given `n` points `{(x_i, y_i)}_{i=1}^n`, `x_i, y_i ∈ 𝔽`, and a degree parameter
> `k` and error parameter `e`, find all univariate polynomials `p` of degree at most `k` such that
> `y_i = p(x_i)` for all but at most `e` values of `i ∈ {1,…,n}`."

This is the **polynomial reconstruction problem**; agreement `t := n − e`.

## 2. The main results

> ### Theorem 8 (correctness)
> "Algorithm Poly-Reconstruct on inputs `n, k, t` and the points `{(x_i, y_i) : 1 ≤ i ≤ n}` correctly
> solves the polynomial reconstruction problem provided **`t > √(kn)`**."

> ### Theorem 12 (runtime)
> "The polynomial reconstruction problem can be solved in time `O(n^15)`, provided `t > √(kn)`, for
> any field `𝔽` of cardinality at most `2^n`. Furthermore, if `t² = (1+ε)kn`, then the problem can be
> solved in time `O(n³ε^{−6})`."

> ### Corollary 13 (the Johnson radius, as a decoding radius)
> "Given a family of Generalized Reed-Solomon codes of constant message rate `ρ`, an error-rate of
> `ε = 1 − √ρ` can be list-decoded in time `O(n^15)`."

**`δ_J = 1 − √ρ` — the number the whole prize program is trying to beat.** GS99 is *algorithmic*;
the combinatorial Johnson bound (`[Joh62]`) predates it and is what our `DERIVATION` §3 re-derives
by a generic argument on the augmented code `𝒞 + 𝔽f₂`.

> ### Proposition 9 (the list-size bound — the piece the prize actually needs)
> "The number of codewords that lie within a Hamming ball of radius `e < n − √(kn)` in an
> `[n, k+1, d]_q` Generalized Reed-Solomon code is **`O(√(kn³))`** (which is in turn `O(n²)`)."
>
> *Proof (verbatim shape).* "By Lemma 5, the number `M` of such codewords is at most the degree
> `deg_y(Q)` of the bivariate polynomial `Q` in `y`. Since the `(1,k)`-weighted degree of `Q` is at
> most `l`, `deg_y(Q) ≤ ⌊l/k⌋`. Choosing `t = ⌊√(kn)⌋ + 1` … `M = O(l/k) = O(knt/k) = O(√(kn³))`."

> ### Corollary 10 (the constant-rate list size)
> "For a family of constant (relative) rate `ρ` Generalized Reed-Solomon codes, the number of
> codewords in a Hamming ball of (relative) radius `ε = 1 − (1+γ)√ρ`, for any constant `γ > 0`, is
> **`O(1/γ²)`**."

**This is the shape everyone inherits:** *inside* Johnson the list is `O(1/γ²)` where `γ` is the
relative slack; *at* Johnson it degrades to `O(n²)`; *beyond* Johnson the method says nothing.

## 3. The mechanism, and exactly where it stops

Two steps, both classical after this paper.

**Step 1 (interpolation).** Find a nonzero bivariate `Q(x,y)` with `(1,k)`-weighted degree `≤ l`
vanishing to order `≥ r` at every `(x_i, y_i)`. This is a homogeneous linear system: the number of
constraints is `n·C(r+1, 2)` and the number of monomials is `≈ l(l+2)/(2k)`, so a nonzero solution
exists whenever

> **`n·C(r+1,2) < l(l+2)/(2k)`**  (Lemma 6 / Lemma 7).

**Step 2 (root-finding).** If `p` has degree `≤ k` and agrees with the data on `t > l/r` points, then
`(y − p(x)) | Q` (Lemma 5), because `Q(x, p(x))` has degree `≤ l` but `≥ rt` roots.

**The barrier.** Combining, one needs `rt > l` and `n·C(r+1,2) < l(l+2)/(2k)`; Lemma 7 shows both are
satisfiable **iff `t² > kn`**. That is the entire content of `δ_J = 1−√ρ`:

> the interpolation budget is a **degree/Bézout count**, and the two degree budgets cross exactly at
> `t = √(kn)`. Nothing about the evaluation points is used — the argument is uniform over all `ℒ`.

**This is why Johnson is the frontier and why it is domain-blind.** Any improvement must use the
structure of `ℒ` (our route: `ℒ = μ_n` smooth, via cyclotomic arithmetic) or the freedom to *choose*
`ℒ` (the tree-packing route: generic evaluation points). See
`refs/DIGEST_glstw_treepacking.md` §5 and `notes/SYNTHESIS_three_certificates_20260812.md`.

## 4. The rest of the paper (for completeness)

- **§3 consequences.** Theorem 15 (list decoding with a *mixture* of erasures and errors);
  **Theorem 16**: the list-decoding problem for `[n, k+1, d]` GRS codes solvable for
  `e < n − √(n(n−d))`; **Theorem 17**: "list decoding from uncertain receptions" (each position
  supplies a *set* of candidate symbols) — **this is list-recovery, five years before the name**, and
  it is why the tree-packing paper says "the Guruswami–Sudan algorithm is in fact a list-recovery
  algorithm".
- **Theorem 18 (weighted curve fitting).** The weighted polynomial reconstruction problem is solvable
  in time polynomial in the sum of the weights — the basis of all later soft-decision decoding.
- **§4 algebraic-geometry codes.** Lemmas 19–26 and **Theorem 27**: for an `[n,k,d]` AG code the same
  method corrects `e < n − √(n(n−d₀))` errors, `d₀` the designed distance. Requires a "reasonable"
  representation of the function field (Lemma 21, Proposition 22) and uses order functions
  `ord(f,x)` (Lemma 20). **`n − √(n(n−d₀))` is the same square-root law**; AG codes buy a better
  `d₀`, not a better exponent.
- **Alternant/BCH codes** get the same `n − √(n(n−d₀))`.

## 5. Findings relevant to this program

1. **The Johnson radius is a Bézout coincidence, not a coding-theoretic law.** Two degree budgets
   (interpolation dimension vs. forced root count) cross at `t² = kn`. There is no obstruction
   statement in GS99 saying lists blow up past it — only that *this* method stops.
2. **Prop. 9's `O(n²)` list bound is uniform over received words.** It is therefore *far* above the
   truth for typical words and *far below* the truth for the extremal ones. Our coset ladder
   (`THEOREM_B` §3) exhibits, on the smooth domain and just past Johnson, lists of size `2^{251}` —
   so the "list is polynomial" intuition is a statement about the *Johnson region only*.
3. **GS99 is the reason `ε_mca`'s floor was Johnson for 25 years**, and the reason our elementary
   §3–§4 rederivation matters: it reaches the same radius with no bivariate interpolation, by generic
   Johnson on the augmented code `𝒞 + 𝔽f₂` — and therefore transfers to mca, which GS99 does not.
4. **Theorem 17 (uncertain receptions) is the list-recovery ancestor** of `[GLSTW]`'s Theorem 1.2 and
   of `[BCHKS25]`'s `E^{(+ℓ)}` machinery. Worth citing as the origin when writing up.
