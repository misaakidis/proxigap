# Remaining Formula 11 gate: bound `#{w : Surv ≠ ∅}`

**Date:** 2026-07-26
**Status:** `|Surv| = O(1)` closed (Theorem S₁₆); **correction** to the `|W|` gate.
**Depends on:** `formula11_Surv_affine.md`

---

## Decomposition

```text
Exc(n,p) = O(n²) + Σ_{w : Surv(w) ≠ ∅} Θ(|Surv|) ≤ O(n²) + 16 · #W⁺,
```

where `W⁺ = {{U,V} ⊂ Sym³(μ_{n/2}) : ΣU=ΣV, U≠V, im L_U ∩ im L_V ≠ ∅}`.

Conj:SA on this route ⇔ `#W⁺ = O(n³)` (and `O(n²)` would be comfortable).

---

## Correction: raw `|W|` is too big

Let `W` be **all** sum-collisions in `μ_m` (`m = n/2`), ignoring the Surv condition.

| n | m | p (sample) | `|W|` | `|W|/m³` | birthday `M²/(2p)` |
|---|---|---|---|---|---|
| 16 | 8 | 337 | 48 | 0.09 | ~30 |
| 32 | 16 | 1217 | 528 | 0.13 | ~450 |
| 64 | 32 | 4481 | 5792 | 0.18 | ~3600 |
| 64 | 32 | 4993 | 11136 | 0.34 | ~3600 |

Birthday: `M ≈ m³/6`, `|W| ≪ M²/p ≤ O(m⁴)` at `p ≥ 4m²`. Then `16|W| = O(m⁴) = O(n⁴)` —
**does not close Conj:SA**.  Earlier drafts that treated `|W| = O(n²)` as the gate were wrong about
the object: the measured `Θ(n)` counts were `|W⁺|` (lift-derived), not `|W|`.

---

## The right object: `W⁺`

`W⁺` is the set of sum-collisions whose signed-sum images meet:
```text
im L_U ∩ im L_V ≠ ∅  ⟺  Surv(U,V) ≠ ∅.
```

**Measured** (lift-derived census = `|W⁺|` on the image of branch-(ii) collisions):

| n | `|W⁺|` | `|W⁺|/n` | `#` translation orbits on `ℤ/m` |
|---|---|---|---|
| 16 | 8 | 0.5 | 1 |
| 32 | 16–32 | 0.5–1 | 1–2 |
| 64 | 32–64 | 0.5–1 | 1–2 |

So `|W⁺|/n ∈ {1/2, 1}`, and `W⁺` is a union of full translation orbits of size `m = n/2` with
`#orbits ∈ {1,2}`.

> **Conjecture W⁺.** `|W⁺| = O(n²)` for window primes (measured: `|W⁺| ≤ n`).
> **Conjecture W⁺′ (strong).** `#` of translation orbits of `W⁺` is `O(1)`.

---

## Why Surv≠∅ is restrictive

Equal sum `Σ U = Σ V` alone is the birthday count `O(m⁴)`.  Intersecting `im L` adds four-to-eight
archimedean / character-sum constraints (the L² quartics share a root).  Empirically this kills all
but `O(n)` pairs — a factor `m³` reduction.

Algebraic form: `W⁺` nonempty ⇒ the quartics `Q_U, Q_V` (same `e₁`) have `gcd` of positive degree
⇒ the resultant in `(e₂,e₃,f₂,f₃)` vanishes.  That resultant is a hypersurface condition on top of
`e₁(U)=e₁(V)`, cutting `W` down to `W⁺`.

---

## Attack options for `W⁺`

1. **Resultant hypersurface.** Impose `Res_w(Q_U, Q_V) = 0` with `e₁(U)=e₁(V)` and count
   solutions in `Sym³(μ_m)²` — a complete-intersection / Bézout count on the torus.
2. **Translation + orbit.** Prove the stabilizer lemma (orbits of size `m`) and bound the number of
   orbits by inspecting representatives with `0 ∈ supp(U)`.
3. **One signed-sum equation.** `∃ ε,δ` with `Σ ε_i √U_i = Σ δ_j √V_j` and `Σ U = Σ V` is two
   equations on six μ_m-variables (plus squares), Fourier-boundable.

---

## Net status of Formula 11 route

| piece | status |
|---|---|
| Branch `(i)` `A²=B²` | **[THM]** `O(n²)` via `Z₃ ≤ n²` |
| `|Surv| ≤ 16` on `W⁺` | **[THM]** S₁₆ |
| `#W⁺ = O(n³)` | **OPEN** (measured `≤ n`) — **the remaining gate** |
| Hamming / N′ / raw `|W|` | excluded / insufficient |
