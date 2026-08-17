# THE PRIZE — ROUND 226 (analytic): **the referee pass** (six findings, one real error caught, one stale document), and five theorems from one new identity — **the `G`-cocycle law** — paying **19 of the gate's 30 bits**: node-root avoidance (226-A), the cocycle law (226-B), the refined packing `2^{124} → 2^{105}`-grade (226-C), a five-line re-proof of the rigidity radius showing `r = 32` is exactly "Wronskian degree < node count" and closing (G1) at `r ≥ 38` (226-D), and the (G2-given) finite-certificate schema (226-E)

**2026-08-17.** Instructed: review the current proof chain and give feedback; continue the
elementary/geometric/analytic chain. Part 0 is the review (the requested feedback). Parts 1–5
are the round's theorems — all elementary (parity of degrees, one polynomial identity, packing),
no computation, parameters last.

---

## 0. The referee pass — findings on the one-page proof and the two gates

Scope: the downstairs chain was re-audited *deep* this round (R215/216/218 re-read line by line;
the node identity, the separation, and the universe re-derived from scratch and cross-checked);
the upstairs chain was reviewed at schema level only (its links were not re-derived here).

**F1 — verdict: the chain is sound; all open content is in the two gates.** Every downstairs
compression in R224's page matches its source note in corrected form. Three independent
re-derivations agreed with the record: (i) the separation of the gate family follows in one line
from small-skeleton purity via the group law of symmetric difference
(`T₁ΔT₂ = (T₀ΔT₁)Δ(T₀ΔT₂)`, so mates-of-mates are mates and purity at `ς ≤ 31` forces
`|KΔK′| ≥ 34` by parity) — this is R225-A's "D5, corrected" input, confirmed; (ii) the planting
law re-derived from 216-A's product identity (Part 1); (iii) the rigidity radius re-proved by a
new route landing on the same `r = 32` (Part 3) — the strongest kind of confirmation, an
independent proof.

**F2 — a real (minor) error in R216 §3.** The parenthetical *"the all-paired `K` (which would
give `G = 0`, every `S` dividing)"* is **false**: by the cocycle law (226-B), an all-paired
configuration `P = ∏(x²−u_i²)` has `k₁ = 0` and `G = k₀ = ∏(σ−u_i²) ≠ 0`. It *plants* exactly
when its pair-squares sit on node-squares, and it is excluded from the gate count not by `G = 0`
but by the parametrization (pairs are completions, not skeleton members — 218-A's
`Q_I(σ_j) = 0` handles pairs sitting on nodes correctly). The *conclusion* stands; the *reason*
in §3 was wrong. No downstream damage found.

**F3 — the level dictionary is the top documentation debt (the live R214 error class).**
Witnesses of ambiguity collected this round: R224's setting line says `d = n/2 − 1` (= 127 at
`n = 256`) while its own recorded plug-in is `(n, d) = (256, 63)`; `GEOMETRIC_PRIZE` §0 says
`d = 127` while the late rounds work at `d = 63`; the mass constants `C(95,15)` and `C(47,7)`
could not be re-derived from any single consistent `(|T|, ς, pool)` assignment in a fresh read,
while the crystal's `C(127,63)` (`|T| = 127 = 1 + 2·63`, pool `= 127` pairs) re-derives
instantly. What IS pinned, by cross-check against 216 §3's `#K ≤ 2^{187}`
(`= C(128,63)·2^{63}`, exact match): **skeletons are `±`-free subsets of `μ_256`, sizes
`ς ≤ 63`, over the 128 antipodal pairs; node-squares `σ_j ∈ μ_64` with node-root pairs
`{±ρ_j} ⊂ μ_128 ⊂ μ_256`.** All of this round's arithmetic uses only the pinned facts. Owed: one
displayed table (object / lives in / size / count / round of record) before any further mass
constant is trusted.

**F4 — sharpenings of record.** R225-A's baseline is `2^{123.7}` at Stirling precision, not
"`2^{128}`-grade" (conservative, no harm). `THE_ANSWERS.md` §4 was stale by two rounds — it
still stated the gate at `N₁₆ ≤ 2^{66}` (pre-218 softening, pre-225 baseline); updated this
round.

