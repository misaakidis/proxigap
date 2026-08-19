# THE PRIZE — ROUND 401 (analytic; the Keystone written, the dirt mechanisms proposed): **Part I writes the Keystone Lemma at full precision — three of its four components are proved here (singles are square-root-rational with determined signs, one per norm-form root; the pattern family has NO cylinders — a word-level 398-A; the census table is computed honestly: the raw ceiling is `2^{286}`, binding at grade `f^\ast = 19`, so the classification is worth `186` bits, a theorem and not bookkeeping), and the open kernel K4 is sharpened to one sentence — *completeness of the reflection classification for consistent de-cohering patterns* — with its intended proof shape identified as 398-A's substitution kill applied to the pattern family through the resultant chain; Part II proposes four rigidity mechanisms for the per-prime dirt in the campaign's own style, led by the one that IS the CA ultrametric nesting: the accident descent — level-`≥1` obstructions cannot be dirty at any admissible prime (their box `2^{192} < 2^{254} < p`: R387's locality, two lines), so every level-0 accident is a square-point TIE, and **the tie is unique** (two ties would put a level-1 object in `𝔭`, killed by the box — proved here, a new lemma): the dirt fibres over `128` tie-classes, and the remaining fibre-collapse is `2` bits short on the raw box (`(2\sqrt{64})^{64} = 2^{256}` vs `p > 2^{254}`) and CLOSES with the Flip Lemma (`p·2^{64} = 2^{318} > 2^{256}`) as soon as divisibility transfers to a half — the one named missing link; alternates: the half-line/real-subfield rotation (degree `64` crosses the box horizon: **any obstruction expressible in the real subfield with per-embedding box `< 2^{3.97}` dies at every admissible prime — reality is rigidity**), Galois orbit fairness (each dirty core is dirty at EXACTLY one of the `128` ideals over `p` — proved-grade from the `p^2` box — and sporadic orbits distribute fairly: a clean `7`-bit saving with structure), and Vandermonde pair-additivity (recorded with its honest threshold arithmetic: `≈ 26` shared points needed — insufficient alone)**

> **BOX CORRECTED IN ROUND 404 (2026-08-20, experiment).** M2's boxes (`|σ(D)| ≤ \sqrt{64}`,
> level-1 locality, tie uniqueness) are quoted for the ledger's obstruction; measurement shows
> they are **false for dense `e_j`-type objects** and true for **sparse ternary vectors**
> (`|σ| ≤ w`). The M2 architecture is unaffected in its algebra, but every numerical step must
> be re-run on the sparse species. 404-D replaces the ad-hoc boxes with the proved **weight
> floor** `w ≥ p^{2/d}` (and `N_0(p) = 0` unconditionally for `p > (n/4)^{n/4}`).

**2026-08-20.** Analytic; census and box arithmetic verified numerically. Sources: WRITEUP §8–9,
R363-A, R365, R369, R377-B′, R386, R387, R390-D, R395-D, R398-A, 136-B.

---

# Part I — the Keystone Lemma

**Setting.** Level 0; member word `w = w_γ` supported on `T_0`; adjacent codeword `c`;
`e = w - c`, `\mathrm{wt}(e) ≤ 126`, zero set `Z`, `|Z| ≥ 130`, folding into `f^\ast` full
cells and `g^\ast` singles (`2f^\ast + g^\ast ≥ 130`). **De-cohering:** `f^\ast ≤ 63` (the
folded pair is not window-determined one level down; the support spreads over `≥ 65` cells).

> ### **Keystone Lemma.** The consistent de-cohering patterns are reflection/antipodal-classified: their census at level `k` is at most `(1 + N_0^{(k)})·(3^{n_k/4}+1)/2`, the char-`0` census being exactly the scheduled ladder.

**K1 (singles are square-root-rational — proved).** A single zero at `x` (`e(x) = 0`,
`e(-x) ≠ 0`) satisfies `e_e(y) + x\,e_o(y) = 0`, `y = x^2`. If `e_o(y) = 0` then also
`e_e(y) = 0` and both `±x` would be zeros — a full cell, not a single. So `e_o(y) ≠ 0`,
`x = -e_e(y)/e_o(y)` — **the sign is determined by the cell** — and squaring gives
`P_e(y) = e_e(y)^2 - y\,e_o(y)^2 = 0`: singles inject into the roots of the fold norm form,
one per root, `g^\ast ≤ \deg P_e ≤ 127`. ∎

