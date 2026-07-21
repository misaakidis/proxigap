# The second-moment-to-maximum gap at m=3: measured, closed trivially, and why that does not help

*2026-07-21. Task: close the `Σ_z fibre²  →  max_z fibre` gap using the accident anatomy
(`accident_valuation_profiles.md`, `thmL_N0_computation.md`, `CharZeroVacuity.lean`). Adversarial
standard applied: **the anatomy does not constrain the maximum, and I say so.** What I did find is
that the paper's Cauchy step is superseded by an elementary (in fact classical) bound, and that the
`m=3, w=2` parameter point is a degenerate code — so the real `ℓ^∞` gap is untouched and lives
elsewhere. Numerics: `experiments/fibre_distribution.py`, exact. Tags per discipline.*

**Object.** `E_2 : \{3\text{-subsets } M\subset\mu_n\} \to (e_1(M),e_2(M))`, equivalently
`(\sum a,\sum a^2)`. `Λ_max(3)=\max_z|E_2^{-1}(z)|`. The paper's Thm 6.2 route:
`conj:SA ⟹ R_3≤Cn³ ⟹ Σ_z fibre_z² ≪ n³ ⟹ max ≪ n^{3/2}` (Cauchy).

---

## 0. Verdict

1. **Measured: `max_z fibre = 2` at critical density**, across 60 primes and `n=16..256`; a single
   prime at `n=64` reaches `3`. **No growth with `n`** in the critical band. So the truth is `O(1)`,
   a factor `n^{3/2}` below what Cauchy allows.
2. **Proved (elementary, unconditional): `Λ_max(3) ≤ ⌊n/3⌋`.** Distinct triples in one `E_2`-fibre are
   **pairwise disjoint**, so `k` of them use `3k` distinct elements of `μ_n`. This needs **no
   arithmetic and no conjecture** — in particular it does **not** use `conj:SA`. It therefore
   **supersedes the paper's Thm 6.2**, which is both weaker (`n^{3/2}` vs `n/3`) and conditional.
3. **But it is not new mathematics.** The disjointness lemma generalizes to "distinct `m`-sets in an
   `E_w`-fibre meet in `< m-w` points," whose packing consequence
   `Λ_max(m) ≤ \binom{n}{m-w}/\binom{m}{m-w} = \binom{n}{k}/\binom{m}{k}` is exactly the **classical
   trivial list bound** ("two codewords agree in `<k` places"). At `m=3,w=2` we have `k=m-w=1`: the
   code is the **constants**, a degenerate point.
4. **Clean negative on the anatomy (Job 2).** Multiplicity-one, char-0 vacuity, and antipodal
   localization do **not** bound the maximum:
   - the antipodal mechanism explains only `0–20%` of the size-2 fibres (measured), not all of them;
   - `fibre = 3` genuinely occurs at critical density, so any "max ≤ 2" claim is **false**;
   - the `\binom{k}{2}` pairwise accidents in a `k`-fibre are **not independent**: all `k` triples are
     complete fibres of the *same* cubic, so `k` triples impose only `2(k-1)` conditions, not
     `\binom{k}{2}`. **They cascade from few conditions — there is no `k²`-forcing.** This is the crux
     question and the answer is negative.
   - multiplicity-one (`v_𝔭=1`) constrains the **depth** of each accident, not the **number** of
     simultaneous ones — the same depth-vs-count mismatch established in `baker_fixed_embedding.md`.
5. **Consequence: the `ℓ^∞` gap is real** and is not reachable from the accident anatomy. At the
   actual challenge (`m=Θ(n)`, `k=ρn`) the classical bound is vacuous (`\binom{n}{k}/\binom{m}{k}` has
   ~319 bits already at `n=1024,k=256,m=512`), and no moment we can access replaces it (§3).

---

## 1. Job 1 — the empirical fibre distribution

Exact, over all `\binom n3` triples (`fibre_distribution.py`).

| p | n | **max fibre** | `n/3` | `n^{3/2}` | `Σ_z fibre²` | histogram |
|---|---|---|---|---|---|---|
| 257 | 16 | 1 | 5 | 64 | 560 | 1:560 |
| 1217 | 32 | **2** | 10 | 181 | 5088 | 1:4832, 2:64 |
| 4481 | 64 | **2** | 21 | 512 | 41792 | 1:41536, 2:64 |
| 16001 | 128 | **2** | 42 | 1448 | 342016 | 1:340736, 2:320 |
| 65537 | 256 | **2** | 85 | 4096 | 2774528 | 1:2752512, 2:5504 |

**The histogram has no entry above 2** in any of these: the fibre distribution is `\{1,2\}`-valued.

**Density-band scan** (the claim must be conditioned on density — the max *does* grow in the dense
regime):

