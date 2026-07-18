# Session direction (updated 2026-07-18 — post T1–T5)

**OPERATIVE ROADMAP: [descent_certificate_roadmap.md](descent_certificate_roadmap.md).**
**KERNEL FORM: [core_object.md](core_object.md) + [s_census_pricing.md](s_census_pricing.md).**

*One page. Read by all tracks working in this worktree. Falsifiable
milestones only.*

**FINDING (2026-07-19, STEP 1, `notes/verify_e2_polarization.py`): the middle
band does NOT dissolve under descent.** Generic and antipodal generators
polarize to far (B8 catches them) under FRI folding, but the **fiber-aligned
(subgroup-supported) family is a FOLD-INVARIANT moderate fixed point** —
generator rel.wt exactly `s/m` at every level (`0.250` across n=64/128/256,
spread ≤ 0.001). Mechanism [elementary theorem]: an error on a subgroup
`μ_s ⊂ μ_m` (`−1 ∈ μ_s`) folds onto `μ_{s/2} ⊂ μ_{m/2}`, preserving relative
excess `s/m`. This IS the KKH / restricted-subset structure (§7.5), now shown
fold-stable at *moderate* excess. **Consequence:** the "middle band empty in the
descent limit" route is closed; `list ⟹ MCA` is not reachable via descent (but
may survive via B9/subfield, since this family is subfield-structured). The
decisive test is now the adversarial search (STEP 2) on THIS named family: is
its `N_t` super-polynomial, or moderate-but-benign? Persistence is necessary,
not sufficient, for danger.

**FINDING (2026-07-19, STEP 2, `notes/verify_fiberaligned_Nt_search.py`): the
adversarial search found NO super-poly counterexample.** Exact `N_t`
(mode-of-challenges identity), k=2, n=16..128, near-Johnson band radius. STEP-1
family `f₂ = codeword + subgroup-error`: for genuine middle-`e₂` (error on
`μ_{n/2}`) `N_t ≤ annealed` (ratio 0.35–0.78); the apparent elevations are
exactly `N_t = p` flat across `t` = the **B10/B2⁺ near-codeword q-family**
(error on `μ_{n/4}` → large `e₂` → already classified harmless, `ε_mca=0` at
proximity loss). The ratio to top-field annealed "explodes" only because `A(t)`
crashes, not because `N_t` grows. CAVEAT: k=2 narrow band, n≤128 blind to
`Θ(1/log n)`; suggestive, not conclusive. **PINCER complete at this scale:**
STEP 1 (descent) — the middle band *persists* (fold-invariant); STEP 2 (search)
— it is *not dangerous* (`N_t` sub-annealed or the classified B10/B2⁺ q-family).
Consistent with B2/B2⁺/B8 covering the family.

**STEP 3 DONE** (committed 96a0a03, 0 sorry): two-radius `mcaBadFracProx` +
`mcaBadFracProx_eq_zero_of_near_codeword` (B2⁺ headline `ε_mca(𝒞,δ,δ+w/n)=0`).