**K2 (the honest size of the lemma — computed).** The raw pattern ceiling
`\sum_{f^\ast=2}^{63} \binom{128}{f^\ast}\binom{256-2f^\ast}{128-2f^\ast} = 2^{286.3}`,
binding at `f^\ast = 19`; against the ladder target `2^{100.44}` the classification is worth
**`186` bits**. The two consistency equations (the `+2` rung: zeros beyond the `128` that
determine `e`) and K1's root constraint are what must supply them — self-referentially (the
root set depends on `e`), which is exactly why the count must go through the classification
and not through positions.

**K3 (no cylinders in the pattern family — proved; the word-level 398-A).** For
`P ⊆ \mathrm{supp}(w)` nonempty, the certifying-window equations
`E_j(P, \{f\}) = \sum_{t∈P} \tfrac{t^j w(t)}{w_P'(t)} \prod_{r∈P∖t}(r-f)` (`j = 0,1`) have
degree `|P|-1` and evaluate at `f = t` to `w(t)·(\text{nonzero})`: identical vanishing forces
`w|_P = 0`, impossible on the support. **Every window and every pattern direction is
sporadic; no structured window mass exists at the word level.** ∎ (So the ladder is not
hiding in cylinders — it must come from the values, i.e., from the classification.)

**K4 (the open kernel — sharpened).**

> *Completeness*: every consistent de-cohering pattern is reflection-symmetric up to the
> classified sporadics — the **uniqueness direction** of the corpus's classification, whose
> existence direction is proved (R363-A: reflection ⟹ middle vanishing; R365: the ladder
> counts; R369: peeling to pair-free cores; R377-B′: two gravity lines meet only at the
> origin).

*Intended proof shape.* The two consistency equations are two independent gravity conditions
(`λ_0, λ_1`); K3 kills their cylinders separately; the simultaneous locus is governed by the
**resultant chain** `\mathrm{Res}_f(E_0, E_1)` in the remaining single-positions — one more
398-A-style substitution round, now on `\mathrm{Res}`: its identical vanishing should force
the reflection factorization (377-B′'s two-gravity mechanism is precisely the `|P|`-point
evaluation of this resultant). *Evidence*: fold-MITM measurements to `h = 32` found zero
unclassified ternary solutions, ever. *This is the campaign's designated next theorem.*

# Part II — rigidity mechanisms for the per-prime dirt, in house style

**M2 — the accident descent (the CA ultrametric nesting, replayed at `p`) — PRIMARY.**

* *Locality (R387, two lines).* A level-`≥ 1` obstruction has per-embedding box `\sqrt{64}`
  over `64` embeddings: `|N| ≤ 64^{32} = 2^{192} < 2^{254} < p` — it cannot lie in `𝔭`
  unless it is `0`. **Dirt is a strictly level-0 phenomenon.**
* *Ties.* By the descent (R395-D), a level-0 accident with no joint level-1 accident (now
  impossible) is a square-point tie: `𝔭 \mid D_e - ζD_o` for some `ζ ∈ μ_{256}`.
* *Tie uniqueness — proved here.* Two ties at `ζ_1 ≠ ±ζ_2` give
  `𝔭 \mid (ζ_1 - ζ_2)D_o`; `ζ_1 - ζ_2` has `2`-power norm (136-B), a unit mod odd `𝔭`, so
  `𝔭 \mid D_o` — a level-1 object in `𝔭`: `D_o = 0`, degenerate (then `P = D_e^2` and
  `D_e = 0` too). **Every sporadic dirty core has exactly one tie**, and the tie-root map
  `T \mapsto ±ζ_T` fibres the dirt over `128` classes. ∎
* *The fibre collapse — the named missing link.* Two dirty cores in one tie-class give
  `𝔭 \mid ΔD_e - ζΔD_o`. If divisibility could be transferred to a half (`𝔭 \mid ΔD_e`),
  the level-1 difference box `(2\sqrt{64})^{64} = 2^{256}` is only `2` bits over `p`, and the
  Flip Lemma (`v_𝔮(2) = 64` in `ℤ[ζ_{128}]`) closes it: `p·2^{64} = 2^{318} > 2^{256}` —
  same-cell-set fibre-mates collapse, and the pattern census of a fibre is Singleton-small.
  **What is missing is exactly the half-transfer** (the relative norm squares the box; a
  linear transfer is needed — e.g. a second, conjugate divisibility).

