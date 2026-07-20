# Handoff: Target E (`w=2` list bound) and Layer 2 — 2026-07-20 session

*Consolidation of a long session on the `w=2` slice of the ePrint 2026/680 list
challenge. Two threads: the direct additive route (`R_3 = J_{3,2}(μ_s)`, "Target E")
and the monodromy Layer 2. **Headline: a rigorous bound past the wall
(`R_3 ≤ s^{11/3}`, beating the published `s^{4−1/9}`), the whole `w=2` prize localized
to one clean statement (`max N = O(1)` on a fixed non-adapted conic `⟺` big monodromy),
and Layer 2 cleaned up (single coset-mixing statement, no tier-2 wall).** Companion:
`cover_note.md`, `layer2_what_we_know.md`, `targetE_max_reachable.md`.*

*Superseded note (added retroactively): the `R_3 ≤ C·s^{11/3}` bound below is a valid,
independently-derived bound, but is no longer the best known — the parallel-track
`R_3 = 6s³ + O(s^{18/5})` (18/5 = 3.6 < 11/3 ≈ 3.667) in `notes/s185_theorem_closures.md`
is strictly sharper and is treated as the current record elsewhere in the corpus
(`notes/RESULTS.md` Track D §D3, Inconsistencies §Z6).*

## Five-line summary

1. **`R_3 ≤ C s^{11/3}`** (rigorous, via the collision-conic reduction + Corvaja–Zannier)
   — first sub-`s^4` bound *at* the prize `s≈√p`, better than Mansfield–Mudgal's
   published `s^{4−1/9}` and valid where MM fails.
2. **The sharp `R_3 ≍ s^3` (`⟺ max N = O(1)`) is TRUE** (measured to `s=512`) but
   **open as a proof** — every method ceils at `s^{11/3}`.
3. **The FFT/`2`-power domain (`s=2^v`) is exactly what makes `O(1)` possible**: the one
   obstruction (cube-triples) is `char-0` and present iff `3∣s`.
4. **`O(1)` (additive) `⟺` big geometric monodromy (AG)** — the "structured = random"
   thesis; both are the *same* open statement, obstructed by the subgroup at the critical
   density `s≈√p`.
5. **Layer 2 is one statement** (coset mixing), six equivalent faces, **no tier-2 wall**
   (that was a conditioned-route artifact; `NP` has no tier-2).

## The Target-E arc (the direct route), as a proved chain

`R_3 = #\{(a,b)∈μ_s^6 : Σa_i=Σb_i,\ Σa_i^2=Σb_i^2\}`, `D_3 = 6s^3+O(s^2)`, prize `s≈√p`.

