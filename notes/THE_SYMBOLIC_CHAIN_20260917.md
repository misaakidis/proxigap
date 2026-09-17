# The symbolic chain: the middle record is one real cosine mean

*2026-09-17. Harness `experiments/ns1003fi_symbolic.py` (`PASS Y1 … Y7`, 30 s, stdlib). Every check
is an **identity**, not a census — no enumeration, no counting argument anywhere. **The chain
reformulates `(K1)` and derives the banked corner lemma in one line; it does not close `(K1)`.**

Setting throughout: `h = 2^k`, `H = 2h`, `ζ = ζ_H`, `𝔭 = 1−ζ`, `v(2) = h`; `T ⊂ ℤ/H` with
`|T| = n = 2J`; `V = T \bmod h` the fold; `σ = σ(T)`; `φ_t = 2πt/H`.

---

## Y1 — the complement duality `[P]`

$$E_T(X)\,E_{T^c}(X) \;=\; 1 - X^H .$$

So **`E_T` divides `1 − X^H`**, and the `e`-vector of `T` is the inverse series of its complement's:
`(−1)^n h_n(ζ^T) = e_n(T^c)` for `n < H` — the classical `e ↔ h` involution, realised by
complementation in `ℤ/H`. Verified as a polynomial identity on 10 sets at `h = 4, 8, 16`.

## Y2 — palindromy `[P]`

$$e_{n-j}(T) \;=\; ζ^{σ}\,\overline{e_j(T)} .$$

The record is **self-inversive** (all roots on the unit circle). Two consequences used below: the
vanishing set is symmetric under `j ↦ n−j`, and at the middle layer `e_J = ζ^σ\overline{e_J}`.

## Y3 — the middle record's square is a relative norm `[P]`

$$e_J(T)^2 \;=\; ζ^{σ}\,N\bigl(e_J(T)\bigr), \qquad N(x) = x\bar x \in 𝒪_{K^+},$$

and `N(e_J)` is **totally non-negative** (every real embedding `≥ 0`; verified). So the keystone
moves out of the CM field and into the **totally real** `K^+`:

> `(K1)` at the middle layer ⟺ a totally non-negative element of `𝒪_{K^+}` is nonzero.

## Y4 — and the record itself is one real cosine mean `[P]`

Write `1 + e^{i(θ+φ_t)} = 2\cos\!\big(\tfrac{θ+φ_t}{2}\big)e^{i(θ+φ_t)/2}`. The half-angle phases
contribute `e^{inθ/2} = e^{iJθ}`, which is **exactly** the factor that `e_J = \frac1{2π}\int E_T
e^{-iJθ}` strips off when `n = 2J`. What is left carries no `θ`:

$$\boxed{\;e_J(T) \;=\; 2^{2J}\;ζ_{2H}^{\,σ(T)}\;M(T),\qquad
M(T) \;=\; \frac{1}{2π}\int_0^{2π}\prod_{t\in T}\cos\!\Big(ψ + \frac{πt}{H}\Big)\,dψ\ \in\ ℝ.\;}$$

Verified: `e_J(T)/ζ_{2H}^{σ}` is real on every even-size set, and equals `2^{2J}M(T)` to a maximum
relative error of `1.4\times10^{-14}`.

> ### `(K1)` at the middle layer is: **one real number `M(T)` is nonzero.**
> And the hypothesis is equally simple: **fold-injectivity = no two cosine factors are in
> quadrature** (`t` and `t+h` give phases `πt/H` and `πt/H + π/2`).

Illustration in the harness: `T = [1,2,3,6]` at `h=4` contains the quadrature pair `\{2,6\}`, and
`M(T)` is exactly `0`.

## Y5 — the Frobenius identity is an alternating sum of norms `[P]`

$$\sum_{p=0}^{2J}(-1)^p\,N\bigl(e_p(T)\bigr) \;=\; (-1)^J\,ζ^{-σ}\,e_J(V).$$

