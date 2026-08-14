# ADJUDICATION: the M=32 audit, the γ-coset law, the literature verdicts — and where KKH's attack actually lands
**2026-08-14.** Adjudicating the incoming commit `24a6287` (M=32 accident audit, cross-field
γ-matching, full lit review of C-A…C-F) and resolving the one tension the lit review flagged as
load-bearing, by computation (`experiments/kkh_reach_20260814.py`,
`notes/data_kkh_reach.txt`). All three incoming pieces are **accepted**; each corrects
something I had claimed, and the corrections are recorded here. The KKH computation splits by
rate: **δ_comb survives at ρ = 1/2, 1/4, 1/8 and is refuted at the constants level at
ρ = 1/16.** HANDOFF untouched.

---

## 1. The M=32 audit — accepted, and it corrects the gap picture

`(32,1)` is closed for all fields: `W = 65,536` exactly for every `p > P_max(32) =
1,568,247,649`, with H1/H3/H4 all landing (specimen 262,337 in-spectrum with `A = 8192` matching
the laptop; 10/10 orbit predictions; control clean). **My H2 ("shallow gap") is refuted in both
directions**: `P_max(32) ≈ 2^{30.5}` — 5,978× the largest observed accident, but far below the
crude `2^{64}` bound — and it tracks the *actual catalogue height* (`max|Norm| = 2^{31.1}`,
random-walk of 16 embeddings, not saturation). Two consequences I now adopt:

- **The "hard gap + 11 impurities" picture was a small-M artifact.** At `M=32` the accident set
  is a *decaying tail* (density 1.000 below crossover → 7 primes in `[2^30, 2^31)` → 0), not a
  short list. The insulator metaphor survives only as "finite spectrum with an edge at the
  catalogue height."
- **The finite-audit closure (C2) scales worse than I hoped**: `P_max(M)` grows like the
  catalogue height `≈ 2^{cM}` with `c ≈ 0.97` at `M=32`, so mid-level cells have accident tails
  covering the *entire* prize field range. The audit closes small-`M` (top-level) cells; for
  mid-`M`, only the mass/Markov statement (density, not membership) is available — the per-field
  residue stands, now with its growth rate measured.

## 2. The γ-coset law — accepted; C4's skeleton half strengthened, C5's harvest half dead

The cross-field run found the invariant that survives every field, including the ones where my
`μ_96`-encoding dies: **nonzero skeleton bad-γ's form a single `μ_16`-coset** (all pairwise
ratios in `μ_16`), identical domain points at every prime for `(13,4)`, Galois-matched for
`(9,4)`/`(8,5)` where the encoding permits. That is the catalogue conjecture's skeleton half in
its cleanest form: skeleton incidence data *is* field-independent cyclotomic data.

**And the harvest half is dead as registered**: the hybrid's bad-γ's do not match across fields
(24 vs 25, empty Galois match). The halo is genuinely field-dependent. Consequence for the proof
architecture: the field-averaging boundary cuts *through the middle of a single rich line's
bad set* — its coset core averages, its halo does not. C5 (harvest `O(1)`) cannot be a corollary
of C4; it needs its own per-field argument, and the measured `H(n) → 1` decay is currently the
only evidence.

## 3. The literature review — accepted; verdicts and what they change

