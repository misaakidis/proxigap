# PRIZE ROUND 489 — the fully parametric mechanism: the squaring cascade, the proved floors `μ(1−μ)` and `G(μ)`, the census landscape, and the answer-point law `a*/n = γ_base/A`

**2026-08-25. Analytical/symbolic, all parameters symbolic:** `n = 2^ν`, `ρ = 2^{−τ}`,
`μ = m/n = 1−ρ−a/n`, rung `a`, level `b`, allowance `A = \log_2(ε^*|𝔽|)`. This round derives the
mechanism underneath the calibrations: what the tree statistics *is*, which exponents are **proved**
(via R487's engine), how the census landscape assembles from them, and the law the answer point
obeys. One resolution of an apparent contradiction is included (§3) — it is where the strata earn
their keep.

---

## 1. The tree statistics is a squaring cascade `[P for the exponents]`

A cell at readout depth `τ` is full iff all `2^τ` leaves are present, so the level density obeys

> ### `μ_{b+1} = μ_b^{2^τ}` — **the fold's population dynamics is the squaring map** (at `τ = 1`: `μ ↦ μ²`).

Consequences, each with its intuition:

- **Typical trees die in `\log\log` depth** (`μ = 0.49`, `n = 256`: level 3). The tower looks
  `ν` deep; statistically it is `\log_2\log_2` deep — which is *why* two or three levels of exact
  strata work (crystal, `t = 1`, width 2) kept capturing most of the phenomenon.
- **The strata are the cascade's large deviations.** The crystal (all-full) is the deviation
  `μ_b ≡` high; the pair-free horizon is `μ` collapsing at once; the carry grading is the cascade's
  natural filtration. Large-deviation cost = the stratum's family deficit — the same bookkeeping
  the chain measured stratum by stratum.
- Lone-cell density at level `b`: `u_b/n = 2^{−b}μ_b(1−μ_b)` (hypergeometric exponent exact).

## 2. The proved parametric floors `[P on β = 1 readouts, modulo the D-count]`

R487's engine, summed over the cascade, gives two **explicit exponents**:

> ### `Q(μ) ≤ 2^{−n·μ(1−μ)(1−o(1))}` (anticoncentration: the level-0 lone count is `nμ(1−μ)`),
> ### `\text{image} ≥ 2^{n·G(μ)(1−o(1))}`, `G(μ) := Σ_{b≥0} 2^{−b}\,μ^{2^b}\!\big(1−μ^{2^b}\big)` — **every level's sign bits write, jointly** (the stacked engine).

Values at the menu (`μ = 0.492, 0.744, 0.871, 0.935`):

| | `ρ=1/2` | `ρ=1/4` | `ρ=1/8` | `ρ=1/16` |
|---|---|---|---|---|
| cut floor `μ(1−μ)` | 0.250 | 0.190 | 0.112 | 0.061 |
| digit floor `G(μ)` | 0.356 | 0.378 | 0.299 | 0.209 |
| family `H(μ)` | 1.000 | 0.821 | 0.555 | 0.347 |
| capacity `μ` | 0.492 | 0.744 | 0.871 | 0.935 |

Checks: the cut floor `0.25` sits under the measured cut `0.29` at `ρ = 1/2` ✓ (the profile
randomness adds the difference); the digit floor `0.356` sits under the measured image `0.48` ✓ —
the gap `μ − G(μ)` is exactly the **profile contribution** (which cells, not which siblings): the
one quantitative object the engine does not yet write.

## 3. The census landscape — and why cuts do not multiply forever `[P-shape]`

Naively, `a−1` conditions cut the family to `2^{n(H(μ) − (a−1)χ)}` (`χ` = the cut exponent), which
would *empty* the family at `a ≈ H/χ + 1 ≈ 4` — contradicting the proved copies (`|ℱ(a)| ≥`
crystal-type strata at every `a`). Resolution: **on the minimal-carry strata the conditions are
automatic** (B85) — the cuts multiply only on the generic strata, and the copies pay nothing. So:

> ### `\text{census}(a, n) ≈ \max\Big[\ \min\big(2^{γ_{\mathrm{cap}}n},\ 2^{n(H(μ)−(a−1)χ)}\big)\ ,\ \text{census}\big(\lceil a/2\rceil,\ n/2\big)\ \Big]`

— three regimes: **capacity-governed** (small `a`, high rate), **family-governed** (low rate, per
B90's dichotomy), and — once the generic term dies around `a ≈ H/χ + 1` — **copy-governed**: the
census is its own telescope, halving its exponent per bracket. The strata are not bookkeeping;
they are what keeps the census alive past rung ~4, and the reason the answer point exists at all.

## 4. The answer-point law `[P-shape; matches the deployed table]`

For deployed `n` (`2^A ≪ 2^{Θ(n)}`), the threshold is met in the copy regime:
`\text{census}(a^*) ≈ 2^{γ_{\mathrm{base}}·n/2^{s^*}} ≤ 2^A` at `s^* = \lceil\log_2(γ_{\mathrm{base}}n/A)\rceil`, hence

> ### `a^*/n = \dfrac{γ_{\mathrm{base}}(ρ)}{A}\,(1+o(1))` — **the deficit below capacity is inversely proportional to the security parameter**, with constant `γ_{\mathrm{base}}(ρ)` = the census exponent at the ladder's base (`N_c = A/γ_{\mathrm{base}}`, the deployed table's row).

`δ^* = 1 − ρ − γ_{\mathrm{base}}(ρ)/A · (1+o(1))`: doubling the security bits halves the distance
to capacity. (`γ_{\mathrm{base}}` per rate: family-governed rates take `γ = H`-side values,
capacity-governed take the cap — B90; the `ρ = 1/2` ternary normalization stays flagged.)

## 5. The two-sided theorem as currently provable, and the last object

The attack at `a^* − 1` sits brackets above the safe level; the **proved** floor gives
`2^s·G(½)·N^*` bits `s` brackets up against the needed `A`:

| `γ_{\mathrm{base}}` | 1 bracket up | 2 brackets up |
|---|---|---|
| 1.0 | 91 < 127 | **182 > 127** ✓ |
| 0.794 | 115 < 127 | **230** ✓ |
| 0.5 | **182** ✓ | 365 ✓ |

> ### With only the proved floors: `δ^*` is pinned to within **one bracket** (a factor ≤ 2 in the deficit) at every rate — one bracket exactly when `2G > γ_{\mathrm{base}}` (true for `γ_{\mathrm{base}} < 0.71`, i.e. the family-governed rates), two otherwise.

**The last quantitative object** is therefore named: the **profile digits** — the exponent gap
`γ_{\mathrm{base}} − G(μ)` (measured `≈ 0.12` at `ρ = ½`): injectivity of the certificate on the
*which-cells* freedom, beyond the *which-sibling* freedom the engine already writes. Closing it
tightens one bracket to the exact rung; everything else (β = 0 door, D-count, K-S assembly) is as
listed in R487–R488.

## 6. Owed

1. **The profile digits**: extend the linearization one conditioning level up — the choice of lone
   *cells* perturbs at depth `v(x − x′) = 2^{v_2(Δ)}` (shallower than signs); the same engine with
   the shell filtration in place of the sign bits. This is the natural next round.
2. The exact `γ_{\mathrm{base}}(ρ)` per rate (binary vs ternary base object; the flagged `ρ = ½`
   row).
3. The `o(1)`'s: hypergeometric tails for the cascade (elementary), and the standing residues
   (β = 0, D).

## Fences

§1's cascade exponents and §2's floors are proved conditional on R487's marked residues (β = 1,
`D`-count) and standard tail bounds; the *values* are exact evaluations. §3's landscape is the
proved pieces assembled with one heuristic seam (where regimes hand over); §4–§5 inherit that
seam. The bracket table is arithmetic on the proved floor. **The prize is not proved**; with the
proved floors it is *bracketed* — the deficit is determined up to a factor ≤ 2 at every rate,
exactly at none.