**F5 — (G2)'s quantifier should be split.** The challenge's own notation `δ*_𝒞` ties the answer
to the given code, licensing a **given-field** reading of (G2); in that reading (G2) is *finitely
certifiable* (Part 5's schema — one truncated theta plus a proved tail). The **uniform** reading
(adversarial field) is a different and harder statement: R211's knife edge (`1.93` vs `1.97`)
means *no grade-level argument can ever close it* — only a sharp-constant page (189-B
second-shell) or the Hecke route. Recommendation: state (G2-given) and (G2-uniform) separately
in `THE_ANSWERS.md` §4; they have different proof obligations and different consumers.

**F6 — the R225 frames, repriced after contact.** Unpacked against the gate this round: the
**Donoho–Stark-stability** frame's natural proof is induction along the fold — i.e. it *is* the
transfer recursion in new clothes; the **slice-rank** frame lacks the integrality that makes CLP
bite (the incidence tensor's entries are generic `𝔽_p` values, and rank bounds without a
subset-sum structure return dimension counts we already have); and the sign layer of the gate is
packing-dominated (the `(s, ε)` factorization: fixing the squares `s(K)`, the `ε`-sign freedom
`2^{63}` exceeds the shadow count, so the content sits in the *squares* layer — the 2-adic
chirality again). Both frames downgrade from "promising, untried" to "re-lands on the
self-similar recursion". **The frame that pays is packing** — as Parts 2–3 now demonstrate.

---

## 1. Theorem 226-A (proved) — node-root avoidance

**Statement.** Let `K` be a `±`-free split skeleton planted at the node-square set
`S = {σ_j}₁⁶` (i.e. `G_K(σ_j) = 0`), and let `±ρ_j ∈ μ_128` be the square roots of `σ_j`. Then
for every `j` with `σ_j ≠ y₀²`:

> ### `K ∩ {ρ_j, −ρ_j} = ∅` — **exotic skeletons avoid all 32 node roots entirely.**

If `σ_j = y₀²` for (at most) one `j`, then instead every exotic contains `y₀` at that node.

**Proof.** Evaluate 216-A's product identity `2wG_K(w²) = (w+y₀)P_K(w) + (w−y₀)P_K(−w)` at
`w = ρ_j`. If `ρ_j ∈ K` then `P_K(ρ_j) = 0`, and `G_K(σ_j) = 0` gives
`(ρ_j − y₀)P_K(−ρ_j) = 0`; since `ρ_j ≠ y₀` (the excluded clause), `P_K(−ρ_j) = 0`, so
`−ρ_j ∈ K` — contradicting `±`-freeness. The `w = −ρ_j` evaluation gives the *same* condition
(the two square roots impose one condition — consistent with codimension 16). For the clause: at
`σ_j = y₀²` the identity at `w = y₀` reads `G_K(y₀²) = P_K(y₀)`, so planting forces
`P_K(y₀) = 0`, i.e. `y₀ ∈ K`. ∎

**Remark (the ratio form, and the three chains' loop closed).** At a node with
`P_K(±ρ_j) ≠ 0` the identity says exactly

> `P_K(ρ_j)/P_K(−ρ_j) = (y₀ − ρ_j)/(y₀ + ρ_j)`,

i.e. planting = the `g`-invariant equation of 202-A (`g_K(ρ) = ∏_{y∈K}(ρ−y)/(ρ+y)` up to sign,
pinned to the marked point's Möbius ratio) = a multiplicative equation among Siegel units
`ζ^a(1−ζ^c)`-differences (R219). **Planting (216) = `g`-invariant (202) = Siegel-unit equation
(219): the three unified chains are three coordinate systems on this one displayed line.**

## 2. Theorem 226-B (proved) — the `G`-cocycle law

For fold decompositions `P = p₀(σ) + x·p₁(σ)`, `Q = q₀ + x·q₁` (`σ = x²`) and any `y₀`:

> ### `G_{PQ} = G_P·G_Q + (σ − y₀²)·p₁q₁.`

**Proof.** `(PQ)₀ = p₀q₀ + σp₁q₁`, `(PQ)₁ = p₀q₁ + p₁q₀`; expand `G_{PQ} − G_PG_Q`. ∎

Corollaries, each one line: (i) **pair factors are exactly multiplicative**:
`G_{(x²−u²)Q} = (σ−u²)·G_Q` (this is what corrects F2, and it is 226-A's engine at the level of
factors: a completion pair donates the root `u²` to `G`); (ii) `G` is multiplicative modulo
`(σ − y₀²)`, with `G_P(y₀²) = P(y₀)`; (iii) restoring parity conventions it reproduces 220-A's
extension shape. The law is the algebraic backbone of the whole `y₀`-section calculus.

## 3. Theorem 226-C (proved) — the refined packing: 19 of the 30 bits

All in R225-A's coordinates (63-element skeletons in `μ_256`, pairwise `|KΔK′| ≥ 34`, hence
`|K∩K′| ≤ 46`, hence 47-subsets unique to their skeleton; universe pinned by F3). Two proved
per-element structures were left unspent by R225-A, and packing inherits both:

1. **`±`-freeness is definitional for skeletons** (215-B/216-B), so 47-shadows are `±`-free:
   universe `C(256,47) → C(128,47)·2^{47}`. Bound: `2^{123.7} → 2^{116.2}` (**−7.5 bits**).
2. **Node-root avoidance (226-A)** removes the 16 node pairs from the 128: universe
   `C(112,47)·2^{47}`. Bound: `→ 2^{104.8}` (**−11.4 bits**).

Smaller-`ς` strata (`ς ∈ [33, 61]`, shadows of size `ς − 16`) are geometrically dominated (step
ratio `≈ 0.22` per `ς`-step, sum `× 1.28`), and the `σ_j = y₀²` clause costs `< 1` bit. Hence:

> ### `N₁₆ ≤ C(112,47)·2^{47}/C(63,16) · 1.28 ≈ 2^{105.2}` — **unconditional; the concentration gate now owes ≤ 7.2 bits against its `2^{98}`-grade budget.** ∎

*Robustness remark.* A second, separation-free proof of the same grade: a 47-shadow plus the 16
planting conditions is `47 + 16 = 63` linear conditions on the 63 free coefficients of monic
`P_K` — generically the shadow *determines* the skeleton by linear algebra alone, so the count
is again bounded by the shadow universe (off a degenerate locus). Packing and pinning
independently certify the same figure; neither yet spends the other's structure fully.

*What is still unspent:* the 16 planting equations' `𝔽_p`-content (only their combinatorial
shadow — avoidance — is spent), balance (spent on the budget side by 218, correctly not
double-counted here), `τ`-constancy beyond the fiber definition, and extension-isolation
(220-A/B).

## 4. Theorem 226-D (proved) — rigidity radius from the cocycle law; the last 7 bits are a pencil

Let `K = C ⊔ A`, `K′ = C ⊔ B` be co-planted `±`-free skeletons (common core `C`, disjoint tails
`|A| = |B| = q`, so `|KΔK′| = 2q`), no node at `y₀²`. Write `W := G_A b₁ − G_B a₁`
(`deg W ≤ q − 1`).

**(a) `S | W` always.** At each node `ν`: the two planting equations give
`G_C(ν)·W(ν) = 0` (cross-multiply; the `(ν−y₀²)c₁a₁b₁` terms cancel). If `G_C(ν) = 0`, then
`±`-freeness of `C` forces `c₁(ν) ≠ 0` (else `c₀(ν) = c₁(ν) = 0` gives a `±`-pair in `C`), so
planting of `K` and `K′` forces `a₁(ν) = b₁(ν) = 0`, whence `W(ν) = 0` directly. Either way
every node is a root of `W`. ∎

**(b) `q ≤ 16 ⟹ K = K′` (the radius `r = 32`, re-proved).** `deg W ≤ q − 1 ≤ 15 < 16 = |S|`
forces `W ≡ 0`, i.e. `a₀b₁ = a₁b₀`; `gcd(a₀,a₁) = 1` (`A` `±`-free and split) gives
`(b₀, b₁) = λ(a₀, a₁)`; matching the monic leading coefficient gives `λ = 1`, `P_A = P_B`,
`A = B`. ∎

> ### The rigidity radius is `32 = 2·16` **because `deg W = q − 1` crosses the node count at `q = 17`** — the corrected `π = 16` of R214, now visible as a single degree comparison.

**(c) The pencil characterization of the remaining bits.** For `q ∈ [17, 19]` (distances
`|KΔK′| ∈ [34, 38]`), a co-planted pair requires `W = S·h` with **`deg h ≤ q − 17 ≤ 2`**: given
`(A, h)`, the relation `a₀b₁ − a₁b₀ = S·h` is linear in `(b₀, b₁)` with homogeneous solutions
`span(a₀, a₁)` — the candidate tails `B` form **an explicit pencil of dimension ≤ 4** (three
coefficients of `h` plus the line), and the open question is how many members of that pencil are
`±`-free split divisors. By the packing arithmetic of Part 3, excluding distances `≤ 38` (i.e.
pushing the radius `32 → 38`, shadows `47 → 44`) yields `N₁₆ ≤ 2^{95.9}`:

> ### **(G1) closes if the pencil is `2^{grade}`-sparse in divisors** — the remaining 7.2 bits are exactly: *tails of size 17–19 whose Wronskian is `S·(deg ≤ 2)` are rare*. The gate's residual content is one pencil-incidence statement with all parameters small and explicit.

(The same 7.2 bits have two other equivalent faces, recorded for attack diversity: the
squares-layer sparsity of the `(s, ε)` factorization, and "one dispersion bit per 2.3 planting
equations". All three are `N4′`-shaped — Law 6 holds to the end — but this instance has degree-2
slack and 34-element support, the smallest such object the campaign has produced.)

## 5. Theorem 226-E (schema, proved shape) — (G2-given) is finitely certifiable

For the log-unit lattice `Λ_u` (rank 63, `λ₁(Λ_u) ≥ 4.3` by Amoroso–Dvornicich) and the given
field's Hecke point `x₀`, the gate quantity is `Θ(x₀) = Σ_{v∈Λ_u} e^{−πt′‖v − x₀‖²}`-type
(196-C's normalization). For any cut radius `R`:

> `Θ(x₀) ≤ Σ_{‖v−x₀‖ ≤ R} e^{−πt′‖v−x₀‖²} + T(R)`, with the tail
> `T(R) ≤ e^{−πt′R²/2}·Θ_{Λ_u}(t′/2)` (Banaszczyk split `‖v‖² ≥ R²/2 + ‖v‖²/2`), and
> `Θ_{Λ_u}(t′/2)` bounded by the AD floor + 211-A's defect law — every constant explicit.

The finite sum is a certified computation over lattice points in one ball (finite by AD, size
polynomial-grade at `R ≈ 2λ₁`); if the measured value plus `T(R)` is under `log 7.18` — the
standing belief gives `e^{−9}`-grade room — **the given-field half of the prize is discharged by
one certificate** when computation is allowed again. The schema costs nothing now and converts
(G2-given) from "an L-function estimate" into "a checkable inequality with a proved tail". ∎
(shape; the normalization bookkeeping against 196-C is a grade pass to do at certification time)

## 6. Status

```
DOWNSTAIRS (G1):  N₁₆ ≤ 2^{105.2} proved (was 2^{123.7}) against budget 2^{98}-grade;
                  residual = the q ∈ [17,19] pencil (deg-2 slack) → radius 38 → 2^{95.9}: closed.
UPSTAIRS (G2):    split into (G2-given) [finite certificate, schema proved] and
                  (G2-uniform) [knife edge; sharp-constant page or Hecke route].
REVIEW:           chain confirmed by three independent re-derivations; one wrong justification
                  (216 §3) corrected; THE_ANSWERS §4 refreshed; level dictionary owed.
```

## Fences

Part 0's audit re-derived downstairs objects only; upstairs links were not re-proved here.
226-A/B/D are complete elementary proofs *given* 216-A's identity and the `±`-free/split
definitions of the skeleton parametrization (both re-verified against R215/216 texts this
round); the `σ_j = y₀²` clause is handled and costs `< 1` bit. 226-C's figures are Stirling-grade
(`±0.3` bits); its strata sum and the `y₀²`-clause are bounded, not exact; it inherits R225-A's
separation input, whose provenance was re-derived (F1.i) — and its *second* proof (pinning
determinacy) is generic-position, stated as robustness only. 226-D(c) is a *characterization* of
the open content, not a bound: the pencil's divisor-sparsity is unproved — it is the gate.
226-E is a schema: the truncation inequality is standard and proved in shape; the normalization
against 196-C and the actual certificate are future work, the latter requiring computation now
forbidden. The `2^{98}` budget figure inherits 218-B at grade precision. **No bound moved on the
prize itself. The prize is not proved — but (G1)'s open content shrank from 30 bits to a
7-bit pencil statement with degree-2 slack, and (G2)'s given-field half now has a
certificate-shaped exit.**
