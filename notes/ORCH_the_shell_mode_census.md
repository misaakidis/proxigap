# The shell mode census: a conductor grading, and why the live sector has no selection rules

*Handoff ticket 2, run to completion. The vibrational representation of the code crystal —
the permutation representation of the point group `P = (ℤ/u)^×` on the sites `ℤ/u`, whose
orbits are the dyadic shells (`ACC.WYCKOFF`) — decomposes with a clean law:
**`mult(χ) = t − f(χ) + 1`, where `2^f` is the conductor of `χ`**, exceptionless.
And after Thm 181's extinction of the even rows, **the surviving sector is exactly the
regular representation** — every irrep once, none absent. That last fact is the sharpest
statement of the crystallographic no-go the program has: it is not merely that space-group
methods predict only systematic absences, it is that **in the live sector there is no
forbidden channel at all**.*

Script `experiments/shell_mode_census.py`, output `notes/data_shell_mode_census.txt`,
verified at `t = 4, 5, 6, 8`.

---

## 1. Setup

Sites carry a **scalar** degree of freedom (the coefficient `v_j`), not a 3-vector, so the
mode-counting character is `χ_perm(b) = #{j : bj = j}` with no `χ_vec` factor. The rep is
`ℂ[ℤ/u]` under `j ↦ bj`. Its orbits are the level sets of `v₂(j)`, sizes `2^{t−1−s}` at
`v₂ = s`, plus the fixed site `j = 0` — `t+1` orbits, 9 at the prize, 409 cosmologically.

The stabilizer of a site with `v₂(j) = s` is

`H_s = {b ∈ (ℤ/2^t)^× : b ≡ 1 mod 2^{t−s}}`, of order `2^s`,

a **nested chain** `1 = H_0 ⊂ H_1 ⊂ ⋯ ⊂ H_{t−1} = P`.

## 2. Theorem 183 — the multiplicity law **[P + M]**

`P` is abelian, so `Ind_{H_s}^P 1 = ⊕_{χ : H_s ⊆ ker χ} χ` — **multiplicity-free per shell**.
And `χ` is trivial on `H_s` exactly when `χ` factors through `(ℤ/2^{t−s})^×`, i.e. when
`cond(χ) = 2^f` divides `2^{t−s}`, i.e. `s ≤ t − f`. Summing the shells `s = 0,…,t−1` and
adding the orbit `{0}` (which carries the trivial character only):

> **`mult(χ) = t − f(χ) + 1`** for every `χ`, where `2^{f}` is the conductor.

The fixed site at the origin is exactly what makes this exceptionless: without it the
trivial character would have multiplicity `t`, one short of the pattern, and the law would
need a special case. **The origin supplies the missing copy.**

Measured at the prize rung `t = 8`:

| `f` | 0 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| #characters | 1 | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
| multiplicity | **9** | 7 | 6 | 5 | 4 | 3 | 2 | 1 |

Law holds at `t = 4, 5, 6, 8`, every character, no exceptions. Consistency: multiplicities
sum to `u` (16/32/64/256 ✓), and `mult(1) = t+1 = ` the orbit count (Burnside ✓).

**A second extinction, in the multiplicity spectrum.** There are no Dirichlet characters of
conductor `2`, so `f = 1` never occurs and **multiplicity `t` is absent**: at the prize the
spectrum is `9,7,6,5,4,3,2,1` — `8` is missing. A gap in the mode census forced by the same
2-adic fact (`(ℤ/2)^×` is trivial) that gives the tower its shape.

## 3. Self-duality: the site census *is* the row census **[M]**

The point group acts on reciprocal space (rows `r`) by `r ↦ b^{−1}r`, and inversion is an
automorphism of `P`, so the two permutation characters agree. **Verified identical at all
four `t`.** Real-space Wyckoff shells and Brillouin-zone dyadic shells carry the *same*
mode content — which is why "Wyckoff = dyadic shells" kept showing up on both sides of the
Fourier transform in earlier rounds. One fact, seen twice.

