# Seed sizes at the maximal fibre: the decomposition is a reduction, and where it stops

*2026-07-21. Tests whether the seed decomposition (`seed_formula_lattice_gas.md`) is an actual
reduction or merely a restatement. Answer: **a reduction at the small-seed end, measured, with a
large enrichment factor** — and an explicit tradeoff that leaves the pure-gas term exactly where
it was. All numerics at `w = 2` (the degenerate corner); the *structure* is `w`-general because
the seed formula is.*

---

## 1. The measurement

Seed size `s` = number of elements of `M` lying in non-full `μ_{d₀}`-blocks (`s = 0` ⟺ condensate;
`s = m` ⟺ no full block at all). Exact enumeration:

| case | at the maximal fibre | globally | enrichment |
|---|---|---|---|
| `n=32, m=4, p=193` | `s=0`: **8/8 = 100%** | `s=0`: **0.0%** | total |
| `n=32, m=6, p=1153` | `s=2`: **7/11 = 64%**, `s=6`: 4/11 | `s=2`: **0.3%**, `s=6`: 99.7% | **≈ 210×** |
| `n=16, m=8, p=97` | `s=4`: **4/8 = 50%**, `s=8`: 4/8 | `s=4`: 15.3%, `s=8`: 84.7% | ≈ 3.3× |

**[MEASURED] The maximum is attained by configurations with anomalously small seeds** — i.e. by
configurations containing full blocks — which are globally rare to the point of being a rounding
error (`0.0%`, `0.3%`).

## 2. Why this is a genuine reduction — and exactly how far it goes

The seed formula is exact:

```
    G(z)  =  Σ_{seeds S : p(S)=z}  C( B − t(S),  (m−|S|)/d₀ )        [THM]
```

so `Λ_max` decomposes by seed size, with an explicit **tradeoff**:

| seed size | how many seeds | completions each | contribution |
|---|---|---|---|
| `s = 0` | one (the empty seed) | `C(B, m/d₀) = Λ₀` | the **condensate**, `O(1)` at constant `γ` |
| `s` small | `≤ C(n,s) ≈ n^s` — **few** | large (`m−s` still big) | **poly, if `s = O(1)`** |
| `s = m` | `≈ C(n,m)` — **all of them** | `C(B−t, 0) = 1` — unique | the **gas** |

The small-`s` end is genuinely tractable: at most `n^s` seeds, each completing in `≤ Λ₀ = O(1)`
ways, so that end contributes `≤ n^{s}·Λ₀` — **polynomial whenever the seed size is `O(1)`**. And
the measurement says the maximum lives at that end.

**Where it stops, stated plainly.** The `s = m` term — subsets containing *no* full block — has
completion count exactly `1`, so its contribution to `G(z)` is simply the number of full-seed
configurations hitting `z`. That is the gas, verbatim, and the decomposition says nothing about
it. In the `m=6` case it is still `4/11` of the maximum.

> **So: the decomposition converts `Λ_max` into (a tractable small-seed part) + (the gas), where
> the gas is what it always was. It is a reduction in the sense that the condensate-like part is
> now explicitly bounded and the residue is isolated at `s = m` — not in the sense that the
> residue got smaller.**

This is the two-fluid split again, but with the interpolating strata (`0 < s < m`) enumerated and
bounded rather than lumped into "gas". That is a real sharpening of `THE_RESIDUE.md` §3: the gas
is not the whole non-condensate; it is precisely the **no-full-block** stratum.

## 3. The sharpened residue

```
    (R)   ⟺   #{ M ⊆ μ_n : |M| = m,  M contains no full μ_{d₀}-coset,  E_w(M) = z }  ≤  poly(n)
                                                                            uniformly in m, z.
```

Equivalently: **(R) is (R) restricted to full-seed (block-free) configurations.** Everything with
a full block is now accounted for by the coset counting. This is a *cleaner* statement than the
original — the condensate and every intermediate stratum are discharged — but it is not weaker:
the block-free stratum is `99.7%` of all configurations, so no counting slack has been gained.

## 4. Honest scope

- All numerics are `w = 2`, `n ≤ 32`, and the challenge regime is unreachable by enumeration
  (`THE_RESIDUE.md` §7). The **structure** transfers because the seed formula is `w`-general
  **[THM]**; the **enrichment factors** do not.
- Small absolute counts (`7 vs 4` at `m=6`) mean the *ratios* are indicative, not precise. The
  `m=4` case (`8/8` condensate vs `0.0%` global) is the one that is unambiguous.
- This does **not** contradict `PROOF_STRATEGY.md` §2 (the recursion-class closure). Bounding the
  `s = m` stratum by recursion would still reproduce the trivial count; the gain here is that the
  strata *below* `s = m` no longer need a recursion at all — they are coset counts.

## 5. Net

- **[MEASURED]** the maximum is enriched in small seeds by up to `≈210×`; the condensate is `0.0%`
  of configurations and `100%` of the `m=4` maximum.
- **[THM, w-general]** the seed formula bounds every stratum `s < m` by `n^s·Λ₀`, polynomial for
  `s = O(1)`.
- **[Reformulation]** the residue is exactly the **block-free stratum** `s = m` — a cleaner and
  more specific statement than "the gas", with the same difficulty.
