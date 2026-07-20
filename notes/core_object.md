# The core object (canonical statement, post-review)

*2026-07-18. Corrected after external adversarial review (accepted: DSH
polarity, Lam–Leung attribution, Zhu–Wan neighbor, language hedges,
kernel-equivalence demand). Citation flags per repo discipline.*

## Object and formula

Via the interpolation/Prony bijection, the list face of the prize is the
**quantitative max-fiber problem for truncated elementary-symmetric maps
on subsets of the 2-power multiplicative subgroup**:
\[
E_w:\ \{M\subset\mu_n:\ |M|=m\}\to\mathbb F_p^w,\quad
M\mapsto(e_1(M),\dots,e_w(M)),\qquad w=m-k,
\]
\[
\Lambda_{\max}(m)=\max_{z}\bigl|E_w^{-1}(z)\bigr|,\qquad
\delta^*(\varepsilon^*)=\sup\{1-m/n:\ \Lambda_{\max}(m)\le\varepsilon^*q\}.
\]
By Newton–Girard, \((e_1,\dots,e_w)\leftrightarrow(p_1,\dots,p_w)\) **whenever
\(1,\dots,w\) are invertible** (char \(0\) or char \(>w\); here \(p>w\), so it
holds): truncated power sums (Weyl-type sums over \(m\)-sets), *not* "incomplete
character sums" in the analytic sense.

*(Characteristic hypothesis added 2026-07-19. It was previously omitted here,
uniquely in the corpus — everywhere else the condition is stated. The
\(p\Rightarrow e\) direction genuinely needs it and is machine-checked with
exactly this hypothesis as `Proxigap.esymm_eq_of_psum_eq_le`
(`Proxigap/PowerSumRigidity.lean`); the \(e\Rightarrow p\) direction is
unconditional.)*

## Polarity map (who studies what)

- **Spread (image) lower bounds** — Dias da Silva–Hamidoune, *Bull.
  London Math. Soc.* **26** (1994) 140–146 [VERIFIED: venue by two
  independent reviews; statement classical:
  \(|h^{\wedge}A|\ge\min(p,\,h(|A|-h)+1)\)], Alon–Nathanson–Ruzsa,
  Károlyi. Spread lower-bounds the image; by pigeonhole it controls the
  **average** fiber. The unsafe side's prefix floors use
  symmetric-function prefixes in the *same spirit* (pigeonhole over the
  image) — not a literal DSH application. Spread says nothing about the
  **max** fiber, which is the safe side; "joint DSH" is not a posed
  problem in the literature.
- **\(e_1\)-fiber counting on multiplicative subgroups** — Zhu–Wan,
  *An asymptotic formula for counting subset sums over subgroups of
  finite fields*, arXiv:1101.0289 [VERIFIED: paper + object (k-subsets
  of multiplicative \(H\) with prescribed sum, Li–Wan sieve); the
  precise Thm 1.1 error term and small-index hypothesis remain
  [PLAUSIBLE, PDF check pending]]. Regime-opposite to the prize (their
  asymptotics need large \(H\)/small index; \(\mu_{2^v}\) has huge
  index). Same question shape at \(w=1\); no transferable theorem.
- **Joint-\(w\) neighbor** — Gottig–Pérez–Privitelli, *An approach to
  the moments subset sum problem through systems of diagonal equations
  over finite fields*, arXiv:2401.06964 [VERIFIED: abstract — counts
  \(k\)-subsets \(S\subset D\subseteq\mathbb F_q\) with prescribed
  power sums \(\sum_{a\in S}a^i=b_i\), \(i\le m\); algebraic-geometry
  point counts on diagonal varieties]. Newton-equivalent to fibers of
  \(E_w\). Regime: their estimates live where \(D\) is large in
  \(\mathbb F_q\) [PLAUSIBLE, pending paper]; the small-\(\mu_{2^v}\)
  joint-\(w\) case remains untouched. **[NOT FOUND as a transferable
  prize theorem; VERIFIED as the nearest joint-\(w\) relative.]**
