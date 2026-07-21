# The global route, derived cleanly — and the pincer it completes

*2026-07-21. `subdomain_johnson.md` §4 concluded that a successful inequality must act **globally**,
not block-locally. The Fourier/character-sum route is global by construction. Deriving it exactly
(identity verified) shows the residue is a single **equidistribution** statement, and shows the
available tool fails by a factor that can be computed in closed form — and that **cannot** be
improved, because `p > n` is forced by the problem. Together with the block-local result this is a
pincer: local reasoning dies at small `γ`, global reasoning dies at every `γ`.*

---

## 1. The exact identity

For the syndrome map on `μ_n` with `w` constraints, writing `f_t(a) = Σ_{i≤w} t_i a^i`:

```
    Λ(z)  =  (1/p^w) · Σ_{t ∈ 𝔽_p^w}  e_p(−t·z) · ∏_{a ∈ μ_n} ( 1 + e_p(f_t(a)) )
```

**[VERIFIED exactly, 3/3]** at `n=8, w=2, p=17` (`z = (0,0), (1,1), (3,5)` → direct counts
`4, 2, 1`; Fourier values `4.000000, 2.000000, 1.000000`, imaginary parts `< 2×10⁻¹⁵`).

- **The `t = 0` term is the density main term:** `∏(1+1) / p^w = 2^n/p^w = A`.
- **Everything else is error**, controlled by `∏_a |1 + e_p(f_t(a))|`.

## 2. The residue as one equidistribution statement

Since `|1 + e_p(u)| = 2|cos(πu/p)|`,

```
    ∏_{a∈μ_n} |1 + e_p(f(a))|  =  exp( Σ_{a∈μ_n} log( 2|cos(π f(a)/p)| ) ) .
```

And the classical integral `∫₀¹ log|2cos(πu)| du = 0` gives the mechanism exactly:

> **If the values `f(a)`, `a ∈ μ_n`, equidistribute mod `p`, the exponent averages to zero and the
> product is subexponential.** Then every error term is small and `Λ_max = A + O(\text{poly})`.
>
> **So (R★) ⟺ equidistribution of `f(a)` on `μ_n`, for every nonzero `f` of degree `≤ w`.**

This is the global mechanism the block-local analysis said was required, and it is clean: one
analytic statement, no encodings, no case analysis.

## 3. Why it fails — and why the failure is structural, not technical

Equidistribution needs the character sum `Σ_{a∈μ_n} ψ(f(a))` to beat the trivial bound `n`. For a
multiplicative subgroup of index `(p−1)/n`, completing and applying Weil gives `≲ w√p`. So the
route requires

```
    w√p < n      ⟺     γ√p < 1      ⟺     γ < 1/√p .
```

**And `p > n` is forced** — the domain must embed, so `n | p−1`. Hence `√p > √n`, and

```
    required:  γ < 1/√p < 1/√n            available:  γ ≥ 1/log n   (our window)
```

> **`1/log n ≫ 1/√n`, so the requirement is violated by a factor of at least `√n / log n`, for
> every `γ` in the window and every admissible `p`.** At `n = 2^20`: at least `51×`, and at the
> deployed `p = 2^31` it is `≈ 2350×`.

This is not a weak-tool problem that a sharper Weil bound could fix. The obstruction is that
**the domain lives inside the field** (`p > n`), which forces `√p` above `√n`, while the window
only ever offers `γ ≥ 1/log n`. The exponential-sum route is vacuous at *every* point of the open
window, for *every* admissible prime.

## 4. The pincer

| route | mechanism | how it fails |
|---|---|---|
| **block-local** (determinism, sub-domain Johnson, seed strata) | saves `Θ(d₀) = Θ(γn)` bits | strength `∝ γ`, so it **vanishes at the low-`γ` endpoint** — which by monotonicity is the whole problem |
| **global** (Fourier / character sums) | needs equidistribution of degree-`≤w` polynomials on `μ_n` | needs `γ < 1/√p`, but `p > n` forces `1/√p < 1/√n ≪ 1/log n` — **vacuous everywhere in the window** |

> Local arguments die *at the hard end*; global arguments die *everywhere*. Any successful
> inequality must be neither — or must beat Weil on subgroup sums by a factor `√n/log n`, which
> would itself be a major theorem in analytic number theory.

## 5. What this rules in

Stated positively, a mechanism must have **both** properties:

1. **`γ`-independent leading strength** (else it dies at `γ ≍ 1/log n`), and
2. **it must not route through equidistribution of degree-`≤ w` polynomials on `μ_n`** (else it
   inherits the `√p` barrier).

Every technique in the corpus violates one or the other. That is a much tighter specification of
the target than "find a fifth source of inequality", and it is the most useful thing to hand
forward: **a candidate mechanism can be tested against these two criteria before any work is
invested in it.**

## 6. Net

- **[VERIFIED]** the exact Fourier identity, main term `= A`.
- **[DERIV]** (R★) ⟺ equidistribution of `f(a)` on `μ_n` for every nonzero `f` of degree `≤ w`;
  the mechanism is `∫ log|2cos| = 0`.
- **[DERIV]** the route needs `γ < 1/√p`, and `p > n` makes that impossible in the window — short
  by `≥ √n/log n` (`≈ 2350×` at deployed parameters). Structural, not technical.
- **The pincer:** local dies at the hard end, global dies everywhere. A proof must be neither, and
  the two criteria in §5 are the test.
