# The vacuum crystal, pressed: the cube is 𝒪/3𝒪

*The ternary cube is not an `ℓ^∞` box that happens to have three letters — it is the
**balanced transversal of `𝒪/3𝒪`**, confirmed by a prediction that lands on the nose
(160 of 6560, exactly). That fixes why `ℓ=3` is the atom, gives Theorem 152's
non-closure its exact mechanism, and makes the two-crystal collision a **two-prime**
statement: the cube is the place `3`, the screen is the place `p`. Along the way the
note's own 32%-unexplained non-window units turn out to be the dilations it proved
tower-compatible two theorems earlier — and Theorem 152's evidence does not survive
re-measurement.*

Script: `experiments/vacuum_transversal.py`. Data: `notes/data_vacuum_transversal.txt`.
Continues `ORCH_the_vacuum_crystal.md` (Thms 150–153, `ACC.VACUUM`).

---

## 1. Theorem 179 — the cube is the balanced transversal of `𝒪/3𝒪` **[P + M]**

`{0,±1}` is the **balanced residue system mod 3**. So, with `𝒪 = ℤ[ζ_u]`:

> **cube ∪ {0} is a complete set of coset representatives for `𝒪/3𝒪`**, and the
> cardinalities agree on the nose: `|𝒪/3𝒪| = 3^m = |cube ∪ {0}|`.

This is falsifiable, sharply. `3` is unramified (`3 ∤ u`); with `f = ord_u(3)` it splits
into `g = m/f` primes of degree `f`, so `𝒪/3𝒪 ≅ (𝔽_{3^f})^g`. Then `3 | 𝒩(v)` **iff the
image of `v` has a vanishing component**, and inclusion–exclusion gives an exact count.

At `u = 16`: `f = ord₁₆(3) = 4`, `g = 2`, so `𝒪/3𝒪 ≅ 𝔽₈₁ × 𝔽₈₁` and the prediction is
`2·3⁴ − 1 − 1 = 160`.

| | |
|---|---|
| **predicted** `#{v ≠ 0 : 3 \| 𝒩(v)}` | **160** |
| **observed** (exhaustive over all 6560) | **160** |
| `𝒩 mod 3` distribution | `{1: 3200, 2: 3200, 0: 160}` |

The nonzero classes are **exactly equidistributed**, `3200 / 3200` — which is what the norm
map `𝔽₈₁^× → 𝔽₃^×` being surjective with equal fibres demands. Two independent numbers,
both exact. *(The stratification itself also reproduced: 304 / 2304 / 1328 / 2624.)*

**Four consequences.**

**(a) Why `ℓ = 3` is the atom.** `ACC.ALPHABET`'s ladder `ℓ = 2a+1` is not a ladder of box
sizes — it is the ladder of **balanced transversals of `𝒪/ℓ𝒪` for odd `ℓ`**. Three is the
atom because it is the smallest odd prime, i.e. the smallest quotient of `𝒪` admitting a
symmetric transversal. The alphabet was never a modelling choice.

**(b) Theorem 152's mechanism, exactly.** A transversal of a quotient ring is not closed
under multiplication **because the balanced lift of a product is not the product of the
balanced lifts** — the discrepancy is the carry into `3𝒪`. Non-closure is not a mysterious
obstruction discovered by measurement; it is the *definition* of a transversal. The cube
**does** carry a ring structure, but only mod 3, and `𝒩` is not a mod-3 invariant.

**(c) The two-crystal collision is a two-prime statement.** The cube is the place `3`
(`𝒪/3𝒪`); the screen is the place `p` (`𝒪/𝔭 ≅ 𝔽_p`). The prize is the interaction of the
mod-3 structure that *defines the alphabet* with the mod-`p` structure that *defines
accidents*. This is why `ACC.SECONDPRIME` found the second prime to be `3`: it is the
alphabet's own prime, not a coincidence of the constants.

