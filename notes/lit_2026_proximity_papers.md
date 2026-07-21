# Four 2026 proximity-gap papers: relevance to the smooth-domain core

*2026-07-20. Reading `refs/2025-2054.pdf` (Goyal–Guruswami, Mar — the foundational one),
`refs/kambire_2604.09724.pdf` (Kambiré, Apr), `refs/2605.07595v2.pdf` (Yuan–Zhu, May/Jul),
`refs/2607.08516v1-1.pdf` (Goyal–Guruswami–Sun–Wootters, Jul).
**Bottom line: together they pin our problem exactly. GG25 (Mar) achieves the optimal
`δ→1−R` for SUBSPACE-DESIGN codes (folded RS, multiplicity) and RANDOM RS, via
line/curve-decodability — the very framework the corpus's MCA ladder uses. Kambiré (Apr)
proves the PLAIN deterministic smooth domain FAILS at `capacity−Θ(1/log n)`. So the
deployed `μ_s` code is in a genuine gap: neither subspace-design (GG25 wins) nor random
(Yuan–Zhu/GGSW win), and it genuinely fails near capacity — the list-track `R_3`/Layer-2
core is exactly the "how far does the plain subgroup go" question, bounded above by Kambiré
and below by the Johnson results. Kambiré also hands a rigorous tool for the char-`p` route
(Idea 4): the collision primes are `Res(Φ_s,Q)` divisors, `≤ log₄ s` per tuple-pair.**

## 0. Goyal–Guruswami (Mar) — "Optimal Proximity Gaps for Subspace-Design & (Random) RS" — the foundational positive, and it defines our framework

