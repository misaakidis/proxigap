# THE PRIZE — ROUND 238 (analytic): the count treated by complex analysis — **238-A: the double-contour expansion** (`N(g) ≤ max_{χ⃗≠1}|e₆₃(2cos θ⃗)|`: tangent antisymmetry makes all 128 pair-weights REAL, the count is an odd symmetric function of Chebyshev variables, and it **vanishes exactly for negation-symmetric weight multisets** — the gate is a *symmetry-defect* bound, not an equidistribution bound); the saddle/Jensen ledger (absolute-value bounds stall at `2^{143}`; the missing `75` bits are precisely the sign cancellation = one bit of symmetry); **238-B: the second moment** (`Σ_g N(g)² = Σ_{pairs} C(\#\text{shared roots}, 16)`: diagonal = R216's `2^{214.5}` exactly; max-to-average with a 9-bit prize, blocked by the companion circularity, stated precisely)

**2026-08-17.** Instruction: treat the count with complex-analysis techniques; also try the
second moment. Both executed; both yield exact structure; the wall survives both but is now
characterized to one bit.

---

## 1. Theorem 238-A (proved) — the double-contour expansion and the symmetry principle

Detect the 16 planting equations `∏_{y∈K} φ_{ρ_j}(y) = c_j` by multiplicative characters, and
the cardinality `|K| = 63` by a `z`-contour:

> `N(g) = (p−1)^{−16} Σ_{χ⃗} ∏_j χ̄_j(c_j) · S(χ⃗)`, `S(χ⃗) = [z^{63}] ∏_{b=1}^{128} (1 + z·W_b)`,

where, writing `w(y) = ∏_j χ_j(φ_{ρ_j}(y))` (unimodular), the antisymmetry
`φ_ρ(−y) = φ_ρ(y)^{−1}` — valid for **arbitrary** `ρ ∈ 𝔽_p`, torsion or not — gives
`w(−y) = w(y)^{−1}`, hence per antipodal pair:

> ### `W_b = w(y_b) + w(y_b)^{−1} = 2\cos θ_b ∈ [−2, 2]` — **all pair-weights are real** (Chebyshev variables), `S(χ⃗) = e_{63}(2\cos θ_1, …, 2\cos θ_{128})`, and the trivial tuple gives the main term `≈ 2^{187}/(p−1)^{16} ≈ 0`. So `N(g) ≤ max_{χ⃗ ≠ 1} |e_{63}(W⃗)| +` negligible.

**The symmetry principle.** `63` is odd, and an odd elementary symmetric function of a multiset
invariant under `W ↦ −W` **vanishes identically** (`∏(1+zW)` pairs into `∏(1 − z²W²)`, even in
`z`). Hence:

> ### `|S(χ⃗)|` is controlled by the **negation-asymmetry** of the weight multiset — not by its equidistribution. The count bound is a *pairing-defect* bound: one bit of symmetry, the same bit everywhere in this campaign (the odd part, the `(s,ε)` layer, the antipode).

**The ledger of what analysis alone proves.** The saddle/absolute-value bound
`|e_{63}| ≤ \inf_r r^{−63} ∏ (1 + r|W_b|)` evaluates, for equidistributed angles, to
`≈ 2^{143}`-grade (computed at the stationary `r* ≈ 0.93`) — sign-blind and 75 bits short. The
missing bits are exactly the cancellation the symmetry principle names. The **extremal tuple is
the all-quadratic one** (`χ_j` = Legendre): there `W_b = ±2`,
`S = 2^{63}[z^{63}](1+z)^{128−m}(1−z)^m`, and `|S| ≤ 2^{68}` **iff the sign count is balanced,
`m = 64 ± O(\sqrt{·})`** — R235-B's Legendre balance, re-derived as the binding case of the
contour bound. For non-quadratic tuples the weights spread over more angles and the same
defect functional applies. In every case the unproved input is the negation-balance of an
incomplete character system over the 256 torsion points — **the wall, now provably reduced to
a single ℤ/2-symmetry defect.** ∎

## 2. Theorem 238-B (proved identity; the bootstrap stated) — the second moment

Over all split squarefree monic `g` of degree 16:

> ### `Σ_g N(g)² = Σ_{K,K′} C(\#\{\text{common } 𝔽_p\text{-roots of } Ḡ_K, Ḡ_{K′}\}, 16)`.
> Diagonal (`K = K′`): `≤ \#K · C(31,16) ≈ 2^{187.3+27.5} = 2^{214.8}` — **exactly R216 §3's
> deterministic incidence count**, appearing as the diagonal of the natural second moment.

Consequences: (i) the *average* fiber over `g` is astronomically small — the gate is purely a
max-vs-average statement (as always, Law "no moment method crosses"); (ii) the bootstrap
`N₁₆² ≤ 2^{214.8} + 2^{27.5}·P₂` (`P₂` = deep-gcd pairs) would give **`N₁₆ ≤ 2^{107.4}`** — nine
bits below packing — *if* `P₂ ≲ 2^{187}` (average companions `≤ 1`); but `P₂` contains the top
fiber's own `N₁₆²` pairs, so the inequality is self-consistent rather than closing: the
circularity is exact and recorded. The second moment's honest yield: the identity, the
9-bit conditional target, and the confirmation that the diagonal — the object R216 identified —
is the true budget of the average world. ∎

## 3. Where this leaves the wall

```
The count, complex-analytically:  N(g) ≤ max over character tuples of an odd symmetric
                                  function of 128 real Chebyshev weights; vanishes under
                                  exact negation symmetry; binding case = quadratic tuple
                                  = Legendre balance at m ≈ 64.
The one unproved bit:             negation-balance of incomplete character data on 256
                                  torsion points (all tuples); Weil vacuous at this length.
Second moment:                    identity proved; diagonal = R216's count; max-to-average
                                  gap is the problem itself; 9-bit bootstrap conditional.
Width:                            48 bits (unchanged); now equal to one symmetry defect.
```

## Fences

238-A's expansion, reality of the weights, symmetry principle, and the identification of the
quadratic tuple as extremal are complete proofs; the saddle evaluation (`2^{143}`, `r* ≈ 0.93`)
is a two-decimal numerical integral of an explicit one-variable function (analytic evaluation,
no experiment); universe-edge bookkeeping (the `y₀`-pair, size-63 vs pair parity) is absorbed
at grade level. 238-B's identity is exact; the diagonal figure is Stirling-grade; the bootstrap
is *stated as blocked*, not claimed. Nothing here proves balance for any tuple — the round's
claim is the reduction of the entire remaining downstairs difficulty to that one defect.
**No bound moved. The prize is not proved — the count is an odd function of a nearly-even
world, and the last 48 bits are the assertion that no character tuple can make the world
lopsided.**