- **Bracket (published):** Guruswami–Sudan (poly lists to Johnson, any
  domain); Ben-Sasson–Kopparty–Radhakrishnan (subspace domains blow up
  above Johnson); Brakensiek–Gopi–Makam, arXiv:2206.05256 [VERIFIED:
  abstract — generic/random RS over exponentially large fields achieve
  list-decoding capacity, resolving Shangguan–Tamo]. Smooth
  multiplicative domains are the open middle case.

## Two-fluid formula [CONJ as a law; identity at the energy layer]

\[
\Lambda_{\max}(m)\;=\;\mathrm{Cond}(n,m,w)\;+\;\mathrm{Gas},
\]
- **Cond**: characteristic-zero relations. Attribution now verified:
  **Lam–Leung** (J. Algebra 224 (2000)) — which *weights* admit
  vanishing sums *with repetitions*; **Sivek**, *On vanishing sums of
  distinct roots of unity*, INTEGERS **10** (2010) #A31, 365–368
  [VERIFIED: PDF read — Thm 2: \(n\) is \(k\)-balancing iff both
  \(k\) and \(n-k\in\mathbb Np_1+\dots+\mathbb Np_r\)] — the
  **distinct**-roots case, which is what our subsets are; structural
  decomposition lineage: Mann (Mathematika 1965), Conway–Jones (Acta
  Arith. 30 (1976)), Rédei–de Bruijn–Schoenberg. For \(2\)-powers the
  condensate is antipodal. \(p\)-independent tower combinatorics;
  predicts \(\delta^*=1-\rho-c/\log n\) — **predicted closed form, not
  delivered by the proved rungs**.
- **Gas**: \(p\)-specific excess. Floor: Barber (\(f(4,n)=4\sin^2\pi/n\))
  [verified digit-exact]. Averages: MRSS subgroup energy + Thorner–Zaman
  (our \(\kappa=9/20\) theorem). Structure: resonances = short Bass-unit
  words [FACT-C census]. These give **average** control; quenched
  max-fiber negligibility is *not* in these papers — it is the kernel.

## The proved rungs (with review hedges)

1. Lists \(=\) fibers of \(E_w\) [exact, elementary].
2. Energy-layer two-fluid identity [Lean, 0 sorry].
3. Gas average theorems [proved; average ≠ quenched — hedge explicit].
4. Dyadic self-similarity: the rung identity
   \(\mathrm{agr}_n=2\,\mathrm{agr}^{(2)}+S\) [THEOREM, member-verified;
   "renormalization fixed point" language retired — the identity is the
   claim].
5. **Kernel [OPEN]**: uniform quantitative max-fiber control beyond the
   condensate. Two formulations in use — (i) joint-\(E_w\) fiber bound;
   (ii) word-uniform subcritical \(S\)-bound (\(g\)-scale twisted
   collisions on fiber words) — equivalence now **proved as a lemma**
   (`rung_theorem.md`, kernel-equivalence lemma [DERIV]): B\(\Rightarrow\)A
   by rung induction (the direction the prize needs); A\(\Rightarrow\)B
   only up to a low-agreement window, so the kernel's minimal usable form
   is the S-form, confined to the window \([g{+}2, g{+}2{+}2(m_1{-}1)]\)
   where no degree/dimension argument applies.

6. **Track A analytic seed (2026-07-19).** Twist Gram **(G)** — near-
   orthonormality of \(T_J=\prod_i f_{j_i}\) uniform in \(d\) — is
   **[THM]** (`theorem_G_tame.md`). This yields sharp \(R_3\) only for
   \(d\le p^{1/4-\varepsilon}\) (B2_weak); Mudgal–Mansfield give
   \(R_3\ll s^{4-1/9}\) (B2_MM). Prize-scale \(R_3=(1+o(1))(D_3+N_3)\) at
   \(s\sim\sqrt p\) remains **[OPEN]** and is ordinary subgroup Vinogradov
   (not a Deligne corollary of (G); `prove_B2_assemble.md`). Live routes:
   `live_routes_B2.md`. Fixed-\(w\) Halász list bound is already settled
   (`open_problem.md`; needs only \(R_2\)); the kernel for \(w=\Theta(s)\)
   still needs higher \(R_k\). Frame: `program_frame_680_G.md`.

