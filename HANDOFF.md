# HANDOFF — 2026-08-12

State of the attack on the Ethereum Foundation **Proximity Prize** (ePrint 2026/680), repo
`misaakidis/proxigap`, branch `main`. Written for a successor picking this up cold.

---

## 0. One-paragraph state

The prize asks for `δ*` with `ε_mca(RS[𝔽,ℒ,k], δ*) ≤ 2^{−128}`, two-sidedly, for smooth `ℒ`,
`ρ ∈ {1/2,1/4,1/8,1/16}`, `|𝔽| < 2^{256}`. The **ceiling** is `min(r_E, coset-ladder rung)`:
`r_E` (the `q`-ary Elias radius) is proved, and the ladder — an explicit construction, exactly
counted — **beats it at `ρ = 1/4, 1/8, 1/16`**, so the long-standing headline `δ* = r_E − Θ̃(1/n)`
is right only at `ρ = 1/2`. **At all three lower rates that is now unconditional for all but a
`2^{−20}` fraction of admissible fields** (Theorem C: count *bad fields*, don't bound norms). The
**floor** was Johnson; **Theorem B** (Galois/norm descent, proved and sharp) now carries the *model
case* to within 0.032 of `r_E`, closing S-B outright whenever `h·log₂p > (n/2)log₂min(j,n−j)`.
**Exactly one statement is still open — S-B″:** count weight-`j` binary vectors in the
codimension-`h` MDS code `𝒟_h`, i.e. classify divisors of `x^n−1` with a length-`h` gap. `r_E` is
*exactly* where that count crosses 1, and the residual factor between the proved determinant bound
and the counting truth is `9.49`. It reduces to bounding the number of **minimal** solutions by
`O(n/M)`. A falsification experiment at `n = 16,32,64` found nothing that kills the picture,
at 80/80 on the decisive test.

---

## 1. Read in this order

| # | file | what it is |
|---|---|---|
| 1 | `LANDING.md` | **Neutral community picture.** The two grand challenges verbatim, every definition/theorem/conjecture of the primary chain with its own numbering, the frontier, cross-paper convention warnings. Contains *no* repo research. Start here. |
| 2 | `notes/PRIZE_SYSTEMATIZATION_20260812.md` | The problem decomposed: normalizations N1–N4, the field-size phase diagram, the unconditional bracket, the necessary-and-sufficient list (A/Ω/T/M), the TUBE chain (§3b). |
| 3 | `notes/DERIVATION_the_best_bound_20260812.md` | **The bound, derived from scratch**, every step tagged [PROVEN]/[PROVEN mod L]/[INVENTED]/[HEURISTIC]. §1b answers "how far from capacity". §5 states the Fiber-Rigidity Lemma. §5.3b states THE STEP. |
| 4 | `notes/STEP_char0_rigidity_proved_20260812.md` | **The attack on the step.** Theorem A (proved), Theorem A′, the char-`p` measurement, the residual gap. |
| 4b | `notes/STEP_SB_is_KKH_lemma1_20260812.md` | S-B identified: the zero-fibre of `Ψ : {−1,0,1}^{n/2} → 𝔽_p`, `ε ↦ Σ ε_e w^e`. **[KKH26] Lemma 1 is the injectivity of the same `Ψ`** — attack and bound are one map, two questions. The second moment priced and closed out. |
| 4c | `notes/THEOREM_B_norm_descent_20260812.md` | Theorem B (proved, sharp) closes S-B in an explicit range; the coset ladder is the explicit attack and **beats `r_E` at `ρ = 1/4, 1/8, 1/16`**. Read this before quoting any number from §8. |
| 4d | `notes/L2_gamma_distinctness_20260812.md` | Theorem C: count *bad fields* instead of bounding norms. Read its header banner — the `ρ = 1/8, 1/16` shortfalls it reports were an artefact and are now closed. |
| 4g | `notes/SBpp_gap_divisors_20260812.md` | S-B″ restated correctly (my earlier version was at the wrong level); `r_E` identified as a pure counting threshold; D1–D4; the reduction to counting *minimal* solutions. |
| 4h | `notes/SBpp_minimal_count_20260812.md` | Theorem B′ (same certificate, one line, sharp in the weight); reductions R2–R5; the measured threshold law `accidental ⟺ h·log₂p < n(1−1/M)`, exact 4/4. Target: **`m₀ = O(1)`** — through any point, `O(1)` minimal solutions. |
| 4i | `notes/UNIFICATION_moment_map_20260813.md` | **THE CURRENT FRONT — read this first among the 4x notes.** The whole program in four sentences: one object (the moment map `Φ_h`; Newton = logarithm; solutions = zero-sum subsets of the moment curve — Davenport/Olson/Savchev–Chen is the native literature), one principle (every certificate = a choice of places in the product formula; Theorems B and C are the same identity sliced two ways), one threshold (pigeonhole; the prize = `Φ_h` is pigeonhole-sharp modulo the crystal), one gap (first vs second moment over places). Names the one untried lever: averaging over dilated windows. |
| 4e | `notes/SYNTHESIS_three_certificates_20260812.md` | **START HERE for the current state.** One question, three certificates (degree / monomial-uniqueness / archimedean size) and why the prize's fixed smooth `ℒ` admits only the third. Theorem A in one line of cyclotomic divisibility; Lemma B2 as a resultant height bound; the map `Ψ` carrying three questions, two of them opposite. L2 closed at all four rates. |
| 4f | `refs/DIGEST_gs99_guruswami_sudan.md`, `refs/DIGEST_glstw_treepacking.md` | `[GS99]` (Johnson is a Bézout coincidence) and `[GLSTW]` (tree packing, the hypergraph Nash-Williams–Tutte conjecture). The `ε ↔ h/n` dictionary lives in the second. |
| 5 | `notes/RESULT_tube_falsification_20260812.md` | The experiment: what was searched, what survived, the automorphism correction. |
| 6 | `notes/DIRECTIONS_crystal_to_prize.md` | Our own program (code-crystal) mapped onto the above; the entropy-radius unification. |
| — | `refs/REFS_THE_LANDSCAPE.md` | Where every source and digest lives; the numbering cross-reference. |

---

## 2. The proof chain, with honest status

Setup: `ℒ = μ_n ⊂ 𝔽_p^×` (`n = 2^b`), `𝒞 = RS[𝔽_p,ℒ,k]`, `ρ = k/n`,
`r_E := H_q^{-1}(1−ρ)`, `j* := round(n·r_E)`.

| step | statement | status |
|---|---|---|
| **C1** | `δ* ≤ r_E` — the annealed/Elias attack (DG25 Thm 2.5 + Fact 4.5) | **PROVEN**; optimal among first-moment arguments |
| **C2** | `δ_min − r_E = H₂(r_E)/log₂\|𝔽\|`; at `ρ=1/2` exactly `1/log₂\|𝔽\|` | **PROVEN** + verified numerically |
| **C3** | the ceiling is pinned to `±1` grid step (the annealed razor is ~0.5 steps wide) | **PROVEN** |
| **T1** | `T(ℓ,δ) ≤ \|Λ(𝒞+𝔽f₂, δ, f₁)\|` — tube = augmented-code list, `dim k+1` | **PROVEN** (injective shift `w ↦ w−γ_w f₂`) |
| **T2** | incidence: `ε_mca ≤ (2/ρ)·\|Λ(𝒞+𝔽f₂,δ,f₁)\|/q + D/q` | **PROVEN for `ρ=1/2`**; `D` flagged for lower rates (**FLAG L**, §2.2) |
| **F1** | `δ* ≥ J(δ_min) = 1−√ρ` via generic Johnson on the augmented code | **PROVEN** (no function fields, no √-loss) |
| **F2** | the route stops at Johnson because `𝒟` is only distance-good | **PROVEN** |
| **S** | **Fiber-Rigidity Lemma** ⟹ `δ* = r_E − Θ̃(1/n)` | **INVENTED**, tested, surviving |
| **S-A** | char-0 rigidity: `Â(i)=0, i≤h` ⟺ `A` = union of cosets of order `2^{ν+1}`; count `= C(n/M, j/M)` | **PROVEN**, exhaustively verified 8/8 |
| **S-B′** | S-B ⟺ the zero-fibre of `Ψ : {−1,0,1}^{n/2} → 𝔽_p`, `ε ↦ Σ ε_e w^e`, is small. **[KKH26] Lemma 1 is the injectivity of the same `Ψ`** | **PROVEN equivalent** (exact iff, 12/12) |
| **S-B** | char-`p`: mod-`p` solutions = char-0 solutions, when `h·log₂p > (n/2)·log₂min(j,n−j)` — **Theorem B** | **PROVEN**, 0 failures / 108 cells; the key inequality is **attained**, so the method is sharp |
| **S-B″** | the residual window: count weight-`j` binary vectors in the codimension-`h` MDS code `𝒟_h`; factor **`9.49`** between the determinant bound and the counting truth | **OPEN — the whole remaining gap** |
| **D1–D4** | minimum-weight classification; decomposition into minimal solutions; reconstruction from any `s−h` elements; Schur/minor form | **PROVEN**, characteristic-free, 25/25 cells |
| **B′** | `p^h \| Res(P_A, x^n−1)` and `\|Res\| ≤ s^{n/2}`, so char-0 structure **or** `h·log₂p ≤ (n/2)log₂ s` — all `h` conditions at once, sharp in the weight `s` | **PROVEN**; supersedes Theorem B's derivation |
| **R2** | `m ≤ n·m₀/(h+1)`, `m₀` = #minimal solutions through a fixed point; `m₀ = 1` exactly in char 0 | **PROVEN** — the target is now `m₀ = O(1)` |
| **R3′** | distinct solutions of equal weight meet in `≤ s−h−1` points (`\|AΔA'\| ≥ 2h+2`, twice MDS) | **PROVEN** |
| **R5** | at the prize `h+1 = 4113` is not a 2-power ⟹ **no weight-`(h+1)` solutions at all** | **PROVEN**, unconditional |
| **W** | min binary weight of `𝒟_h` is exactly `M` (not the MDS value `h+1`); `m₀ = 1` above threshold; **accidental ⟺ `h·log₂p < n(1−1/M)`** | **MEASURED** 32/32 and 4/4 — registered predictions, not theorems |
| **R** | `r_E` **is exactly** where `C(n,j)/p^h` crosses 1 — the binary-in-MDS counting threshold | **PROVEN**, verified to `10^{−16}` |
| **L1** | the coset ladder: explicit `f₁ = x^j`, `f₂ = x^{j−m}` with `ε_mca ≥ C(n/m, k/m+1)/q`, and **no correlated agreement** | **PROVEN** (construction + degree check) |
| **L2** | its `γ`'s are distinct enough (`≥ q·2^{−128}` of them) — [KKH26] Lemma 1 | **PROVEN AT ALL FOUR RATES** for all but `2^{−20}` of admissible fields (Theorem C + the `t+a ≤ 2s_max` difference-set bound + generator choice), whole range `\|𝔽\| < 2^{256}`; margins **+17.5 / +17.1 / +5.0 / +5.5** bits |
| **C** | *Theorem C:* `#{bad p ∈ (2^{B−1},2^B)} ≤ \|D\|·ν`, `ν = (d/2)log₂W/(B−1)`, for any family with difference set `D`, `‖η‖² ≤ W` | **PROVEN**, effective; beats the pointwise norm bound by `~2^{200}` by spending the *multiplicity of admissible fields* |

**`STEP = S-A [PROVEN] + S-B [PROVEN in range] + S-B″ [OPEN in a factor-6 window]`.**
**`CEILING = min(r_E [PROVEN], ladder rung [PROVEN mod L2])` — and the ladder wins at `ρ<1/2`.**

---

## 3. The single open statement

Reduction (Newton, valid as `p > h`): a tube codeword's agreement set `A` must satisfy
`e_i(A)=0`, hence `p_i(A)=0`, hence — since `A ⊆ μ_n` —

> **`Â(i) = 0` for `i ∈ [1,h] ∖ F`**, `h = j−k`, `F` the free indices from `supp(f₂)`.

**Theorem A [PROVED].** For `A ⊆ ℤ/2^b`: `Â(i)=0` for `i=1..h` **⟺** `A` is a union of cosets of
the subgroup of order `M = 2^{ν+1}` (`2^ν ≤ h < 2^{ν+1}`); the count of size `j` is exactly
`C(n/M, j/M)`. *Proof (one line, `SYNTHESIS` §3): `Â(i)=0` ⟺ `Φ_{n/gcd(i,n)} | P_A`, so the whole
hypothesis says `∏_{d ∈ D_T} Φ_d | P_A`; at `n = 2^b`, `T = {1..h}` that product is
`(x^n−1)/(x^m−1)` = the indicator of the order-`M` subgroup. Holds for any `n`, any `T`, and free
indices come for free. (The original induction is superseded.)* **Theorem A′** (a free index at `m=2^μ`) stops the
chain at `m`, gives cosets of order `m` = the KKH fibre size, and **computes the extremal tube:
`C(8,5)=56` at `n=16,k=8`, exactly the measured value.**

> **THE OPEN STATEMENT (S-B).**
> `#{A ⊆ μ_n : |A| = j, Â(i) ≡ 0 (mod p) ∀ i ∈ [1,h]∖F} ≤ poly(n)·max(1, C(n,j)/p^{h−|F|})`.
>
> An **equidistribution / second-moment** statement for `A ↦ (Â(1),…,Â(h)) ∈ 𝔽_p^h` on `j`-subsets
> of `μ_n`. Its **first moment is by definition the annealed count that defines `r_E`**; the
> content is that the second moment does not blow up.

**Measured:** accidental (char-`p`-not-char-0) solutions track the annealed count when it is `≫1`
(to ~3% at `p=97`) and are **identically zero** whenever it is `≲1`, i.e. below `r_E` — **60/60
cells**. The norm bound `p > |A|^{n/2}` would settle it but is astronomically false at the prize
(it is KKH Lemma 1's `p > s^{s/2}` in our setting).

---

## 4. Next actions, in priority order

1. **S-B″ — the last open statement, and now the only one.** Best target (`SBpp_minimal_count` §2):
   > **`m₀ = O(1)`**, where `m₀` = number of *minimal* solutions through a fixed point. Then
   > `m ≤ n·m₀/(h+1)` (R2) and S-B″ follows. `m₀ = 1` exactly in char 0, and measured `= 1` in
   > every rigid cell. **Every combinatorial route to `m₀` (Johnson/Frankl–Wilson packing on R3′'s
   > constant-weight code, Sperner, independence in `𝒟_h`) gives bounds exponential in `h` — the
   > content is arithmetic.** Cheapest decisive experiment: exhaustive `n = 24` to test the
   > threshold law `accidental ⟺ h·log₂p < n(1−1/M)` (exact 4/4 at `n = 16`).
   Older framing (`SBpp_gap_divisors` §3):
   > **`#{minimal solutions} = O(n/M)` ⟹ S-B″**, where a *minimal* solution is a weight-`≥ h+1`
   > binary vector of `𝒟_h` with no proper nonempty sub-solution. In char 0 there are exactly `n/M`
   > (the `μ_M`-cosets), and that is measured exactly at `p = 641, 3169`.
   Equivalently: classify the monic `F | x^n−1` with a **gap of length `h`** below the leading term
   — *one long gap should force periodic gaps*, `F(x) = Q(x^M)`. Proved threshold
   `h·b > (n/2)log₂(δn) = 9.50n`; truth `h·b > n·H₂(δ) = 1.00n`. **Residual factor `9.49`**, which
   is `1.585` (reducing to level 0 at all) `× 5.99` (determinant vs counting within level 0).
   Unconditional partial results in hand: **D1** closes excess `s−h = 1` outright (char-free);
   **D3** gives `N_s ≤ C(n,s−h)/C(s,s−h)`, polynomial for any fixed excess.
1b. **The cofactor case** (`deg f₁ > |A|`), which is where any genuine *list-decoding* statement on
   the smooth domain would have to come from — the ladder is an **mca** counterexample only
   (`SYNTHESIS` §5 records the withdrawal).
1b. **Do NOT re-derive the second moment.** *It is spent*: `STEP_SB_is_KKH_lemma1` §4 plus the
   finished data show `√R = 425` against `N = 70`, with the zero fibre supplying only 2.7 % of
   `R` — Cauchy–Schwarz through `R` is **blind** to the fibre it must bound.
1b. **Beat Lemma B2's determinant bound with a counting bound.** `THEOREM_B` §2.3: the residual
   window is exactly the factor `log₂(δn)/(2log₂3) ≈ 6` between "an ideal of norm `p^{h/2}` has
   no small-conjugate element" and "an index-`p^{h/2}` sublattice of `ℤ^{n/2}` misses the box
   `{−1,0,1}^{n/2}`". The lattice is **negacyclic-invariant** (an ideal of `ℤ[x]/(x^{n/2}+1)` —
   the NTRU/Ring-LWE shape); that structure is unexploited so far.
2. **Extend Theorem A to the cofactor case.** The reduction in §1 of the STEP note assumes
   `deg f₁ = |A|`. When `deg f₁ > |A|` a cofactor appears and the conditions relax — this is why
   the measured optimum **132** exceeds the **56** Theorem A′ predicts for the pure KKH frame.
   Getting the cofactor version is needed for the general line and would also explain the 132.
3. **Close FLAG L** (`DERIVATION` §2.2): the degenerate term `D` in the incidence bound, for
   `δ > 1/2` (rates 1/8, 1/16). Clean at `ρ=1/2`; real work below.
4. **Read BCH⁺25 §6** — it holds the proof of the lemma KKH's Appendix A rests on (KKH cites it
   as "[BCI⁺20] Lemma 3", but that statement is **not in BCI⁺20**; see §6 hazards). Then **§7**,
   the prime-field construction KKH inherits.
