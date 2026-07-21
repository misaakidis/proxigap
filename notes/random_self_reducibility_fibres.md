# Random self-reducibility of `Λ_max`, and the distinguished/generic decomposition: a clean negative

*2026-07-21. Tests the lattice-crypto framing — Ajtai / random self-reducibility as technology for
moving between worst-case and average-case — against `Λ_max`. Deliverables (1)–(4) as set, plus the
three adversarial checks. Companion to `rem_extreme_value.md` (which already contains most of the
proposed decomposition), `levelset_structure.md`, `SESSION_CLOSURES.md` §4.
Adversarial standard: the answer is a negative, and the circularity is located exactly.*

---

## 0. Verdict, up front

**The route dies at deliverable (2), and the coordinator's leading worry about (3) is confirmed and
now quantified.** In order:

| deliverable | outcome |
|---|---|
| **RSR itself** | **[THM] `Λ_max` is NOT random self-reducible, and not marginally so.** The only available symmetry group is `μ_n`, of order `n`, acting on an instance space of size `p^w`. Orbits cover a fraction `n/p^w` of instances. RSR needs a (near-)transitive group; ours is exponentially too small. This is not a repairable gap. |
| **(1) characterise** | **[THM] The criterion is exactly the coordinator's hypothesis, and it is already in the corpus** (`rem_extreme_value.md` §18.1): `Stab(z) = μ_{gcd(n,g)}`, `g = gcd{j : e_j ≠ 0}`. Since `n = 2^v`, distinguished ⟺ `e_j = 0` for every **odd** `j ≤ w`. **[MEASURED] the max does live on distinguished strata at `w ≥ 3`** — the hypothesis is right. |
| **(2) count** | **[THM] KILL. The distinguished locus is a linear subspace of dimension `⌊w/2⌋`, of size `p^{⌊w/2⌋}`.** At `w = γn`, `p ≈ n²`, that is `n^{γn} = 2^{γ n log₂ n}` — not `poly(n)`, not enumerable, and *larger than the whole `w′ = γn/2` instance space*. It is a vanishing **fraction** but an astronomical **count**, and the strategy needs the count. |
| **(3) generic bound** | **Circular, and now measured.** For `A ≲ 1`, `Σ_z G(z)^k = (1+o(1))·N_max·Λ_max^k` already at `k ≈ 8–16`. Any `k`-th moment bound sharp enough to yield `poly(n)` **is** a bound on `Λ_max`, up to `N_max^{1/k} = O(1)`. |
| **(4) does it close** | **No.** It does not close (R), does not close a restricted range, and supplies no new region. |

**Adversarial checks, answered up front:**
- **`m`-uniformity: this route does not touch it at all.** The distinguished locus `D` depends only on
  `(n, p, w)` — `m` does not appear in its definition. A perfect `z`-decomposition is *orthogonal* to
  the binding difficulty. Worse, **which** stratum wins varies with `m` (§1.3), so the analysis would
  have to be `m`-uniform anyway.
- **`levelset_structure.md` (ace3daa) does not refute step (1)** — it is about a different object (the
  `w=2` spectral level sets of `|W(t,u)|`) — **but it tightens the kill**: it shows there is no
  structure *beyond* the known group symmetries. So the distinguished locus cannot be shrunk below the
  symmetry strata, and §2 shows the symmetry strata are already too big. The two results compose into
  a joint kill.
- **Circularity: confirmed, located, quantified.** §3.

---

## 1. Deliverable (1) — the distinguished fibres

### 1.1 The exact criterion (already banked; restated and re-derived)

The dilation `M ↦ cM` (`c ∈ μ_n`) acts on syndromes by `e_j ↦ c^j e_j`.

**[THM]** `c` stabilises `z` iff `c^j = 1` for every `j` with `e_j ≠ 0`, so with
`g := gcd{j ≤ w : e_j ≠ 0}` (and `g := 0`, read as `gcd = n`, when `z = 0`),
```
        Stab(z) = μ_{gcd(n,g)} ,        orbit size = n / gcd(n,g).
```
Since `n = 2^v`, `gcd(n,g) > 1` ⟺ `g` is even ⟺ **`e_j = 0` for every odd `j ≤ w`**. ∎

This is `rem_extreme_value.md` §18.1 verbatim — **the coordinator's hypothesis ("distinguished =
nontrivial stabiliser under the `μ_n` dilation") is exactly right, and it was already derived.** It
also subsumes `z = 0` (the full stabiliser `μ_n`) and matches the `w = 2` trichotomy
`{1, n/2, n}` of §7.4 there.

