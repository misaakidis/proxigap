# Correction 18: the open window is ~3× wider than stated — both ends were wrong

*2026-07-21. Continuation of Correction 17. Having found the low end misstated, I checked the high
end and found the same problem there. **The corpus has been quoting `(1/log n, 1/8)`, width factor
2.5; the honest window is `(H/log₂p, √ρ−ρ)`, width factor 6–8.** The consequence is a concrete
near-term milestone the corpus currently believes is already achieved.*

---

## 1. The high end: the `γ ≳ 1/8` row is vacuous

`THE_RESIDUE.md` §1 lists:

> `γ ≳ 1/8` (one octave past Johnson) — **PROVED conditional on `ε = poly(n)`** — Delsarte LP,
> certified dual, `2n−2` exactly.

But `eps_polynomial_attack.md` established **[THM]** that `ε = poly(n) ⟺ Λ_max = poly(n)`. So that
row is *conditional on the residue itself*. **It is vacuous as a partial result** and should not be
counted as covering any territory.

What is proved **unconditionally** is Johnson:

```
    δ < 1 − √ρ    ⟺    γ > √ρ − ρ
```

| `ρ` | Johnson threshold `√ρ − ρ` |
|---|---|
| 1/2 | **0.2071** |
| 1/4 | **0.2500** |
| 1/8 | **0.2286** |
| 1/16 | 0.1875 |

## 2. The honest window

Combining with Correction 17's low end (`H/log₂p` at `p < n²`), at deployed parameters
`p = 2^31, n = 2^20`:

| `ρ` | honest window | width | corpus's stated window | width |
|---|---|---|---|---|
| 1/2 | `(0.0323, 0.2071)` | **6.4×** | `(0.05, 0.125)` | 2.5× |
| 1/4 | `(0.0323, 0.2500)` | **7.8×** | " | " |
| 1/8 | `(0.0323, 0.2286)` | **7.1×** | " | " |

> **The open problem is roughly three times wider than the corpus has been claiming**, and the
> error is in both directions: the low end is lower (field-limited saturation, not `1/log n`) and
> the high end is higher (Johnson, not the vacuous LP row).

Note the low end is **provably false**, not merely conjectural: for `γ < H/log₂p`,
`log₂A = n(H − γlog₂p) > 0` grows linearly in `n`, so `A` is exponential and `Λ_max ≥ A` by
pigeonhole.

## 3. The consequence: a concrete near-term milestone

> **⚠ CALIBRATED (Correction 19, `milestone_calibrated.md`): this milestone is NOT modest.** No
> unconditional improvement on Johnson is known for **any** specific RS evaluation set —
> folded/PV codes are a different code, and the generic-RS results have the wrong quantifier. So
> beating Johnson for `μ_n` would be the first such result, period. It is more modest than (R★)
> and still major. **Its real value is as a filter:** test any candidate mechanism just below
> `√ρ − ρ` first, where `B = 4` and conditions are most favourable; failure there means it cannot
> reach `γ ≈ 0.032`, where `B = 16`.

The strip

```
    γ ∈ ( 1/8 ,  √ρ − ρ )   ≈   (0.125, 0.207)  at ρ = 1/2
```

is **unconditionally open**, and the corpus believes it is covered. By monotonicity
(`Λ_max(m,w+1) ≤ Λ_max(m,w)`), proving (R) at any single `γ` gives everything above it. So:

> **Milestone: beat Johnson unconditionally by *any* margin.** An unconditional bound at, say,
> `γ = 0.20` for `ρ = 1/2` would be the first crack in a threshold that has stood since
> Guruswami–Sudan, and it sits in territory the corpus wrongly considers already handled.

This is far more modest than the residue (`γ ≍ 0.032`) and is the natural first target. It also
gives a clean way to test any candidate mechanism cheaply: *does it beat `√ρ − ρ` by anything at
all?*

## 4. Why this matters beyond bookkeeping

The corpus's self-assessment has been distorted in a specific direction: **a conditional result
whose condition was later proved equivalent to the goal was left in the "proved" column**, which
made the remaining gap look smaller and the LP look more valuable than it is. Combined with
Correction 17, the effect was to under-report the open region by ~3×.

This is the same failure mode as the session's other corrections — a claim whose scope was not
re-checked after a later result changed its status. The `ε = poly` equivalence was proved *today*;
the window table was not updated to reflect it until now.

## 5. Net

- **[VERIFIED]** honest window `(H/log₂p, √ρ−ρ)` ≈ `(0.032, 0.21)` at deployed parameters — width
  6–8×, against the corpus's stated 2.5×.
- The `γ ≳ 1/8` Delsarte row is **vacuous** (conditional on a statement proved equivalent to the
  goal) and must not be counted as coverage.
- The low end is **provably false** by pigeonhole, not conjecturally so.
- **Near-term milestone: beat Johnson `√ρ − ρ` unconditionally by any margin.** Modest, well-posed,
  and in territory the corpus wrongly believes is covered.
