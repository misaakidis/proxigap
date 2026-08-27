# SYNTHESIS — THE HORIZON FOLD (R573–R585): the horizon corner is CLOSED, the mechanism is elementary, and the digit ladder is a decision procedure rather than a proof

**2026-08-27. Consolidation of the arc that follows `SYNTHESIS_THE_ODD_TOWER_20260827.md` (R544–R572).**
Everything here is in `notes/PRIZE_PROOF_ROUND573..585`; scripts in `experiments/r573_*` … `r585_*`.
`CHAIN.md` is **untouched** — none of this is banked as a B-item yet.

---

## I. The state in one paragraph

The arc set out to find an elementary mechanism for rigidity and found one. **The horizon corner —
maximal mass, one point per antipodal pair — is now closed at every index and every conductor
(R583), by a three-line symbolic argument: the constant coefficient of `e_j` is a sum of `±1` terms
whose parity is a *subset-sum count independent of the configuration*, negation reduces that count
to `C(h/2−1, ⌊j/2⌋)`, and `h/2−1 = 2^{k−1}−1` is all ones, so Lucas makes it odd.** Around that,
the arc produced an elementary dictionary in which most of the campaign's apparatus is one or two
lines (B168 in two, B170 in three, B152 in one, B147 shown already spent), and one sharp negative:
the `𝔮`-digit ladder, in every coordinate system tried, is an **exact decision procedure whose
termination is equivalent to the theorem** — it cannot prove non-vanishing on its own. Interior
mass remains open, and R584 §4 shows *why* the horizon argument does not transfer: the horizon is
the unique affine-invariant support, so the negation involution exists there and nowhere else.

## II. The ledger of the arc