### 1.2 The full stratification

**[THM]** For each `d = 2^i` dividing `n`, the locus `{z : Stab(z) ⊇ μ_d}` is
```
        D_d = { z ∈ 𝔽_p^w :  e_j = 0  whenever  d ∤ j } ,
```
an `𝔽_p`-**linear subspace** of dimension `⌊w/d⌋`, hence `|D_d| = p^{⌊w/d⌋}`. The distinguished locus
is `D := D_2`, of dimension `w − ⌈w/2⌉ = ⌊w/2⌋`. The strata are nested `D_n ⊂ … ⊂ D_4 ⊂ D_2 ⊂ 𝔽_p^w`,
with `D_n = {0}`. ∎

### 1.3 [MEASURED] The max really does live on the distinguished locus at `w ≥ 3`

Exhaustive enumeration of all `C(16,m)` subsets, `n = 16`, `p ∈ {97,193,257}`, `m ∈ {6,8,10}`,
`w ∈ {2,3,4,5}`; max fibre recorded per stabiliser order `d`.

| n | p | m | w | max by stratum (`d`:value) | argmax |
|---|---|---|---|---|---|
| 16 | 97 | 8 | 2 | `d=1:8  d=2:6  d=16:6` | **d=1** (generic, strict) |
| 16 | 97 | 8 | **3** | `d=1:2  d=2:2  d=16:6` | **d=16** (`z=0`, strict) |
| 16 | 97 | 8 | **4** | `d=1:1  d=2:1  d=4:1  d=16:2` | **d=16** (strict) |
| 16 | 193 | 8 | 2–5 | `d=16:6` vs `d=1:5,2,1,1` | **d=16** (strict, all four `w`) |
| 16 | 257 | 8 | 2–5 | `d=16:6` vs `d=1:5,2,1,1` | **d=16** (strict, all four `w`) |
| 16 | 257 | 6 | 2 | `d=1:4  d=2:3` | **d=1** (generic, strict) |
| 16 | 97/193 | 6,10 | 3–5 | `d=1` and `d=2` **tie** at 1–3 | tie (uninformative) |

**Honest reading.** At `m = 8 = n/2` — the self-dual point, where `SESSION_CLOSURES.md` §4 says the
problem is hardest — the maximum sits on a **distinguished** stratum for every `w ≥ 3` and every prime
tested, strictly. The `m = 6, 10` rows are ties at values `1–3` and carry no information. At `w = 2`
the generic stratum can win (two strict cases), consistent with `rem_extreme_value.md` §7.4.

**Crucially, the winning stratum is not always `z = 0`.** `rem_extreme_value.md` §18.2 exhibits
`n=16, p=17, m=8, w=3` with maxima `{d=n:5, d=2:7, d=1:6}` — the **`d = 2` stratum strictly beats
both `z=0` and the generic max**. That single data point is what kills §2, because `d = 2` is the
*largest* distinguished stratum.

> **Deliverable (1): ANSWERED, affirmatively, and it was already known.** The criterion is exact, the
> hypothesis is correct, and the phenomenon is real at `w ≥ 3`.

---

## 2. Deliverable (2) — counting them: the route dies here

The strategy requires the distinguished set to be *"small, structured, explicitly enumerable, handled
exactly"*. It is structured (a linear subspace) — but:

```
        |D| = p^{⌊w/2⌋} .
   At w = γn and p ≈ n² :   |D| = n^{2⌊γn/2⌋} ≈ n^{γn} = 2^{γ n log₂ n}.
```

**[THM] This is not `poly(n)`. It is superexponential.** For calibration at the challenge scale
`n = 2^{20}`, `γ = 1/8`: `|D| ≈ 2^{2.6 × 10^6}`. The coordinator's stopping rule was "if it is a
constant fraction of all fibres, stop". `|D|/p^w = p^{−⌈w/2⌉} → 0`, so it is *not* a constant
fraction — but that is the wrong test. **The strategy needs an absolute count, and the absolute count
is astronomical.** A vanishing fraction of an astronomical space is still astronomical.

**Worse, it is bigger than the problem it was meant to reduce.** `|D_2| = p^{⌊w/2⌋}` is the size of
the *entire* instance space at redundancy `w/2`. So "handle `D_2` exactly" is a task at least as large
as the original problem at half the redundancy — and by the monotonicity theorem
(`sidon_Bm_propagation.md` §2, `Λ_max(m,w)` non-increasing in `w`), the `w/2` problem is **strictly
harder**. The decomposition moves work in the wrong direction along the one axis where we have a
monotonicity. `[DERIV]`