## 4. Theorem 184 — after extinction, the live sector is the regular representation **[P + M]**

Thm 181: every **even** row is systematically absent (the glide `S^m = −1`). The even rows
are exactly the shells `s ≥ 1`; the live rows are the **odd** ones — the single general-position
orbit `v₂ = 0`, of size `2^{t−1} = |P|`, whose stabilizer is **trivial**. Therefore

> **live sector `= Ind_1^P 1 = ℂ[P] =` the regular representation: every character of the
> point group appears exactly once.**

Measured: multiplicities all `1`, dimension `2^{t−1}` (8/16/32/**128**), at every `t`.

**This is the mechanism behind `ACC.CRYST.NOGO`, one level down.** A selection rule is the
statement that some channel is *missing* from a representation, so a transition into it is
forbidden. In the live sector nothing is missing — the regular representation contains every
irrep, with multiplicity one:

> **No symmetry-based selection rule can forbid anything in the live sector.** The
> conductor grading of §2, with all its structure, lives entirely in the **extinct** shells.

So the crystallographic frame is not merely weak here; it is exhausted by construction. All
of its predictive content (systematic absences) is spent on the even rows, and the object
the wall is about — an accidental vanishing at an allowed odd row — sits in a sector whose
symmetry content is maximally unconstrained. `ACC.CRYST.NOGO` said space-group methods
predict only systematic absences; this says **the live sector's mode content is the regular
representation**, which is the strongest possible form of "no constraint available."

## 5. Corollary — the invariant-weighting space is 9-dimensional at the prize **[P]**

`mult(1) = t+1` says: the space of **point-group-invariant functions on sites** has dimension
`t + 1`, spanned by the shell indicators. So

> Any `P`-invariant weighting of positions is a **shell weighting** — `9` free numbers at the
> prize, `409` cosmologically.

That is a hard, exact ceiling on the descriptive power of invariant *linear* position data,
and it is a quantitative companion to the pattern in `ACC.DESIGN` / `ACC.RHSCREEN`
(structural tools returning Theorem 73): the invariant linear observables on sites span a
9-dimensional space, and Theorem 73's shell/valuation data already occupies it.

*Scope: this bounds invariant functions on **sites**, not invariant functionals on the cube
of configurations. It says what an invariant position-weighting can be, not what an invariant
statistic of a configuration can be.*

## 6. Standing

**BIT-GAIN 0.0000** on the wall. As expected — §4 explains *why* this frame cannot produce
one, rather than failing to.

**Proved [P]:** Thm 183 (`mult(χ) = t − f(χ) + 1`, exceptionless, via `Ind_{H_s}^P 1` and
`cond(χ) | 2^{t−s}`, with the origin supplying the trivial character's extra copy);
Thm 184 (live sector `= Ind_1^P 1 =` regular rep, since the odd rows form the single
free orbit); the corollary `dim(invariants) = t+1`.

**Measured [M]:** the law verified character-by-character at `t = 4,5,6,8` with no exception;
multiplicity totals `16/32/64/256`; `mult(1) = t+1 =` orbit count; site census `=` row census
at all four `t`; live-sector multiplicities all `1`, dimension `2^{t−1}`.

**Named:** the `f = 1` gap — no conductor-2 characters, so multiplicity `t` is absent from
the spectrum (`8` missing at the prize).

**Not claimed:** any bound on `N` (§4 is precisely the statement that none is available
here); that the regular-representation fact is deep (it follows from the stabilizer being
trivial — its value is that it makes the no-go *mechanical* rather than heuristic); that §5
constrains invariant statistics of configurations, which it does not.

**Ticket status:** handoff §5 ticket 2 **closed**. Remaining cheap tickets: 3 (do the two
protection mechanisms bite) and 4 (the defect cocycle).
