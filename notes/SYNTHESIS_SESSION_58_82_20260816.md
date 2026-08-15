# SESSION SYNTHESIS — Rounds 58–82
**Written to hand over. Read this, then `LANDING.md`, then the round notes.** Supersedes
`SYNTHESIS_ROUNDS_58_76_20260815.md`. Earlier arcs: Rounds 30–44, 45–57 have their own syntheses.

> **NET EFFECT: five theorems (every one a CLOSURE), eleven exact equations, one measurement
> campaign, and eight self-corrections including two retracted rounds.**
>
> **THE PRIZE IS NOT PROVED.** The attack half is evaluated; the safety half is open and now
> mapped — not solved, but the map is much sharper than at the session's start.

---

## 1. THEOREMS

| id | statement | round | verification |
|---|---|---|---|
| **R-M** | symmetry-extended Maxwell rule: `mult_j(f) − mult_j(ss) = s/m − N_m(j) − N_m(−j)`; **proves** R57's rigidity law per irrep | R58 | 81 cells, 0 failures |
| **R-T** | the complete metric/tensegrity SDP for the list has dual value **exactly the Johnson bound** | R59 | closed form; 99/100 vs numerical cone; threshold to 12 dp |
| **R-K** | the `K`-tuple (binomial-moment) threshold is `1−√((k−1)/n)` **for every `K`** — the `K`-dependence cancels out | R67 | 12 dp at `K = 2, 3, 10⁶` |
| **R-I** | Shannon entropy carries **no** information about min-entropy (`H ≥ M/2`, `H_∞ = 1`) — no Shannon inequality reaches `max_f\|Λ\|` | R71 | proved; explicit family |
| **R-A** | `ε_mca` is **exactly alphabet-invariant** (LANDING Thm 4.7), so **no entropy quantity can be the mechanism of an MCA bound** | R76 | Elias→capacity computed |

**All five are closures.** The session proved no positive bound; it proved that five large families of
attempts cannot produce one.

## 2. EXACT IDENTITIES AND IDENTIFICATIONS

- **The information-theoretic bound is Maxwell's rule in field units** (R59). Pricing an error as
  (a position from `n`, a nonzero value from `q−1`) gives `dof_q/n = H_q(δ)` **identically**, so the
  isostatic point **is** the Elias radius. Positions priced at `1` instead give unique decoding.
- **Gaussian energies = MDS = `k`-wise independence** (R61): `E_c[C(A(c),j)] = C(n,j)q^{−j}` exactly
  for `j ≤ k`, breaking at `k+1` (20/20). **Its ceiling is `δ = O(1/n)`** — gaussianity is the MDS
  content and it is already spent.
- **The fold ladder** (R61): surviving `t` folds ⟺ `δ ≤ 1−ρ^{1/t}`; `t = 1,2,3` reproduce capacity,
  Johnson and the published `1−ρ^{1/3}` **exactly at all four rates**.
- **The crystal is the fold's fixed point** (R61): `α → α` for cosets, `α → α²` otherwise.
- **The elementary cellular automaton is Rule 60** (R63): `1_{μ_d} = (1+x)^{n−n/d}`, a row of
  Pascal mod 2, weight `2^{s₂(t)} = d` by Kummer (27/27). **Rule 90 is the fold.** Rule 30 is
  excluded — our indicators live in a ring, so the automaton must be additive (8 of 256 are).
- **The band = quadrature + rounding** (R66): `d₀ = (w+1)` rounded up to a divisor of `n`; the open
  residue is **exactly** the rounding gap `w+2 ≤ s ≤ d₀−1`.
- **Block-freeness is fold survival** (R73): `fold^j(S)` = the full `μ_{2^j}`-cosets in `S` (2400/2400).
- **The PTE bound is characteristic-free** (R74): `a ≤ w ⟹ A = B` over any field of char `> w`.
- **`RS[μ_n,k]` IS `(RS[μ_{n/2},k/2])^{≡2}`** (240/240), interleaving is free for `ε_mca`, and the
  two metrics differ by a factor in `[1,2]` — **so every factor of two in the problem is one metric
  distortion, not the interleaving** (synthesis §4, R77).
- **`F^{-1}(δ) = 1−√(1−δ)` IS [GCXK25]'s proximity loss** (R77), and `F^{-1}(capacity) = Johnson`
  exactly. The radii ladder is the **un-fold orbit of capacity**; a `t`-body argument costs `log₂t`
  un-folds.
- **`B ≤ |Λ(δ, LINE)|` with no loss** (R78): each codeword is close to at most one point of the line
  (`δ < 1/2`), and the annealed line-list meets the budget **at the Elias radius to `4.8×10⁻⁷`**.