**(d) A free, exact constraint at the prize.** `𝒩 mod 3` is determined by `v mod 3`, i.e.
by `v` itself — it costs nothing. At the prize rung `ord₂₅₆(3) = 64`, so `g = 2` and
`𝒪/3𝒪 ≅ (𝔽_{3^64})²`; the fraction of the cube with `3 | 𝒩` is `≈ 2·3^{−64} = 2^{−100.4}`.
**Essentially every accident vector has norm coprime to 3.** Exact, and weak — but it is
the first *free* arithmetic constraint the cube's own structure supplies.

## 2. The 96 non-window units are the dilations **[M — resolving the note's own flag]**

`ORCH_the_vacuum_crystal` reports 96 of the 304 units at `m=8` as non-window-orbit and
calls the 32% "a flag, not a structure". Reproduced exactly (208 / 96), and the structure
is visible immediately:

- weight profile of the non-window set: `{3: 32, 5: 64}` (window-orbit: `{1:16, 3:64, 5:64, 7:64}`);
- the examples are `(0,0,0,1,0,1,0,1)` — support `{3,5,7}` — and `(0,0,1,0,1,0,1,0)` —
  support `{2,4,6}`: **arithmetic progressions of step 2.**

> **They are the images of `v(x) ↦ v(x²)` (and `x` times those) — the dilation lift of
> `ACC.LIFT.DILATION` / Theorem 173.** The vacuum at rung `u` contains the *lifted vacuum
> of rung `u/2`*, and that lifted copy is precisely the non-window-orbit part.

Theorem 153 of the same note already proved "windows lift to windows". **The note carried
the mechanism and the unexplained flag in the same document without joining them.** The
32% was never mysterious.

A second check settles what "non-window" means: taking the Minkowski log embedding,
**40 of 40 tested non-window units are integer combinations of the window logs.** So each
*is* a product of window units times torsion — consistent with `h⁺(16) = 1`, under which
the cyclotomic units generate. **"Non-window" means non-window-*orbit*, not non-product.**

## 3. Theorem 152's evidence does not survive re-measurement **[correction]**

Theorem 152 rests on M149: *"`0/2016` unit products ternary"*, read as "the cube is not
multiplicatively closed even on its own vacuum, so there is no group acting within the cube
to exploit". Measured exhaustively at `m=8`, excluding the 16 monomial units `±x^j` (whose
products are ternary trivially):

| rung | units | non-monomial | product closure |
|---|---|---|---|
| `m=4` (`u=8`, exhaustive) | 24 | 16 | **50.00%** |
| `m=8` (`u=16`, exhaustive) | 304 | 288 | **41.36%** (34304 / 82944) |
| `m=16` (`u=32`, `w ≤ 7` scan) | 887 | 886 | **27.68%** |

> **The vacuum is 41% multiplicatively closed at `m=8`, not 0%.** The closure fraction
> *decays with rung*, so the `0/2016` figure must come from a far larger `m` — plausibly the
> prize rung, where `ORCH_the_ternary_units` was working.

**What survives and what does not.** Theorem 152's *conclusion* — the cube is a transversal,
not a subring — is now **proved outright** by Theorem 179(b), independently of any
measurement, and is safe. Its *evidence* was rung-specific and badly misleading if quoted
at small `m`: at `m = 4` the vacuum is half closed. The inference "0% closure ⟹ no algebraic
structure to exploit" was drawn from the wrong end of a decaying curve.

*Caveat, stated because this session has earned it: the `m=16` row is a weight-capped
(`w ≤ 7`) subsample capped at 400 units, and low-weight units have shorter supports and so
plausibly a higher ternary-product rate. The cross-rung comparison is **suggestive, not
controlled**, and three points do not determine a decay law. I am claiming the `m=4` and
`m=8` numbers (exhaustive) and the direction, nothing more.*

## 4. Brainstorm — where the transversal view opens things

Priced, and separated from the results above.

**(i) The defect cocycle.** Since the cube is a transversal, define
`δ(v,w) := v·w − lift(v̄·w̄) ∈ 3𝒪` — the carry. Non-closure *is* `δ ≠ 0`. Nobody has looked
at `δ` as an object. If it were a coboundary, or had bounded support, that would be the
algebraic handle Thm 152 says is absent. *Price: probably nothing — the carry is exactly
where the difficulty lives, and a structured carry would be too good. But it is well-posed,
cheap, and currently unexamined.*

