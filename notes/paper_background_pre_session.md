# Background and prior work: the smooth-domain Proximity Prize corpus (state at the Layer-2 frontier)

*Publication-grade background document. Compiled 2026-07-21 from the corpus as it
stood at the start of the 2026-07-20 Layer-2 specialist session — i.e. this is the
FOUNDATION the frontier session builds on, not the frontier session's own output.
Endpoint = `notes/handoff_2026-07-20_layer2_frontier.md`. Spine = `notes/RESULTS.md`.
Object identities = `objects.md` (glossary), `notes/core_object.md` (canonical
statement). Tag conventions and the ~50% retraction culture are carried through
faithfully; see §5 (retraction ledger) and §6 (attribution).*

> **Provenance note.** The 2026-07-20/21 "frontier session" (files
> `layer2_agent_report_2026-07-20.md`, `layer2_brainstorm*`, `layer2_discussion_log*`,
> `censusA_*`, `uline_*`, `osv_*`, `annulus_*`, `signed_*`, `connected_*`,
> `tower_kappa_audit`, `levelset_*`, `curvecount_*`, `avg_over_p_*`, `thmL_*`,
> `kappa6_*`, `w_induction_*`, `prize_face_torsion_attempt`, `katz_contact_letter`,
> `lit_sweep20-24`, `CharZeroVacuity.lean`) is covered by a separate section of the
> paper. It is referenced here in one line only where the chain hands off to it.

---

## Table of contents

1. §0  Status-tag legend and reading conventions
2. §1  The prize problem statements (LIST challenge and MCA challenge) and scope
3. §2  Object dictionary (canonical names, both notations, field, defining note)
4. §3  The proof chain as a dependency DAG (prose + table)
5. §3.1 Locator correspondence [Lean] — list = max-fiber, with equality
6. §3.2 Fold / two-fluid structure and the fold axis x↦x²
7. §3.3 Diagonal exactness R_2, R_k [Lean]
8. §3.4 Char-0 antipodal baseline: condensate, D_3, E_ℂ [Lean]
9. §3.5 Fixed-w tilted-Halász closure [proved; decoupling Lean]
10. §3.6 Layer 1 per-class monodromy [THM: Katz–Tiep + FKM + GKR + distinctness]
11. §3.7 The assembly identity, the selection rule, and the open core
12. §3.8 The equivalent faces of the open core (additive / spectral / monodromy / descent)
13. §3.9 Routes tried and where each stops (do-not-rerun table)
14. §4  The MCA / B-ladder track (B1–B22, what is Lean'd)
15. §5  The measurement corpus (quantities, primes, key constants)
16. §6  The retraction / correction ledger (the honesty section)
17. §7  Attribution: corpus-own [THM] vs imported [CITED], with full citations
18. §8  The Lean artifact catalog (file, theorem name, axioms, root-wiring)
19. §9  What could not be verified / internal inconsistencies (Z1–Z15)
20. §10 One-paragraph statement of the single open core

---

## §0. Status-tag legend and reading conventions

The corpus uses two overlapping tag systems, reproduced verbatim so downstream
citations are not silently upgraded.

`RESULTS.md` ledger tags:

| Tag | Meaning |
|---|---|
| `[THEOREM]` | Lean-checked, or rigorously proved on paper with no known gap |
| `[PROVED]` | Paper-rigorous but not yet formalized in Lean |
| `[MEASURED]` | Numerically/computationally observed; not proved |
| `[DERIV]` | Heuristic derivation, reduction, or argued-but-not-rigorous step |
| `[CITED]` | Imported from published literature |
| `[OPEN]` | Unresolved |
| `[REFUTED]` | Claimed then retracted/disproved — kept so it is not re-tried |

`CORPUS.md` per-note tags: `[FACT-C]` (exact in-repo computation), `[FACT-L]`
(literature fact), `[DERIV]`, `[CONJ]`, `[OPEN]`, `[THEOREM]`.

**Discipline this document inherits.** The corpus self-documents a ~50% historical
retraction rate on confident claims (`notes/session_review_2026-07-20.md`: ~12
self-corrections in one 22-commit session). Every `[DERIV]`/`[MEASURED]` below is
exactly that, not a near-theorem. The retraction ledger (§5) is a first-class part
of the record, not an appendix.

Normalization conventions used throughout: `p` odd prime; `s = 2^v`; `μ_s = μ_{2^v}
⊂ 𝔽_p^×` the 2-power multiplicative (FFT/FRI) subgroup, so `s | p−1`; density
`ρ := s/√p`; the prize regime is `s ≈ √p` (ρ ≈ 1). `w = m − k` (window/moment
order), `m` = subset size, `k` = RS message degree bound. "Prize regime" /
"critical density" = `ρ = 1`; "prize band" for the list challenge = above-Johnson
to `capacity − Θ(1/log n)`.

---

## §1. The prize problem statements and scope

Source: ePrint **2026/680** (ABF; the "Proximity Prize" open problems), the Boneh
prize talk (`notes/boneh_transcript.md`), `objects.md` "The two grand challenges",
`notes/core_object.md`. 680 poses **two logically independent** grand challenges on
Reed–Solomon codes over *smooth* evaluation domains (the 2-power multiplicative
subgroup `μ_{2^v}`, FFT/FRI-native). This corpus attacks both; its bridge relates
them in one direction only (see §4).

**Code.** `𝒞 = RS[𝔽_p, μ_s, k]`, evaluation set `μ_s = μ_{2^v} ⊂ 𝔽_p^×`, block
length `n = s = 2^v`, message space `P_{<k}` (polynomials of degree `< k`), rate
`ρ_code = k/n`. Distinguishing properties (`core_object.md §A`, checked against the
2026 proximity papers):

1. **NOT a subspace-design code** (unlike folded RS / multiplicity codes) — this is
   *why* GG25's `δ → 1−R` capacity result does not apply. [FACT, GG25]
2. **NOT random** — its parity-check matrix is structured, so the union-bound /
   syndrome-space wins (Yuan–Zhu, GGSW) do not transfer. [FACT]
3. **Carries the fold `a ↦ a²`** (2-adic tower, kernel `{±1}` antipodal): the FRI
   fold and the Vinogradov-descent axis. [THM]

So `μ_s` sits in a genuine gap: neither the winning "random/large-field" class nor
the winning "subspace-design/folded" class.

### 1a. LIST challenge (WORD level)

Bound the worst-case Reed–Solomon list size on the smooth domain above the Johnson
bound:
```
Λ_max(m) = max_z |Λ(𝒞, 1 − m/n, w)| = max_z |E_w^{-1}(z)|  ≤  ε* · q,
```
where (via the interpolation/Prony bijection, `core_object.md`, and the locator
correspondence §3.1) the list face is the **quantitative max-fiber problem for the
truncated elementary-symmetric map on subsets of `μ_s`**:
```
E_w : { M ⊆ μ_s : |M| = m } → 𝔽_p^w,   M ↦ (e_1(M), …, e_w(M)),   w = m − k,
Λ_max(m) = max_z | E_w^{-1}(z) |,
δ*(ε*)   = sup { 1 − m/n : Λ_max(m) ≤ ε* q }.
```
By Newton–Girard, `(e_1,…,e_w) ↔ (p_1,…,p_w)` (truncated power sums, Weyl-type sums
over m-sets) **whenever `1,…,w` are invertible** (here `p > w`). The `p ⇒ e`
direction genuinely needs char `> w` and is the machine-checked hypothesis of
`Proxigap.esymm_eq_of_psum_eq_le`; the `e ⇒ p` direction is unconditional
(`core_object.md`, added 2026-07-19). The **interior band** `Johnson < δ < capacity
− Ω(1/log n)` is the open object; below Johnson it is Guruswami–Sudan poly-list, and
at `capacity − Θ(1/log n)` it provably fails (KKH 2026/782 / Kambiré).

### 1b. MCA challenge (LINE level)

Bound the mutual-correlated-agreement error
```
ε_mca(𝒞, δ) ≤ ε*      (680 Def. 4.3),
```
a property of *lines* `{f₁ + γ f₂}` (γ ranging over 𝔽 or an extension). Boneh's
route: a code that is `(δ, a, n+1)`-**line-decodable** (Def. 4.21) has
`ε_mca ≤ a/|𝔽|` at every `δ` via the relation theorem (`dn+1` for degree-`d`
curves). So MCA reduces to bounding the **line-decodability count `a`** above the
Johnson bound — Boneh's "million-dollar object" (`notes/DIRECTION.md` north star,
`lines_above_johnson.md`).

### 1c. Relationship between the two challenges

The challenges are **independent** as quantities. The corpus's bridge B1–B3 + 680
Thm 4.22 gives, one-way and sufficient-not-necessary,
```
ε_mca ≤ ( N̄ · ⌊n/(t+1)⌋ + n · L̄ + 1 ) / q,
```
consuming the list challenge at radius `δ + t/n` (via `L̄`) and the cluster count
`N̄`. Crucially `Λ_max ≠ N_t` (B7 gives only domination `N_t ≥` single-word list at
reduced radius, not equality); near-code generators carry `N_t ≈ q` yet are
MCA-harmless (B2⁺/B10). The `list ⟹ MCA` direction is established for
**value-structured** lines (verified) but the **domain-structured** (subgroup-`μ_s`)
family does not reduce — at fixed δ it IS the restricted-subset RS list on `μ_s`,
the irreducible kernel (`notes/DIRECTION.md`, "BRIDGE RESOLVED").

**Scope discipline (load-bearing for the honesty section).** The Johnson bound is
proved, so *deployed* FRI/STIR soundness is not at stake; the open core is the
above-Johnson-to-capacity efficiency frontier. No `δ*`, "reserve law", or cap is
claimed as settled — those are conjectures or the *unrefereed* concurrent rs-mca
papers, which are not cited as authority.

---

## §2. Object dictionary (canonical names, both notations)

From `objects.md` (the canonical glossary — this document defers to it for object
*identity*), `core_object.md`, and the list-track additions of 2026-07-19.

### 2a. List / energy / monodromy track

| Canonical name | Aliases | Level | Over | Definition | Status |
|---|---|---|---|---|---|
| `Λ(𝒞,δ,f)`, `Λ(𝒞,δ)` | list | WORD | any | 680 Def. 2.8 | external |
| `E_w` max-fiber `Λ_max` | core object | WORD | base | `M ↦ (e_1..e_w)(M)` on `μ_s`-subsets; `Λ_max=max_z\|E_w^{-1}(z)\|` | reparam. of list face [exact] |
| structured sublist `Λ_struct` | condensate / Cond | WORD | char-0 relations, realized over base/subfields | char-0 vanishing-sum sublist; antipodal for 2-powers | exactly countable [proved instances] |
| generic remainder | gas | WORD | field-specific | `Λ_max − Cond` | average-controlled; quenched = kernel |
| locator prefix `T_z`; received word `f_z = −T_z` | — | WORD | any | `T_z(x)=x^m+Σ(−1)^j z_j x^{m−j}`, `f_z=−T_z` | fiber↔list bridge [THEOREM, Lean] |
| moment-curve energies `R_k`; diagonal `D_k`; annealed `N_k` | — | WORD | base | `R_k = #{(a,b)∈μ_s^{2k}: Σa_i^j=Σb_i^j, 1≤j≤k}`; `D_k~k!s^k`; `N_k=s^{2k}/p^w` | `R_k=D_k` for `k≤w` [THM, Lean at k=2]; `k>w` = (V) |
| **(V)** subgroup Vinogradov ⟺ big monodromy of `{P(ξ)}` | — | WORD | base | `R_k ≤ poly(s)(D_k+N_k)` all k | **THE list-track residual [OPEN]**; Layer 1 [THM], Layer 2 [OPEN] |
| character sum `P(ξ)`, `P(t,u)` | — | base | `P(t,u)=Σ_{a∈μ_s}e_p(ta+ua²)`; general `P(ξ)=Σ_{a}ψ(ξ·(a,…,a^w))` | `R_3=(1/p²)Σ_{t,u}\|P(t,u)\|^6` |
| twist family `{T_j}`; twist-isotypic `F(J;J')` | — | WORD | base | `P(ξ)=(1/d)Σ_j T_j(ξ)`; d = twist modulus | `T_0` rank 1 [THM]; per-class `≤Cp^{5/2}` [THM] |
| Jacobi/Mellin kernel `M_j(χ)` | — | base | `M_j(χ)=g(ρ^jχ²)g(χ̄)` | purity `\|M_j\|=p` [THM] |
| triple convolution `C3_J`; tensor sheaf `𝓖_J = 𝓕_{j1}⊗𝓕_{j2}⊗𝓕_{j3}` | — | base | assembly objects for `R_3` | assembly identity [THM] |
| tilted-Halász assembler `ρ_tilt` | — | base | tilted anti-concentration | fixed-w closure [proved]; constants at R_2 floor |
| condensate sectors (even/quarter/mixed) | — | base | `v₂`-gated structured fibers | argmax = largest structured sector [MEASURED] |