## One-sentence closer (corrected)

The list face of the prize is the max-fiber problem for truncated
elementary-symmetric maps \(E_w\) on \(m\)-subsets of
\(\mu_{2^v}\subset\mathbb F_p^\times\) — dual in spirit to
Dias da Silva–Hamidoune (spread of \(e_1\)), studied asymptotically for
large subgroups by Zhu–Wan, open for small 2-power domains at joint
\(w\); empirically and at the energy layer the fibers split as a
Rédei–de Bruijn–Schoenberg/Lam–Leung condensate plus a dilute,
energy-controlled gas, and the remaining theorem is a uniform
quantitative bound on that max fiber (equivalently, after the dyadic
rung, a \(g\)-scale \(S\)-collision bound on fiber words), which no
peer-reviewed result currently supplies in the prize regime.


## Properties of the smooth-domain code, and the complete approach catalog (session synthesis, 2026-07-20)

*Consolidates the 2026-07-20 session. Each entry carries an honest status; this
corpus has a ~50% retraction history, so `[MEASURED]`/`[DERIV]` are exactly that.*

### A. What the smooth-domain RS code IS (its distinguishing properties)

`𝒞 = RS[𝔽_p, μ_s, k]`, evaluation set the 2-power multiplicative subgroup
`μ_s = μ_{2^v} ⊂ 𝔽_p^×`, `n=s=2^v`, FFT/FRI-native. Its properties, sharpened this
session against the four 2026 papers (`lit_2026_proximity_papers.md`):

1. **NOT a subspace-design code** (unlike folded RS / multiplicity, which have the
   `𝔽^s`-alphabet property `avg dim(A∩𝒞_i)≈R·dim(A)`). This is *load-bearing*: it is
   exactly why GG25's `δ→1−R` does not apply. **[FACT, GG25]**
2. **NOT random** (unlike random-evaluation RS). Its parity-check matrix is
   **structured**, so the union-bound / syndrome-space wins (Yuan–Zhu, GGSW) do not
   transfer. **[FACT]** So `μ_s` sits in a genuine gap: neither winning class.
3. **Carries the fold `a↦a²`** (2-adic tower, kernel `{±1}` antipodal) — the FRI
   protocol fold, and the Vinogradov-descent axis. **[THM]**
4. **List face = max-fiber of `E_w`**, and `Λ_max = |L(f_z,δ)|` exactly (locator
   correspondence). **[THEOREM, Lean `Locator.lean`]**
5. **Bracketed:** proximity gaps hold below Johnson (Guruswami–Sudan), and **FAIL at
   `capacity−Θ(1/log n)`** (KKH `2026/782` / Kambiré; new additive-comb lemma on sums
   of roots of unity). Beyond Johnson, **`Ω(n^{1.99})` exceptions** for some RS
   (updated BCIKS `2025/2055`). **[CITED]** The **interior** (Johnson `<δ<`
   capacity`−Ω(1/log n)`) is our open object.

### B. The core quantity, its faces — equivalence status made honest

*(2026-07-20 correction, on the challenge "how do you know these are equivalent?":
separate PROVEN-equivalent / STRICTLY-STRONGER / SAME-WALL-analogy. Earlier phrasing
flattened all of these into "one statement"; that is hereby qualified.)*

`R_3 = (1/p²)Σ_{t,u}|P(t,u)|^6`, `P(t,u)=Σ_{a∈μ_s}e_p(ta+ua²)`; `≍`-target `R_3 ≤ Cs³`
(`D_3=6s³−9s²+4s` `[Lean]`).

