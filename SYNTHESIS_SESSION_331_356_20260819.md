# SYNTHESIS — SESSION 331–356
### The audit, the Merkle collapse, the conversion theorem; a machine-checked ledger; and a general theory that turned out not to belong to the prize
**2026-08-19.** Successor to `SESSION_303_325_FOR_THE_PRIZE.md`. Three programmes ran in this
session and they are kept apart deliberately (HANDOFF §9.7: *outward work is real work and it is
not this work*): **Part I** the prize, **Part II** the Lean formalization, **Part III** Information
Crystals — which is genuinely new mathematics and genuinely off the prize's path. Every claim
carries its round; the corrections ledger is §IV.

---

## Part I — The prize (R331–R349)

### 1. The audit that reset the ledger (R331–R332)

Read `LANDING.md` and then `2026-680.pdf` itself, page by page, against 330 rounds of our own
summaries. One input was **wrong**:

> **[ABF26] Def 4.3 counts bad `γ` — field elements, for one fixed pair — and each agreement set
> certifies at most one of them** (Lemma 331-A1, four lines). So the campaign's class-framed MCA
> attack (`2^{251.66}` *sets*) never was an attack at `126/256`; R142-A's premise "MCA needs no
> realisation" is **retracted**. At threshold 130 the best known pencil (antipodal) yields
> `\binom{128}{65} = 2^{124.15}` bad `γ` — under the allowance by `1.85`–`3.85` bits.

Consequences, all verified against the source in R332:

- **The candidate answers coincide**: `δ^*_{\rm mca} = δ^*_{\rm list} = 126/256`.
- **Both challenges and interleaving are rank strata of one `m×(s{-}k)` window matrix**: list = rank 0, MCA = rank exactly 1, and the *mutual* clause deletes precisely the correlated stratum. The soundness formula is the strata sum.
- The obligations become **T1–T5** (§Part II), with 287-B and Lemma M demoted from "terminal" to *one-sided sufficient instruments* (287-B is within `2.76` bits of necessary **for its own object**, which over-counts every challenge object at rungs `≥ 2`).
- GGR11 is **provably insufficient** for `m ≥ 2` here (needs `|Λ| ≤ 2^{17.2}`; the census gives `2^{124.15}`).

### 2. The Merkle collapse (R335–R337)

A parallel session's packing framing (`𝔮` = the tree, `𝔭` = the crystal; ultrametric cells are a
strong antichain with **zero** residual kissing; accidents are Euclidean kissing) was corrected
and then paid off:

- **R337 corrections.** 335-C's theorem stands but applies **only across odd (Galois) address rows**; the rung-2 address pairs an odd row with the *even* row `p_2`, which is a **tree** row (a fold condition at height 2–4), not a norm-`p^2` ideal. And `p` splits into **128** primes, not one: **the address rows *are* `\mathrm{Spec}` over `\{2,p\}`** — odd rows the split fiber, even rows the ramified tower.
- **337-B (proved, unconditional).** The tower below the root is **clean**: no nonzero ternary vector at any level `h ≤ 64`, for every admissible `p`, because the AM–GM floor `p^{2/h} ≥ 245.1` exceeds the maximal ternary norm `64`. This turns the campaign's exhaustive `h ≤ 32` computations into corollaries.
- **337-C (the collapse).** `θ_{128} = 1 + ξ_{128}`: **every nonzero ternary relation glues at the root fold**, and Open 287-B *is* the root-glue mass. The Merkle tree authenticates every level below the top for free.
- **337-D.** The glue is a weighted self-intersection `V ∩ (-αV)` of the ternary value sphere of one child (`|V| ≤ 3^{64} = 2^{101.4}`, near-injective because the children are provably clean) — **both sphere systems live inside the rung-1 line**, meeting 302-A's structural collapse from the accident side.

### 3. The mixing lemma: what it cannot be, and what it costs (R338–R340)

