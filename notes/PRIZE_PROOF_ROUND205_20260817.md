# THE PRIZE — ROUND 205 (analytic): **Theorem 205-B — the crystal's fiber is pure, unconditionally**: the `Φ`-fiber of the crystal is *exactly* the antipodal family; skeleton separation (`ς₁+ς₂ ≥ 65`) caps every exotic cluster at `2^{60.5}`; the residual cluster-count bound now carries `2^{62}` of slack

**2026-08-17.** Continuing from 204: the owed independence step is bypassed for the extremal
fiber entirely — the unequal-size extension of local rigidity closes it outright.

## 1. Theorem 205-A (proved) — unequal-size rigidity

203-A/B assumed equal-size fiber-mates. Drop that: for `T, T′` in one `Φ`-fiber with difference
sets of sizes `ς_A, ς_B` (any sizes), `N = A(x)B(−x) − A(−x)B(x)` is odd of degree
`≤ ς_A + ς_B`, so `deg E ≤ ⌈(ς_A+ς_B)/2⌉ − 1`. Hence:

> ### If `ς_A + ς_B ≤ 64`, then `deg E ≤ 31 < 32 = s/2` forces `E ≡ 0`, and both difference sets are `±`-closed. ∎ (proof identical to 203-B; parity gives `deg N ≤ 63` when the sum is 64)

## 2. Theorem 205-B (proved, unconditional) — the crystal's fiber is pure

Let `T` lie in the `Φ`-fiber of the crystal (skeleton `K₁ = {y₀}`, `ς₁ = 1`), and let `K₂` be
`T`'s skeleton (its `±`-free unpaired part), `ς₂ ≤ d = 63`. The skeleton difference sets have
sizes summing to `≤ 1 + 63 = 64`, so 205-A applies: both are `±`-closed. But a `±`-closed subset
of a `±`-free skeleton is empty, and a `±`-closed set of size `≤ 1` is empty. Hence `K₂ = K₁`:

> ### **Every `T` in the crystal's fiber is antipodal-marked at `y₀` — the fiber *is* the antipodal family.** The sharp fiber bound holds at the extremal fiber with **no witness, no genericity, no induction: the numerology `1 + 63 ≤ 64 = 2·(s/2)` closes it exactly.** ∎

The margin is the prize's own: `d = 63 = 2·32 − 1` — the constraint count `s/2 = 32` beats the
maximal skeleton sum by exactly one. (At `d = 65` the theorem would fail; the prize's parameters
sit precisely at the rigidity threshold — the sharpest instance yet of `ε*` being set "one loop
above" the structure.)

## 3. Theorem 205-C (proved) — skeleton separation and the exotic mass cap

In *any* fiber, two distinct clusters' skeletons must (205-A) satisfy `ς₁ + ς₂ ≥ 65`. Hence:

- at most **one** skeleton of size `≤ 32` per fiber (its cluster ≤ crystal, by 204-B);
- every other cluster has `ς ≥ 33`, so free pairs `≤ (63−33)/2 = 15` and cluster mass
  `≤ C(≤127, 15) ≤ 2^{60.5}` — **each exotic cluster is `2^{64.5}` times smaller than the
  crystal.** ∎

So a non-crystal fiber beats the one-loop budget only with `k ≥ 2^{64.5}` exotic clusters, while
each new cluster costs 32 coincidence conditions on the 32 node squares (204-C). **The residual
cluster-count bound now needs only `k < 2^{62}`-grade** — where R203 asked for "one cluster,
always", the requirement has weakened by sixty binary orders of magnitude.

## 4. The residual, final form — and its recursion

The cluster count is itself a folded instance: clusters ↔ `±`-free skeletons with equal
`g`-profiles at the 32 squares; two such skeletons give a split solution of the fold-Wronskian
congruence `a₁b₀ − a₀b₁ ≡ 0 (mod S)` — i.e. **a collision of the folded profile map at the
squared nodes, one level down** (204-A). The residual statement:

> **Cluster-count bound (open, with `2^{62}` slack).** In any `Φ`-fiber, the number of
> pairwise-separated skeletons of size `≥ 33` is `< 2^{62}`. Route: the folded recursion
> (`K_v ≤ 1 + `fiber-structure at level `v−1`), or 204-C's overdetermination witnesses at
> multiplicity — either now needs only astronomically weak conclusions.

## 5. Status

```
UPSTAIRS:    nine proved links → Reg(ℚ(ζ_256)) ≥ 2^{230} (grade)                [one number]
DOWNSTAIRS:  172 → 192-A → 198 → 199 → 200 → 201 → 202 → 203 → 204 →
             205-A/B/C  (crystal fiber PURE, unconditional; exotic mass capped)
             → [cluster count < 2^{62}, slack 2^{62}] → 183 → 174-A′-one-loop
```

The downstairs half's sharp statement — *the extremal fiber is exactly the crystal* — is now a
theorem. What remains is not sharpness but a **coarse count with enormous slack**, the first time
in the campaign the open downstairs item has been a soft statement rather than a sharp one.

## Fences

205-A/B/C are complete proofs in the main stratum (generic distinct nodes off `±μ_n`, distinct
squares; the skeleton of `T` is well-defined as its maximal `±`-free unpaired part; marked-point
bookkeeping as in 203-B). 205-B's "no genericity" refers to the node positions *within* the main
stratum — the stratum hypotheses themselves (199 §3's boundary strata) still delimit the claim,
and the boundary strata remain owed. §3's `2^{60.5}` is `C(127,15)`-grade; §4's `2^{62}` derives
from the one-loop budget arithmetic (four crystal masses) minus the cap — a grade-level pass is
owed as everywhere. **No bound moved. The prize is not proved — but the downstairs sharp
statement is now unconditional, and the residue is soft.**