**(i) PROVEN-EQUIVALENT — literally `R_3` in different transforms** (each an identity; the
spectral one numerically verified 22480/187520): `Σ_{u,v}N(u,v)²` (additive ℓ²) `=`
`(1/p²)Σ|P|^6` (spectral) `=` `Σ_{Sol}S(c,c')` (fold/`δ_N`, **[THM 48/48]**) `=`
`Σ_{J,J'}⟨C3_J,C3_{J'}⟩/const` (assembly **[THM, 3 ways]**; the six monodromy sub-faces of
`layer2_what_we_know §2` are transforms of this). These **are** one statement.
**Layer 2** (the open input) = the off-diagonal of (i) (non-paired classes) = an FKM large
sieve over `~d^{2κ−1}` sheaves uniform in `d`; **face (c)/`δ_N`** = the fold form of (i).
Both **genuinely equivalent** to `R_3≤Cs³`.

**(ii) STRICTLY STRONGER — sufficient, NOT equivalent** (not "faces"):
- `max N = O(1)` (ℓ∞): `⟹ R_3≤Cs³` (since `R_3=ΣN²≤max N·s³`), **converse false**.
- full complex-Gaussian equidistribution (**all** moments): `⟹ R_3=6s³`; converse false —
  `R_3=6s³` is only the **6th** moment. "The Gaussian" is the whole law, `R_3` one moment of it.

