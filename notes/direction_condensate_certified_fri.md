# Research direction: condensate-certified FRI

*2026-07-19. A STARK-specific program: a proximity test whose soundness analysis
consumes only theorems this corpus already has — not the open list conjecture.
Companion: `stark_playbook.md` (items C.9–C.13), `rung_theorem.md`,
`../DIRECTION.md` (STEP 1/2 pincer), `../bridging_lemma.md` (B2/B2⁺/B8/B9⁺).*

## The idea in one paragraph

The corpus has cornered FRI's exposure to a single family. Every cheating
configuration is either **gas** — generic, annealed by each round's fresh
challenge (B8, Lean; the right quantifier for a protocol, since the word is
committed before the challenge) — or **condensate** — fold-invariant,
antipodally/subgroup-structured, exactly enumerable (Sivek/Lam–Leung tower,
provably poly). The open ℓ∞ problem is needed only to handle the condensate
*blindly*. But FRI is not blind: the verifier already opens `f(x)` and `f(−x)`
at every fold query, so the condensate's signature — excess antipodal structure,
persisting down the tower at exactly relative weight `s/m` — is in the
transcript at **zero extra queries**. Add an explicit antipodal-consistency /
fold-persistence side-condition, and prove soundness by case split: structured
cheaters are *caught* (their count is a theorem), everything else is *annealed*
(also a theorem). If it closes, FRI gets proven — not conjectured — soundness
at δ up to the reserve floor `1−ρ−Θ(1/log n)` on 2-power domains, while the
list grand challenge stays open. The open problem is engineered around, not
solved.

## Milestones

- **M1 [assembly of in-hand pieces].** *Gas half:* for any committed `f` whose
  persistent sector is empty at threshold θ, per-round soundness error ≤
  annealed + `q^{−s}`-exceptional. Ingredients: rung identity (Lean, 0 sorry),
  B8 half-quenched (Lean), fold polarization (STEP 1: generic/antipodal
  generators polarize to far; only the subgroup family is a fold fixed point).
- **M2 [protocol design].** The statistic `S(f)`: antipodal agreement /
  fold-persistence aggregated from existing openings; baseline distribution
  under honest and random words; rejection rule. Zero extra queries.
- **M3 [the load-bearing new theorem — "visibility"].** Any `f` that is δ-far
  yet fools the standard test with noticeable probability has persistent-sector
  mass ≥ θ, hence `S(f)` deviates detectably. Strictly weaker than the list
  conjecture: not "the list is small" but "large lists are antipodally
  *visible*". Support: the rigidity reduction's proven half (symmetric-`z`
  sector poly, `Rigidity.lean`), ~~Λ_max condensate-achieved exactly through
  `s=42`~~ — **withdrawn**, and this file's own iteration-3 section already said
  so: argmax sits at quarter/mixed `z ≠ 0` at v₂-rich primes
  (`notes/audit_three_items.md`; `Λ_max = X_0` survives only at `A ≪ 1`) —
  STEP-2 adversarial search found no dangerous invisible family.
- **M4 [adaptivity].** Fiat–Shamir grinding: the exceptional generator set is
  `q^{−s}`-sparse; quantify the grinding advantage into the soundness error.

**Positioning.** Chai–Fan 2026/858 buys above-Johnson CA with 2× queries and
annealed guarantees; 2026/861 exploits the same orbit symmetry but needs a
dominance conjecture for general inputs. This direction is the quenched-side
counterpart: the symmetry consumed as a *detector*, backed by the enumerable-
condensate theorems, at zero query overhead.

**Kill criterion.** M3 is the open problem's shadow. If there exist δ-far words
with lists beyond the trivial partition floor whose error geometry is
antipodally flat AND fold-non-persistent, the detector is blind and the
direction degrades to a conditional result. That is cheaply falsifiable — the
experiment below.

## The M3 falsification probe — PREDICTIONS (registered before first run)