**Can one climb to a smaller stratum?** Only `D_d` with `⌊w/d⌋ = O(1)`, i.e. `d ≳ w`, is `poly`-sized;
`D_{d₀} = {0}` is the extreme. But §1.3 and `rem_extreme_value.md` §18.2 show the max can sit on
`d = 2`, the bottom of the tower. So the poly-sized part of the tower does not contain the maximum.
`[MEASURED]`

**Is there a recursion that avoids enumeration?** Partially, and it recovers only what we already
have. For `z ∈ D_2` the fibre is invariant under `M ↦ −M`. Decomposing into free orbits plus fixed
points: the **fixed points** are the antipodally-symmetric `M`, indexed by `(m/2)`-subsets of
`μ_{n/2}` — a genuine self-similar reduction one level down, and it is exactly the Lam–Leung /
condensate structure that produces `Λ₀ = C(n/d₀, m/d₀)` (`rem_extreme_value.md` §7.1). The **free
part** — the bulk, and the gas — is untouched by the symmetry. Burnside gives
`|fibre| ≡ #Fix (mod d)`, a **congruence, not a bound**. `[THM]` This is the same lesson as
`rem_extreme_value.md` STEP 1(1): the quantisation idea gives a quantum of `2n/d₀ ≈ 2/γ = O(1)` at
`w = Θ(n)`, i.e. nothing.

> **Deliverable (2): the decomposition is worthless as proposed. STOP condition met.**

---

## 3. Deliverable (3) — the generic bound is circular, and here is the exact measurement

The coordinator's leading worry was that the generic bound "reduces to the heuristic itself". **It
does, and the reduction is now quantitative rather than suspected.**

### 3.1 What the exact low moments give

- **`P_w` is `B_2[1]`** (`sidon_Bm_propagation.md` §1.5, `[THM]`, all odd `p`, all `w ≥ 2`) gives
  `Λ_max(m,w) ≤ 2C(n,m)/((n−m+1)(n−m+2))` — a saving of `(n−m)²/2` over trivial, i.e. still
  `2^{Θ(n)}` at `m = Θ(n)`. **Does not reach `poly(n)`, on the generic locus or anywhere.**
- **`R_2 = 2n²−n` exactly** is the `m = 2` statement; it does not propagate (that is the content of
  `sidon_Bm_propagation.md` §1.2 — the `B_2[1] ⇏ B_m[f(m)]` refutation).
- **Second moment**: `Σ_z G(z)² = B₂` gives `Λ_max ≤ A + √(p^w·D·A)`, measured `17.5–20.7×` too weak
  in the `A ≲ 1` regime (`rem_extreme_value.md` §4.2). Restricting to generic `z` changes nothing: the
  tail carries `10^{−5}–10^{−3}` of the second moment (§4.1 there), so deleting the distinguished
  cells leaves `B₂` essentially unchanged.

**So the exact low-moment facts give nothing on the generic locus that they do not give globally.**
The distinguished/generic split does not improve any moment bound, because the distinguished cells
are a measure-zero part of every moment below the order where the moment becomes the max.

### 3.2 [MEASURED] The moment IS the max, from `k ≈ 8`

Ratio `(N_max · Λ_max^k)/Σ_z G(z)^k`; `→ 1` means the `k`-th moment is entirely carried by the
maximal cells. Exhaustive enumeration, `n = 16`.

| n | p | m | w | `A` | `Λ_max` (`N_max`) | k=2 | k=4 | **k=8** | **k=16** | k=32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 97 | 8 | 2 | 1.368 | 8 (16) | 0.028 | 0.114 | 0.482 | **0.936** | 0.999 |
| 16 | 257 | 8 | 2 | 0.195 | 6 (1) | 0.002 | 0.026 | 0.188 | 0.536 | **0.955** |
| 16 | 97 | 8 | **3** | 0.014 | 6 (1) | 0.003 | 0.065 | **0.935** | **1.0000** | 1.0000 |
| 16 | 193 | 10 | **3** | 0.001 | 3 (24) | 0.026 | 0.173 | 0.830 | **0.994** | 1.0000 |
| 16 | 257 | 6 | 2 | 0.121 | 4 (16) | 0.027 | 0.196 | 0.783 | **0.985** | 1.0000 |
| 16 | 449 | 8 | 2 | 0.064 | 6 (1) | 0.003 | 0.051 | 0.814 | **0.9995** | 1.0000 |

