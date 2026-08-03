# HANDOFF — 2026-08-03: the bound chain, and the closure of the crystallography family

Nineteen commits, `c546f3f` … `2388954`. Full `lake build` green (3707 jobs). Ledger 530
claims, lint clean, 0 problems. Analysis-quarantine lint clean.

**BIT-GAIN ON `harith`: ZERO.** Not one result below moves the prize. But one of them
**strictly improves the corpus's best proved bound on `Λ_max`**, which had not happened
before, and it is certified.

`Proxigap/Domain/HANDOFF.md` remains the program-level handoff. Nothing here supersedes it.

---

## 1. The headline: the bound chain

The corpus's best unconditional bound on `Λ_max` was `WorstCase.lambdaMax_mul_choose_le'`
plus its duality-improved partner. **It turns out to be the weakest member of a
well-developed family, and the family had never been invoked.**

**The opening.** Members of one syndrome fibre are agreement sets of *distinct* RS codewords
of degree `< k`, and two such agree on `≤ k−1` points. So `|M ∩ M'| ≤ m−w−1`, hence
`|M \ M'| ≥ w+1`:

> **The fibre is a binary constant-weight code** — length `n`, weight `m`, minimum Johnson
> distance `d = w+1`. So `Λ_max ≤ A(n, 2(w+1), m)`.

Twice as strong as the BCH route (`i ≥ ⌈(w+1)/2⌉`). And the constant-weight **Johnson
bound** at `δ = w+1` is `C(n,m−w)/C(m,m−w)` — `lambdaMax_mul_choose_le'` verbatim. The
corpus had been calling its bound "a packing bound" without noticing it *is* the Johnson
bound for an explicit code, at which point the rest of coding theory applies.

### The chain, in order

| step | what it is | status |
|---|---|---|
| Johnson / packing | the incumbent | Lean, `WorstCase.lean` |
| **Delsarte LP** | strictly beats it at 38/98 cells | validated against 7 published `A(n,2d,m)`, tight at 5 |
| **exact dual certificates** | makes those *theorems* | 98/98 certified, exact rationals |
| **arithmetic restriction** | up to 141×, exact at 18/50 | the biggest single gain |
| ~~local recursion~~ | **RETRACTED — circular** | see §4 |
| dilation closure | condensate only, exact at 26/50 | complementary regime |

**Certified best at `n=32, m=8, p=1153`:**

```
        w = 1      420732      (truth  11548)
        w = 2        3596      (truth     60)
        w = 3        1271      (truth     28)
        w = 4           4      (truth      4)   EXACT
```

Cumulative certified improvement over the incumbent: `1.0×, 9.0×, 2.8×, 110×`. Best bound
equals true `Λ_max` at 18 of 50 cells.

### 1a. Certification is the standard, and it is met

LP duality means **any feasible dual certifies the bound** — optimality is not needed. The
dual is `min μᵀz` s.t. `z ≥ 0`, `−Σ_k z_k Q_k(i) ≥ 1`. At the exact optimum `z` sits on a
vertex where rounding breaks feasibility, so solve with a strict margin to move it interior,
rationalise, then re-verify every inequality in exact rational arithmetic with the
eigenvalues `Q_k(i) = μ_k P_i(k)/v_i` carried as exact `Fraction`s. **98/98, zero failures.**

Caveat: exact rationals in **Python, not Lean** — mathlib has neither Eberlein polynomials
nor the Johnson scheme.

### 1b. The arithmetic restriction — the one thing the literature cannot have

For `M, M'` in a fibre at distance `i`, put `A = M\M'`, `B = M'\M`: disjoint `i`-subsets
with `E_w(A) = E_w(B)`. Conversely disjoint `A, B` with equal syndrome plus a common part
`K` of size `m−i` (exists iff `m+i ≤ n`) gives a fibre pair at distance `i`. So

> **relation `i` achievable ⟺ `m+i ≤ n` and two disjoint `i`-subsets share a syndrome**

