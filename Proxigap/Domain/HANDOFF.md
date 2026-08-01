# HANDOFF — the problem, the object, the target, and where to look

Written 2026-07-28 at the end of a long session.  **The physics/quantum layer has a
separate handoff:** `notes/handoff_quantum_layer.md` (2026-08-01) — scoped to that
thread, BIT-GAIN on `harith` zero, and carrying two reversals of the corpus's own prior
corrections that anyone working near `Metaplectic.lean` or `SEVEN.PHENOMENA` must read. Everything below is either a
machine-checked theorem in `Proxigap/Domain/` or a measurement in
`experiments/`; the corpus tag after each claim is its entry in
`corpus/ledger.json` (search by `id`). Read `GAPS.md` for the gap-by-gap detail
and `INSIGHTS.md` for the methodological record.

---

## 1. The problem

[ABF26] = ePrint 2026/680, the Ethereum Foundation Proximity Prize survey
(`2026-680.pdf` is in the repo root). It states two grand challenges:

* **Grand list challenge** — find the largest `δ*_C` with
  `|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F|`, where `Λ(C,δ,f)` is the list of codewords within
  relative distance `δ` of `f`, `ε* = 2^{−128}` and `|F| < 2^256`.
* **Grand MCA challenge** — `ε_mca(C, δ*_C) ≤ ε*`.

**The two budgets are the same.** Lemma 6.8 writes the protocol error as
`ε_mca + |Λ(C^{≡2},δ)|/|F|`; `|Λ| ≤ ε|F|` and `|Λ|/|F| ≤ ε` are one condition.
The apparent asymmetry is notation. *(I claimed otherwise for several rounds and
was wrong.)*

**Why the names.** *Proximity gap* = a gap in the **distribution of proximity
over a family** (a line), not a gap in the radius; the mechanism is affine linear
algebra, and for a fixed witness set the good challenges form an affine subspace
of the line — empty, a point, or all of it. *Mutual correlated agreement* =
the components agree on the **same** set, one set for the whole batch; needed
because FRI **recurses** and folding destroys uncorrelated agreement.
→ `NAMES.GAP.AND.MCA`

---

## 2. The object

```text
        C = RS[F, μ_n, k] = { (P(x))_{x ∈ μ_n} : deg P < k }
```

`μ_n` = a 2-power multiplicative subgroup of `F^×` (or any coset of one —
`Rescale.lean` proves the answer does not see the representative,
→ `SMOOTH.COSET.TRANSFER`). Rate `ρ = k/n`. **Prize parameters**: `ρ = 1/2`,
`n = 2^20`, `|F| = 2^256`.

**The problem is smaller than it looks.** Four reductions, all proved:

| reduction | tag |
|---|---|
| the interleaving `m` is **free** — `C^{≡m}` lists equal `C` lists | `LIST.INTERLEAVE.FREE` |
| the `∀f` is a `∀f mod C`; an information set is a transversal (`\|F\|^{n−k}`, not `\|F\|^{nm}`) | `LIST.COSET.QUANTIFIER` |
| every theorem transfers from `μ_n` to any coset `a·μ_n` | `SMOOTH.COSET.TRANSFER` |
| the paper's literal `δ*` requirement is unsatisfiable; the **grid repair** is what is well-posed, and the threshold exists and is unique in `ℝ` | `PRIZE.TARGET.THRESHOLD`, `MCA.GRID.REPAIR` |

**Symmetry group**: translation by `C`, scaling by `F^×`, and rotation of the
domain by `μ_n` extended by inversion — **dihedral of order `2n`**. All proved
(`Coset.lean`, `Rescale.lean`). The inversion half is identified but not yet in
Lean.

**Two objects, not one.** `Λ_max` (the parallel `notes/` track) is a **strict**
lower bound on `max_f |Λ|` (measured 4 vs 7 at `n=16`) — → `G-DICT`. Results do
not transfer wholesale; only obstructions do (→ `GHOST.IS.THE.COEFFICIENT`).

---

## 3. The target, and where it sits

```text
        [ 0.2929 Johnson , 0.4961 capacity )      98.1% of the window open
```

