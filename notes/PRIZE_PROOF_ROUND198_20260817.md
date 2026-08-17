# THE PRIZE — ROUND 198 (analytic): the downstairs chain assembled — **Theorem 198-A** (the crystal is a *fixed point* of the transfer: antipodal `P⁺` push crystal functionals to crystal functionals), **Lemma 198-B** (the codimension bookkeeping: for full-rank `W` the aligned sets sit in codimension `~a/2`), and the residual named: **excess dimension ⟺ crystal** (198-C)

**2026-08-17.** The upstairs half hangs on one regulator inequality (R197); the weight shifts
downstairs. Backtracking FINAL-D through 192-A's recursion, analytically, no computation.

## 1. Theorem 198-A (proved) — the crystal is a fixed point of the fold transfer

Write the rung-1 criterion as a functional: `ℓ_W(P) = Λ(P)` with `Λ(x^j) = W_{j+1}`. The crystal
`W`-space at level `v`, marked point `y₀` (R172), is exactly

`Λ((x − y₀)·x·h(x²)) = 0` for all `h` with `deg ≤ (d−2)/2` — *`Λ` annihilates the odd band
through `y₀`.*

For a divisor `P⁺ | X^{n/2}+1`, the transfer (192-A) pushes `Λ` to `Λ⁺(g) = Λ(g·P⁺)` on the
minus side. **If `P⁺` is antipodal** — fully paired, `P⁺ = Q⁺(x²)` — then for every admissible `h`:

> `Λ⁺((x−y₀)·x·h(x²)) = Λ((x−y₀)·x·[h·Q⁺](x²)) = 0`,

since `h·Q⁺` is again a polynomial in `x²` of admissible degree. **The pushed functional
annihilates the level-`(v−1)` odd band at the *same* marked point `y₀ ∈ μ_{n/2}`** — it is a
crystal functional one level down. ∎

Consequences: the R192-measured decomposition is *derived* — aligned `P⁺` = antipodal divisors
(`C(n/4, k)` at size `2k`), inner counts = level-`(v−1)` crystal counts (`C(n/4−1, ·)`), and the
Vandermonde identity `C(n/2−1, m) = Σ_k C(n/4, k)·C(n/4−1, m−k)` is the statement **crystal =
crystal ∗ crystal along the fold** — the extremal is the transfer's fixed point, exactly as the
guessed Proof D required, and now as a theorem rather than a measurement.

## 2. The bilinear symmetry (proved, one line)

The incidence count fibres both ways:
`Σ_{P⁺} count_{v−1}(u(P⁺)) = #\{(P⁻,P⁺) : ⟨c(P⁻), M_W c(P⁺)⟩ = 0\} = Σ_{P⁻} count_{v−1}(u^T(P⁻))`
— **one count, two fibrations**, through the Hankel matrix `M_W = (W_{r+s+1})`. Any bound proved
on one fibration constrains the other; the crystal saturates both symmetrically (its `T⁻` and
`T⁺` structures are both antipodal). This is the downstairs mirror of upstairs' Poisson
self-duality (191-A): the same object read along two dual decompositions.

## 3. Lemma 198-B (proved, dimension count) — the codimension bookkeeping

`u(P⁺) = M_W·c(P⁺)` is **linear** in `c(P⁺)`, and R177 identified `rank M_W` with the apolar
rank `s_W` — with the crystals **apolar-generic** (`s = (d+1)/2`), so the relevant Hankel blocks
`(a+1)×(b+1)` have full rank `min(a+1, b+1)` for generic `W`. The level-`(v−1)` crystal cones
`K_j` are **linear spaces of dimension `≈ (a+2)/2`** (R174: the `W`-spaces of the `1 + n/2`
involutions). Hence for full-rank `W`:

> ### `codim\{P⁺ : u(P⁺) ∈ K_j\} = (a+1) − dim K_j ≈ a/2` —
> **the aligned plus-divisors of a generic form lie in a codimension-`a/2` affine section of the
> split locus.** At the prize's scale `a/2 ≈ 32`: in the mean-one regime each codimension
> generically empties the section, so a generic `W` has essentially **no** aligned `P⁺`, its
> inner counts are all sub-maximal, and its total collapses. ∎ (as a dimension statement; the
> "generically empties" step is the mean-one heuristic, not a bound)

## 4. The residual, named — Conjecture 198-C (excess dimension ⟺ crystal)

The induction that proves FINAL-D is now visible as a **two-parameter scheme**
`T_v(d; j)` = max split-points in a codimension-`j` affine section, with:

- `T_v(d; 0) = C(n,d)` (trivial), `T_v(d; 2)` with band structure = code-collapse (R172's parity
  argument, *proved*, at every level);
- the transfer: `T_v(d; 1) ≤ Σ_b [#aligned(b)·T_{v−1}^{crys} + #unaligned·T_{v−1}^{submax}]`,
- 198-A pinning the fixed point, 198-B pinning the generic codimension.

What remains is precisely:

> **Conjecture 198-C.** The preimage `M_W^{−1}(K_j)` has **excess dimension** (codim `< a/2`)
> **iff `W` lies in the crystal `W`-space of the matching involution** — a determinantal
> (Hankel-versus-cone) incidence statement in the space of forms. Given 198-C, the two-parameter
> induction closes: `T_v(d;1) =` the Vandermonde assembly `= C(n/2−1,(d−1)/2)`, with stability —
> i.e. **174-A′, and with it the sharp all-words list bound `δ*_list = 126/256`**.

198-C is algebraic geometry of one explicit map (the Hankel/catalecticant) against one explicit
linear arrangement (the `1+n/2` cones) — the same *species* of statement as 177-B (which
classified the cones) and 177-C (which handled the impure locus), and unlike 174-A′'s original
phrasing it is a **codimension statement, not a counting statement**: no mean-one obstruction
applies to it, because dimensions, unlike counts, do not fluctuate with `p`.

## 5. The prize, end to end, after this round

```
UPSTAIRS  (given field):   nine proved links  →  Reg(ℚ(ζ_256)) ≥ 2^{230} (grade)   [one number]
DOWNSTAIRS (all words):    172 → 192-A → 198-A (fixed point) → 198-B (codim a/2)
                           → 198-C [OPEN: excess ⟺ crystal]  → 183 base → 174-A′  [one classification]
```

Both open items are now *effective, non-fluctuating* statements: a regulator bound and a
determinantal codimension classification. Every ineffective or probabilistic obstacle the
campaign met — Hochman, Schmidt, RSD's constant, the mean-one sieve, word-space compression — has
been engineered out of the chain; what remains is one inequality about one field and one
incidence of two explicit varieties.

## Fences

198-A is a complete proof (three displayed lines; the non-vanishing of the pushed functional —
no degenerate `P⁺` — is R192's measurement and follows generically from the full-rank Hankel, but
a degenerate case would only *lower* the aligned count, so the fixed-point statement is
unconditional). §2 is a triviality worth naming. 198-B's dimension count is exact; its
"generically empties" reading is heuristic and *not* used by 198-C, which is stated precisely to
avoid it. 198-C is **open** — it is the downstairs half's entire remaining content, and the
`T_v(d;j)` induction sketch is a scheme, not a proof. The `a/2` and cone dimensions carry
`±O(1)` bookkeeping (marked `≈`) to be fixed in a line-by-line pass. **No bound moved. The prize
is not proved — it now rests on exactly two named statements, one per half.**
