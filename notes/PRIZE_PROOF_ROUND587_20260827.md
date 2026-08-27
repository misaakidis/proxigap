# PRIZE ROUND 587 — THE LOW-RUNG PROGRAM, AT ONE MERGE: rung 1 is BINDING (one ring-syndrome commits the whole Merkle tree), rung 2 is a two-line level induction (B152 re-derived), and the rung-3 pair collapses to ONE equation on a rotation orbit with both children forced to mass ≥ 3 by rungs 1–2 alone; the DIGIT-0 SIEVE in three lines (Lucas on the mass bits); the 1-JET FORMULA (locator digits = Krawtchouk + moments; the sign channel is the single moment `M₁`); and the merge is the LFSR SUPERPOSITION law — rigidity = "no missing taps"

**2026-08-27. Symbolic round, by request — no experiments.** Frame: work only at the horizon and
the first depth below it — one merge, rungs 1, 2, 3 — and let level-induction carry the tree;
higher rungs route through the banked machines (B152, B155) and are not needed separately for the
prize deliverables. Everything below is derivation; grades are `[P]` only where the argument is
short enough to check by hand on the page. Setting: the merge frame of R586 §1
(`Rigidity(n) ⟺ MERGE(n/2)`; `c_j = X_j + ζY_j`).

---

## 1. Rung 1 — THE BINDING THEOREM, whole tree, all masses `[P]`

Define the **commitment** of a configuration as its first ring-syndrome `T(U) := e_1(U) ∈ ℤ[ζ_n]`.

> ### **(a) `T(U) = 0 ⟺ U = ∅`. (b) `T` is injective on pair-free configurations. (c) `T(U) = T(A) + ζ·T(B)` — the `{1, ζ}` components of the root commitment are the children's commitments.**

**Proof.** In the power basis `ζ^0, …, ζ^{h−1}`, the coordinates of `T(U)` are literally the
ternary cell states (`0, +1, −1` per antipodal cell): (a), (b) are immediate. (c) is the basis
split. ∎ *(Assembles R581 §2 — the horizon case — and R584 §2's nonvanishing into one statement;
the interior-mass injectivity is the new clause, and it is free.)*

The reason one syndrome binds where classical decoding needs `2m`: `T(U)` is not a field element
but a rank-`h` object — **over the cyclotomic ring the first syndrome already has room for the
whole word**. Opening a Merkle commitment is (c) iterated: each level hands each child its own
commitment, down to the leaves. Verification at every level is sound and binding at rung 1 —
unique decoding on the smooth domain is a **rank statement, not a counting statement**.

## 2. Rung 2 — the model level-induction `[P; re-derives B152]`

`MERGE` at `j = 2`: `c_2 = 0` forces `Y_2 = e_1(A)e_1(B) = 0`; the ring is a domain, so a child is
empty (rung 1); then `c_2 = e_2` of the other child — descend one level. The base (`n = 4`,
`e_2 = z_1z_2` a unit) closes it.

> ### Rung 2 holds at every mass and every conductor, by two lines and descent. This is B152's teleport, re-derived as the model of "recursion covers the tree": one merge analyzed, induction does the rest.

## 3. Rung 3 — the pair in normal form `[P as marked]`

