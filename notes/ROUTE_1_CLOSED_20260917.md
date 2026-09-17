# Route 1 closed: no positive kernel can isolate the middle record

*2026-09-17. Harness `experiments/ns1003fj_kernel.py` (`PASS P1 … P6`, 20 s, stdlib).
`ns1003fi` ended by naming two openings; **route 1 — a positive kernel certifying `M(T) ≠ 0` — is
now closed, with two independent obstructions.** What survives is a reshaping of the keystone, not a
proof. **`(K1)` and the prize are not proved.**

Recall `ns1003fi` Y4: with `n = 2J`, `M(T) = \frac1{2π}\int_0^{2π}P_T(ψ)\,dψ` and
`P_T(ψ) = \prod_{t\in T}\cos(ψ + πt/H)`, we have `e_J(T) = 2^{2J}ζ_{2H}^{σ}M(T)`, so `(K1)` at the
middle layer is `M(T) ≠ 0`.

---

## P1 — the frequency picture `[P]`

With `A = πσ(T)/H` and `z = e^{2iψ}`, the half-angle factoring gives
`2^nP_T(ψ) = e^{-iA}z^{-J}E_T(z)`, hence

$$\widehat{P_T}(2m) \;=\; 2^{-n}e^{-iA}\,e_{J+m}(T),\qquad |m|\le J,$$

**and every odd frequency of `P_T` vanishes.** Both verified.

## P2–P3 — positive isolating kernels exist, and they all compute the same number `[P]`

For a density `K`, `\frac1{2π}\int P_TK = \sum_ν \widehat{P_T}(ν)\overline{\widehat K(ν)}`, which sees
`K` **only** through `\widehat K(2m)`. "Isolating `e_J`" means `\widehat K(2m) = δ_{m0}`.

- Such kernels **can** be non-negative: `K(ψ) = 1+\cosψ ≥ 0` is one, as are `1+\cos3ψ` and
  `1+\tfrac12\cosψ+\tfrac12\cos5ψ` (P2).
- But **every** isolating kernel, positive or not, returns exactly `M(T)` — the flat-measure value
  (P3, agreement to `10^{-9}`).

> **So positivity of the kernel is free and empty.** The isolating condition already pins the answer;
> non-negativity is an extra property that constrains nothing about it. A positive kernel does not
> certify `M(T) ≠ 0` — it recomputes `M(T)`.

(The harness also carries a control: `(1+\cosψ)(1+\cos3ψ)/2` is non-negative but **not** isolating,
and it differs by `≈0.1` — it has stopped computing the object we wanted.)

## P4 — and pointwise positivity is unavailable, for a reason the hypothesis cannot fix `[P]`

The other way a kernel could work is `P_T\cdot K ≥ 0` pointwise, which forces the integral positive.
That fails, and sharply:

> `P_T` has exactly **`2n` simple zeros** per period, at `ψ ≡ π/2 − πt/H \pmod π`, distinct precisely
> because the `t` are distinct mod `H`. So `P_T` changes sign `2n` times.

Verified on 13 cases. **The decisive point is the next one:**

| `(h,n)` | pair-free | has an antipodal pair |
|---|---|---|
| `(4,4)` | 8 | 8 |
| `(8,6)` | 12 | 12 |
| `(8,4)` | 8 | 8 |

> **Fold-injectivity does not change the sign-change count at all.** An antipodal pair `\{t,t+h\}`
> contributes phases `α` and `α+π/2` — still two distinct simple zeros each.

So any argument that worked by sign would work verbatim for the sets the hypothesis excludes. That is
the acceptance test of `THE_REPRESENTATION_DICTIONARY` §3, failed: **a sign/positivity instrument is
hypothesis-blind here, so it cannot prove `(K1)`.**

**`[X]` A bug of mine, caught by an impossible number.** My first sign-change counter reported **7**
for `T = [0,3,5,8]`. A continuous periodic function must have an *even* number of sign changes, so 7
is impossible — the counter never closed the period across the wrap, and that set has a zero exactly
at `ψ = 0`. Fixed; the count is `8 = 2n`. Recorded because the parity of the count is the check that
caught it.

## P5 — what survives: algebraic positivity `[P]`

No unit of `ℤ/H` satisfies `2a ≡ 0`, so the `h` embeddings pair as `a ↔ −a` and

$$N_{K/ℚ}\bigl(e_J(T)\bigr) \;=\; \prod_{a \bmod \pm}\bigl|σ_a(e_J(T))\bigr|^2 \;\ge\; 0,$$

a **non-negative rational integer** (verified: the norm has no higher coefficients, and is `≥ 0` on
every case). Therefore

> ### `(K1)` at the middle layer `⟺` `N_{K/ℚ}(e_J(T)) \ge 1`.

The keystone is no longer "a number is nonzero" but "**a non-negative integer is at least one**".
Sample values at `h = 4, 8`: `4, 4, 16, 8, 8, …`, and `0` exactly on the sets that carry an antipodal
pair.

## P6 — its 2-adic shadow is the Lucas gate `[P]`

`v_2(N(e_J)) = v(e_J)` (verified), so `N` is **odd** exactly when `\binom nJ` is odd — the
first-order gate, recovered from the norm side.

---

## Where this leaves the two openings

- **Route 1 (positive kernel): closed.** Two obstructions, either alone sufficient — isolation makes
  positivity vacuous (P3), and the sign structure is blind to the hypothesis (P4).
- **Route 2 (classify zero-mean cosine products with phases in `\tfrac πH ℤ`): untouched.** That is
  Lam–Leung's converse at `p = 2`, i.e. the keystone itself.
- **New, and modest:** P5's reshaping. "Non-negative integer `≥ 1`" is a better target than "nonzero",
  because it is the shape a lower-bound machine attaches to — `notes/SCAN_period_unit_literature.md`
  already flags the Schur–Siegel–Smyth circle as *"intrinsically a lower-bound machine for totally
  positive integers"*. **But that machine bounds traces of totally positive integers from below given
  that they are nonzero**, which is the hypothesis we lack. Recorded as a shape, not a route.

**Fence.** P1–P6 verified at the stated tolerances and case lists; P4's tables are 13 cases, not a
census, and are used only to exhibit the count `2n` and its blindness. **`(K1)`, `(KS)` and the prize
are not proved.**