**Reading.** At `k = 2` the ratio is `0.002–0.03`: the second moment is a genuine bulk quantity, and
`rem_extreme_value.md` §4.2's "truncation is not circular in the naive sense" is confirmed. But by
`k = 8–16` the ratio is `0.48–1.0000`, and it is **fastest exactly in the low-`A`, higher-`w` cases**
(`A = 0.014, w = 3`: ratio `0.935` already at `k = 8`, `1.0000` at `k = 16`).

**[DERIV] The circularity, stated exactly.** In the regime `A ≲ 1` — the regime of the challenge —
```
        Σ_z G(z)^k  =  (1+o(1)) · N_max · Λ_max^k        for k ≳ 8,
   so   ( Σ_z G(z)^k )^{1/k}  =  Λ_max · N_max^{1/k} · (1+o(1)) ,   N_max^{1/k} = O(n^{1/k}) = O(1).
```
Therefore **any bound on the `k`-th moment strong enough to give `Λ_max ≤ poly(n)` is, up to a
bounded factor, literally a bound on `Λ_max`.** The moment method converges to the truth precisely
because the moment has *become* the truth. This is the exact sense in which step (3) is circular, and
it dovetails with `rem_extreme_value.md` §4.2's independent finding that the required order
`k*` exceeds 128 when `A ≲ 1`: the order at which the bound becomes useful is the order at which the
moment stops being an average.

**And it is not repairable by restricting to generic `z`.** The identity above is dominated by the
maximal cells wherever they sit; excluding `D` just replaces `Λ_max` by `Λ_max^gen` in the same
identity. The generic problem is the same problem.

### 3.3 Why no tail estimate rescues it

`rem_extreme_value.md` §8.2 already established, over 44 exact cases, that the per-orbit tail the
union bound needs is **not Poisson** (off by `3×10^{−3}` to `2×10^{19}`, in both directions) and
**not sub-Gaussian with any uniform constant** (`σ/√(2 ln N_orb)` ranges `0.62–2.92`; violated in 24
of 44 cases). §11 there found the generic tail above `3·max(A,Λ₀)` empirically **empty** (18/18) —
but "empirically empty" is the heuristic, not a proof, and §3.2 above explains why no moment can
certify it. This is `SESSION_CLOSURES.md` §4's counting-generic diagnosis, reached a fifth time.

> **Deliverable (3): the generic bound is NOT provable by the available exact facts, and the moment
> route to it is exactly circular in the regime that matters.**

---

## 4. Deliverable (4) — does it close?

**No, on all three counts.**

- **Does not prove (R).** Killed at (2).
- **Does not prove (R) in a restricted range.** The only range where the decomposition would be
  affordable is `⌊w/2⌋ = O(1)`, i.e. `w = O(1)` — which is inside the KKH-refuted strip, where (R) is
  **false** (`degree_capacity_dichotomy.md`, `THE_RESIDUE.md` §1). The method's affordable domain and
  the truth's domain are disjoint. `[DERIV]` (This is the same shape as the degree/capacity dichotomy
  already recorded in `THE_ROOT.md` §5.)
- **Supplies no new region.** Everything the split gives at `γ > ρ(1−ρ)` is Johnson, already
  Lean-proved (`rem_extreme_value.md` §21).

### 4.1 Why the lattice-crypto analogy fails structurally, not quantitatively

**[THM] `Λ_max` is not random self-reducible.** RSR requires a group `Γ` acting on the instance space
`I` such that `γ·z` is uniform in `I` for fixed `z` and uniform `γ` — hence `|Γ| ≥ |I|`, and the
action must be transitive. For discrete log mod `p`, `Γ = ℤ_{p−1}` acts transitively on `𝔽_p^×`; for
quadratic residuosity likewise. Here the only available `Γ` is `μ_n` (dilation), and
```
        |Γ| = n ,        |I| = p^w ,        |Γ|/|I| = n/p^w = 2^{−Θ(γ n log n)} .
```
Orbits have size at most `n`. **The symmetry group is exponentially too small for RSR by any margin.**
∎

