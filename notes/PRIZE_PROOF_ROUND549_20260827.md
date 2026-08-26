# PRIZE ROUND 549 — the teleport found: the **sheet-split telescope**. The `j = 2` cell falls at **every mass and every conductor** in five lines; the move/ratio theory of R541–545 identified as the split's odd coordinate

**2026-08-27. Horizon route, symbolic.** Answering *"the all-masses approach is not generic —
what is the underlying mechanism, and how can we teleport it?"* The per-mass proofs (Petersen at
mass 5, the 1.4M-matching sweep at mass 6) were shadows of one mechanism that was never named:
**the vanishing criterion itself telescopes through the fold step's free module structure.**
Named, it proves the entire `j = 2` family uniformly — all masses, all 2-power conductors —
and it generates the R541–R545 objects as its coordinates. Master identity verified symbolically
(1596/1596, scratchpad `r549_sheet_split.py`).

---

## 1. The mechanism: the sheet split `[P]`

Each fold step is free of rank 2: `ℤ[ζ_n] = ℤ[ζ_h] ⊕ ζ_n·ℤ[ζ_h]` (`ζ_n² = ζ_h` — the monogenic
step of B150). Split `U` by address parity into sheets `U = 2A ⊔ (2B+1)`, `A, B ⊆ ℤ/h`. A
`j`-subset using `i` even and `j−i` odd points has sum `≡ j−i (mod 2)`, and its halved sum is an
`(i, j−i)`-symmetric function of the sheets. Hence the **master identity**:

> ### `e_j(U) = E_j + ζ_n·O_j`, with `E_j = Σ_{i ≡ j(2)} e_i(A)e_{j−i}(B)ζ_h^{(j−i)/2}` and `O_j = Σ_{i ≢ j(2)} e_i(A)e_{j−i}(B)ζ_h^{(j−i−1)/2}` — and since `{1, ζ_n}` is a free basis, **`e_j(U) = 0 ⟺ E_j = 0 ∧ O_j = 0`: one vanishing at conductor `n` is two component vanishings at conductor `h`.**

The sheets inherit everything: distinctness (`u ≠ u'` even ⟹ halves distinct mod `h`) and
**pair-freeness** (`a ≡ a' + h/2 (mod h) ⟺ u ≡ u' + h (mod n)` — the same forbidden relation).
Mass is conserved (`|A| + |B| = m`) while the pair-free capacity halves (`m ≤ \text{conductor}/2`).

**The relative Galois action is the odd-sheet flip.** `Gal(ℚ(ζ_n)/ℚ(ζ_h)) = ⟨σ⟩` with
`σ(ζ_n^u) = (−1)^uζ_n^u`: `σ(e_j(U)) = e_j(U^δ)` where `δ` flips exactly the odd sheet — the
move group and the Galois group of the step are the same thing, and `E_j, O_j` are the
`(±)`-isotypic coordinates.

## 2. THEOREM — the `j = 2` family, all masses, all conductors `[P — five lines]`

> ### For every 2-power `n` and every pair-free `U ⊂ μ_n` with `|U| ≥ 2`: `e_2(U) ≠ 0`. (And by the palindrome, `e_{m−2}(U) ≠ 0` for `m ≥ 4`.)

*Proof.* `m = 2`: `e_2 = ` product of two units. `m ≥ 3`, suppose `e_2(U) = 0`. The split gives
`O_2 = e_1(A)·e_1(B) = 0` (the cross pairs have odd sums and **factor**); `ℤ[ζ_h]` is a domain and
`e_1` of a nonempty pair-free set is nonzero (the antichain), so **a sheet is empty**: `U` is a
pure lift, and `E_2 = e_2(\text{surviving sheet}) = 0` is the *same cell at conductor `h`, same
mass*. Iterate: a pair-free mass-`m` set must exist at conductor `2^s` for every `s`, but
capacity `2^{s−1} < m` eventually. Contradiction. ∎

