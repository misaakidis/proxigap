# PRIZE ROUND 513 — the mechanism, cleanly: **the gap telescopes between two corners**

**2026-08-25. Consolidation; no new cases — the recent case-work re-read as one law.** The
elegant chain the intuition keeps pointing at is now visible in the data and the eliminations.
It has one law, two edges, and one rigidity — everything else the program produced is an
instance.

---

## 0. The one law

> ### **Gap telescoping.** A witness is a locator with a **gap** (rung = gap + 1). The fold **preserves the gap and halves the mass**: the channel conditions, coupled by one nonvanishing resultant, transfer the entire gap onto the shared half-length locator, and the certificate rides along as its next coefficient — *the same problem, one level down, smaller by half.* Iterating, every witness telescopes until its mass meets its gap — **a corner** — and corners are rigid.

The per-rung rigidity is a single determinant: `\mathrm{Res}(A_U, B_U) = ±∏(u_i + u_j) ≠ 0` —
the **pair-free theorem**, i.e. the strong antichain ("minimal vanishing sums are antipodal
pairs"), i.e. the domain's refusal of accidental relations. *All rungs are rigid because the same
resultant is nonzero at every rung.* No counting anywhere: the descent is linear algebra whose
determinant is a theorem.

## 1. The two corners (the two proved edges)

| corner | configuration | rigidity statement | value |
|---|---|---|---|
| **root corner** (all mass paired; mass = gap + 1) | `V = X^a + c` ⟹ **a coset** `t·μ_a` | the corner theorem (B113): maximal gap ⟹ coset | a **torsor coordinate** `±t^a` |
| **horizon corner** (all mass unpaired) | pair-free support with a gap | the **vanishing-sum theorem**: the family is **empty** | none |

Both edges are proved, parametrically, for every length and rung. And the teleport is two-way, as
the intuition demanded: **carry ≤ rung teleports to the root corner** (the gap descends intact —
absorbed, values = torsor coordinates through units); **carry > rung teleports to the horizon
corner** (the pair-free rigidity thins it level by level — boundary dust). The measured record is
this law's trace: absorption exact wherever carry ≤ rung; the leak thin (512 of 101,888) exactly
where carry first exceeds rung; the top stratum empty.

## 2. The chain, in five lines

> **(1)** A lie is a gapped locator on the tree. `[P]`
> **(2)** The fold preserves the gap and halves the mass; rigidity per rung is one resultant,
> nonzero by the antichain. `[P at the computed strata; the general elimination is the same three
> lines]`
> **(3)** Telescoping ends at the corners: root corner ⟹ coset ⟹ torsor value; horizon corner ⟹
> empty. `[P]`
> **(4)** Carry-heavy strata drift to the horizon corner and are digested by iteration — the
> boundary dust. `[the one remaining piece]`
> **(5)** The census is the corner ladder: `δ^* = 1 − ρ − a^*/n`, two-sided because building and
> verifying run the **same telescope from the two ends** — the builder lifts a coset through
> units, the verifier strips units to a coset, and they meet at every rung by the uniqueness of
> the descent. `[P given (2) general + (4)]`

## 3. Where every named tool sits (nothing floats)

- **Pell** — the channel coupling `A² − yB² = V_{Ū}`: its coprimality *is* the per-rung
  determinant.
- **Pascal** — the alive bits `\binom{m−1}d, \binom{m−2}{d−1}`: the binomial transform between
  the protocol's basis and the digit basis; which pencils live.
- **Ideal lattice / primes** — the chain `(u^K)`: depth is one number; cancellation costs parity;
  coset extremals (B96/B97) — the indicator-side twin of gap rigidity (B113's duality).
- **Isometry / symmetries** — values transport by units (grain); the two corners' value sets are
  torsors; "a smooth domain can only collide with itself."
- **Merkle build/verify** — the two evaluation orders of the telescope; rigidity at every rung =
  the resultant at every rung; they meet because the descent is unique.

## 4. What remains, in the law's own terms

1. **Step (2) general**: the gap-descent elimination written once for all `(a, u ≤ a)` — the same
   three lines with the Sylvester structure; the computed cases are its instances. `[mechanical]`
2. **Step (4)**: the horizon-side telescoping — carry-heavy strata thin under iteration by the
   same pair-free rigidity that empties the horizon corner. This is the *one* remaining
   mathematical statement, and it is the mirror image of step (2): the same elimination read
   toward the other corner. `[the piece]`
3. The base ladder arithmetic and the write-outs, as scoped.

## Fences

§0–§1 restate proved results (the eliminations, the corner theorem, the vanishing-sum theorem)
as one law; the *generality* of step (2) beyond the computed strata is mechanical but unwritten;
step (4) is open, with the measured thinness as its trace, not its proof. **The prize is not
proved** — but the chain now has the shape the intuition demanded: one law, two corners, one
rigidity, no counting.