## 3. EQUATIONS FOR THE BAND (R79, R80)

| # | equation | status |
|---|---|---|
| **E1** | `∏_{x∈S}(1−xT) ≡ 1 (mod T^{w+1})` — the band, compactly | derived; 4/4 |
| **E2** | `α′ = c + (α−c)²` — the fold on densities, crystal content as parameter | **derived + verified; new** |
| **E3** | `lifetime(χ_r) = m − v₂(r)` — dispersion; the fold doubles frequency | 11/11 exact |
| **E4** | `d₀ = 2^{⌈log₂(w+1)⌉}` | exact |
| **E5** | `F(δ) = 1−(1−δ)²`, `F^{-1}(δ) = 1−√(1−δ)` | verified |
| **E6** | `radius(t) = 1−ρ^{1/t}`, `t = 2^s` un-folds | verified |
| **E7** | `H_q(δ) = 1−ρ` — isostatic = Elias | exact |
| **E8** | `1_{μ_d} = (1+x)^{n−n/d}`, `wt = 2^{s₂(v)}` | 27/27 |
| **E9** | `γ_u(x) = (u−f₁)(x)/f₂(x)` — the resonance | verified |
| **E10** | `p_{2r}(S) = 2p_r(fold S) + p_r(S₁²)` | **7 cells × 300 × 5 rows, exact** |
| **E11** | `p_{2r+1}(S) = Σ_{y∈S₁} x_y^{2r+1}` — odd rows see only `S₁` | **exact** |

**E10/E11 give the band an exact recursion**: `(n,w) → (n/2, ⌊w/2⌋)` with `S₁` as source. The odd
rows constrain `S₁` alone; the even rows pin `syn(fold S)` given `S₁`. **`S₁` is exactly what E2's
density law discards, and `S₁ ≡ ∅` through level `j` ⟺ `S` is a union of `μ_{2^j}`-cosets.**

**And the free energy** (R82): `F(c) = log₂C(n/d₀, cn/d₀) + log₂C(n−cn, s−cn) − w log₂p`, with the
crystal paying **no** syndrome cost. Predicts the gas phase at every measured cell — matching R81's
finding that every solution is non-coset — and the count within `~3×`.

## 4. THE MEASUREMENT (R81)

A parallel sweep of 226+ cells over the rounding gap. **Populated at exactly 2 cells**, both at
`p = p_min = 257`:

| `n` | `p` | `w` | `s` | solutions | **orbits** | cosets | 1st moment | obs/pred |
|---|---|---|---|---|---|---|---|---|
| 256 | 257 | 4 | 6 | 256 | **1** | 0 | 0.3501 | 2.86 |
| 128 | 257 | 4 | 7 | 128 | **1** | 0 | 0.2000 | 5.00 |

- **R50's witness is the unique orbit at its cell** — not a family.
- **A second witness at `(128,257,4,7)`** — new; the gap is populated at *both* ends.
- **The transition is sharp**: largest first moment with no solution `0.011`; smallest with one `0.20`.
  The orbit first moment (R58 §3) passes its first test across a crossing.
- **A structural ceiling**: `p ≥ n+1` caps the first moment at `p_min`, and that cap exceeds `0.02`
  for only 2 of 11 families. **The gap is empty by counting almost everywhere — a property of the
  object, not the search.**
- **Sample-size caveat**: each cell's solutions are ONE rotation orbit, and rotation preserves point
  group and `τ`. The symmetry columns are **two** observations, not 384.

## 5. DEAD ENDS — what is closed, and why

| route | verdict | number |
|---|---|---|
| metric / Euclidean / tensegrity SDP | **closed** | dual value **is** `1−√ρ` (R-T) |
| `K`-tuple moments, every `K` | **closed** | threshold **is** `1−√ρ` (R-K) |
| list ⟹ MCA ([GCXK25]) | **closed** | the loss **is** one un-fold; maps capacity **onto** Johnson |
| Shannon inequalities | **closed** | `H` does not constrain `H_∞` (R-I) |
| entropy mechanisms for MCA | **closed** | `ε_mca` alphabet-invariant (R-A) |
| the domain's own dynamics | **closed** | nilpotent; centre-column linear complexity **1** vs Rule 30's 33 |
| spin glass / replica | **closed** | no coupling distribution to interpolate in |
| crystallography | **closed 3×** | R43, R49, R56 |
| a strange attractor in the fold | **closed** | `z′ = z²`; `c` invariant kills the family (R82) |
| character sums | gated | **108 bits** short |
| heights / char-0 transfer | gated | **43 000×** short |
| automata / transfer matrix | gated | **1000 bits** over; the one calibrated automaton (Rule 60) is blind |

