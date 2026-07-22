# Information Crystals: worst-case list decoding of Reed–Solomon codes on smooth domains

*(Title USER-SET 2026-07-22, superseding the earlier settled title. "Information Crystals" is the
title-level name of the theory; the former title's two mechanism names survive as the section
names they always were: vanishing-sum rigidity = Act II, arithmetic self-averaging = Act III and
the paper's single in-text coinage. The subtitle carries the search terms; the abstract's first
sentence defines the title: an information crystal is a code whose redundancy is organized by a
lattice domain, here RS on μ_{2^v} ⊂ F_p^×.)*

*Consolidation-paper skeleton, v2 (markdown-first), 2026-07-22. Fresh start — supersedes `tex/`.
Terminology is the SETTLED table of `notes/paper_terminology_policy.md` §RESOLUTIONS (binding).
Proof-status tags carried inline: **[THM Lean]**, **[THM audited]**, **[THM this-session]**,
**[MEASURED]**, **[CONJECTURE]**, `[DERIV]`, `[VERIFIED at source]`, `[RECALLED]`. Claim inventory,
dependency graph, prior-art gate, and prize map: `notes/paper_scoping.md`. Every claim whose
provability depends on the last unexcluded collective mechanism is marked* **⟨SDP-3⟩** *— pending the
level-3 SDP read-out (`sos6_sdp_levels12_vacuous.md`).*

---

## Abstract (draft)

Reed–Solomon codes on **smooth evaluation domains** — multiplicative cosets `μ_n ⊂ 𝔽_p` of
power-of-two order, the domains that make FFT-based succinct proof systems efficient — are the
subject of the Ethereum Foundation's Proximity Prize, which asks for the largest proximity radius `δ`
at which the worst-case list size, or the mutual-correlated-agreement (MCA) error, stays negligible,
in the gap between the Johnson radius and list-decoding capacity. We prove that on such domains the
worst-case list size is governed by an arithmetic phenomenon invisible to classical enumerator or
information-theoretic methods. Our engine is a rigidity theorem for **vanishing sums of roots of
unity**: in characteristic zero these sums are Galois-classified, but the FFT-friendliness condition
`n \mid p-1` — complete splitting — destroys that classification modulo `𝔭`. We turn this into three
results. (1) A **worst-case list-size rigidity theorem**: once `\log_2 p > (1/2\gamma)(1+\log_2 K)`,
every list is a single, exactly-enumerated *structured* class (a union of `μ_{d_0}`-cosets), with
audited explicit constants; on the **block-free stratum** the syndrome map is injective. (2) A
**delineation** identifying the one factor `\log n` separating this bound from the conjectured truth
with the **residue degree** `f = \mathrm{ord}_n(p)`; the prize domain, having `f=1` by construction,
sits exactly at the hard extremal locus. (3) A **degree-stratified cluster theorem** giving the first
unconditional past-Johnson MCA bound `ε_mca ≤ \mathrm{poly}(n)/|\mathbb{F}|` inside the prize box for
a positive-measure sector of challenge lines. Below the rigidity threshold, extensive experiment
supports **arithmetic self-averaging**: over the prime disorder ensemble the worst case equals the
average, so primes are interchangeable up to a classified sparse family of *exceptional* primes with
bounded effect. We give the concrete prize envelopes, the deployed-parameter consequences (a
first nonzero query-count saving for Goldilocks STARKs), and the post-quantum accounting.

---

## Notation and standing conventions (self-contained)

- `𝔽_p` a prime field; `n = 2^v`; `μ_n ⊂ 𝔽_p^×` the order-`n` multiplicative subgroup, requiring
  `n \mid p-1`. A **smooth domain** (680 Def. 2.12) is a multiplicative coset of such a subgroup; we
  take `L = μ_n` WLOG. `ζ` a fixed generator of `μ_n`.
- `C := \mathrm{RS}[\mathbb{F}_p, μ_n, k]` the Reed–Solomon code (evaluations of `\deg < k`
  polynomials); rate `ρ = k/n`; relative distance `δ_{\min} = 1-ρ` (capacity);
  Johnson radius `J = 1 - \sqrt{ρ}`.
- **Received word** `f: μ_n → 𝔽_p`. For `δ ∈ [0,1]` the one-sided list `Λ(C,δ,f) = \{g∈C :
  |\{x: g(x)=f(x)\}| ≥ (1-δ)n\}`; the **worst-case list size** `Λ(C,δ) = \max_f |Λ(C,δ,f)|`
  (680 Def. 2.8). We write `Λ_{\max}` for this quantity as a function of the internal parameters.