### 2b. MCA / line track

| Canonical name | Aliases | Level | Definition | Status |
|---|---|---|---|---|
| line `{f₁+γf₂}`; `Z`; `P(c)`; `spor_γ(c)` | pencil (retired) | LINE | `dichotomy_lemma.md` | [THEOREM] |
| power curve `{Σ_j γ^j f_j}`; `ℱ_curves` | — | CURVE | `CurveDichotomy.lean` | pointwise dichotomy + challenge cap (≤ℓ) [Lean] |
| persistent sector; `L_pers(θ)` | part of "Inv" | LINE | supported on `Z`; = antipodal-symmetry locus on FRI lines | [proved] |
| cluster count `N_t` | — | LINE | non-collinear proximate count on a line; **benchmark subfield-aware** (B7) | **THE MCA open object** |
| MDS-coset slices B11–B22 | — | LINE | `D = RS_k + ⟨f_2⟩`; `e₂=0 ⇒` MDS | B11–B22 [THEOREM]; open high-band |
| excess coset agreement `e₂ = m₂ − k` | — | LINE | above-Johnson line invariant | — |
| `ε_ll` (line-annealed list error) | pencil-annealed | LINE | round-by-round FRI error | secondary (do not merge with `N_t`) |
| rung identity, S-sector; windowed S-census `T(s₀)` | fold identity / kernel form B | RUNG | two-word descent (§3.2) | [THEOREM] / open kernel |
| persistent-sector list problem | — | WORD (restricted domain) | RS list on adversarial `Z_v=Agr(f_2,v)` | half-settled |

### 2c. Target-E / fold-descent track

| Object | Definition | Source |
|---|---|---|
| `R_k` | `#{(a,b)∈μ_s^{2k}: Σa_i^j=Σb_i^j, 1≤j≤k}` | `targetE_proofs.md` |
| `D_3` | `6s³ − 9s² + 4s` (exact diagonal) | `targetE_proofs.md`; Lean `D3Assembly.lean` |
| `R_3(ℂ)` | `= D_3` for `3∤s` (all FFT domains `s=2^v`); `= D_3 + (4s²−12s)` for `3\|s` | `route1a_char0_theorem.md` |
| `E_ℂ(s)` | `15s³ − 45s² + 40s` (6-tuple antipodal vanishing-sum count) | Lean `Char0Assembly.lean` |
| **excess(p,s)** | `R_3(𝔽_p) − R_3(ℂ)` | `targetE_excess.md` |
| **Target E** (original) | `excess(p,s) = o(s³)` at `p ≈ s²`, `s=2^v` | `targetE_excess.md` |
| **Target E, sufficient form** (adopted) | `max_p excess ≤ C·s³` uniformly (bounded, not →0) — what the tilted-Halász assembler needs | `targetE_irreducible_core.md` |
| **Target E′** | # orbits `(A,B)∈μ_s³×μ_s³` with `p ≈ s²` dividing `Norm((Σa−Σb, Σa²−Σb²)) ⊆ ℤ[ζ_s]` | `targetEprime.md` |
| collision conic `C_{u,v}`; `N(u,v)` | fiber count on the collision conic; `R_3 = Σ_{u,v} N(u,v)²` | `layer2_conic_route.md` |
| δ_N | fold form of the excess (signed-root layer); `R_κ(4,μ_n)=Σ_{Sol}S(c,c')` | `fold_moment_recursion.md`, `targetE_is_deltaN.md` |

### 2d. STARK-prime admissibility track (Track E cluster A)

| Object | Definition | Source |
|---|---|---|
| additive energy `E⁺(μ_s)` | `= 3s² − 3s + 24s·V₄` (condensate floor + accidental gas), `= s² + s·T` | Lean `EnergyIdentity.lean` |
| `V₄`, `V₆`, `T_acc` | accidental vanishing-sum counts; two-fluid gas term | `submission_stark_prime_admissibility.md` |
| BCHKS admissibility | `(q,a,b)` admissible if some `G⊆𝔽_q^×`, `\|G\|=b`, has `\|G^{(+ℓ)}\|≥a` | Def 1.11 / Conj 1.12 [CITED] |
| resonance / Bass-coordinate `‖c‖_∞` | short Bass-unit words explaining tail coincidences | `s_census_pricing.md` etc. |

---

## §3. The proof chain as a dependency DAG

The corpus's composition skeleton (`core_object.md §D`, `smooth_prize_composition.md`):

```
  [Lean] locator correspondence ───────────────┐
                                                 │
  [THM] fold / two-fluid split ─────────┐        │
                                         ▼        ▼
  [Lean] diagonal exactness R_2, R_k ──► fixed-w tilted-Halász closure [proved]
                                         ▲        │  (closes fixed w, k=Θ(s), only)
  [Lean] char-0 antipodal baseline ──────┘        │
        (condensate, D_3, E_ℂ)                    ▼
                                          conditional proof of the
  [THM] Layer 1 per-class monodromy ──►    smooth-domain prize
        (Katz–Tiep + FKM + GKR                    │
         + [−1]-distinctness)                      ▼
                                      SINGLE OPEN INPUT: face (8)/(9)
                                      = Layer 2 = the Gaussian = (V)
                                      = large sieve at conductor-scaling √p
```
Everything above the "single open input" line is proved; the four objects
(locator, fold split, diagonal exactness, char-0 baseline) plus the fixed-w closure
plus Layer 1 **surround** the open core. Reading the DAG as a table:

| Node | Statement (normalized) | Status | Source / Lean |
|---|---|---|---|
| N1 Locator correspondence | `M ↦ σ_M − T_z` is a bijection `{M:\|M\|=m, E_w(M)=z} ⟷ {R∈P_{<k}: agr(R,f_z)≥m}`, each at agreement exactly `m`; hence `X_z = \|L(f_z,δ)\|` both ways | [THEOREM, Lean] | `locator_correspondence.md`; `Proxigap/Locator.lean` |
| N2 Fold / two-fluid split | `μ_n^κ ≅ μ_{n/2}^κ × {±1}^κ`; power sums split by exponent parity; `R_κ(4,μ_n)=Σ_{Sol₂(μ_{n/2})}S(c,c')`; rung identity `agr_n(c,r)=2·agr⁽²⁾+S` | [THEOREM, verified 48/48; Lean Rung.lean] | `fold_moment_recursion.md`, `rung_theorem.md`; `Proxigap/Rung.lean` |
| N3 Diagonal exactness | `R_2 = 2s² − s` (char≠2); general `R_k = D_k` for `k ≤ w` (`w` power sums determine `w` points, char `0` or `>w`) | [THEOREM, Lean] | `higher_energy.md`, `halasz_w2_proof.md`; `Proxigap/DiagonalEnergy.lean`, `PowerSumRigidity.lean` |
| N4 Char-0 antipodal baseline | `E_w(M)=0 ⟹ M` is `μ_d`-invariant on `s=2^v`; char-0 fiber over 0 `= C(s/d₀, j/d₀)`, `p`-independent; `D_3=6s³−9s²+4s`, `E_ℂ=15s³−45s²+40s` exact | [THEOREM, Lean] | `converse_condensate_2power.md`; `Proxigap/ConverseBase.lean`, `Char0Assembly.lean`, `D3Assembly.lean` |
| N5 Fixed-w closure | `Λ_max ≤ C_{w,ρ}·(p^w/s^{3/2})·max(1,A)` at fixed `w`, constant rate `ρ`, via tilted Halász against diagonal-exact 4th moment | [PROVED; decoupling step Lean] | `halasz_w2_proof.md §6`, `fixed_w_constants.md`; `Proxigap/TiltedDecoupling.lean` |
| N6 Layer 1 per-class | `\|F_κ(J;J')\| ≤ C(κ)·p^{κ−1/2}`, uniform in `d`, all `κ`; `C(κ)≤4^κ` | [THEOREM] (modulo write-up) | `layer1_all_k_680.md`, `layer1_explicit_C0.md` |
| N7 Assembly identity + selection rule | `F_3^dense = ⟨C3_J,C3_J'⟩/(p²(p−1)⁴)`; selection rule: trace vanishes unless `ρ` trivial on `μ_{gcd(i,k,p−1)}` | [THEOREM, verified; selection rule Lean] | `moment_assembly_w2.md`, `layer1_m2_selection_rule.md`; `Proxigap/SelectionRule.lean` |
| CORE Layer 2 / (V) | off-diagonal of the assembly is near-diagonal: `\|Σ_{non-paired}F_κ\| ≤ d^4 p^{7/2}` (one `d` below the triangle `d^5`) | **[OPEN]** | `layer2_what_we_know.md`, `handoff_2026-07-20_layer2_frontier.md` |

Detailed statements of each node follow in §3.1–§3.8.

### §3.1 Locator correspondence [Lean] — list = max-fiber, with equality

Source: `locator_correspondence.md` (full proof), `Proxigap/Locator.lean`. Setup:
`D ⊆ 𝔽_p` any domain with `|D|=s` (for the prize `D=μ_s`); `m ≤ s`, `w ≥ 1`,
`k := m−w ≥ 1`; locator prefix `T_z(x) = x^m + Σ_{j=1}^w (−1)^j z_j x^{m−j}`;
received word `f_z(a) := −T_z(a)`; `agr(c,f) := #{a∈D: c(a)=f(a)}`.

> **Theorem (locator correspondence).** `M ↦ R_M := σ_M − T_z` is a bijection
> `{M ⊆ D : |M|=m, E_w(M)=z} ⟷ {R ∈ P_{<k} : agr(R,f_z) ≥ m}`, and every such `R`
> has agreement exactly `m`. Consequently, with `(1−δ)s = m`,
> `X_z = |L(f_z, δ)|` — the fiber count IS a list size, **with equality both ways**.

Proof is a two-line Vieta + degree-counting argument (`R_M` has zero coefficients
at `x^m,…,x^{m−w}` so `deg R_M ≤ k−1`; `R_M(a)=f_z(a) ⟺ σ_M(a)=0 ⟺ a∈M`). This is
what makes an ℓ∞ bound on `E_w`-fibers transfer to a worst-case RS list bound with
**no slack**. Domain-agnostic (uses only `|D|=s` distinct points; smoothness enters
only later, in the arithmetic of `E_w` on `μ_s`).

**Lean caveat (Z3).** Component lemmas exist and closely match the proof
(`Locator.lean`: `locator_eval_eq_zero_iff`, `locator_agreement_eq`,
`locator_agreement_card`, `locator_sub_degree_lt`, `agreement_card_le`;
`Bracket.lean`: `RSCode_agreement_le`), but no single named Lean theorem states the
full bijection as one Prop — the `[THEOREM, Lean]` tag rests on the pieces composing.

### §3.2 Fold / two-fluid structure and the fold axis x↦x²

**The unifying discovery (`core_object.md`, "Session 2026-07-20 part 2"): the fold
`a ↦ a²` is the corpus's single operation.** Kernel `{±1}` (antipodal). It is
simultaneously the FRI protocol fold, the Vinogradov-descent axis, and — via
`fold_axis_synthesis.md` — the common axis of BOTH grand challenges: the LIST
condensate (`∏_A = f(x²)`, antipodal/`μ_{2^j}`-invariant m-sets) and the MCA
condensate (persistent sector = antipodal-symmetry locus, Lean) are the *same*
folding-invariant sublist. Both gases are folding-generic; FRI's fresh fold
randomness attacks the gas, and what survives folding is the exactly-countable
condensate, which descends the tower.

**Exact fold split (moment level), `fold_moment_recursion.md` [THEOREM, 48/48]:**
with `n=2^v`, `μ_n = μ_{n/2} × {±1}` via `a = ε·rep(a²)`, power sums split by
exponent parity (`ε²=1`): even exponents give power sums of `c = a²` on `μ_{n/2}`
(the seed, `w → ⌊w/2⌋`), odd exponents give *signed* sums of representatives
(`⌈w/2⌉` conditions). Hence
```
R_κ(4, μ_n) = Σ_{(c,c') ∈ Sol₂(μ_{n/2})} S(c,c'),
S(c,c') = #{(ε,ε') : Σε_i r_i = Σε'_i r'_i and Σε_i r_i³ = Σε'_i r'_i³}.
```
Normalization `2^κ` is pure diagonal bookkeeping (`diag R_κ(4,μ_n)/diag R_κ(2,
μ_{n/2}) = 2^κ`), *not* a loss. **`ρ` (density) halves under one fold** — connecting
the open critical point `ρ=1` to the proved sparse regime `ρ→0` [VERIFIED].

