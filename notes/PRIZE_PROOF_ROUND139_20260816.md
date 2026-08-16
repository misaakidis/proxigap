# THE PRIZE — ROUND 139: the crystal TOWER (the conjectured extremal object, margin 0.1–0.3 bits), and the FOLD RECURSION — an exact self-similarity that gives the safety half an induction shape

**2026-08-16.** Asked to pick the best directions, study extremal objects near the information
limit, deep structures/topologies, and to guess what the solution looks like and work backwards.
This round produces: (A) the conjectured *true* extremal object at the binding rung and its
arithmetic; (B) an exact recursion that mirrors, on the safety side, the fold structure the corpus
has long used on the attack side — and with it a concrete elementary proof shape; (C) the tree
topology that organises both. A background experiment (running) tests (A) at `n = 16` and
Candidate 137-A at prize scale.

> **A. THE TOWER CONJECTURE.** At rung `t = 3` (`δ₃ = 125/256`, agreement `≥ 131`) the list of one
> word can a priori contain the crystal families of **every deeper rung simultaneously** — all
> antipodal sets of size `≥ 132` (plus the `λ`-mechanism's odd sizes). Exact arithmetic:
>
> | object | size | margin to `ε*\|𝔽\| = 2^{127}` |
> |---|---|---|
> | single-rung crystal `C(128,65)` (the corpus's extremal) | `2^{124.149}` | 2.85 bits |
> | tower, even sizes only (`j ≥ 66`) | `2^{126.662}` | **0.338 bits** |
> | tower with odd mechanism (`j ≥ 65`) | `2^{126.895}` | **0.105 bits** |
>
> with the exact identity `Σ_{j>64} C(128,j) = (2^{128} − C(128,64))/2`. **Conjecture: the true
> extremal list at `δ₃` is the nested tower, `2^{126.66..126.89}`, and `ε* = 2^{−128}` was chosen
> to sit just above it.** If true: the Grand List-Decoding Challenge's answer at `ρ = 1/2` is
> `δ* = 125/256` with a **0.1–0.3-bit** margin — far tighter than the 2.85-bit single-crystal
> picture — while the **MCA margin is unaffected** (Theorem A counts fixed-size sets; a deep
> codeword's subsets spread across syndrome classes, and Theorem B's `crystal·ρ_σ(𝔭)` bound
> already includes all ternary deviations). The two Grand Challenges share `δ*` but have
> different extremal counts and different margins.
>
> **Scale identity worth keeping:** the total antipodal budget is `2^{128} = 2^{n/2} ≈ √|𝔽|` —
> the tower fills half of it. Every design edge found so far (`p ≈ 2^n` in R135, the MacWilliams
> fixed rate, and now `ε*|𝔽| ≈ ` half the antipodal budget) is the single coincidence
> `n ≈ log₂|𝔽|` seen from different sides.

---

## 1. The fold recursion for lists (exact; the round's centerpiece)

Write `n = 256`, any `c ∈ RS[μ_n, k]` as `c(x) = a(x²) + x·b(x²)` with `deg a, deg b < 64`, and
any word `w` as `(w_e, w_o)` via `w_e(v²) = (w(v)+w(−v))/2`, `w_o(v²) = (w(v)−w(−v))/(2v)`. Then
for every antipodal pair `{±v}`:

> ### `c` agrees with `w` at **both** `±v` ⟺ `a` agrees with `w_e` **and** `b` agrees with `w_o` at `v²`.
>
> **Pair-agreement at level `n` is exactly interleaved (2-row) agreement at level `n/2`** — the
> adversary's problem folds along the same tower as the protocol, and the error model matches the
> interleaved code `𝒞^{≡2}` over `μ_{128}` ("a position is an error if any row disagrees",
> LANDING Def 2.9) **exactly**.

Consequences, in order of strength:

1. **Self-similarity.** Splitting agreement as `agree(c,w) = 2·A_pair + A_half` (full pairs and
   half-pairs), the list at level `n` decomposes into interleaved lists at level `n/2` indexed by
   the half-pair (boundary) pattern. With [Jo26] Thm 4.7 (`ε_mca(𝒞^{≡t}) = ε_mca(𝒞)` — interleaving
   free for MCA), **the MCA problem is exactly self-similar along the fold tower.**
2. **The safety-side mirror of Theorem A.** Theorem A decomposed the *attack* count into pairs
   plus ternary deviations; this decomposes the *safety* count into a level-down interleaved core
   plus half-pair boundary terms. The two halves are one structure on the tree, now on both sides.
3. **The tower is the recursion's fixed point.** An even word (`w_o = 0`) recurses purely: `b`
   must vanish on the agreed pairs, `a` re-enters the same problem at `n/2` — iterating gives
   exactly the antipodal tower, with the deepest fully-recursive words the monomial-like
   `x^{128}`-family. The Tower Conjecture is the statement that the fixed point is extremal.

## 2. The proof shape this suggests (elementary, generalized, by induction)

> **Candidate scheme.** Prove `max_w |Λ_n(δ)| ≤ B(n)` by induction on the fold tower:
> - **Base**: at small `n` the scaled radius falls *inside Johnson* (at `n = 8, k = 4` the
>   `t=3`-analogue radius `1/8` is far below the Johnson radius `0.388`), so the base case is a
>   *theorem* — Johnson/[BCIKS20] applies.
> - **Step**: level-`n` list ≤ Σ over half-pair boundary patterns of (interleaved level-`n/2`
>   lists), with the interleaved step lossless for MCA by [Jo26], and the boundary ("surface
>   tension") terms controlled by a deviation count — the safety analogue of `W(k)/W(0) ≈ 2^{−k}`.
>
> Every ingredient except the boundary control is either exact or an existing theorem. **The
> entire safety half compresses into: bound the half-pair boundary terms of one fold step.** That
> is where the 2.85-versus-0.1-bit question lives, and it is a *local* question — one level, one
> boundary — rather than a global one about all words at once.

This is the most promising safety-side structure the programme has: it is elementary in exactly
the user's sense (an induction with a classical base case and one local lemma to prove), it is
forced by the domain's own 2-adic structure rather than imported, and its extremal configuration
is visibly the tower.

## 3. The topology: the domain is the boundary of a binary tree

`μ_{2^8}` is the boundary of the depth-8 binary fold tree (`x ↦ x²` maps level `k` to `k−1`;
fibers are antipodal pairs). Codewords = band-limited functions on the boundary; crystal families
= functions factoring through tree levels (cylinder structures); the tower = the full cylinder
hierarchy; the fold recursion of §1 = the tree's self-map acting on the *problem*, not just the
domain. As `δ → capacity` the extremal objects refine down the tree — "approaching the
information-theoretic limit" is *descending the tree*, one rung per level, and the availability
law (`d ≤ 2.016`, R111) says the prize sits exactly one level below the root. The 2-adic solenoid
is the deep structure; FRI chose it for the protocol, and it structures the adversary equally.

## 4. Exhausted telescopes (recorded so they are not retried)

The even/odd **trace recursion on the attack side** — `ρ(𝔭) = Σ_B q^{‖B‖²}ρ_σ(𝔭₂ + t_B)` with
Banaszczyk applied per fiber, or Cauchy–Schwarz over syndrome fibers — reproduces exactly the
R128 fold bound (`2^{104.6}`, worse than R119's `2^{102.46}`): the doubling identity
`Σ_c f_c² = θ(q²)^{64}·ρ_{√q}`-type sends the nome toward 1 and loses. Both routes are the same
computation; neither improves. The attack-side fold is closed; the safety-side fold (§1) is new
because [Jo26] makes the interleaved step lossless *there*.

## 5. THE EXPERIMENTS CAME BACK — the tower is refuted at accessible scales, and the refutation is structural

**TEST A (tower nesting, `n=16`, `p ∈ {1153, 12289}`, ~100 words: C.5 across 50 `λ` values, R125
words, monomials, hill climbs): every list at agreement `≥ 11` is EMPTY.** Not small — zero words
produced a single element. Part of the explanation is structural: the fold child of `n = 16` is
`n = 8`, **below the structural-blindness threshold `2/(√ρ−ρ) = 9.66`** (R111), so `n = 16`
cannot exhibit tower behaviour whose mechanism lives one level down.

But the sharper refutation is the profile measurement:

> **The extremal word's profile is a delta.** `w = x^{15}+x^8` at `p = 1153`: `|Λ(≥9)| = 715`,
> profile `{9: 715}` — every element at agreement *exactly* 9, no mass deeper. And the fold lift
> is **exact and delta-preserving**: lifting to `n = 32` (`w₃₂ = w₁₆(x²)`, `c₃₂ = c₁₆(x²)`),
> **715/715 elements land at agreement exactly `18 = 2·9`** — verifying §1's recursion
> operationally, preserving `(relative δ, list size)` and the delta shape.

So lifts trade nothing and stack nothing: extremal profiles are single-rung, and the recursion
transports them without creating multi-rung mass. **The Tower Conjecture is refuted at every
scale I can measure**; unless a fundamentally different word type at large `n` creates multi-level
mass, the extremal list at `δ₃` is single-rung, the corpus's single-crystal picture stands, and
the margins remain 2.85 bits (MCA side). §A survives as arithmetic (the tower is still the
*ceiling* the antipodal budget allows) and as the design observation about `ε*`.

**TEST B (Candidate 137-A at `h = 128`) — corrected.** The first run required `|N| ≥ p²` — a
factor-2 threshold bug (the norm floor is `p`); its table is void. Corrected
(`S = Σ_j log|r(x_j)|² ≥ 255·ln 2 = 176.8`, 6000 samples/shell):

| `m` | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | ≥34 |
|---|---|---|---|---|---|---|---|---|---|
| `z` | 5.58 | 4.45 | 3.31 | 2.38 | 1.50 | 0.71 | −0.05 | −0.73 | — |
| gain over trivial (bits) | **26.3** | 17.8 | 11.0 | 8.4 | 4.1 | 2.0 | 0.9 | 0.4 | 0 |
| `log₂ N_m` bound | **56.0** | 71.9 | 85.6 | 94.9 | 105.6 | 113.7 | 120.6 | 126.6 | trivial |

The archimedean window is exactly `[16, ~30]` as the Jensen mean predicted (mean `S` crosses the
threshold at `m ≈ 28`), and the gains are modest (max 26 bits at the certificate shell) — real,
unconditional in spirit, Monte-Carlo-grade in fact (normal tail at `z ≈ 5.6`; a rigorous version
needs the tilted/saddlepoint LD under the Parseval constraint).

## 6. What survives this round

1. **The fold recursion (§1) — exact, now verified operationally** (715/715 lift). It, not the
   tower, is the round's durable object: pair-agreement at level `n` *is* interleaved agreement
   at `n/2`, and [Jo26] makes that step lossless for MCA.
2. **The induction proof-shape (§2)** — unchanged; the refutation of the tower *helps* it, since
   delta profiles mean the boundary terms do not have to fight multi-rung stacking.
3. **The delta-profile phenomenon** — a new measured fact about extremal words worth explaining:
   why does the extremal list concentrate on the minimal agreement exactly? (Heuristic: deeper
   agreement costs `p`-conditions; the extremal family spends its entire structure budget at the
   threshold. A proof of "profiles are deltas" would collapse the tail functional of R136 to its
   first term — a genuine safety lemma.)

## 7. Fences

§A's arithmetic is exact; its conjecture is now **refuted at `n = 16..32`** (§5) and retained only
as a ceiling. §1 is elementary algebra verified operationally at one word/715 elements; [Jo26]
Thm 4.7 cited from LANDING, not re-proved. §2 remains a scheme; its boundary lemma is unstated.
§5's TEST A covers ~100 structured words and hill climbs, not all words; `n = 16` carries the
blindness caveat, `n = 32` was probed only through lifts of one word. TEST B's first table is
withdrawn (threshold bug, caught same-session); the corrected table is Monte Carlo with normal
tails at `z ≤ 5.6`, not a theorem. §6.3's heuristic is unproved. **No bound on the prize is
proved. The prize is not proved.**