- **Agreement size** `m = |M|`, `M = \{x: g(x)=f(x)\}`; **excess** `w = m - k`; gap to capacity
  `γ = (1-ρ) - δ = w/n`. The interval `γ ∈ (0, J\text{-gap})` past Johnson is the prize regime.
- **Syndrome map** `E_w: M ↦ (p_1(M),\dots,p_w(M))`, the first `w` power sums `p_j = \sum_{x∈M} x^j`.
  Its **fibre** is a coset of the (narrow-sense, split) BCH code `C_w` with **defining set**
  `\{ζ^1,\dots,ζ^w\}` (consecutive roots). The **error-locator polynomial** `σ_M(X)=\prod_{x∈M}(X-x)`.
- `d_0` = least power of two `> w`; `B = n/d_0`; the **cosets of `μ_{d_0}`** are the root sets of the
  binomial factors `X^{d_0}-c` of `X^n-1`. The **structured part** `Λ_0 = C(B, m/d_0)` counts unions
  of full `μ_{d_0}`-cosets (coset-exchange classes). The **block-free stratum** is the set of `M`
  whose locator `σ_M` has no binomial factor `X^{d_0}-c` (no full `μ_{d_0}`-coset).
- A **collision** on the block-free stratum is a pair `M ≠ M'`, `|M|=|M'|=m`, with `E_w(M)=E_w(M')`;
  set `f_D = 1_M - 1_{M'} ∈ \{-1,0,1\}[X]/(X^n-1)` and `k_{\Delta}=|M\,\triangle\,M'| ≤ \min(2m,n)=:K`.
- **The two grand challenges** (680; see §7): the **LIST** challenge (bound `|Λ(C^{≡m},δ)|`) and the
  **MCA** challenge (bound `ε_{\mathrm{mca}}(C,δ)`), each with `ε^* = 2^{-128}`, `k ≤ 2^{40}`,
  `|\mathbb{F}| < 2^{256}`, `ρ ∈ \{½,¼,⅛,1/16\}`.

**The heights functional.** `N(f_D) := \mathrm{Res}(\Phi_n, f_D) = \prod_{c\ \text{odd}} f_D(ζ^c) ∈ ℤ`.
A split prime `p` with `μ_n ⊆ 𝔽_p^×` has residue degree `f=1`, so `v_p(N) = v_𝔭(N)`; the archimedean
size obeys the Parseval/AM–GM ceiling `|N| ≤ (2k_{\Delta})^{n/4}`. All rigidity below is the tension
between a `𝔭`-adic floor (forced zeros) and this archimedean ceiling.

---

## 1. Introduction

**The prize and the object.** Succinct proof systems (FRI/STARKs, STIR, WHIR, Binius) commit to
polynomial evaluations on smooth domains because the FFT makes encoding quasi-linear. Their soundness
is priced by the worst-case list size `Λ_{\max}` and the (mutual) correlated-agreement error of
`\mathrm{RS}[\mathbb{F},μ_n,k]` at a proximity radius `δ`. Below the Johnson radius everything is
classical; at capacity the recent literature has *refuted* the folklore that lists stay small
(Crites–Stewart 2025/2046; KKH 2026/782; Diamond–Gruen 2025/2010). The prize is the Johnson-to-capacity
gap [VERIFIED at source, 680].

**Why classical tools are blind.** The MDS weight enumerator depends only on `(n,k,q)`
(MacWilliams-blindness), and the min-entropy chain rule yields only the trivial lower bound
`Λ_{\max} ≥ C(n,m)/p^w` — tight for concentrated maps [THM, repo]. Any *upper* bound past Johnson must
consume the **arithmetic** of the evaluation set. Two RS codes of identical `(n,k,δ)`, one on smooth
`μ_n` and one on a random domain, have different list sizes past Johnson (random reaches capacity;
smooth does not) — so the answer is arithmetic, not information-theoretic (A4).

**The mechanism (three acts).**

1. **Splitting destroys rigidity.** A collision `E_w(M)=E_w(M')` is a vanishing sum of roots of unity
   `\sum_M ζ^{ij} = \sum_{M'} ζ^{ij}`. In characteristic zero these are Galois-classified (Mann;
   Conway–Jones; Lam–Leung). The FFT-friendliness condition `n\mid p-1` makes Frobenius trivial and
   collapses the char-0 rank `\varphi(n)` to rank 1 mod `𝔭` — the classification is lost, and
   *exceptional* collisions with no char-0 explanation appear. **The missing factor `\log n` in the
   exponent of `p` is exactly the residue degree `f=\mathrm{ord}_n(p)`** (§4), and the prize domain
   has `f=1`.