**Extremal sign layer solved in closed form:** `S_max = C(2κ, κ)` at constant
tuples [THEOREM] — this **rules out any pointwise proof** of the recursion; it must
be proved in aggregate. The aggregate `δ_N ≤ 0` (favorable sign) is **[MEASURED,
favorable] only**, tested at small κ≤5, w=2, unreachable at prize `w=Θ(n)`.

**Rung identity (word level), `rung_theorem.md` [THEOREM, Lean Rung.lean]:** for
every received word `r`, pair split `r_e(y)=(r(x)+r(−x))/2`, `r_o(y)=(r(x)−r(−x))/(2x)`
(`y=x²`), coefficient split `c = q_0(x²)+x q_1(x²)`, `A=q_0−r_e`, `B=q_1−r_o`:
```
agr_n(c,r) = 2·agr⁽²⁾ + S,   agr⁽²⁾=#{y: A=B=0},   S=#{y: A²=yB², (A,B)≠(0,0)}.
```
Exact, unconditional, every word. `Proxigap/Rung.lean` `rung_agr`,
`rung_agr_evenWord_evenSector` (0 sorry; standalone — not root-wired).

**Relative-norm identity (`targetE_relative_norm_exact.md`) [THM, verified]:**
`excess ⟺ N(α) = α_0² − η α_1² = α·ᾱ ≡ 0` — the fold as an exact per-tuple relative
norm `ℚ(ζ_s)/ℚ(ζ_{s/2})`. Unifies fold + cyclotomic-norm (861) + resultant (Kambiré)
+ antipodal (ConverseBase) as ONE norm tower.

**δ_N object and its identity to Target E** (`targetE_is_deltaN.md`,
`targetE_deltaN_unification.md`). With `S(c,c') = #{δ ∈ {±1}^{2κ} : Σ δ_j ρ_j = 0
(mod p)}`, `ρ` the signed representative roots, averaged over `(c,c') ∈ μ_h^κ × μ_h^κ`
with `Σc = Σc'` (`h = s/2`): the Littlewood–Offord crux of Target E is
**`LO = E[S | Sol, non-diag]/4^κ` at `κ = 3`** [THEOREM, forced; verified
atom-for-atom at 3 primes, e.g. both sides `= 22480` at `(p,s)=(257,16)`]. Target E
needs only `LO ≤ C/s` (`s ~ √p`), whereas `δ_N ≤ o(1)` gives `LO ≈ 1/p` — **beating
the requirement by a factor `√p`.** Measured `δ_N ≤ 0` on all 9 informative
`κ=3` rows exactly [MEASURED, exact]; as a *theorem* it reduces (via
Ferber–Jain–Luh–Samotij, JLMS 103 (2021) Thm 1.4) to the conditioned signed energy
being near-random — [DERIV], and [NOT FOUND] as published (sweep #18).

**δ_N finiteness theorem** (`deltaN_finiteness.md`) [THEOREM — but a NEGATIVE
result]. The char-0 lift `α = Σε_i r_i − Σε'_j r'_j ∈ ℤ[ζ_n]` ranges over a **finite,
`p`-independent** set (depends only on `n, κ`); `α = 0` iff antipodally paired
(Lean `ConverseBase.vanishing_iff`), so an off-diagonal mod-`p` accident needs
`p | N(α)`, and finitely many `α` each with finitely many prime norm-divisors ⟹ the
admitting-prime set is finite (at `n=16` only `p ∈ {17,97,337}`). **This does NOT
rescue Target E:** the admitting-prime density rises steeply in `n`
(`0.13% → 0.75% → 8.3% → 61%` for `n=8,16,32,64` [MEASURED]) and from `n=16` on the
largest admitting prime exceeds `n²` — so at the prize scaling `p ~ n²`, accidental
off-diagonal completions are the *norm*, and `Target E genuinely requires the bound
LO ≤ C/s`, not a finiteness argument. (Lean corroboration: `CharZeroVacuity.lean`
`char0_excess_vanishes` shows 2-power char-0 excess is identically 0 — but that
module was created in the frontier session, out of pre-session scope.)

### §3.3 Diagonal exactness R_2, R_k [Lean]

Source: `halasz_w2_proof.md`, `higher_energy.md`, `properties_of_V.md` P1;
`Proxigap/DiagonalEnergy.lean`, `PowerSumRigidity.lean`.

> **`R_2 = 2s² − s`** (fourth moment, diagonal-exact, char≠2). Proof: `a+b=c+d` and
> `a²+b²=c²+d²` ⟹ `2ab=2cd` ⟹ `{a,b}={c,d}` as multisets. Counting ordered tuples:
> `2(s²−s)+s = 2s²−s`. This is the *sole arithmetic input* of the fixed-w closure.

> **General `w`:** `R_k = D_k` for all `k ≤ w` — `w` power sums determine `w`
> points over a field where `1,…,w` are invertible (char `0` or `>w`), via Newton
> identities + Vieta. So the `2w`-tuples matching in the first `w` power sums are
> exactly the permutation (diagonal) ones: `R_w` has *no accidental additive
> excess*, `w`-uniformly. `k > w` is where diagonal-exactness fails — that gap is
> exactly (V).

Lean: `DiagonalEnergy.lean` `moment_pair_iff` (`a+b=c+d ∧ a²+b²=c²+d² ↔
(c,d)∈{(a,b),(b,a)}`, char≠2), `card_momentPairs` (`= 2|G|²−|G|`);
`PowerSumRigidity.lean` `psum_determines_multiset`, `esymm_eq_of_psum_eq_le`,
`newton_multiset`. Standard axioms, 0 sorry.

### §3.4 Char-0 antipodal baseline: condensate, D_3, E_ℂ [Lean]

Source: `converse_condensate_2power.md`, `condensate_findings.md`,
`char0_E_exact.md`; `Proxigap/ConverseBase.lean`, `Converse.lean`, `Condensate.lean`,
`CondensateCount.lean`, `Char0Assembly.lean`, `D3Assembly.lean`, `CharZeroTriples.lean`,
`FoldIdentity.lean`, `FiberInjective.lean`.

- **Char-0 converse** [THEOREM, Lean]: `E_w(M)=0 ⟹ M` is `μ_d`-invariant, on
  `s = 2^v`. `ConverseBase.lean` `vanishing_iff`, `neg_mem_of_sum_eq_zero`;
  `Converse.lean` `step`, `tower`, `converse`. **The converse is FALSE in general
  `s`** — holds iff `s` is a prime power or squarefree with 2 prime factors;
  counterexample `s=30` (`condensate_findings.md`).
- **Char-0 fiber over 0** `= C(s/d₀, j/d₀)` exactly, `p`-independent [THEOREM].
  **Over 𝔽_p only `X(0) ≥ C(s/d₀, j/d₀)` is proved** (`Condensate.lean`
  `Ew_eq_zero_of_lt_orderOf`, `CondensateCount.lean` `card_invariant_subsets`,
  `card_saturated`); the 𝔽_p *equality* is [MEASURED] and **false in general**
  (counterexample `(s,j,w)=(32,6,2)`) — see Z10.
- **Exact closed forms** [THEOREM, Lean]: `D_3(s) = 6s³ − 9s² + 4s`
  (`D3Assembly.lean` `D₃_closed_form`); `E_ℂ(s) = 15s³ − 45s² + 40s` (6-tuple
  antipodal vanishing-sum count; `Char0Assembly.lean` `E_closed_form`). The `E_ℂ`
  exponent is exactly 3 (a `min`-over-6-primes fit of 3.1 was [REFUTED], §5).
- **Char-0 triple dichotomy** (`CharZeroTriples.lean` `triple_dichotomy`);
  **fold identity** `p_i(M)=0` for `e∤i`, `p_{et}(M)=e·Σc_l^t` (`FoldIdentity.lean`
  `fold_powerSum_of_not_dvd`, `fold_powerSum_dvd`, `fold_conditions_iff`);
  **fiber/list separation** `m ≤ w ⟹ Λ_max=1` (`FiberInjective.lean` `Ew_eq_imp_eq`,
  `collision_separation`).

The antipodal baseline is what makes the char-0 relations exactly countable
(Lam–Leung / Sivek antipodal tower, §7); the `[2]`-power channel carries a *median
share of exactly 0* of the excess — level-`v` excess is native, not inherited
(`tower_induction_lemma.md §15.2`), which is why the naive tower-induction route is
empty (§5).

### §3.5 Fixed-w tilted-Halász closure [proved; decoupling Lean]

Source: `halasz_w2_proof.md §6`, `fixed_w_constants.md`, `kernel_synthesis.md`;
`Proxigap/TiltedDecoupling.lean`. This is the corpus's single unconditional
max-fiber theorem in the hard zone.

The `√q`/`p^{w/2}` wall is the wall of the *assembler* (Cauchy–Schwarz, MacWilliams),
not of the arithmetic (`lens_ag_combinatorial.md`). Tilted Halász (large deviation)
keeps the `1/τ^{2w}` that Cauchy–Schwarz discards. With the tilted model
`η_a ∈ {0,1}` iid Bernoulli(`q=m/s`), the layer-cake proof over the diagonal-exact
4th moment `Σ_ξ|P(ξ)|⁴ = p^w R_2` gives `ρ_tilt := max_z Pr_η[Σ η_a v_a = z] ≤
32/s² + e^{−q(1−q)s/2}`. Decoupling (a tautology, Lean) then yields:

> **Theorem (constant-rate, fixed w).** For fixed `w ≥ 2`, rate `ρ ∈ (0,1)` const,
> `Λ_max ≤ C_{w,ρ}·(p^w/s^{3/2})·max(1,A)`, `A = C(s,m)/p^w`. Hence
> `Λ_max ≤ poly(s)·max(1,A)` whenever `p = poly(s)` (every deployed field). Sole
> load-bearing input: `ρ_tilt ≤ 32/s²`, i.e. only the diagonal-exact `R_2`.

Lean: `TiltedDecoupling.lean` `fiberCount_mul_le_tiltFiber`,
`fiberCount_le_of_tiltFiber_le` (pure `Finset`/real inequality, taking `ρ_tilt ≤ B`
as input; the analytic layer-cake deriving `ρ_tilt` is on paper, standard axioms, 0
sorry). **Honest scope:** closes the `w≥2, k=Θ(s)` max-fiber (lit sweeps #8–#11
[NOT FOUND]) but the `p^w` prefactor is super-polynomial for a *constant gap*
`η=Θ(1)` (`w=Θ(s)`), so it resolves list-decoding within `O(1/s)` of capacity, NOT
to a constant of it. The `s^{3/2}` form (`fixed_w_constants.md`) supersedes the `p^w/s`
form still quoted in `kernel_synthesis.md` (staleness gap Z4).

### §3.6 Layer 1 per-class monodromy [THM]

Source: `layer1_all_k_680.md`, `layer1_explicit_C0.md`, `A0_is_katz_tiep_family.md`,
`a0_distinctness_theorem.md`, `V_minus1_distinctness_theorem.md`, `M1_goursat_2kappa.md`;
`Proxigap/Layer1Twist.lean`, `SelectionRule.lean`. The AG engine proving (V)
per-class.

**Objects (normalized).** Twist order `d = (p−1)/n`; `ρ` a character of order `d`;
```
T_j(t) = Σ_{a∈𝔽_p^×} ρ^j(a) ψ(a + t a²)   (the w=2 quasi-homogeneous collapse),
```
the sheaf `𝓕_j = FT_ψ(N_j)`, `N_j = [2]_*(L_{ρ^j} ⊗ L_ψ)`, rank 2, tame at ∞ with
`Swan_∞=0`, `Swan_0=1`, max break `½`. The moment decomposes as
`R_κ = (1/d^{2κ}) Σ_{(J;J')} F_κ(J;J') + (axis terms)` with
`F_κ^{dense}(J;J') = ((p−1)/p²) Σ_{t≠0} ∏_{i≤κ} T_{j_i}(t)·conj(T_{j'_i}(t))` and
selection rule `Σ j_i ≡ Σ j'_i (mod d)`.

**The A0 property stack:**
- **A0(1):** `𝓕_j` rank 2, geometrically irreducible for `j ≢ 0`. [THEOREM/derived]
- **A0(2):** `G_geom(𝓕_j) ⊇ SL₂`, **unconditional for `p > 5`**. [CITED] Identified
  as the Katz–Tiep hypergeometric family: `T_j(t) = −ρ^{−j}(s)·F(2,1,ρ^j)(1/s)`,
  `s²=t` [THEOREM, verified 1.1·10⁻¹⁴, 1200 checks]. Then **Katz–Tiep Thm 10.1.5**
  (`A−B=1 ⟹ G°_geom=SL_D`) + **Remark 10.2.5** (`G_geom(F(2,1,χ))=
  {γ∈GL₂: det(γ)^p=1}`, infinite for `p>5`) gives it unconditionally; the corpus's
  earlier dihedral/finite-branch exclusion is not needed.
- **A0(3):** `det 𝓕_j = Kummer(ρ^{2j}) ⊗ L_{ψ(−1/4t)}`, the wild factor
  `j`-independent. [THEOREM, 3 independent ways]
- **A0(4)/(5):** pairwise twist-distinctness — no rank-1 `L` with `𝓕_j ≅ 𝓕_{j'}⊗L`
  for `j ≢ j'`. [THEOREM, 3 proofs]. The elementary proof
  (`a0_distinctness_theorem.md`): the candidate twist sum `D_χ(j,j') = Σ_{t≠0}
  T_j T̄_{j'} χ̄` factors through Gauss sums to a 3-point Kummer sum `J` with
  nontrivial character product, so **`|D_χ| ≤ 2 p^{3/2}`** (Weil 1948 / Schmidt),
  while an isomorphism would force `|D_χ| = p(p−1) ∼ p²` — impossible for `p ≥ 7`.
  Third proof via **Katz ESDE Cor 8.5.3.1** (hypergeometric uniqueness).

**Layer 1 per-class bound** [THEOREM, modulo write-up], `layer1_all_k_680.md`,
`layer1_explicit_C0.md`:
> For every `κ ≥ 1` and every non-paired selection-allowed tuple `(J;J')` with no
> 0-slots, `|F_κ^{dense}(J;J')| ≤ C(κ) p^{κ−1/2}` with **`C(κ) ≤ 4^κ` (`C₀ = 4`)**,
> **independent of the twist order `d`** hence of the domain co-index `(p−1)/n`.

Proof route: the `2κ`-tensor `𝓣 = ⊗_{i=1}^{2κ} 𝓖_i` (`𝓖_i ∈ {𝓕_{j_i}, D(𝓕_{j'_i})}`)
has `rank = 2^{2κ} = 4^κ`, breaks ≤ 1 so `Swan_0(𝓣) ≤ 4^κ`, `Swan_∞ = 0`;
Euler–Poincaré (Grothendieck–Ogg–Shafarevich, `χ_c(𝔾_m)=0`) gives
`dim H¹_c(𝔾_m, 𝓣) = Swan_0(𝓣) ≤ 4^κ`, and Deligne (Weil II) gives
`|tr(Frob|H¹_c)| ≤ 4^κ √p`. The vanishing `H²_c(𝔸¹, 𝓣) = 0` (needed for **FKM
Prop 1.1** to apply) is discharged by **GKR = Goursat–Kolchin–Ribet = Katz ESDE
§1.8 / Prop 1.8.2** for the `2κ`-tensor, plus a Lemma-5.1 parity criterion (odd ι-orbit
multiplicity ⟹ no `∏SL₂`-invariants ⟹ H²_c=0), matching **FKM Def 1.3 "normal"**.
Local invariants derived via **Laumon's stationary phase** (Katz, *Travaux de
Laumon*, Sém. Bourbaki 691). `M1_goursat_2kappa.md` explicitly flags itself as "a
structured skeleton with explicit hypotheses and marked gaps, not referee-grade" —
the remaining gap is two unchecked FKM normalization hypotheses (§6.2), so the tag
is [THM modulo write-up].