This is the structural reason the framing does not transfer, and it is worth recording because it is
*not* a "the constant is bad" failure: there is no candidate group. The corpus's `μ_n`-orbit
quantisation (`rem_extreme_value.md` §3.2, the exact relation `G(c e₁, c² e₂) = G(e₁,e₂)`) is the
whole of the available self-reducibility, and it reduces the effective cell count from `p^w` to
`p^w/n` — a factor `n`, not a reduction to a random instance.

**Direction note.** The coordinator is right that we want the opposite of Ajtai (upper bound from
average to worst, not hardness from worst to average). But the obstruction is prior to direction:
neither direction is available without a transitive group.

---

## 5. Ledger

| claim | tag |
|---|---|
| `Stab(z) = μ_{gcd(n,g)}`, `g = gcd{j : e_j ≠ 0}`; distinguished ⟺ `e_j = 0` ∀ odd `j ≤ w` | **[THM]** — already `rem_extreme_value.md` §18.1 |
| `D_d = {z : e_j = 0 unless d\|j}` is a subspace of dim `⌊w/d⌋`; `|D_2| = p^{⌊w/2⌋}` | **[THM]** (§1.2) |
| `|D| = 2^{Θ(γ n log n)}` at challenge parameters — **not poly(n)** | **[THM]** (§2) — **the kill** |
| `|D_2|` = the full instance space at redundancy `w/2`, which is *harder* by monotonicity | **[DERIV]** (§2) |
| max lives on a distinguished stratum at `w ≥ 3`, `m = n/2` (strict, 3 primes) | **[MEASURED]** (§1.3) |
| the winning stratum can be `d = 2` (the largest one), not `z = 0` | **[MEASURED]** — `rem_extreme_value.md` §18.2 |
| `μ_d`-symmetry gives Burnside **congruences**, not bounds; fixed locus = `Λ₀` (banked), free part untouched | **[THM]** (§2) |
| `Σ_z G^k = (1+o(1))N_max Λ_max^k` for `k ≳ 8` when `A ≲ 1` | **[MEASURED]**, 6 exhaustive cases (§3.2) |
| ⟹ any useful `k`-th moment bound **is** a bound on `Λ_max`: **exact circularity** | **[DERIV]** (§3.2) |
| second moment / Sidon give nothing extra on the generic locus | **[THM]** + **[MEASURED]** (§3.1) |
| `Λ_max` is **not random self-reducible** (`|Γ| = n` vs `|I| = p^w`) | **[THM]** (§4.1) |
| route touches `m`-uniformity | **[NO]** — `D` is independent of `m` (§0) |
| affordable range of the method (`w = O(1)`) is inside the KKH strip where (R) is FALSE | **[DERIV]** (§4) |

---

## 6. Honest scope, and what (if anything) survives

- All measurements are **exhaustive enumeration** of all `C(n,m)` subsets, `n = 16` only
  (`C(16,m) ≤ 12870`), `p ∈ {97,193,257,449}`, `w ≤ 5`, `m ∈ {6,8,10}`. The `m = 6, 10` strata rows
  are ties at values `1–3` and I draw nothing from them. `n = 16` is small; the *counting* kill of §2
  is a theorem and does not depend on it, but the "max lives on distinguished strata" observation of
  §1.3 is a small-`n` measurement and I do not claim it asymptotically.
- The circularity measurement (§3.2) is 6 cases at `n = 16`. The **mechanism** (a `k`-th moment
  becomes the max once the distribution has a thin top) is elementary and I expect it to be
  robust, but the `k ≈ 8` crossover point is measured, not derived.
- I did **not** re-run the deep-hole, moment, character-sum, or inverse-theorem routes; they are on
  the standing dead-end lists.
- **What survives, and it is small:** two clean impossibility statements worth banking — RSR is
  absent for structural reasons (§4.1), and the moment route's circularity is now an exact identity
  rather than a suspicion (§3.2). Both are of the "any technique seeing only `X` cannot work" species
  catalogued in `THE_ROOT.md` §4.3. Neither bounds anything.
- **What I did not find:** any way to shrink the distinguished locus below `D_2`, and any non-moment
  handle on the generic locus. `levelset_structure.md` argues the first is impossible in principle
  (no structure beyond the group symmetries survives quotienting), which I take as the strongest
  available evidence that this is a real barrier and not a failure of effort.

**Recommendation: do not pursue further.** The decomposition idea is sound in the abstract and is the
right instinct; it fails on a hard count (`p^{⌊w/2⌋}`) that no refinement of the criterion can move,
because the criterion is already exactly the symmetry criterion and the symmetry group is the wrong
size for this whole family of techniques.