2. **Heights restore it.** The resultant `N(f_D)` is a nonzero rational integer squeezed between a
   `𝔭`-adic floor and an archimedean ceiling. This forces a two-tier rigidity: mod-`p²` (Witt-level)
   separation at half the threshold (§5.2), and full char-0-style rigidity above it (§5.1) — a
   worst-case, unconditional list bound past Johnson.
3. **Below the threshold: arithmetic self-averaging.** The one remaining factor `\log n` is a
   *collective* (stratum-level) statement; per-pair heights provably cannot close it. Extensive
   experiment supports a self-averaging law — the worst case over primes equals the average — with the
   deviations classified and bounded (§8).

**Contributions.** (i) The norm-per-rung rigidity theorem with audited constants (Thm 5.1). (ii) The
residue-degree delineation (Thm 4.1). (iii) The v=1 half-threshold law (Thm 5.4). (iv) The
degree-stratified cluster theorem and the first unconditional in-box past-Johnson MCA envelope
(Thm 6.1). (v) The arithmetic self-averaging conjecture with its evidence inventory (§8). (vi) The
deployed consequences: prize envelopes, a nonzero STARK query-count saving, the field-design map, and
the post-quantum accounting (§9).

---

## Part I — Splitting destroys rigidity

### 2. Vanishing sums of roots of unity and their mod-𝔭 collapse

- **2.1 The collision equation as a vanishing sum.** `E_w(M)=E_w(M')` ⟺ the `\{-1,0,1\}`-polynomial
  `f_D` has `f_D(ζ^j)=0` for `j=1..w` ⟺ its DFT vanishes on the defining set. This is a
  *cyclotomic / roots-of-unity Prouhet–Tarry–Escott* configuration (§8.3). *[Content: `pte_bridge...` §1.]*
- **2.2 The char-0 classification (external, cited).** Mann 1965; Conway–Jones 1976; a vanishing sum is
  *primitive* if no proper subsum vanishes; for 2-power order, Lam–Leung give the weight set
  `W(2^v)=2ℕ`, and a 4-line `\Phi_{2^v}=X^{n/2}+1` argument gives the antipodal-pair structure (cite
  inline, not to Lam–Leung). *[VERIFIED at source; `paper_terminology_policy.md` §2c.]*
- **2.3 The dichotomy as a pair (external, cited).** char-0 rigidity vs mod-𝔭 no-rigidity is a *pair*:
  Dvornicich–Zannier (mod-ℓ, squarefree, via KKPR) + Voloch / Derksen–Masser (mod-𝔭, no order bound).
  *[VERIFIED, corpus: `condenser_lower_bound_verdict.md` §5.]*
- **2.4 The counting object in coding language.** `Λ_{\max}(m,w)` is a **coset weight-distribution
  maximum** for the split narrow-sense BCH/RS code with defining set `\{ζ^0,\dots,ζ^w\}` (Charpin
  lineage). Position here; the Charpin-side prior-art sweep is a gate item (G1, `paper_scoping.md`).

### 3. The root: FFT-friendliness collapses the rank

- **3.1** `n\mid p-1` ⟺ `p` splits completely in `ℚ(ζ_n)` ⟺ Frobenius trivial on `μ_n`. The char-0
  rank-`\varphi(n)` rigidity of the vanishing-sum classification collapses to rank 1 mod `𝔭`.
  *[Standard; `THE_ROOT.md`.]* This is "the price of FFT-friendliness."
- **3.2** Consequence: the structured part `Λ_0` (coset-exchange unions) survives the collapse (it is
  char-0-forced); the **residual part** is what the collapse creates and what the rest of the paper
  bounds. Statement of the forced/exceptional dichotomy that organizes the paper.

### 4. The missing log n is the residue degree (delineation)

> **Theorem 4.1 (Frobenius forcing and the residue-degree delineation). [THM]**
> For `δ = 1_A - 1_B` rational, `S_j(δ)=0 ⟹ S_{p^i j}(δ)=0`; the true defining set is the
> p-cyclotomic-coset closure `\bar U = \bigcup_{j≤w}\{p^i j \bmod n\}`, of size `|\bar U| ≈ (2/3)wf`
> with `f = \mathrm{ord}_n(p)` the residue degree. On the block-free stratum
> `v_p(R') = |\bar U| \le n(1+\tfrac12\log_2 k)`, so collisions die once
> `\log_2 p > (3/(2γf))(1+\tfrac12\log_2 k) \propto 1/(f\gamma)`.

