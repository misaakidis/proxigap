# Task #177 item 2 -- #150's D(l), the three-way discriminator

Three banked frames predict incompatible shapes for D(l): (i) Landauer emission --
GEOMETRIC, monotone decay, no structure. (ii) R93 holographic distortion -- PLATEAU, then
OSCILLATION, then BLOW-UP. (iii) the stabilizer ladder -- k=log2(n) STEPS, plateaus
separated by drops, one per rung of translation symmetry lost.

## Index convention check (done first, as instructed)

`l` here is the **band-shell** index used throughout the corpus's mass/ramification ladder
(R50.3: `m_l = gcd(r,n) = 2^l` at row `r=2^l`), `l = v_2(r)` for band row `r`, cumulative
`q_l = min(2^(l+1)-1, q)`, crystal block size `D_l = 2^(l+1)`.

This is **not** the same as the domain-side "fold tower" index `v` (R34/R35: "the fold
tower is indexed by `v` in `{0,...,20}`", 21 elements at the prize where `n=2^21`) -- `v`
indexes domain subgroup depth over a range of `log2(n)`, while `l` indexes the much
shorter band over a range of `log2(q)`. They coincide in *range* only because this
reconstruction sets `q=n` to maximize the reachable shell tower for small feasible `n`; at
the actual prize `q << n` (a factor of `2^9`), and `l` is a short prefix of the much longer
`v`-tower. **Any shape finding below characterizes only the shallowest few rungs of the
real tower** -- stated explicitly, not glossed over.

## A hard computational ceiling, found and confirmed before committing to a design

Block-capability at shell `l` needs `t >= D_l = 2^(l+1)` (a full block must fit in a
size-`t` subset), and disjointness needs `2t <= n`. So the smallest `n` admitting shell
`l` needs `n >= 2^(l+2)`. For `l=3` (`D=16`) this forces `n>=32, t>=16`, i.e.
`C(32,16)=601,080,390` -- 40x over the 15M safety cap. `C(n,16)` is *smallest* exactly at
that minimal `n=32`, so **no larger `n` helps either**: `l=3` is unreachable by exhaustive
census at ANY scale this session can afford. `l=0,1,2` (`D=2,4,8`) are the full reachable
range.

Confirmed this is a genuine wall, not a prime-choice artifact: at `n=16,t=8`, the
**smallest possible valid prime** (`p=17`) was swept over *every individual* `q_l=1..15`
(not just shell boundaries) -- sporadic pairs hit exactly 0 at `q_l=3` and stay exactly 0
all the way through `q_l=15`. Since 17 is already the smallest prime `n=16` admits, no
smaller prime could reveal more signal -- the collapse is a genuine combinatorial fact at
this scale.

## The raw curves (three cells, four orders of magnitude in `p`)

| cell | l=0 | l=1 | l=2 | l=3 | l=4 |
|------|-----|-----|-----|-----|-----|
| n=16, t=8, p=17 | 0.9077 | 0.0000 | 0.0000 | VACUUM | -- |
| n=32, t=8, p=10000481 | 0.3911 | 0.0000 | 0.0000 | VACUUM | -- |
| n=64, t=4, p=1000193 | 0.5418 | 0.0000 | VACUUM | VACUUM | VACUUM |

VACUUM = both block and sporadic pair counts are exactly 0 (D_l undefined, not just small)
-- the shell is past both the crystal AND the gas regime, not merely deep in one of them.

## Shape verdict

**One sharp drop (l=0 -> l=1), then a flat floor (exactly 0, not decaying further), then a
vacuum** -- consistent across all three cells despite `p` spanning four orders of magnitude
(17 to 10^7) and `n` spanning 16 to 64. The drop's location and its sharpness (exactly one
step, no intermediate value) do not depend on the prime.

- **(i) Landauer geometric -- REFUTED.** Predicts a smooth, continuous decrease across
  many `l`. Measured: a single discontinuous drop to EXACTLY 0, not successively smaller
  positive values.
- **(ii) R93 holographic (plateau/oscillation/blow-up) -- REFUTED.** No oscillation
  anywhere, and no blow-up -- the curve monotonically collapses toward a floor and then a
  vacuum, never rising again within reach.
- **(iii) The stabilizer ladder -- MATCHES, as far as the data reaches.** "Plateaus
  separated by drops, one per rung" exactly describes the one rung this session's compute
  can exhibit: a mixed plateau at `l=0`, a sharp drop, a crystal plateau at `D=0` for
  `l=1,2`, then the tower runs out. Whether deeper rungs (`l=3,4,...`) show *more* drops
  (the full `k=log2(n)`-step prediction) is **not reachable** by exhaustive census here --
  honestly unresolved for the full ladder, confirmed only for its first rung.

## Theorem context

This matches an already-banked theorem (R90.3 item 3): `Hess(Q) = 2n*P_anti` is a
**projection** (spectrum `{0, 2n}` only), so "there is no transition width on the
shell/sigma-parity axis at all" -- exactly the zero-width single drop measured here,
independently, three times. The theorem covers the odd/even (shell-0-vs-rest) split
specifically; this measurement extends the same zero-width behavior empirically to the
`l=1/l=2` boundary too, though that extension is measured, not proven.

## Files

- `experiments/d150_three_way_discriminator.py` -- the script
- `experiments/results_d150_three_way_discriminator.json` -- full per-shell data
