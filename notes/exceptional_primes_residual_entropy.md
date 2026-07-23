# The exceptional primes are NOT the residual-entropy anomalies: N_max does not see them — it is a PUN on "degeneracy"

*2026-07-23, residual-entropy probe (Opus depth). Charge: test the falsifiable hypothesis that
the classified exceptional family `{1217,1249,2113,2273,2657}` is EXACTLY the set of primes with
anomalous residual entropy = ground-state degeneracy `N_max > 1`, giving an entropy-theoretic
definition of the family independent of the resultant arithmetic. Companions:
`ENTROPY_ROUND2_CORRECTIONS.md` (the `N_max` third-law reading), `rem_extreme_value.md`
(the `G(z)` fibre object), `pte_bridge_and_pure_products.md` +
`pte_discriminator_predictive_tests.md` + `blockfree_census_B4.md` (the exceptional-set
definition), `FLAGSHIP_PROOF_LEDGER.md` §6 (C1). New script + data:
`experiments/exceptional_residual_entropy.py`, `experiments/exceptional_residual_entropy_m{8,10}.json`.
All numeric rows `[MEASURED]`, exact integer enumeration, `n=32`, `w=4`, `Σ G = C(n,m)` asserted
every prime. Tags per line.*

---

## 0. VERDICT — FAILS (with a PUN-GUARD strike)

**The characterization FAILS. Residual entropy `S = log₂ N_max` does not detect the exceptional
family — in either direction, at the exact parameters where the family is defined.** `[MEASURED]`

- **`m = 8` (the family's home parameter):** the ground state is the condensate `z = 0`, with
  `G(0) = Λ₀ = C(n/8, m/8) = C(4,1) = 4` for **every** prime, and it is the **unique** argmax, so
  `N_max = 1` for all five exceptionals AND for 30/31 generics. Residual entropy is **zero for
  everyone**. The one prime with `N_max > 1` (`p = 97`, `N_max = 209`) is **not** exceptional.
  → exceptional `⇏` `N_max > 1`, and `N_max > 1 ⇏` exceptional.
- **`m = 10` (where `2657` lives, `8 ∤ m` so the condensate is empty, `G(0)=0`):** the argmax sits
  in the gas, and `N_max = 112` (a fixed dilation-orbit count) for **all 13 primes tested** —
  the five exceptionals `{1217,1249,2113,2273,2657}` have `N_max = 112` **identical to** generics
  `1153, 1409, 2593, 3169`. The family is invisible in `N_max` (and in `Λ_max`, all `= 3`).

**Why:** `N_max` is fixed by `(m mod d₀)` and the argmax's orbit stratum (`z=0` → `1`; a gas
dilation orbit → a multiple of `n`) — it is **prime-independent within the residue class** and
carries **no** arithmetic information about the family. The exceptional signal lives in a
**different observable**: the block-free *collision count* `Σ_{z} \binom{G_{bf}(z)}{2}` with a
monoprime resultant signature — the **tail** of the fibre distribution, not its **top**.

**PUN-GUARD strike (§5):** "residual entropy = exceptional" conflates two different degeneracies —
the *multiplicity of the maximal fibre* (`N_max`, top of the distribution) versus the *existence
of a special sub-maximal collision* (a gas fibre of size ≥ 2 with monoprime `Res`). They share the
word "degeneracy" and nothing else; the measurement shows them numerically uncorrelated. This is a
**vocabulary re-encoding, not an independent characterization** — precisely the failure mode
`ENTROPY_ROUND2_CORRECTIONS.md` closes with ("unreliable when they rest on shared vocabulary").

**Best true residue (§3, PARTIAL, weaker + different object):** at `m=8` a one-way containment
holds — every exceptional has block-free *bulk* (gas) max fibre `Λ_bulk = 2`. But (i) that is
`Λ_max` (energy), **not** `N_max` (degeneracy); (ii) it fails to separate — every small live-gas
prime `p ∈ {97..673}` also has `Λ_bulk ≥ 2`; (iii) `2657` needs `m=10`. So even the salvage is
not the hypothesis and not a clean characterization.