**(iii) SAME-WALL ANALOGY — NOT proven equivalent:**
- **Bourgain's Problem 5** (`max_a|Σ_{x∈H}χ(x+a)|`, `|H|≈√p`) is *pointwise, single-sum*;
  `R_3` is a *6th moment*. Link = (1) shared `√p` threshold (analogy) + (2) the
  **conditioned-`W` tier-2 aggregate** `Σ_λG(η(1−λ²))` reduces to it (agent-3) — but that is
  a **different sheaf family** from Layer-2-proper (`layer2_what_we_know §4`, "do not
  conflate"). **The core SHARES Bourgain P5's wall; it is not proven to BE it.**

Unified verdict (unaffected): the separator is the density `ρ=s/√p` alone — **not**
`v₂(p−1)`, cube structure, `𝔭`-adic valuation, or symmetry (`targetE_density_triangulation.md`).
The open core is (i)'s off-diagonal at `ρ=1`.

### C. The complete approach catalog

| # | approach | status / ceiling |
|---|---|---|
| 1 | List `=` max-fiber `E_w` (locator) | **[THEOREM, Lean]** — foundation |
| 2 | Two-fluid: condensate (Lam–Leung/Sivek antipodal) + gas | **[THM at energy layer; law CONJ]** |
| 3 | Cubic-pencil / collision-conic: `R_3=ΣN²`, `max M=O(1)` | **[THM reduction]**; `max M=O(1)` **[OPEN]** |
| 4 | Corvaja–Zannier / pointwise Stepanov | `R_3≤s^{11/3}` **[THM]** |
| 5 | On-average / two-condition Stepanov | `R_3=6s³+O(s^{18/5})` **[record]**; **provably caps at `s^{18/5}`** (fixed exponent; effective `k` drifts up = Gaussian) — `targetE_stepanov_average_orbit.md` |
| 6 | Orbit-quantization of the large-values set | **[VERIFIED]** free sharpening — changes constant, not exponent |
| 7 | Monodromy Layer 1 (per-class) | **[THEOREM]** (Katz–Tiep + GKR) |
| 8 | Monodromy Layer 2 (coset/large-sieve) | **[OPEN]** — the core; GKR gives per-class only (= triangle `d^5`) |
| 9 | Face (c) / FJLS conditioned energy | mean-favorable **[MEASURED]**, no tail; sub-lemma (c′) **[OPEN]** |
| 10 | Fold descent `w=Θ(n)→w=2` | diagonal loss-free **[THM]**; per-rung `δ_N` **[OPEN]** |
| 11 | Fixed-`w` tilted-Halász closure | **[PROVED+Lean]** — closes fixed `w` only |
| 12 | Char-`p` classification / resultant `Res(Φ_s,Q)` (Idea 4) | **[dual/circular for fixed `p`]** — Kambiré's construction direction, not our bound |
| 13 | Stickelberger / `𝔭`-adic | **[REFUTED]** — excess is a `𝔭`-adic unit |
| 14 | Cyclotomic-norm / action-orbit (`2026/861`) | **[NOT our object]** — deep-read: its action-orbit symmetry `=` our Idea-3 orbit-quantization (independent), but its bound is gated to *3-position-sparse* adversaries at rate 1/4, and its "norm non-vanishing" (Q1) is a **single-discriminant** Diophantine condition (`D=83,860,066,393,667`), NOT `Norm_{ℚ(ζ_s)/ℚ}` of subset-sum differences. Not a threat, not an advance |
| 17 | BCIKS **Conjecture 1.12** (`2025/2055`): sumset sizes `|G^{(+ℓ)}|` of a multiplicative subgroup | **[our object's cousin — the authority conjectures it]** — used only for a *conditional, near-`δ`* negative; no unconditional counterexample exists on our exact `μ_s` domain (both papers state this), so `R_3≤Cs³` in the interior is **not contradicted** by any known result |
| 15 | Coding-theory transfer (GG25/random) | **[NO]** — plain `μ_s` lacks subspace-design & randomness |
| 16 | Protocol re-analysis on a `b`-bundled folded code | **[OPEN, live]** — deployed-soundness sidestep, not a pure-prize proof |

### D. The composition skeleton — one hole

Locator `[Lean]` → fold split `[THM]` → diagonal-exactness `[Lean]` → antipodal
baseline `[Lean, ConverseBase]` → fixed-`w` closure `[proved]` compose into a
**conditional proof** of the smooth-domain prize; the **single** open input is face
(8)/(9) — Layer 2 = the Gaussian = Bourgain P5 (`smooth_prize_composition.md`). No
banked or external tool closes it (two lit sweeps + Stepanov-cap + monodromy-wall all
land on the same `√p` object). Two literature gaps confirmed absent: **FRI-fold ↔
subspace-design**, and **subgroup-Vinogradov at `√p`** — so the core is genuinely novel.

## Session 2026-07-20 (part 2): the fold structure, and the open core in sharpest form

*New results after §C's catalog. The unifying discovery: the fold `a↦a²` is the corpus's single
operation, made exact and unified this session.*

**New theorems / identities (banked):**
- **Central-moment identity** `R_3 = 4s³−3s² + E[Δ³]` **[THM, verified]** — `R_2` is the Lean-exact
  variance; target `⟺ E[Δ³]≤Cs³` (skewness of `|P|²`), and elementarily `⟸ max|P|≤C√(s log p)`
  (a single quadratic subgroup sum = the assembler/Cauchy–Schwarz wall) (`targetE_central_moment_reduction.md`).
- **Relative-norm identity** `excess ⟺ N(α)=α_0²−ηα_1²=α\overline{α}≡0` **[THM, verified]** — the fold
  as an exact per-tuple norm `ℚ(ζ_s)/ℚ(ζ_{s/2})`; unifies fold + cyclotomic-norm(861) + resultant
  (Kambiré) + antipodal(`ConverseBase`) as ONE norm tower (`targetE_relative_norm_exact.md`).
- **`[−1]`-distinctness** `𝓕_j ≇ [−1]^*𝓕_j` **[THEOREM]** (A0(5) at `(j,−j)` + trace identity + Schur;
  `V_minus1_distinctness_theorem.md`) ⟹ **single-sheaf `[2]`-descent `[2]_*𝓕_j=𝓕_j⊕𝓕_j^{[−1]}` has
  `SL₂×SL₂`, unconditional** — the loss-free DIAGONAL descent, proved.
- **Assembly reflection symmetry** `|⟨C3_J,C3_{J'}⟩| = |⟨C3_{−J},C3_{−J'}⟩|` **[THM, verified]** —
  Layer 2 needs only HALF the class pairs (`fold_structure_ramifications.md`).
- **Density-fold synthesis** `[VERIFIED]` — the fold HALVES `ρ=s/√p`, connecting the open critical
  point (`ρ=1`) to the PROVED sparse regime (MM); the sole obstruction is the per-rung arity growth
  `= [2]`-pushforward rank growth (`V_fold_density_synthesis.md`).

**The open core, sharpest form (equivalent statements, ALL open):**
> **`(V)` / Layer 2 `=`** the summed cancellation `|Σ_{non-paired}F_κ| ≤ d^4 p^{7/2}` (one `d` below
> the triangle) `=` the **frame potential / second moment** `Σ_{J,J'}|⟨C3_J,C3_{J'}⟩|²` is
> near-diagonal `=` the **cross-`J` joint independence** of the `2^κ` pieces of `[2]_*𝓖_J` `=` a
> **large sieve where the sheaf family scales with the conductor at `√p`** `=` shares Bourgain P5's wall.

**What is PROVED around it (so the core is fully surrounded):** diagonal `[2]`-descent `[THM]`;
per-class Layer 1 (`D_χ`/GKR) `[THM]`; the `(ℤ/2)^κ` pieces of `[2]_*𝓖_J` handled by `[−1]`-distinctness;
the assembly `(J,J')↦(−J,−J')` symmetry `[THM]`; `R_2`/`D_3`/`E_ℂ` exact `[Lean]`; relative-norm identity
`[THM]`; fold reduces density to the proved sparse regime `[VERIFIED]`. **Only the summed / large-sieve
step is open** — the `d^5→d^4` cancellation that no per-class tool supplies.

**Routes tried this session, each reducing to the summed/large-sieve wall:** central moment → pointwise
subgroup sum; relative norm → resultant (circular at fixed `p`); Stepanov-on-average → caps `s^{18/5}`
(Gaussian, fixed exponent); `[2]`-pushforward → joint `2^κ` distinctness; coding subspace-design →
folded-only (`b`-factor metric loss); `D_χ` engine → per-class (triangle). Convergence from every
direction = strong evidence the frame-potential/large-sieve statement is the irreducible core.

## Lit status footer (2026-07-18, deep-read R1–R4)

- [VERIFIED] Zhu–Wan arXiv:1101.0289 Thm 1.1 (HTML/PDF): \(M_H(k,b)\) counts
  \(k\)-subset **sums** of multiplicative \(H\) of index \(m\); for \(b\neq0\),
  \[
  \bigl|M_H(k,b)-\tfrac1q\binom{(q-1)/m}{k}\bigr|
  \le\tfrac2{\sqrt q}\binom{\sqrt q+k+q/(mp)}{k}.
  \]
  Nonvacuous only for \(m\lesssim\sqrt q\) (\(|H|\gtrsim\sqrt q\), Cor 1.2).
  At prize \(|H|=2^{21}\), \(q=2^{186}\) (index \(\sim2^{165}\)): bound **true
  but vacuous** (gap \(\le-238\) bits at \(k=2\); worsens in \(k\)). Li–Wan
  sieve + Jacobi sums do not fail — error scale stays \(\sqrt q\) after
  \(m\)-cancellation. **[BREAKS]** as transferable safe-side theorem; \(w=1\) only.
- [VERIFIED] Gottig–Pérez–Privitelli arXiv:2401.06964: joint-\(m\) moment SSP
  (Thms 3.7, 4.2–4.3, 4.10) for \(D=\mathbb F_q\); §5 image-of-polynomial needs
  \(\deg\cdot m\) small ⇒ large \(D\). Small \(\mu_{2^v}\): CI/singularity package
  or \(d_m\)-error **[BREAKS]**. No prize-regime corollary. Extra joint-\(w\) bib:
  Nguyen PhD 2019; Lai–Marino–Robinson–Wan FFTA 2020 / arXiv:1910.05894.
- [VERIFIED] R4 — Lai–Wan arXiv:1910.05894 Thm 1: deterministic poly-time
  decision \(N_k(D,\boldsymbol b,m)>0\) for \(D=\mathrm{im}(x^n)\) or Dickson,
  fixed \(m\). Large-\(k\) positivity (Thm 10) needs \((mn+1)\sqrt q\le0.013|D|\).
  Prize \(D=\mu_{2^{21}}\), \(n\sim q/|D|\): LHS \(\sim2^{258}\) vs RHS \(\sim2^{15}\)
  **[BREAKS]**. Algorithmic existence, not max-fiber upper bounds.
- [VERIFIED] R4 — Nguyen PhD (UCI 2019, Wan): exact formula for \(N_2(k,(0,0))\)
  when \(D=\mathbb F_q\) (Thm 2.11); subgroup case cites Zhu–Wan only.
  **[BREAKS]** for huge-index \(\mu_{2^v}\).
- [VERIFIED] Chai–Fan ePrint 2026/858: Thm 23 / Cor 28 / Thm 39 sub-Poisson on
  list size \(M\) are **annealed** (uniform syndrome / high-prob over \((s_1,s_2)\));
  not word-uniform quenched max-fiber. Phase diagram (Conj 41) is RS-\(M\), not
  \(V_m\) two-fluid — cite as different RV only. (Prior watch-item closed.)
- [CONCURRENT / not peer-reviewed prize theorem] rs-mca `slackMCA`: list size
  reduces to locator fibers (\(=E_\sigma\) shape); char-0 prefix fibers
  quotient-periodic; for \(p>\exp(Cn\log n/\sigma)\) monomial-prefix FF collisions
  are quotient-periodic ⇒ polynomial lists at \(\sigma\ge Cn/\log n\) in a
  quasi-poly \(p\) window. Closest positive neighbor; threshold still far from
  STARK \((n,p)\). Does **not** close the peer-reviewed [NOT FOUND] below.
- [NOT FOUND] Any peer-reviewed max-fiber theorem for \(E_w\) on \(\mu_{2^v}\)
  in the prize regime (huge index, joint \(w\), cryptographic \(\varepsilon^*\)).
- [VERIFIED] Sivek Thm 2; BGM 2206.05256; DSH venue (prior pass).
- Cheng–Wan (SIAM JC 2007, DLP-hardness) noted as wrong-kind, not a polarity
  neighbor.

**Lit sweep #5 (2026-07-19).** Interior-band concentration
\(\Lambda_{\max}(m)\le\mathrm{poly}(n)\cdot A(m)\) vs boundary-only KKH blowup:
[`lit_sweep5_list_interior_maxfiber.md`](lit_sweep5_list_interior_maxfiber.md).
Independent of MCA.

**Lit sweep #6 (2026-07-19).** Methodology for the gas term: √q-free
structure-plus-remainder decompositions (truncated second moment first):
[`lit_sweep6_structure_remainder_methods.md`](lit_sweep6_structure_remainder_methods.md).

**Lit sweep #7 (2026-07-19).** Converged kernel method: higher-order energies
and joint power-sum equidistribution on \(\mu_s\) (quantity-dependent √q
reopens character sums for **large** moments):
[`lit_sweep7_energy_powersum_kernel.md`](lit_sweep7_energy_powersum_kernel.md).

**Lit sweeps #8–#12 (2026-07-19).** \(X_0\) joint vanishing
([`lit_sweep8_X0_joint_vanishing.md`](lit_sweep8_X0_joint_vanishing.md));
Dickson fibers on \(\mu_s\)
([`lit_sweep9_Dickson_fibers_subgroup.md`](lit_sweep9_Dickson_fibers_subgroup.md));
sign-layer Littlewood–Offord / fold decorrelation
([`lit_sweep10_Littlewood_Offord_signlayer.md`](lit_sweep10_Littlewood_Offord_signlayer.md));
condensate counts + joint sign+fold
([`lit_sweep11_condensate_joint_LO.md`](lit_sweep11_condensate_joint_LO.md));
Stepanov/\(E(A)\) collision tools + claim audit
([`lit_sweep12_Stepanov_E_collision.md`](lit_sweep12_Stepanov_E_collision.md)).

**Track A / Vinogradov seed (2026-07-19).** (G) [THM]; B2_weak + B2_MM [THM];
B2_assemble [OPEN]:
[`theorem_G_tame.md`](theorem_G_tame.md),
[`prove_B2_assemble.md`](prove_B2_assemble.md),
[`program_frame_680_G.md`](program_frame_680_G.md),
[`open_problem.md`](../open_problem.md).