`experiments/antipodal_visibility.py`. RS[𝔽₉₇, μ₁₆, k=2] (matches the corpus
N_t toys). Above-Johnson threshold t=5 (agr ≥ 5/16; Johnson agr ≈ 5.66;
annealed ≈ 5e−3), below-Johnson control t=6. Exact list counts by pair-subset
interpolation (every agr ≥ 2 codeword found). Statistics per word: `L_t`;
`D_fold` = mean over 16 random γ of relative distance of the folded word
`f_e + γ f_o` (on μ₈) to the folded code; error-support antipodal-paired
fraction and μ₈-subgroup fraction w.r.t. each listed codeword. Families:
random; codeword+gas error (wt 11); subgroup-supported error (μ₈, wt 8 and
μ₈+3, wt 11); paired-support error; minimally-paired error; 3-split words
(f = c₁/c₂/c₃ on a partition 6+5+5, both paired and unpaired partitions);
hill-climbs maximizing `L` and maximizing `(L, D_fold)` jointly
(the adversarial "large list, gas-like" search), ~25k evaluations total.

- **V1**: random words: `L₅` mode 0, max ≤ 2; gas errors polarize
  (`D_fold ≥ 0.7` typical).
- **V2 (calibration)**: 3-split words give `L₅ = 3` (= ⌊n/t⌋, the trivial
  partition floor) with arbitrary geometry, including unpaired, and high
  `D_fold` — so the visibility claim starts strictly ABOVE the floor.
- **V3**: subgroup/paired families are fold-persistent (`D_fold ≤ 0.55`, the
  s/m fixed point) and attain the maximal observed `L₅`.
- **V4 (M3 core)**: within budget, NO word with `L₅ ≥ 4` (beyond the floor)
  and `D_fold ≥ 0.7`: beyond-partition lists force fold-persistence.

## RESULTS (2026-07-19, first run, ~25k evaluations)

- **V1 PASS.** Random: `L₅` max 1. Gas wt-11: `L₅` ≤ 2, `D_fold = 0.83`.
- **V2 PASS.** Both split families hit `L₅ = 3` exactly, with unpaired
  geometry and `D_fold ≈ 0.80` — the floor is structure-free, as registered.
- **V3 SPLIT.** Persistence: **exact** — μ₈-supported wt-8 errors give
  `D_fold = 0.495` vs the predicted `s/m = 0.5` fixed point. But the subgroup
  families did NOT exceed the trivial floor (`L₅ ≤ 2 < 3`): at this scale the
  condensate confers persistence, not yet list excess.
- **V4 PASS, but VACUOUSLY.** No word with `L₅ ≥ 4` was found by any family or
  either hill-climb — the beyond-floor regime is **unpopulated** at
  (n=16, k=2, t=5) within budget. No kill for M3; also no positive stress.