**Consequence for C1 (§4):** the residual-entropy route yields **no** sparsity handle the resultant
route lacks. `N_max` is the `O(1)` condensate/`Λ₀` slice that norm-rigidity (T1) already owns; it
does not touch the quenched `N̄` where C1's genuine residual lives (T4 high-degree sector). It
re-labels the solved slice and misses the object that defines the family.

---

## 1. Pinned definitions (both, on the same object, at the same parameters)

### 1(a). The exceptional set — arithmetic definition and EXACT parameters `[from corpus]`

Sources: `pte_bridge_and_pure_products.md` §§1–2, `pte_discriminator_predictive_tests.md` §§2–4,
`blockfree_census_B4.md` (addendum), `experiments/f2_exceptional_check.py` header,
`FLAGSHIP_PROOF_LEDGER.md` §6.

- **Parameters:** `n = 32`, window `w = 4`, subset size `m = 8` (`m = 10` promotes `2657` — which
  is `m=10`-only — and strengthens all five). Domain `μ_32 ⊂ F_p^*`; requires `p ≡ 1 (mod 32)`,
  i.e. `f = ord_32(p) = 1` (complete splitting — the census literally cannot run otherwise, a
  construction constraint, not a theorem, `f2_exceptional_check.py`). **Block-free** stratum:
  the subset is not a full `μ_8`-coset (`{r, r+4, …, r+28}`; there are exactly 4 such at `m=8`).
- **Definition:** `p` is **exceptional/family** iff there exists a block-free difference
  `f_D = 1_M − 1_{M'}` (`|M|=|M'|=m`) with equal first-`w` power sums `E_j(M)=E_j(M')` in `F_p`
  (`j=1..4`) — a **generalized PTE-degree-4 solution on `μ_32`** — **whose window resultant is
  monoprime-saturated**:
  `N = Res(Φ_32, f_D) = ±2^a · p^{⌈w/2⌉} = ±2^a·p²`, with `p` the **sole** odd prime factor,
  `v_p(N) = 2`. `[MEASURED/VERIFIED 5/5]`
- **The five:** `{1217, 1249, 2113, 2273, 2657}`. Necessary conditions: `p ≡ 1 mod 32`, `p` above
  the generic gas-death (`p ≳ 600`), and a monoprime block-free collision exists. **No cheap
  congruence/order invariant separates them** (`v₂(p−1) ∈ {5,6}`; `ord₃(p)`, `p mod 64/128` all
  vary) — the resultant is the **sole** known discriminator (`pte_discriminator` §4). The family is
  **bounded-`p`** (no fresh colliders in `(2273, 20000]` at `m=8`; extinguishes).

### 1(b). Residual entropy / ground-state degeneracy `N_max` `[from corpus]`

Source: `ENTROPY_ROUND2_CORRECTIONS.md` ("what survives", third-law line);
`rem_extreme_value.md` (the `G(z)` object); `crystallization_probe.py` (the same fibre count).

- **Fibre object:** `G(z) = #{ M ⊂ μ_n : |M| = m, (E_1,…,E_w)(M) ≡ z ∈ F_p^w }`.
- **Ground-state energy:** `Λ_max = max_z G(z)` (= worst-case list size; `Z(k)=Σ_z G(z)^k`,
  `k = β`, `Λ_max` = `T→0` ground state).
- **Ground-state degeneracy:** `N_max = #{ z : G(z) = Λ_max }`.
- **Residual entropy (third law, exact):** `S(T→0) = log₂ N_max`. The corpus banked this at `w=2`,
  where the gas argmax gives `N_max` = a **dilation-orbit size** (`= n`, `n/2`, or sums), so
  `S ≈ log₂ n`; the `4|m` condensate case had `N_max = 1` (`ENTROPY_ROUND2` table).

### 1(c). Same object, same parameters — confirmed