| result | round |
|---|---|
| Polynomial dictionary: `F(t)F(−t) = G(t²)` is the fold, `A²−uB² = G` is Pell in one line, `Res = ±∏(z_i+z_k)` is the pair divisor | R573 |
| Vanishing = `spec(Λ^jD) = −spec(Λ^jD)` against pair-freeness's `spec(D) ∩ −spec(D) = ∅` | R573 |
| Balanced-colouring obstruction: `s=1` is a Krawtchouk root ⟺ `m = 2j` (**why the middles are hard**); `K_j` odd in `u` for odd `j` (**why the residue's obstruction is vacuous by parity**) | R573 |
| **The odd ladder from the antipode alone**: `[t^j]∏(1+t(1+w)^{x_i}) ≡ 0` in `𝔽₂[w]/(w^h)` — B158(iii)'s ring, no `(φ,Γ)` imported; L1 and B159's κ are Lucas' binary containment | R574 |
| The 2-power circle has **no odd polygons**; the odd sector is the **monodromy of the antipodal double cover** (= B158(ii)'s theta line) | R575 |
| K1-survival = an **odd-drop rational potential**; K1 is the `d=1` rung of a **denominator ladder** | R576 |
| **Ultrametric Hadamard equality in closed form**: `v(e_r(g)) = Σ` smallest depths ⟺ `C(b,r−a)` odd; and **odd points have no depth** — the antichain and the odd sector are one blindness | R577 |
| The **coset route IS B170**: Newton's `e_1³−3e_1p_2+2p_3 = 6e_3` with `p_2` = fold, `p_3` = twist, in three lines | R578 |
| Sub-`h` is **Boolean** (`−1 = 1`), so ternary = Boolean + sign; the mirror lever is **spent** (it is B147's palindrome) | R578 |
| Horizon = a **binary word**; the squaring map erases it (`F(t)F(−t) = 1−t^{2h}` for all `2^h` words); the lost bit is the **global antipodal flip** | R579 |
| **Circularity (B168) in two lines** from a norm equation, with no mod-3 collapse and no ternary-coefficient argument | R580 |
| **The word split**: `T(W) = T(W_even) + ζT(W_odd)` — unique decoding at the horizon in two lines; index 2 in one line (no teleport); index 3's brackets are **exactly B172's congruence pair** | R581 |
| **Index 3 closed at the horizon**, every conductor | R582 |
| > ### **ALL INDICES CLOSED AT THE HORIZON**, every conductor — symbolic | **R583** |
| Interior mass symbolically: `e_j(S) = 0` ⟺ every `j`-subset sum hit evenly (a **basis** statement); indices `1` and `m` close at **every** mass; Frobenius descent `e_j(S)² = e_j(2S)` bottoms at Lucas; the bad set is affine-orbit-closed and **the horizon is its unique invariant point** | R584 |
| **Antichain depth formula**: `v_𝔮(e_j) = min_s(h·v₂(b_s)+s)`, no ties possible; Lucas is the `s=0` term; the ladder's step count is a formula | R585 |

## III. The mechanism stack (bottom to top)

1. **Coordinates.** `1, ζ, …, ζ^{h−1}` is a basis, so a readout is a coordinate vector: `e_1(V) = 0`
   ⟺ `V` is pair-balanced. One line, every mass, every conductor.
2. **The split, not the fold.** Halving the word by index parity preserves everything
   (`{1,ζ}` is a basis over the smaller ring); the squaring map destroys one bit per level. *Every
   argument in this arc that reasoned through the squaring map failed and had to; the proofs went
   through the moment a split was used.*
3. **Level 0 is sign-free.** The coefficient parity is a subset-sum count — the configuration's
   signs enter only at digit level 1. This is B160(iii)'s sign-blindness in one line.
4. **The horizon is the unique affine-invariant support**, so negation acts there and only there;
   that is what makes the count word-independent and lets Lucas finish it.
5. **The antichain fixes the depth exactly** — `min_s(h·v₂(b_s)+s)`, no ties — and Lucas falls out
   as its `s = 0` term.

## IV. The one remaining object

> ### A bound on `v₂(b_s)` derived **directly** from the integers `b_s = ±Σ_r C(r,s)(P_r − P_{r+h})`, without routing through `|N(e_j)| ≥ 1`.

At the horizon this is done for `s = 0` (R583's involution makes `b_0` odd). Off the horizon the
involution is provably unavailable (R584 §4). **Everything else in the ladder is exact and
circular**: `v_𝔮(e_j) ≥ h·min_s v₂(b_s)` and the product formula caps it at `h·log₂C(m,j)`, but that
cap presupposes `e_j ≠ 0`, which is the theorem. Six exact reformulations produced no inequality.

## V. Corrections ledger (all owned in-round)

| claim | round raised | verdict |
|---|---|---|
| `v_𝔮(e_j) ≤ h` for pair-free `U` | R574 §6 | **refuted** — `v = 21 > 16` at `n=32, m=10` |
| Odd-circuit uniform kill (`C(m−1,j−1)` even, `C(m,j) ≡ 2 (4)`) | R575 §3 | **refuted** R576 §2 — witnesses at `(6,3)` and `(8,2)` |
| "all sums repeat ⟹ `h/2`-symmetric" | R579 §3 | **refuted** in-round at `m=10, j=3` |
| Rung `j` reduces to pair-freeness of the `j`-products | R581 §4 | **refuted** — `U = {0,1,2,3}` at `n=8`; 0 of 1792 at `n=16` |
| "the fold destroys" (three maps sharing the name) | R582 §2 | **corrected** — the squaring map destroys; the FRI fold and the word split preserve |
| `v_𝔮(e_j) ≤ h·v₂(C(m,j))` | R585 working | **refuted** — `b_0 ≡ C(m,j)` only mod 2; `v = 26 > 16` at `n=32,j=4,m=8` |
| "one halving suffices" (`4 ∤ e_j`) | R585 | **conjectural**, margin `26/32` |

*Pattern, worth carrying: four of these replaced a **global** condition (a perfect matching, a
vanishing) by a **local** one that recurses. Each was false. The recursion that finally worked
changed the object being recursed on — the word, not the configuration.*

## VI. Cross-validation with the banked ledger

Independent re-derivations, by roads with no overlap with the originals: **B168** circularity in two
lines (R580 §4); **B170** as Newton (R578 §3); **B172**'s congruence pair as the rung-3 bracket of
the word split (R581 §3); **B148(ii)**'s `(5,2)` kill explained by the Krawtchouk root criterion
(R573 §4); **B148**'s `(6,3)` K1 split reproduced at 52.4% against the exhaustive 51.88% by an
independent implementation (R576 §5); **B163**'s L1, **B159**'s κ and **B149(iv)** all re-derived
from Lucas' binary containment (R574, R577).

## VII. Fences

R583 is the only **complete** result. R584's interior-mass work closes indices `1` and `m` at every
mass and settles >99.6% of the remaining (support, index) pairs at `h = 8, 16` — the rest is open.
R582 §6(d)'s audit of the gap telescoping — needed before the horizon closure can be carried up the
tower — has **not** been done. All measurements are at `h ≤ 32` unless stated. Nothing in this arc
touches the per-prime side or the assembly.

**The prize is not proved.**

## VIII. Roadmap

1. **The direct bound of §IV** — the only non-circular target left.
2. **A substitute for negation at interior mass** (R584 §7(c)) — the horizon's instrument, off the horizon.
3. **The telescoping audit** (R582 §6(d)) — what carries R583 up the tower.
4. **Bank R573–R585 as B175–B187** — not done; four of the rounds are refutations, so the wording is a judgement call.