5. **Verify Theorem A at `n=32`** — `2^{32}` subsets is too many to enumerate; verify by sampling
   plus by construction (the theorem is proved, so this is a code check, not a maths check).
6. **Fetch the J. ACM 70(5) 2023 version of BCI⁺20** to settle whether "Lemma 3" exists there.

---

## 5. Running / incomplete at handoff time

- `experiments/tube_falsification.py n64` — last thresholds of the `n=64` cell. Rows so far
  reproduce the annealed model exactly (`t=8`: random mean **471.1** vs annealed **476**; `t=9`:
  **17.6** vs **15.4**; `t=10`: **0.375** vs **0.438**) and confirm quantization (`t=11,12`: all
  zero, no fiber construction lands). Output → `notes/data_tube_falsification_n64.txt`.
- `experiments/tube_rigidity_probe.py` — **finished.** Final verdict: fiber optimum **56**, best
  P2 sweep **132** (fiber-structured once measured `mod Aut`), best adversarial hill-climb
  **17** (`gcd=1`), annealed **6.91**. *"CONSISTENT WITH FIBER-RIGIDITY — the fiber optimum is an
  isolated spike."*
- Both data files are committed; re-commit if the `n=64` tail lands after this handoff.

---

## 6. Hazards, and corrections already earned (do not re-make these)

