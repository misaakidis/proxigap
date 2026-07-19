# The four closures: `R₃ = 6s³ + O(s^{18/5})` — the ladder theorem assembled

*2026-07-19. Closes `vs_ladder_adaptation.md`'s four open items. Each closure
is worked, not just cited; statuses honest (constant-level referee checks
remain; no conceptual gaps known). Notation: `N₀, N₂, N₃` = numerators of
`b(u), b₂(u), b₃(u)` on the disc-conic parametrization, `W(u) = u²+3` the
common denominator; all four have degree ≤ 2.*

Explicitly: `N₀ = b₀u² − 2y₀u + (2σ−3b₀)`, `y`-numerator
`M = −y₀u² + (2σ−6b₀)u + 3y₀`, `N₂ = (σW − N₀ + M)/2`,
`N₃ = (σW − N₀ − M)/2`.

## Closure (i) — six-place independence [THM]

**Claim.** If `N₀N₂N₃W` is squarefree with the four factors pairwise coprime
and `s > D + B` (amply satisfied: `D ∼ s^{3/5}`), the monomials
`m_{a,d}(u) = u^d N₀^{a₁s} N₂^{a₂s} N₃^{a₃s} W^{(3B−Σa_i)s}` (`a_i < B`,
`d < D`) are linearly independent over `𝔽_p`.

**Proof.** Suppose a nontrivial relation. Pick a root `r` of `N₀` (over
`𝔽̄_p`); by coprimality `N₂N₃W(r) ≠ 0`, and `r ≠ 0` after a good base-point
choice (see (iv)); so `v_r(m_{a,d}) = a₁s`. Group by `a₁`; the minimal-`a₁`
group must vanish after dividing by `N₀^{a₁^{\min}s}` and evaluating along
`r` — the VSS peeling verbatim, with the **locked** exponent at `N₀`'s two
roots harmless since one root suffices to separate `a₁`. Induct: peel `a₂`
at a root of `N₂`, `a₃` at a root of `N₃`; the residual relation is
`Σ_d C_d u^d ≡ 0` with `d < D` — Vandermonde. The separations need
consecutive valuation gaps ≥ `s − D > 0`. ∎ *(Numerically verified at the
quadratic-block level: full rank, three primes.)*

## Closure (ii) — free-variable optimization [THM-ledger]

Aux `Φ(u) = Σ C_{a,d}\,m_{a,d}(u)`, `deg Φ ≤ D + 6Bs`. The Hasse-derivative
reduction `[N₀N₂N₃W]^n D^{(n)} m_{a,d} = (\text{frequency part})·P_{n,a,d}`
holds with `\deg P_{n,a,d} ≤ D + cn`, `c ≤ 8` (each derivative costs the
degree of one numerator-derivative plus multiplier bookkeeping; verified
symbolically at the quadratic-block level with `c = 3` per block). On the
solution set the frequency part is `W^{3Bs} ≠ 0`, so imposing
`P_n ≡ 0` for `n < M` — at most `MD + cM²/2 + M` linear equations against
`DB³` unknowns — makes every solution a zero of `Φ` of order ≥ `M`.

Parameters (VSS pattern, no `x`-membership since `u` is free):
`τ = (s³)^{2/5} = s^{6/5}`, `B = ⌊τ/s⌋ = ⌊s^{1/5}⌋`, `D = ⌊B³/2⌋ ∼ s^{3/5}/2`,
`M = ⌊D/(2c)⌋`. Then `MD + cM²/2 < DB³` holds with room, and

  `|Ω| \le \frac{\deg Φ}{M} = \frac{D + 6Bs}{M} \le C_0\,s^{3/5}`,
  `C_0 ≤ 24c + O(1)` (`s ≥ 32` so `B ≥ 2`). ∎

## Closure (iii) — boundary bookkeeping [THM]

The slope parametrization through `P_0` covers every affine conic point
except: `P_0`'s own tangent slot, the `u = ∞` point, and the ≤ 2 excluded
`u` with `u²+3 = 0` (which correspond to the conic's points at infinity,
present iff `−3` is a square). Both `y`-signs (the `b₂ ↔ b₃` swap) arise as
distinct `u`'s. Hence

  `X(z) \le \#\{u ∈ 𝔽_p : b(u), b_2(u), b_3(u) ∈ μ_s\} + 4.` ∎

*(Matches the measurement: 388/400 exact, all misses at these ≤ 4 slots.)*

## Closure (iv) — degenerate-`z` classification [THM]

Completing the square: `\mathrm{disc}(b) = −3(b−σ/3)² + \tfrac43(σ²−3e_2)`.

- **Conic degenerate ⟺ `σ² = 3e_2` ⟺ `q = σ²/3`** — a one-parameter locus
  which is exactly the *triple-diagonal* family (`(b,b,b)` has `σ = 3b`,
  `q = 3b² = σ²/3`). On it, fall back to the resolvent bound
  `X ≤ 2N_{\mathrm{res}} ≤ Cs^{2/3}` (which needs no disc-conic), and the
  number of triples landing there is `\#\{b ∈ μ_s^3 : (Σb_i)² = 3Σb_i²\}
  ≤ s + O(s³/p)·C = O(s)` — total contribution
  `Σ_{\deg} X² ≤ Cs^{2/3}·O(s)·(\text{per-z max}) = O(s^{5/3})`. Negligible.
- **Base-point freedom**: the conditions used in (i) (`r ≠ 0`, `y_0 ≠ 0`,
  `2σ−3b_0 ≠ 0`, pairwise coprimality of `N₀N₂N₃W`) each exclude `O(1)` of
  the `∼ p/2` available base points `P_0` per `z`; a `z` where *every*
  choice fails satisfies polynomial identities putting it in a
  lower-dimensional locus — absorbed into the degenerate family with the
  resolvent fallback.
- `p = 3` and `s < 32` are excluded trivially (all real parameters are far
  above). ∎

## The theorem

> **Theorem (`s^{18/5}`).** For `p ≥ 7`, `s | p−1`, `s ≥ 32`:
> `R_3 = Σ_z X(z)^2 = 6s^3 + O(s²) + O(s^{5/3}) + C\,s^{3/5}·s^3
> = 6s^3 + O(s^{18/5})`.
>
> Ingredients: exact ordered-diagonal `6s³−9s²+4s`; the `(0,0)`-fiber
> `≤ 2s` (conic-route lines); the degenerate family (iv); and for every
> other `z`, `X(z) ≤ C_0 s^{3/5}` by (i)+(ii)+(iii) on the disc-conic.
> Fully elementary (Stepanov lineage); improves both Mansfield–Mudgal
> (`s^{4−1/9}`) and this repo's conic-route `s^{11/3}`.

**Status: [THM modulo referee-level constant checking].** The known
soft spots, none conceptual: the exact constant `c` in the derivative
reduction for the four-factor product; the peeling inequalities in (i)
written for all index patterns; the `O(s³/p)` count in (iv) made explicit.
A full write-up should follow VSS §3 line by line with these substitutions.

**The ladder's continuation.** A fourth *independent* rational membership in
one variable would give `s^{4/7}`; the limit of the ladder is `s^{1/2+ε}`
(`R_3 ∼ s^{7/2}`). Candidates for a fourth membership: none currently —
`Q(b) = b₂b₃` is dependent; products/ratios of the existing three generate
the known set. Going below `s^{7/2}` toward the true `s^3` needs the
pencil-averaging idea (sweep #17 verdict (b)) or the Layer-2 mixing input —
the ladder alone will not reach the seed.
