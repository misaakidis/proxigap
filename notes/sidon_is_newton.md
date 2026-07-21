# Correction 22: the level-2 zero is Newton's identities, not the coupling — and the banked Sidon theorem carries no arithmetic

*2026-07-21. Immediate self-correction to `coupling_leaks_at_level_3.md` §2, which read the exact
level-2 zero as "the field and domain terms fully account for level 2". **It is a general fact
about moment curves over any evaluation set**, verified on random sets. This also downgrades a
theorem banked earlier today.*

---

## 1. The level-2 zero is Newton, and it is universal

```
    a + b = c + d   and   a² + b² = c² + d²
      ⟹  2ab = (a+b)² − (a²+b²) = (c+d)² − (c²+d²) = 2cd
      ⟹  ab = cd   (char ≠ 2)
      ⟹  a,b and c,d are roots of the same quadratic  ⟹  {a,b} = {c,d}.  ∎
```

**Nothing about the evaluation set is used.** It is the `k = 2` case of the general fact that
**`k` elements are determined by their first `k` power sums** (Newton's identities, char `> k`).

**[VERIFIED]** on *random*, non-subgroup evaluation sets:

| `p` | random set size | `R_2` | trivial | excess |
|---|---|---|---|---|
| 97 | 8 | 120 | 120 | **0** |
| 193 | 16 | 496 | 496 | **0** |
| 257 | 16 | 496 | 496 | **0** |
| 1153 | 32 | 2016 | 2016 | **0** |

## 2. What this corrects

**In `coupling_leaks_at_level_3.md`:** "the coupling contributes exactly zero at level 2 — the
field and domain terms fully account for it" is **true but vacuous**. It is zero for *every*
evaluation set, so it says nothing about `μ_n`, the coupling, or the formula's completeness.

**And it downgrades a theorem banked this morning.** `sidon_Bm_propagation.md` records, as a
positive result upgrading a `[MEASURED]` claim: *"`P_w` is `B_2[1]` for **every** odd `p` and
**every** `w ≥ 2`"*. That is correct — and it holds for **any** evaluation set, by the argument
above. So it is a fact about moment curves, not about `μ_{2^v}`, and it carries **no arithmetic
information**. It should not be cited as a property of our domain.

*(This does not affect that note's main result — the `B_2[1] ⇏ B_m[f(m)]` refutation with matching
bounds — which stands.)*

## 3. Where the coupling question actually lives

The general fact gives the right frame:

```
    k elements, w constraints:
        w ≥ k   →  determined by Newton   →  excess ZERO, for any evaluation set
        w < k   →  underdetermined        →  excess possible, and it is arithmetic
```

- `R_2` at `w=2`: `k=2 ≤ w` — **zero by Newton, no information.**
- `R_3` at `w=2`: `k=3 > w` — **the first underdetermined case**, and where the coupling can
  first show itself. Measured excess is nonzero and shrinks with `p`.
- **The challenge**: `m = μn` elements against `w = γn` constraints, with `μ = γ + ρ`, so it is
  underdetermined by `ρn` — massively so.

> **So the corpus's `R_3` object was not an arbitrary starting point: it is the *smallest*
> underdetermined case, the first place the coupling can leak at all.** That retroactively
> justifies the original programme's choice of target, and it means the "circle closing" of the
> previous note survives — just for a better reason than I gave.

## 4. Net

- **[VERIFIED]** the level-2 excess is zero for *any* evaluation set — it is Newton's identities,
  not the coupling. My reading in the previous note was wrong.
- **The banked `P_w` is `B_2[1]` theorem is universal**, hence carries no arithmetic information
  about `μ_n`; do not cite it as a domain property. (The `B_2[1] ⇏ B_m` refutation it accompanies
  is unaffected.)
- **Correct frame:** excess is identically zero when `w ≥ k` and arithmetic only when `w < k`.
  `R_3` at `w=2` is the **smallest underdetermined case** — which is exactly why it was the right
  first object, and why the coupling question genuinely begins there.