- **REFINEMENT (unregistered, the run's real finding): fold-persistence is
  subgroup-support-specific, not antipodal-pairing-generic.** Fully-paired
  wt-11 supports: `D_fold = 0.74`; minimally-paired: `0.84`; subgroup μ₈:
  `0.495`; subgroup+3 contamination: `0.80`. Two consequences: (i) the M2
  statistic should target *fold-persistence / subgroup alignment*, not raw
  antipodal pairing of the error; (ii) persistence is fragile under
  contamination — a cheater who noises the structured family to evade the
  detector also destroys the structure that made it dangerous, which is
  exactly the shape the M3 rigidity claim needs.

**Next iteration (required before M3 is genuinely stress-tested):** scale to
n = 32/64 and seed the search with explicit Sivek/KKH condensate words — the
constructions that provably carry beyond-floor lists at boundary radii — then
re-run the Pareto test (`max D_fold at each L ≥ ⌊n/t⌋+1`). Only a populated
beyond-floor regime can kill or corroborate visibility.

## RESULTS, iteration 2 (2026-07-19, `antipodal_visibility_scaled.py`, n=32/64)

Design change forced by honesty: the first iteration's "partition floor" was
not the true trivial bound — a **pencil** (L lines through one domain point,
disjoint agreement sets elsewhere) is structure-free and realizes
`L_pencil = ⌊(n−1)/(t−1)⌋ > ⌊n/t⌋`. The visibility bar must sit above ALL
generic-incidence constructions; predictions W1–W4 registered in-file.

- **W1 PASS.** Pencils hit exactly `L = L_pencil` (5 at n=32, 6 at n=64) with
  generic geometry and `D_fold ≈ 0.88–0.93`. The trivial family at k=2 is
  incidence geometry, and it is entirely non-persistent.
- **W2 PARTIAL.** Coset-aligned splits are more persistent than generic splits
  (`D_fold 0.73–0.74` vs `0.85–0.90`) but not ≤ 0.6 as predicted: full
  antipodal pairing (paired = 1.00) without subgroup support buys only partial
  persistence. Sharpens iteration 1's refinement: the fold fixed point needs
  *subgroup support*, and coset-blocks of lines are only halfway there.
- **W3 PASS (still vacuously at the top).** Neither 400-word families nor
  climbs (12k/6k evals, pencil+subgroup seeds) found ANY word beyond
  `L_pencil` — at k=2 toys, every achieved list level is realizable
  structure-free, and the beyond-incidence regime is empty. No kill for M3;
  the arithmetic danger zone remains unpopulated at these shapes, consistent
  with the corpus finding that the condensate advantage lives at boundary
  parameter shapes (`k = Θ(s)`), not at k=2.
- **W4 PASS, sharply.** Boundary subgroup errors sit at `D_fold = 0.495 /
  0.498` at n = 32/64 — the `s/m = 0.5` fold fixed point, exact and
  scale-stable.

**Iteration-2 verdict for the program.** The M2 detector statistic is
validated: `D_fold` separates the one dangerous family from everything generic
with **zero overlap** (≈0.50 vs ≥0.85 across ~5k words and all adversarial
climbs, two scales). What the toys cannot yet do is populate lists beyond
generic incidence — that regime IS the open problem's habitat. So the program's
empirical status: detector works; visibility (M3) unfalsified twice but only
weakly stressed. Next escalation: k ≥ 4 (pencils generalize to low-degree
curve designs — compute the generic-incidence floor there), or drive the word
constructions directly from the `E_w` fiber object at boundary shape
(`condensate_rigidity.md`: `Λ_max = X_0` coset-union count — ~~exact to s=42~~,
**withdrawn**; holds at `A ≪ 1` only, `notes/audit_three_items.md`),
where beyond-incidence lists provably exist and their `D_fold` can be measured.

## RESULTS, iteration 3 (2026-07-19, `fiber_word_visibility.py`, fiber-driven words)

Locator correspondence implemented: `f = −S_z` on μ_n makes every fiber member
`M ∈ E_w^{-1}(z)` a codeword of `RS[k=m−2]` agreeing on exactly `M` — fiber
mass becomes list mass. Configs at the prize shape `s/√p = 1.00`:
(p,n,m) = (257,16,8) and (577,24,8), k=6, t=8. Predictions X1–X5 / Y1–Y5 in
the script docstring.

**The correspondence is exact, and it populated the beyond-incidence regime:**
`L = X_z` on the nose in all three fiber words (6=6, 15=15, 22=22) — the first
machine-verified word-level lists beyond generic incidence in this program.

**Condensate-dominated shape (n=16/𝔽₂₅₇, A = 0.19): visibility is maximal.**
X1–X3, X5 PASS: argmax fiber = (0,0), 100% coset-structural, zero gas; the
fiber word is EVEN (`f_o ≡ 0`), `D_fold = 0.500`, γ-variance exactly 0 — and
the adversarial climb's best beyond-floor word (L=5) was itself even
(var = 0.0000). Everything with a beyond-incidence list is fold-degenerate.

**Gas-dominated shape (n=24/𝔽₅₇₇, A = 2.21): naive M3 is DEAD there — and
that is the two-fluid law, not a failure of the program.** t=8 sits deep past
Johnson at n=24, where the annealed fiber A > 1: random words reach L=11,
pencils L=12, and the climb found **L=21 with fold statistics
indistinguishable from generic** (D_fold 0.708, var 0.0417 vs baseline 0.039–
0.049); contamination of the fiber word *grew* its list (max 23). Depth-1 fold
distance separates nothing (folded baseline ≈ 0.667 for structured and generic
alike — the level-down object at this p is itself gas-dominated). The fiber
word's excess over the empirical gas reach was < 2×. **Refined M3 (the correct
statement):** visibility is claimed only for lists exceeding the gas reach
`poly·max(1, A)` — i.e. exactly where the annealed bound fails and the
condensate is the only possible carrier. In the A > 1 regime lists are
gas-priced and harmless; no detector is needed and none works. Deployed
relevance: the AMBER band at real parameters is the `A ≲ 1` side — the regime
where iteration 3 found visibility clean and maximal.

