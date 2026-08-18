# THE PRIZE — ROUND 318 (correction + computed): **317-D was wrong — both attack sides are already PROVED** (`2^{243.66}` at rung 1 for the list challenge, `2^{251.67}` `t=2` sets for MCA, `THE_ANSWERS.md` §3), so "attack the attack side" resolves to the one attack question that *is* open — **can the rung-2 family beat `2^{127}`?** — and that question now has an exact answer: **it cannot, and the ceiling is not `3.83` bits away but *exactly* the allowance.** The `3.83`-bit gap is measured to be `2^{3.8286} = 2^{127}/C(127,63)`, matching `\sqrt{πn/4} = 2^{3.8257}` to `0.003` bits — it is the **whole-cube/middle-layer ratio**, i.e. the Gaussian one-loop cost of antipodal symmetry — and **summing every layer of the cube gives `\sum_j C(127,j) = 2^{127}` on the nose**, so even discarding antipodal symmetry entirely the attack *ties* the allowance and never exceeds it; hence `ε^*|𝔽| = 2^{-128}\cdot2^{255} = 2^{127} = 2^{\#\text{antipodal pairs}}` is **the design sitting exactly on the construction's ceiling**, and the rung-2 attack and the given-field safety question are **the same question**, decided by the same `2^{28.63}`-node computation of 317-B

**2026-08-18.** Instruction: now attack the attack side.

---

## 0. The correction, first

**317-D said: "Half the prize is an attack. Every round from 111 to 316 has been on the safety side.
The instrument has only ever been pointed one way."** That is **wrong**, and the repo said so before
the round was written. `THE_ANSWERS.md` §3:

| challenge | answer | **attack side** | safety: structured | safety: all words |
|---|---|---|---|---|
| MCA | `125/256` | **[PROVED]**, `2^{251.67}` at `t=2` | [PROVED for all but `2^{-101.7}` of fields] (Thm 143-A); given field [RSD], margin **2.85 bits** | **[OPEN]** |
| list `m=1` | `126/256` | **[PROVED]**, `2^{243.66}` at `t=1` | inherited; given field [RSD], margin ~66 bits | **[OPEN]** |

Re-verified this round from scratch: `C(256,129)/256 = 2^{243.66}` and `C(256,128) = 2^{251.67}`,
both against the allowance `2^{127}`. **Both attack sides win by more than 116 bits.** And the
attack is monotone in `δ` (larger `δ` ⟹ lower agreement threshold ⟹ a superset list), so
"for all `δ > δ^*`" follows from the single rung. **The attack side is closed.**

What 317-D got right is only the reading of the challenge statement (two-sidedness, and `δ^*_𝒞`
per-code). The strategic conclusion drawn from it was not checked against `THE_ANSWERS.md`, and it
should have been.

---

## 1. So where is the attack question that *is* open?

One rung up. `δ^*_{\mathrm{MCA}} = 125/256` is claimed; the attack proves rung 1 and rung 2's
`t=2` set-count. The live question is the **safety** claim at rung 2 — which, stated as an attack,
is:

> **Can any family at rung 2 exceed `ε^*|𝔽| = 2^{127}`?**

If yes, the attack extends one rung, `δ^*` drops, and the published answer changes. If no, safety
holds there. **That is the only attack question left, and it is the same question as the safety
one.**

---

## 2. 318-A — the gap, measured exactly, and named

| quantity | value |
|---|---|
| crystal family at rung 2 (antipodally symmetric, middle layer) | `C(127,63) = 2^{123.1714}` |
| allowance `ε^*|𝔽| = 2^{-128}\cdot 2^{255}` | `2^{127}` |
| **gap** | `2^{127}/C(127,63) = 14.2074 = 2^{3.8286}` |
| `\sqrt{πn/4} = \sqrt{64π}` | `14.1796 = 2^{3.8257}` |

Agreement to **`0.003` bits** — so R111's availability law is exact, and the identification is:

> ### **318-A.** The `3.83`-bit gap **is the whole-cube/middle-layer ratio of a `127`-cube**, `2^{127}/\max_j C(127,j)` — the Gaussian one-loop factor of the central binomial, and therefore precisely **the cost of antipodal symmetry** (281-A/B force the vanishing sums to be antipodal, which pins the family to the middle layer).

### The layer table — and why widening does not save the attack

The obvious attack is to leave the middle layer. It does not work, and the reason is sharper than
"it is `3.83` bits":

| layers `63-d \dots 64+d` | cumulative |
|---|---|
| `d = 0` | `2^{124.17}` |
| `d = 1` | `2^{125.15}` |
| `d = 2` | `2^{125.70}` |
| `d = 4` | `2^{126.32}` |
| `d = 8` | `2^{126.83}` |
| `d = 11` | `2^{126.95}` |
| **all layers** | `\sum_j C(127,j) = 2^{127}` **exactly** |