| step | statement | status |
|---|---|---|
| Sidon | `R_2 = 2s^2−s` exact; moment lift `S=\{(r,r^2)\}` is a perfect Sidon set | **[THM]** (Lean'd) |
| cubic-pencil reduction | `excess = \sum_{u,v}N_{\rm trip}^2 − \dots`; a size-3 multiset with `(e_1,e_2)=(u,v)` is a fully-split fibre of `g_{u,v}(r)=r^3−ur^2+vr` | **[THM]**, verified 7/7 |
| unconditional | `R_3 ≤ 2s^4` (fix 4 coords, other 2 determined) | **[THM]** (Lean'd by parallel, `91797de`) |
| moment ladder | `R_3 ≤ \sqrt{R_2R_4}`; `R_4≪s^4 ⟹` Target E — but ladder is closed (`R_4` Young `=2s^6` feeds back) | **[THM]** |
| ℓ∞ form | `R_3 ≤ 6(\max_{u,v}N)s^3`; `\max N=O(1) ⟹` Target E (`≍`) | **[THM]** |
| collision conic | `\max N ≤ #(μ_s^2∩C_{u,v})`, `C_{u,v}: r^2+rr'+r'^2−u(r+r')+v=0`, never toric | **[THM]** |
| Weil = wall | `#(μ_s^2∩C)=s^2/p+O(\sqrt p) ⟹ R_3≤2s^4` (Thm 3 from the conic) | **[THM]** |
| **Corvaja–Zannier** | `#(μ_s^2∩C)≤Cs^{2/3} ⟹ R_3 ≤ Cs^{11/3}` | **[THM]** — the advance |
| Stepanov ceiling | the auxiliary-polynomial method locks at `s^{2/3}` (coefficient- & density-blind) | **[THM]** |
| own-objects 2nd moment | `\sum_{u,v}N^2 = s^4 + R_2 p − E_2^+(μ_s)` exact — but trivial-term-dominated, no gain | **[THM]** |
| **sharp `max N=O(1)`** | measured to `s=512`; `R_3≤Cs^3` | **[OPEN]** — needs a density-aware method |

Obstruction lemmas (all [THM]): Weil `=(V)` (`16s^5`); no subgroup descent (excess is
full-stratum); no archimedean height gap (`N(x)≤6^{s/2}≫s^2`).

## `O(1)`: when, what it means, the insight

- **When (truth):** `3∤s` and `s≲√p` — exactly the prize `s=2^v, s≈√p`; the leading
  obstruction (`\max N=2s`, cube-triples) is present **iff `3∣s`** and is `char-0`
  (route1a), so **the FFT domain `s=2^v` removes it**. The prize sits at the *critical
  density* `s≈√p` where `D_k`/`N_k` cross (`k=4` balance).
- **Meaning:** `\max N=O(1) ⟺` cubic pencil generically injective `⟺ R_3=D_3+O(s^2)`
  `⟺ (V)` tight `⟺` the moment-curve subgroup is *additively random at 3rd order*
  `⟺` the `w=2` smooth-domain list bound. The atomic form of the whole `w=2` prize.
- **Insight:** `μ_s` — maximally rigid *multiplicatively* — is *additively generic* on
  the moment curve; the "structured = random" thesis, and the additive face of big
  monodromy. Proof from **either** face closes it.

## Layer 2 (the monodromy face), consolidated

**One statement:** `|\sum_{\rm non\text{-}paired}F_κ(J;J')| ≤ C^κ\mathrm{poly}\,d^{2κ−3/2}p^{κ−1/2}`
— square-root cancellation across the `~d^{2κ−1}` coset, uniform in `κ`; at `κ=3`,
`|NP|≤d^{4−δ}p^{7/2}` (one factor of `d` past triangle). **Six faces:** coset/twist sum;
coset-sum vector `W(t)` joint equidistribution (twist↔coset Fourier dual); Tannakian/Mellin
(`\mathcal G_J=⊗\mathcal F_{j_i}`, orthogonality of distinct `\mathcal G_J`); FKM
sums-of-products; cohomological (`#V_κ`, no accidental component); `NP`-exponent
(`5→4→5/2`). **Proved:** Layer 1 (per-class, unconditional — A0(1)–(5)+FKM+GKR); `NP=`
seed Vinogradov [THM]; one class at `d=4`; one rank-2 class at `p≡5(8)`; sharp for
`d≤p^{1/4}`. **Open:** uniformity in `d` at prize — the coset mixing.

**No tier-2 wall (this session):** the tier-2 `H^2_c≠0` was a **conditioned-`W(η,·)`-route
artifact**; the twist route that defines `NP` has `⟨T_j,T_{j'}⟩=p^{3/2}` *uniformly* (no
tier-2), and the conditioned route's tier-2 *cancels in aggregate* (`\sum_λ G∼n`). Both
faces reduce to the same single mixing statement; `conditioned_Rk §9.5`'s per-field FKM
pessimism does not apply to the twist route.

## The unification (both faces are one open statement)

`O(1)` (additive) `⟺` big monodromy / Layer-2 coset mixing (AG). Both stall on the
subgroup at critical density: additive via the *density* (Stepanov `s^{2/3}` ceiling),
AG via the *coset mixing*. The monodromy side proves the *sharp* bound but only for
`s≥p^{3/4}` (large subgroup, opposite the prize); the additive side gets `s^{11/3}` in the
right regime. Neither reaches `O(1)`; the missing content is the same, from both sides.

## Honest ledger

**Genuine advances (this session):** `R_3≤s^{11/3}` (CZ import, past the wall, corpus
didn't have it); the cubic-pencil reduction and the full proved chain above; the exact
`\sum N^2` identity; the `O(1)`/FFT-domain insight; the tier-2 cleanup (no wall).

**Corrections logged honestly:** (1) A0(5) distinctness and (2) A2 finite-branch — my
"proofs" duplicated Katz–Tiep work committed hours earlier that I hadn't read (elementary
& caveat-free, but not new gap-closers); (3) "three routes hit the wall" → two (Weil=Young
are one inequality); (4) Layer-2 synthesis's "AG face = tier-2" conflated the conditioned
route; (5) the `\sum N^2` guess `R_2(p−1)` → corrected to involve `E_2^+`.

**Refuted hypotheses (recorded so they aren't re-tried):** Target-E' subgroup-lattice
stratification (excess is full-stratum); odd-factor mechanism for the worst case (prime
`s` is cleanest); `max M=O(1)` provable by Stepanov (ceils at `s^{2/3}`); second-order
dispersion beating `s^{11/3}` (trivial-term-dominated).

## Next actions (ranked)

1. **The endpoint for an expert:** `conic_subgroup_problem.md` — "a fixed non-adapted
   conic has `O(1)` `μ_s`-points at density `s^2/p`", a Stepanov/subspace-theorem question
   *past* what the method (proven ceiling `s^{2/3}`) gives. This is the single cleanest
   thing to circulate; a density-aware proof closes `w=2`.
2. **Adapt the two-variable Stepanov** (`refs/019-0112.pdf §3`) to the collision conic's
   density regime — the one concrete in-house route to `O(1)`; needs a *density-aware*
   auxiliary polynomial (the standard one is density-blind).
3. **Bank in Lean:** the cubic-pencil reduction and the `\sum N^2` identity (elementary,
   like the already-Lean'd `R_3≤2s^4`).
4. **Pin the dense-line↔2D normalization** so the additive `s^{11/3}` can be stated exactly
   in Layer-2's `d`-exponent (quantifies how far the additive side has pushed the coset
   cancellation).

## Reading order (this session's notes)

`targetE_corvaja_zannier.md` (the `s^{11/3}` theorem) → `targetE_max_reachable.md` (the
ceiling, all methods) → `targetE_O1_meaning.md` (when/what/insight) →
`conic_subgroup_problem.md` (the outreach endpoint). For monodromy: `layer2_what_we_know.md`
→ `tier2_trace_through_NP.md`. Supporting: `targetE_proofs.md`, `targetE_linfty_maxfiber.md`,
`targetE_conic_stepanov.md`, `targetE_stepanov_ceiling.md`, `targetE_own_objects.md`,
`tier2_H2c_aggregate.md`. Experiments: `experiments/targetE_*.py`, `a0_*`, `a2_finite_branch.py`.
All quantitative claims reproduce.