**`[−1]`-distinctness** `𝓕_j ≇ [−1]^*𝓕_j` (all `j ≢ 0`) [THEOREM],
`V_minus1_distinctness_theorem.md`: via trace identity `T̄_j(−t) = ρ^{−j}(−1)T_{−j}(t)`
(verified 6·10⁻¹³) giving `𝓕_j^{[−1]} ≅ 𝓕_{−j} ⊗ L'`, then A0(5) for `j ∉ {0,d/2}`
and Schur (wild `L' = L_{ψ(1/4t)}`) for `j = d/2`. **Consequence:** the diagonal
loss-free `[2]`-descent `[2]_*𝓕_j = 𝓕_j ⊕ 𝓕_j^{[−1]}` has `G_geom = SL₂×SL₂` (Goursat
+ A0(2)), **unconditional** [THEOREM].

**Rank confirmation limit (honest):** the moment method **saturates** at `k ≥ 5` —
the rank-`N`-vs-`N+1` gap collapses `20% → 4.35% → 0.84% → 0.14%` while sampling
error falls only as `p^{-1/2}`, so the required prime grows ~25× per rank step; the
`k=4` measurement excludes rank 3 but does NOT establish rank exactly 4 [MEASURED,
downgraded] (`layer1_rank_confirmation_limit.md`, `layer1_rank_k4_settled.md`).

Essentially none of this deep AG content is Lean-formalizable with current Mathlib
(no Weil-bound / ℓ-adic-sheaf machinery); only the elementary algebraic /
selection-rule skeleton is Lean'd. `Layer1Twist.lean` `sum_twist`, `layer1` supply
the algebraic half of the A0(5)/Weil step (`Σ_t χ⁻¹(t)·Σ_a w_a ψ(t v_a) =
gaussSum(χ⁻¹,ψ)·Σ_a w_a χ(v_a)`).

### §3.7 The assembly identity, the selection rule, and the open core

Source: `moment_assembly_w2.md`, `jacobi_kernel_w2.md`, `layer1_m2_selection_rule.md`;
`Proxigap/SelectionRule.lean`.

- **Assembly identity** [THEOREM, verified 3 ways to 1e-13]:
  `F_3^dense = ⟨C3_J, C3_{J'}⟩ / (p²(p−1)⁴)`.
- **Jacobi kernel** [THEOREM, 1e-12]: `M_j(χ) = g(ρ^j χ²) g(χ̄)`, purity `|M_j(χ)| = p`
  for nontrivial `χ`.
- **Selection rule** [THEOREM, Lean, verified ≤8·10⁻¹⁵]: `m₂ = (1/p) Σ_{ζ∈μ_g}
  χ̄(ζ) S(ζ)`; the trace vanishes identically unless `ρ` is trivial on
  `μ_{gcd(i,k,p−1)}`. One Lean statement (`SelectionRule.lean` `sum_monoidHom`)
  covers its three appearances (`m₂`, A0(5)/Layer 2, FoldIdentity).
- **Assembly reflection symmetry** [THM, verified]: `|⟨C3_J,C3_{J'}⟩| =
  |⟨C3_{−J},C3_{−J'}⟩|` — Layer 2 needs only HALF the class pairs.
- **Paired classes are norms**, `C_paired = √(p−1)` exactly [THEOREM + measured].

The **open core** is the off-diagonal (non-paired classes):

> **Layer 2 / (V) [OPEN].** The summed cancellation `|Σ_{non-paired} F_κ| ≤ d^4
> p^{7/2}` (one `d` below the triangle `d^5`) — equivalently the **frame potential
> / second moment** `Σ_{J,J'} |⟨C3_J, C3_{J'}⟩|²` is near-diagonal — equivalently a
> **large sieve over the tensor family `{𝓖_J = 𝓕_{j1}⊗𝓕_{j2}⊗𝓕_{j3}}`, uniform in
> `d` at critical density `√p`, where the family size (`~d^{2κ−1}` sheaves) scales
> with the conductor.**