*Content and status (`incomplete_splitting_delineation.md`):* Frobenius forcing [THM], 0/271960
violations over `F_81`; `v_p(R')=|\bar U|` exactly on all 27200 `f=4` block-free pairs [MEASURED];
closure-size law `\ell_s = \mathrm{ord}_{2^{v-s}}(p)` [THM computed]. **Reading:** the corpus's one
factor `\log n` is exactly `f=1` (prize) vs `f=Θ(\log n)`; `f=1` *minimizes* the forced defining set,
which is precisely why the prize domain is the hard locus. Distinct from the dead partial-orbit lever
(forced vs *exceptional*, variable `f`) — §6 there. Classical BCH/Hartmann–Tzeng/Roos capture no
`f`-gain (the closure is multiplicative, scattered) — the heights/resultant tool is the correct one.

*This act's payload: it is a **delineation, not a prize attack** — it explains the `f=1` bottleneck
and gives a second, arithmetic-side proof of the same phase boundary Part II proves via heights.*

---

## Part II — Heights restore it

### 5. The norm-per-rung rigidity theorem

> **Theorem 5.1 (Large-p rigidity, norm-per-rung form). [THM audited]**
> With the standing notation, if
> `\log_2 p > (1/(2γ))(1+\log_2 K)` under `K ≤ w^3/54` (absorbed form) — equivalently the
> unconditional `(3/(4γ))(1+\log_2 K)`, or the exact per-rung maximum
> `A_r = (n_r/(4\lceil w_r/2\rceil))(1+\log_2 k_r)` — then for every collision on the block-free
> stratum `f_D` is constant on `μ_{d_0}`-cosets; every fibre of `E_w` is a single coset-exchange
> class of size `≤ C(B,\lfloor B/2\rfloor)`; the worst-case list size `Λ_{\max}` equals the
> characteristic-0 value (`=Λ_0=C(B,m/d_0)` when `d_0\mid m`); and the block-free stratum is
> `E_w`-injective. Uniform in `m` and the syndrome `z`.

**Proof architecture (three re-derived steps, `audit_norm_per_rung_PROMOTED.md` §1):**
- **5.1.1 Odd-class dichotomy [THM audited].** `N=\mathrm{Res}(\Phi_{n_r},f)=0 ⟺ \Phi_{n_r}\mid f`;
  else the `\lceil w_r/2\rceil` odd defining-set indices are distinct units giving
  `v_p(N)≥\lceil w_r/2\rceil` at the carried-down split `𝔭`, against the ceiling
  `|N| ≤ (2k_r)^{n_r/4}`.
- **5.1.2 Rung-step descent [THM audited].** `\Phi_{n_r}\mid f` forces antipodal symmetry;
  `S_{2j'}=2 S_{j'}(\bar f)` with `2` a `p`-unit, so the collision descends exactly to
  `w_{r+1}=\lfloor w_r/2\rfloor`, `k_{r+1}=k_r/2`; telescoping over rungs makes `f_D` constant on
  `μ_{d_0}`-cosets; nonzero class value `±1` ⟹ a full coset in `M\setminus M'` ⟹ block-free forces
  `f_D=0`.
- **5.1.3 Threshold accounting [THM audited].** Slack occurs only at even-`w_r` mid-rungs (`w_r=2`
  worst, ratio `<3/2`); absorbed by `k_r`-decay under `K ≤ w^3/54`; last rung never binds. Headline
  exact at `w=2^a, 3\cdot 2^a`.

**Numeric record [MEASURED, 0 failures]:** 1760 block-free pairs, independent `Res(\Phi_n,f_D)`
implementation; MITM `n=16,w=4,p=1153` in-phase cell (0 block-free collisions, exact `C(t+u,t)`
fibre); absorption sweep `w≤4096` (empirical boundary `w^3/54`, near-tight at `w=3\cdot2^r-1`).