1. **`gcd` must be taken modulo `Aut(𝒞,ℒ)`.** The tube is `Aut`-invariant, the raw monomial
   support is not. `Aut` contains the reversal `T(f)(x) = x^{k−1}f(1/x)` (monomials
   `x^j ↦ x^{k−1−j}`). A measured `gcd=1` line with tube 132 was the reversal of a `gcd=4` fiber
   line. Use `Cell.fiber_gcd_mod_aut`, never `fiber_gcd`.
2. **The fiber tube is not `C(s,r)`.** `γ` absorbs the leading symmetric function `e₁`, so the
   tube counts distinct tuples `(e₂,…,e_r)`. At `n=32, r=2` that collapses `C(8,2)=28` to **8**.
3. **"BCI⁺20 Conjecture 1" and "BCI⁺20 Lemma 3" are KKH's own numbering.** The conjecture is
   BCI⁺20 **Conjecture 8.4** (confirmed: CS25 quotes 8.4 verbatim). The lemma
   `E_α[|𝓛(α)|] ≥ ½min(|𝓛|,|S|/A)` is **absent from BCI⁺20 ePrint 2020/654** (all 61 pp. read);
   KKH's own proof pointer is **BCH⁺25 §6**.
4. **Two "capacities".** `δ_min ≈ 1−ρ` (the CA ceiling) vs the Elias radius `r_E = H_q^{-1}(1−ρ)`
   (the counting ceiling). They differ by `H₂(δ)/log₂|𝔽|` — and **the prize's answer lives exactly
   on that distinction.**
