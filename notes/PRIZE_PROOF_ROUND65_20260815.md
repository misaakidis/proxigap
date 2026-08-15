# THE PRIZE, RIGOROUSLY — ROUND 65: what a cellular automaton can prove, and the gate that stops it
**2026-08-15.** Instruction: explore proving the prize with cellular automata. Two corpus results
pre-close the obvious route, so this round scopes them, finds what survives, and produces one new
CA-native observable.

> **THE TWO PRE-CLOSURES.** `NEG.AUTOMATA` **[PROVED]**: *"No finite automaton (nor Reed–Muller, BDD,
> transfer-matrix or Christol-style attack) can decide the odd coordinate."* And the RG row: the
> renormalisation reading of the fold tower is banked as **vocabulary** and *"MUST NOT BE CITED AS A
> RESULT"*. Both concern **deciding and concluding** — neither touches exact **counting** of the
> additive part, which is what additive-CA theory actually supplies.
>
> **THE CA GATE — a third sibling of the corpus's two calibration gates.**
>
> | tool | its natural scale | the object | mismatch |
> |---|---|---|---|
> | character sums (Weil/Deligne) | `√\|𝔽\| = 2^128` | `\|μ_n\| = 2^20` | **108 bits** (banked) |
> | heights / char-0 transfer | `21φ(n) ≈ 1.1×10⁷` bits | `log₂p = 255` | **43 000×** (banked) |
> | **syndrome transfer matrix** | `p^w = 2^1020` states | `2^20` | **1000 bits over** |
> | **Rule 60 (additive CA)** | `2^20` states | `2^20` | **0 — exactly calibrated** |
>
> **The only automaton that fits the object is the additive one — and R63 §5 proves it is blind to
> the mod-`p` sporadics. The automaton that fits cannot see the question; the automaton that sees
> the question does not fit.** That is the CA route's fate, in one line and in the same currency as
> the other two gates.
>
> **WHAT SURVIVES: exact closed forms, and one new observable.** The crystal family is exactly
> `ker(Rule 60^B)` with enumerator `(1+z^{n/B})^B` (**9/9**); the doubling recursion
> `W_{2n,2j} = W_{n,j}²`, `W_{2n,2j+1} = W_{n,j}² + V_{n,j}²` holds (**24/24**) and is a functional
> equation, not an automaton; and **fold survival time `τ`** reproduces R58's point-group
> stratification with no group theory.

---

## 1. Scoping the pre-closures

`NEG.AUTOMATA` kills the obvious construction: scan `μ_n` left to right carrying the partial
syndrome `(p_1,…,p_w) ∈ 𝔽_p^w` as state, so that band-vanishing sets are accepting paths and the
fibre counts `N(z)` are entries of a matrix power. That is a finite automaton and a transfer matrix,
named explicitly in the claim. It also names Christol — i.e. proving the count is `p`-automatic — and
BDDs.

What it does **not** cover: **closed forms**. A functional equation for a generating function is not
a decision procedure, and §3's recursion is one. The RG row is likewise about *concluding* from the
shell grading, not about computing with it.

## 2. The CA gate, quantified

The syndrome automaton needs `p^w` states. At the prize's parameters that is `2^{255·4} = 2^1020`
states to describe an object of size `2^20` — **the automaton is `2^1000` times larger than the thing
it describes.** No compression, hence no theorem: this is the same failure mode as the corpus's
108-bit character-sum gate (a `√p`-calibrated tool aimed at a `2^20`-sized object), and it deserves
to be recorded in the same ledger.

The contrast is exact: **Rule 60 acts on `2^20` states for a `2^20` object — a perfect fit** — and
that is precisely why R63 could read the whole crystal combinatorics off it. But R63 §5 also proved
why that fit is useless for the open half: `𝔽_2[ℤ/2^m]` is **local**, every element of valuation `t`
is `(1+x)^t` times a unit, so **there is nothing exotic to find there**. The sporadics live in the
semisimple `𝔽_p` picture, which the additive automaton does not see.

> **The only automaton calibrated to the object cannot see the question.**

## 3. What CA does give, exactly

**The crystal family is a Rule-60 kernel.** The unions of cosets of `μ_d` in `μ_n` are exactly
`ker((1+x)^B) = ((1+x)^{n−n/d})`, `B = n/d`, of size `2^B`, with weight enumerator

> **`W_{n,B}(z) = (1 + z^{n/B})^B`** — verified **9/9** at `n = 8, 16`.

So Theorem R-C's *"`2^{n/d₀} − 1` coset unions"* and the corpus's `Λ₀ = C(B,j)` are **one closed
form**, read off a kernel.

**The exact doubling recursion.** Writing `a = a_0(x²) + x a_1(x²)`, `(1+x)^{2j}a = 0` splits into two
independent half-size conditions, and the odd case couples them through the all-ones vector:

> **`W_{2n,2j} = W_{n,j}²`,  `W_{2n,2j+1} = W_{n,j}² + V_{n,j}²`**,
> `V_{n,j}` enumerating the solutions of `(1+y)^j a = 𝟙` — verified **24/24**.

These are functional equations, outside `NEG.AUTOMATA`'s scope, and they compute the crystal branch
in `O(log n)` polynomial squarings **exactly** — no Stirling estimate. Since the `4.829`-bit sliver
and the binding level are Stirling-defect quantities (R60 §4, R62 §4), this makes them exact to the
last bit rather than to the nearest approximation.

## 4. The new observable: fold survival time `τ`

> **`τ(S) := max{ j : fold^j(S) ≠ ∅ }`**, where `fold(S) = {y : both preimages of y lie in S}`.

It is a *runtime*, not a decision — the CA form of `MILE.SEED.SANDWICH`'s block content. Measured:

- **Exact on crystals**: `τ(μ_d) = log₂ d`, at `d = 2, 8, 64, 1024` in `μ_{4096}`.
- **It reproduces the point-group stratification with no group theory**: on R58 §4's exhaustive
  `s=6, w=3` solution sets, **`τ ≥ 1 ⟺ nontrivial point group`, exactly**, at both `n = 256` cells.
- **And it gives the crystal/gas ratio directly:**

| cell | solutions | `τ ≥ 1` | fraction | random 6-sets with `τ ≥ 1` | **enrichment** |
|---|---|---|---|---|---|
| `p=193, n=64` | 32 | 32 | 1.000 | 0.2344 | **4.27×** |
| `p=257, n=128` | 128 | 128 | 1.000 | 0.1192 | **8.39×** |
| `p=769, n=256` | 1408 | 384 | 0.273 | 0.0576 | **4.73×** |
| **`p=257, n=256`** | 20992 | 1280 | **0.0610** | **0.0580** | **1.05×** |

> **At the largest cell the band-vanishing solutions are enriched in fold-survivors by a factor of
> 1.05 — i.e. not at all.** The crystal stratum sits at its random proportion. That is a direct
> measurement of the quenched/annealed question R60 §7.1 asked to be scaled, and at `(257,256)` it
> reads "no condensation".

The other three cells are enriched 4–8×, so this is a trend across four points, not a result. But
**`τ` costs `O(n log n)` to compute and needs no group theory or exhaustive enumeration**, so it is
the cheap observable to push to large `n` — which is exactly what the measurement needs.

## 5. Verdict, and what a CA proof would have to be

A cellular-automaton proof of the **safety** half would need an automaton that is (a) calibrated to
the object and (b) sensitive to the mod-`p` band condition. §2 shows (a) forces the additive world
and R63 §5 shows the additive world fails (b); `NEG.AUTOMATA` shows the non-additive automata do not
decide. **So CA settles the attack half's combinatorics exactly and provably cannot settle the
safety half.**

What it does contribute, concretely:

1. **Exact crystal-branch arithmetic** (§3) — replacing Stirling estimates in the `δ*` and
   binding-level computations, which is where the `4.83`-bit sliver and the birthday point live.
2. **`τ` as a scalable order parameter** (§4) — the crystal/gas split measured without group theory,
   at `O(n log n)`. **This is the round's actionable output**: push it to `n = 2^12`–`2^16` and watch
   the enrichment factor. A cell where it grows with `n` is condensation; a cell where it stays at
   `1` is the safety half's content, measured.
3. **A third calibration gate for the ledger** (§2): 1000 bits over, alongside 108 bits and 43 000×.

## 6. Fences

§1's scoping of `NEG.AUTOMATA` rests on its one-line ledger statement; I did **not** find or read its
proof, and "the odd coordinate" is not defined in the entry — the scoping ("decision procedures, not
closed forms") is my reading and could be wrong if the proof is broader than the wording. §2's
`2^1020` is arithmetic on the stated construction, not a theorem that every automaton must have
`p^w` states; a cleverer state space is not excluded, only the obvious one. The 108-bit and 43 000×
figures are quoted from `R11.OPINIONS.EV.REVIVAL` (carried `[REFUTED]` — its seeds were refuted, the
gate is the durable part) and were not re-derived. §3's closed form and recursion are proved and
verified at the stated small `n`; the claim that they make `δ*` exact is about **the crystal branch
only**. §4's `τ` results are exact computations, but the enrichment table is **four cells**, two of
them the same `n` with different `p` and disagreeing by `4.5×` — it is a measurement to scale, not
evidence for a conclusion, and the `1.05×` at `(257,256)` is a single cell where `μ_n` fills `𝔽_p^×`.
§5's verdict is conditional on §1's scoping being right. **The prize is not proved.**