**External consistency [VERIFIED at source + DERIV] (`audit...` §3):** no 680 §3.2 limitation
intersects the phase. Sharpest: **KKH26** realizes, *from below*, exactly the char-0 value the theorem
pins *from above* — its witnesses are unions of `μ_m`-cosets = the theorem's own coset-exchange
classes. AGL23/BDG24 necessity forces `\exp(Θ(1/γ))` field size; the theorem supplies
`(1/2γ)(1+\log_2 K)` sufficiency; the distance is the one factor `\log n`. Scope reading pinned:
`Λ_{\max}=Λ_0` = char-0 value, not `O(1)` uniform in `γ`.

> **Theorem 5.4 (v=1 half-threshold law; fold×Witt). [THM this-session on the rung-1 locus / DERIV general]**
> If `\log_2 p > (1/(4γ))(1+\log_2 K)` — **exactly half the Thm 5.1 threshold** — then no block-free
> colliding pair is a Witt-level-2 exception: the joint syndrome `(E_w, dE_w)` is injective on the
> block-free stratum, equivalently every such pair has a defining-set coordinate with `v_p(F_j(D))`
> exactly 1 (the v=1 law).

*Content (`witt_level3_and_fold_interlock.md` §1):* fold identity `F_{2j'}(D)=2\bar F_{j'}(\bar D)`
[THM, verified 16/16]; doubled harvest `v_p(N_1)≥2\lceil w_1/2\rceil` vs cap `(2k_1)^{n_1/4}`;
`(32,3,8,97)` exceptions `N_1=2\cdot 97^2`, existence@97/extinction@193 bracketed to the number
[MEASURED]. This is a *sharpening* (factor 2 in the constant on the symmetric locus), not a fifth
source; **the Witt tower is collectively inert through level 3** (§8, X1).

### 5.5 The agreement-level union and z=0 structure

> **Theorem 5.6 (O(d₀) one-sided union). [THM]** In the rigid regime the one-sided list is a
> disjoint partition by exact agreement, and the per-level bound `C(B(w'),\lfloor B/2\rfloor)`
> square-roots at each dyadic block boundary; hence
> `|Λ(C,δ,f)| ≤ (d_0-w_0)\,C(B,\lfloor B/2\rfloor) = O(d_0)=O(n/B)`, replacing the conservative
> factor `n`. `O(B)` is refuted as a counting bound (needs unproven per-`f` level-sparsity).

> **Proposition 5.7 (z=0 char-0 converse). [THM]** `E_w(M)=0 ⟹ M` is a union of full
> `μ_{d_0}`-cosets (block-full). Worst-case `G_{bf}(0)=0` once `\log_2 p > (\log_2 n)/(2γ)`. But the
> small-p emptiness observed in the census is **capacity (z=0 orbit-gas sub-criticality), not a
> special obstruction** — 336 block-free z=0 sets reappear at `n=64,w=3,p=193` when super-critical
> [MEASURED]. *(`union_tightening_and_z0_emptiness.md`.)*

---

## Part III — Below the threshold: arithmetic self-averaging

### 6. The MCA transfer and the degree-stratified cluster theorem

> **Theorem 6.1 (Degree-stratified cluster bound → unconditional ε_mca envelope). [THM this-session]**
> In a covered cell, for every coset-leader challenge line `\{f_1+\gamma f_2\}` whose generator has
> polynomial degree `d_2 < t` with `p` in-phase for `\mathrm{RS}[μ_n, d_2+1]` at excess `w'=t-d_2`,
> the cluster count `\bar N ≤ (d_0'-w')\,C(B',\lfloor B'/2\rfloor) = O(n/B')\,Λ_0' = \mathrm{poly}(n)`.
> Composed with the machine-checked line-decoding bridge and the scalar / near-codeword carve-outs,
> `ε_{\mathrm{mca}}(C,δ^*) ≤ (\bar N\lfloor n/(t+1)\rfloor + n\bar L + 1)/|\mathbb{F}| = O(n^2)/|\mathbb{F}| = \mathrm{poly}(n)/|\mathbb{F}|`,
> **unconditionally**, restricted to scalar / near-codeword / low-degree-generator lines.

*Ingredients:* the bridge `ε_mca ≤ (\bar N\lfloor n/(t+1)\rfloor+n\bar L+1)/|\mathbb{F}|` and carve-outs
[THM Lean, `LineDecoding.lean`]; the injective coset-dictionary reduction
`\bar N ≤ |Λ(C+\langle f_2\rangle,≥a,f_1)|` [THM elementary]; `\bar L` discharged by Thms 5.1+5.6;
augmented-code rigidity by Thm 5.1 on `\mathrm{RS}[μ_n,d_2+1]`. **The naive lemma is FALSE on raw
lines** (`\bar N=|\mathbb{F}|`) — the leader/scalar carve-outs are load-bearing [MEASURED, exact].
Validated on 3 in-phase past-Johnson cells (`k5m8/p=10337`, `k4m7/p=8017`, `k3m6/p=5009`): 0 violations
in the THM sector, `O(n)/|\mathbb{F}|` floor in the obstruction sector [MEASURED, exhaustive].