This **subsumes** R544's `(4,2)` matching proof, R545's `(5,2)` Petersen proof, and closes the
`(8,2)` frontier cell (R546's 1.35·10⁹-configuration scan is now confirmation) — one argument,
no matchings, no enumeration. Killed uniformly at every mass: `j ∈ \{1, 2, m−2, m−1\}`, plus all
Lucas-alive cells, plus everything at `m ≤ 7` (B148).

## 3. The teleport, stated as a principle

> ### **Close the family of vanishing statements under the sheet split, and induct on the conductor.** The split turns one statement into two half-conductor components; the odd component is a pairing that a **domain has no room for** (zero-divisor kill + lower cells); the even component reproduces the family; the **antichain is the family's own `j = 1` case**; and termination is mass conservation against capacity halving. Nothing is counted, and no step depends on the mass.

This is the regular-local frame (B149–B151) acting on statements instead of matrices: the split
*is* the free basis of the monogenic quadratic step; descending coordinates is Gaussian
elimination over the tower; the banded category (R431) is the family's closure.

## 4. `j = 3`: the coupled system, its first kills, and the invariant `[P as marked]`

For `j = 3` the components are `E_3 = e_3(A) + ζ_he_1(A)e_2(B)` and
`O_3 = e_2(A)e_1(B) + ζ_he_3(B)`. Vanishing gives the **coupled system**

> `e_3(A) = −ζ_h\,e_1(A)e_2(B)`, `e_3(B) = −ζ_h^{−1}e_2(A)e_1(B)`,

whose branches: **either sheet empty** ⟹ same cell one level down (the induction); **small
sheet** ⟹ dead — `|B| ≤ 2` forces `e_2(A) = 0` (equation 2, `e_1(B) ≠ 0`), so `|A| ≤ 1` by §2,
so `m ≤ 3`, and the residual cases die on units `[P]`; **both sheets ≥ 3** ⟹ the multiplicative
invariant

> ### `e_3(A)e_3(B) = e_1e_2(A)·e_1e_2(B)` — i.e. `φ(A)φ(B) = 1` for `φ = e_1e_2/e_3`

— a unit-type equation coupling the sheets, with a Lucas mass-sieve (leading digits
`C(m_A,·), C(m_B,·)`) as the next tool. *The `j = 3` family is not yet closed; this is its exact
residual form.*

## 5. The R541–R545 theory is the split's odd coordinate

For `j = 4`: `O_4 = e_3(A)e_1(B) + ζ_he_1(A)e_3(B)`, so `O_4 = 0` is the **ratio equation**
`(e_3/e_1)(A) = −ζ_h(e_3/e_1)(B)` — R542's invariant `ρ` verbatim. In general `O_j` **is** the
move sum `S(j)` of R541/R543: the palindrome, the centre's half price, the reflection strata,
and the syzygy matchings are all shadows of the odd coordinate of this split. The theory built
bottom-up over five rounds is generated top-down by one identity.

## 6. The conductor-256 arena after this round

Remaining cells there: **interior `j ∈ [3, m−3]` with `\binom mj` even**, `m ≥ 8` — with `j = 3`
in the residual form of §4 and each further `j` carrying its own coupled system from §1's
components. The family-closure program (§3) is the route: identify the closure of these systems
under the split (the banded category) and run the conductor induction once for the whole family.

## 7. Fences

§1–§2 are proved outright (the identity also machine-checked, 1596/1596; the theorem needs no
computation). §4's "both sheets ≥ 3" branch is open — the stated system and invariant are exact
consequences, not a closure. §5 is an identification, not new theorems. The `(6,3)` finite
certificate (B148) remains the proof of that cell until `j = 3` closes uniformly. **The prize is
not proved.**

## 8. Next

**(a)** Close `j = 3`: the coupled system under a second split (sheets of sheets — the family
closure) plus the Lucas mass sieve on `φ(A)φ(B) = 1`; **(b)** the general-`j` closure: write the
banded family `F` = {all component systems reachable from single vanishings under §1} and find
its induction invariant; **(c)** then the assembly (B151's item 2) with whatever cells remain.