The open constraint is the coupled pair (R581 §3 = B172's congruences), for pair-free `A, B`:

> `(i) e_3(A) = −ζ'·e_1(A)e_2(B)`   `(ii) e_3(B) = −ζ'⁻¹·e_2(A)e_1(B)`.

**(a) The rotation involution: the pair is ONE equation on an orbit.** Rotating the parent,
`U ↦ ζ⁻¹U`, acts on children as `(A, B) ↦ (B, ζ'⁻¹A)` (the even/odd roles swap, the new odd child
picks up the twist). Since `e_j(ζ'⁻¹A) = ζ'^{−j}e_j(A)`, this **exchanges equations (i) and
(ii)** — check: (i) for the rotated pair reads `e_3(B) = −ζ'·e_1(B)·ζ'^{−2}e_2(A)`, which is (ii).
And `e_j(ζ⁻¹U) = ζ^{−j}e_j(U)`, so the bad set is rotation-invariant. Hence the system is a
single equation on the rotation orbit — B171's "one shared `R`", now with the symmetry exhibited
as a group action rather than found by computation.

**(b) The core reduction: rungs 1–2 force `m_A, m_B ≥ 3`.** If `m_A = 2`: (i) reads
`0 = e_1(A)e_2(B)`, rung 1 gives `e_2(B) = 0`, rung 2 gives `m_B ≤ 1`; then (ii) forces
`e_2(A)e_1(B) = 0` with `e_2(A)` a unit, so `B = ∅` and `j = 3 > m` — vacuous. If `m_A = 1`:
(i) gives `e_2(B) = 0`, so `m ≤ 2` — vacuous; `m_A = 0` descends. By (a), the same holds for `B`.

> ### The rung-3 merge lemma lives entirely on children of mass `≥ 3` each (so `m ≥ 6`); every boundary case is closed by rungs 1–2 and descent, with no computation.

**(c) The product identity.** Multiplying (i)·(ii), the twists cancel:
`P_3 = P_1·P_2` where `P_j := e_j(A)·e_j(B)` — a necessary identity in the **pair-symmetric**
functions, invariant under (a)'s rotation up to a root of unity. (Its norm shadow is a
sine-product identity in B163's calculus; not developed here.)

**(d) The digit-0 sieve, in three lines.** Reduce mod `𝔮' = (1−ζ')`: the residue field is `𝔽₂`,
`ζ' ≡ 1`, signs die, and `e_j ≡ C(m, j)` (Lucas). Writing `a₀a₁` and `b₀b₁` for the low bits of
`m_A, m_B`: `C(m,1) ≡ bit₀`, `C(m,2) ≡ bit₁`, `C(m,3) ≡ bit₀·bit₁`, so (i), (ii) become
`a₀a₁ ≡ a₀b₁` and `b₀b₁ ≡ a₁b₀`, i.e. `a₀(a₁+b₁) ≡ 0 ≡ b₀(a₁+b₁)`:

> ### the pair survives digit 0 **iff `bit₁(m_A) = bit₁(m_B)`, or both masses are even.**

Consequences, all one glance: at `m ≡ 0 (mod 4)` every odd–odd split (`(1,3), (3,1)` mod 4) dies
at digit 0; at `m ≡ 2 (mod 4)` all splits pass (consistent with B153's sieve — the residue mass is
precisely where digit 0 is silent); odd `m` partially survives digit 0 and is killed deeper
(B154's norm-difference identity, banked). R586 §4's measured even×even pattern for *single*-bracket
vanishing is **not** explained by digit 0 (odd–odd with equal `bit₁` passes the sieve but was
never observed) — the pattern is a deeper fact and stays open.

## 4. The 1-JET FORMULA — the locator's digit stream is a moment hierarchy `[P]`

Write a child as signs on a support: points `ε_c ζ'^{x_c}`, `ε_c = ±1`. Substituting
`ζ' = 1 − q'` and expanding to first order, `ζ'^X ≡ 1 − Xq' (mod 𝔮'²)`:

> ### `e_j ≡ E_j − q'·D_j (mod 𝔮'²)`, with `E_j = [t^j] K(t)`, `K(t) = (1+t)^{a₊}(1−t)^{a₋}`, and `D_j = [t^{j−1}] (1+t)^{a₊−1}(1−t)^{a₋−1}·(M₁ − M₀t)`, where `M₀ = Σ x_c`, `M₁ = Σ ε_c x_c`.

**Derivation of `D_j`** (two lines): `D_j = Σ_c x_cε_c·e_{j−1}(signs∖c)
= [t^{j−1}] K(t)·Σ_c x_cε_c/(1+tε_c)`, and with `ε_c = ±1` the geometric series sorts by parity
into `(M₁ − M₀t)/(1−t²)`. ∎

Readings:

- **Digit 0 is the Krawtchouk polynomial of the signs** — mod 2 it is `(1+t)^m`: sign-blind
  (B160(iii), R578's Boolean sub-`h` world, recovered).
- **Digit 1 adds exactly two moments**, `M₀` (support) and `M₁` (signed). Mod 2 they coincide
  (`ε ≡ 1`), so **the `𝔽₂`-digit at level 1 is still sign-blind** — the correction to any naive
  reading of "signs enter at digit 1": the sign channel is the *integer* `M₁`, and it separates
  from `M₀` only through its 2-adic depth, i.e. from depth `h' + O(1)` on. This is consistent
  with, and sharpens, R585 §1.
- The pattern continues: the `d`-th jet adds the degree-`d` moments `Σ ε_T C(ΣX_T, d)` — **the
  `𝔮'`-digit stream of the locator is the moment hierarchy of the configuration, one moment
  degree per digit, signs carried by the odd-moment channel** `[direction; not developed]`.
- For the pair: substituting the jet into §3's equations makes each digit of the AIR constraint an
  explicit **linear condition on the children's moments against Krawtchouk streams** — the
  eigenline, elementarily. Digit 0 is §3(d); digit 1 is where `(M₀, M₁)` of the two children first
  couple. `[next round's object]`

## 5. Berlekamp–Massey: the merge is the SUPERPOSITION law; rigidity = no missing taps `[P for the dictionary]`

The syndrome stream of `U` is `p_i(U) = Σ_{z∈U} z^i`, an exponential sum with all amplitudes `1`;
its minimal LFSR connection polynomial is the locator `C_U(t) = ∏(1 − zt)`. The split reads

> ### `p_i(U) = p_i(A) + ζ^i·p_i(B)` — the parent stream is the even stream plus the odd stream **modulated** by `ζ^i`; modulation shifts generators `w ↦ ζw`, so `C_U(t) = C_A(t)·C_B(ζt)`: **the merge is the classical LFSR superposition law.** Rigidity says: superposing two pair-free streams, one modulated, never produces a feedback polynomial with a **missing tap**.

This puts the campaign's statement in decoder language exactly: Prony/BM recovers an `m`-sparse
stream from `2m` field syndromes because distinct generators make the Hankel matrix nonsingular —
that is classical unique decoding, and it is *field-level*. Rung 1 (§1) is the statement that over
the ring **one** syndrome binds. The prize's arena is the space between: the SNARK verifier
samples *coordinates* of ring syndromes, the adversary exploits coordinate collisions, and
rungs 2–3 are precisely the coupling laws of the next two ring syndromes (`p_2 = e_1² − 2e_2`,
`p_3 = e_1³ − 3e_1e_2 + 3e_3` — Newton). "Arithmetic decoding" here means running BM digit-by-digit
in `𝔮`: R586's depth recursion is the exact bookkeeping of that run, and B149(i)'s banked
"descent = Berlekamp–Massey, carry = connection polynomial" is the same identification seen from
the staircase side. `[dictionary/frame beyond the displayed law]`

## 6. The prize schema — rungs 1, 2, 3 and then induction `[frame]`

Adopted as the program's working map (this round's user frame, anchored in the banked ledger and
the prize paper's own constructions):

- The attack families of [KKH26]/[ABF26] App. C are exactly **`q`-pinned families** —
  `(G,r,q)`-useful = first `q` symmetric functions pinned; C.7's antipodal-pair variant is the
  pair-free world. `q = 1` powers the proximity-gap attack (distinct subset sums = `e_1`-fibers,
  KKH Lemma 1); the safety counterpart at rung 1 is §1's binding.
- **Rung 2 ↔ correlated agreement, rung 3 ↔ mutual CA / list bounds**: the two-equation coupling
  (§3) is the eigenline system, i.e. B172; the higher odd rungs route through it by the odd
  machines (B155), the even rungs through B152/B153. **No rung above 3 needs separate treatment.**
- Levels are covered by induction: `MERGE` restricted to `j ≤ 3` is the *only* open constraint;
  everything else is §1–§2, descent, and the banked routing.

The quantitative bridge from low-rung rigidity to `ε_mca`-numbers is the assembly's job (B149's
spine, B151's bookkeeping) and is not re-derived here.

## 7. Fences

§1, §2, §3(a)–(d), §4's displayed formulas, and §5's superposition law are proved as stated —
short, checkable derivations; no scripts were run this round (by request), and none of the claims
depend on new computation. §3(d) is **necessary-only** (digit 0 of a `𝔮'`-adic condition); §4's
moment-hierarchy continuation and §5's framing beyond the displayed law are directions; §6 is a
program map, not a theorem. **The rung-3 pair on the core (`m_A, m_B ≥ 3`, digit-0-compatible
masses) remains open — it is the theorem.** Nothing here touches the per-prime side or the
assembly.

**The prize is not proved.**

## 8. Next

**(a)** Digit 1 of the pair: substitute §4's jet into §3's equations and write the coupled linear
condition on `(M₀, M₁)` of the two children — the first sign-sensitive layer of the AIR
constraint, in closed form; **(b)** iterate: bound how many digits of the pair can hold before the
moment conditions over-determine — the pair as a **finitely-terminating** BM run is exactly the
elegant closure the frame predicts; **(c)** the `P_3 = P_1P_2` identity under the norm maps
(sine-calculus shadow) as a cross-check.
