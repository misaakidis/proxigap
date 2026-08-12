# **CORRECTION (2026-08-12) — Thm 151's two headline figures are WITHDRAWN.** The audit in
# `notes/ORCH_the_vacuum_audit.md` (script `experiments/vacuum_audit.py`) finds: (i) `c ≈ 0.19`
# does not reproduce the fractions printed in this very note (it predicts `0.188` at `m=8` against
# the measured `0.0463`, and `0.0354` at `m=16` against `0.000285`), and no constant `c` can — the
# implied `c` grows (`0.3155/0.2740/0.3495/0.4644` at `m=2/4/8/16`), so the decay is faster than any
# fixed-`c` law; (ii) the `2^{160}` units, hence the `2^{-40}` prize fraction, is unsupported and is
# almost certainly the log-unit lattice COVOLUME `2^{161.2}` (`ACC.UNITWINDOW`) quoted as a COUNT.
# **Replacement statement: the prize vacuum fraction is vanishingly small and not reliably estimated;
# this note's own codimension mechanism gives order `3^{-m/2} = 2^{-101.4}`, 61 bits below `2^{-40}`.**
# The stratification, the codimension reading, Thms 150/152/153, and every MEASURED fraction here
# stand — the `m=16` value was independently reproduced by the audit. Nothing downstream consumed
# `2^{-40}`; the parenthetical at §"the vacuum cannot cause accidents" rests on norm `1`, not on the
# fraction.
#
# THE VACUUM CRYSTAL: "the units live in the cube" pursued to its consequence — the ternary cube is
# itself a norm-stratified crystal, the units are its massless vacuum, and this reframes the prize as
# a statement about one thin excited shell of an object the program can now see whole.
# **Theorem 150 (the norm stratification, [P+M]): the ternary cube `\{0,±1\}^m∖0`, mapped by the
# tower norm `\mathcal N: v ↦ \mathrm{Norm}(V(ζ))`, stratifies into VACUUM (`|\mathcal N| = 1`, the
# units) and MATTER (`|\mathcal N| > 1`), and matter subdivides by factorization type. Exhaustive at
# `m=8`: vacuum `4.63\%`, PRIME-norm `35.1\%`, prime-power `20.2\%`, composite `40.0\%` — a genuine
# spectrum, not a scatter. The vacuum is a rank-`(m/2{-}1)` lattice sitting inside the cube (its
# generators are the window units of Thm 148), but it is STRICTLY LARGER than the window family:
# `208/304` of the `m=8` units are window-orbit, `96` (`32\%`) are NON-window units — the cube's
# vacuum is richer than its cyclotomic skeleton.** **Theorem 151 (vacuum density collapse, [P+M]): the
# vacuum fraction falls `4.63\% (m{=}8) → 0.030\% (m{=}16)` — a `≈3^{-cm}` decay (`c ≈ 0.19`), because
# the unit lattice has rank `m/2` while the cube has "dimension" `m`: the vacuum is codimension `m/2`,
# exponentially thin, and at the prize (`m=128`) it is a `∼2^{-40}`-fraction of the box. The vacuum is
# real but vanishing; the cube is almost entirely MATTER at the prize scale.** **Theorem 152 (the cube
# is a fundamental domain, not a ring, [P from M149]): the cube is NOT multiplicatively closed even on
# its own vacuum (`0/2016` unit products ternary) — so there is no group acting within the cube to
# exploit, in either direction. The accident count has no algebraic shortcut BECAUSE the cube is a
# transversal, not a subring: exactly why the wall is delicate rather than trivially true or false.**
# **Theorem 153 (the vacuum is tower-compatible, [P]): windows lift to windows — `η_a(x^2) =
# 1+x^2+⋯+x^{2(a-1)}` is the level-`(k{+}1)` window on even positions — so the vacuum propagates up
# the tower by the SAME creation operator (lift) as matter (Thm 127). The infinite crystal carries a
# ladder-compatible vacuum sector: a rank-`(m/2)` massless lattice at every level, doubling with the
# matter it lives among.**
#
# **WHAT IT MEANS. For the prize: the accident is a MATTER EXCITATION in one specific shell — norm
# divisible by the interrogating prime `p`, to first order (`v_p = 1`), with the odd part a single
# `252`-bit prime. The wall says that shell is nearly empty at the critical rung. The vacuum-crystal
# picture makes the eight-bit ledger physical: `43\%` of the cube carries a supercooled prime
# (Thm 132, the "matter that could resonate"), the vacuum is a `2^{-40}` sliver that cannot (norm
# `1`, no prime to alias), and the accident is the rare event that a matter vector's single large
# prime IS the screen's prime. For the infinite crystal: the cube is not a passive alphabet but a
# SECOND crystal — the `ℓ=3` atom's own norm-stratified body — interrogating the `ℓ=2` tower, with
# its own vacuum/matter split, its own ladder, and its own exponentially-thin ground sector. The
# prize is the collision of two crystals' ground structures: the `2`-tower's screens against the
# `3`-cube's matter shells.**
#
# **BIT-GAIN 0.0000. A structural picture: the cube seen whole as a norm-stratified crystal, the
# vacuum located and measured (thin, non-closed, tower-compatible), and the prize reread as a
# two-crystal collision.**

