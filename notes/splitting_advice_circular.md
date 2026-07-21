# The splitting-advice test is circular — and reformulation #10, recorded and not pursued

*2026-07-21. Follow-up on `entropy_primes_assessment.md` §4, which proposed measuring "how much
advice it takes to split `z` into its `B` block contributions". **That test is circular**, by the
bijection established the same day. Working it out did produce a clean polynomial form of the
splitting constraint (verified), which is reformulation #10 — recorded, and by our own rule not
pursued.*

---

## 1. The proposed test was circular

I proposed: *"how much advice does it take to split `z` into its `B` block contributions? If
`O(log n)`, (R★) follows."*

But `block_product_encoding.md` established that the map `(S_0,…,S_{B−1}) ↦ (y_0,…,y_{B−1})` is a
**bijection** on the block-free stratum. Therefore

```
    advice to split z  =  log #{valid splittings of z}  =  log Λ_max^{block-free}(z) .
```

**The advice *is* the thing we are trying to bound.** The test measures `Λ_max` by another name.
My framing of it as "cheap and well-posed" was wrong; it is well-posed and exactly as hard as the
problem.

*(The general point in `entropy_primes_assessment.md` §2–3 survives — bounding `Λ_max` ⟺
exhibiting a decoder, and that is a source of inequality not on the exhausted list. What fails is
only the specific first test I proposed for it.)*

## 2. What did come out: the polynomial form of the constraint

Writing `y^{(j)}` for block `j`'s syndrome and pulling back to block-0 coordinates via
`D_{g^j}^{-1}`, the splitting constraint becomes **[VERIFIED, 3/3 parameter sets, 200 random
block-free configurations each]**:

> For each `i = 1,…,w`, define `P_i(X) = Σ_{j=0}^{B−1} u^{(j)}_i X^j`, of **degree `< B`**. Then
> ```
>     P_i(g^i)  =  z_i .
> ```
> One evaluation constraint per coordinate, on a polynomial of degree `< B`.

The `w` polynomials are coupled only through the requirement that each coefficient vector
`(u^{(j)}_1,…,u^{(j)}_w)` lies in `Y_0`.

**The one genuinely new feature: `deg P_i < B = 1/(2γ) = O(1)`.** This is the first time the
object has presented *low-degree* polynomial structure. Every previous encoding was degree `Θ(n)`
(the locator `σ_M`) or degree `w!` (the variety `V_{m,w}`).

**And the trade-off that neutralises it:** there are `w = Θ(n)` such polynomials. Low degree,
many polynomials — the mirror image of the variety form (few objects, huge degree). The total
parameter count is unchanged, as it must be, since this is again a bijection.

**Where it lands:** the difference of two splittings gives `Q_i` with `(X − g^i) | Q_i` for every
`i`, which unwinds to `Σ_a δ_a a^i = 0` for `i = 1..w` — i.e. **(R5)**, the split-BCH codeword
formulation, reorganised by blocks. Consistent, and no new inequality.

## 3. Verdict, per our own rule

`block_product_pursued.md` §4: *"Do not spend your time on reformulation #10 unless it comes
attached to an inequality."* This is reformulation #10 and it does not. **Recorded and not
pursued.**

It does sharpen one thing for whoever picks this up: the corpus now has the object presented in
**both** extreme regimes of the polynomial method — few objects of huge degree (the variety), and
many objects of `O(1)` degree (this). Neither yields a bound. If a fifth source of inequality
exists, the evidence now says it is not a matter of finding the right degree/count trade-off in a
polynomial encoding; that axis has been explored to both ends.
