# PRIZE ROUND 541 — the move at the horizon: the kernel is **dihedral**, and M4's "level-down ties" are the other tree's symmetries

**2026-08-26. Rigidity lens, no counting.** Following R254's thread rather than the vanishing-sums
one. The single-cell move is written exactly over `ℤ[ζ_n]`, its kernel is measured exhaustively at
the horizon, and the one stratum that is *not* a rotation is identified in closed form — as the
**reflection** symmetry of the horizon tree. Verification is `experiments/r541_horizon_move_kernel.py`.

---

## 1. The move law, over `ℤ[ζ]` and not just mod 2 `[P; verified 127,232/127,232]`

Flipping a support `B ⊆ T` to antipodes factors the locator, since
`E_{T^δ}(z) = E_{T∖B}(z)·E_B(−z)` while `E_T(z) = E_{T∖B}(z)·E_B(z)`:

> ### `e_j(T^δ) − e_j(T) = −2·Σ_{i\ \mathrm{odd}} (−1)^i·e_i(B)·e_{j−i}(T∖B)`

This is item 39's kernel functional law with the factor `2` and the signs restored — the integral
form, of which item 39 is the mod-2 shadow. At `|B| = 1` it is
`Δ_j = −2α·e_{j−1}(T∖α)`, checked exactly on every `(T, α, j)` with `T` pair-free at
`n = 16`, `m = 4,5,6`.

**Two immediate consequences.**

- **Every move costs at least `h`.** `v_𝔮(Δ_j) = h + v_𝔮(e_{j−1}(T∖α))`, since `v_𝔮(2) = h` and `α`
  is a unit. On alive pencils the certificate is a `𝔮`-**unit** (item 15′), so a move *never* moves
  the leading digit — only digits at depth `≥ h`. **The horizon cannot see any move**; item 35's
  "signs cost `h` digits", made one-sided and quantitative.
- **Single-move forcing is the horizon corner.** `Δ_j = 0 ⟺ e_{j−1}(T∖α) = 0`: the same statement,
  one size and one index down. Base cases proved outright — `j = 1` gives `e_0 = 1 ≠ 0`; `j = 2`
  gives `e_1` of a pair-free set, nonzero by the antichain. `[M]` **0 invisible single moves in
  72,576** cases at `j = 1,2,3`. *The two open items are one; that is a reduction, not a rephrasing.*

## 2. The exact kernel — and where "collisions = symmetries" fails `[M exhaustive, n = 16]`

Which sign-supports leave `e_j` exactly unchanged:

| `(m, j)` | invisible supports by `|B|` |
|---|---|
| (4,2) | `{0: 1120, 4: 1120}` — `∅` and the global involution |
| (4,3) | `{0: 1120}` — involution not invisible (`j` odd) |
| (5,2) / (5,3) | `{0: 1792, 5: 1792}` / `{0: 1792}` |
| **(6,3)** | `{0: 1792, ` **`4: 960`** `}` — **960 extra** |

The 960 are not degenerate: `e_3(T) ≠ 0` for every one of them. So at `(6,3)` the kernel is strictly
larger than the rotation group — the naive forcing statement is **false**.

## 3. The extra stratum, in closed form: it is the **reflection** stratum `[P; verified necessary and sufficient, 0 errors / 26,880]`

Specializing §1 at `|B| = 4`, `T∖B = \{α, β\}` gives invisibility ⟺ `e_1(B)·αβ + e_3(B) = 0`.
Now suppose `B` is **reflection-closed** with axis `ν = ζ^v` (i.e. `B = ν/B`, the Joukowski cells of
item 34). Then two facts drop out:

> `σ_{−1}(e_1(B)) = e_1(B)/ν`  and  `e_4(B) = ν²` (the four addresses pair up to `2v`).

Reciprocity on `B` (`e_3(B) = e_4(B)·σ_{−1}(e_1(B))`) turns the condition into
`e_1(B)·(αβ + ν) = 0`, and **`e_1(B) ≠ 0` for pair-free `B` by the antichain**, so the factor
cancels:

> ### **A move is invisible ⟺ `B` is reflection-closed with axis `ν`, and the unflipped pair satisfies `αβ = −ν`, i.e. `a + b ≡ v + h (mod n)`.**

`[M]` over all 26,880 `(T, B)` at `(m,j,|B|) = (6,3,4)`: **960 invisible & predicted, 0 invisible
not predicted, 0 predicted not invisible.** Reflection-closure alone is not enough — 6,912 of the
26,880 supports are reflection-closed (25.7 %) and only 960 are in the kernel; the axis must be
tied to the unflipped pair.

## 4. What this settles

**The forcing holds — for the dihedral group.** Item 34 says *"the dihedral group is both trees
jointly"*: the root tree contributes rotations (grain, item 27) and the global involution; the
horizon tree contributes the reflections `α ↦ ν/α`. Measured here:

> ### collisions = **rotations ∪ global involution ∪ reflection strata**, and nothing else at the tested cell.

So **M4's "collisions = symmetries × level-down ties" has its ties identified**: the ties are the
*other tree's symmetries*, not a separate arithmetic phenomenon. This also re-derives B70's reality
condition from the move side — the twisted-reality relation
`αβ·e_1(B) + e_4(B)·σ_{−1}(e_1(B)) = 0` is exactly what reflection-closure solves, which is why B70
found the fixed point "pays in dimension, half of it": the `(−1)`-eigenspace of the twisted
conjugation has `ℚ`-dimension `φ(n)/2`, and the reflection strata populate it.

**(E2) / Kronecker is untouched and now better placed.** It says *neutral at every place ⟹ rotation*.
The reflection solutions are not neutral moves; they are exact cancellations between two terms of §1.
The product formula is not violated — it simply does not see them, because the second symmetry lives
at the *other* place. **Binding needs both trees, and that is a statement about the CM pair, not a
census.**

## 5. Fences

§1 is proved and verified. §2 is exhaustive at `n = 16` only, and only for `(m,j)` in the table.
**§3's characterization is proved in the stated cell and verified there; the general `(m, j, |B|)`
case has more terms in §1's sum and is not covered** — at larger `|B|` the odd-index terms
`e_3(B), e_5(B), …` enter and the two-term cancellation that makes §3 clean is no longer available
(the same boundary R539 found at `t = 3`). §4's "and nothing else" is a statement about the tested
cell, not a theorem. **The prize is not proved.**

## 6. Next

The reflection axis is the free parameter. `B = ν/B` up to a monomial twist means the locator is
self-reciprocal, i.e. its coefficients lie in the **real subfield `ℚ(ζ_n)⁺`** (item 34) — and at the
deployed conductor `ℚ(ζ_{256})⁺` has **class number 1** (Miller), which R523 already used for ★.
If the twist `ν` can be pinned against the unflipped part, the reflection stratum becomes a
statement about a real cyclotomic field whose arithmetic the program already has.