and every unachievable `i` forces `a_i = 0`. **It bites exactly where it matters**: the LP is
dominated by the *small* relations, and those are what the arithmetic forbids, since a short
difference must be an extremely sparse element of an index-`p^w` condition. At `n=32, m=8`:
`w=2` loses relation 3; `w=4` loses 5, 6 and 7.

**Exclusions must be certain**, so achievability is decided by exhaustive enumeration; over
budget the relation is *included* (conservative). Cells carrying such an inclusion are
flagged `?`.

### 1c. Dilation closure — from the corpus's own theorem

G3 gives the symmetry group as exactly the dilation group of order `n`, and dilation sends
`z` to `(λz₁, λ²z₂, …)`, so **fibre(0) is carried to itself**. Hence `M ∈ fibre(0)` implies
every `rot_k(M)` is too, and distinct members must be at achievable distance:

```
M ∈ fibre(0)  ⟹  ∀k:  rot_k(M) = M   or   m − |M ∩ rot_k(M)| ∈ Allowed
```

**Exact on fibre(0) at 26/50, and 8/8 at `w = 4`** — exactness monotone in `w` (5/17, 5/14,
8/11, 8/8). Beats the `max_z` chain as a fibre(0) bound at 16 cells, every one exactly.

**And useless at small `w`**: median slack 1438×, max 2,490,496×. The complementarity is the
content — **LP+arithmetic is strong at small `w`, dilation closure at large `w`**, because
`Allowed` is wide at small `w` (LP has work, rotations unconstrained) and narrow at large `w`
(LP has little left, rotations pinned). Large `w` is the prize direction.

**It bounds `fibre(0)`, NOT `max_z`.** Upgrading needs argmax`=0`, which is measured under
two hypotheses and unproved (§3).

---

## 2. Lean: `Proxigap/Domain/ConeMeasure.lean`

Five theorems, sorry-free, standard axioms (`propext, Classical.choice, Quot.sound`), no
`native_decide`, field-agnostic (pure `ℕ`, outside the quarantine).

- **The cone identity.** C1's shape factors `f_j = C(N−j−1,K−j)/C(N,K)` sum to **exactly
  `m/n`**. Reindexing `t = K−j`, `N = e+k+2`, `K = k+1` makes it subtraction-free and it
  splits into `cone_sum` (hockey stick, Pascal induction) and `cone_absorb` (absorption,
  `Nat.add_one_mul_choose_eq`). Previously verified numerically at five `(n,m)` points; now a
  theorem for all `1 ≤ K ≤ N−1`.
  **The reusable part: C1's target is an *expectation*** — `f_j/(m/n)` is a probability
  measure on shells, C1 is `E_π[N_{4j}(z)] ≤ n/m`, and the corpus's `(n/4−m/4+1)/(m/4)` is
  that `n/m` in shifted coordinates.
- **The moment bound.** `pow_le_moment` and `moment_lt` — if the `k`-th moment is `< c^k`
  then *every* fibre is `< c`. The perfect-hash technique with an empty hypothesis slot.

---

## 3. Structure results

- **`Λ_max = Λ₀ + n·N_sp` exactly, 38/38 primes**, argmax always `z=0`. `Λ₀ = C(4,2) = 6`
  at n=16; `C(8,2) = 28` at n=32, with exactly `60 = 28+32` at the eight sporadic primes.
  Residual entropy plus excitations, no cross term. **Perfectly bimodal — 28 or 60, nothing
  between, across 23 primes** — textbook first-order with zero interpolation.
- **`argmax_z N(z) = 0` is FALSE in general.** Five non-degenerate counterexamples, all at
  `p < n²`. **Refined: holds 63/63 when `d₀ = 2w` divides *both* `n` and `m`, and `p ≥ n²`.**
  Both hypotheses sharp; `d₀ | n` is needed too (the `w=3` failures have `d₀ = 6 ∤ 2^v`,
  which also confines the statement to `w` a power of 2). MEASURED, not proved.