* **Upper end is exactly the `q`-ary list-decoding capacity.** Solving
  `1 − H_q(δ) = ρ` at `ρ=1/2`, `q=2^256` gives `0.496094`; the `1/256` gap to
  `1−ρ = 0.5` is the `H_2(δ)/log₂q` correction. Part (ii) of the capacity theorem
  **is** `FirstMoment.lean`. → `CAPACITY.IS.OUR.UPPER.END`, `FOURIER.FIRST.MOMENT`
* **Lower end is Johnson and the budget cannot move it** — measured saturated to
  `ε*|F| = 2^32`. → `LOWER.JOHNSON.SATURATED`, `DELTASTAR.BRACKET`

**The one sentence that reframes everything.** Part (i) of the capacity theorem
gives `L = O(1/ε)`; our budget `2^128` permits `ε ≈ 2^{−128}`, so **a random code
reaches within `2^{−128}` of capacity**. The whole 98% window exists for exactly
one reason: **`RS` on `μ_n` is not random.** The target is a *genericity*
statement (higher-order MDS), not an inequality. → `CAPACITY.IS.OUR.UPPER.END`

**And the parameter that would help is not on offer.** Folded RS achieves
capacity on this domain — but folding **coarsens the metric** and is not what the
prize allows; interleaving keeps the metric and is provably inert.
→ `FOLDING.NOT.INTERLEAVING`

---

## 4. Portrait of the object inside the zone

At `ρ=1/2`, from proved theorems:

| `δ` | ghost zero sets | packing `log₂L ≤` | `Thin` needs `d >` | if a line, `L ≤` |
|---|---|---|---|---|
| 0.30 | `[0.40n, 0.50n]` | 415 043 | 97 | 2 |
| 0.40 | `[0.20n, 0.50n]` | 639 617 | 56 | 4 |
| 0.49 | `[0.02n, 0.50n]` | 974 118 | 23 | 49 |

**The list is finite everywhere.** This is not a region lacking a bound — it is a
region where the bound overshoots `2^128` by `~2^639000`.

A violating list is forced to be: **high-dimensional** (`d ≥ 56` at `δ=0.40`),
**not a line**, **built from ghosts with zero sets in `[n(1−2δ), k−1]`**,
**shallow in common agreement** (`d + z ≤ k`), and **a perfect crystal if it
saturates** (`N(x) ∈ {q,q+1}`, `r = S−qn` defects, `r=0` iff `n ∣ S`).
→ `EXTREMAL.BALANCED`, `THERMO.FRUSTRATION.NOT.CRYSTAL`

**Frustrated, not crystalline**: the maximally *ordered* configuration carries the
*largest* list. Ice, not diamond. The physics machinery does not transfer — ice
counting is local, ours is global (`lit_sweep33`, `[NOT FOUND]`).

---

## 5. What is proved dead — do not re-attempt

| result | tag |
|---|---|
| no **additive** gain moves Johnson: the radius is a **sign change**, not a magnitude | `COUPLING.FACET.NOGO` |
| the **cocycle** is vacuous at a common base point (holds for arbitrary sets; needs fewer axioms than the code) | `COCYCLE.VACUOUS` |
| the **integral/floor** facet is worth **1 codeword, 0 grid steps** | `COUPLING.FACET.NOGO` |
| **`h` is unbounded** — the spread family has `h = L` | `CONCENTRATION.GHOST.WITNESS` |
| `d + z ≤ k` is **sharp**, and feeding it back reproduces **packing exactly** | `DEPTH.DIMENSION.SHARP` |
| `κ = k−1` **exactly** as a maximum (any `k−1` points of `μ_n`) | `KAPPA.TRIPLEFREE.COLLAPSE` |
| the **third-moment crossover `K^{3/2}` is refuted** — by a family already in the repo | `TRIPLE.MOMENT.SPLIT` |
| **localisation to blocks** is strictly worse, termwise (53 298 cases, 0 failures) | `GEOMETRY.NOT.PROVER.SIDE` |
| the **position-side contraction is closed**; all freedom is codeword-side | `VARIANCE.TWO.CONTRACTIONS` |
| ST20 rung `L=2` is **false at small `q`** and untestable at large `q` — one theorem two ways | `ST20.LADDER.L2.FALSE.SMALLQ` |
| Riemannian (**we are the model**), nilmanifold (**we are 1-step**), homotopy (**forgets cardinality**), J-hom (**5 false friends**) | `RIEMANN.WE.ARE.THE.MODEL`, `NILMANIFOLD.WE.ARE.ONE.STEP`, `HOMOTOPY.FORGETS.CARDINALITY`, `JHOM.FIVE.FALSE.FRIENDS` |