`[GG25]` (= objects.md's `GG25`). Proves the **optimal `δ→1−R`** proximity gap + mutual
correlated agreement for **subspace-design codes** (folded RS, univariate multiplicity —
larger alphabet `Σ=𝔽^s`) and for **random RS**, with field size **linear** in `n`, avoiding
heavy algebraic machinery. Core abstraction: **line-/curve-decodability** — `(δ,a,b)`
line-decodable = every line with `a` codewords `δ`-close to distinct points forces `b` of
them onto a corresponding line — which *implies* proximity gaps + MCA.

**This is our framework.** objects.md already anchors "line decodability (δ,α,β); relation
theorem" on `GG25 Def. 3.1 / 680 Def. 4.21`; the MCA ladder B1–B10 is exactly building
line-decodability for the smooth domain. GG25 confirms the corpus's MCA strategy is the
right one and is the state of the art it must meet.

**Why it does NOT already win the prize.** GG25's `δ→1−R` needs the **subspace-design
property** — "for every low-dim subspace `A⊆C`, the average `dim(A∩C_i)` drops to
`≈R·dim(A)`" — which folded RS / multiplicity codes have (via the `𝔽^s` alphabet) but the
**plain deterministic `μ_s` RS code does not**. Random RS gets it via LMS25 local
equivalence. **The deployed smooth domain has neither.** So GG25 brackets the prize from
*above* (the target `1−R`) while leaving the plain-`μ_s` case open — exactly where we work.

> **The subspace-design property is a genericity/equidistribution condition on subspace
> intersections. Whether `μ_s` has an *approximate* version — and whether that approximate
> version IS our Layer-2 / Vinogradov genericity — is the natural bridge question these
> papers raise.** (Speculative; not claimed. But it is the same "is the subgroup generic?"
> shape as our core.)

## 1. Kambiré — "Proximity Gaps Conjecture Fails Near Capacity over Prime Fields" — directly relevant

This is the KKH / Krachun–Kazanin construction (the corpus's `KKH26`), fleshed out. It
**proves** proximity gaps FAIL at `δ = capacity − Θ(1/log n)` over prime fields, on our
exact setting: `𝒟 = ⟨ω⟩`, `H = ⟨ξ⟩ = μ_s`, `s = 2^α`.

**The object is ours.** `H^{(+r)} = {Σ_{i=1}^r e_i : e_i ∈ H distinct}` — the `r`-term
distinct subset-sums of the subgroup, i.e. the Vinogradov/`R_k` object. The counterexample
line `f = X^{rm}`, `g = X^{(r−1)m}`, `λ = ξ_1+…+ξ_r ∈ H^{(+r)}`, is close to `C` for each
such `λ`, via the factorization `∏_{a∈H_1∪…∪H_r}(X−a) = X^{rm} − λX^{(r−1)m} + R(X)`.

**The actionable extract — the collision primes are `Res(Φ_s, Q)` divisors.** With
`P(x)=Φ_s(x)` and `Q(x)=x^{i_1}+…+x^{i_r} − (x^{j_1}+…+x^{j_r})`, two subset-sums collide
mod `p` iff `p | Res(P,Q)`, and

  `|Res(Φ_s, Q)| = |∏_{x:Φ_s(x)=0} Q(x)| ≤ (2r)^{s/2} ≤ s^s`,

so **each tuple-pair collides at `≤ log₄ s` primes** (in `[4^s,8^s]`). **This is a rigorous
form of Idea 4** (`targetE_facec…`, `layer2_monodromy_attempt.md`): the char-`p` "accidental
6-term vanishing" primes are exactly the prime divisors of a resultant, and their count per
tuple is `O(log s)`. For our `R_3` excess (`r=3`): the excess at prime `p` is
`#{6-tuples with p | Res(Φ_s, Q)}`, and Kambiré bounds the dual (primes per tuple). This is
the resultant/valuation handle the Stickelberger route (`targetE_stickelberger_route.md`)
was reaching for — and it is *elementary* (no monodromy), matching the corpus's own
`collision separation lemma` (objects.md §L1) philosophy.

**What it bounds for the prize.** It fails at `capacity − Θ(1/log n)`, so **the interior
prize can never reach closer than `Θ(1/log n)` to capacity** — exactly objects.md's
"KKH refutes at the boundary; interior unproven, not false." Confirms the target radius.

**Honest scope.** Kambiré is a *construction of failure* at large `r = ρs+2 = Θ(s)` and
`δ` near capacity. Our interior core wants *few* collisions at *fixed small `r`* (`R_3`);
the resultant machinery applies to any `r`, but the paper's counting is for large primes
`p ~ n^A`, not our `p ~ s²`. So it hands a tool (Idea 4, rigorous), not a closure.

## 2. Yuan–Zhu — "Syndrome-Space Approach … Random Linear & Random RS" — method, not transfer

Proves proximity gaps + correlated agreement for **random** linear codes and **random**
RS codes (random evaluation set) up to `ρ < 1−R−ε`, `q=Θ(n)` — *without list decoding*, via
a syndrome-space reformulation + witness-matrix rank-reduction: "a random parity-check
matrix is very unlikely to map many independent low-weight vectors to a prescribed
low-dimensional syndrome structure."

**Why it does NOT transfer to our core (and why that matters).** The engine is the
*randomness* of the parity-check matrix (a union bound over random low-weight witnesses).
Our smooth domain `μ_s` has a **structured** parity-check matrix — the paper itself flags
this: "For random RS codes, the parity-check matrix is structured, so this union bound is
not available." So the method sidesteps exactly the structure that is our whole difficulty.
**Strategic confirmation:** the deterministic subgroup structure is the crux; methods that
win by randomness cannot touch it. (For random RS they recover it via the LMS25
local-profile theorem — a route unavailable to a fixed `μ_s`.)

## 3. Goyal–Guruswami–Sun–Wootters — "Locality of Curve-Decoding & Improved Proximity Gaps" — curve track only

Improves proximity gaps for **random** ensembles (linear, RS, LDPC) to match subspace-design
codes, by casting **curve-decodability as a row-span-constrained LCL property**; Thm 1.2:
`(ℓ, 1−R−2η, ε)` gaps with `εq ≥ nℓ(1−R)/η + O(ℓ²/η³)` — fixing the bad `ℓ`-dependence of
GG25's `(ℓ/η²)^{O(ℓ)}`.

**Relevance.** Random ensembles again — no direct transfer to deterministic `μ_s`. But the
**row-span-constrained LCL / curve-decodability framework** is a candidate tool for the
corpus's *curve track* (objects.md fork #5: B1–B10 not yet lifted to curves;
`CurveDichotomy.lean`; the curve-cluster count open). If the MCA/`N_t` route is revisited
for curves, this LCL machinery + the LMS25 local-profile theorem (shared with Yuan–Zhu) is
the current state of the art to import. Not relevant to the list-track `R_3`/Layer-2 core.

## Net for the program

| paper | our object it touches | actionable? |
|---|---|---|
| **GG25 (Mar)** | line-/curve-decodability = the MCA-ladder framework; `δ→1−R` for subspace-design + random RS | **Framework** — confirms the MCA strategy; brackets the prize from above; plain `μ_s` lacks the subspace-design property |
| **Kambiré (Apr)** | `H^{(+r)}` subset-sums of `μ_s`; collision primes `= Res(Φ_s,Q)` divisors, `≤log₄ s`/tuple | **YES** — rigorous char-`p` tool for **Idea 4**; pins the prize boundary `capacity−Θ(1/log n)` |
| Yuan–Zhu (May) | random-RS proximity gaps, syndrome-space, no-list-decoding | No transfer (needs randomness `μ_s` lacks); confirms structure = crux |
| GGSW (Jul) | curve-decodability as row-span LCL; random ensembles | Curve-track tool only (fork #5); not the list core |

**The strategic map these four fix.** The proximity-gap landscape at `δ→1−R` is now:
`δ→1−R` **proved** for (i) subspace-design codes = folded RS / multiplicity (GG25, via the
`𝔽^s` alphabet's subspace-design property) and (ii) random RS / linear / LDPC (GG25,
Yuan–Zhu, GGSW, via randomness/LMS25). **`δ→capacity−Θ(1/log n)` DISPROVED** for the plain
deterministic smooth domain (Kambiré). **The deployed FRI/STARK `μ_s` code sits in neither
winning class** — it is deterministic *and* plain-alphabet — so its interior
(Johnson `< δ <` capacity `−Ω(1/log n)`) is genuinely open, and that interior is exactly the
subgroup-Vinogradov / `R_3` / Layer-2 core the corpus attacks. **This is strong external
confirmation that the list-track core is the right and irreducible object**, not an artifact
of our approach: two independent proof technologies (subspace-design, randomness) win when
their hypothesis holds, and the plain subgroup has neither, with a proved failure at the
boundary.

**The one thing to pursue:** Kambiré's `Res(Φ_s, Q)` bound is the rigorous, elementary
handle on the collision primes that Idea 4 wanted. It reframes "classify the char-`p`
accidents" as "count prime divisors of subset-sum resultants" — an elementary,
resultant/Newton-polygon problem, no monodromy. Whether the *dual* count (tuples colliding
at a **fixed** `p ~ s²`, = our excess) is `≤ Cs³` is the open question, but it is now posed
over a concrete, classical object with a proved per-tuple bound. This is the most promising
new lead since the density triangulation, and it is on the additive/elementary side, not the
capped Stepanov side or the `√p`-walled monodromy side.

**Attribution note (for objects.md, sync-gated — flagged not edited).**
`GG25` in objects.md = Goyal–Guruswami `2025-2054` (Mar; line-decodability, `δ→1−R` for
subspace-design + random RS — the MCA-ladder framework anchor). `KKH26` = Kambiré
`2604.09724` (Apr; boundary refutation over prime fields). Yuan–Zhu `2605.07595` (May;
syndrome-space) and GGSW `2607.08516` (Jul; curve-LCL) are new random-ensemble results;
register under the MCA/curve track, not the list core. See `notes/objects_md_flags.md`.

## IACR sweep (2026-07-20): the plain-domain cluster, and two confirmed open gaps

A targeted ePrint/arXiv sweep (verified against live titles) maps the current field. The
**plain deterministic subgroup-domain cluster** (our exact object):

| ref | what | bearing |
|---|---|---|
| **2026/782** Krachun–Kazanin–Haböck | **the authoritative disproof** of BCIKS20 near-capacity for RS over prime-field subgroups; explicit line, `2^{Ω(1/η)}` close points, `η=Θ(1/log n)`; new additive-comb lemma on **sums of roots of unity** | = our `KKH26`; Kambiré `2604.09724` is its fleshed-out companion (ONE cluster, not two) |
| **2025/2055** Ben-Sasson–Carmon–Haböck–Kopparty–Saraf | **updated BCIKS authority**: `O(1)` exceptions at unique-decoding, `O(n)` at Johnson (down from `O(n²)`); NEW negative: beyond Johnson **`Ω(n^{1.99})` exceptions** required for some RS, general `n^τ` tradeoff | the interior exception-count frontier; supersedes original BCIKS20 |
| **2025/1712** Okamoto | syndrome-space **trichotomy** in rank margin `Δ=t−d`: `Δ=0` no content, `Δ=1` knife-edge (rigidity fails, **needs extra structure**), `Δ≥2` unconditional rigidity under `(r+1)k<m+1` | positive-side; `Δ=1` knife-edge may = our critical density |
| 2025/2046 Crites–Stewart | disproves CA/MCA/list-decodability up-to-capacity; CA-small-error ⟹ list decoding | negative, capacity-form |

**Most actionable NEW find — a different lever on our exact object:**

> **2026/861** Chai–Fan, *"Action–Orbit FRI Soundness Above the Johnson Radius: a Rigorous
> `O(1)/|F|` Bound on Plain RS."* Claims an above-Johnson soundness bound for **plain RS**
> via "action–orbit symmetry on cyclic FRI domains," explicitly **avoiding CA / character
> sums / list-decoding**, and connecting to **norm non-vanishing in cyclotomic class-field
> extensions** — i.e. `ℤ[ζ_s]`-norm conditions, *exactly our excess object*
> (`Res(Φ_s,Q)` / the `(δ_1,δ_2)` ideal). A genuinely different technique from the additive
> combinatorics of 2026/782, from the same group as the (corpus-audited) `2026/858`
> threshold-halving. **To be deep-read.**

**Two confirmed open gaps (the sweep found NOTHING — validating our core's novelty):**

1. **FRI fold `x↦x²` ↔ subspace-design property: no paper bridges them.** Folded-RS folding
   (`m`-ary symbol bundling) is a *different operation* from FRI's binary domain-halving fold,
   and nothing connects them. **My speculation last turn (`targetE_resultant_and_fold.md` §3)
   is genuinely novel — a literature gap, not just a corpus gap.**
2. **Subgroup additive-energy / Vinogradov at `|H|≈√p`: nothing on point.** The nearest is the
   ad-hoc roots-of-unity lemma inside 2026/782 itself. **Our Layer-2 / `R_3` core is genuinely
   absent from the literature** — confirming (with lit_sweep19, and now an independent sweep)
   that it is a real open problem at the frontier, not something already solved we missed.

**Not actionable (recorded so not re-chased):** 2605.07595 (Yuan–Zhu, random — needs the
randomness `μ_s` lacks); 2601.10047 (Jeronimo–Liu–Rajpal, **withdrawn**, subsumed by GG25);
2607.08516 (GGSW, curve-track); 2502.14358 / 2604.13431 (exposition / keyword-only).

## Deep-read verdict: 2026/861 and 2025/2055 (2026-07-20)

**2026/861 (Chai–Fan, "Action–Orbit … / Beyond Correlated Agreement") — NOT our object; real but narrow.**
- Thm 5.4: for **3-position-sparse** `f`, above Johnson, rate 1/4, `K(f)=|V_δ(f)|/q ≤ 10`
  unconditional to `(2^19,2^17)`. Its **action-orbit symmetry (Thm 2.1) IS our Idea-3
  orbit-quantization** (`dist(h_α)=dist(h_{αμ^{b−a}})`, bad-`α` set = union of `⟨ω^{b−a}⟩`-orbits)
  — independently found, used as a *reduction* tool (orbits not elements), elementary.
- **Its "norm non-vanishing" is NOT our object.** Conjecture 4.12 / Q1 is a **single fixed
  discriminant** `D=83,860,066,393,667` Diophantine non-vanishing tied to a Gröbner elimination
  for the specific `(3k/2,2k)` two-monomial pencil — *not* `Norm_{ℚ(ζ_s)/ℚ}` of subset-sum
  differences, not `s`-indexed, not `Res(Φ_s,Q)`, not Lam–Leung. Settled only `d∈{4,8}`.
- **Three-layer conditionality (authors' own table):** only the sparse/rate-1/4 slice is
  unconditional; general-`f` is conjecture-gated (Q2), defended by ~615M trials, not proved.
  A *radius* result (not a query-cost trade like 858), but gated to a narrow adversary class —
  not a general list-size/energy bound. **Verdict: neither threat nor advance to our program.**

**2025/2055 (updated BCIKS) — its negative does NOT constrain us; and it conjectures our object.**
- Positive tops out at Johnson (zero-loss, `O(n/η^5)` exceptions, arbitrary domain). Negative
  Thm 1.6 (`Ω(n^{1.99})` exceptions) is on **random `𝔽₂`-linear subspaces, char 2** — NOT our
  deterministic 2-power multiplicative subgroup — so it is **compatible, not an obstruction**.
- **SCOPING CORRECTION (2026-07-21, `audit_TR25-169.md`).** The sentence above is right about
  Thm 1.6 but was applied too broadly. **Thm 7.1 / 1.13 *does* reach our domain**: taking
  `H = μ_{2^v}`, `G ≤ H` of 2-power order, `E = G` gives `D = μ_{2^v}` exactly. It was never
  separately analysed here. It remains **not a threat**, for a different reason than stated: it
  is *conditional on Conjecture 1.12*, and its proximity loss works out to `≈ 1/b` with
  `b ≲ 10 log q`, i.e. `Θ(1/log n)` — landing in the **KKH strip we already record as FALSE**,
  and it cannot be pushed into the interior. Conclusion unchanged; the reason needed correcting.
- **This report is ECCC TR25-169** (7 Nov 2025) — the same paper. The differing report and
  ePrint numbers caused a duplicate-find alarm during the reference audit; recorded here so it
  is not re-triggered.
- **Key cross-reference: BCIKS Conjecture 1.12** — sumset sizes `|G^{(+ℓ)}|` of a multiplicative
  subgroup `G` — is explicitly *our object's cousin* (the subset-sum/Vinogradov object), and the
  field's **authority team states it as an open conjecture**, using it only for a *conditional,
  near-`δ`* negative. **Both papers explicitly note the absence of any unconditional counterexample
  on the multiplicative-subgroup domain** (861 Remark C.22: "lacks an analogous explicit dense
  construction"). So `R_3 ≤ Cs³` in the Johnson-to-capacity interior for `μ_s` is **not
  contradicted by any known result** — the interior is genuinely open, not disproved.

**Net:** the two most-actionable finds do not resolve or threaten the `R_3−D_3` core. The
authoritative confirmation that (i) our orbit-quantization is exactly what a deployed-scale
soundness paper independently uses, and (ii) BCIKS themselves conjecture our subset-sum object
and find no counterexample on our domain, *raises* confidence that the interior target is true
and that the list-track core is the right, field-recognized open object.