> **The high-degree residual (d₂ ≥ t) IS the self-averaging conjecture.** For a fixed adversarial
> generator the augmented code has no in-phase RS superset and rigidity is blocked by the high-degree
> difference `(γ-γ')f_2`; what survives is the annealed benchmark `𝔼_{f_2}[\text{cluster}] ≤ A(a) ≪ 1`
> [THM Lean, B8]. The gap to a worst-case-`f_2` bound is the one factor `\log n` (§8). ⟨SDP-3⟩

**Prize-box MCA envelope (A1, `cluster...` §6; `prize_claim_envelopes_in_phase.md` §3c):** MCA
interleaving is **free** — `ε_mca(C^{⊛t})=ε_mca(C)` (680 Thm 4.7 [Jo26], [RECALLED]) — so the
interleaved MCA reaches the **base past-Johnson `δ^* = 0.418`** at `ρ=½` (`0.418/0.667/0.792/0.853`
across rates); field need `≈ 210–213` bits at `n=2^{41}`, **inside `2^{256}` with ≈ 43–46-bit margin**,
for the covered low-degree sector. This is materially sharper than "conditional on the grand MCA
challenge": the dependency is one named, falsifiable conjecture whose fixed-word half (Thm 5.1) and
low-degree-line half (Thm 6.1) are both theorems.

### 7. The prize envelopes (LIST and MCA)

The two boxed grand challenges (680 §1, quoted in `paper_scoping.md` §4.1) at the witness family
`p ≈ 2^{199.9} ≡ 1 \bmod 2^{41}`, `n=2^{41}`, `ε^*=2^{-128}`.

**Base-code LIST bound [THM audited + THM Lean + VERIFIED-at-source dictionary, one conservative
factor].** `|Λ(\mathrm{RS}[\mathbb{F},L,k],δ)| ≤ ε^*|\mathbb{F}|` is **proved for all
`δ ≤ δ^* = 1-ρ-γ^*` = `0.418/0.667/0.792/0.853`** — strictly past Johnson at every rate — with
22–25-bit ε*-margin. `γ^* = 0.0820/0.0828/0.0835/0.0844`.

**Grand-challenge failure (LIST and MCA, any m) [DERIV + VERIFIED].** Proved for all
`δ ≥ δ_{LDC} = 1-H_p(ρ)` = `0.495/0.746/0.872/0.936` (pigeonhole, unconditional; Crites–Stewart
confirmed), sharpened to `0.492` (ρ=½) by the Cartography-realizable structured part.

**Interleaved `C^{≡m}` LIST [DERIV, Lemma 2.10 RECALLED].** Proved inside `2^{256}` only down to
`δ^* = 0.375/0.562/0.656/0.750` (past Johnson for ρ∈{½,¼,⅛}, **erased at ρ=1/16**); the O(d₀) union
(Thm 5.6) nudges ρ=½ to `0.388`; does **not** fit the `2^{200}` witness past Johnson nor reach the
phase edge inside `2^{256}`.

**The residual (open).** `δ ∈ (δ^*, δ_{LDC})` = `(0.418,0.495)/(0.667,0.746)/(0.792,0.872)/(0.853,0.936)`,
i.e. `γ ∈ (γ_{sat}, γ^*)`. **This open strip — the last factor `\log n` — is what remains of the
grand challenge for in-phase codes**, its two edges pinned by the two proved halves of the same object.
Closing it is §8. ⟨SDP-3⟩

### 8. Arithmetic self-averaging (the conjecture)

> **Conjecture 8.1 (Arithmetic self-averaging). [CONJECTURE]**
> Introduce self-averaging via the standard relative variance `R_X = \mathrm{Var}(X)/\mathbb{E}[X]^2 → 0`.
> Over the prime disorder ensemble `𝔭` (quenched = annealed; `\max_𝔭 = \mathrm{mean}_𝔭`) the
> worst-case list count on the block-free stratum below the rigidity threshold is self-averaging:
> **primes are interchangeable disorder, up to a classified sparse family of exceptional primes with
> bounded effect.**