The precise binding difficulty: (a) the **degenerate/resonant classes** (repeated
indices, `𝓖_J` reducible, where the Newton polygon concentrates = the additive
`O(1)` mass), and (b) **`d`-uniformity** as `#sheaves ≈ conductor` — a large sieve
for conductor-scaling families, which is [NOT FOUND] in the literature (lit sweeps
#15, #16, #16v). After the `compose(1)` measurement, the full-`F_3` NP mass sits on
**degenerate** classes (Deg ≳80%), generics cancel; so the active commit is
Conjecture B / additive `O(1)` for *reducible* tensors only.

### §3.8 The equivalent faces of the open core

The single open statement, in its (proven-equivalent, strictly-stronger, and
same-wall) faces. `core_object.md §B` makes this honesty distinction explicit,
correcting an earlier flattening.

**(i) PROVEN-EQUIVALENT — literally `R_3` in different transforms** (each an
identity):
```
R_3 = Σ_{u,v} N(u,v)²                          (additive ℓ²)
    = (1/p²) Σ_{t,u} |P(t,u)|^6                 (spectral; P=Σ_{a∈μ_s}e_p(ta+ua²))
    = Σ_{Sol} S(c,c')                           (fold / δ_N; [THM 48/48])
    = Σ_{J,J'} ⟨C3_J, C3_{J'}⟩ / const          (assembly; [THM 3 ways]),
```
target `R_3 ≤ C s³` (`D_3 = 6s³−9s²+4s` [Lean]). **Layer 2** = the off-diagonal
(non-paired classes) of (i); **face (c)/δ_N** = the fold form of (i). Both genuinely
equivalent to `R_3 ≤ Cs³`. The four faces of the frontier handoff:

1. **Additive:** `R_3 = Σ N(u,v)² ≤ C s³` (excess `R_3 − D_3` measured ≤ 0.3s³, = 0
   at most primes). Here `N(u,v) = #(μ_s × μ_s ∩ C_{u,v})` on the **collision conic**
   `C_{u,v}: r² + rr' + r'² − u(r+r') + v = 0` (leading-form discriminant `−3`, fixed;
   never toric). The exact reduction is `R_3 ≤ 6·(max_{u,v} N(u,v))·s³`
   (`conic_subgroup_problem.md` [THM]); so the ℓ∞ target is **Conjecture B:
   `max_{u,v} N(u,v) = O(1)` for `s ≍ √p`** [OPEN, measured `≤ 18` (≤ 3 triple fibres)
   to `s=512`]. The value ladder: Weil `N=O(√p)=O(s) ⟹ R_3 ≤ Cs^4`; Stepanov/HBK
   `N=O(s^{2/3}) ⟹ R_3 ≤ Cs^{11/3}`; target `N=O(1) ⟹ R_3 ≤ Cs³ ≍ D_3`.
2. **Spectral:** third central moment `E[(|P|²−s)³] ≤ Cs³`, or `|P|/√s → complex
   Gaussian`. (Central-moment identity `R_3 = 4s³−3s² + E[Δ³]`, `R_2` the Lean-exact
   variance.)
3. **Monodromy / Layer 2:** `|Σ_{non-paired} F_κ| ≤ d^4 p^{7/2}` = frame potential
   near-diagonal = large sieve over `{𝓖_J}` uniform in `d`.
4. **Isogeny descent:** the `2^κ` cross-`J` pieces of `[2]_*𝓖_J` stay jointly
   independent down the fold tower (loss-free `[2]`-descent).

All four are the same critical-density (`ρ=1`) statement.

**(ii) STRICTLY STRONGER — sufficient, NOT equivalent:**
- `max N = O(1)` (ℓ∞): `⟹ R_3 ≤ Cs³` (since `R_3 = ΣN² ≤ max N · s³`), converse false.
- full complex-Gaussian equidistribution (all moments): `⟹ R_3 = 6s³`, converse
  false (`R_3=6s³` is only the 6th moment).

**(iii) SAME-WALL ANALOGY — NOT proven equivalent:**
- **Bourgain's Problem 5** (`max_a |Σ_{x∈H} χ(x+a)|`, `|H|≈√p`, open) is *pointwise,
  single-sum*; `R_3` is a *6th moment*. They share the `√p` threshold and the
  conditioned-`W` tier-2 aggregate reduces to P5 — but that is a *different sheaf
  family* from Layer-2-proper (`layer2_what_we_know §4`, "do not conflate"). **The
  core SHARES Bourgain P5's wall; it is not proven to BE it.**

Unified verdict: the separator is the density `ρ = s/√p` alone — not `v₂(p−1)`, cube
structure, `𝔭`-adic valuation, or symmetry (`targetE_density_triangulation.md`).

### §3.9 Routes tried, and where each stops (do-not-rerun)

From `handoff_2026-07-20_layer2_frontier.md`, `core_object.md §C`, RESULTS.md Track D.

| Route | Stops at | Why |
|---|---|---|
| moment inequalities (central moment) | pointwise `max\|P\| ≤ √(s log p)` | = assembler / Cauchy–Schwarz wall = quadratic Bourgain P5 |
| on-average Stepanov + orbit-quantization | `s^{18/5}` | fixed exponent vs Gaussian tail; orbit = constant not exponent |
| relative norm / resultant (Idea 4) | Kambiré resultant | dual direction, circular for fixed `p`; term-growth |
| `[2]`-pushforward monodromy | joint `2^κ` distinctness | = Layer 2 (summed); diagonal only proved |
| `D_χ` distinctness engine on tensors | per-class (triangle `d^5`) | per-class ≠ summed; no `d^5 → d^4` |
| coding-theory subspace-design | folded code only | `b`-factor un-bundling metric loss; plain `μ_s` fails (Kambiré) |
| FRI-fold re-analysis | plain-code curve-decodability | folds to plain words, not bundled `FRS_b` |
| Stickelberger / `𝔭`-adic | excess is a `𝔭`-adic unit | valuations carry no size info |
| naive Stepanov on collision conic | `s^{2/3}` | HBK ceiling; density gain cancelled by Weil error |
| subgroup descent (excess → proper μ_e) | — | excess sits ≥98% in full stratum `e=s` [REFUTED] |
| tower-induction (multiplicative / affine) | — | homogeneous channel carries median 0% of excess; recursion transports nothing |

**All converge on the summed / second-moment / large-sieve step.** Confirmed absent
from the literature by two independent sweeps (lit sweep #15/#16: FKM large sieve is
packaged for *fixed* families, not families that grow with the conductor; Katz
Convolution-and-Equidistribution predicts cross-orthogonality but is not packaged
for `C3_J`).

---

## §4. The MCA / B-ladder track (B1–B22)

Source: `bridging_lemma.md`, `dichotomy_lemma.md`, `lines_above_johnson.md`,
`objects.md` "Proved edges"; Lean `Proxigap/LineDecoding.lean`, `TwoTier*.lean`,
`Bracket.lean`, `CurveDichotomy.lean`. **Namespace:** B1–B10 = MCA ladder
(line→MCA); B11–B22 = MDS-coset slices — do not collide the series.

### 4a. MCA ladder B1–B10 (all [THEOREM]; all Lean in LineDecoding.lean unless noted)

| # | Statement | Lean |
|---|---|---|
| B1 | `\|G\| > N_{t+1}·⌊(n−\|Z\|)/(t+1)⌋ + n·L_pers(a₀−t) ⟹` collinear `(n+1)`-family | `mcaErrorLE_of_lineKernel_sharp` |
| B2 | scalar lines `f₂=s·f₁` cost ≤ 1/q unconditionally (no list hypothesis) | `mcaBadFrac_le_of_scalar` |
| B2⁺ | near-codeword generator stability: `f₂=v+e`, `v∈𝒞`, `wt(e)=w ⟹ ε_mca(δ→δ+w/n)=0` | `mca_pairAgree_of_near_codeword`, `mcaBadFracProx_eq_zero_of_near_codeword` |
| B3 | `ε_mca ≤ (N̄·⌊n/(t+1)⌋ + n·L̄ + 1)/q`; sharpened form deletes the `L` input | `mcaErrorLE_of_lineKernel_nonscalar` + 680 Thm 4.22 (external) |
| B4 | distinct-challenge clusters share ≤ m₂ points; concentration regime **δ<(1−ρ)/2** (below Johnson) | `slope_agrees_on_inter`, `card_inter_le_of_distinct_challenges`, `challenge_eq_of_two_clusters` |
| B5 | k-subset at ≥3 distinct challenges ⟹ one collinear family; `N_t ≤ 2·C(n−\|Z\|,k)/C(t,k)` | `same_challenge_inter_le`, `collinear_of_triple`; `Bracket.RSCode_agreement_le` |
| B6 | far-generator case reduces to list quantities | [PROVED] prose-only (no Lean) |
| B7 | domination `N_t ≥ \|Λ(𝒞,1−t/n,f)\|` every word; forces subfield-aware benchmark (Correction #3) | `cluster_of_close_zeroFree` |
| B8 | half-quenched moment `E_{f₂}[off-zero cluster count] ≤ A(t+1)` every `f₁`; exc. fraction ≤ q⁻ˢ+n/q | `card_agree_ge_le`, `card_agreeOn_eq`, `card_generators_cluster_le`, `sum_generators_cluster_le` |
| B9 | two-tier decomposition (any ext degree): ext-challenge cluster of base-valued line = (base cluster)×(generator-list member) | `TwoTier.twotier_components`; `TwoTierCollapse.twotier_collapse`; `TwoTierMCA.poly_basis_decomp`, `twotier_pairAgrees_RS` |
| B10 | translation invariance of `mcaBadFrac`; capstone = scalar 1/q + class bounds at some translate | `agreesOn_sub_mem_iff`, `pairAgreesOn_translate_iff`, `mcaBadFrac_translate`, `mcaErrorLE_of_lineKernel_main` |

Attribution: single-word translate invariance is classical folklore (never claim
novelty); **B10's two-word invariance + coset-leader supply, and B8's ∀f₁/almost-all-f₂
quantifier shape, are [NOT FOUND]** in BCIKS/BCHKS/Hab/GG25 (lit sweep #3) — genuinely
new.

### 4b. MDS-coset slices B11–B22 (all [THEOREM]; **none Lean-formalized** — Python `verify_B*.py`)

| # | Statement |
|---|---|
| B11 | weak cluster bound `N_t ≤ C(M,t)` for `t>m₂` |
| B12 | seed bound, `e₂=0`: `N_t ≤ C(M,t)/C(M−k−1,t−k−1)` |
| B13 | seed bound, general `e₂`: `s₀=m₂+1`, `N_t ≤ C(M,t)/C(M−s₀,t−s₀)` |
| B14.0–d | q-factor via per-point extension — [PARTIAL]; **B14.d [OBSTRUCTION]** (combinatorics alone can't restore the q-factor) |
| B14.a/b/i | relative seed identity / fixed-D₀ extension / line-meets-code ⟹ N_t=1 |
| B15 | `e₂=0 ⟹ D` is MDS `[n,k+1,n−k]` |
| B16 | weight-1 cosets poly-sharp past k+1 (cites Bonneau; Davydov–Marcugini–Pambianco) |
| B17 | max spor ≤ k+1 ⟹ N_t=0 for t≥k+2 (covers deep holes) |
| B18 | unique-decoding strip `N_t ≤ 1` for `t ≥ n−τ` |
| B19 | `W=d−2` near-deep-holes |
| B20 | weight-2 coset spectrum collapse |
| B21 | weight-W spectrum collapse for `W ≤ τ` |
| B22 | `N_{k+2} ≤ 1 + C(n−2, k−1)`; poly(n) only for `k = O(1)` |

**Open in the MCA track (explicit):** (1) constant-rate high-band `B*` for `2≤W≤τ`
at `k=Θ(n)` (B22's binomial is exponential at constant rate); (2) cosets with `W>τ`
(non-unique leaders); (3) cluster count `N_t` on coset-leader lines, moderate-`e₂`
middle band; (4) persistent-sector list — leader genericity on non-aligned `Z_v`
(aligned-Z branch settled [THEOREM] via restriction proposition, commit `5d170f6`);
(5) windowed S-census kernel `T(s₀)` not yet welded to the cluster-count kernel
("two windows, not one kernel").

### 4c. Rung / fold-descent (Track A3, Lean Rung.lean standalone)

- **Rung Identity** `agr_n(c,r) = 2·agr⁽²⁾ + S` [THEOREM, 0 sorry, not root-wired]
  (`Proxigap/Rung.lean` `rung_agr`, `rung_agr_evenWord_evenSector`).
- E-type bound: mixed member has ≤ `⌊(m−2)/2⌋` E-type fibers [THEOREM] (breaks for
  m≥6 in naive form; corrected from an earlier m≥7 claim).
- Kernel-equivalence lemma (E_w-form ⟺ windowed S-census form; B⟹A the useful
  direction) — **[DERIV]** as tagged in `rung_theorem.md` (but carried without
  downgrade in `objects.md`'s Proved-edges — Z2).
- Valuation-parity lemma `A²=yB² ⟹ A=B=0` [THEOREM]; deterministic S-ceiling for
  polynomial pair-parts [THEOREM].
- **Refuted here:** tower-induction multiplicative step `hstep` (12/24 prime
  counterexamples); its affine replacement is Lean'd (`TowerInduction.lean`
  `tower_excess_affine`, `tower_excess_affine_log`, not root-wired) but its
  hypothesis `C≤1` is refuted (25–30% of prize-band primes exceed 1) — **net
  vacuous**. `TowerStepInterface.LiftingStep` (`TowerStepInterface.lean`
  `excess_le_of_liftingStep`, conditional Lean) is [OPEN] but the route itself is
  empty (homogeneous channel carries median exactly 0% of the excess).

---

## §5. Measurement corpus

The corpus is empirically anchored: every quantitative claim has a
`notes/verify_*.py` or `experiments/*.py`. Key measured quantities and constants:

| Quantity | Measured value / behavior | Regime / primes | Source |
|---|---|---|---|
| `R_3/s³` (average) | `→ 6⁻` on average | prize band | `handoff` |
| excess `= R_3(𝔽_p)−R_3(ℂ)` | `max_p excess/s³ ≤ ~0.3`, `= 0` at most primes; band-stable to s=128 | 368 primes | `targetE_irreducible_core.md` |
| `max_{u,v} N(u,v)` (collision conic) | `≤ 3`, stable | to s=512 | `targetE_max_reachable.md` |
| `|P|/√s` | complex Gaussian, kurtosis ≈ 0 | | `STATE.md` |
| `k=w+1=3` twist spectrum | `~ p^{5/2}` (between naive `p²` and Weil `p³`) | 3 independent cross-checks | `monodromy_w2_execution.md §4` |
| quadratic twist `d=2` | degenerate (Salié, `~p^{1.7}`) control case | | `properties_of_V.md` P9 |
| assembly identity | verified 3 ways to 1e-13; Jacobi kernel 1e-12; selection rule ≤8·10⁻¹⁵ | | `moment_assembly_w2.md`, `jacobi_kernel_w2.md` |
| first-class constant | `C ≤ 4√2+o(1)`, measured 0.03–0.30 | d=4, (0,0,0) vs (0,2,2) | `first_class_theorem.md` |
| Theorem D′ class constants | ≤ 0.64, no growth | `p≡1 mod 4` | `rank2_p1mod8_closure.md` |
| Compose(1) NP split | Gen ≲19%, Deg ≳80%, Non ≈ 0 | | `layer2_compose1_glue_test.md` |
| `k=4` rank exclusion | excludes rank 3 (not rank exactly 4) | p=65537, 250013, 700001 | `layer1_rank_k4_settled.md` |
| rank moment gap collapse | 20% → 4.35% → 0.84% → 0.14% (k=2..5); sampling err ~p^{-1/2} | required prime ~25× per rank step | `layer1_rank_confirmation_limit.md` |
| Bass-coordinate `‖c‖_∞` | ≤ 2 on all 253 resonance units | s≤64 | `verify_bass_coords.py` |
| Bass-lattice `σ_min` | ≈ 0.88–0.98 | | `verify_rigidity.py` |
| resonance census `R(s)` | `≪ s^{1.2±}` (refutes naive `s²`) | s≤64 | `verify_resonance_census.py` |
| excess symmetry-class count | grows `~ n^{0.6}` (sublinear, ≪ Θ(n)) | n≤512 | `targetE_excess_classes.md` |
| `E⁺(μ_s)` two-fluid | `= 3s²−3s+24s·V₄`; accident onset `s_m(p)=Θ((m!p)^{1/(m-1)})`, BabyBear match | m=4,6 | `EnergyIdentity.lean`, `verify_avg_v4.py` |
| BabyBear admissibility | b∈{64,128,256}, all 95% CLs pass | | `verify_birthday.py` |
| Myerson/Barber floor | `f(4,s) = 4 sin²(π/s)`, digit-exact | s≤256 | `verify_rigidity.py` |
| `N_1` toy rate (n=16) | `96(p−1)/p²` exactly | | `s_census_pricing.md` |
| ambient `N̂_1` growth | `~ 2^{0.37n}` (96 → 6528 → ~2·10⁷) — **vacuous at n=2²¹** | n=16/32/64 | `DIRECTION.md`, `verify_N1_growth_fit.py` |

Best current bounds at critical density `ρ=1`: `R_3 ≤ C s^{11/3}` (Corvaja–Zannier);
`R_3 = 6s³ + O(s^{18/5})` (VS-ladder record, 18/5=3.6 < 11/3≈3.667). Both ~s^{2/3}
above the `Cs³` target. No counterexample to `R_3 ≤ Cs³` exists on `μ_s` (BCIKS
2025/2055 conjecture our object as Conjecture 1.12 and find none).

Best average bounds (STARK track): `E_p[T_acc] ≪ min(s⁵/X, s^{49/20} log^{1/5}s)`
(Theorem A.5.2−, MRSS + Thorner–Zaman hybrid); unconditional first moment (m=4)
`E_p[T_acc] ≤ (log2+o(1)) s⁵/X`.

---

## §6. Retraction / correction ledger (the honesty section)

This corpus has a **self-documented ~50% historical retraction rate** on confident
claims; `session_review_2026-07-20.md` records ~12 self-corrections in one 22-commit
session (Track C alone). This section is a first-class part of the record. The
[REFUTED] items are kept explicitly *so they are not re-tried*.

### 6a. Major retractions (mathematical)

| Claim (once asserted) | Verdict | Source |
|---|---|---|
| "√p wall is cleared" (fold-moment route) | **[REFUTED]** — "presented a conjecture-contingent result as settled" | `fold_moment_recursion.md §16.2` |
| Character-route redirect for δ_N | **[REFUTED]** — "the character route is circular" | `fold_moment_recursion.md §16–17` |
| Tower-induction multiplicative step `hstep` | **[REFUTED]** — 12/24 prime counterexamples | `tower_induction_lemma.md §9.1` |
| Tower-induction affine (`C≤1`) | Lean'd but hypothesis `C≤1` **[REFUTED]** (25–30% prize-band primes exceed 1); net **vacuous** | `tower_induction_lemma.md §9–14` |
| `E_ℂ` min-over-6-primes estimator (exponent 3.1) | **[REFUTED]** — 7.7% spread; replaced by exact `E_ℂ=15s³−45s²+40s`, exponent exactly 3 | `char0_E_exact.md` |
| 𝔽_p fiber `X(0)=C(s/d₀,j/d₀)` equality (general) | **[REFUTED / false in general]** — counterexample (32,6,2); only `≥` proved over 𝔽_p | `condensate_findings.md` |
| `Λ_max = condensate = X_{(0,0)}` exactly | **[REFUTED / WITHDRAWN 2026-07-20]** at A≳1 — (24,4): 7>6, (36,4): 11>9; survives only A≪1 | `condensate_rigidity.md` |
| Naive Stepanov on collision conic → O(1) | **[REFUTED]** — ceils at `s^{2/3}` | `targetE_stepanov_ceiling.md` |
| d-th power substitution; moment/concentration; disc-(−3) conic | **[DEAD]** — Weil error cancels density; circular | `targetE_density_aware_attempt.md` |
| Subgroup descent (excess reducible to proper μ_e) | **[REFUTED]** — excess ≥98% in full stratum e=s | `targetE_mechanism_audit.md` |
| Archimedean height-gap argument | **[REFUTED]** — `N(x)≤6^{s/2} ≫ p≈s²` | `targetE_proof_attempt.md` |
| Smallest-odd-factor mechanism | **[REFUTED]** — opposite of predicted (prime s cleanest) | `targetE_mechanism_audit.md` |
| Stickelberger / 𝔭-adic route | **[REFUTED]** — excess is a 𝔭-adic unit | `targetE_stickelberger_route.md` |
| Makarychev–Vyugin Thm 3 on R_3 | **[REFUTED — arity mismatch]** | `targetE_thm3_check.md` |
| `E_3^+(H) ≤ m^{7/2}` premise (fold route) | **[REFUTED]** — measured `≍ s^4`, not `s^{3.5}` | `targetE_fold_LO_litcheck.md` |
| `max_p excess ≍ 4.5 s²`, "powers of two more stable" | **[RETRACTED]** — undersampling; heavy-tailed, grows with window | `targetE_spikes_are_a_tail.md` |
| Excess symmetry-class count `O(1)` | **[REFUTED]** — grows `~n^{0.6}` | `targetE_excess_classes.md` |
| Gas excess-class ratio thin structured set | **[DEAD]** — 0/18 gas classes in `μ_n` or `±η^k` | `targetE_gas_ratio_census.md` |
| P1 "gas ≡ 0 mod s" | **[REFUTED]** — 80,736 explicit counterexamples | `zero_fiber_recursion.md` |
| Route A / Route C / Route D (Layer 2 coset averaging) | **[REFUTED]** — ratio flat, requirement real, no `d^{−1/2}` | `layer2_strategy.md`, `layer2_route_D_audit.md` |
| Layer-2 shortfall is a factor `√d` | **[REFUTED — traced to invented/unsourced]**; real gap is one factor `d` | `layer2_route_D_audit.md` D1 |
| Evans–Greene ₂F₁ linearization of odd-j kernels | **[REFUTED]** | `rank2_cone_vanishing.md §1` |
| (JD-alg) ⇒ loss-free mixing descent | **[BLOCKED / REFUTED as a route]** — (JD-alg) ≠ (JD-mix) | `V_joint_distinctness_attack.md` |
| Distinctness constant `= i·k` | **[REFUTED]** — killed by 4 further test cases | `layer1_ik_distinctness_and_scatter.md` |
| `k=4` "rank exactly 4" reading | **[downgraded]** — Frobenius-trace moments exclude rank 3 but do not establish rank exactly 4 | `layer1_rank_k4_settled.md` |
| `C₀=k²` obstruction to w>2 | **[REFUTED, same-day self-retraction]** | `layer1_ik_sheaf_invariants.md §2b` |
| `G_geom⊇SL_r` violated at (2,3) | **[REFUTED]** — undersampling artifact; lands on SU(3) at p≥16193 | `layer1_ik_moments_recheck.md` |
| `[UNREPRODUCIBLE]` constant `C≈1.35–1.6` | **[REFUTED as evidence]** — source script has zero executable code, never committed | `audit_three_items.md §1` |
| "Priced rung / quenched ceiling" | **[REFUTED as useful]** — dominated by trivial degree bound (self-retracted same section) | `s_census_pricing.md §3` |
| Analytic Weil-style `p^{−δ}` main term | **[REFUTED as stated]** — measured flat, not decaying | `s_census_pricing.md §13` |
| Density-aware Stepanov (drop HBK Lemma 3) | **[DEAD past s^{2/3}]** — `D·A~s^{4/3} ≫ ABC~s` locks the ledger | `targetE_conic_density_aware.md` |
| Crude-bound constant `C~n^{1/3}` deficit | **[REFUTED]** — `C→6` bounded (antipodal condensate); lands on (V) | `targetE_gap_is_logarithmic.md` |
| "Sign-layer CLOSED" | **[OVERSTATED, corrected]** — thin `s^{−0.05}` = MRSS-over-HBK, full-support only, unpublished assembly | `fold_descent.md`, `STATE.md` |
| FKM Prop 1.1 unconditional pairwise application | **[RETRACTED]** — misstated hypothesis; fails "tier 2" by `p^{1/4}`; survives as per-field decidable criterion | `conditioned_Rk_route.md §8` |
| "Seed ⟹ all w=2^j" free-moment induction | **[REFUTED]** — correlated frequencies, not free moment | `conditioned_Rk_route.md §7.3` |
| Fold-tower degree reduction closes the gas | **[STRUCTURALLY BLOCKED]** — fold blind to gas | `stepanov_cube.md` |
| Idea-3 exceptional-set architecture | **[REFUTED]** — exceptional fraction rises with s (0.25→0.73) | `idea3_exceptional_endgame.md` |
| `δ_N^cond ≤ 0` via characters | **[NOT PROVED — wrong object]** | `delta_N_char_attempt.md` |
| S1 shortcut / polylog `‖λ(u)‖_2` upgrade (archimedean) | **[REFUTED, structural]** — Bass columns `‖col‖_2=Θ(√s)` | `multiplace_obstruction.md`, `archimedean_cancellation.md` |
| Sparse-resultant/Sombra height lead (A.5.3.5) | **[REFUTED]** — no factor-s saving | `submission_stark_prime_admissibility.md` |
| Binomial-ratio route to resonance counting | **[REFUTED]** (0/188 at s≤64) | `s_census_pricing.md` / resonance notes |

### 6b. Self-corrections and specialist review

- **Specialist adversarial review of the Layer-1 edifice: net CONFIRMED with
  corrections** — 3 of 4 specialist "findings" were themselves wrong (interpretive,
  not computational) (`specialist_review_layer1.md`).
- **Correction ledger (`objects.md`):** (1) Poisson rate of the degenerate class;
  (2) B4 concentration regime below `(1−ρ)/2`, not above Johnson; (3) subfield-aware
  benchmark replacing refuted top-field-only form (B7); (4) persistent-sector "leader
  zero set" → game form `Z_v=Agr(f_2,v)`; (5) structured branch settled, generic
  half open; (6) cleaning ≠ hardness reduction.
- The DSH polarity, Lam–Leung attribution, and Zhu–Wan/GPP regime-opposition were all
  corrected after external adversarial review (`core_object.md` header).

---

## §7. Attribution: corpus-own [THM] vs imported [CITED]

*(Full bibliographic detail integrated from the citation-extraction pass — see the
merged §7 below. This section separates what the corpus PROVES from what it IMPORTS.)*

### 7a. Corpus's OWN theorems [THM/PROVED/Lean] (novelty claimed)

- Locator correspondence (list = max-fiber, equality) [THEOREM, Lean].
- `R_2 = 2s²−s`; `R_k=D_k` for `k≤w` diagonal exactness [THEOREM, Lean].
- Char-0 converse (E_w(M)=0 ⟹ μ_d-invariant, on 2-powers); `D_3`, `E_ℂ` exact
  closed forms [THEOREM, Lean].
- Fold split identity (48/48); rung identity [THEOREM, Lean]; relative-norm identity.
- Fixed-w tilted-Halász closure `Λ_max ≤ C_{w,ρ}(p^w/s^{3/2})max(1,A)` [PROVED;
  decoupling Lean].
- Layer 1 per-class bound `|F_κ|≤4^κ p^{κ−1/2}` uniform in `d` [THEOREM] — the
  *assembly of* Katz–Tiep + FKM + GKR into a `d`-uniform per-class statement is the
  corpus's contribution.
- `[−1]`-distinctness `𝓕_j ≇ [−1]^*𝓕_j`; diagonal loss-free `[2]`-descent [THEOREM].
- Assembly identity, Jacobi kernel purity, selection rule [THEOREM, Lean selection].
- (JD-alg) algebraic `2^κ`-distinctness of `[2]_*𝒢_J` [THEOREM].
- Interior bound `Λ_max ≤ A + C(w√p+m−1, m)` for `s>w√p` [THEOREM, Lean].
- MCA ladder B1–B10 (B10/B8 novelty [NOT FOUND] in BCIKS/BCHKS/Hab/GG25);
  MDS-coset B11–B22 [THEOREM].
- `E⁺(μ_s)=3s²−3s+24s·V₄` [THEOREM, Lean]; unconditional first moment
  `E_p[T_acc] ≤ (log2+o(1))s⁵/X` [THEOREM]; STARK κ=9/20 hybrid theorem.
- Cone-vanishing Theorems A/B/C/D/D′ (exact `R_∘`, `R_m`; `p≡5 mod 8` / `p≡1 mod 4`)
  [THEOREM].

### 7b. Imported theorems [CITED] — full citations

*AG / monodromy (Layer 1):*
- **Katz–Tiep** — N. M. Katz & P. H. Tiep. Cited in two works: the article *Moments,
  Exponential Sums, and Monodromy Groups* (Forum Math. Sigma, 2021/2025) and the
  monograph *Exponential Sums, Hypergeometric Sheaves, and Monodromy Groups*
  (Princeton UP, 2025). **Thm 10.1.5** (`A−B=1 ⟹ G°_geom=SL_D`), **Rem 10.2.5**
  (infinite for `p>5`), **Thm 2.4.4**, **Thm 10.1.1**, **Thm 10.2.6**, **Def 7.3.1 /
  (0.0.0.1)**. Local PDFs `refs/kt18_141.pdf`, `refs/10325400.pdf`. *Partial-citation
  flag:* an earlier pass cited a nonexistent "kt24 monograph" conflating the two
  titles — corrected 2026-07-19. Used for A0(2).
- **Katz, ESDE** — *Exponential Sums and Differential Equations*, Annals of Math.
  Studies **124**, Princeton UP (1990). **Cor 8.5.3.1** (hypergeometric uniqueness /
  classification; 3rd proof of A0(4)); **Prop 1.8.2** = GKR home; Example 1.8.1.
- **FKM (Fouvry–Kowalski–Michel)** — *A study in sums of products*, Phil. Trans. R.
  Soc. A **373** (2015), doi:10.1098/rsta.2014.0309, arXiv:1405.2293; and *Algebraic
  twists of modular forms and Hecke orbits*, GAFA (2015). **Prop 1.1** (the
  "assembler", `|Σ_t K_1⋯K_{2κ}| ≤ C√p`, `C` a sum of Betti numbers, free of
  character order, conditional on `H²_c=0`); **Thm 2.10** parity; **Def 1.2** special
  involution; **Def 1.3** "normal". Verdict: **[FOUND — closes Layer 1 modulo one
  monodromy computation]** (sweep #16v); **[NOT FOUND]** for Layer 2.
- **GKR = Goursat–Kolchin–Ribet** = **Katz ESDE §1.8 / Prop 1.8.2** (corpus corrects
  an earlier wrong "ESDE 8.11.5").
- **Deligne (Weil II)** — RH/purity `|N(χ)| ≤ B p^{dim W/2}`, uniform in `χ`.
  Underlies every `p^{κ−1/2}` estimate.
- **Weil (1948) / Schmidt, *Equations over Finite Fields*, Ch. II** — 3-point Kummer
  sum `|J| ≤ 2√p` (A0(5)).
- **Laumon**, via Katz, *Travaux de Laumon*, Sém. Bourbaki **691** — stationary phase
  / slope rules for the local invariants. **Rojas-León** — monomial Gauss-sum
  independence. **Evans–Greene** `₂F₁` linearization — **[REFUTED]** in-house.

*Subgroup / additive-combinatorics:*
- **Corvaja–Zannier (2013)** — JEMS **15** (2013) 1927–1942, **Cor 2**; predecessor
  Bombieri–Masser–Zannier, IMRN **20** (1999) 1119–1140. Gives `R_3 ≤ C s^{11/3}`.
  PDF `refs/019-0112.pdf`.
- **García–Voloch (1988)** — J. Number Theory **30** (1988) 345–356; the `4|G|^{2/3}`
  subgroup-curve intersection (the per-conic `s^{2/3}` factor).
- **Mansfield–Mudgal (MM)** — arXiv:2310.02950, QJM (2024): `J_3 ≪ |A|^{4−1/9} =
  |A|^{35/9}` for `A⊆𝔽_p`, `|A| ≪ p^{1/2}`; for `A=μ_s` gives `R_3 ≪ s^{4−1/9}`
  (B2_MM). **Makarychev–Vyugin (MV)** — subgroup points on curves (with García–Voloch
  for the `s^{2/3}`). **Makarychev–Vyugin Thm 3** on `R_3` — **[REFUTED, arity
  mismatch]**.
- **MRSS (Murphy–Rudnev–Shkredov–Shteinikov)** — arXiv:1712.00410 = JTNB **31**
  (2019) 573–602; arXiv Thm 3 / Cor 12 = JTNB Thm 1.4 / Cor 6.1; Thm 6.5 (annulus).
  `E⁺(μ_s) ≪ s^{49/20} log^{1/5}s` for `|Γ| ≤ √p`. [VERIFIED]. **HBK
  (Heath-Brown–Konyagin, 2000)** — `E⁺ ≪ |Γ|^{5/2}`.
- **Thorner–Zaman** (two papers, not to be conflated): PNT-in-AP edge — arXiv:2108.10878,
  Math. Z. (2023), **Thm 1.1** (this is the one for §A APs, `s^{12/5}` edge);
  effective Chebotarev — arXiv:1803.02823, Algebra & Number Theory (2019).

*Coding-theory / prize:*
- **BCIKS** — Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, *Proximity Gaps for RS Codes*,
  ePrint **2020/654**, J. ACM (2023); CA up to Johnson, **Conjecture 8.4** to
  capacity. (The frontier's "Conjecture 1.12" object belongs to BCHKS, below.) The
  updated **BCIKS 2025/2055** finds `Ω(n^{1.99})` exceptions for some RS above Johnson
  but no counterexample on `μ_s`.
- **BCHKS** — Ben-Sasson–Carmon–**Haböck**–Kopparty–Saraf, ePrint **2025/2055** (=
  ECCC TR25-169). **Def 1.11** (admissibility), **Conjecture 1.12** (conjectures our
  exact object; no counterexample on `μ_s`), Thm 1.6/1.9/1.13, §1.4.3 birthday
  experiment.
- **KKH = Krachun–Kazanin–Haböck** — ePrint **2026/782**, *Failure of proximity gaps
  close to capacity*: **Lemma 1** (`p > s^{s/2} ⟹` distinct r-sums `≥ 2^r C(s/2,r)`),
  **Remark 5**; `2^{Ω(1/η)}` close points at `η = Θ(1/log n)` below capacity.
  **Kambiré** — arXiv:2604.09724 (Apr 2026), explicit constants (one cluster).
- **Guruswami–Sudan** [GS99] — poly lists to Johnson, any domain. **BSKR
  (Ben-Sasson–Kopparty–Radhakrishnan, 2010)** — subspace domains blow up just past
  Johnson [VERIFIED full-field; BREAKS as smooth-interior transfer]. **BGM
  (Brakensiek–Gopi–Makam)** — arXiv:2206.05256 (2023), generic RS achieves
  list-decoding capacity over exponentially large fields. **AGL** =
  Alrabiah–Guruswami–Li (STOC 2024).

*Roots-of-unity condensate:*
- **Lam–Leung** — J. Algebra **224** (2000) 91–109 (arXiv:math/9511209); weight of a
  vanishing sum with repetitions = ℕ-combination of prime factors of `m`; `m=2^v` ⟹
  antipodal only. PDF `refs/lam-leung_math-9511209.pdf`.
- **Sivek** — INTEGERS **10** (2010) #A31, 365–368, **Thm 2** (distinct roots;
  `n=2^v` ⟹ even `k` via antipodal pairs).
- **Dias da Silva–Hamidoune** — BLMS **26** (1994) 140–146; spread of `e_1`.
- **Myerson** — Amer. Math. Monthly **93** (1986) 457–459; **Barber** arXiv:2104.15057
  — `f(4,s) = 4 sin²(π/s)`.

*Polarity neighbors (imported to show they break at prize scale):*
- **Zhu–Wan** — arXiv:1101.0289, **Thm 1.1** (`e_1`-fiber asymptotics; nonvacuous only
  `|H| ≳ √q`, vacuous at prize index).
- **Gottig–Pérez–Privitelli (GPP)** — arXiv:2401.06964 (joint-`w` moment SSP on
  diagonal varieties; needs large `D`, breaks on small `μ_{2^v}`).
- **Ferber–Jain–Luh–Samotij** — JLMS **103** (2021), **Thm 1.4** (Halász over 𝔽_p),
  the citable lemma δ_N would reduce to (conditioned energy near random) — [DERIV].

### 7c. Literature-sweep verdicts (one line each; the [NOT FOUND] backbone)

The corpus's numbered sweeps run **#3 through #24** (there are no #1/#2 files; #20–#24
belong to the frontier session and are noted here only for completeness of the
sequence). The pattern: adjacent tools exist (energy bounds, Vinogradov mean values,
Stepanov, monodromy, hypergeometric identities) but **none close the exact quantity at
prize scale** (huge index, smooth `μ_n`, worst-case). Two decisive [NOT FOUND]s:
**FRI-fold ↔ subspace-design** and **subgroup-Vinogradov at `√p`** — so the core is
genuinely novel. Sweep #16v is the one partial FOUND.

- **#3** mixed coset/subset ensembles, ∀f₁/avg-f₂ line-cluster bounds — [NOT FOUND]; matches BREAK on quantifier/domain.
- **#4** restricted RS list decoding on `S⊂μ_n` beyond Johnson — [NOT FOUND]; random-puncturing BREAKS as transfer.
- **#5** list interior/max-fiber `Λ_max`, poly(n)·A in interior band — [NOT FOUND]; KKH/BSKR cover only boundary/full-field.
- **#6** √q-free structure+remainder methods — [NOT FOUND] as closer; Janson conditioning transferable as architecture only.
- **#7** higher-order energies / joint power-sum equidistribution, general w — w=1 transferable; w≥2 [NOT FOUND] (Mudgal 2024 best partial).
- **#8** X₀ joint vanishing of power sums on `μ_s`, w≥2 — [NOT FOUND]; CS loses `p^{w/2}`; Lam–Leung/Sivek close structural term only.
- **#9** multivariate Dickson fiber bounds on `μ_s^k` — [NOT FOUND]; Chou–Mullen–Wassermann full-field single-variable only.
- **#10** Littlewood–Offord sign layer over 𝔽_p — [partial] Halász-𝔽_p only when `R_k` small; uniform/roots-of-unity form [NOT FOUND].
- **#11** condensate counts + joint sign+fold LO — both [NOT FOUND]; bilinear/quadratic LO not applicable.
- **#12** Stepanov/E(A) collision at w=Θ(s) + claim audit — [NOT FOUND] at scale; flags 2 internal claims OVERSTATED (sign-layer, MDS exponent).
- **#13** growing-w monodromy / subgroup Vinogradov / CLT for (V) — [NOT FOUND] in all 6 strands; adds viable OSV partial route.
- **#14** diagonal/lacunary/Jacobi faces of `M_k` — [NOT FOUND] for k>w growing; corrects own first-pass Bourgain verdict.
- **#15** assembly near-orthogonality (hypergeometric/Mellin/Gauss-angle) — [NOT FOUND]; Evans–Greene linearization refuted in-house.
- **#16** coset cancellation for 6-fold twist products — [NOT FOUND] across 5 strands; verdict = FKM+GKR.
- **#16v** FKM Prop 1.1 fit validation — **[FOUND — closes Layer 1 modulo one monodromy computation]**; Layer 2 stays [NOT FOUND].
- **#17** two-condition Stepanov / `μ_s` intersections — line case tight [NOT FOUND to improve]; multi-shift [NOT FOUND to transfer].
- **#18** conditioned signed energy `R_k` of √-root atoms under `Σc=Σc'` — [NOT FOUND]; closest published object treats wrong domain.
- **#19** cross-domain (EC/coding/crypto) sweep for `R_3` 6th moment — [NOT FOUND] any lead beating banked `s^{11/3}`; corroborates joint sign+fold LO as sharpest gap.
- (#20–#24 are frontier-session sweeps; verdicts in RESULTS.md's appendix.)

---

## §8. Lean artifact catalog

*(Per-file theorem names and axioms integrated from the Lean-extraction pass — see
the merged §8 below. Structural facts from `lean_status.md`:)*

**Axiom discipline (`lean_status.md`).** A result is tagged `[LEAN]` only if a
`Proxigap/*.lean` theorem carries it on **the standard three axioms** (`propext`,
`Classical.choice`, `Quot.sound`) with **0 `sorry`**, `#print axioms`-verified. The
**one exception** to three-axiom purity is the *concrete per-field certificates*
(`Cartography.rung4/8/16`, `Instances.F97`, `Instances.KoalaBear`) which use
`native_decide`, adding compiler-trust axioms — the abstract theorems do **not**
depend on these; that is the repo's only trust surface beyond the kernel. A
library-wide grep (2026-07-19, re-confirmed) finds **no `sorry`/`admit`/`axiom`
declarations** anywhere in `Proxigap/*.lean` (the lone "sorry" grep hit is the string
"zero sorry" in an `EnergyIdentity` docstring).

**Root-wiring discipline (`lean_status.md §E`, "ledger drift 2026-07-20").**
`Proxigap.lean` imports only a curated subset (full build ≈3053 jobs, within the RAM
budget); the task's "18 modules outside the default target" corresponds to the
ledger's drift note, which actually counts **28 of 49 modules in `Proxigap/` not
listed anywhere in the ledger** (`Char0Assembly, Char0Count, Char0Fibre,
CharZeroTriples, CosetVanishing, CurveDecoding, CurveDichotomy, D3Assembly,
DiagonalCount, EnergySumset, FibreCount, Interleaving, KKH, ListToMCA, ParameterCard,
Protocol, ProximityGap, SelfInversive, Attack, Basic, Bracket, Challenges, Code,
Interface`, …). `lean_status.md §E` self-discloses it does **not** re-audit those
modules this session — treat their absence as **"unaudited, not unproved."**
Root-wired (audited): `LineDecoding` spine, `TwoTierMCA`, `DepthCollapse`,
`Majorization`, `NewtonBridge`, `DiagonalEnergy`, `PowerSumRigidity`,
`TiltedDecoupling`, `FiberInjective`, `EnergyIdentity`, `Rigidity`. Deliberately
isolated (built + axiom-verified standalone, not root-wired for build hygiene, **not
a weaker guarantee**): `Condensate`, `CondensateCount`, `ConverseBase`, `Converse`,
`InteriorBound`. Root `Proxigap.lean` is SHARED/parallel-edited — not committed by
individual sessions.

**Name corrections (from the Lean-extraction pass).** `vanishing_iff` and
`neg_mem_of_sum_eq_zero` live in **`ConverseBase.lean`**, not `Converse.lean` (which
holds `converse`, `tower`, `step`, `fiber_card`, `g_primitive`). `CondensateCount.lean`
declarations are in namespace `CondCount`. `FoldIdentity.lean` also has the singular
`fold_condition_iff` alongside `fold_conditions_iff`.

**Load-bearing Lean modules (statement level):**

| File | Key theorems | Role |
|---|---|---|
| `Proxigap/Locator.lean` | `locator_eval_eq_zero_iff`, `locator_agreement_eq`, `locator_agreement_card`, `locator_sub_degree_lt`, `agreement_card_le` | locator correspondence (pieces; no single bijection Prop — Z3) |
| `Proxigap/DiagonalEnergy.lean` | `moment_pair_iff`, `card_momentPairs` | `R_2 = 2s²−s` |
| `Proxigap/PowerSumRigidity.lean` | `psum_determines_multiset`, `esymm_eq_of_psum_eq_le`, `newton_multiset` | general-w diagonal exactness |
| `Proxigap/ConverseBase.lean`, `Converse.lean` | `vanishing_iff`, `neg_mem_of_sum_eq_zero`; `step`, `tower`, `converse` | char-0 antipodal baseline |
| `Proxigap/Char0Assembly.lean` | `E_closed_form` | `E_ℂ = 15s³−45s²+40s` |
| `Proxigap/D3Assembly.lean` | `D₃_closed_form` | `D_3 = 6s³−9s²+4s` |
| `Proxigap/CharZeroTriples.lean` | `triple_dichotomy` | char-0 triple dichotomy |
| `Proxigap/CubicPencil.lean` | `pow12_eq_iff` | Vieta/pencil identification (e₁,e₂)≡(Σa,Σa²) |
| `Proxigap/FiberInjective.lean` | `Ew_eq_imp_eq`, `collision_separation` | `m≤w ⟹ Λ_max=1` |
| `Proxigap/FoldIdentity.lean` | `fold_powerSum_of_not_dvd`, `fold_powerSum_dvd`, `fold_conditions_iff` | fold identity / recursive z=0 fibre |
| `Proxigap/SelectionRule.lean` | `sum_monoidHom` | selection rule (m₂, A0(5), FoldIdentity) |
| `Proxigap/EnergyIdentity.lean` | `additiveEnergy_eq_forcedFloor_add_24_mul_s_mul_V₄` | `E⁺ = 3s²−3s+24s·V₄` |
| `Proxigap/TargetEBound.lean` | `card_Sol_le` | `R_3 ≤ 2s⁴` (fixes obstruction location; does not advance Target E) |
| `Proxigap/SumNSq.lean` | `card_pairs_eq_sum_sq` | grouping identity |
| `Proxigap/Rigidity.lean` | `fiber_card_twist`, `Ew_image_smul`, `choose_sq_le` | μ_s-symmetry, Vandermonde core |
| `Proxigap/InteriorBound.lean`, `Majorization.lean`, `NewtonBridge.lean` | `interior_fiber_bound`, `interior_fiber_bound_choose`, `newton_majorization`, `esymm_norm_le_major` | interior bound |
| `Proxigap/Condensate.lean`, `CondensateCount.lean` | `Ew_eq_zero_of_lt_orderOf`, `card_invariant_subsets`, `card_saturated` | 𝔽_p condensate `X(0)≥C(s/d₀,j/d₀)` |
| `Proxigap/TiltedDecoupling.lean` | `fiberCount_mul_le_tiltFiber`, `fiberCount_le_of_tiltFiber_le` | fixed-w decoupling |
| `Proxigap/Layer1Twist.lean` | (algebraic core of A0(4)/(5)) | Layer 1 elementary skeleton |
| `Proxigap/LineDecoding.lean` | B1–B10 (see §4a) | MCA ladder |
| `Proxigap/TwoTier.lean`, `TwoTierCollapse.lean`, `TwoTierMCA.lean` | `twotier_components`, `twotier_collapse`, `poly_basis_decomp`, `twotier_pairAgrees_RS` | B9 |
| `Proxigap/Bracket.lean` | `RSCode_agreement_le` | RS agreement bound |
| `Proxigap/CurveDichotomy.lean` | `curve_dichotomy` | curve pointwise dichotomy |
| `Proxigap/Rung.lean` | `rung_agr`, `rung_agr_evenWord_evenSector` | rung identity (standalone) |
| `Proxigap/TowerInduction.lean`, `TowerStepInterface.lean` | `tower_excess_affine`, `tower_excess_affine_log`; `excess_le_of_liftingStep` | tower route (vacuous / conditional, standalone) |

**Deep AG content is NOT Lean-formalizable** with current Mathlib (no Weil-bound /
ℓ-adic sheaf machinery) — confirmed by grep. So Layer 1's monodromy content, the
Katz–Tiep import, FKM, and Layer 2 have **no Lean** and are paper-level [THEOREM]/
[CITED] only.

### 8b. The foundational / protocol Lean layer (earliest modules)

Beyond the recent load-bearing modules above, the corpus carries an earlier
protocol/coding Lean layer (commits `f664fd7`…`d034896`, the 680-formalization
scaffold). These are genuine [THEOREM]s underpinning the problem setup:

| File | Key theorems | Role |
|---|---|---|
| `Proxigap/Johnson.lean` | `johnson_card_bound`, `johnson_listBound` (also `agreeQ_eq_sum`, `interQ_eq_sum`) | the Johnson list bound (below-Johnson poly baseline) |
| `Proxigap/Bracket.lean` | `RSCode_agreement_le`, `RSCode_relDist_ge`, `johnson_RS_listBound` | RS agreement / min-distance / Johnson envelope |
| `Proxigap/ProximityGap.lean` | `relDist_triangle`, `listSize_le_one_RS_uniqueDecode`, `RSEnc_injective`, `pairCloseTo_two_mul_of_two_folds` | proximity-gap / unique-decoding scaffolding |
| `Proxigap/Moments.lean` | `sum_listCount`, `sum_listCount_sq`, `card_nonemptyList_le` | list-size partition function + moments (annealed core), Paley–Zygmund 2nd moment |
| `Proxigap/Code.lean` | `RSCode`, `IsSmoothDomain`, `interleave` (defs) | code / smooth-domain definitions |
| `Proxigap/Attack.lean` | `card_double_kernel_mul_le`, `exists_large_image`, `winning_set_lower_bound` | list-decoding LOWER bounds (Lemma C.5 engine, common-sum case) |
| `Proxigap/Protocol.lean` | `batchSoundnessGE_of_line`, `caBadFrac_ge_one_forall`, `le_winningFrac` | protocol soundness; certified break of Construction 6.9 (soundness error 1 over F97) |
| `Proxigap/Cartography.lean` | `proved`, `rung4/8/16` | certified near-capacity list-decoding envelope over F193/F97 (uses `native_decide`) |
| `Proxigap/KKH.lean` | `vanishing_monic`, `vanishing_coeff_card`, `vanishing_eval_eq_zero_iff`, … | KKH vanishing-polynomial / antipodal machinery (Cor C.6/C.7, `3^{s/2}` subset-sum law) |
| `Proxigap/DepthCollapse.lean` | `depth_collapse` (root-wired) | fold depth-collapse |
| `Proxigap/ListToMCA.lean` | `gyxk*` lemmas | list→MCA scaffold |
| `Proxigap/CurveDecoding.lean` | (GGSW curve-decoding defs) | curve-decoding definitional scaffold |

Corollary C.6/C.7 (antipodal families, the exact `3^{s/2}` distinct-subset-sum law),
the RS minimum-distance / worst-case combinatorial Johnson lower envelope for `δ*`,
and the identification of the upper envelope `Θ(1/log|F|)` as the list-decoding-
capacity gap are all [THEOREM, Lean] from this layer.

---

## §9. What could not be verified / internal inconsistencies

The corpus's own master inconsistency list (RESULTS.md Z1–Z15) records
documentation drift, not new math. The ones a paper citation must respect:

- **Z1.** B2⁺ tagged `[PROPOSED]` at line ~390 of `bridging_lemma.md` and
  `[THEOREM]` at line ~904 of the same file; Lean confirms [THEOREM] (ground truth
  clear, file uncleaned).
- **Z3.** Locator "[THEOREM, Lean]" rests on component lemmas composing; **no single
  named Lean theorem states the full bijection as one Prop** (I could not confirm one
  exists).
- **Z4.** Fixed-w constant: `kernel_synthesis.md` still headlines `p^w/s`;
  `fixed_w_constants.md` sharpens to `p^w/s^{3/2}` (adopted here).
- **Z5 / Z10.** `condensate_rigidity.md` and `condensate_measurement.md` retain stale
  pre-retraction tables/headlines below their own withdrawal boxes (𝔽_p equality is
  false in general).
- **Z6.** Target-E "best current bound" disagreement: `s^{11/3}` (handoff,
  corvaja_zannier, max_reachable) vs `s^{18/5}` (s185_theorem_closures — the better
  record). Corpus's internal notes disagree on which is authoritative; **this
  document adopts `s^{18/5}` as current** but flags the unresolved disagreement.
- **Z8.** Track C's Layer 2 additive object and Track D's conditioned-`R_k`/δ_N
  object both reduce to `P(t)=Σ_{a∈μ_n}e_p(t₁a+t₂a²)` at w=2, but no note states
  outright "these are the same open lemma."
- **Z9.** The ~50% retraction rate is corroborated, not merely inferred.
- **Z12.** Theorem D leaves `p≡1 mod 8` [OPEN]; Theorem D′ closes it one day later —
  citing D's status table alone gives a stale [OPEN].

**Commit-boundary check (done).** A full scan of the 565-commit history confirms the
pre-session / frontier boundary: this document's endpoint is commit **`4d331a3`**
("Docs: consolidate session-2 results + Layer-2 frontier handoff", which created
`handoff_2026-07-20_layer2_frontier.md`); the **frontier session begins at `7087fd6`**
("Layer-2 frontier: FP face corrected [THM]…") and runs through `8ccd651`
(fold-EC scheme), covering OSV/annulus/signed/connected/κ₆/w-induction/Thm-L/
CharZeroVacuity/lit-sweeps-#20–24 — all correctly **excluded** here. The scan
surfaced the earlier foundational Lean layer (§8b), the δ_N finiteness theorem
(§3.2), and the exact collision conic (§3.8), all now integrated.

**Items I flag as needing the reader's care (not independently re-derived here):**
the exact Katz–Tiep theorem number and the FKM proposition hypotheses are quoted
from the corpus's own reading notes, not re-checked against the primary sources
(the corpus itself corrected a "kt24 monograph" conflation, and `M1_goursat_2kappa.md`
self-flags its FKM normalization hypotheses as unverified gaps); the `s^{18/5}` vs
`s^{11/3}` authority question is unresolved in-repo (Z6); the module-count figure is
the ledger's own "28 of 49 unlisted" drift note (the task's "18" is an
under-count), and the 0-sorry / three-axiom claims are the corpus's self-report
(`lean_status.md` discloses it does not re-audit most modules — "unaudited, not
unproved"); the `native_decide` per-field certificates are the only trust surface
beyond the kernel. None of these were independently machine-re-verified for this
document.

---

## §10. The single open core (one paragraph, for the paper's problem statement)

Everything above surrounds one statement. **Prove any one of:** (additive)
`R_3 = Σ_{u,v} N(u,v)² ≤ C s³` for `μ_s = μ_{2^v}`, `s ≈ √p`, worst case over `p`;
(spectral) the third central moment `E[(|P|²−s)³] ≤ C s³` for
`P(t,u) = Σ_{a∈μ_s} e_p(ta+ua²)`, equivalently `|P|/√s → complex Gaussian`;
(monodromy / Layer 2) `|Σ_{non-paired} F_κ| ≤ d^4 p^{7/2}`, i.e. the frame potential
`Σ_{J,J'} |⟨C3_J, C3_{J'}⟩|²` is near-diagonal — a **large sieve over the tensor
family `{𝓖_J = 𝓕_{j1}⊗𝓕_{j2}⊗𝓕_{j3}}`, uniform in `d` at critical density `√p`,
where the family size scales with the conductor**; or (descent) loss-free
`[2]`-descent of the `2^κ` cross-`J` pieces of `[2]_*𝓖_J`. All four are the same
critical-density (`ρ=1`) statement; the core **shares Bourgain's Problem 5 wall but
is not proven equal to it**. The target is almost certainly TRUE (measured
`R_3/s³ → 6⁻`, excess ≤ 0.3s³ worst / = 0 at most primes, to `s=512`; no
counterexample on `μ_s`; BCIKS conjecture it), so the task is proof, not discovery —
but it is a genuine research-frontier open problem, and no banked or external tool
crosses the large-sieve wall. This is where the 2026-07-20 Layer-2 frontier session
begins.
