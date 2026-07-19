# The plan: (V) and the FRI program around it

*2026-07-19. Operative plan derived from [`properties_of_V.md`](properties_of_V.md)
(18 properties, tagged). Two tracks that do not block each other: **Track A**
attacks (V) itself along the one route the properties leave open; **Track B**
certifies FRI without (V), consuming only proven pieces. A property number
`(Pn)` cites the properties note.*

## Premises (what the properties fix about any plan)

- **No single-sum method can work** (P3): only equidistribution-across-ξ routes
  are admissible. Do not revisit Weil/character/circle/Stepanov single-sum
  attacks — sweeps #5–#13 and P3 close them.
- **No constant-chasing**: every proven bound is floored by the same wall
  (P15); effort spent sharpening constants cannot move the AMBER band.
- **The analytic layer may stay factorization-blind** (P14): the 2-power
  structure enters only through the condensate count, which is already proven
  combinatorics. Geometry does not need to know `s = 2^v`.
- **Only one stratum is hard** (P1): everything below `k = w+1` is
  machine-checked orthogonality. The plan targets the seed stratum plus a
  propagation mechanism — never per-`k` estimates (P18).

## Track A — prove (V)

**A0 (NEW HEAD after sweep #16 validation, `notes/lit_sweep16_validation_fkm_fit.md`):
the H²-vanishing / monodromy computation.** FKM Prop 1.1 (verbatim fit,
conductor-only constants, verified from source) reduces **Layer 1 for all
classes, d-uniformly** to one statement: for non-paired tuples,
`H²_c(𝔸¹, 𝓕_{j₁}⊗𝓕_{j₂}⊗𝓕_{j₃}⊗D(𝓕_{j'₁})⊗D(𝓕_{j'₂})⊗D(𝓕_{j'₃})) = 0` —
a GKR computation for the family `{𝓕_j}` (rank-2 Kummer-twisted
quadratic-phase FT sheaves; identify geometric monodromy, expect SL₂/GL₂-big
generically; peel abelian slots via the proven closed forms; the conjugation
relation is a special involution in FKM's own bookkeeping). Thms 1/2/D/D′ =
verified base cases. **Layer 2** (coset sum, `∼d^5` tuples) remains the open
equidistribution ask (sweep #16: [NOT FOUND] all strands; best precedent
Katz Witt II) — the outreach centerpiece.

**A1. Formulate and circulate the joint Larsen problem.** [formulation DONE
2026-07-19 — `monodromy_w2_problem.md` now carries the sharpened two-part
Problem box (equidistribution + joint Larsen alternative with the selection
rule and HD product as exact constraints), the Jacobi/diagonal-system third
face, and a verification-data table incl. the `d = 2` Salié control row.
REMAINING: the outreach itself (user-gated — email/MO post drafts on request).]
Sharpest known form of the gap (P2 + P18): a Larsen-alternative for the
*interference family* `{T_j}` — moments of `P = (1/d)Σ_j T_j` in terms of the
joint monodromy of the twist family, with the elementary inputs (`R₂ = 2s²−s`
Lean'd; selection rule P4; measured `M₄ → 2`) as the verification data. Update
`monodromy_w2_problem.md`'s Problem box to this form; send to the sweep-#13
expert list (Sawin, Kowalski/Fresán/Forey, Katz, Tiep first — this is exactly
their machinery's frontier). Deliverable: the sharpened problem statement +
outreach. *Kill criterion: an expert exhibits a known obstruction to any joint
Larsen statement — then fall back to A2 as a standalone.*

**A2. The seed-stratum weight computation.** [the load-bearing math]
Compute the Kummer-twisted `H_c` of the `k = w+1` matching variety at `w = 2`
and show its twist-isotypic weights are ≤ 5 — reproducing the measured
`p^{5/2}` (P8). Controls: the paired classes must come out at their known
scales (P4); the `d = 2` specialization must degenerate to the Salié law
(P9) — the dictionary's end-to-end check. This is finite and decidable (P16).
*Dual outcome (audit arm): a component at `p³` exhibits an accidental family —
report as a smooth-domain attack construction, field-uniform (P16). Either
outcome is a publishable result.*

**A2′. The diagonal-system / Jacobi route (brainstorm round 2).** [may make A2
executable] `μ_s = (𝔽_p^×)^d` turns (V) into a mean-value statement for
systems of diagonal equations with exponents `d·{1,…,w}` (identity VERIFIED to
the integer; `notes/brainstorm_diagonal_jacobi.md` I). Weil's Jacobi-sum
evaluation then gives `R_k` a closed form, and the twist-isotypic weights
become Stickelberger/Gross–Koblitz/Adolphson–Sperber **digit computations** —
potentially reducing A2 to a Sage script (`jacobi_weights_w2.py`) with the
measured `p^{5/2}` and the Salié `d=2` anomaly as integer-exact checks.
Gate: lit sweep #14 (strands 1–4) to see what the diagonal-systems and
Newton-polygon literature already has — NO prior sweep searched this face.
**FIRST A2′ STEP EXECUTED (2026-07-19, `experiments/frobenius_weight_test.py`):
the Frobenius `r=2` eigenvalue test** — same twisted object, traces over
`𝔽_{p²}` (weights separate exactly; hidden weight-6 components amplify at
`r=2`). AUDIT OUTCOME = CERTIFICATE: max non-paired `exponent_2 = 2.58` at
both generic domains (d=5, d=9), every class `< 2.9`; paired classes
quantized at exactly `3.00`/`4.00` (integer weights); Salié control separates
(2.15); two classes with deep `r=1` phase cancellation revealed at `2.18` —
proving the r=1 regression alone was insufficient and is now corroborated by
a cancellation-proof method. Remaining A2′: the symbolic Jacobi/Stickelberger
decomposition (digit-sum form of these measured weights).
**A2′ SYMBOLIC LAYER DONE at kernel level (2026-07-19,
`notes/jacobi_kernel_w2.md` + `experiments/jacobi_kernel_w2.py`):**
(i) quasi-homogeneity collapses the ξ-plane to a line [THM]; (ii) **Mellin of
the dense kernel = `g(ρ^jχ²)·g(χ̄)`** — a product of two Gauss sums, the
kernel-level Jacobi decomposition [THM, verified 1e−12], with kernel purity
(`|M| = p` generically) and the Salié mechanism located; (iii) Stickelberger
makes the kernel's `p`-adic spectrum an explicit **digit sum** [classical
corollary]; (iv) dense collapse renders every k=3 moment `O(p²)` [THM] —
large-`p` sweep: max non-paired exponent **2.698 → 2.655 → 2.599** at
`p = 257/1009/4093`, monotone down, fitting `2.5 + log_p C`, `C ≈ 2–3`:
weight 5 with bounded multiplicity, third independent confirmation. The OPEN
remainder of A2′ is the **moment assembly**: the balanced character-tuple sum
of twelve Gauss-sum monomials must exhibit √-cancellation — (V) restated in
the Jacobi calculus, now over an explicit finite alphabet with digit-sum
valuations.
**ASSEMBLY LAYER STRUCTURED (2026-07-19, `notes/moment_assembly_w2.md` +
`experiments/moment_assembly_w2.py`):** exact identity
`F₃^dense = ⟨C3_J, C3_{J'}⟩/(p²(p−1)⁴)` with `C3_J` the triple Mellin
convolution of kernel spectra [THM, verified 3 ways to 1e−13]. Corollaries:
paired classes are NORMS (exp 3 structural; `C_paired = √(p−1)` exactly,
measured to 3 digits); Cauchy–Schwarz is the exponent-3 barrier; **(V) at
k=3 ⇔ distinct twisted convolution spectra are near-orthogonal (`√(p−1)`
below C–S)** — the final form, inside Katz's Mellin-convolution framework
(closes the loop with the FKM joint-independence formulation). Measured:
all non-paired `C ≤ 3` at `p ≤ 4093`, dominant classes flat, degenerate
strata ≤ 5%, no common phase direction; the one upward-sloping class is
recovery-from-deep-cancellation (same class the r=2 test flagged), still
`C < 1`. **FIRST CLASS PROVED** (`notes/first_class_theorem.md`): `d=4`,
`(0,0,0)` vs `(0,2,2)` — HD duplication → rank-1 + exact Jacobi collapse +
spectral C–S + `T_2` 4th moment. Frontier: odd-`j` rank-2 obstruction.
**A2 DOOR PROBE (2026-07-19, `notes/a2_door_digit_weights.md`):** hoped-for
Stickelberger digit-sum shortcut to uniform-in-`d` assembly weights
**REFUTED** — per-term Gauss count `maxN=12` for both paired and non-paired
at all tested `d` (including `d∼√p`). Weight 5 lives in oscillatory
cancellation across characters, not in digit drops. BFZ remains valid for
*single-sum* HS slopes only. Residual A2 = geometry of the convolution /
matching sheaf with `d` tracked (parallel to A1).

**Tannakian identify step (2026-07-19, `notes/tannakian_assembly_identify.md`):**
assembly object named — `G_J = F_{j1}⊗F_{j2}⊗F_{j3}` on `G_m` with
`Trace=T_J=∏T_{j_i}`, Mellin `=C3_J`. (Correction: assembly = **tensor** of
kernels, not mid-convolution of three `F_j`.) Checklist I1 **DONE**; I2–I4
(irreducibility, non-isomorphism, sharp rate, uniform in `d`) **OPEN**.
I3 probe: non-paired spectra have relative `ℓ²` gap `≳1` and cosine at
`n^{-1/2}` scale (`experiments/tannakian_identify_probe.py`). Primers updated
(`primer_monodromy_mellin_V.md` §§4.3–4.5).

**Boneh path formalized (2026-07-19):** core conjecture **(G)**
(`notes/core_problem_gram.md`); prize wiring `notes/boneh_to_gram.md`
(lemmas B0–B6). Targets filed: A3, B4 (+ empirics), B5, mini-B5.

**(G) PROVED uniform in `d` (2026-07-19):** `notes/theorem_G_tame.md`.
**B2 honesty:** Door A refuted. Live routes packaged in `notes/live_routes_B2.md`
(character-sum \(J_3(\mu_s)\), joint Larsen, poly-slack schema; fixed-\(w\) Halász
is \(R_2\)-only). B2_MM / B2_weak [THM].
Frame: `notes/program_frame_680_G.md`; core: `notes/core_problem_gram.md`.

**GATE (sweep #15 + follow-up):** Evans–Greene **REFUTED** as rank-1
linearization. Fixed-`d` class theorems remain specializations of (G).
Open prize gap after (G): **B2_assemble** + A3 + Vinogradov→list.

**GATE RESULT (sweep #14, audited, 2026-07-19): partially built.** The
single-sum p-adic layer exists — Blache–Férard–Zhu (MRL 15, arXiv:0706.2340)
give Hodge–Stickelberger slopes for exactly our composed phase `P(x^d)`
(fixed `w`, generic coefficients); Cochrane–Pinner's `M` IS our full-field
`M_w` with AP exponents as their Example 3.1 (`M ∼ (∏ jd)·p^w`, diagonal-
dominated); Bourgain's Mordell applies pointwise at fixed `w`, `d ∼ √p`.
**The `k = w+1` moment-level weight computation is [NOT FOUND]** — A2′ is
novel work built on BFZ+Gross–Koblitz infrastructure, not a pre-built recipe.
Also [NOT FOUND]: HD product for the `d → 2d` fold of lacunary families
(idea V is unclaimed), and any conditional-on-structured-list FRI soundness
(B6 unclaimed; LPC "list" is a name collision). Experts: Cochrane/Pinner,
Shparlinski (+Rudnick/Garaev), Zhu/Wan/Blache.

**A3. Propagation `k = w+1 → all k`.** [conditional on A1 or A2]
Via the identified monodromy group (Deligne equidistribution gives all moments
at once — P18's leverage), or, failing identification, via the perturbation
smallness (P11: the jointness deviation is 2–5% of `R₃` — quantify its decay
in `p` and feed the tilted-Halász assembler, which needs only
`R_k ≤ poly(D_k+N_k)`, not exact Gaussianity).

**A4. `w`-uniformity (the prize regime `w = Θ(s)`).** [last; hardest]
Only after A2 fixes the per-`w` mechanism. The known obstruction is complexity
growth `poly(w)^{O(k)}` (sweep #13, Strand 1 [NOT FOUND]); the hope is that
the A2 pattern (one deficient cohomological degree) is `w`-stable even when
rank/Swan grow. Do not start here.

## Track B — certify FRI without (V)

**B1. M1: the gas-half per-round theorem.** [DONE 2026-07-19 —
`notes/m1_gas_half_theorem.md` + `verify_m1_gas_half.py`.] Gas half proved
(bad-γ ≤ N_t·n_live/((t−θn/2)q), hypothesis only on cluster codewords, N_t
an explicit consumed input); near-even wing proved with transfer constant
`4w/n` verified EXACTLY sharp; M1a 0/720 violations, bound nearly tight
(1.3–2.7×). Bonus finding: natural error models NEVER populate the sandwich
(0/200) — the middle band requires deliberate construction, which is
depth-collapse-visible. Follow-on: Lean the two theorems (short; the
dichotomy is `curve_dichotomy`-shaped).

**B2. Lean the depth-collapse theorem.** [DONE 2026-07-19]
`Proxigap/DepthCollapse.lean` (root-wired, full build 3049 jobs, std axioms,
0 sorry, warning-clean): `fold` (coefficient-level FRI fold), `fold_coeff`,
`fold_eval` (the denominator-cleared protocol identity
`(P(x)+P(−x))x + γ(P(x)−P(−x)) = 2x·(fold γ P)(x²)`, valid at x=0),
`fold_natDegree_le`, and **`depth_collapse`**: for `4 ∣ m`, `deg T < m`, the
twice-folded `X^m + T` differs across any two challenge pairs by degree
`< m/4` — the detector's core, machine-checked over any field.

**B3. Detector robustness.** [experiment]
The deployed statistic needs exact-zero → near-zero thresholding: measure the
fold-variance distribution of contaminated fiber words vs generic words as a
function of contamination weight; pick θ with measured false-positive/negative
rates. Extends `tower_detector.py`. Include the P13 regime gate: the detector
is only claimed (and only needed) at `A ≲ 1`.

**B4. Per-field certificates (linter mode 3).** [tooling]
Wire the gas-emptiness census + the audit outcome of A2 (when it lands) into
`linter/stark_lint.py`, upgrading AMBER to per-field conditional
certificates. Independent of A-track progress except A2's audit bit.

**B5. Circulation.** [ongoing]
`open_problem.md` + `monodromy_w2_problem.md` (after A1's sharpening) to the
680 authors / MathOverflow / direct mail; `notes/stark_playbook.md` +
`cover_note.md` STARK reading order are the practitioner-facing surface.

**B6. OOD + rigidity conditional soundness.** [new; brainstorm round 2, III]
State and prove: *if lists beyond gas reach are deg-≤m-coset-carried
(rigidity), then STIR/WHIR-style OOD sampling gives full soundness with the
union bound over the proven-poly condensate only.* Upgrades the detector
program from passive flagging to a soundness proof conditioned on one named
conjecture — the cleanest protocol consumption of the rigidity work. Toy-scale
first (extends B1's framework).

## Sequencing and dependencies

```
A1 (formulate+circulate) ──→ A3 (via monodromy)
A2 (seed weight comp) ─────→ A3 (via perturbation) ──→ A4 (w-uniform = prize)
        └── audit bit ──→ B4
B1 (M1 write-up) ── independent
B2 (Lean depth-collapse) ── independent, short — do first
B3 (robustness) ── after B2
B5 ── after A1
```

Recommended order of actual work: **sweep #14 (gates A2′) → B2 → A1 → B1 →
A2′/B3 in parallel → B6 → B4 → A3 → A4.** B2 and A1 are days; B1 is a
week-scale write-up; A2′ (if the sweep confirms the Jacobi/Newton-polygon
shape) turns A2 from expert-gated mathematics into a script; A2 proper remains
the fallback if A2′'s decomposition is blocked.

## Kill / pivot criteria

- A2 finds a `p³` component → (V) is FALSE for that stratum: pivot the whole
  A-track to characterizing the accidental family (it becomes the attack
  paper), and B-track's detector must be re-tested against it.
- B3 finds generic words inside the near-zero variance band at deployable
  thresholds → the depth-collapse detector is not deployable as a binary
  test; retreat to the enumerative (Sivek-list) side-check.
- Any new ePrint proving list bounds above Johnson on smooth domains →
  re-run the sweep-#13 strand-6 assessment before continuing either track.

## What NOT to do (standing, from the properties)

Single-sum bounds (P3); constant-sharpening against the wall (P15);
factorization-aware analytic machinery (P14 — unnecessary); per-`k` estimate
ladders (P18 — the leverage is one classification, not many bounds); detector
claims outside `A ≲ 1` (P13); treating `X_{(0,0)}` as the argmax in sector
analyses (P12 — argmax is the largest structured sector).
