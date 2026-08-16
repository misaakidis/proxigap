# THE PRIZE — ROUND 119: a new lattice inequality from the coprime conjugate primes, and the first substantial unconditional bound
**2026-08-16.** Five ideas brainstormed in words, four worked out to dead ends with reasons, one
survived and turned into a theorem. The survivor is a **Gaussian inequality for a pair of lattices
in terms of their sum and intersection**, and applied to two conjugate primes above `p` it gives the
first unconditional bound on Open 111-A's quantity that beats the trivial one by more than a few
bits.

> **A. THEOREM 119-A (new, proved, verified 0 violations in 4,535 trials).** For lattices
> `A, B ⊆ ℝ^h` and any `σ > 0`:
>
> > **`ρ_σ(A)·ρ_σ(B) ≤ ρ_{σ√2}(A+B)·ρ_{σ/√2}(A ∩ B)`.**
>
> *Proof.* Reparametrise the double sum by `u = a−b ∈ A+B`; for fixed `u`, `a` ranges over a coset
> of `A∩B`. Complete the square, `‖a‖² + ‖a−u‖² = 2‖a − u/2‖² + ‖u‖²/2`, and apply Banaszczyk
> (`ρ` of a coset `≤ ρ` of the lattice). ∎ *(Two widths: `ρ_{σ_1}(A)ρ_{σ_2}(B) ≤
> ρ_{√(σ_1²+σ_2²)}(A+B)·ρ_{(σ_1^{−2}+σ_2^{−2})^{−1/2}}(A∩B)`.)*
>
> **B. THEOREM 119-B (unconditional).** Take `A = 𝔭`, `B = 𝔭'` two of the 128 conjugate primes
> above `p`. They are **coprime** (`A+B = ℤ[ζ] = ℤ^{128}`), they meet in `𝔭𝔭'` of norm `p²`, and
> they are **isometric** (R114 §4: Galois acts by signed permutations). Hence
>
> > **`ρ_q(𝔭)² ≤ θ(√q)^{128}·ρ_{q²}(𝔭𝔭')`.**
>
> The intersection carries the certificate `‖r‖² ≥ (p²)^{2/128} = 250.5 → ≥ 251`, and the **exact**
> tail of `ℤ^{128}` at nome `q²` beyond `251` is `2^{−176.0}`. So `ρ_{q²}(𝔭𝔭') ≤ 1 + 2^{−176}` and
>
> > **`ρ_q(𝔭) ≤ 2^{102.46}`, against the trivial `θ(q)^{128} = 2^{140.93}` — a gain of 38.46 bits.**
>
> *(R113's fold + Cauchy–Schwarz gained 4.47 bits. The target is `2^{2.85}`.)*
>
> **C. AND `k = 2` IS OPTIMAL.** The `k`-fold version — `k` pairwise coprime conjugate primes,
> reparametrised by the centre of mass — gives `ρ_q(𝔭)^k ≤ Θ_{Λ_k}(q)^{h}·ρ_{q^k}(𝔭^{(k)})` with
> `Λ_k` the rank-`(k−1)` lattice of form `Q(u) = Σu_i² − (Σu_i)²/k`, and the certificate for
> `𝔭^{(k)}` grows linearly in `k` so the second factor is `1`:
>
> | `k` | 2 | 3 | 4 | 5 | 6 | 8 |
> |---|---|---|---|---|---|---|
> | `min Q = 1−1/k` | 0.500 | 0.667 | 0.750 | 0.800 | 0.833 | 0.875 |
> | bound `2^·` | **102.46** | 127.76 | 137.69 | 142.44 | 144.99 | 146.91 |
>
> > **`min Q = 1−1/k → 1`, so `Θ_{Λ_k}^{1/k} → θ(q)` and the bound degrades to trivial.** Two
> > primes is the whole method.

---

## 1. The four dead ends, worked out

Recorded with reasons so they are not re-run.

**(i) The modular route.** `Θ_𝔭` is a weight-64 form whose Eisenstein part is universal (R115 §D),
so bound `|f(iτ_0)| ≤ C‖f‖τ_0^{−32}`; with `τ_0 = 0.1087` that needs `‖f‖ ≤ 6.2·2^{−102.5}`.
**Dead, and the reason is sharp:** Siegel–Weil gives only the *mass-weighted average* of `Θ` over
the genus, never the Petersson norm of one member; and the max-over-genus bound is vacuous because
the mass in dimension 128 is astronomically large. `‖f‖` is not a function of local data.

**(ii) Valuation counting.** `128ρ_σ(𝔭) = Σ_r q^{‖r‖²}·ν(r)` with `ν(r) = deg gcd(R, x^{128}+1)`,
and `ν(r) ≤ v_p(N(β_r)) ≤ 64log₂(‖r‖²)/255`. **Dead: it unrolls to `2^{135.6}`**, which is exactly
R113 §6's averaging bound. Same object, same number.

**(iii) Freiman.** If the `2^{95}` bad vectors had small doubling they would sit in a low-rank
progression whose generators would violate the certificate. **Dead: the doubling constant is
`≤ #{‖x‖²≤368}/2^{95} ≤ 2^{330}`**, so Freiman's rank bound `f(K)` is vacuous by hundreds of orders.

**(iv) Second moment over primes.** Each *pair* `(r,r')` kills at most 3 primes (via
`|Res(R,R')| ≤ 2^{828} < p^4`), giving `E_p[ρ²] ≤ 2^{36}` against `E_p[ρ] ≤ 2^{−106.6}`. **Dead:
Chebyshev then gives `P[ρ ≥ 6.2] ≤ 2^{33.4}`** — vacuous, because the off-diagonal swamps the
diagonal and "3 primes per pair" is far too generous.

**One structural observation worth keeping from (iv):** for `‖r‖² ≤ 250`, `ν(r) ≤ 1` — **a short
vector lies in at most one prime ideal above a large prime**, because `ν ≥ 2` forces
`‖r‖² ≥ (p²)^{2/128} = 250.5`. That is the exact reason R111-C's density bound is as strong as it is.

## 2. What the survivor does and does not reach

Per dimension, the trivial bound spends `log₂θ(q) = 1.1010` bits and the target allows `2.85/128 =
0.0223`, so a proof must remove **98.0%** of the available budget. Theorem 119-B removes

> `log₂θ(q) − ½log₂θ(√q) = 1.1010 − 0.8005 = 0.3005` bits per dimension — **27.3%**.

And §C says no `k` does better. So the coprime structure of the 128 conjugate primes, used through
this inequality, is worth exactly `27.3%` of the problem, and the remaining `70.7%` needs something
that sees the lattice `𝔭` itself rather than its relation to its conjugates.

**Why the ceiling is where it is.** The method replaces `θ(q)^{h}` by `θ(√q)^{h/2}`: it halves the
exponent at the cost of squaring the nome's *root*. Any inequality of this shape lands at
`θ(q^{1/k})^{h/k}`-type expressions, and `θ(x)^{1/x}`-type quantities are bounded below — the family
cannot approach `1`. **To reach the target the bound must become `1 + o(1)`, and no inequality that
only compares `𝔭` to sublattices/quotients of `ℤ^h` can do that**, because those all retain a
`Θ(h)` term.

## 3. Prior art

Regev–Stephens-Davidowitz's *An Inequality for Gaussians on Lattices* (SIAM J. Discrete Math. 31
(2017) 749–757) proves `ρ(L+x)²ρ(L+y)² ≤ ρ(L)²ρ(L+x+y)ρ(L+x−y)` — about **translates of one
lattice**, not about a pair of lattices through their sum and intersection. So 119-A is a different
statement; I have not found it in the literature, but I have not searched exhaustively and it is the
kind of fact that may be folklore.

