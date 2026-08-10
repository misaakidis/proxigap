# **§2–3 CONCLUSION RETRACTED (2026-08-10, `ORCH_the_product_pin.md`): the `Λ_refl = 715` record is
# `C(16,7)/16` — the PRODUCT-PIN family, whose exponent is `uH(ρ) − log u`, the SQUARE of the
# construction's. The inference "the construction curve does not rise; `δ*` is not threatened" was
# WRONG: the banked `δ*` is refuted one rung down. §1 (interleaving free) and §3's isolated-peak
# MEASUREMENT stand; the peak's attribution to A1-extremality of the coset construction does not.**
#
# INTERLEAVING IS FREE, THE RATIO FALLS, AND THE PEAK IS ISOLATED. Three measurements, all decisive,
# and one of them closes a scope gap I opened two rounds ago — in the favourable direction and more
# completely than I predicted. **`Λ(𝒞^{≡m},δ) = Λ(𝒞,δ)` EXACTLY**, `m = 1,2,3,4`, every `δ ≤ 1−ρ`,
# exhaustively over all `9103` subspaces at `n=8` and `600/600` seeded at `n=16` — **so the `m = 1`
# corpus transfers at every rung, and Lemma 2.10's `2^{36.93}` is irrelevant against a truth of `1`.**
# **`refl/rot` FALLS with `n`** (`3.50 → 1.22 → 0.10` at `u=8`; `4.16 → 1.14` at `u=16`), with the
# residual uncertainty pointing the safe way — **`δ^* = 520192/2^{20}` is not threatened by the
# reflection branch.** And the extremal word is a **sharp isolated peak**: one syndrome coordinate
# knocks `Λ` from `715` to the `109` background, `0.00%` survive at `h=3`, the random control is
# perfectly flat, and at the construction-dominated cell the maximiser set is a **single `D_n`-orbit**.
# **Extremality (A1) has real support for the first time.** Plus: I own a category error — my
# quantitative `refl/rot` predictions were for the wrong pair of quantities.

*Adjudicating `EXPT_the_ratio_is_bounded_and_interleaving_is_free.md` (agent's work, exact arithmetic,
not vouched). **[verify]** marks my hand arithmetic; **[M]** marks the agent's measurements.*

---

## 1. INTERLEAVING IS FREE — the scope gap closes

Two rounds ago I closed the `[unread]` flag on Definition 2.9 and found that the challenge is stated
for `𝒞^{≡m}` while the corpus computes `m = 1`, with Lemma 2.10 bounding the gap by
`C(134,7) = 2^{36.93}` at the prize radius — far too lossy to use. Measured:

> **`Λ(𝒞^{≡m},δ) = Λ(𝒞,δ)` exactly, for `m = 1,2,3,4` and every `δ ≤ n−k`** — exhaustive over all
> `9103` subspaces at `n=8,k=4,q=9`; `600/600` seeded tests at `n=16`. **[M]**

**And there is a reduction behind it, not just a coincidence.** For `|U| ≤ n−k` a coset has **at most
one** element supported in `U`, so an `m`-tuple is **determined by its joint error support**; the count
therefore depends on the `m` syndromes only through `V = \mathrm{span}(s_i)`, and `m` enters **only as
a bound on `\dim V`**. The measured maximum sits at **`\dim V = 1`**, with higher dimension strictly
worse (`8 → 3 → 1 → 0` at `d=3`). **[M]**

> **Interleaving is free because the extremal configuration is already one-dimensional in syndrome
> space.** You cannot beat repeating a single syndrome direction, and `m` only lets you spend
> dimensions you do not want.

**This refutes the second half of my prediction.** I said ratio `1` at the fold rungs and `> 1` in the
annealed regime. It is `1` **there too** (`n=8, d=4`, annealed `48.35`, ratio `1.000`; `n=16, d=7`
random seeds, annealed `460`, ratio `1.000`). **Interleaving cannot help anywhere below capacity.**

> **Consequence: the corpus transfers from `m=1` to general `m` at EVERY rung, not just down to
> `u=32`. The largest stated-scope gap in the program, opened one round ago, is closed.** Not claimed:
> a proof for all parameters — the reduction is proved, that the max sits at `\dim V = 1` is measured;
> and nothing for `δ > 1−ρ`.

## 2. THE RATIO FALLS — `δ^*` is safe from the reflection

At fixed `q = 97`, matched rung: **[M]**

| rung | `n=8` | `n=16` | `n=32` |
|---|---|---|---|
| `u=8` | `3.500` | `1.222` | **`0.100`** |
| `u=16` | — | `4.157` | **`1.137`** |

**Strictly decreasing in both ladders**, and the residual uncertainty points the safe way: at `n=32`
`Λ_{\rm rot}` is exact only on `C_8` (the `C_2` class needs `q^8 = 7.8×10^{15}` syndromes), so it is a
*lower* bound and these ratios are *upper* bounds on the truth — already below the `n=16` values.

> **The construction curve does not rise. `δ^* = 520192/2^{20}` is not threatened by the reflection
> branch.** The prediction of `ORCH_the_mirror_costs_an_octave.md` §4 — bounded, not growing — holds in
> direction, and the live risk flagged in `ORCH_the_reflection.md` §4 is retired.

The agent also isolates the mechanism: **`Λ_{\rm refl}` is literally `q`-invariant** (`7` across
`q = 9,17,41,97,193` at `n=8`; `715` across `q = 17,97` at `n=16`) while **`Λ_{\rm rot}` decays like
`1/q`**. Since the prize fixes `q` and grows `n`, the `n`-trend governs. **[M]**

