# SESSION 331–356 — WHAT IS USEFUL FOR THE PRIZE
### The operational distillation: what is now proved, what the open problem now is, what is proved dead, and what to do next
**2026-08-19.** Successor to `SESSION_303_325_FOR_THE_PRIZE.md`. Narrative and outward work are in
`SYNTHESIS_SESSION_331_356_20260819.md`; this file is only what a prover *uses*. Every entry cites
its round. Read with `HANDOFF_COMPLETE_THE_PROOF.md` (§§3–5 there are the pre-337 formulation —
this file supersedes them).

> ### **The one paragraph.** Both attack sides are now **unconditional**, so the prize is entirely a safety problem. Safety is **three bounds** — T3 (list), T4 (MCA, which strictly contains T3 and decides which answer is right), T5 (interleaved) — stated in the objects the challenges actually count, which are the **rank strata of one window matrix**. Their shared arithmetic core, the seam, has moved from a `100`-bit theta gap to **`(H)`: sixty-four bits of mass on one explicitly characterized set**, and the two obvious routes to `(H)` are now **proved dead**. The answers, if T3–T5 land, **coincide**: `δ^*_{\rm mca} = δ^*_{\rm list} = 126/256`.

---

## 1. Now proved (that was not before)

| # | statement | round | margin |
|---|---|---|---|
| 1 | **T2 unconditionally**: `ε_{\rm mca}(𝒞, 127/256) ≥ 2^{-3.42}` — from [ABF26] Lemma 4.20's Elias floor (verified in the PDF), one line | **341-C** | `≈124.6` bits |
| 2 | **T2 constructively**: the quotient/deep-hole pencil on R125's list gives `≥ 2^{243.59}` bad `γ` | 331-C | `≈115.6` bits |
| 3 | **The tower below the root is clean**: no nonzero ternary vector at any level `h ≤ 64`, **every** admissible `p` (AM–GM floor `p^{2/h} ≥ 245.1 > 64`) — this *replaces* the exhaustive `h ≤ 32` computations | **337-B** | unconditional |
| 4 | **`≥ 2` Galois address rows are ternary-empty** (335-C on its correct domain: two odd rows put the same ternary vector in a norm-`p^2` ideal) | 337-A | unconditional |
| 5 | `\|T\|_1 = \|\tilde T\|_1 = p` **exactly**; `T\tilde T(λ) = 2^{-64}\tilde T(2λ)`; `\langle T,\tilde T\rangle = p2^{-64}`; **the signed height-2 stratum sum vanishes identically** | 338-A, 340-A | exact identities |
| 6 | the `w = 16` term of 287-B is `≤ 2^{-7}` at the **kissing maximum** (`N_{16} ≤ 512`) | 335-A | `117×` under budget |

## 2. What the open problem now is

**The three safety bounds**, in challenge-native form (331-A):

```
T3  list safety @ 126/256      all words: rank-0 witness sets, converted by 288-B  <= eps*|F|
T4  MCA safety  @ 126/256      all pencils: rank-EXACTLY-1 witness sets           <= eps*|F|
                               -- strictly contains T3 (quotient lines), and its extremal
                                  question DECIDES the branch (126/256 vs 125/256)
T5  interleaved @ 126/256      all m-row systems, constant m: rank-0 -> tuples    <= eps*|F|
```

**Their arithmetic core**, in its narrowest known form (339-B):

> ### `\;287\text{-B} \iff\!\!\Longleftarrow\; (H):\quad T\bigl(α^{-1}Λ_{0.9}\bigr) \;≤\; p\cdot 2^{-64},\qquad Λ_τ = \{λ ≠ 0 : T(λ) > τ\},\; T(λ)=\prod_{j<64}\bigl(1+\cos\tfrac{2πλγ^j}{p}\bigr).`
>
> The trivial bound is `\|T\|_1 = p`. **The seam is sixty-four bits of mass on one set** — every
> constant explicit, and any future input (dual theta, subgroup non-concentration, spectral)
> converts through it **linearly**.

Three structural facts that shape any attack on `(H)`:

- **All glue is at one fold** (337-C): `θ_{128} = 1 + ξ_{128}`; the Merkle tower authenticates
  every level below the root for free, so 287-B *is* the root-glue mass.