**Y1 PARTIAL / Y5 recorded (finding for `condensate_rigidity.md`):** at
s=24/𝔽₅₇₇ (v₂(p−1)=6) the argmax fiber is 22 at z=(294,0) ≠ (0,0) > X₀=15:
11/22 quarter-pair unions ({a, ζ⁶a}, killing p₂ pairwise) + 11 mixed-sector —
matching the corpus's 122-anatomy sector split and its v₂ ≥ 5 gating. The
"Λ_max = X_(0,0)" conjecture needs the refinement: argmax = largest structured
sector, which at v₂-rich primes sits at quarter/mixed z ≠ 0 — still
condensate, but fold-TOWER-structured (quarter pairs fold to antipodal pairs
one level down), so the M2 statistic must be the recursive tower statistic,
not depth-1 alone.

**Program status after three iterations.** (i) fiber↔list machinery exact;
(ii) detector validated with zero overlap in the condensate regime; (iii) M3
correctly scoped: `L ≫ poly·max(1,A) ⟹ fold-tower-visible` — unfalsified in
its regime, refuted outside it (as the two-fluid law demands); (iv) two
protocol lessons: the statistic must be tower-recursive, and regime-awareness
(A ≲ 1) is part of the claim. Next: M1 write-up (assembly), and a
tower-depth-2 detector re-run at a v₂-rich condensate-dominated shape.

## B3 RESULT (2026-07-19, `experiments/b3_detector_threshold.py` + n=48 rerun): kill criterion TRIGGERED at toy scale