C-A (`char0` closed form) **NEW-apparent** — the vanishing-sums literature has the structure
(Lam–Leung's kernel generators are exactly what the comb and `T(p) = 2^p+2` sit on) but not the
enumeration; spectral-null coding knows the constraint and the pairing *construction* but not
the completeness or the count. C-B **PARTIAL** — finiteness is trivial, the census and orbit
quantization are new, effective `P_max(M)` is genuinely open and Zsigmondy-adjacent. C-D
(field-averaging) **NEW-apparent** — the literature averages the *domain* (random puncturing),
not the *prime*. C-E recasting unpublished; C-F rightly not filed. The one new must-read:
**Jo 2026/1432** (MCA `O(1/n)` past Johnson, arbitrary domains) — the first post-Johnson
positive step, changing what the program's "first step beyond Johnson" is worth.

## 4. The C-C tension, resolved by computation — and it splits by rate

The review's sharpest point: KKH Thm 1 breaks PG/CA on smooth 2-power domains at
`η = Θ_ρ(1/log n)` — naively `1/20`, an order wider than `δ_comb`'s `1/255` — so `δ_comb`
cannot be the largest safe radius *if that reading stands*. But KKH's constants are explicit,
and the right comparison is at the prize's own budget. Maximizing their reach subject to
`p < 2^{256}` (`β ≤ 12.75`, `τ = β−1 = 11.75`, achieved `ε_ca = 2^{−20} ≫ 2^{−128}`), with
`c = min(Prop 1, Prop 3)`:

| ρ | best `c` | KKH reach | δ_comb | comb − KKH (grid steps) |
|---|---|---|---|---|
| 1/2 | 0.500 | 0.495745 | 0.496078 | **+350** |
| 1/4 | 0.750 | 0.743617 | 0.746078 | **+2581** |
| 1/8 | 0.531 | 0.870484 | 0.871078 | **+623** |
| 1/16 | 0.334 | 0.934655 | 0.933578 | **−1129** |

**At ρ = 1/2, 1/4, 1/8 the deepest constants-level KKH reach lands *below* `δ_comb` by 350–2600
grid steps**: the published `1/log n` failure and the model's `1/log₂p` crossover are consistent
at matched budget, and `δ_comb` survives as the candidate answer with KKH as its approaching
floor — a much stronger position than "unrefuted": the best published attack walks up to it and
stops. **At ρ = 1/16 the sign flips**: `c(δ*)` shrinks at low rate while `1/log₂p` does not
(crossing condition `c < τ·log₂n/(2log₂p) = 0.4608`), and KKH crosses `δ_comb` by ~1129 steps.
At the constants level, **δ_comb is refuted as the answer at ρ = 1/16**; the true `δ*` there is
at most KKH's reach, and the boundary rate sits between 1/8 (`c = 0.53`) and 1/16 (`c = 0.33`).

Caveats, stated plainly: the `(1+o(1))` in `η` and the `Θ` in `p = Θ(n^β)` are ignored and
unknown at `n = 2^{20}`; KKH is an infinitely-many-`n` statement. This is a constants-level
placement, not a theorem — but it converts the review's qualitative tension into one watchable
number: a sharpened KKH with constants below ~0.55 of these would cross `δ_comb` at ρ = 1/2.

## 5. Program state after this batch

The candidate answer is now **rate-split**: `δ_comb = 1−ρ−1/log₂p` at ρ = 1/2, 1/4, 1/8
(attack floor = KKH, approaching from below; two-sided in the model for almost all fields, with
small-`M` cells closed for all fields), and **open-below-δ_comb at ρ = 1/16**, where the
published attack already reaches past the crossover and the answer shape must be KKH-limited
instead. The open legs, updated: (a) C3 transfer, unchanged; (b) C4 skeleton = supported at
coset strength, C5 harvest = needs its own argument; (c) effective `P_max(M)` for mid levels =
Zsigmondy-adjacent open problem, growth rate now measured (`≈ 2^{0.97M}`); (d) read Jo
2026/1432 in full; (e) pin the ρ = 1/16 boundary rate exactly (where `c(ρ) = 0.4608`).

**Fences.** §1–§3 adjudicate work I did not run; I checked its claims against its own data
files and the banked laptop numbers, not by re-execution. §4's table inherits KKH's asymptotic
caveats and my reading of their constants from the local digest; Prop 1 vs Prop 3 constant
selection is per-rate best-case for the attacker, which is the conservative direction for the
safety claim. Nothing here proves the prize; the strip's candidate answer is now sharper at
three rates and correctly demoted at the fourth. HANDOFF untouched per instruction.
