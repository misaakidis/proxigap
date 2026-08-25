# PRIZE ROUND 508 — the appending completion falsified; the corrected scheme: the fold lemma is proved at the root, not at the level

**2026-08-25. Analytical/symbolic; one falsification owned, one structural correction.**
Attempting to prove the completion theorem by its natural construction — append two level-down
points to the shared locator — **fails, symbolically and decisively**. The failure is itself
informative: it says the fold lemma cannot be witnessed level-locally at all, and the proof must
be what the guiding intuition said from the start — *telescope both sides to the root and compare
there*.

---

## 1. The falsification `[symbolic, exact]`

The source conditions pin the V-window up to one scalar, so the completion system
(`V′ = V·(y² − σy + π)`, gap + value) solves **uniquely in the field**:

> `σ = ∓\big(\text{explicit degree-3 symmetric expression in } u_i\big)`, `π = ±e_4(U)\,(e_1(U) ∓ 1)`.

Both candidate mechanisms fail **identically**:

- **fold-section**: `(σ, π)` matches no pair `(ū_i + ū_j, ū_iū_j)` of folded carry points — the
  witness is *not* a section of the fold;
- **Kronecker/unimodularity**: `|π| = |e_1(U) ∓ 1| ≠ 1` — the appended quadratic misses the unit
  circle **by exactly the augmentation `e_1 − 1`**: the first-digit object again. The appending
  witness is on-domain only on the thin locus where `e_1(U) ∓ 1` is unimodular at every place.

> ### **Conclusion: the base witness of a stratum value does not, in general, contain the stratum's shared locator.** Completion-by-appending — and with it any level-local witnessing of the fold lemma — is dead. R504's measured equality is real, but its mechanism is not local to one level.

## 2. The corrected scheme: compare at the root

What survives, and what it implies:

- The **pinning lemma** (R507) stands: stratum value `= w_1/ε_1 · \mathrm{Res}`-twists — one
  scalar, one explicit twist. The question is only *membership* in the base set.
- The scalar `w_1` is itself a coefficient of a level-`N` locator — it has its **own descent**
  (its own carry decomposition, its own pinned twists), level by level to the root. So does every
  base value. The corrected proof shape:

> ### **Descend both sides.** The stratum values and the base values are each digit streams of the same self-similar program (B99–B102); the fold lemma's equality is the statement that the two descents enumerate the **same root data modulo the same groupoid** — and the comparison happens at the root, where the Bellman uniqueness (B102: building and verifying are two evaluations of one recursion) is the engine. *One does not witness the value at level `N`; one reads both values to the singularity and matches receipts.*

- This is exactly the user's architecture, now forced rather than chosen: *prove at the lowest
  rung, telescope to the root* — because the level-local alternative is falsified.

## 3. What the falsification teaches (kept)

1. The completion system's unique field solution is **explicit** — `σ, π` in closed form — and
   its failure mode is the augmentation `e_1 − 1`: the obstruction to level-local witnessing is
   the same first-digit blindness that runs the whole program. Level-local constructions die at
   the first digit; the root comparison is where the digits exist.
2. The thin locus `|e_1(U) ∓ 1| ≡ 1` where appending *does* work may still serve as a partial
   flow (moving some strata into the base set cheaply) — an optimization, not the proof.
3. The R507 degrees-of-freedom count retains its *explanatory* value for the leak pattern
   (1 vs 2 unknowns), but its "solvable ⟹ exact" direction is withdrawn — solvability in the
   field ≠ solvability on the domain, and that gap is the whole point.

## 4. Owed

1. **The root comparison**: formalize "descend both sides" — the stratum value's digit stream vs
   the base value's, matched by the DP uniqueness; the groupoid (grain × strata × adjacent-family
   moves, B103) as the allowed re-bookings along the way. This is the fold lemma's actual proof
   obligation, and it is a statement about *one recursion evaluated twice* — no witnessing, no
   counting.
2. The rung-3 leak in root terms: the `(1,1)` split's stream diverges from the base stream at an
   explicit digit — locate it.
3. The base evaluation (rung 2) unchanged.

## Fences

§1 is an exact symbolic falsification (both tests identically negative; the closed forms as
printed). §2 is the corrected architecture — a proof *shape*, with its engine (B102) proved and
its instantiation owed. §3.3 is a partial retraction of R507's framing, scoped precisely.
**The prize is not proved.**