- **The correlation is positive and involutive** (338-A): `T ≥ 0`, `γ`-invariant, and `α` acts on
  the orbit space as a **fixed-point-free involution**; the campaign's `2^{-127}` heuristic is the
  `λ = 0` **diagonal, as an identity**.
- **Parity halves it, and half has no diagonal** (339-E): `θ^{\rm even} = \tfrac1{2p}[\sum TT∘ι +
  \sum \tilde T\tilde T∘ι]` with `\tilde T(0) = 0`.
- **Spikes are Mahler events** (339-C): `T(λ) > τ` is a geometric-mean condition (`+63` bits over
  typical) — an `ℓ^0` corner, which is *why* smooth functionals fail (§3).

## 3. Proved dead — do not re-tread

| attempt | why, and by how much | round |
|---|---|---|
| **pointwise square-root cancellation** for the half-orbit Weyl product | **false by `≥ 17` bits**: the ternary cube's own coordinatewise quadruples force `\sum_λ T_1^4 ≥ p\,19^{64}`, so `\max_{λ≠0}\|T_1\| ≥ 19^{16} = 2^{68} ≫ 3^{32}` | **338-B** |
| `L^2` / energy bounds on the glue | **vacuous by `≈36` bits** — Cauchy–Schwarz cannot separate the involution correlation from the spike autocorrelation | **338-B** |
| extending the **kissing/AD ladder** past `w = 18` | the unit-height margin fails at `w = 20` (`0.234 > 0.134`); and `w = 18` itself **overshoots its slice by `2.8` bits** | 338-D |
| `L^2`-**transference** at working spike heights | near-vacuous: `\sum_j\|λγ^j/p\|^2 ≤ 5.66` against a uniform mean of `5.33` | 339-C |
| **GGR11** for `m ≥ 2` | provably insufficient here: needs `\|Λ\| ≤ 2^{17.2}`, census gives `2^{124.15}` | 331 |
| any **asymptotic** instrument (regularity, containers, extremal graph theory) | loses more than the whole `2.85`-bit margin in its constants | 347, GRAPH_PRIZE |
| the standard **lattice toolkit** (LLL, LO/CJLOSS, BKZ, sieving) | all built to *find*; we must **certify absence**, at density `0.502` where the expected count is `2^{-52.1}` | 349 |

## 4. Corrected inputs — stop believing these

1. **R142-A is retracted.** "MCA needs no realisation" is false under Def 4.3: `ε_{\rm mca}` counts
   **bad `γ`**, and each agreement set certifies **at most one** (331-A1). The `2^{251.66}`
   class family was never an attack at `126/256`. *Consequence: the two challenges' answers
   coincide.* **[R331, verified against the PDF in R332]**
2. **335-C's application over-reached.** Its theorem is right; but "rank" must mean *Galois*
   (odd) address rows. `p_2` is a **tree** row — a fold condition at height 2–4, not a
   norm-`p^2` ideal. The even-row channel is closed by 337-B instead. **[R337]**
3. **`p` splits into 128 primes**, not one. The address matrix's rows *are*
   `\mathrm{Spec}` over `\{2,p\}`. **[R337]**
4. **Pascal's rule is not the fold.** Pascal is the *point* recursion (additive, within-level);
   the fold is its `2^j`-th power (quadratic, between-level). Patched in `GEOMETRIC_PRIZE.md`
   §19 and R334 §2. **[R346]**
5. **287-B is one-sided.** It is sufficient for its route and within `2.76` bits of necessary
   **for its own object** — an object that over-counts every challenge object at rungs `≥ 2`
   (sets ≠ codewords ≠ `γ`'s). **[R331]**

## 5. New instruments

**The `T`-calculus** (338–340) — an exact, computation-free bookkeeping frame:
`T, \tilde T ≥ 0` with `\|·\|_1 = p` exact; `γ`-invariance; the free involution `ι`; the
duplication identity; and **339-B's conversion**, through which any bound on spike mass becomes a
bound on 287-B with explicit constants.

**The address-row language** (334, 337, `THE_ADDRESS_ROWS.md`) — a word *spells* its class's
coordinates in its own window; rows are the prime spectrum; a pencil sweeps **one row affinely in
`γ`**, so parity is the only free second pin and **the antipodal pencil is forced as T4's
extremal candidate**.

**The rank-strata frame** (331-A) — list = rank 0, MCA = rank exactly 1, interleaved = rank 0 with
`m` rows; the *mutual* clause deletes precisely the correlated stratum; `mcaBadCount ≤` the number
of non-correlated witness sets (machine-checked).

## 6. The machine-checked ledger (`terminal-lean/`)

0 sorries, 0 warnings, standard axioms only. **Proved:** 331-A1 and its count form; the grid
dictionary (the integer thresholds **are** Defs 2.8/4.3 at `δ = 127/256, 126/256`); the instance
(`|μ_{256}| = 256`, smooth, `n = 256`); T2's engine (deep hole, quotient transfer, counting
corollary); and **`resolved_of_obligations`** — *the five leaves O1, O2, T3, T4, T5 resolve both
challenges and every constant-`m` interleaved instance at `126/256`*, itself a theorem.
**Backlog:** O1 (R125's family), O2 (Claim B.1's averaging), `PrizeFieldInhabited`, then the
`ℤ[ζ_{256}]` layer.