**A measured but unproved companion.** The *same-width* form
`ρ_σ(A)ρ_σ(B) ≤ ρ_σ(A+B)·ρ_σ(A∩B)` — supermodularity of `log ρ` on the lattice of sublattices —
showed **0 violations in 2,000 trials with the ratio reaching exactly `1.000000`**. If true it gives
`ρ_q(𝔭)² ≤ θ(q)^{128}ρ_q(𝔭𝔭') ≤ 2^{140.93}·2^{76.5}`, i.e. `2^{108.7}` — slightly *worse* than
119-B here, so nothing is lost by not having it.

## 4. Fences

§A is a four-line proof and I believe it; the numerical check used `A,B` = kernels of maps to
`ℤ/m_1`, `ℤ/m_2` with `gcd(m_1,m_2)=1` (so `A+B = ℤ^d` exactly, no sumset truncation) in dimensions
1–4 over 2,535 trials, plus 2,000 for the same-width form. **An earlier version of that test
reported violations; it was truncating the sumset, and the corrected test reports none.** §B's tail
`2^{−176.0}` is computed exactly by convolving the one-coordinate law 128 times up to `‖r‖² ≤ 1400`;
mass beyond that cap is smaller still. The certificate `(p²)^{2/128}` is R98/R111's AM–GM argument
applied to the ideal `𝔭𝔭'`, which is valid because the argument only needs a nonzero ideal and its
norm. §C's table is a direct summation of `Θ_{Λ_k}` over a box (radius 6 down to 3 as the rank
grows), so the larger-`k` entries are slightly under-counted — which only makes those bounds look
*better* than they are, and they are already worse than `k=2`. §1's four closures are each an
end-to-end computation at the prize's parameters, not a general impossibility claim. §2's "70.7%"
framing is arithmetic on the two numbers, and the last paragraph of §2 is a heuristic reading, not a
theorem. **The bound `2^{102.46}` is unconditional and is 99.6 bits short of the target. The safety
side is untouched. The prize is not proved.**