- **The degenerate half is a theorem (char 0):** a vanishing sum of `2^v`-th roots of unity
  is a sum of antipodal pairs, so `p₁ = 0` forces `m` even; each pair contributes `2x²` with
  `x² ∈ μ_{n/2}`, again a 2-group, so `p₂ = 0` forces `4 | m`; inducting, `d₀ = 2w | m`.
  Hence `N(0) = 0` across non-divisible cells and any `N(0) > 0` there is a char-`p`
  coincidence — the object `N_sp` counts.
- **Fourier positivity is NOT the mechanism.** `S(u) ≥ 0` would imply argmax`=0`; it fails
  everywhere (up to 5008 of 9409 with negative real part, `min Re S = −410.7`,
  `Σ|S|/ΣS = 7.13`).
- **The exceptional set DENSIFIES**: 26.7% → 47.8% → 53.1% at n = 16, 32, 64. **`C1.RESIDUE`
  REFUTED** on its sparseness clause; tracking and no-glass survive and are re-banked. Nine
  dependent claims retargeted onto the successor, one `needs` edge dropped. **The audit is
  not discharged** — every retargeted edge is provisional, and `SA.TARGET` /
  `SA.TARGET.REDUCED` carry `implies` edges asserting Conj:SA ⟹ C1 while `GAP.SA.TO.C1`
  (THM) says it does not. That tension predates this and is unresolved.
- **Two n=32 facts did not survive to n=64.** "The minimal vector generates `Λ₁`" is 22/23
  at n=32 but **3/49 at n=64** (`|N|/p` picks up an extra split prime; not evidence against
  `h=1` — in dimension 32 a norm-`p` generator is a long vector while the minimum is 3–5).
  And `λ² ∈ {4,5}` becomes a **trichotomy `{3,4,5}`**, with `λ²=3` holding at exactly the
  three primes where the minimal vector *is* a generator.
- **The conflicts are TREE-GENERIC.** Occupation profile `o_j` vs a same-size random
  baseline: 1.0070 ± 0.073 over 87 primes, within 1% of chance at every `n`. **Closes the
  standing ultrametric question negatively.** (`o_j` is a `μ_n`-orbit invariant, so it is a
  legitimate observable on the right unit.)
- **`λ₁² = 4` ⟺ `(1−ζ) | λ₁`**, 23/23 — a one-line parity fact, not lattice geometry. And
  `k = v_{(1−ζ)}(λ₁)` grades the sector: `k=0 → 0/12` sporadic, `k=1 → 4/7`, `k≥2 → 4/4`.
- **Extremal family, exhibited and proved:** `m | n`, `w = m−1` ⟹ `Λ_max = n/m` exactly,
  attained by the `n/m` cosets of `μ_m`. Corollary: **at `w = m−1` there are no sporadics.**
  At `k=1`, i.e. rate → 0 — the opposite corner from the prize, so it demonstrates the
  predicted shape rather than progress.

---

## 4. Errors and retractions — read this section

Five, and the pattern in them is the most transferable thing in this handoff.

1. **The local recursion was CIRCULAR** (`63c3e02`). It read
   `Λ_max(n,m,w) ≤ 1 + Σ_i C(m,i)·Λ_max(n,i,w)`, and at `i = m` the RHS contains the LHS:
   `X ≤ A + X` is vacuous as a derivation. 37 of 50 cells affected, **including the whole
   `n=32, m=8` column**, so its headline `32364 → 1457` and `3596 → 841` are withdrawn.
   The non-circular fix (bound the inner count by a constant-weight code on the *complement*
   domain, giving `A(n−m, 2(w+1), i)` — no self-reference, and **uniform in `p`**) is valid
   but **loses at 0/50 cells**. Direction closed.
   **An assertion `bound ≥ truth` CANNOT detect circularity** — a bound built from the truth
   satisfies it by construction. The check that would have caught it is a dependency audit:
   *does the unknown appear on both sides?*
2. **A p-specific bound compared against a multi-prime maximum** produced apparent
   *violations* (bound 1 vs "truth" 3). Category error in the comparison, not the bound.
   Fixed by recomputing the truth at the matching prime plus a permanent hard assertion.