Thresholding verdict, honest: (i) structured (deg-≤m coset) words show
variance **exactly 0** — no false negatives at c = 0, at both n = 24 and
n = 48; (ii) but a nonzero fraction of *generic* words also sample zero
variance (small-domain discreteness: the twice-folded distance takes few
values, so constant path-profiles occur by chance — at n = 24 the statistic
saturates entirely; at n = 48 the generic median is positive, 0.0013, but
the minimum is still 0); (iii) contamination breaks exact-zero immediately
(c = 1 already gives max var 0.0017) and no threshold window opens against
the generic minimum. Also caught: near-codeword words are *legitimately*
zero-variance (their base polynomial is in the coset family) — they are
structured, not false positives. **Per the plan's kill criterion: the
binary variance test is not deployable on toy evidence.** The mechanism
(Lean'd depth collapse) is untouched; the deployment path is either (a) a
large-n concentration analysis (at deployed `n = 2^{21}` the probability of
a generic word showing a constant profile across paths is astronomically
small, but the toy cannot demonstrate it), or (b) the **enumerative
fallback**: the certified side-check against the explicitly enumerable
condensate list, which needs no threshold. B3 closed with this negative-
leaning record; deployment design defers to (b) unless (a) is done.

## RESULTS, iteration 4 (2026-07-19, `tower_detector.py`) — the depth-collapse theorem

Predictions Z1–Z4 in-file; run at n=24, m=8, k=6, p ∈ {577 (A=2.2), 1249
(A=0.47, v₂=5)}.

- **Z1 FAIL (honest):** at p=1249 the argmax fiber does NOT revert to (0,0):
  it is 22 at the *mixed-sector* z=(585,1) (X₀ stays 15; best quarter-z 20).
  The structured sectors (quarter/mixed) out-count the even sector at both
  primes. The "argmax = X₀" picture is even-sector-specific.
- **Z2/Z3 PASS, in exact form — and the mechanism is a THEOREM, not a
  statistic.** Every fiber word — even (z=0), quarter (p₂=0), mixed
  ((585,1)) — has depth-2 fold variance **exactly 0.0000** across independent
  challenge paths (γ₁,γ₂), at both primes; random and pencil words are
  strictly positive (0.007–0.022). Z4 PASS: means separate nothing
  (D₁ ∈ [0.67,0.74], D₂ ≈ 0.665 for all); the discriminator is the exact
  zero.

**Depth-collapse theorem [elementary; proof one paragraph].** Let
`f = −S_z + c` with `S_z = x^m − e₁x^{m−1} + e₂x^{m−2}` and `c ∈ RS_k`
(k = m−2) — i.e. any word in a degree-≤m polynomial coset, which by the
locator correspondence includes every extremal fiber word of every sector.
One fold sends the high part to `−y^{m/2} + (γ₁e₁−e₂)y^{m/2−1}`; a second
fold sends it to `−u^{m/4} + t·u^{m/4−1}` with `t = γ₂(γ₁e₁−e₂)`. Whenever
`m/4 − 1 < k₂` (the level-2 code degree — true at the FRI-consistent rate),
the `t`-term lies IN the level-2 code, so
`dist(fold²_{γ₁,γ₂}(f), RS^{(2)})` is **independent of (γ₁,γ₂)** —
depth-⌈log₂(w+1)⌉ fold variance is exactly zero for the entire deg-≤m coset
family, sector-blind. Generic words have positive variance. (General w:
collapse depth ⌈log₂(w+1)⌉.)

**Protocol consequence (M2, upgraded).** The verifier's queries already open
`f(x), f(−x)`; from opened antipodal pairs it can evaluate the fold at ANY
challenge of its own choosing at the queried positions — so the variance
statistic across a few self-chosen (γ₁,γ₂) paths is computable **locally and
for free**. The detector: flag committed words whose sampled twice-folded
agreement pattern is challenge-independent. By the theorem this catches every
deg-≤m-coset word (= the entire known extremal family, all sectors); by
iteration-3/4 measurement generic words are strictly variance-positive. The
refined visibility conjecture (M3) becomes: `Λ(f) ≫ poly·max(1,A)` forces `f`
(near) a deg-≤m polynomial coset, hence depth-collapse-visible.

## M1 skeleton (the gas-half theorem — assembly targets)

Statement to write out: *for committed `f` with persistent sector
`Z_c = {y : f_o(y)=0, f_e(y)=c(y)}` bounded by `θn/2` for every level-down
codeword `c`, the per-round bad-challenge fraction is
`≤ L_J·(n/2)/((t−θn/2)·q)`,* via: (a) the pointwise trichotomy (Lean:
`curve_dichotomy` / B1) — each position is sporadic (≤1 challenge) or
persistent; (b) `Σ_γ agr(fold_γ f, c) ≤ q|Z_c| + n/2` by summing; (c) the
level-down list `L_J` Johnson-bounded below Johnson radius (Lean). The
complementary wing: if `|Z(f_o)| > (1−θ)n/2` the word is near-even and the
round is a benign domain-halving (proximity transfers to `f_e` one level
down — needs a short transfer lemma [DERIV]). The residual is the moderate-
`|Z|` middle band = the known kernel (DIRECTION STEP 1/2), now sandwiched
between two proven wings AND covered by the depth-collapse detector above
when the word is coset-structured. All pieces named; write-up is assembly.
