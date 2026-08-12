# The flatness port: the extremal case dies, the near-flat case survives, and a
# correction to my own "⟺"

*Attempting the route named at the end of the (DG) escalation — port the primal flatness barrier
to the dual ideal `M = ∏_{b≠−1}𝔭_b` and discharge Θ\* outright. **Two new theorems came out and the
route did not close.** The autocorrelation of every element of `M` is divisible by `p`
(**verified 8/8 cells**), which forces a dichotomy: an element is either *perfectly* flat or has
variance `≥ p²`. And perfectly flat elements of `M` are monomials, hence have `‖x‖ ≥ p`, hence
ratio `≥ p^{1/m} = 3.92` — **more than three times the 1.1473 threshold. The extremal case is dead.**
But a (DG) violator has mean `‖x‖² ∼ p²`, so variance `≥ p²` is only a **relative** variance of
`p^{−2}`, and Cartwright–Field then yields `E ≳ 2^{−496}` against the needed `0.2748`: **the
dichotomy is ~504 bits short of reaching the near-flat case.***

*Also here: a **precision correction** to `ORCH_the_diophantine_generic.md`, which stated an "⟺"
that is only a "⟸". No conclusion changes — the measured criterion was always the ratio — but the
statement was wrong as written.*

Script `experiments/flatness_port.py`, data `notes/data_flatness_port.txt`.

---

## 0. The correction, first

`ORCH_the_diophantine_generic.md` §3 and `ACC.THETASTAR` say:

> ~~`Θ* < 1+ε` **⟺** every nonzero `x ∈ M` has `E(x) > 2ln√(ln(1/ε)/π)`.~~

**That is an overstatement.** Since `‖x‖ = e^{E/2}|𝒩(x)|^{1/m}` and `|𝒩(x)| ≥ p^{m−1}`, the energy
gap **implies** the norm gap, but not conversely: an element whose norm `|𝒩|` sits well above
`p^{m−1}` can satisfy (DG) with small energy. The correct statement is

> **(DG) `⟺` every nonzero `x ∈ M` has `‖x‖/p^{(m−1)/m} > √(ln(1/ε)/π) = 1.1473`,
> and `E(x) > 0.2748` is SUFFICIENT for it.**

**Nothing downstream changes**: the escalation measured `λ₁(M)/p^{(m−1)/m}` — the ratio, the real
criterion — exactly, at every cell. What was mislabelled is the column heading `E_min`, which is
`2 ln(ratio)`, an **upper bound** on the energy of the norm-minimiser rather than its energy. The
27/27 verdict and the `√m` scaling stand untouched.

## 1. Theorem 188 — every autocorrelation of every element of `M` is divisible by `p` **[P + M]**

In `R/pR ≅ ∏_b 𝔽_p` (one factor per root `w^b`, `b` odd), an element `x` has `x·x̄` with component
`X(w^b)·X(w^{−b})` at `b`. For `x ∈ M`, `X(w^b) = 0` for every `b ≠ −1`; the component is nonzero
only if `b = −1` **and** `−b = −1`, i.e. `b = 1 = −1`, impossible for `m ≥ 2`. Hence

> **`x·x̄ ≡ 0` in `R/pR`: `p` divides `Ã(d)` for every `d`, including `Ã(0) = ‖x‖²`.**

**Verified: 8/8 cells (`m = 4, 8, 16`), every coset tested, no exception.**

**Corollary (the dichotomy).** Each `Ã(d)`, `d ≠ 0`, is `0` or `≥ p` in absolute value. Since
`σ² = Σ_{d≠0}Ã(d)²` (the banked fourth-moment identity), every `x ∈ M` satisfies

> **either `x` is perfectly flat (`Ã(d) = 0 ∀d≠0`), or `σ² ≥ p²`.**

## 2. Theorem 189 — flat elements of `M` are long **[P + M]**

If `x` is perfectly flat then `x·x̄ = c ∈ ℤ`, so every conjugate of `x²/c` has modulus 1 and `x²/c`
is an algebraic integer — by **Kronecker** it is a root of unity, so `x² = c·ζ^j` and `x` is a
monomial `d·ζ^i` (up to the square-root case). A monomial lies in `M` only if `p^{m−1} | d^m`, i.e.
`v_p(d) ≥ 1 − 1/m`, i.e. **`p | d`**. Therefore

> **every perfectly flat element of `M` has `‖x‖ ≥ p`, hence ratio `≥ p/p^{(m−1)/m} = p^{1/m} = 3.9175`
> — 3.4× the threshold 1.1473.**

**Verified:** across all 6 cells, **zero** flat elements among the `p−1` nonzero cosets — exactly as
predicted, since the flat ones are the monomials `p·e_j ∈ pℤ^m`, which are the excluded `j ≡ 0`
coset.

> **The extremal case of (DG) is closed unconditionally.** The AM–GM floor `‖x‖ ≥ p^{(m−1)/m}` is
> attained only by perfectly flat elements, and those are provably a factor `p^{1/m}` too long to
> violate (DG). **The floor is never tight where it would hurt.**

## 3. Why the port still does not close

A (DG) violator would have `‖x‖ ≤ 1.1473·p^{(m−1)/m}`, so its intensity mean is
`μ = ‖x‖² ≈ p²`. The dichotomy gives `σ² ≥ p²`. The **relative** variance is therefore only
`σ²/μ² ≥ p^{−2} = 2^{−504}`, and Cartwright–Field (`AM − GM ≥ σ²/2b`, `b ≤ m·μ`) yields

> `E ≳ p^{−2+4/m}/(2m) = 2^{−496}` — against the required `0.2748`. **~504 bits short.**

The reason is scale, not technique: at `‖x‖ ∼ p` the *typical* autocorrelation is already
`∼ ‖x‖²/√m ≫ p`, so "divisible by `p`" is a weak constraint on a quantity that is naturally far
larger than `p`. **The dichotomy bites only at exact flatness, which Thm 189 has already handled by
another route.**

## 4. Standing

**Proved [P]:** Thm 188 (`p | Ã(d)` for all `d`, all `x ∈ M`) and its dichotomy; Thm 189 (flat
elements of `M` are monomials with `‖x‖ ≥ p`, ratio `≥ p^{1/m}`), via Kronecker.

**Measured [M]:** `p | Ã(d)` at 8/8 cells with every coset tested; 0 flat elements among nonzero
cosets at 6/6 cells; the ~504-bit shortfall priced at the prize rung.

**Corrected:** the "⟺" in `ORCH_the_diophantine_generic.md` §3 and in `ACC.THETASTAR` is a "⟸";
the `E_min` column is `2 ln(ratio)`, an upper bound on the minimiser's energy. **No conclusion of
the escalation changes** — the ratio is what was measured, and it is the criterion.

**Route verdict:** the flatness port **partially succeeds** — it closes the extremal case
unconditionally, which is the case where the unconditional floor is tight and where an adversary
would most naturally look. It **fails** on near-flat elements, by a margin (504 bits) that is
structural rather than incidental, so no sharpening of Cartwright–Field will rescue it.

**What would:** a bound on `Ã(d)` for `x ∈ M` that scales with `‖x‖²` rather than with `p` — i.e.
an *anti-flatness* statement about geometric progressions mod `p` in the near-flat regime, not a
divisibility statement. That is a different and harder object, and it is where Θ\* now sits. The
`√m` scaling law of the escalation remains the honest support for (DG); this round adds one
unconditional endpoint to it and shows the cheap route to the rest is blocked.