**Amendment [MEASURED-forced] (`NAME_v2_assessment.md`).** Primes are *not* perfectly interchangeable:
the exceptional family `\{1217,1249,2113,2273,2657\}` at `n=32` is genuine disorder-inhomogeneity —
but **classified** (monoprime-saturated resultants `N = 2^a p^{\lceil w/2\rceil}`) and **bounded**
(`Λ_{\max}` stays 2). Stronger, not weaker. The forced/exceptional dichotomy: forced collisions are
char-0 (vanishing-sum) explained; exceptional collisions are the classified mod-𝔭 sparse family (the
Serre-echo "exceptional primes" is intentional and apt).

**Evidence inventory.**
- **Capacity law [MEASURED] (`gas_death_capacity_law.md`).** Gas death = uniform event-floor crossing
  1; quenched-death = annealed-death to Poisson accuracy in every cell; the constant brackets `[1,2]`
  as the one-vs-two copies of the source entropy. The proved-vs-capacity ratio `(1+\log_2 n)/(2H) ≈
  3.0–3.7` at `n=32` **is** the one factor `\log n`, pinned to a measured boundary.
- **Multi-axis collective nulls [MEASURED].** Every candidate collective mechanism is a settled
  negative (methodology §8.2): X1 Witt-carry axis dead through level 3 (exact equivariance null through
  degree 8; higher-degree excess fibre-specific + section-dependent); X2 rank-reduction dead
  (Local-Profile Genericity); X3 budget-sharing no law + ill-posed premise; X4 PTE bridge per-pair in
  disguise; X5 repulsion/hyperuniformity a null artifact.
- **PTE predictive tests [MEASURED] (`pte_discriminator_predictive_tests.md`).** The resultant
  discriminator is genuinely predictive (flags 1217 one `m` early; verifies the 5th member 2657) and
  its falsifiable large-`p` prediction holds: the family is **bounded-p** (extinguishing, not
  amplifying) despite a heights ceiling reaching `~10^4` — strong evidence *for* the amended
  conjecture from its own laboratory.
- **Budget-sharing verdict [MEASURED/DERIV] (`budget_sharing_no_law.md`).** Co-colliding pairs
  saturate their per-pair norm budget identically to solo pairs at matched `(p,k)`; the collective
  content lives entirely in the **count** (the barred joint moment), not a shared budget.

**The one-log-n wall.** Per-pair heights provably cap one factor `\log n` short (`exponent_race.md`);
joint counting is barred by the moment impossibilities; the sole surviving collective lever is
positivity. ⟨SDP-3⟩

> **⟨SDP-3⟩ FLAG — every claim about the *provability* of Conjecture 8.1 is pending the level-3 SDP
> read-out.** The degree-6 character-truncation Lasserre count SDP is built and validated as a genuine
> relaxation; levels 1–2 are validated-vacuous / death-blind; **the enabling level 3 — the only level
> that can decide drop vs no-drop, and the last unexcluded collective (positivity) mechanism — is
> measured-pending** (`sos6_sdp_levels12_vacuous.md`). A drop would revive a collective bound (and, if
> it survives an `n=32` re-run, close the residual strip); a null closes the strongest template-fair
> real degree-6 channel and leaves the `O(1)`-vs-`\mathrm{poly}` separation open on the joint-moment
> count. The paper states self-averaging as a conjecture with a definite provability status *only
> after* this read-out.

### 8.2 Methodology: what the collective mechanism is NOT (named exclusions)

State the negatives as results (`paper_scoping.md` §1C): X1 (Witt tower collectively inert), X2
(Local-Profile Genericity), X3 (no budget-sharing law), X4 (PTE per-pair), X5 (no measured
repulsion), X6 (classical BCH captures no `f`-gain), X7 (SOS levels 1–2 vacuous; level-3 pending).
These sharply prune the candidate space and are the honest accounting of why the wall is a counting
statement.

---

## Part IV — Applications

### 9. Deployed consequences

- **9.1 Prize envelopes (A1).** §7, restated as the concrete deliverable for the Proximity Prize:
  base-code past-Johnson LIST and free-interleaving MCA, in-box, with margins.
- **9.2 The deployment ledger (A2, `deployed_field_design_and_ledger.md` §4).** Proved-past-Johnson at
  Goldilocks buys **26 fewer FRI queries (13%) / +15.5 bits at `n=2^{20}, ρ=½`, 100-bit** — the
  campaign's first nonzero deployed-parameter number, against the standing "0 bits today".
  **CONDITIONAL on the list→proximity-gap transfer at `δ^*`** [DERIV, per-round; the single open
  protocol deliverable that makes these bits unconditional].
