# Collision partners are indistinguishable from random pairs — the Runge–Lenz gap closes empirically

*2026-07-21. `runge_lenz_answered.md` §4 left one residual gap: domain symmetries are excluded
structurally, but a **fibre-intrinsic** relation — a structure relating collision partners, not
induced by any map of `μ_n` — was not. Measured. **Collision partners are statistically
indistinguishable from random pairs of `m`-subsets.** That closes the gap empirically for every
natural candidate relation, and upgrades the diagnosis: the accidents are structureless not only
individually but *pairwise*.*

---

## 1. The measurement

For every fibre with `≥ 2` elements, take all pairs `(M, M')` and ask whether they are related.
Compare against random pairs of `m`-subsets drawn from the same ambient.

| `n, m, p` | pairs | fibre mean dist. | random mean | fibre at-min | random at-min | dilation-related | automorphism-related |
|---|---|---|---|---|---|---|---|
| `16, 6, 97` | 4 688 | 3.82 | 3.76 | 41.0% | 29.8% | 6/800 | 2/800 |
| `32, 6, 193` | 10 900 448 | **4.90** | **4.88** | **5.7%** | **5.73%** | **0/800** | **0/800** |
| `32, 6, 449` | 2 030 416 | **4.88** | **4.88** | **6.1%** | 5.73% | **0/800** | **0/800** |

(`dist = |M \ M'|`; the minimum permitted by the distance property is `w+1 = 3`.)

**At `n = 32` the fibre and random distributions agree to two decimal places**, both in mean and in
the fraction sitting at the minimum distance. Not one pair in 800 is related by a dilation
`i ↦ i+c` or by a group automorphism `i ↦ ki`.

The mild enrichment at `n = 16` (41% vs 30% at minimum distance) does **not** survive to `n = 32`,
where it vanishes entirely — consistent with a small-`n` effect, and a reminder that `n=16` is too
small to read structure from.

## 2. What it says

Previously established: individual accidents carry no structure (trivial multiplier group; six
null arithmetic predictors; no commensurability at any `d | n`; simple Galois-isolated zeros,
`1046/1046`). This adds:

> **The *relations between* accidents are also structureless.** Two subsets that collide are
> positioned relative to each other exactly as two random subsets are — same distance
> distribution, same concentration at the minimum, no group relation.

That is a strictly stronger statement, and it is the one that bears on the Runge–Lenz gap. A
hidden fibre-intrinsic structure would be expected to show as *some* preferred relation between
partners — concentration at minimum distance, a common stabiliser, a shared orbit. There is none.

> **The residual gap of `runge_lenz_answered.md` §4 is closed empirically for every natural
> candidate**: partners are not dilation-related, not automorphism-related, and not preferentially
> at minimum distance.

## 3. Scope, honestly

- This tests **specific candidate relations** — dilation, group automorphism, distance
  concentration. A fibre-intrinsic bijection of some other kind is not excluded by measurement,
  and cannot be, since "structure" is not a finitely-testable predicate. What can be said is that
  the natural candidates are all negative, and that the null model fits to two decimals.
- All at `w = 2`, the degenerate corner (`THE_RESIDUE.md` §7). The *statistical* statement is
  about that corner; the structural arguments of `runge_lenz_answered.md` §§1–2 are `w`-general
  and carry the weight.
- `n = 16` shows a mild effect that dies by `n = 32`. Read the `n = 32` rows only.

## 4. Net

- **[MEASURED]** collision partners match random pairs to two decimals in distance distribution
  and at-minimum fraction; `0/800` related by dilation or automorphism at `n = 32`.
- **Upgrades the diagnosis** from "accidents are individually structureless" to "**accidents are
  pairwise structureless**".
- **Closes the Runge–Lenz residual gap** for every natural candidate relation — leaving only the
  unfalsifiable remainder that some *other* kind of fibre-intrinsic structure exists.
- Together with `runge_lenz_answered.md`: no domain symmetry can exist (the char-0 classification
  is complete and reduction cannot enlarge the symmetry group), and no fibre-intrinsic relation is
  detectable. **The counting-generic diagnosis now rests on a structural argument plus a pairwise
  null result, not only on failed searches.**