*Round output. **[P]** proved, **[M]** measured (`experiments/vacuum_spectrum.py`: exhaustive
`m=8` norm-type census + window/non-window split; `experiments/vacuum_density.py`: `m=16` vacuum
fraction by sampling). Continues the "units live in the cube" branch of `ORCH_the_ternary_units.md`.
No subagents used.*

---

## 1. Theorem 150 — the norm stratification **[P + M]**

The map `\mathcal N: v ↦ |\mathrm{Norm}_{ℚ(ζ_{2m})/ℚ}(V_v(ζ))| ∈ ℤ_{≥1}` (Thm 107: positive, `≤
w^{m/2}`) stratifies the cube. Exhaustive at `m=8` (`u=16`, all `6560` nonzero vectors):

| stratum | `|\mathcal N|` | count | fraction | physical reading |
|---|---|---|---|---|
| **vacuum** | `1` | 304 | `4.63\%` | units — massless, no prime charge |
| **prime** | one prime | 2304 | `35.12\%` | pure single-mode matter |
| prime-power | `q^e` | 1328 | `20.24\%` | ramified matter |
| composite | `≥2` primes | 2624 | `40.00\%` | multi-mode matter |

A real spectrum. The vacuum is a rank-`(m/2-1) = 3` lattice (units of the real subfield, modulo
torsion) embedded in the cube, generated by the window units `η_a` (Thm 148) — **but strictly
larger than the windows**: of the `304` units, `208` lie in a window orbit (`⟨S⟩⋊\mathrm{Gal}`),
and `96` (`32\%`) are **non-window units** — products/combinations that happen to land back in the
cube. The cube's vacuum exceeds its obvious cyclotomic skeleton, which is itself the first hint that
the cube-unit set has structure the program has not enumerated.

## 2. Theorem 151 — vacuum density collapse **[P + M]**

Vacuum fraction: `4.63\%` (`m=8`, exact) → `0.0303\%` (`m=16`, `3·10^5` samples). Fitting
`3^{-cm}`: `c ≈ 0.19`. The mechanism is dimensional: the unit lattice has rank `m/2`, the cube has
"log-dimension" `m` (`|cube| = 3^m`), so the vacuum is **codimension `m/2`** — its share decays like
`3^{-(1-r)m}` for some `r < 1`.

> At the prize (`m = 128`): the vacuum is a `∼2^{-40}`-fraction of the box — `2^{160}` units against
> `2^{203}` cube vectors. **Real, infinite in absolute count, but a vanishing sliver of the whole.
> The cube at the prize scale is almost entirely matter.** (Consistent with the mass-gap picture:
> massless states are exponentially rare in a large box, exactly as a `d`-dimensional lattice's
> unit-norm shell is a vanishing fraction of a growing region.)

## 3. Theorem 152 — the cube is a fundamental domain, not a ring **[P, from M149]**

M149 (`0/2016` unit products ternary) proves the cube is not closed under multiplication even on its
vacuum. Structurally:

> **the cube is a transversal / fundamental-domain-like slice of `ℤ[ζ]`, not a subring.** There is
> no group acting *within* the cube — the vacuum is a group in `ℤ[ζ]^×` but its action leaves the
> cube immediately (convolution spread). **This is the deep reason the accident count resists
> algebra:** a subring would give the wall to us or against us by structure theory; a transversal
> gives neither, and the count is a genuine counting problem with no shortcut. The wall is delicate
> *because* the cube is geometrically, not algebraically, defined — the `ℓ^∞` box that no field
> invariant sees (the program's oldest refrain, now with its mechanism: non-closure).

## 4. Theorem 153 — the vacuum is tower-compatible **[P]**

`η_a(x^2) = 1 + x^2 + ⋯ + x^{2(a-1)}` is the length-`a` window on even positions of the level-`(k+1)`
ring — a unit there (lift preserves norm `1`). So **the lift creation operator carries the vacuum up
the tower exactly as it carries matter** (Thm 127's `N^{(k)} = 2N^{(k-1)} + \mathrm{prim}` has a
vacuum analogue). The infinite crystal has a **ladder-compatible massless sector**: rank `m/2` at
level `k`, doubling to `m` at level `k+1`, interleaved with the matter it lives among. The vacuum is
not a low-level accident; it is a permanent, growing feature of every rung.

## 5. What it means

**For the prize.** The accident is a **matter excitation in one shell**: `|\mathcal N| = 2^t·p` with
`p` the screen's own prime, `v_p = 1` (first order), odd part a single `252`-bit prime. The wall is
the near-emptiness of that shell. The stratification makes the eight-bit ledger physical:

- the **vacuum** (`2^{-40}` of the box) cannot cause accidents — norm `1`, no prime to alias;
- the **carrier matter** (`43\%`, Thm 132) has a supercooled prime and *could* resonate;
- the **accident** is the rare coincidence that a carrier's single large prime is *this screen's*.

The wall = "the resonant shell of the `3`-cube, against a given `2`-tower screen, holds `≤ 1023`
vectors." Anti-condensation (Thm 132) is the statement that matter does not pile into one shell.

**For the infinite crystal.** The cube is not the tower's passive alphabet — it is a **second
crystal**: the `ℓ=3` atom's own norm-stratified body, with vacuum, matter, ladder, and thin ground
sector, exactly mirroring the `ℓ=2` tower's structure one atom over. **The prize is a two-crystal
collision** — the `2`-tower's screens (§`ORCH_the_three_critical_lines`: each a critical-line-saturated
render) meeting the `3`-cube's matter shells. Every constant the program has met (`α, β`, the
`\log_2 3` clock, the deficits) is a *coupling* constant of these two crystals, and the extremal-corner
question of `DEEP.md` §7.1 sharpens: is the `(3,2)` collision the tightest because both crystals are
at their smallest, their vacua thinnest, their ladders fastest?

## 6. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 150 (norm stratification; vacuum = rank-`(m/2-1)` lattice, strictly larger than
windows); Thm 151 (vacuum density `∼3^{-cm}`, codimension `m/2`, `2^{-40}` at the prize); Thm 152
(the cube is a non-closed transversal — the mechanism behind the accident count's algebraic
resistance); Thm 153 (windows lift to windows — the vacuum is tower-compatible).

**Measured [M]:** the `m=8` spectrum (`4.63/35.1/20.2/40.0\%`); the window/non-window split
(`208/96`); the `m=16` vacuum fraction (`0.0303\%`).

**Not claimed:** that the non-window units are enumerable in closed form (measured only; the `32\%`
is a flag, not a structure); that `c ≈ 0.19` is exact (two-point fit); that "second crystal" is more
than an exact structural analogy (it is: cube = norm-stratified body of `ℤ[ζ_{2m}]` restricted to the
`3`-alphabet, with vacuum/matter/ladder all proved) — the coupling-constant reading of `α, β` is a
labelled interpretation.

**Method note.** "The units live in the cube" was a one-line correction last round; pursued, it
opens the cube as an object in its own right — a norm-stratified crystal with a measurable spectrum,
a thin tower-compatible vacuum, and a proved reason (non-closure) for why its excited-shell counts
resist algebra. The payoff for the prize is not a bound but a *correct picture*: the wall is a
two-crystal collision at the resonant shell, the vacuum is a bystander, and the eight-bit margin is
the dilution of matter across shells. The program keeps finding that its hardest object, looked at
squarely, is one atom's crystal probing another's — and the prize sits exactly where the two
smallest atoms' ground structures overlap.