> ### **318-B.** The rung-2 cube construction has a **hard ceiling of exactly `2^{127}`** — the allowance itself — attained only in the degenerate limit of taking *every* subset. So the attack does not merely fall `3.83` bits short of the target: **it can never reach it.** Discarding antipodal symmetry entirely buys `3.83` bits and lands on a tie, and the requirement is strict inequality.

---

## 3. 318-C — the design coincidence, stated exactly

`ε^* = 2^{-128}`, `|𝔽| ≈ 2^{255}`, so `ε^*|𝔽| = 2^{127}`; and `μ_{256}` has `128` antipodal pairs,
of which the construction's free cube is `127`-dimensional, of size `2^{127}`.

> ### **318-C.** `\;ε^*|𝔽| \;=\; 2^{127} \;=\; 2^{\#\text{free antipodal pairs}}.` **The prize's error target is set exactly at the ceiling of the rung-2 construction.** `THE_ANSWERS.md` already noted that `n = 256` is the last power of two with `δ^* = 1-ρ-3/n`, and that all the design edges "sit on this coincidence". This is that coincidence, written as an identity rather than a near-miss: the parameters were chosen so the construction ties and cannot pass.

That is why the residual has been `3.83 / 3.32 / 2.85` bits in three different accountings and has
never closed: **there is nothing on the other side of it.** The face is not narrow; it is a wall
whose height equals the target exactly.

---

## 4. 318-D — the loop closes

Chain the pieces the campaign already has:

```
attack at rung 2 needs a family  >  2^127
        |
        |  281-A/B: for n = 2^v, non-negative vanishing sums of roots of unity are
        |            ANTIPODALLY SYMMETRIC -- unconditional, in characteristic zero
        v
family is pinned to the middle layer:  C(127,63) = 2^123.17          (318-A)
        |
        |  and even the FULL cube is only 2^127, a tie                (318-B)
        v
in characteristic zero the rung-2 attack CANNOT succeed
        |
        |  281-C: the only escape is sparse p-divisibility -- i.e. a TERNARY RELATION
        |          in the relation lattice  (p, zeta - alpha)  of Z[zeta_256]
        v
decided by ONE certified enumeration:  2^28.63 nodes on a BKZ-40 basis   (317-B)
        |
        |  and heuristically empty with a 53-bit margin:  (3/4)^128 = 2^-53.12  (312-B)
        v
if empty  =>  the rung-2 attack fails  =>  delta*_MCA = 125/256 stands for that field
```

> ### **318-D.** The rung-2 **attack** and the given-field **safety** question are the same question, and one `2^{28.63}`-node computation answers both. Attacking the attack side does not open a second front — it walks back into the first one.

---

## 5. The frontier, re-ranked after the correction

| item | status |
|---|---|
| attack sides, both challenges | **PROVED** — closed |
| safety, structured, almost all fields | **PROVED** unconditionally (Thm 143-A, `≤2^{-101.7}` exceptional) |
| safety, structured, **given** field | [RSD] with `2.85` bits — and now **costed at `2^{28.63}` nodes** (317-B), with the proof-grade gap being the enumerator's arithmetic |
| **safety, ALL WORDS** | **[OPEN] — and it is now the only wall.** R135: any proof must extract `≈100` bits from the domain beyond its distance distribution. R139 localises it to one boundary lemma |

> **The single remaining obstruction is the all-words quantifier.** Everything else is proved,
> conditionally proved with a named condition, or reduced to a computation whose cost is now known.

---

## Fences

- **318-A/B/C are arithmetic**, recomputed this round from `comb`, not quoted. `2^{243.66}`,
  `2^{251.67}`, `C(127,63) = 2^{123.1714}`, `2^{127}/C(127,63) = 2^{3.8286}`,
  `\sqrt{64π} = 2^{3.8257}`, `\sum_j C(127,j) = 2^{127}`.
- **318-B's ceiling is a ceiling for *this* construction** — the antipodal/cube family. It says the
  cube cannot exceed its own cardinality. A family of a different shape is not excluded by it; what
  excludes those is 281-B, and only in characteristic zero.
- **318-D is a chain of existing results, not a new theorem.** Each link (281-A/B, 281-C, 317-B,
  312-B) carries its own fences, and 312-B is a heuristic count, not a bound.
- The correction in §0 is the substantive content of this round. 317-D's strategic claim was
  asserted without checking `THE_ANSWERS.md`, which contained the refutation.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** But the attack side is not where the work is, and now we know why with
an identity rather than an estimate: `ε^*|𝔽| = 2^{127} = 2^{\#\text{pairs}}` — **the prize's error
target was placed exactly on the ceiling of the attack, and the only wall left is the all-words
quantifier.**