- **338-A (identities).** `θ_{128}(\tfrac12) = \tfrac1p\sum_λ T(λ)T(αλ)` with `T = \prod_{j<64}(1+\cos)≥0`, **`\|T\|_1 = p` exactly** (337-B's first exact consequence), `T` is `γ`-invariant, and `α` acts on the orbit space as a **fixed-point-free involution**. The campaign's ancient heuristic `2^{-127}` is revealed as the `λ = 0` **diagonal — an identity, not a model**.
- **338-B (proved no-gos).** `\sum_λ T_1^4 ≥ p\,19^{64}` forces `\max_{λ≠0}|T_1| ≥ 19^{16} = 2^{68}`: **pointwise square-root cancellation is false by ≥ 17 bits**, at every admissible prime. Cauchy–Schwarz is vacuous by `≈36`. The lemma is irreducibly an **`L^1`-tail** statement.
- **339-B (the conversion theorem).** For any `τ`, `θ ≤ 2^{128}/p + τ + (2^{64}/p)T(α^{-1}Λ_τ)`. At `τ = 0.9`: **287-B ⟸ (H): `T(α^{-1}Λ_{0.9}) ≤ p\cdot2^{-64}`.** The seam is now **64 bits of mass on one explicitly characterized set**, with every constant explicit and future inputs converting *linearly*.
- **339-C/E.** Spikes are **Mahler (geometric-mean) events** — `ℓ^0` corners, invisible to `L^2`, which is why 338-B's no-gos were inevitable; and **parity halves the gate**, one half (`\tilde T = \prod(1-\cos)`) carrying **no diagonal at all** (`\tilde T(0) = 0`).
- **340-A.** Duplication `T\tilde T(λ) = 2^{-64}\tilde T(2λ)`, hence `\langle T,\tilde T\rangle = p\,2^{-64}` **exactly**, and the signed height-2 stratum sum **vanishes identically** — the first exact statement ever obtained about that stratum.

> ### The budget in three currencies, same object: **100 bits** (primal theta, R119) → **127 bits of room but no instrument** (287-B mass, R303) → **64 bits** (`(H)`, R339). The narrowest formulation the campaign has produced.

### 4. The map: Johnson, Elias, and one unconditional gain (R341)

- **Rung 1 *is* the Elias edge.** The exact mean-list ledger crosses unity inside `(127/256, 128/256)` (means `2^{-258.37}, 2^{-3.34}, 2^{+251.67}`); the entropy form sits a hair below rung 1. The one-rung collapse `(n/\log_2p)H_2 ≈ 1.004` is the **design coincidence a third time** — the deployed §6.4 instance has an Elias window `≈ 11{,}000` rungs wide.
- **341-C (unconditional).** The paper's own Elias floor ([DG25] via Lemma 4.20, verified in the PDF) instantiates at rung 1 to give `ε_{\rm mca}(127/256) ≥ 2^{-3.42}`: **T2 holds unconditionally with ≈ 124.6 bits of margin, in one line.** 331-C (the quotient pencil) is demoted to the *constructive* proof. The floor is dead one rung down — consistent with T4 open.
- **The two handoffs.** Elias (additive, `k+1`) is where counting stops *attacking*; Johnson (multiplicative, `\sqrt{nk} = 181.02`, rung 53) is where counting stops *protecting* — and it is **torsion-invisible** (the dyadic ladder jumps `33 \to 65` across it). Between them, fifty rungs of no-man's land; the prize sits at the bottom edge.

### 5. The frame documents (R333, R342–R349)

`GRAPH_PRIZE.md` (three graphs; regularity is *already realized exactly* by the algebra, the
partition being one torsion orbit of cells; containers are Laurent's cosets; packing is priced
dead by `108.6` bits) · `THE_TORSION.md` (one group scheme, three fibers; 278-C and
Amoroso–Dvornicich as the two policing theorems; **the seam is counterfeit torsion**) ·
`THE_OBJECTS.md` (cell / fiber / crystal, each with its coinciding views) · `THE_ADDRESS_ROWS.md`
(the rows are `\mathrm{Spec}`) · `THE_LOOP.md` (`\sqrt{πn/4} = 2^{3.83}`: the price of the middle
layer; the design identity leaves **nothing on the other side**, which is why three accountings —
`3.83`, `2.85`, `3.32` — never closed) · R349 (the prize *is* `ℓ_∞`-SVP / cube emptiness /
ternary Ring-SIS / a density-`0.502` knapsack — **always in the certify-absence direction**, which
is why every standard instrument points the wrong way).

Three reframings that changed how the program describes itself:

- **R346:** Pascal's rule is the *point* recursion (additive, within-level); the fold is its **`2^j`-th power** (quadratic, between-level). Rule, gasket and automaton are three views of one char-2 generator — **prime-blind by construction** — and **our program is the *curve*: the multiplicity (`L^∞`) theory of the coding map**, in the overlap regime, neither the gasket nor balanced ternary.
- **R347:** the program is **anti-asymptotic by necessity** (`2.85` bits < every asymptotic instrument's constants). Its five infinities: the prize is a **ray** `n ≈ \log_2|𝔽|`; the availability law taken to infinity **reproduces [KKH26]'s `Θ(1/\log n)`**; the certificate horizon is `h\log_2h < 2\log_2p`, so `h_{\rm crit} ≈ 80` and **the prize sits at the first dyadic level where the certificate breaks** (337-B is structural, not lucky); `q → ∞` in `L^q` is the open problem; loops converge at `0.003` bits. **Every provable infinity is an averaging infinity; the prize is pointwise.**
- **R348:** the fold is a **power map** — smooth Julia set, full shift, no attractor — the **anti-Lorenz** case, which is *why* everything below the root is solved. The seam by contrast *wants* mixing, whose naive form 338-B proved false. The right analogue is not an attractor but the **parameter problem**: 143-A is our a.e.-parameter theorem, and the prize names one parameter.

---

## Part II — The Lean formalization (`terminal-lean/`)

A **self-contained** Lean 4 + mathlib project (own lakefile, toolchain, pinned manifest),
independent of the historical `Proxigap/` library, built around the post-audit ledger.

**Design.** Grid-native (integer agreement thresholds — legitimate because distances are multiples
of `1/n`), counting rather than probability (`2^{128}\cdot\text{count} ≤ p`, exact integers), codes
as submodules (linearity is all 331-A1 needs). Every module is annotated paper-style: prose
headers, a **paper proof** in each docstring, line-by-line narration, and a "How to read the Lean"
primer for non-Lean readers.

**Proved** (0 sorries, 0 warnings, standard axioms only, verified by a full-library sweep):

| item | content |
|---|---|
| **331-A1** | `badGamma_unique` — each witness set names at most one bad `γ`; and `mcaBadCount_le_ncard_witness`, its count form |
| **the dictionary** | `relDist_le_iff`, `gridThreshold_le_iff`, `listAt_gridThreshold`, `mcaBadSetFrac_eq` — the grid forms *are* Defs 2.8/4.3 |
| **the instance** | `muCard` (`|μ₂₅₆| = 256` via a primitive root from cyclic units), `muSmooth`, `card_domain`, and `gridThreshold_attack/_answer` — the thresholds `129/130` **are** `δ = 127/256, 126/256` |
| **T2's engine** (`Pencil`) | the deep hole `not_agreesOn_inv_sub`, the quotient transfer `quotient_transfer`, the counting corollary, the Def-2.8 bridge |
| **the ledger** | leaves **O1** (`R125FamilyCount`) and **O2** (`Separation`); `T1_of_R125FamilyCount`, `T2_of_Separation`, `mList_attack_of_T1`, `mcaResolved_exclusive`, and **`resolved_of_obligations`** — *five leaves suffice to resolve both challenges at `126/256`*, itself a theorem |

**Four review rounds** found and fixed: an orphaned dictionary, an unasserted smoothness
obligation, a dead-weight restatement, missing instance witnesses for `Pencil`, and the
`PrizeFieldInhabited` gap (now a stated obligation with its `lucas_primality` route).

---

## Part III — Information Crystals (R350–R356) — *off the prize's path*

Asked whether Reed–Solomon is necessary, the answer is **no**: the physics dictionary is
**group-borne**, and RS is the instrument that made the structure *measurable*, not its source.
`INFORMATION_CRYSTALS.md` defines `𝒳 = (G, Φ, ι, 𝔭, B)` with axioms **A1** self-similarity, **A2**
exactness (Maschke), **A3** band compatibility (= RS, *instance*), **A4** criticality (= the ray,
*instance*), and states five falsifiable predictions. Four were tested and **all held**; then the
theory was proved outright:

| result | statement |
|---|---|
| **352-A (radical law)** | `𝒦(μ_n) ≅ 𝒦(μ_{\mathrm{rad}\,n})^{\,n/\mathrm{rad}\,n}`, in the **size-enumerator** form — proved in three lines of Galois theory (the radical cosets are the `ℚ(ζ_r)`-basis directions, so *a vanishing sum cannot borrow across cosets*). **The campaign's own crystal, Sperner layer, Pascal triangle and the loop are its `r = 2` corollary**; and `ε^*|𝔽| = 2^{127}` is exactly **half the crystal** |
| **353-A/B** | kernel = span of line sums (tensor splitting); **`k ≤ 2` closed form** `|𝒦(μ_{pq})| = 2^p + 2^q - 2` — unconditional, discharging a flagged citation |
| **353-C / 355** | exotics are **signed** line combinations; the mechanism is *puncture `p_k` lines whose punctures form a line of direction `k`* — 3 terms at `r = 30` (size 6), **4 terms at `r = 105` (size 14, certificate verified four ways)** |
| **354** | the **slice reduction** (every `k`) and an effective formula computing `|𝒦|` exactly at orders like `r = 110` (`2^{110}` candidate subsets); the residue is a **rectangle-pair count** — no closed form |
| **356-C** | **the dichotomy: `𝒦(μ_n)` contains exotics ⟺ `n` has at least three distinct prime divisors** — explicit construction, any parity, size `(s-1)+(p-1)(q-1)`, reproducing the known minima `6` and `14` |

**No external citation is used anywhere in the 352→356 chain.** And the prize's own instance is
revealed as the **maximally rigid** crystal — one species, no mixtures, no exotics — which is
*why* 281-A is two lines.

`THE_UNIFICATION.md` records the whole frame (one object, six languages; the six-move arc) with a
coda on code crystals **explicitly fenced as speculation**, whose one defensible transfer is that
**a landscape argument and our seam share a logical form**, priced at `2^{-101.7}` of confidence
and zero bits of proof.

---

## Part IV — Corrections ledger (seven, all owned)

| # | correction | caught by |
|---|---|---|
| 1 | **R142-A retracted**: "MCA needs no realisation" is false under Def 4.3 | reading the definition (R331) |
| 2 | 335-C's *application* over-reached; 336's "one split prime above `p`" wrong (there are 128) | the Galois/fold distinction (R337) |
| 3 | 338-C's `L^2` transference is near-vacuous at working thresholds | computing the numbers (R339) |
| 4 | **Pascal's rule ≠ the fold** — patched in `GEOMETRIC_PRIZE.md` §19 and R334 §2 | the algebra (adds vs squares) (R346) |
| 5 | **my own 354-B classification was wrong** (assumed two-valued ranges consecutive) | **brute force**, at four shapes (R354) |
| 6 | R354's bonus lemma does not block odd orders — it constrains only the 3-term shape | the size-14 witness (R355) |
| 7 | four Lean gaps: orphaned dictionary, unasserted smoothness, dead-weight theorem, missing witnesses | the review rounds |

---

## Part V — The state, honestly

```
PROVED, unconditional   T1 (R125, list attack @127/256)
                        T2 (R341-C, via the verified DG25 floor, ~124.6 bits; 331-C constructive)
                        337-B tower cleanliness; 338-B's two no-gos; 340-A's identities
                        the whole Information Crystals chain (352-356)
MACHINE-CHECKED         331-A1 and its count form; the grid dictionary; the instance
                        (|mu_256| = 256, smooth, n = 256, thresholds = radii); T2's engine;
                        "five leaves suffice"
OPEN, and unchanged     T3 (list safety @126/256)      -- the S2 program
                        T4 (MCA safety @126/256)       -- per-pencil rank-1; decides the branch
                        T5 (m-interleaved safety)      -- GGR11 provably short
                        (H)/287-B                      -- 64 bits of mass on one spike set
                        PrizeFieldInhabited            -- a kernel-certified 255-bit prime
FORMALIZATION BACKLOG   O1 (R125's family), O2 (Claim B.1's averaging), then the Z[zeta] layer
```

**What the session changed.** The prize's attack side is now closed twice over and *unconditionally*
on both challenges; the safety side is stated in the objects the challenges actually count, and its
arithmetic core has moved from a 100-bit theta gap to a 64-bit mass statement about one
Mahler-characterized set, with the two obvious routes to it **proved dead**. What it did not change:
the wall. Every instrument that works averages, and the question is pointwise — the same sentence
R348 found in dynamics' parameter problem and R347 found at the top of every infinity we own.

**The prize is not proved.**