Every term on the left is totally non-negative; the right-hand side is the **fold's** middle record.
Verified exactly on every fold-injective even-size case. This is `M.frobenius_identity` rewritten so
that positivity is visible.

## Y6 — the corner, derived in one line `[P]`

Palindromy gives `N(e_p) = N(e_{2J-p})`, so Y5's left side is
`(-1)^JN(e_J) + 2\sum_{p<J}(-1)^pN(e_p)`. If `e_J(T) = 0` the first term vanishes and

$$2\sum_{p<J}(-1)^p N\bigl(e_p(T)\bigr) \;=\; (-1)^J ζ^{-σ}e_J(V) \;\;\Longrightarrow\;\; 2 \mid e_J(V).$$

> **That is the banked corner lemma** (`ns1003ey`: `e_j(U)=0 ⟹ A_j^V ≡ 0` in `𝔽_2[x]/(x^h−1)`),
> **derived rather than measured** — two lines of symmetry, no enumeration.

## Y7 — the coset collapse, and why it has no input at a two-power conductor `[P]`

$$\prod_{r<m} 2\cos\!\Big(ψ + \frac{rπ}{m}\Big) \;=\; 2\cos\!\Big(mψ + \frac{(m-1)π}{2}\Big)$$

— a **single sinusoid**, hence **mean zero** (verified `m = 1…8`). A coset `t_0 + (H/m)ℤ` has phases
in arithmetic progression of step `π/m`, so its cosine product collapses and `M(T) = 0`: the record
dies. When does such a family contain the antipodal partner `t_0 + H/2`? Exactly when `r = m/2` is an
integer — i.e. **iff `m` is even** (verified at `H = 6,8,10,12,16,24,32`).

> **At `H = 2^k` every `m \mid H` is a power of two, hence even: every collapsing family contains the
> quadrature pair that fold-injectivity forbids.**
> **At `H = p\cdot2^a` with `p` odd, `m = p` is odd and there is no such pair** — which is
> `ns1003fg` A1's fabrication, in one symbolic line.

This is the trigonometric face of Lam–Leung at `p = 2`, and of `ns1003fe` C2's subgroup chain.

---

## What the chain does and does not do

**Does.** It replaces the combinatorial statement of `(K1)` at the middle layer by a single real
number; it puts the keystone in a totally real field where "zero" means "all real embeddings vanish";
it makes the corner lemma a two-line consequence of palindromy; and it gives the two-power
hypothesis a one-line trigonometric reading.

**Does not.** `Y5`'s alternating sum is **not sign-definite**. If it were — if some weighting made
all terms enter with one sign — `N(e_J) > 0` would follow from `N(e_0) = 1` and the identity would
close `(K1)` outright. It is not, and the alternation is forced: `Y2` pairs `p` with `2J−p`, and the
sign `(-1)^p` is intrinsic to `E_T(X)E_T(-X)`.

**Where a proof would have to bite.** One of:

1. a **positive** kernel isolating `N(e_J)` — i.e. a measure `dμ(ψ) ≥ 0` with
   `\int \prod_t\cos(ψ+πt/H)\,dμ` provably nonzero under the quadrature-free hypothesis; or
2. a classification of the **zero-mean** products of cosines with phases in `\tfrac{π}{H}ℤ` —
   `Y7` shows the equally spaced families are zero-mean, and `(K1)` is the assertion that at a
   two-power conductor they are the *only* ones reachable without a quadrature pair.

Item 2 is Lam–Leung's converse at `p = 2` and is exactly the open keystone; item 1 is new phrasing
and has no candidate kernel yet.

**Fence.** Y1–Y3, Y5–Y7 exact; Y4 exact in the derivation and verified numerically at the stated
tolerance. Cases are illustrative, not exhaustive — nothing here is a census and nothing here needs
one. **`(K1)`, `(KS)` and the prize are not proved.**
