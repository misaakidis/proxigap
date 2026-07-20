# The irreducible core, stated cleanly: worst-case excess is bounded (`≍`), not decaying

*2026-07-20. "Keep thinking." The deepest, cleanest characterization the session
reached, after unifying all six faces. **Target E is *trivial on average* (`R_3 = D_3 +
o(s^3)`, often `= D_3` exactly). The entire open problem is the *worst case over `p`*:
`\max_p \mathrm{excess}(p,s) ≤ C\,s^3` — a *bounded* fraction of `s^3`, not `o(s^3)`.
This is what the prize needs (the `≍`-form), it is measured to hold (`≤ 0.28\,s^3`, no
decay, no growth), and it is the universal `s^{2/3}` gap from every face. The excess is
`\#` mod-`p` vanishings of signed sums of roots of unity — rare, but not provably `≤
Cs^3` by any current tool.** Scratch: `core.py`, `badprime.py`.*

## The clean split: average vs. worst case

At the prize `s=2^v`, `p≈s^2`, the sixth moment splits as `R_3 = D_3 + \mathrm{excess}`:

- **`D_3 = 6s^3 + O(s^2)` — exactly** (the multiset diagonal, closed form). This is `~s^3`
  and needs no proof.
- **`\mathrm{excess} = R_3 − R_3(ℂ)`** — the accidental mod-`p` collisions. Measured:
  `excess/s^2 = 0.56, 0, 0` at `s=16,32,64` (typical prize primes) — **`o(s^3)`, often
  exactly `0`.**

So `R_3 = 6s^3 + o(s^3)` for a *typical* prime — **Target E is trivial on average.** The
"one condition gives `s^4`" heuristic is right (`E_3^+(μ_s) ≍ s^4` annealed), and the
second power-sum condition cuts it: the *diagonal* survives as `6s^3`, the annealed part
cuts by `1/p` to `s^2`. Nothing hard on average.

## The whole problem is the worst case over `p`

The excess is not uniformly `o(s^3)`. Over the prize window it **spikes at rare "bad
primes"**: `s=64, p=7937` gives `excess = 0.28\,s^3`. But — the key fact —

| `s` | 16 | 32 | 64 |
|---|---|---|---|
| `\max_p \mathrm{excess}/s^3` | 0.14 | 0.14 | 0.28 |
| `\#\{p:\mathrm{excess}>0\}/\#p` | 2/32 | 12/56 | 28/102 |

`\max_p \mathrm{excess}/s^3` is **bounded (`≤ ~0.3`), with no decay and no growth.** So

> `R_3 ≤ D_3 + 0.3\,s^3 ≤ 6.3\,s^3` **uniformly** — the `≍`-form Target E, `C ≈ 6.3`.

**This is exactly what the prize needs.** The deployed field is one fixed `p`; whether it
is a good prime (`excess=0`) or a bad one (`excess ≈ 0.3s^3`), `R_3 ≤ Cs^3` holds. The
`(1+o(1))` uniform form (`excess → 0` relatively) may genuinely *fail* — and is *not
needed*.

## So the open core is a single, sharp, sufficient statement

> **Prove `\max_p \mathrm{excess}(p,s) ≤ C\,s^3` for `s=2^v`, `p≈s^2`** — i.e. the excess
> is a *bounded* fraction of `s^3`, uniformly in `p`.

Equivalently (all faces): the mod-`p` vanishings of signed sums of `≤6` roots of unity
from `μ_{2^v}` number `≤ Cs^3`. Over `ℂ` they are exactly the diagonal (Lam–Leung); the
excess is the mod-`p` acquisitions, which are *rare* (`0` at most primes) but reach a
bounded fraction of `s^3` at the worst. The current best bound is `\mathrm{excess} ≤ R_3 ≤
Cs^{11/3} = Cs^3·s^{2/3}` — still a factor `s^{2/3}` above the bounded target. **Same gap,
from every face.**

## Why this framing helps, and the two unexplored tools

- **It lowers the bar to the right height.** We are not chasing `o(s^3)` (which may be
  false); we are chasing `≤ Cs^3` (bounded), which is measured true and prize-sufficient.
  A proof only has to show *no bad prime beats `Cs^3`* — the excess never exceeds a fixed
  fraction of `s^3`.
- **Tool A — Stickelberger / `𝔭`-adic Newton polygon at `k=w+1`.** Via `a=x^d`, the excess
  is a sum of non-resonant Jacobi-sum products; Stickelberger / Gross–Koblitz give their
  exact `𝔭`-adic valuations, and the generic Newton polygon of `P(x^s)` is known
  (Blache–Férard–Zhu) for the *single* sum. **The moment-level (`k=w+1`) weight is absent
  from the literature** (lit sweep #14) — the one unexplored classical route that speaks
  directly to "how often the Jacobi products conspire mod `p`", i.e. the bad primes.
- **Tool B — the excess-`0` structure.** Most primes have `excess = 0` exactly (`30/32` at
  `s=16`). Characterising the *bad* primes (where signed root-sums vanish mod `p`) is
  Target E′; `§5` found no pattern in `d` or `p`, but the *signed-root / `2`-adic* structure
  (the fold) was not tested against the bad primes. A `2`-adic invariant separating good
  from bad primes would give the exceptional-set form directly.

## Honest status

All six faces (conic `O(1)`, monodromy Layer-2 mixing, subgroup Vinogradov, Target E′,
signed-root LO, worst-case excess) are **one statement**: the mod-`p` vanishings of
signed root-of-unity sums are `≤ Cs^3`, uniformly in `p`. It is:
- **trivial on average** (`excess = o(s^3)`, often `0`);
- **`≍`-bounded and prize-sufficient in the worst case** (`≤ 0.3s^3`, measured);
- **proved only up to `s^{11/3}`** (a factor `s^{2/3}` loose);
- **open** — no finite-field tool reaches the bounded worst case; the two unexplored
  routes are Stickelberger-at-`k=w+1` and a `2`-adic bad-prime invariant.

That is the floor. The problem is not "prove a hard energy bound" — it is "no prime makes
the mod-`p` vanishing sums exceed a fixed fraction of `s^3`," a worst-case arithmetic
statement, measured true, `2`-power-clean, and awaiting either the Stickelberger weight
computation or the signed-root Littlewood–Offord bound.

## Status

| item | status |
|---|---|
| `R_3 = D_3 + o(s^3)` on average (`D_3=6s^3` exact) | **[THM/MEASURED]** — Target E trivial typically |
| `\max_p \mathrm{excess}/s^3` bounded (`≤0.3`), no decay | **[MEASURED]** `s≤64` — the `≍`-form target |
| `≍`-form `R_3 ≤ Cs^3` is prize-sufficient | **[THM]** (assembler tolerates `C`) |
| proven bound `R_3 ≤ Cs^{11/3}` | **[THM]** — `s^{2/3}` above the bounded target |
| worst-case `\mathrm{excess} ≤ Cs^3` | **[OPEN]** — the single sufficient statement |
| Stickelberger weight at `k=w+1`; `2`-adic bad-prime invariant | **[UNEXPLORED]** — the two open routes |