**M-REAL — the half-line rotation: reality is rigidity.** The real subfield
`ℚ(ζ + ζ^{-1})` has degree `64`: a real algebraic integer with per-embedding box `< 2^{254/64}
= 2^{3.97}` has `|N| < 2^{254} < p` — **it cannot be dirty at any admissible prime.** The
half-line theorem (R363-A/377-B′: `e_{m/2}(T) ∈ u·ℝ`, `u^2 = \prod T`) rotates the middle
obstruction onto a real line with *known* unit `u`: if the dirt condition can be normalized
to `D_T/u ∈ ℤ[ζ+ζ^{-1}]` with the box controlled (the write-up item: the normalized object's
box, not the crude `e_j` sum), the per-prime dirt dies outright. The mechanism is the
campaign's own reality theorem doing arithmetic work — the natural partner of M2's tie
(the tie says `D_e/D_o` is a root of unity mod `p`; reality says the middle ratio is real:
two constraints, one point).

**M4 — Galois fairness — proved-grade, `7` bits + structure.** `|N(D_T)| ≤ 2^{448} < p^2`
gives `v_p(N) ≤ 1`: **each dirty core is dirty at exactly one of the `128` ideals over
`p`.** Galois-naturality (`D_{σT} = σ(D_T)`) makes the orbit `\{σT\}` hit each ideal exactly
once; sporadic cores have trivial stabilizer (stabilized = reflection/rotation-symmetric =
scheduled, R177/363): so `N_0^{\rm spor}(𝔭) = \#\text{orbits} = \#\{\text{dirty cores}\}/128`
— and each orbit is a single structured object.

**M1 — Vandermonde pair-additivity — recorded, insufficient alone.** Vandermonde factors
`(t_i - t_j)` have `v_𝔮 = 2^{8-k}` per pair (`k` the `2`-order of `t_j/t_i`): products over
shared PAIRS are additive. Threshold arithmetic: generic pairs carry `v_𝔮 = 1`, so `> 322`
needs `≈ 26` shared points — and `26`-point patterns are far too many (`2^{54+}`). Useful
only on `2`-adically clustered configurations (where per-pair valuations are large), i.e.,
combined with the tree — a supplement to M2, not a mechanism alone.

**Ranking.** M2 is the house move — it is literally the CA nesting: accidents nest down the
tree, the boxes shrink below `p` at level 1, ties are forced and unique, and one linear
half-transfer stands between the fibres and Singleton. M-REAL is the elegant closer if the
normalized box works. M4 is free and should be folded into any census. M1 is a spare part.

## Status

```
K1  PROVED: singles are square-root-rational, sign determined, one per norm-form root.
K2  COMPUTED: raw ceiling 2^286.3 (binding f* = 19); the keystone is a 186-bit theorem.
K3  PROVED: no cylinders in the word-level window/pattern family (398-A at the word).
K4  OPEN (sharpened): completeness of the reflection classification; resultant-chain attack.
M2  descent: locality (R387) + TIE UNIQUENESS (proved here) + the named missing link
    (half-transfer; 2 bits + Flip Lemma close the rest).
M-REAL / M4 / M1: stated with arithmetic; M4's exactly-one-ideal is proved-grade.
```

## Fences

K1/K3 are complete proofs as displayed. K2 is a ceiling, not a bound on anything — it
quantifies the lemma. K4's resultant attack is a plan; nothing about `\mathrm{Res}` is proved
here. M2's tie uniqueness assumes the level-1 box story (R387's per-embedding `\sqrt{64}`,
quoted) and the descent's trichotomy (R395-D, proved); the half-transfer is open. M-REAL
requires the normalized object's box — the same ledger item 399's retraction exposed, now
with a precise target (`< 2^{3.97}` per real embedding). M4 needs Galois-naturality of
`T \mapsto D_T` (expected, unverified). No experiments run.

**The prize is not proved.** But its two remaining quantities now each have a face: the
keystone is a 186-bit classification whose existence half is proved and whose uniqueness half
has a named attack, and the dirt is a fibre-collapse over 128 unique ties, two bits and one
linear transfer away from Singleton.