To test 1(b) against 1(a) honestly we compute `Λ_max` / `N_max` for the **`w=4`** fibre object
`G(z)`, `z = (E_1,E_2,E_3,E_4) ∈ F_p^4`, at `n=32`, `m ∈ {8,10}` — the **identical** parameters and
identical power-sum map that define the exceptional set. `Λ_max` here reproduces the census's
`w4 max` column (`blockfree_census_B4.md` §2) exactly: e.g. block-free bulk `Λ = 2` at the family
primes, `Λ = 1` (E₄-injective) at `p ≥ 2593`. So the two quantities are read off **one** object.

> **Parameter reconciliation (load-bearing).** The corpus's banked `N_max` numbers are `w=2`; the
> family is `w=4`. Testing the hypothesis at `w=2` would be a category error (different object). We
> therefore recompute `N_max` at the family's own `w=4`, `m∈{8,10}`. This is the crux the charge
> demanded be pinned: **the two are now on the same object at the same parameters.**

---

## 2. The computed table `[MEASURED, exact]`

Range logged: all primes `p ≡ 1 (mod 32)` in `[97, 4000]` (36 primes) plus a fresh-band spot check
`{4001,4993,6113,7297}`, at `m=8`; a targeted `m=10` subset (all five exceptionals + spanning
generics `{97,193,353,641,1153,1409,2593,3169}`). No primes dropped inside the ranges (the
`p⁴ < 2⁶²` int64-key cap excludes nothing below `p ≈ 1.6·10⁵`). `*` = exceptional.

### `m = 8` (condensate parameter, `8 | m`, so `Λ₀ = C(4,1) = 4`)

| p | exc | Λ_max | **N_max** | argmax z=0 | G(0) | Λ_bulk (z≠0) | N_max_bulk | Λ_bf_bulk |
|---|---|---|---|---|---|---|---|---|
| 97 |  | 4 | **209** | yes | 4 | 4 | 208 | 4 |
| 193 |  | 4 | **1** | yes | 4 | 3 | 32 | 3 |
| 257 |  | 4 | **1** | yes | 4 | 2 | 5920 | 2 |
| 353 |  | 4 | **1** | yes | 4 | 3 | 32 | 3 |
| 449 |  | 4 | **1** | yes | 4 | 2 | 208 | 2 |
| 577 |  | 4 | **1** | yes | 4 | 2 | 96 | 2 |
| 641 |  | 4 | **1** | yes | 4 | 1 (inj) | — | 1 |
| 673 |  | 4 | **1** | yes | 4 | 2 | 64 | 2 |
| 769…1153 |  | 4 | **1** | yes | 4 | 1 (inj) | — | 1 |
| **1217** | * | 4 | **1** | yes | 4 | **2** | 32 | **2** |
| **1249** | * | 4 | **1** | yes | 4 | **2** | 608 | **2** |
| 1409…2081 |  | 4 | **1** | yes | 4 | 1 (inj) | — | 1 |
| **2113** | * | 4 | **1** | yes | 4 | **2** | 32 | **2** |
| **2273** | * | 4 | **1** | yes | 4 | **2** | 32 | **2** |
| 2593 |  | 4 | **1** | yes | 4 | 1 (inj) | — | 1 |
| **2657** | * | 4 | **1** | yes | 4 | **1 (inj)** | — | **1** |
| 2689…7297 |  | 4 | **1** | yes | 4 | 1 (inj) | — | 1 |

- **`N_max = 1` for all five exceptionals and 30/31 generics.** The condensate `z=0` is the unique
  ground state at every prime (`G(0) = Λ₀ = 4` exactly, no sporadic excess at `z=0` for `m=8`).
  Residual entropy `= 0` universally. `[MEASURED]`
- The lone `N_max > 1` is `p=97` (`N_max=209`) — the smallest, densest prime (`A ≫ 1`), where the
  bulk ties the condensate. **Not exceptional.** A false positive for the hypothesis.