5. **Off-by-one conventions.** BCI⁺20: `k` = degree, `ρ = (k+1)/n`. ABF26/CS25: `k` = dimension,
   `ρ = k/n`. All repo documents use ABF26's.
6. **[CS25] Conjectures 2 and 5 contain a printed typo** (`δ` on both sides); the intended form is
   `H_q(δ) ≤ 1−ρ−1/n−η`.
7. **Don't confuse "one step from capacity" with "one lemma from the answer."** capacity − `r_E` is
   ~4113 grid steps and is a *theorem* (unreachable). `r_E` − Johnson is ~213 000 grid steps and is
   the *open* part. One lemma closes the latter.
8. **A concurrent process has run `git reset --hard origin/main`** in this repo before. Recovery:
   `git checkout -- corpus/ && git fetch origin main && git merge --ff-only origin/main`.

---

## 7. Standing instructions from the principal

- **No subagents** without explicit permission; **never Fable** for subagents.
- **Don't poll** background jobs — set one blocking wait and report when it fires.
- Commit and push to `main`; keep the tree clean at end of turn (a stop hook enforces this).

---

## 8. The numbers, for quick reference (`n = 2^20`, `log₂|𝔽| = 255`)

| `ρ` | Johnson | **Theorem B floor** (model case) | `r_E` (Elias ceiling) | **coset-ladder ceiling** | L2 | capacity |
|---|---|---|---|---|---|---|
| 1/2 | 0.2929 | 0.46296 | **0.4960786** | 0.4960938 (+16 steps) | **proved** | 0.50000 |
| 1/4 | 0.5000 | 0.71433 | 0.7467988 | **0.7460938 (−739)** | **proved** | 0.75000 |
| 1/8 | 0.6465 | 0.84099 | 0.8728448 | **0.8710938 (−1836)** | **proved** | 0.87500 |
| 1/16 | 0.7500 | 0.90494 | 0.9361568 | **0.9355469 (−640)** | **proved** | 0.93750 |

Bold = the best proved ceiling at that rate. **READ THE CORRECTION.** `δ* = r_E − Θ̃(1/n)` — the
old headline — is **FALSE at `ρ = 1/4`, `1/8` and `1/16`** (for all but `2^{−20}` of admissible
fields; Theorem C, notes 4d/4e). The coset ladder (`THEOREM_B` §3, an explicit
construction with an exact count and **no correlated agreement**) puts `δ*` strictly below `r_E`
at three of the four prize rates. Absent the power-of-two quantization of `N = n/m`, the ladder's
deficit from capacity is `H₂(ρ)/(log₂|𝔽| − 128)` against Elias's `H₂(δ)/log₂|𝔽|` — i.e.
**`255/127 = 2.008×` deeper at every rate**; the rounding is the only reason `ρ = 1/2` survives.
Ceiling now = `min(r_E, rung)`, with the rung available at **every** prize rate.

`ρ = 1/2` is the only rate where ceiling and ladder agree — treat it as the calibration cell.
`ρ = 1/8` shows the widest ladder-vs-Elias separation (1836 steps) — treat it as the diagnostic.