## 7. Anchors that changed

| quantity | value | note |
|---|---|---|
| T4's extremal candidate | `\binom{128}{65} = 2^{124.149}` bad `γ` | `1.85`–`3.85` bits under the allowance across admissible `p`; `2.85` at the design point |
| the seam's thickness | **64 bits** | was `100` (primal theta) and `127` (mass form, no instrument) |
| certificate horizon | `h\log_2 h < 2\log_2 p`, `h_{\rm crit} ≈ 80` | **the prize sits at the first dyadic level where the certificate breaks** (347) |
| mean list at rung 1 / 2 | `2^{-3.34}` / `2^{-258.37}` | **rung 1 *is* the Elias edge**; the rung-1 attack is torsion-or-nothing (341) |
| Johnson | agreement `\sqrt{nk} = 181.02`, rung `53` | torsion-invisible: the ladder jumps `33 \to 65` (333) |
| the total crystal | `\|𝒦(μ_{256})\| = 2^{128}` | so **`ε^*\|𝔽\| = 2^{127}` is exactly half the crystal** — the design identity, restated (352) |

## 8. What to do next, ranked

1. **T4's antipodal-pencil extremal question.** The most decidable open item — a classification
   over the parity stratum — and it **decides the branch either way**. Now armed with: the
   address-row reading (a pencil sweeps one row; parity is the only free second pin), 331-A1's
   base deletion, 302-A's collapse, and the corrected pencil Markov (301 §1). Proof or
   counterexample both settle a headline.
2. **`(H)` through the one door left open.** §3 kills max-bounds and `L^2`; what remains is the
   **`L^1` tail**, i.e. subgroup non-concentration for `μ_{256}`-cosets (`|H| = p^{≈1/32}`, below
   every unconditional threshold — 338-E). Any dual-theta or expansion input converts *linearly*
   through 339-B, and the balanced weights `(32,32)` are where the mass sits.
3. **Formalize O1** (R125's family: interpolation + product-fiber pigeonhole + one binomial
   bound). It is the critical path in Lean and carries no mathematical risk; T2's Lean route
   should stay **331-C** (constructive, algebra already machine-checked) rather than 341-C.
4. **T3's remaining S2 items** — Lemma D, Lemma M's rank-`≥3` bound, planes-in-zoo, per-rung
   288-B bookkeeping — and the **§4.1 bridge** (R300's functional rank = the window's Prony rank),
   still argued term-by-term and never written out.

## Fences

Every entry cites its round and inherits that round's fences. 341-C relies on [ABF26] Lemma 4.20's
*statement* (read in the source PDF) and on a displayed second-moment shape not written as a
lemma — flagged there; 331-C is fully constructive and is the safer citation. 337-B is ternary-only
and carries a named height-2 residual stratum. `(H)` is a **sufficient** condition for 287-B, and
287-B is itself sufficient-not-necessary for the answer (§4.5). The `2.85`-bit and `64`-bit figures
are exact arithmetic on stated formulas; all *margins* quoted for 287-B's mass remain heuristic
(`N_w = \binom{128}{w}2^w/p`) — their ordering is structural, their values are not bounds. The Lean
ledger proves the **reduction**, not the leaves.

**The prize is not proved.** But it is now one problem — safety at threshold 130 — with both
attacks closed unconditionally, three bounds stated in the right category, a sixty-four-bit core,
and a shorter list of live methods than at any point in the campaign.