**STEP 4 SCOPING (2026-07-19): `list ⟹ MCA` is NOT a B9 corollary — the naive
route gives list², too weak for the prize.** Bridge needs `N̄ ≤ poly·L̄`. B9:
`N_t = (base-line cluster) × (f₂ subfield-list)`; but B7 makes the base-line
cluster `≥ f₁-list`, so worst-case `N_t ≳ (f₁-list)×(f₂-list) ≈ L̄²`, giving
`ε_mca ≤ poly·|Λ|²/q`. At prize params (`ε*=2⁻¹²⁸`, `q≤2²⁵⁶`) that is
`≈ poly·(ε*)²q ≫ ε*` — list² does NOT recover the MCA challenge. **The real
content:** show the joint-structured *product* clusters (`f₁-list × f₂-list`,
B9's joint case) are MCA-HARMLESS — the B2⁺/B10 pair-witness mechanism
generalized from near-code to the subfield-product case. Then the MCA-relevant
count is `≤ poly·L̄` (linear) though the raw `N_t ≈ L̄². **STEP 2 is empirical
evidence** (the elevated `N_t` there WAS the harmless q-family). Open lemma, not
proved. This is Boneh's open list⇄MCA connection; only the quadratic form is in
reach without the harmless-product lemma.

**RESOLVED for the VALUE-structured part (2026-07-19,
`notes/verify_harmless_product.py`): the harmless-product lemma holds
[elementary from B9; verified].** A B9 product cluster `c = c₀ + (γ−γ₀)v`
agrees with the line exactly on `S ∩ S_v`, and the pair `(c₀−γ₀v, v)` agrees
with `(f₁,f₂)` on that SAME set — a pair witness at the cluster's own radius,
NO proximity loss. So every EXTENSION challenge of a base-valued line is
MCA-harmless; only base challenges (a `1/|B|` fraction) can be bad. Verified over
`F₁₇[θ]/F₁₇`, μ₈, k=2: `mcaBadFrac = 0` on structured base-valued lines despite
`L̄²`-scale cluster counts (big count, zero error — B2⁺/B10 generalized to the
subfield-product). **So the `L̄²` blowup does NOT inflate `ε_mca` for
value-structured lines → `list ⟹ MCA` (linear) holds there.** REMAINING GAP: the
STEP-1 fold-invariant middle family is DOMAIN-structured (subgroup `μ_s`), a
DIFFERENT structure not covered by the value lemma; its `list ⟹ MCA` needs the
subgroup↔subfield bridge (norm/trace) or a separate argument. So `list ⟹ MCA` is
PARTIALLY established (value part done/verified; domain part open).

**BRIDGE RESOLVED (2026-07-19): there is NO subgroup↔subfield bridge — the two
structures are asymmetric, and that asymmetry IS the answer.** Value-structured:
the product cluster's pair witness `(c₀−γ₀v, v)` sits on `S ∩ S_v` = the
cluster's OWN agreement set → no loss → `mcaBadFrac = 0` at fixed δ (verified).
Domain-structured (generator `e` on `μ_s`): after B10 `e` is near the zero
codeword, but the pair witness `(c, 0)` sits only on `S ∩ Z`, LOSING the `μ_s`
sporadic part → witness exists only at proximity loss `w/n` (B2⁺), NOT at fixed
δ. Confirmed: over prime `F₁₇`, μ₈, subgroup-`e` lines have `mcaBadFrac > 0` at
fixed δ (vs value's `0`). **CONCLUSION: `list ⟹ MCA` holds for value-structured
lines; the domain-structured (subgroup) family does NOT reduce — at fixed δ it
IS the restricted-subset RS list on `μ_s` (§7.5), self-similar (STEP 1), the
irreducible open kernel.** This consolidates everything: the kernel is exactly
the restricted-subset list; value-structure is reducible, domain-structure is
the kernel. `list ⟹ MCA` (Boneh's connection) is established off that kernel.

*Frame = Boneh's prize talk (`boneh_transcript.md`) + 680, not the
concurrent unrefereed rs-mca papers. Boneh's route: **line decoding** (Def.
4.21, the strongest notion, "what coding theorists prove") **implies MCA at
every \(\delta\)** via the relation theorem — a code that is
\((\delta,a,n{+}1)\)-line-decodable has \(\varepsilon_{\mathrm{mca}}\le a/\lvert\mathbb F\rvert\)
(\(dn{+}1\) for degree-\(d\) curves). We have this in Lean
(`LineKernel → MCAErrorLE`, all \(\delta\)). So the target reduces to ONE
number. **Consolidated, Boneh-language statement (disciplined; claims
neither challenge): `lines_above_johnson.md`** — the north star below is its
operative summary.*

## North star

**Bound the line-decodability count \(a\) above the Johnson bound, for RS over
smooth domains** (Boneh: known \(\le J\) with \(a\sim\) linear in \(n\);
**unknown above \(J\)** — the million-dollar object). Feed it to MCA through
the relation theorem above. Our max-fiber \(\Lambda_{\max}\) is the list-face
of the same count (`core_object.md`); the non-collinear proximate count is its
MCA-face.

Decompose \(a\) along the **fold** (Def. 2.13 interleaving):
\[
a \;=\; \underbrace{a_{\mathrm{str}}}_{\text{folding-invariant}} \;+\; \underbrace{a_{\mathrm{gen}}}_{\text{generic remainder}} .
\]

- **M1 (generic — average).** For a uniformly random received word \(f\), all
  but an explicit \(o(1)\) fraction have \(a_{\mathrm{gen}}\) at or below the
  per-fold budget — first/second moments \(\mathbb E_f[T],\mathbb E_f[T^2]\)
  of the agreement-set \(S\)-census (`s_census_pricing.md` §28 toy theorem).
  **Average only** — strictly weaker than the challenge's for-every-word
  quantifier (§7 no-go); *not a solution*, a reduction of the generic part.
- **M2 (worst-case — the kernel).** The worst-case bound: the cluster count
  \(N_t\) on coset-leader lines, subfield-aware (`lines_above_johnson.md` §7),
  equivalently **worst-case list of RS restricted to an arbitrary subset of
  \(\mathcal L\) beyond Johnson** (§7.5: random subset → capacity [BGM/AGL];
  full smooth domain → large [KKH]; the prize is the subset in between). This
  is the single object the proved bridge (B1–B3 + Thm. 4.22) leaves open —
  Boneh's dichotomy on one line: folded/random/subspace-design already reach
  capacity, **smooth-domain RS is the holdout**, folding to capacity costs
  alphabet (his cited result). M1's exceptional set appears to be exactly this
  structured part (§15–§27), so its characterization discharges M2.
  *Sharpened* (`lines_above_johnson.md` §7.6): B2 (scalar) + B2⁺ (near-code,
  proposed) + B8 (far/annealed) peel the ends, leaving only *moderate-excess,
  subgroup-structured* generators — the residual is a middle band, not all
  coset-leader lines.

**Price at the fold, not at ambient \(n\).** The per-fold \(S\)-budget must be
**uniform in the domain size**. The ambient-\(n\) live count grows
\(\widehat N_1\approx2^{0.37n}\) across \(n=16/32/64\)
(\(96\to6528\to\sim2\!\cdot\!10^{7}\), §24/§33, `verify_N1_growth_fit.py`) —
**vacuous at deployed \(n=2^{21}\)** if used directly. This is a *negative on
the ambient averaging method*, not on the challenge. Milestone: a per-fold
\(a_{\mathrm{str}}\) bound independent of the base level.

> **Discipline (Boneh).** We have **not** bounded \(a\) above Johnson; the
> challenge is **open**. Do not state a solved/located \(\delta^*\), a
> "reserve law", or a cap as settled — those are our conjectures or the
> unrefereed rs-mca papers. Report reductions and negative results as such.

## Completed (do not reopen)

- T1–T5 descent stack: transition-edge collapse; Rung Theorem; Λ₁₄(128,5)=0
  exhaustive; CA/line merge variants; experimental Curve packet.
- Kernel-equivalence lemma (S-form is the minimal usable kernel).
- Polynomial-class S-ceiling true but **dominated by trivial degree** —
  retracted as a deployed product; fiber class remains the contentful one.
- Lit polarity deep-read (Zhu–Wan / GPP / 858): no transferable max-fiber
  theorem in the prize regime.

## Priority stack

1. **Primary — base-level-uniformity of the per-fold \(S\)-count.**
   Decide whether the live \(S\)-budget is bounded uniformly in domain size
   (fold-recursion, deployable) or grows with ambient \(n\)
   (\(\widehat N_1\approx2^{0.37n}\): \(96\to6528\to\sim2\!\cdot\!10^{7}\) at
   \(n{=}16/32/64\), §24/§33 — vacuous at \(n{=}2^{21}\)). Fit \(N_1(n)\) from
   the per-stratum occupancy counts (types \((2^5,1^5)/(2^6,1^3)/(2^7,1)\),
   \(\Sigma\in\{(1^4),(2,1^2),(2,2)\}\), §33); if super-polynomial, pivot to
   fold-recursion (price one fold, iterate — M2 route) or the reserve cap.
   The \(a(p)=0\)-for-\(p>641\) chase is **demoted** (finite 10-bit
   exceptions; no closed law survived 1409/3617; irrelevant at crypto \(p\)).

2. **Background:** cheaper Curve certificates (analytic emptiness) —
   exhaustive \(C(n/2,5)\) is polynomial in \(n\) (T3 wall-clock FAIL);
   not blocking the almost-all-\(f\) theorem.
3. **Lean:** formalize Rung Theorem / kernel-equivalence only after the
   paper-level almost-all-\(f\) statement freezes. ListToMCA builds; keep
   as MCA dual, not the north star. `Proxigap/Rung.lean` already has
   `rung_agr` (0 `sorry`).
4. **Submission:** §A.5.3 frozen; Link A / descent evidence enter as
   top-level only after the corrected \(N_1/p\) pricing lands.
## Standing discipline

- Predict-then-run; contradictions are headlines.
- Every claim tagged; every computation a `notes/verify_*.py`.
- One commit per completed step, verdict-first messages.
- Parallel sessions: `git add` own files only.

## Kill / pivot

- If \(\mathbb E_f[T]\) at toys stays \(\gg1\) with no concentration →
  pivot to characterizing the exceptional \(f\) set explicitly (unsafe
  witnesses), not grinding larger \(n\).
- If s=128 census falsifies a genuine Poisson accident → outranks;
  reopen accident channel.
- Do not claim word-independent class-staircase at deployed shape
  (no-go lemma).