| n | band | #primes | ρ range | max-fibre counts | MAX |
|---|---|---|---|---|---|
| 32 | **critical** `0.5≤p/n²≤2` | 13 | 0.71–1.33 | `{1:9, 2:4}` | **2** |
| 64 | **critical** | 22 | 0.72–1.39 | `{1:7, 2:14, 3:1}` | **3** |
| 128 | **critical** | 25 | 0.88–1.32 | `{1:3, 2:22}` | **2** |
| 32 | supercritical `p/n²≤¼` | 3 | 2.00–3.25 | `{2:2, 3:1}` | 3 |
| 64 | supercritical | 6 | 2.31–4.61 | `{2:2, 3:2, 4:2}` | 4 |
| 128 | supercritical | 6 | 2.18–4.62 | `{2:2, 3:1, 4:1, 5:2}` | 5 |

> **Empirical answer: at critical density `max_z fibre ∈ \{1,2,3\}`, essentially always `2`, with no
> `n`-growth.** In the dense regime it grows (`3,4,5` as `ρ:2→4.6`), consistent with the heuristic
> `\#\{z : fibre_z ≥ k\} ≈ n^{3k}/p^{2(k-1)}`, which at `p≍n²` is `n^{4-k}` (so `k` is capped near 4)
> and blows up as `p` drops. **Target for a proof: `O(1)`, not `n^{3/2}`.**

---

## 2. Job 2 — what is provable, and the negative on the anatomy

### 2a. The disjointness lemma (proved, unconditional)

> **Lemma.** If `T_1≠T_2` are `3`-subsets of `𝔽_p^×` with `e_1(T_1)=e_1(T_2)` and
> `e_2(T_1)=e_2(T_2)`, then `T_1∩T_2=∅`.
>
> *Proof.* Suppose `a∈T_1∩T_2`, `T_1=\{a,b,c\}`, `T_2=\{a,b',c'\}`. From `e_1`: `b+c=b'+c'`. From
> `e_2`: `a(b+c)+bc = a(b'+c')+b'c'`, so `bc=b'c'`. Equal sum and product ⟹ `\{b,c\}=\{b',c'\}` ⟹
> `T_1=T_2`. ∎
>
> **Corollary.** `k` triples in one fibre use `3k` distinct elements, so
> `Λ_max(3) ≤ ⌊n/3⌋` — **unconditionally, with no arithmetic input.**

Verified exhaustively (0 intersection-violations at `p=257,1217,4481`). Numerically `n/3` = 10, 21,
42, 85 for `n=32..256` versus Cauchy's 181, 512, 1448, 4096: **the elementary bound beats the
conditional Cauchy bound by a full power of `n`.**

### 2b. It is the classical bound (honest attribution)

The lemma generalizes: if `M_1,M_2` are `m`-sets with equal `p_1,…,p_w` sharing `J`, then
`p_i(M_1∖J)=p_i(M_2∖J)` for `i≤w`; if `|M∖J| = m-j ≤ w`, Newton (`prop:diag-below-w`) forces
`M_1=M_2`. Hence **distinct sets in an `E_w`-fibre meet in `j<m-w` points**, and by the standard
packing count (each set contains `\binom{m}{m-w}` subsets of size `m-w`, each in at most one set)
```
    Λ_max(m) ≤ \binom{n}{m-w} / \binom{m}{m-w} = \binom{n}{k}/\binom{m}{k},   k=m-w.
```
This is precisely the **classical trivial list bound** for RS codes. At `m=3,w=2` we get `k=1`: the
code is `\{`constants`\}` and the bound `n/3` is the obvious "distinct constants have disjoint
level sets" statement. **So `m=3,w=2` is a degenerate coding point, and `R_3` governs only it
directly** (sharpening review item S4 in `review_correctness.md`: not only is `m=3` forced, the
resulting code has dimension `k=1`).

### 2c. The anatomy does NOT constrain the maximum — clean negative

Three checks, all negative:

- **Antipodal localization does not force pairing.** Measured share of size-2 fibres that are the
  antipodal pair `\{T,-T\}` (which requires `e_1=0`): `0%` (`n=32`), `0%` (`n=64`), `20%` (`n=128`),
  `2%` (`n=256`). The excess *classes* are antipodal-dominated (`kappa6_census_hua_comparison.md`),
  but the *fibres* are mostly generic accidents. No structural pairing.
- **`max ≤ 2` is false.** `fibre=3` occurs at critical density (`n=64`, one prime in 22). So the
  anatomy cannot prove `O(1)` by exhibiting a rigid pair structure — there is none.
- **The `\binom k2` accidents are not independent (the crux).** A `k`-fibre at `(σ_1,σ_2)` is `k`
  *complete fibres of the single cubic* `f(x)=x³-σ_1x²+σ_2x` lying inside `μ_n` (each triple is the
  root set of `f(x)=e_3`). So the `k` triples are **not** `\binom k2` independent coincidences: they
  are `k` fibres of one map, costing `2(k-1)` conditions total (each extra triple must match
  `(e_1,e_2)`). They **cascade from few conditions**; there is no `k²` divisibility pile-up to force
  `k` small. Multiplicity-one (`v_𝔭=1`, `1046/1046`) says each accident is a *simple* zero — a
  statement about **depth**, orthogonal to how many accidents coexist (same mismatch as
  `baker_fixed_embedding.md` §0.3).

**Verdict on Job 2: the anatomy does not close the gap.** The only bound obtainable is the
disjointness/packing one, which is classical and does not use the anatomy at all.

