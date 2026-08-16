# THE PRIZE — ROUND 109: Shor's frame, the operator identity, and the corrected target — an `L¹` bound on the spectrum
**2026-08-16.** Shor (not Schur), and the eigenvalue thread. Both land: Shor's frame explains *why*
the problem is hard in one sentence, the operator identity is exact and new, and together they
**correct R108's target into one whose measured values sit comfortably inside**.

> **A. SHOR'S FRAME, EXACT.** The additive shifts `S_v` (`v ∈ μ_n`) commute with the multiplicative
> operator `M : f(x) ↦ f(α^{-1}x)`, **because `α·μ_n = μ_n`**. So they are simultaneously
> diagonalisable and the Gauss periods are their joint spectrum.
>
> > **Shor's algorithm works because the QFT aligns additive and multiplicative structure. `K(x)`
> > measures exactly the failure of that alignment for a small subgroup.** Same fact, two sides —
> > and it is why period-finding is easy and our problem is not.
>
> **B. THE OPERATOR IDENTITY (exact, new).**
>
> > **`[T^s] ∏_{v∈μ_n}(I + T·S_v) = Σ_λ N(λ)·S_λ`**
>
> — the class-count function `N` **is** the connection function of an operator whose eigenvalues are
> `e_s(z(w))`. By Newton that operator is a universal polynomial in `A_1,…,A_s`, where
> `A_m = ` adjacency of the **dilated** Cayley graph `Cay(𝔽_p, m·μ_n)`. R103's identity, at operator
> level.
>
> **C. AND THE EXACT SPLIT, verified to the integer at 12 primes:**
>
> > **`N(0) = C(n,s)/p + ((p−1)/p)·mean_w e_s(z(w))`.**
>
> **D. THE CORRECTED TARGET.** R108 bounded `mean_w|e_s|` by coefficientwise domination and got
> `2^{170}` — lossy because domination wildly overestimates the *tail*. **Measured, the mean stays
> comparable to the crystal while the max grows:**
>
> | `p` | 17 | 97 | 113 | 241 | 257 | 353 | 449 | 577 |
> |---|---|---|---|---|---|---|---|---|
> | `mean_w\|e_s\|` | 1.0 | 71.1 | 16.4 | 29.4 | 53.3 | 69.6 | 50.1 | 85.0 |
> | `max_w\|e_s\|` | 1 | 375 | 91 | 120 | **354** | **788** | **649** | **1762** |
> | `mean/crystal` | 0.014 | 1.015 | 0.234 | 0.420 | 0.761 | 0.994 | 0.715 | **1.215** |
>
> > **The target is `mean_w|e_s(z(w))| ≤ 2^{127}` — i.e. within a factor `7.2` of the crystal
> > `2^{124.15}`. Every measured ratio is `≤ 1.22`.**
>
> This is an **`L¹` bound on the spectrum**, and it is the first target in this programme whose
> measured values sit *comfortably* inside rather than razor-thin outside.

---

## 1. Why R108's bound was the wrong norm

`N(0) ≤ C(n,s)/p + mean_w|e_s(z(w))|` is exact and nearly tight. R108 then bounded the mean via
`|e_s| ≤ C(B(w)+s−1,s)` and integrated against `Pr[B ≥ t√n] ≤ 22e^{−t²}`, getting `2^{170}`.

**The loss is entirely in the tail.** The domination bound is a worst-case estimate applied where the
measure is small but the estimate is enormous — `max_t 22e^{−t²}C(16t+129,130)` is maximised at
`t = 6.5`, i.e. at eigenvalues that occur with probability `e^{−42} ≈ 2^{−61}` yet are assigned a
value `2^{231}`. The true tail is heavy but nowhere near that heavy: measured `max_w|e_s|` reaches
`1762` while `mean_w|e_s|` is `85` — a ratio of 21, not `2^{46}`.

> **The right object is `‖spectrum‖_1`, not `‖spectrum‖_∞` composed with a tail model.**

## 2. What the measurements say about the structure

`mean(e_s)` and `mean|e_s|` are close in most rows (`71.07` vs `66.00`; `35.31` vs `31.90`; `85.04`
vs `79.83`). So:

> **The eigenvalues are mostly *positive* and of size ≈ crystal, with a small-measure heavy positive
> tail. The crystal is not produced by cancellation — it is the typical eigenvalue.**

That is a genuinely different picture from the one R90–R103 worked with (where the crystal was the
*phase-free term* and everything else was supposed to cancel). Both are true: the phase-free term is
`u`-independent and equals the crystal, and the measurements now say the *typical* eigenvalue is of
that same size. **The `b ≥ 1` terms do not need to cancel to zero — they need only to average to
something of crystal size, which is a far weaker requirement than R90 assumed.**

And it explains the exact split in **C**: at good primes `N(0) = crystal` arises as
`C(n,s)/p + mean` — e.g. at `p=257`, `50.08 + 19.92 = 70` exactly. **Neither term is the crystal;
their sum is.**

## 3. The target, stated

> **Open (109-A).** For `μ_n ⊂ 𝔽_p`, `n = 256`, `s = 130`, `p ≈ 2^{255}`:
> **`mean_{w ∈ 𝔽_p^*/μ_n} |e_s(z(w))| ≤ 2^{127}`**, i.e. within a factor `7.2` of `C(128,65)`.

- **It suffices**: `N(0) ≤ C(n,s)/p + mean = 2^{−3.37} + mean`, so `mean ≤ 2^{127}` closes the
  `λ = 0` case, and R102's `√n` gain already covers `λ ≠ 0`.
- **It subsumes the ternary criterion** (R103 §2) — `N(0)` includes the extras.
- **It is an `L¹` bound on the spectrum of an explicit operator** (§B), not a pointwise bound on
  Gauss periods.
- **Measured ratios: 0.014–1.215, all far inside 7.2.**

## 4. Fences

§A and §B are exact algebra. §C is verified to the integer at all 12 primes computed. §D's
measurements are at **one** `(n,s) = (16,8)` and `p ≤ 577`; the ratio `mean/crystal` is **not**
proved bounded, and whether it stays `O(1)` as `n → 256` is precisely Open 109-A — a `√(n)`-type
growth in that ratio would already break it (`7.2` of margin against a possible `√(256/16) = 4`
scaling is not comfortable). The claim that R108's loss is "entirely in the tail" is supported by
`max/mean = 21` measured against `2^{46}` assumed, at small parameters only. §2's reading is an
interpretation of 12 data points. **The target is corrected and improved, not met. The prize is not
proved.**