- The family signature is entirely in `Λ_bulk = 2` (a surviving gas collision past death) — but so
  is every small prime `≤ 673`, and `2657` is `Λ_bulk = 1` here (needs `m=10`).

### `m = 10` (`8 ∤ m` ⇒ condensate empty, `G(0)=0`, argmax in the gas)

| p | exc | Λ_max | **N_max** | argmax z=0 |
|---|---|---|---|---|
| 97 |  | 8 | **96** | no |
| 193 |  | 4 | **192** | no |
| 353 |  | 4 | **96** | no |
| 641 |  | 3 | **112** | no |
| 1153 |  | 3 | **112** | no |
| **1217** | * | 3 | **112** | no |
| **1249** | * | 3 | **112** | no |
| 1409 |  | 3 | **112** | no |
| **2113** | * | 3 | **112** | no |
| **2273** | * | 3 | **112** | no |
| 2593 |  | 3 | **112** | no |
| **2657** | * | 3 | **112** | no |
| 3169 |  | 3 | **112** | no |

- **All five exceptionals have `N_max = 112`, identical to generics `1153, 1409, 2593, 3169`** (and
  to each other). `Λ_max = 3` for all `p ≥ 641`. The family is **completely invisible** in both the
  ground-state energy and its degeneracy. `[MEASURED]`
- `N_max = 112 = 3·32 + 16` is a fixed dilation-orbit count (three generic orbits + one `e₁=0`-line
  half-orbit) — **the same value for every prime** past the small-`p` transient. It is a rigid
  finite-group quantity (the `μ_32`-scaling symmetry of `rem_extreme_value.md` §3.2), carrying zero
  `p`-arithmetic. Residual entropy `= log₂ 112 ≈ 6.8` bits for **everyone**.

**Cross-check against banked numbers.** Block-free `Λ_max` reproduces `blockfree_census_B4.md` §2
exactly: `Λ_bf = 2` bulk at `{1217,1249,2113,2273}`, E₄-injective (`Λ_bf=1`) at `p ≥ 2593`, and the
`1249` bulk `N_max_bulk = 608` matches the census's "608 pairs" cell. `G(0)=Λ₀=4` matches the
char-0 lemma `C(n/8,m/8)` (`rem_extreme_value.md` §7.1 specialised to `w=4 ⇒ d₀=8`). The engine is
validated against the corpus's own numbers.

---

## 3. Adjudication — (b) FAILS, with a (c)-style one-way containment on a DIFFERENT object

**(a) HOLDS? No.** Not even close. `{exceptional}` and `{N_max>1}` are disjoint-ish coincidentally:
at `m=8` they are `∅`-overlap in the "anomaly" sense (all exceptionals sit at `N_max=1`, the modal
value); at `m=10` they are trivially-equal-for-everyone (`N_max=112` universal). No separating
power in either regime.

**(b) FAILS — residual-entropy anomalies are a DIFFERENT set from the exceptional family.**
`[MEASURED, decisive]`
- The `N_max`-anomaly at `m=8` is `{97}` — a small dense prime, not in the family.
- At `m=10` there is no `N_max`-anomaly at all (uniform), so the family cannot be recovered.
- The controlling variable for `N_max` is `(m mod d₀)` + argmax stratum, **not** `p`'s arithmetic.

**(c) A PARTIAL containment survives, but on `Λ_max` not `N_max`, and it does not separate.**
At `m=8`: `p` exceptional `⇒` block-free bulk `Λ_bulk(p) = 2` (a gas collision persists). But
`{Λ_bulk ≥ 2}` at `m=8` `= {97,193,257,353,449,577,673, 1217,1249,2113,2273, …}` ⊋ family: every
live-gas small prime is included, and `2657 ∉` (needs `m=10`). So this is
`{exceptional} ⊂ {Λ_bulk≥2} ∩ {p > gas-death} ∩ {monoprime Res}` — i.e. the containment only
becomes an equality after re-imposing the **full resultant/gas-death definition**. It re-labels,
it does not characterize. And it is an **energy** (`Λ_max`) statement, not the hypothesis's
**entropy** (`N_max`) statement.