---

## 3. Job 3 — the higher-moment route

Let `M_j := Σ_z fibre_z^j` (the *fibre*-distribution moments; note these are **not** the paper's
`R_j` — `R_4` counts `4`-tuples of *elements* with equal `p_1,p_2`, whereas `M_4` counts `4`-tuples of
*triples* sharing `(e_1,e_2)`. Different hierarchies; `R_4` does **not** bound `max_z fibre`).
Then `max ≤ M_j^{1/j}`. Since the fibres are `O(1)`-valued, `M_j ≈ M_1 = \binom n3 ≍ n³` for every
`j`, so
```
    max ≤ M_j^{1/j} ≍ n^{3/j}:      j=2 → n^{3/2} (Cauchy),  j=3 → n,  j=4 → n^{3/4},  j=6 → n^{1/2}.
```
- To beat the free bound `n/3` one needs `j≥4`.
- To reach `max ≪ n^{1/2+o(1)}` one needs `M_6 = Σ_z fibre_z^6 ≪ n^{3+o(1)}` — a count of `6`
  pairwise-disjoint triples sharing `(e_1,e_2)`: an **18-variable, 10-constraint** problem.
- **Strictly harder than `R_3`** (6 variables, 2 constraints), and *not* accessible by the same means:
  the dense-zone/Shkredov machinery and the OSV pointwise input both operate at the `R_3` level; there
  is no analogue delivering the 6-fold fibre moment. So the moment ladder is not a route to `O(1)`
  here — and in any case it would only be recovering, with much more work, a bound the packing
  argument gives for free.

---

## 4. The sharpest reachable list bound at `m=3`, and what it means

```
    Λ_max(3)  ≤  ⌊n/3⌋       — unconditional, elementary, no conj:SA   [classical packing]
    Λ_max(3)  =  2 (occasionally 3) at critical density                [measured, 60 primes]
    Λ_max(3)  ≪ n^{3/2}      — the paper's Thm 6.2, conditional on conj:SA   [superseded]
```

**Implication for the paper (feeds `review_correctness.md`).** Theorem 6.2 should be withdrawn or
restated: at `m=3,w=2` it is *weaker than the classical trivial bound and additionally conditional*,
so it contributes nothing. The honest statement is that `R_3≤Cn³` controls the **second moment** of
the fibre distribution — which is the natural object for *average*/typical list behaviour and for the
interleaving recursion — but that **`R_3` does not, and cannot by Cauchy, give a competitive maximum**.

**Where the real gap is.** For the actual challenge (`m=Θ(n)`, `k=ρn`) the packing bound
`\binom nk/\binom mk` is vacuous (≈319 bits at `n=1024,k=256,m=512`), the fibres are no longer
`O(1)`-valued, and the disjointness lemma degrades to "meet in `<k` points," which permits enormous
families. So:

> **The `ℓ^∞` gap is genuine and must be attacked another way.** It is not closed by the accident
> anatomy (§2c), not by the moment ladder (§3), and not by `conj:SA` (which is an `ℓ²` statement).
> `max N(u,v)=O(1)` being strictly stronger than `R_3≤Cs³` (corpus, converse false) is confirmed
> here concretely: at `m=3` the maximum is `2` while the second moment is `≍n³`, i.e. the two are
> separated by the full `n^{3/2}`, and nothing in the second moment sees it.

| item | tag |
|---|---|
| disjointness lemma; `Λ_max(3)≤⌊n/3⌋` unconditional | **[THM, elementary + verified]** |
| generalization: fibre-sets meet in `<m-w` points ⟹ `\binom nk/\binom mk` | **[THM]** — classical bound, not new |
| `max fibre = 2` (occasionally 3) at critical density, no `n`-growth | **[MEASURED, 60 primes, exact]** |
| max grows (3,4,5) in the supercritical band | **[MEASURED]** |
| anatomy (antipodal / multiplicity-one / char-0 vacuity) constrains the max | **[REFUTED]** — §2c |
| `\binom k2` accidents independent ⟹ `k` small | **[REFUTED]** — they cascade from `2(k-1)` conditions |
| `M_6 ≪ n^{3+o(1)}` ⟹ `max ≪ n^{1/2}`; accessible by `R_3` means | **[OPEN / strictly harder]** |
| paper's Thm 6.2 (`n^{3/2}` from `conj:SA`) | **superseded** by the free `n/3` |

**Honest scope.** The proved bound is classical; the genuine contributions here are (i) the
measurement pinning `max=2`–`3` at critical density with the density dependence separated, (ii) the
demonstration that the paper's Cauchy step is strictly worse than free, (iii) the identification of
`m=3,w=2` as the degenerate `k=1` point, and (iv) the **negative** on the anatomy, which tells the
programme not to spend further effort trying to route `ℓ^∞` through accident structure.

*Artifacts:* `experiments/fibre_distribution.py` (histogram, disjointness audit, density scan).
Companions: `review_correctness.md` (S4), `baker_fixed_embedding.md` (depth-vs-count),
`kappa6_census_hua_comparison.md` (antipodal localization), `CharZeroVacuity.lean`.