3. **`min(max_z bound, condensate bound)`** — conflating two different objects, yielding
   "`Λ_max ≤ 0`". The assertion passed because it checked the *right* quantity; the fault was
   downstream. **An assertion protects the quantity it names and nothing after it.**
4. **Two overstatements caught before reporting**: comparing the LP against the *direct*
   packing bound only (52 wins → 38 once complementation is included), and crediting the LP
   for **free integrality flooring** (57 → 35). *A bound comparison is only honest against
   the best FREE version of the incumbent, and "free" includes trivial integrality.*
5. **A statistic that could not fail.** The first tree statistic was the geometric mean of
   `o_{j+1}/o_j`, which **telescopes** to `|S|^{1/v}` — support size only, zero shape
   content — returning exactly `1.0000` at 87/87 primes by construction. Only the
   implausible exactness exposed it.

---

## 5. The crystallography family is CLOSED

Six literature scans (`notes/LITREVIEW_crystal_defects_and_third_law.md`, parts 1–6).
Audited **by technique category**, which is the stronger closure:

| category | verdict |
|---|---|
| counting / uniqueness | **no counting theorem exists** — direct methods are a search heuristic; homometry has no counting bound |
| uncertainty | banked in Lean; extremisers are *single blocks*, not the crystal; BCH already tight (RS is MDS) |
| symmetry / selection rules | renamings (systematic absences = the coset law; Pontryagin unifies it with the `v_2` grading) |
| momentum conservation under folding | banked in Lean (`ANGULAR.MOMENTUM.THM`) |
| dispersion / band structure / zone edge | killed (`NO.DOUBLER…`); effective mass and van Hove die downstream |
| variational (Peierls) | mismatch — period set by *filling* there, by *constraint count* here |
| transport (Umklapp) | foreclosed — rates need a time axis |
| **convex duality (Cohn–Elkies)** | **the one live item — and it fired (§1)** |

Also dead: Kröger–Vink (labelling grammar), defect association (`exp(−ΔH/kT)`, foreclosed by
p-flatness), F-centres (Mollwo–Ivey unsourceable), diamond defects, RSA (irreversibility is
essential; our dynamics are reversible Kawasaki), QCM (needs "thin vs acoustic wavelength"),
Bragg–Williams (thermal, pre-foreclosed), atomic scattering factor (identical unit points ⟹
`f ≡ 1`, nothing to correct).

**The sentence that explains the whole week:** classical homometry fixes *all `n`*
frequencies with phase destroyed; our syndrome fixes the *first `w`* with phase kept. Ours is
strictly weaker, so **`Λ_max` upper-bounds the classical homometric multiplicity** —
crystallography never needed our bound, so it never proved it.

**Sayre died twice, independently**: algebraically (removes no 0/1 point; the equivariant
certificate space is `2^17.5` *larger* than the brute force it replaces) and
crystallographically (`ρ² = ρ` is a genuine restriction only because real density is
continuous — we have no relaxation to prune, so the identity holds for every candidate).

**Calibration worth keeping:** extensive residual entropy in an ordered crystal is the
*textbook* case (ice, solid CO, spin ice), not a pathology. Say "extensive residual entropy",
not "third-law violation".

---

## 6. Hückel, and the Hamiltonian foreclosure

Aromaticity was the **first topic all week absent from the ledger.** The identification is
exact: the molecular orbitals of an `n`-ring *are* our characters, so

```
E_j(M) = 2β · Re p_j(M)
```

**The syndrome's `j`-th coordinate is the Hückel energy at hopping range `j`.** Hückel's
4n+2 rule is itself only the degeneracy pattern of `ℤ/n` under `k ↦ −k`.

**Not aromatic.** Crystalline ⟹ `E_j = 0` identically for `d₀ ∤ j` — `psum_block_eq_zero`
read as an energy — so the crystal sits at *exactly* the non-aromatic reference. `min E_1`
is strictly negative everywhere, so it is not even the ground state; and `E_1 = 0` fails to
characterise it (15820 subsets vs 28 crystalline at `n=32,m=8`).