> **Neutral structural lemma (the honest yield).** At the exceptional-set parameters the ground
> state of the `w=4` fibre chain is the `μ_8`-coset condensate `z=0` (energy `Λ₀ = C(n/8,m/8)`,
> `[THM]` char-0 lemma), which is **prime-independent and non-degenerate** (`N_max=1`) whenever
> `d₀ | m`, and is empty (`G(0)=0`) with a **prime-independent gas ground state** (`N_max` = fixed
> dilation-orbit count) whenever `d₀ ∤ m`. In neither case does the ground-state degeneracy carry
> the family's arithmetic. The family is a property of the **collision count in the sub-dominant
> gas tail**, a `2`-point function, orthogonal to the `1`-point ground-state statistics
> `(Λ_max, N_max)`.

---

## 4. Sparsity assessment — does the entropy route bound `|exceptional set|`? No.

The charge asks whether `N_max > 1` is a codimension/coincidence condition that would bound the
family's density better than the resultant definition, and whether it touches the quenched `N̄`.

- **`N_max > 1` is NOT a rare/codimension condition here.** At `m=10` it holds for **every** prime
  (`N_max=112`); at `m=8` it holds for **no** prime past the smallest (`N_max=1`). It is not a
  sparse event at all — it is a bulk property flipped by `m mod d₀`. It therefore supplies **zero**
  sparsity information about the family. A characterization that is universally true (or universally
  false) cannot count anything.
- **The genuine sparsity handle is the one the corpus already owns**, and the entropy route neither
  reproduces nor improves it: the monoprime resultant `Res(Φ_32,f_D)=±2^a p²` is an `F_p`-point of
  an explicit `0`-dimensional scheme (a Chebotarev/PTE splitting coincidence), **bounded-`p`** by
  the archimedean height ceiling `|N| ≤ (2k)^{n/4}` ⇒ `p ≤ (2k)^{n/(2w)}`
  (`pte_bridge` §3, `f2_exceptional_check.py`). That is the real codimension statement; it is what
  makes the family finite/sparse. Residual entropy is silent on it.
- **It does not touch the quenched `N̄` — it re-labels the `Λ₀` slice.** `N_max` here is read off
  the **condensate / fixed-word** part of the distribution — exactly the `O(1)` slice `Λ₀` that
  T1 norm-rigidity already controls (`FLAGSHIP_PROOF_LEDGER.md` §6: `Λ₀ ≤ 6` is "a negligible
  `O(1)` slice of `|Γ| ~ 2.7·10⁴`"). C1's live residual is the **moving cluster** `N̄` (T4
  high-degree line sector), which is a collision/agreement count, not a ground-state degeneracy.
  So the entropy characterization, even the salvaged containment, lands on the **already-solved**
  side of C1 and misses the open object entirely. **It does not help C1.**

**Adversarial bottom line:** the route re-encodes the `Λ₀` condensate in thermodynamic vocabulary
and would, if anything, mislead — inviting one to think "third-law-obeying = generic, violating =
exceptional" when in fact **all** primes obey the third law at `m=8` and **all** violate it
(equally) at `m=10`, independent of the family.

---

## 5. PUN-GUARD audit

**Is "residual entropy = exceptional" a genuine structural equivalence or a vocabulary re-encoding?
— A re-encoding (a pun). `[GUARD STRIKE]`**

The hypothesis rides one word, "degeneracy", across two distinct objects:

| | ground-state degeneracy `N_max` | exceptionality |
|---|---|---|
| what it measures | multiplicity of the **maximal** fibre: `#{z : G(z)=Λ_max}` | **existence** of a block-free fibre `G(z) ≥ 2` with monoprime `Res` |
| location in distribution | the **top** (1-point extremal statistic) | the **sub-dominant gas tail** (a 2-point collision count) |
| `p`-dependence | none within a residue class (orbit-size, `m mod d₀`) | a sparse arithmetic (Chebotarev/PTE) event |
| measured value | `1` (`m=8`) or `112` (`m=10`), family = generic | flips exactly on `{1217,1249,2113,2273,2657}` |

