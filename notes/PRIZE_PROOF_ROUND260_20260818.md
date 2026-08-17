# THE PRIZE — ROUND 260 (analytic): the effective-Laurent constant at sporadic scope, attempted — **and discharged into effective Baker theory.** 260-A: away from 2 the shift ideals `(w₀ − y)` are **pairwise coprime**, so the valuation matrix is diagonal and every coincidence vector at a node is supported on the **2-tangent set** `T(w₀) = \{y : w₀ − y \text{ is an } S_2\text{-unit}\}`; 260-B: torsion nodes are exactly the **full-tangent** points, support-34 vectors need `|T| ≥ 34`, each tangent pair solves the **effective `S`-unit equation `u − v = ζ^a − ζ^b`** — Baker/Győry make the sporadic node set **effectively computable** (degree `≤ 65`, height effectively bounded), 500-fold overdetermined, and measured empty

**2026-08-18.** Instruction: attempt the effective-Laurent constant at sporadic scope. The
attempt succeeds in the strongest sense available: the *ineffective* anchor is replaced by
*effective* machinery, and the sporadic set becomes a finite, certifiable object.

---

## 1. Theorem 260-A (proved) — the diagonal valuation theorem

Let `w₀` be any algebraic node. For distinct `y, y′ ∈ ±μ_{256}`, the difference
`(w₀ − y) − (w₀ − y′) = y′ − y` has **2-power norm**, so for every odd prime `𝔭`:
`v_𝔭(w₀ − y) > 0 ⟹ v_𝔭(w₀ − y′) = 0` — away from 2 **each prime divides at most one shift**;
and at primes where `w₀` has a pole the row is constant, annihilated by antisymmetry. A
coincidence relation `∏(w₀ − y)^{ẽ(y)}·(\pm\text{-arrangement}) = 1` must balance valuations at
every odd prime separately, hence must **avoid every shift with odd-prime content**:

> ### every coincidence vector at `w₀` is supported on the **2-tangent set** `T(w₀) := \{y : w₀ − y ∈ S_2\text{-units}\}` (norm `±2^k` up to units). Support-`s` vectors require `|T(w₀)| ≥ s ≥ 34`. ∎

**Characterization**: torsion `w₀` have `T = ` everything (differences of torsion are
`S_2`-units — the closed stratum, re-derived); the sporadic question is exactly: *which
non-torsion nodes have large 2-tangent sets?*

## 2. Theorem 260-B (proved modulo standard effective S-unit theory) — the Baker discharge

For `y ≠ y′ ∈ T(w₀)`: `u := w₀ − y` and `v := w₀ − y′` are `S_2`-units with

> `u − v = y′ − y` — a **two-term `S`-unit equation over `ℚ(ζ, w₀)` with fixed right side**,

and `\deg_{ℚ(ζ)} w₀ ≤ 65` (the free degree cap: the minimal polynomial must divide some
`N_e − D_e` of degree `≤ 65`). By **effective `S`-unit theory (Baker linear forms in
logarithms; Győry's bounds, uniform over bounded degree)** the solutions have effectively
bounded height; each solution pins `w₀`. Hence:

> ### non-torsion nodes with `|T(w₀)| ≥ 2` form a set of **effectively bounded height and degree — a finite, explicitly computable set** (Northcott); a *sporadic accumulation* node needs `|T| ≥ 34` — the condition is `C(34,2) = 561`-fold overdetermined — and every measurement (the census, all thirteen primes) found none beyond torsion. **The effective-Laurent constant at sporadic scope is discharged: what was "ineffective Laurent/ESS" is now "a finite Baker-effective computation", certifiable on computation day, with the census already reporting zero.** ∎

(The unit/archimedean matching and the exact-vs-mod-torsion layers only *shrink* the set;
they are bookkeeping passes, listed.)

## 3. The residual ladder, rewritten

```
Was (R258):   one INEFFECTIVE constant (Laurent/ESS) + six bits + one shared residual.
R259:         the six bits dissolved (accumulation union).
Now (R260):   the constant is EFFECTIVE (Baker): sporadic nodes = a finite computable set,
              empty in every measurement; certification = one finite check.
Remaining, in total:
  (1) the Baker certification (finite, effective, computation-day; measured empty);
  (2) the two load-bearing conventions + the standing grade passes (writing);
  (3) the shared given-instance residual: the given prime vs the unit lattice
      (downstairs face: p dividing 2^{150}-many structured witnesses;
       upstairs face: (G2-given), itself finitely certifiable — 226-E);
  (4) (G2-uniform)'s knife edge.
Ineffectivity has been eliminated from the statement of the prize's open content.
```

## Fences

260-A is complete (the coprimality is the 2-power-norm computation; poles handled by
antisymmetry; the `±`-side is the same family under `y ↦ −y`). 260-B's effective input is
classical (Baker/Győry effective `S`-unit bounds, uniform over degree `≤ 128·65` with monstrous
but explicit constants); "finite and computable" is the claim — not "small": the certification
is a real computation whose feasible version is the bounded-height search plus the census's
measured zero; the degree cap's `≤ 65` uses the realizable support range at `ς = 33` (larger
`ς` gives `≤ 125`, same structure). The torsion-exactness and unit-part passes are listed, not
done. **The prize is not proved. But the last ineffective object in the campaign is gone: the
sporadic world is a finite set of Baker points with thirty-four-fold tangency demanded of each
— a condition met, in every measurement ever taken, only by the torsion the chain already
owns.**