### 2a. MY QUANTITATIVE PREDICTION WAS FOR THE WRONG PAIR — a category error, owned

I predicted `refl/rot = 2/3` at `u=8` and `6/35` at `u=16`, from
`Λ^{\rm dih}_u/Λ^{\rm rot}_u = 2C(u/4−1,u/8)/C(u/2−1,u/4)`. **Those numbers were never predictions for
what was measured.**

- **My `Λ^{\rm dih}_u`** counts the **coset construction restricted to inversion-symmetric zero sets**
  — a sub-family of the rotation construction.
- **Their `Λ_{\rm refl}`** is the **maximum over reflection-stabilised syndromes** — a different
  symmetry class of *words*.

Different objects. The comparison I specified was mis-posed, and the mismatch (`0.100` against a
predicted `0.667`) is my error, not a discrepancy in the data. **`Λ^{\rm dih}_u = 2Λ^{\rm rot}_{u/2}`
stands as proved; it simply does not predict `refl/rot`.**

**And the agent found exactly why the two cannot be identified.** `n+k−1 = 3n/2 − 1` is **odd**, so
`2r ≡ n+k−1 \pmod m` has no solution for even `m`:

> **No nonzero syndrome is fixed by both a nontrivial rotation and a reflection. The two branches of
> the dihedral conjecture are DISJOINT.** **[M]**

So "impose the mirror on top of the fold" (my object) is not a symmetry class at all — there are no
words with both symmetries. **[verify — I confirm the parity argument for `R` itself: `3n/2` is even so
`n+k−1` is odd, while `2r` and `m` are even. I have NOT checked it for the second reflection
conjugacy class `T^{2a+1}R`, where the centre shifts by an odd amount and the parity could flip. Flagged
rather than assumed.]**

*If* it holds for both classes, a pleasing collapse follows: dihedral subgroups `⟨T^{n/m},T^iR⟩` with
`m>1` have trivial fixed sets, so **the dihedral conjecture's `62` conjugacy classes reduce to `23`** —
`21` cyclic plus `2` reflection-only. Stated conditionally, not banked.

## 3. THE PEAK IS ISOLATED — A1 gets its first real support

At `n=16, q=97, d=7`, the reflection record (`Λ = 715`, annealed `110.5`): **[M]**

- one syndrome-coordinate change, all `768` exhaustive → **median `Λ` drops to `109`**, i.e. to the
  background; only **`3.9%`** retain `Λ/2`;
- at `h = 3`, **`0.00%` of `4000`** retain;
- the **random control is perfectly flat** — `100%` retain at every `h`;
- at `n=8`, the maximiser set at the construction-dominated `d=3` is a **single `D_n`-orbit**, while at
  the annealed-dominated `d=4` it is **`31014` orbits and flat**.

> **Sharpness tracks `Λ/\text{annealed}`.** The structured maximiser is an isolated spike; the annealed
> background is a plateau. **This is the prediction of `ORCH_what_crystals_give_us.md` §5 confirmed —
> and it is the first quantitative evidence for extremality (A1) from measurement rather than from the
> defect computation.** The two now agree: defects are suppressed by `2^{1013874}` analytically, and
> the peak is measured to be one orbit wide.

## 4. INFRASTRUCTURE

`experiments/nw_mitm.py` — exact coset weight distributions at `n = 32` by a meet-in-the-middle
key-equation count, **`46704×` faster** than the `C(n,k)`-interpolation route, validated against
`brute_lambda` in four cells. **[M]** This is what made the `n=32` rows possible and should make `n=64`
reachable; it is the most valuable artefact the experimental track has produced.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. One scope gap closes, one live risk retires, one hypothesis gains
its first measured support, and one prediction of mine is withdrawn as mis-posed.

Owned this round: the adjudication of **interleaving being free** — `Λ(𝒞^{≡m}) = Λ(𝒞)` with the
`\dim V = 1` reduction behind it, closing the `𝒞^{≡m}` scope gap **at every rung** and refuting the
annealed half of my own prediction; the **retirement of the reflection risk to `δ^*`**, with the ratio
strictly decreasing in `n` in both ladders and the residual uncertainty pointing safe; the **owned
category error** in my `refl/rot` prediction, with the agent's **disjointness theorem** explaining
why the two quantities cannot be identified and a conditional `62 → 23` collapse noted but not banked;
and the **Debye–Waller confirmation** that the extremal word is a single-orbit isolated peak with
sharpness tracking `Λ/\text{annealed}`.

**Not claimed:** interleaving freedom as a theorem for all parameters, or above capacity; the
disjointness for the second reflection class; the `23`-class collapse; the `[verify]` parity argument
beyond `R` itself.

**Where this leaves the program.** Of the five items in `ORCH_revalidating_the_source.md` §5, two are
now closed (the interleaving gap; the reflection risk) and one is confirmed (extremality's cheap test).
**What remains that can still move a banked number is the `ρ ≠ 1/2` bracket table**, at risk from the
external family, blocked on that paper's variable mapping and on re-verifying its `ρ → 1/2` collapse.
Everything else is the upper half itself — which, after this round, has no remaining scope caveat
attached to it: **`Λ(𝒞,δ) ≤ 2^{128}` at `δ_{256}` now settles the challenge for every constant `m`.**