They coincide in **name** ("degenerate ground state" vs "degenerate/coincident subsets") and in
**nothing measurable** — the table shows them uncorrelated. Transferring the family's arithmetic to
`N_max` because both are called "degeneracy" is exactly the PUN the methodology bars (§5 PUN-GUARD),
and the specific failure `ENTROPY_ROUND2_CORRECTIONS.md` warns of: *the physics reading is reliable
as an exact correspondence (`k=β`, `Λ_max`=ground energy) and unreliable on shared vocabulary
("gap", "freezing", and here "degeneracy").* The real degeneracy `N_max` is genuine; its
identification with the exceptional set is not.

There is a **true** thermodynamic statement nearby, and it is the neutral lemma of §3: the family
is a property of the **partition-function tail** (`Σ_z \binom{G(z)}{2}` = the `k=2` collision
moment on the block-free stratum, with an arithmetic refinement), not of the **ground state**. That
is a different observable from residual entropy, and the corpus already has it (the census `r`
ratio, the resultant). No new independent characterization is produced.

---

## 6. Status ledger

| # | claim | tag | scope |
|---|---|---|---|
| 1 | exceptional set def: `n=32,w=4,m=8(/10)`, block-free, monoprime `Res(Φ_32,f_D)=±2^a p²` | `[from corpus, VERIFIED]` | `pte_bridge`, `pte_discriminator`, FLAGSHIP §6 |
| 2 | `N_max` def = `#{z:G(z)=Λ_max}`, residual entropy `=log₂N_max`; recomputed at family's `w=4` | `[from corpus + MEASURED]` | same object, same params (§1c) |
| 3 | `m=8`: `N_max=1` for all 5 exceptionals AND 30/31 generics; sole `N_max>1` is `p=97` (not exc.) | `[MEASURED, exact]` | 36 primes `[97,4000]` + fresh band; 0 dropped |
| 4 | `m=10`: `N_max=112` (and `Λ_max=3`) for all 5 exceptionals AND all generics tested | `[MEASURED, exact]` | 13 primes, targeted |
| 5 | LITERAL hypothesis (exceptional ⟺ `N_max>1`) — **FAILS** both directions | `[MEASURED, decisive]` | — |
| 6 | one-way containment exceptional ⇒ `Λ_bulk=2` at `m=8`, but `Λ_max` not `N_max`, and non-separating | `[MEASURED, PARTIAL]` | small live-gas primes share it; `2657` needs `m=10` |
| 7 | `N_max` gives no sparsity handle; re-labels the `O(1)` `Λ₀` slice; does not touch quenched `N̄`; does not help C1 | `[DERIV]` | FLAGSHIP §6 |
| 8 | "residual entropy = exceptional" is a PUN on "degeneracy" (top-of-distribution vs tail-collision) | `[GUARD STRIKE]` | methodology §5 |
| 9 | `G(0)=Λ₀=C(n/8,m/8)=4` at `m=8` (unique argmax); condensate is the prime-independent ground state | `[MEASURED = THM char-0 lemma]` | `rem_extreme_value` §7.1, `d₀=8` |

**Net.** The residual-entropy definition of the exceptional family does **not** exist: `N_max` is a
prime-independent orbit/condensate count that is identical on family and generic primes at the
family's own parameters. The exceptional set is a property of the collision-count tail (the census
`r`, the monoprime resultant), a genuinely different observable. The proposed equivalence is a pun
on "degeneracy"; it produces no independent characterization and no sparsity argument, and it lands
on the already-solved `Λ₀` slice rather than C1's open `N̄`. Honest outcome, recorded as a neutral
structural lemma (§3): the family is invisible to the ground state; it lives in the tail.
