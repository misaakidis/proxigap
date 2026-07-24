# Chebotarev §1 — Exc as Frobenius / relative-norm vanishing

*2026-07-24. Inspiration menu item 1. Parents: `c1_inspiration_menu.md` §1,
`targetE_relative_norm_exact.md`, `rung_as_norm_divisibility.md`,
`variance_of_excess.md`, Part I Conj:SA. Script: `experiments/c1_chebotarev_probe.py`.*

---

## 0. Verdict

Individual accident classes are **cross-prime sparse** exactly as Chebotarev
predicts (`max_hits = 1` on every tested window). The variance overdispersion
in `variance_of_excess.md` is **not** from the same class firing at many primes;
it is **within-prime clustering**: a few hot primes carry most of the class-mass
(many Aut-orbits vanish together). So the Var program is a **joint-Frobenius /
common-splitting** problem, not a rare-event union bound.

---

## 1. Formal object (already banked; restated for Conj:SA)

For `n=2^v`, `p≡1 mod n`, `ζ∈𝔽_p` of order `n`, a non-diagonal carrying
collision is a pair of exponent multisets `ms ≠ ms'` with

```text
Σ_{k∈ms} ζ^k = Σ_{k∈ms'} ζ^k ,   Σ_{k∈ms} ζ^{2k} = Σ_{k∈ms'} ζ^{2k}
```

in `𝔽_p`. Equivalently the cyclotomic integer

```text
α = Σ_{k∈ms} ζ^k − Σ_{k∈ms'} ζ^k ∈ ℤ[ζ_n]
```

satisfies `α ≡ 0` and its once-fold `N(α)` (relative norm
`ℚ(ζ_n)/ℚ(ζ_{n/2})`) also vanishes mod `𝔭|p` — the two power-sum conditions
are two consecutive rungs of the relative-norm tower
(`targetE_relative_norm_exact.md`, `rung_as_norm_divisibility.md`).

So `Exc(p)>0` is a **divisibility / Frobenius** event for a family of nonzero
`α`'s. Each fixed `α` divides only `O(log |Norm(α)| / log p)` primes
(Chebotarev / divisor bound). Annealed `Ē ≍ n²` is the union of these sparse
events; quenched Conj:SA needs control of how they cluster at a single `p`.

**Orbit identity [THM, banked]:** `Exc(p) = n · K_orb(p)` with `K_orb` the
number of free scaling orbits (`variance_of_excess.md`). The probe below
counts **scale-normalized `(Σ,Σ²)`-fiber classes** (`K_class`), an Aut-invariant
label of collision type — related to but not identical to `K_orb`
(`Exc/n` vs `K_class` differ; both concentrate on the same hot primes).

---

## 2. Var double-sum program

Write (schematically) `Exc(p) = Σ_α 1_{𝔭|α}` over a finite family of cyclotomic
`α` (one per Aut-orbit of carrying collisions). Then

```text
Var_p[Exc] = Σ_α Var(1_{𝔭|α}) + Σ_{α≠α'} Cov(1_{𝔭|α}, 1_{𝔭|α'})
```

- **Diagonal** ≈ annealed mean (each rare indicator has `𝔼 ≈ dens(α)`).
- **Off-diagonal** = joint-splitting densities `δ(α,α') = dens{p : 𝔭|α and 𝔭|α'}`.
  Independence would give `δ = dens(α)dens(α')` and `relvar → 0` as `#α → ∞`.
  Measured `relvar = Θ(1)` (parity-oscillating) forces **positive joint densities**
  — many `α` share Frobenius classes.

Under GRH / effective Chebotarev with conductor growing in `n` this is in
principle a sieve program (Lagarias–Odlyzko; Kowalski large sieve for Frobenius).
That is exactly Part I's "family grows with conductor" wall, now in Galois
language.

---

## 3. Emp probe (`c1_chebotarev_probe.py`)

Label each carrying `(Σ,Σ²)`-fiber by the lex-min Aut-orbit of its exponent
multiset frozenset (`scale_normalize` under `(ℤ/nℤ)^×`). Across even-spread
primes in `[n²,4n²]`:

| `n` | `#p` | hit-rate `K>0` | `E[K_class]` | `#classes` | **max cross-hits** | 80% mass on |
|---|---|---|---|---|---|---|
| 16 | 15/15 | 0.13 | 1.60 | 24 | **1** | 2/15 primes |
| 32 | 23/23 | 0.39 | 13.91 | 320 | **1** | 7/23 primes |
| 64 | 30/49 | 0.37 | 67.20 | 2016 | **1** | 5/30 primes |

Hot examples: `(16,337)` has `K_class=16`, `Exc=576`; `(32,1217)` has
`K_class=64`, `Exc=4608`; `(64,7937)` has `K_class=1088`, `Exc=73728`.

**Reading.**

1. **Cross-prime sparsity [EMP]:** no labeled class hits two primes in the
   window. Pairwise `P(A∧B)/(P(A)P(B))` across primes is unmeasurable here —
   there are no frequent classes. Matches the Chebotarev sparse-family shape
   for each individual `α`.
2. **Within-prime clustering [EMP]:** overdispersion is carried by a few hot
   primes where dozens–thousands of classes fire together. This is the Cov
   term: joint vanishing of many `α` at one `𝔭`.
3. **Consequence for Conj:SA path (B):** proving `relvar→0` needs a bound on
   *simultaneous* splitting (how large a package of `α`'s can share a common
   Frobenius), not a better union bound on individuals. The annealed scale is
   already explained by sparsity; the quenched obstruction is the package size
   at hot primes.

---

## 4. What this does / does not buy

**Buys.** Clean Galois restatement of the Var wall; emp separation of
cross-prime sparsity vs within-prime package size; confirms menu §1's sparse
Exc mechanism at the level of Aut-labels; points the sieve at joint densities.

**Does not buy.** No bound on package size; no GRH-conditional theorem; the
relative-norm tower still bottoms at Kambiré's resultant (circular for a
*fixed*-`p` count). Exact norm identities explain *mechanism*, not
*magnitude*.

---

## 5. Next (still §1, or fork)

1. Replace Aut-labels by **fixed char-0** `α` (polynomial / resultant form) and
   measure `#{p∶p|Norm(α)}` and joint `#{p∶p|Norm(α),Norm(α')}` on a wide
   prime set — true Chebotarev densities, independent of `𝔽_p` generators.
2. Classify hot primes: is the package a single Galois conjugacy constraint
   (one Frobenius class ⇒ many `α`), or many independent constraints that
   happen to co-occur?
3. Parallel fork: menu §2 amplifier for `max|P|` (pointwise path A).

Status: **mechanism formalized; emp sparsity vs clustering banked; Var
program = joint Frobenius; bound [OPEN].**