**Metric arguments are capped at Johnson** — five independent confirmations.
→ `JOHNSON.THREE.CONSTRAINTS`

---

## 6. What survives, and its exact obstruction

Two conditional bounds, **both finite to `δ_min` ≈ capacity**:

```text
   Occupancy.card_le_of_separated   L·(n−e−z) ≤ (n−z)·h        L ≤ h/μ
   Thin.card_le_of_thin             L·(n−e−z)^d ≤ (n−z)^d      L ≤ R^d
```

→ `OCCUPANCY.PAST.JOHNSON`, `THIN.DIMENSION.RECURSION`

They are past Johnson (`L ≤ 3` at `δ=0.40` for `h=2`; `L ≤ 5^d`, budget met for
`d ≤ 55`). **Neither hypothesis can be removed** — `h` unbounded
(`CONCENTRATION.GHOST.WITNESS`), `d ≤ k` sharp (`DEPTH.DIMENSION.SHARP`).

**So what is missing is removing hypotheses, not extending range.**
→ `FOLDING.NOT.INTERLEAVING`

---

## 7. Directions, ranked (my honest read)

1. **Attack the upper side — constructive, and untried.** Every module here
   proves lower bounds. Nobody has tried to push `0.4961` *down*. Machinery
   exists (`Concentration.spread`, `blockGhost_block_lt`). The spread family gives
   `L = 2^256` but only at `δ_min ≈ 0.5`, just above capacity — useless. The
   generalisation is multi-dimensional, `c = c₀ + Σλᵢ Pᵢ` with overlapping zero
   sets, trading list size against radius. Any family with `L > 2^128` at
   `δ < 0.4961` narrows the window from above.
2. **Measure past Johnson — no data exists there.** Feasible point:
   `n=8, k=4, q=101, e=3` (`δ = 0.375`, past Johnson, below capacity), `101^4 ≈ 10^8`
   received words, average list `≈ 0.54`. `Coset` and `ClassBounded` cut the
   search further. Every prior brute force sat *below* Johnson.
3. **The `h`–`d` trade-off.** The two hypotheses fail on *different* families
   (line: `d=1, h=L`; generic: `d` large, `h≈1`). `Thin` gives `h ≤ R^{d−1}` —
   a real relation, far too weak. The true trade-off would unconditionalise
   `min(h/μ, R^d)`.
4. **Use `Vanishing.lean` — the one untouched resource.** Every module is metric
   or linear; `p_r(g^jμ_d) = 0` is used by nothing. Concrete question: are
   extremal zero sets **forced to be block-shaped** (subgroups, size `2^t`)?
   Quantization is the only arithmetic input `JOHNSON.THREE.CONSTRAINTS` still
   permits.

---

## 8. Process constraints (standing, from the user)

* Work on **`main`** (explicit permission). **Pull before every commit** —
  parallel agents push concurrently.
* **No force pushes, no ref deletions.** **Do not touch `notes/`** (parallel agent
  territory; reading is fine).
* Update `corpus/ledger.json` `lean:` fields and run `python3 corpus/build.py --lint`.
* Keep `GAPS.md` (gaps) and `INSIGHTS.md` (method) current as work proceeds.
* Zero `sorry`, no `native_decide` in `Domain/`; standard axioms only.
* Do not open a PR unless asked.
* Trailers: `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>` and
  `Claude-Session: <session url>`.

## 9. The habit that mattered most

**Run the literature check — including `grep` over this repository — *before*
writing the docstring.** Every over-claim in this session was written first and
refuted later, and *three times the contradicting source was already in the
repo*. Second: **when a reduction hands you one quantity, spend the first effort
on a lower-bound construction, not an upper-bound proof.** A witness is cheaper
than a theorem, and if the witness exists the theorem was never there.

Four physics/geometry puns have been retracted here and two more refused. The
test that catches them: **name the mechanism on each side and check it is the
same operation, not the same symbol.**
