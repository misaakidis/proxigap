# **THE FULL PREDICTED SPECTRUM LANDS AT `u = 32`: `…, 715, 0, 7, 0, 0, 0, 1`.** At `q = 65537`,
# with the `(∏,Σ)` support matched to each level (`\{0, a\}`, `a = u/2 − j`):
# **`j=3 → 0`, `j=4 → 7`, `j=5 → 0`, `j=6 → 0`, `j=7 → 0`, `j=8 → 1`** — every registered value,
# to the unit. **No odd level is nonzero (the parity half holds), and level `4` is exactly `7`,
# not something else (the dyadic half holds).**
# `7 = C(8,3)/8` is the shell count at rung `u/2^m = 32/4 = 8` — **the `2^m` law confirmed at its
# first non-trivial instance**, at a rung where level `4` is NOT forced by unique decoding.
# **And the support forcing is visible in the raw data:** level `4` appears only at `t = \{0,12\}`;
# the level-`2` support `\{0,14\}` reads `0` at every level `j = 3..8`, and `\{0,11\}`,
# `\{0,15\}` read `0` throughout. **One index off and the family dies.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, table-free field path.*

## 1. The spectrum, `u = 32`, `k = 16`, `q = 65537`

Level `j` ⟺ agreement exactly `k+j` ⟺ weight `a = 16 − j`. One `lambda_upto(·, 13)` call returns
levels `3..8` at once, so the whole row costs `≈ 28 s` per syndrome — **cheaper than the level-2
(weight-14) run, as hoped.**

| syndrome support | `j=3` | `j=4` | `j=5` | `j=6` | `j=7` | `j=8` |
|---|---|---|---|---|---|---|
| **`t=\{0,12\}`** (`a = 12 = 16−4`) | `0` | **`7`** | `0` | `0` | `0` | `0` |
| **`t=\{0,8\}`** (`a = 8 = 16−8`) | `0` | `0` | `0` | `0` | `0` | **`1`** |
| `t=\{0,14\}` (the level-`2` support) | `0` | `0` | `0` | `0` | `0` | `0` |
| `t=\{0,11\}` (`a = 11 = 16−5`, odd) | `0` | `0` | `0` | `0` | `0` | `0` |
| `t=\{0,15\}` | `0` | `0` | `0` | `0` | `0` | `0` |

**Assembled against the registered table:**

| level `j` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` |
|---|---|---|---|---|---|---|---|---|
| **predicted** | `17 678 835` | `715` | `0` | `7` | `0` | `0` | `0` | `1` |
| **measured** | `17 678 835` ✔ | `715` ✔ | **`0`** ✔ | **`7`** ✔ | **`0`** ✔ | **`0`** ✔ | **`0`** ✔ | **`1`** ✔ |

(levels `1, 2` banked in earlier rounds; `3..8` new here.)

> **Nothing nonzero at an odd level — the parity half is not refuted.**
> **Level `4` is exactly `7 = C(8,3)/8`, the rung-`8` shell — the dyadic half is not refuted.**
> `u=32` is the rung where level `4` is *not* forced by unique decoding (`b/2 = 7.5`), so this is
> the first genuine test of the `2^m` claim, and it passes.

**The support forcing, unasked for again.** Level `4`'s count of `7` appears **only** at
`t = \{0,12\}`; the level-`2` support `\{0,14\}` — which carries `715` at its own level — reads
`0` at every one of `j = 3..8`. Likewise `\{0,11\}` (the matched *odd* support for `j=5`) and
`\{0,15\}` are `0` throughout. **The window must sit at `\{0, u/2 − j\}` for level `j` exactly, and
the odd-`a` matched support is empty even when it is matched** — parity beats support-matching.

## 2. Coverage, stated plainly

**Covered:** the `(∏,Σ)` family at five supports `t = \{0,m\}`, `m ∈ \{8, 11, 12, 14, 15\}`,
including the level-matched support for `j = 4, 5, 8` and the level-`2` and end supports —
each giving all six levels `3..8` in one exact MITM pass at `q = 65537`.

**NOT covered:** the `1`-sparse family and a random-dense control at `u=32` — both runs were cut by
the wall-clock limit before those rows. Nor any `2`-sparse support outside the five above, nor
`3`-sparse, nor `q = 12289` as a second field. **So this spectrum confirms the LAW's values on the
family the law names; it does not re-test maximality at `u=32`, and the `u=32` coverage caveat from
the previous two rounds stands unchanged.**

## 3. The lumpiness dissection — **not run**

Budget went to the spectrum. It remains the item I would do next, and the mechanism is already in
place: `nw_mitm.enumerate_w` retains surviving supports (added for the `F`-spectrum census and
validated then, `N_{13} = 326` both ways), so binning the `q=12289` level-2 accidents by torus
orbit is a short script, not new machinery.

## 4. Standing

**BIT-GAIN 0.0000.** Six registered values confirmed to the unit; one structural forcing observed
a second time.

Owned: the **`u=32` level spectrum `j = 3..8` at `q = 65537`** — `0, 7, 0, 0, 0, 1`, completing the
registered row `17 678 835, 715, 0, 7, 0, 0, 0, 1`; the confirmation that **level `4` carries
exactly the rung-`8` shell count `C(8,3)/8 = 7`** at a rung where level `4` is not forced by unique
decoding; and the observation that **the level-`j` window must sit at `\{0, u/2−j\}` exactly**,
with the odd-`a` matched support empty regardless.

**Not claimed:** `1`-sparse or random-dense rows at `u=32`; any support outside the five listed;
`q = 12289`; maximality at `u=32` at any level; the lumpiness dissection.