**The foreclosure, worth more than the answer.** For `H = Σ_j c_j(D^j + D^{-j})` the energy
is `Σ_j c_j·2Re p_j(M)`. To have the full crystalline set as ground-state manifold, `H` must
be constant on all `Λ₀` of them — which happens exactly when `H` is supported on ranges *not*
divisible by `d₀`, giving the constant 0, where a set 565–3955× larger shares it. Supporting
`H` on ranges divisible by `d₀` breaks the degeneracy and selects one coset choice. **No
operator in this family has the crystal as its ground-state manifold** — the natural route to
giving the model a Hamiltonian is closed, by a degeneracy argument rather than candidate
elimination.

Why the vocabulary matched but the physics never did: the model's closed shell is closure
under a **subgroup**; aromaticity's is closure under an energy-ordered **interval**.

---

## 7. Also settled

- **The beyond-Johnson action item is BLOCKED, not merely unverified.**
  `Dictionary.card_fibre_le_listSize` runs `fibre ≤ listSize`; `WorstCase` gives the bracket
  `Λ_max ≤ max_f |Λ| ≤ C(n,k)/C(m,k)`. An upper bound on `Λ_max` bounds a *lower* bound. And
  the reverse is **false** with an n=16 witness: `Λ_max = 4` while one received word admits
  **seven** codewords whose agreement sets carry **seven distinct `E_w` values**. Structural,
  not parametric. `PHASE.PLANE.BEYOND.JOHNSON`'s fence (b) already said "fibre ceiling only";
  its action item contradicted its own fence, and the fence was right.
- **Schrijver level 1 provably adds nothing** (`ϑ' =` Delsarte for scheme graphs) — confirmed,
  and repurposed as an **independent cross-validation**: explicit-graph SDP vs scheme
  eigenvalues, **7/7 agreement**, no shared code. Level 2 needs the Terwilliger reduction
  *and* an exact PSD certificate; **the blocker is certification, not the solver** (SCS
  installs and works).
- **Coverage is Poisson, not Langmuir** (RMS 0.0345 vs 0.0923), and the residual is
  systematically *negative* — sub-Poissonian coverage and super-Poissonian load are one fact
  seen twice.
- **Λ₀ is `O(1)` in the open window.** `Λ₀ = C(1/(2γ), (1−δ)/(2γ))` depends on `(ρ,γ)` only.
  So `w=2` is not merely the wrong corner: it is the corner where the *dominant* term is the
  one that stops mattering at capacity. The sporadic term `n·N_sp` is the whole prize.

---

## 8. What to do next

1. **Extend the arithmetic restriction to larger `n`, `m`.** It is the biggest single gain
   (141×, exact at 18/50) and the only tool using information the outside literature cannot
   have. The census cost is the limit; `n=32, m>8` needs a smarter achievability decision.
2. **Formalise the coset extremal family's lower half in Lean.** Upper half already exists
   (`lambdaMax_mul_choose_le'`); the lower half needs the vanishing of a complete character
   sum over `H = μ_m`. Small, and it would make the first extremal family machine-checked.
3. **Get a uniform-in-`p` statement.** Everything except the retracted recursion is a
   per-prime census. This is the property that would let any of it touch asymptotics, and the
   uniform recursion — valid but dominated — is the only member that has it. A sharper inner
   term would improve it without reintroducing circularity.
4. **Prove argmax`=0`** under the two measured hypotheses. It would upgrade the dilation
   closure from a condensate bound to a `Λ_max` bound and give the `Λ₀ + n·N_sp` formula
   theorem status. Note Fourier positivity is *not* the route (§3).
5. **Discharge the `C1.RESIDUE` edge audit** (§3). Nine provisional edges; start with the
   `SA.TARGET ⟹ C1` tension against `GAP.SA.TO.C1`.
6. Schrijver level 2, if anyone wants it: Terwilliger reduction + rational PSD witnesses.
   Costly, and it competes against (1), which already uses information Schrijver cannot.

**Do not reopen:** the crystallography family (§5), the recursion (§4.1), point-defect
thermodynamics, homometry-as-counting, RSA, QCM, percolation, aromaticity as stabilisation.
Each is closed with a reason, not merely unexplored.