**(ii) Two-place equidistribution.** `𝒩 mod 3` is free (§1d); the accident is a condition
mod `p`. **Is `v ↦ V(ω) ∈ 𝔽_p` equidistributed on the mod-3 fibres?** The wall is a
statement about the fibre over `0`. This is a genuine two-place equidistribution question
and it connects to the corpus's banked equidistribution program (R184). *Price: this is the
most prize-relevant item in the list, and the only one that could move a bound.*

**(iii) The alphabet ladder is a ladder of quotient rings.** `ℓ = 2a+1` ↔ `𝒪/ℓ𝒪`; the
screen is `𝒪/𝔭`; `ℓ = ∞` is the archimedean place. **So `ACC.ALPHABET`'s ladder and
`ACC.UNITWINDOW`'s three-place ledger are the same ladder seen twice**, with the alphabet
ladder's endpoints being the ledger's places. *Price: a unification, not a bound — but it
retires "why 3" as a question.*

**(iv) Audit ticket — the `2^{−40}` vacuum figure.** Thm 151 reports the prize vacuum as
`2^{160}` units against `2^{203}` cube vectors. `2^{160}` looks like it may be the log-unit
lattice **covolume** (`ACC.UNITWINDOW`: `2^{161.2}`) used as a **count**; a covolume is not
a cardinality. Independently, `3^{−m/2}` at `m=128` is `2^{−101}`, not `2^{−40}`. *I am not
asserting an error — I have not done the derivation. Registering it as an audit, because it
is the same shape as three errors already caught this session.*

**(v) Dynamics, answered.** With no free couplings and no kinetic term, the only
structure-preserving motions on the vacuum crystal are the **dilation lift** (Thm 173 — the
injective, energy-preserving time step) and the **Galois action** (internal symmetry). So
its "dynamics" is a ℤ-graded tower with dilation as the clock, and there is **no continuous
evolution and no Hamiltonian flow**. Consistent with the banked no-kinetic-term result.

**(vi) Geometry, answered.** The vacuum lives simultaneously in two incompatible embeddings:
a **lattice** in log space `ℝ^{m/2−1}` (Minkowski) and a **box** in coefficient space `ℝ^m`.
The vacuum crystal is their intersection. That mismatch *is* `ACC.UNITWINDOW`'s log-window
route being 18 bits short — the cheapest shortfall on the books — and it is the vacuum
crystal's defining geometric tension, not an artifact of a proof attempt.

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 179 (the cube is the balanced transversal of `𝒪/3𝒪`; `ℓ`-alphabets are
transversals of `𝒪/ℓ𝒪`; non-closure is the transversal property, giving Thm 152's
conclusion outright and independently of measurement; the two-crystal collision is the
places `3` and `p`).

**Measured [M]:** the exact count `160 = 160` and the `3200/3200` equidistribution of
`𝒩 mod 3`; the stratification re-validated (304/2304/1328/2624); the non-window set as
dilations (weight profile `{3:32, 5:64}`, step-2 supports) with 40/40 in the cyclotomic-unit
lattice; product closure `50.00% / 41.36% / 27.68%` at `m = 4/8/16`.

**Corrected:** Thm 152's evidence (`0/2016`) is rung-specific and false at small `m`; the
conclusion survives because §1(b) proves it structurally. The note's 32% "flag, not a
structure" is a structure — its own Thm 153.

**Not claimed:** any decay law for the closure fraction (three points, one subsampled);
that the defect cocycle has structure; that `𝒩 mod 3` buys a bound (it is free and weak);
that the `2^{−40}` figure is wrong (audit registered, not adjudicated).

**Method note.** The productive move was refusing to treat `{0,±1}` as "the three-letter
alphabet" and asking what set it *is*. One sentence — the balanced residue system mod 3 —
turned an `ℓ^∞` box into a quotient ring, converted a measured obstruction into a
definitional one, and produced a prediction exact to the integer. The two corrections came
from the same habit as the rest of this session: re-measure the number the argument rests
on, and read the neighbouring theorem before calling something unexplained.
