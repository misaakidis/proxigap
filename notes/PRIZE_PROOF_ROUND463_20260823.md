# PRIZE ROUND 463 — the two telescopes, per rung: building from the horizon, verifying from the root

**2026-08-23. Analytical + confirming computation.** Consolidates the per-rung structure into the
two telescopes the tree offers — one for each direction of travel — and pins what each leaves open.

---

## 1. Verifying: the root-side telescope `[P + M]`

Define the **free level image** `J_i(M, p) := #\{e_i(P) : P ⊆ μ_M, |P| = p\}` (no condition — the
census's "free" building block). On the minimal (antipodal) stratum of a rung-2 problem,
`e_{j+1}(T) = ±e_{(j+1)/2}(T̄)`, so

> ### `I(N, j) ⊇ J_{(j+1)/2}(N/2, m/2) ⊇ J_{(j+1)/4}(N/4, m/4) ⊇ ⋯ ⊇ J_1 = \text{subset sums}`,

the index halving with the level, for `v₂(j+1)` steps — **the full tower exactly at the crystal
pencil** `j^* = 2^ℓ − 1`, which is why that pencil is the root certificate (R447).

`[M]` computed exactly, and it lands on measured values:

| level | `J` | value | matches |
|---|---|---|---|
| `μ_4` | `J_1(4,1)` | **4** | bottom of the chain |
| `μ_8` | `J_2(8,3)` | **20** | = the measured `t=0` image at `n = 16`, `j = 3` |
| `μ_16` | `J_4(16,7)` | **2004** | = the measured `t=0` image at `n = 32`, `j = 7` |

and the containment is exact: all 20 index-doubled values of `J_2(8,3)` lie in `J_4(16,7)` up to
sign (20/20). **The telescope is a genuine nested chain, not an analogy.**

Note the fraction of the crystal *falls* with size: `20/56 = 36%` at `n = 16`,
`2004/11440 = 17.5%` at `n = 32`. So the minimal stratum is a shrinking part of the budget — the
census's growth (R453's drift) is entirely in the **non-minimal** strata, consistent with the
measured split (2004 of 15900 = 13% at `n = 32`).

## 2. Building: the horizon-side telescope `[P]`

The family count runs the other way — halving the **level** and paying a sibling count per step
(R454):
> `F(N) = Σ_t C(h − p_t, 2t)·2^{2t}·F_t(N/2) + (\text{non-nested terms})`,

exact at `t = 0` (the crystal) and `t = 1` (`180 × 392 = 70560`, measured on the nose). Here the
*index* structure is carried along unchanged while the *level* halves — the mirror image of §1.

> **Two telescopes, two directions:** *building* halves the level and pays siblings (the prover's
> free enumeration); *verifying* halves the index **and** the level and pays increments (the
> verifier's resolution). They meet at the rung, which is why the rung is the one integer that
> appears in every guise.

## 3. What each telescope leaves open

| telescope | proved | open |
|---|---|---|
| root-side (image) | the nested chain, its bottom (`J_1` = subset sums = the ternary count), and its top two links measured exactly | the **increments** `J_i(M)/J_{i/2}(M/2)` (measured `5`, then `100`), and the non-minimal strata |
| horizon-side (family) | `t = 0, 1` exactly; the width law for the rest | the sibling-weighted terms `F_t` for `t ≥ 2` |

And the two open columns are the *same* object seen from the two ends: the non-minimal strata of §1
are precisely the sibling-weighted terms of §2. **The census is the product of the root-side
increments, weighted by the horizon-side sibling counts** — so a bound on either column suffices,
and R457 showed the sibling multiplicity collapses totally on the square strata.

## 4. The synthesis, per rung

```
rung a, level N:
   image  =  J_{(j+a−1)/2}(N/2)                    [minimal stratum: telescopes to subset sums]
           + (level-down image, a−1 vanishings)     [square stratum: sibling-free — R457]
           + Σ_{t > a−2} (wide strata)              [the only open term]
   family =  Σ_t (sibling count) · F_t(N/2)         [horizon-side, exact at t ≤ 1]
```

Every term but one is now either proved exactly or telescoped to a classical count (subset sums of
roots of unity). The remaining term is the wide strata, and R462 says its certificates are built
solely from **cross-cell pairs weighted by pairwise sums** — the invariant that vanishes exactly on
cells.

## 5. Owed

(i) The increment bound `J_i(M) ≤ ϕ·J_{i/2}(M/2)` with `ϕ` polynomial — this alone would close the
minimal-stratum chain in closed form; (ii) the wide-stratum term (unchanged); (iii) `J_8(32,15)` at
the next level, to see whether the increments square (measured `5`, `100`; if they square, the
minimal stratum stays a shrinking fraction of the crystal and the whole budget rests on the wide
strata).

## Fences

§1 is proved with its chain computed exactly and its containment verified; §2's `t ≤ 1` terms are
exact and the rest is the width law. §3–§4 are bookkeeping. **The prize is not proved** — one term
of §4 remains, and it is the same term as in R457.
