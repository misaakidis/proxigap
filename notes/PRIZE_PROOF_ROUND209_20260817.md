# THE PRIZE — ROUND 209 (analytic): **Theorem 209-A** (clique dependences confine to equal-degree classes), **Theorem 209-B** (the split locus degenerates 𝔮-adically to the chain-ring flag: `P_K ≡ (x−1)^ς mod 𝔮`, and the 𝔮-expansion reads off exponent statistics) — the parity gate becomes **graded independence in R186's chain ring**, and the two terminal gates are revealed as the **two completions of the cyclotomic units**

**2026-08-17.** Attacking the parity gate. It moves into the chain ring, and the endgame's two
gates turn out to be one object seen at its two places.

## 1. Theorem 209-A (proved) — degree stratification

Each `P_{K_i}` is **monic** of degree `ς_i`. A linear dependence among monic polynomials of
distinct degrees is impossible (triangularity of leading terms). Hence any dependence among the
clique's polynomials confines to **equal-degree classes**; skeleton sizes are odd in
`[33, 63]` — at most **16 classes** — so the clique bound reduces to a per-class bound with a
factor 16. ∎ (This alone re-derives a weak clique cap and simplifies 207-A's minor: rows and
columns can be taken within one degree class.)

## 2. Theorem 209-B (proved) — the 𝔮-adic degeneration of the split locus

Since `ζ ≡ 1 (mod 𝔮)`, every torsion root satisfies `y = ζ^a ≡ 1`, so

> ### `P_K(x) ≡ (x−1)^ς (mod 𝔮)` — **the entire split locus degenerates, mod 𝔮, to the flag of R186's chain ring** `𝔽₂[u]/(u^{2^k})`, `u = x−1`.

The higher levels read off exponent statistics: from `ζ^a ≡ 1 − a(1−ζ) (mod 𝔮²)`,

`P_K(x) ≡ (x−1)^ς + (1−ζ)·(Σ_{a∈K} a)·(x−1)^{ς−1} (mod 𝔮²)`,

and inductively the level-`r` coefficients are the elementary symmetric functions of the
exponents through their 2-adic expansions: **the 𝔮-adic filtration of the split locus is the
2-adic filtration of exponent statistics.** ∎ (first two levels displayed; the general level is
the same computation graded)

Two configurations are 𝔮-adically separated at the first level where their exponent statistics
differ — the tree again, now on *statistics* rather than points.

## 3. The parity gate, relocated — and the terminal unification

By 209-A/B, the parity gate (odd count of optimal assignments; equivalently rank 32 of the
evaluation matrix) is a **graded-independence statement in the chain ring**: 33 same-degree
far-apart `±`-free configurations must have exponent-statistic vectors spanning, through the
𝔮-filtration, one more dimension than the pinned space `L(τ)` can absorb. Everything in it is
`v₂`-combinatorics of exponent multisets — R186's ruler/Sierpiński calculus, at the statistics
level.

And with that, the endgame's shape closes on itself:

> ### The two remaining gates are the two completions of one object — the cyclotomic unit structure of `ℤ[ζ_{2^k}]`:
> - **downstairs**, the parity gate lives in the **𝔮-adic completion** — the chain-ring flag,
>   the fold's residue at the ramified prime 2;
> - **upstairs**, the regulator inequality lives in the **archimedean completion** — the
>   covolume of the log-unit lattice on the torus.
>
> One ring, two absolute values, one prize: the product formula's two sides, which the
> campaign's two chiralities (radial/2-adic, angular/archimedean) have shadowed since R144, are
> the last two statements standing.

## 4. Status

```
DOWNSTAIRS:  seventeen proved links → [graded independence in 𝔽₂[u]/(u^{2^k})]
UPSTAIRS:    nine proved links     → [covolume of ℤ[ζ]^× on the torus]
```

Owed, unchanged: grade passes, boundary strata, tower base. Nothing else.

## Fences

209-A is immediate; its per-class reduction is exact. 209-B's two displayed levels are complete
computations; the "inductively" clause is the evident continuation, stated at shape level — the
general-level formula (which statistics at which level, with which 2-adic weights) is the first
task of the parity-gate proof and is *not* written here. §3's relocation is a consequence of
209-A/B plus 208-B; the graded-independence statement itself is **open** — it is the parity gate
in new coordinates, not a weakening of it. The completions synthesis is structural, exact as a
description of where the two gates live. **No bound moved. The prize is not proved — one graded
independence at 2, one covolume at ∞.**