- **9.3 Field design (A3).** The base-vs-extension lever [VERIFIED at source]: base `p` governs
  `Λ_{\max}`, `γ^*`, the whole rigidity phase; the extension `p^f` governs the union term `n/|\mathbb{F}_e|`.
  Goldilocks is the only deployed field with nonempty proved coverage; 31-bit fields (BabyBear/
  KoalaBear/M31) are empty; a native `~2^{128}` prime gives the widest proved coverage; `p≈n^2`
  (widest window) is the worst safety point. Additive-domain (Binius) codes cannot borrow the proof —
  the only known worst-case list blow-up (BKR subspace polynomials) is native to that geometry.
- **9.4 The information-theoretic lens (A4).** IT names every boundary and provably cannot name the
  interior; the two branches of the list formula are field-limited (base) vs domain-limited (extension);
  floor meets ceiling in the covered strip, diverges by `\log n` in the core.
- **9.5 Post-quantum accounting (A5).** Soundness splits into a quantum-immune arithmetic core (base,
  no discount — `Λ_{\max}` is a count, not a search target) and a quantum-exposed shell (extension /
  hash / grinding — the cheap lever). Proved-strip query savings preserved exactly PQ.

---

## 10. Discussion and open problems

- The residual strip `(γ_{sat}, γ^*)` and its identity with self-averaging. ⟨SDP-3⟩
- The level-3 SDP read-out as the decisive next measurement.
- The list→proximity-gap transfer at `δ^*` (9.2) as the open protocol deliverable.
- Gate items before publication-grade novelty (`paper_scoping.md` §3.3): coding-side Charpin sweep,
  proof-systems interleaving-transfer confirm, source re-audit of RECALLED items.

---

## Appendices (planned)

- **A. The heights apparatus.** Mahler measure, resultant, Parseval/AM–GM ceiling; the `f=1`
  `v_p=v_𝔭` identity; conventions (Bombieri–Gubler; Everest–Ward).
- **B. Full audited constants for Theorem 5.1.** per-rung `A_r`; absorption `K≤w^3/54`; exact cases
  `w=2^a,3\cdot2^a`.
- **C. The line-decoding bridge (Lean).** `LineDecoding.lean` statements, the carve-outs, the single
  open `LineKernel` hypothesis discharged for the low-degree sector.
- **D. Numeric record.** MITM cells, census, PTE discriminator factorisations, capacity-law fits.
- **E. External-consistency table vs 680 §3.2 and Table 1.**

---

## Per-section content pointers (corpus map)

| section | primary notes |
|---|---|
| Abstract, §1 | `NAME_v2_assessment.md`, `paper_terminology_policy.md` |
| §2 mechanism | `paper_terminology_policy.md` §2c, `condenser_lower_bound_verdict.md`, `pte_bridge_and_pure_products.md` §1 |
| §3 root | `THE_ROOT.md` |
| §4 delineation | `incomplete_splitting_delineation.md` |
| §5 rigidity | `audit_norm_per_rung_PROMOTED.md`, `witt_level3_and_fold_interlock.md`, `union_tightening_and_z0_emptiness.md` |
| §6 cluster / MCA | `cluster_count_covered_cells_degree_stratified.md` |
| §7 envelopes | `prize_claim_envelopes_in_phase.md`, `audit_norm_per_rung_PROMOTED.md` §4 |
| §8 self-averaging | `gas_death_capacity_law.md`, `budget_sharing_no_law.md`, `pte_discriminator_predictive_tests.md`, `blockfree_census_B4.md`, `witt_level3_and_fold_interlock.md` §2, `sos6_sdp_levels12_vacuous.md` |
| §8.2 exclusions | `budget_sharing_no_law.md`, `pte_bridge_and_pure_products.md`, `SESSION_2026-07-21_directions.md` §2 |
| §9 applications | `deployed_field_design_and_ledger.md`, `field_property_desiderata.md`, `it_lens_for_fri_starks.md`, `pq_security_lens.md` |
| prior-art, prize, venue | `lit_sweep25_Sinnott_Weber_BakerYu.md`, `paper_scoping.md` |

*Everything marked ⟨SDP-3⟩ is contingent on the level-3 SDP read-out; the paper's provability
statements about Conjecture 8.1 are written only after it lands.*