> **The Johnson wall is the common value of three independent optimisations** — an SDP dual, a moment
> threshold, and a reduction's loss — and all three are **the same un-fold**, three times.

## 6. TECHNIQUES AND FILTERS THAT EARNED THEIR KEEP

Four cheap tests that between them **retrodict every closure above**:

1. **The Elias test** (R75). Compute the ledger's radius; compare with Elias. Above ⟹ attack side ⟹
   its numbers are not safety bounds. *One line. Would have caught R73/R74.*
2. **The `q`-free test** (R-A). An MCA mechanism that improves with alphabet size is wrong. *Every
   published MCA radius passes; only Elias — on the list side — fails.*
3. **The incrementality test** (R69). Anything accumulating from sub-`k` statistics is refuted at
   design time: the information landscape is a **Shamir cliff**, not a slope.
4. **The composition rule** (R75). Never compose corpus one-line ledger entries without an
   independent check. *Four of eight self-corrections came from violating this.*

**And methodologically**: search the corpus's negative ledger *before* proposing a technique. It
pre-closed the transfer-matrix route (`NEG.AUTOMATA`), the spin-glass toolkit, the character-sum
route (108-bit gate), and the RG reading (vocabulary only) — each time before a round was spent.

## 7. SELF-CORRECTIONS — eight

1. R58 §5's novelty claim withdrawn — the `C_g` family is the corpus's `G_E` class.
2. R59 §3 re-scoped — two quenched/annealed pairs exist, pointing opposite ways.
3. R59 §8's blanket "no `δ*` moves" softened.
4. R63 §3's `d_min = d₀` guess refuted by its own computation.
5. R72's atom conjecture recorded **untested** — no atom exists at enumerable parameters.
6. **R73 §2/§5 and R74 §3/§4 RETRACTED** (R75): `m = k+q` sits *above* Elias, so the ledger was
   attack-side and was read as safety.
7. R77's "the prize needs a 1.011-body argument" **withdrawn** (R78): `t = 1` already reaches Elias;
   `1.011` is slack, not a requirement.
8. R62 §3's "the crystal is a center manifold" **withdrawn** (R79): with `c` as a parameter it is a
   **normally attracting** invariant line — robust, not structurally unstable.

Plus three harness defects caught before trusting results (R81 §5): an int64 key that silently
excluded `w ≥ 8`, a mis-centred prime window, and a memory cap.

## 8. WHERE IT STANDS, AND WHAT TO DO NEXT

**The open half, in one sentence** (R78): *bound `|Λ(δ, L)|` — codewords within `δn` of a fixed
line — by `ε*|𝔽|`, for `δ` up to the Elias radius.* Its annealed value meets the budget with
`4.8×10⁻⁷` of radius to spare; the entire difficulty is that the line is adversarial, not random.

**Ranked directions:**

1. **The metric distortion.** `ε_mca` is defined on agreement **sets**, and the fold relation on sets
   is *exact*; the factor two appears only when converting back to a distance. **Run the MCA
   recursion set-to-set, never through a distance.** Passes all four filters.
2. **Line decoding at `δ` rather than `2δ`.** R76 §3's dichotomy pays the un-fold by *intersecting*
   two agreement sets; R76 §2's one-bad-`γ`-per-`S` lemma intersects nothing and is 1-body. Build the
   affine structure from the per-`S` lemma instead.
3. **The rounding gap, via E10/E11.** The recursion makes `(fold S, S₁)` the state; **"are there
   non-coset band-vanishing sets" becomes "is `S₁ ≡ ∅` the only solution of the odd conditions?"** —
   R-C as a recursion, with its mod-`p` residue where R50/R51 live. Finite: `≤ w−2` sizes per `w`,
   with `a ≤ w` closed characteristic-free and `s = w+2` reduced to trinomials.
4. **Profile entropy** (R72) — the only object outside **both** R-I's and R-A's scope by construction
   (not a functional of the distribution; `q`-free). Untested; `τ` is the `O(n log n)` observable.
5. **Two-out-of-three.** Folded RS reaches capacity; random-domain RS reaches capacity; a budget off
   `√|𝔽|` would be visible to leading order. **Each hypothesis alone is solved**, so a proof must use
   exactly what the third adds.

**Open sub-question worth naming**: R78's 1-body lemma is proved for `δ < 1/2` (the fold's neutral
point, R82 §2) but measured to survive to `δ ≈ 0.69`. **Why it survives past the neutral point is
open**, and closing that gap would extend the zero-loss chain to `ρ = 1/4`.

**Do not re-enter**: everything in §5.

**The prize is not proved.**
