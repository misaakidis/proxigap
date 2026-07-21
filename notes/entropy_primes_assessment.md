# Entropy and primes as the promising direction: honest assessment, and the one version that survives

*2026-07-21. Response to the proposal that the way through is information entropy plus prime
numbers. Both halves have been probed hard with negative results, recorded below. But working out
*why* entropy fails exposes a reframing that is genuinely new to this corpus and is a candidate
**fifth source of inequality** — which is the one thing `block_product_pursued.md` §4 says we need.*

---

## 1. What is already established against each half

**Entropy — two impossibilities, both proved today.**

- **Min-entropy chain rules give exactly the trivial bound, and are tight.**
  `H_∞(X|Z) ≥ H_∞(X) − log|supp Z|` yields precisely `Λ_max ≥ A`, a *lower* bound. Upper-bounding
  `max_z` requires excluding concentration, and the chain rule is tight for concentrated maps — so
  **no inequality in `(H(M), |supp Z|, H(Z))` can bound `Λ_max` above.**
- **The entropy method (Shearer / Han) provably caps at Johnson.** Applied to the constant-weight
  code (R4) it sees only the distance property, and distance-only bounds coincide *exactly* with
  Johnson (our proved GV = Johnson identity).

**Primes — the most thoroughly refuted direction in the corpus.**

- **Six arithmetic predictors of the gas, all null:** `3 | p−1` (O/E 0.968 over 4816 orbits),
  `v₂(p−1)` excess (corr. −0.06; the highest-excess primes give *zero*), `5|p−1`, `7|p−1`,
  `ω(p−1)`, Fermat-ness (O/E 1.000).
- **The `p`-dependence at `m=4` is pure density**: `N_sp ≈ Poisson(n³/24p²)`, verified over four
  decades — at `n=65536, p=65537` predicted 2730.58, measured 2730.
- **Prime exclusion is refuted by construction**: Kambiré builds bad primes `p ≡ 1 (mod n)`,
  `p < n^A`, via quantitative Linnik. The bad set is non-empty and explicitly constructible.
- **Averaging over `p` is Fubini-circular**, and norm relaxation loses exactly `φ(n)`.

## 2. Why entropy fails, stated precisely — and what it implies

> **⚠ CORRECTION 16 (`injectivity_inequality.md`).** The premise of this section is **false**.
> Information theory bounds entropy from *above* routinely — subadditivity, Shearer's lemma, Han's
> inequality — and that is exactly the entropy method, assessed separately and correctly in
> `INFORMATION_THEORY_LENS.md` §3 (caps at Johnson on (R4)). The decoder conclusion below survives
> on its own terms; the reasoning that produced it does not. **What the correction yielded:** given
> the right conditioning — *blocks*, not coordinate subsets — the same machinery gives a new
> unconditional bound `Λ_max ≤ 2^{n−d₀}`, valid at every `z`, in the open window where Johnson does
> not apply.

The failure has a clean cause, and it is not incidental:

> **Information theory bounds entropy from *below*** (you cannot compress below the entropy).
> **We need an *upper* bound on the conditional entropy** `H_0(M | Z = z)`, since
> `Λ_max = 2^{max_z H_0(M|Z=z)}`.

And upper bounds on entropy have exactly one source: **exhibiting a short description.** So

> **Bounding `Λ_max` ⟺ showing `M` is recoverable from its syndrome `z` plus `log(poly(n))` bits
> of advice ⟺ exhibiting a *decoder*.**

This is why every information-theoretic route has returned the trivial bound: they are all
attempts to bound an entropy from above using tools that bound entropy from below.

## 3. The version that survives: the fifth source of inequality may be *algorithmic*

`block_product_pursued.md` §4 lists the four exhausted sources of inequality — interpolation,
degree/root-counting, positivity, external algebraic relation. §2 above suggests a fifth that is
**not** on that list:

> **A decoding procedure.** An explicit algorithm recovering `M` from `(z, \text{advice})` bounds
> `Λ_max` by `2^{|\text{advice}|}`, directly and constructively.

Two observations that make this more than a restatement:

1. **It is a genuinely different kind of object.** Guruswami–Sudan *is* a decoder, but its bound
   comes from interpolation (source 1) and caps at Johnson. A decoder need not be
   interpolation-based — Berlekamp–Massey is linear-algebraic, Sudan's is interpolation,
   Guruswami–Rudra's uses folding. **The source of the inequality is the algorithm's correctness
   proof, and that can draw on anything.**
2. **It changes what to look for.** Instead of "find an inequality bounding a count", the task
   becomes "find a procedure that reconstructs a block-free `M` from `w` power sums with
   `O(log n)` bits of advice". That is a concrete, checkable engineering question, and failure
   modes are diagnosable (where does the reconstruction become ambiguous?).

**Where the primes enter, if they do.** Not as an exclusion (refuted) and not as a predictor of
the gas (six nulls), but possibly as *advice*: the decoder is allowed to depend on `p`, and `p`
carries `O(log n)` bits. Whether a `p`-dependent reconstruction exists is untested. This is the
only formulation in which "primes help" survives contact with the measured evidence — and note
it is consistent with that evidence, since it does not require the gas to have arithmetic
structure, only that `M` be reconstructible.

## 4. Honest odds

I would not present this as promising so much as **unexhausted**. Against it: the decoder
formulation is equivalent to the problem (by §2 it is an iff), so it inherits the difficulty
entirely; and the natural decoders (syndrome decoding, Berlekamp–Massey, GS) are exactly the ones
that cap at `w/2` or at Johnson. In its favour: it is the only source of inequality not on the
exhausted list, it makes the target constructive rather than existential, and its failure points
are localisable in a way that "no inequality exists" is not.

> **⚠ The concrete test proposed below is CIRCULAR** — see `splitting_advice_circular.md`. By the
> block-product bijection, the advice needed to split `z` *equals* `log Λ_max^{block-free}(z)`, so
> the test measures the target by another name. The general claim of §2–3 (bounding `Λ_max` ⟺
> exhibiting a decoder; a source of inequality not on the exhausted list) is unaffected; only this
> first test fails.

**Concrete first test.** At `w = 2, d₀ = 4` the within-block map is *injective on proper subsets*
(verified 5/5) — i.e. **within a block, a decoder exists and is trivial.** The question is
whether block-wise decoding composes across the `B ∈ {4,…,10}` blocks. That is exactly the
block-product form, and the obstruction is that the syndrome constrains only the *sum* of block
contributions. **Ask: how much advice does it take to split `z` into its `B` block contributions?**
If `O(log n)`, (R★) follows. If `Θ(n)`, the route closes and we learn where.

That question is well-posed, small, and has not been asked.
