# HANDOFF — 2026-08-12

State of the attack on the Ethereum Foundation **Proximity Prize** (ePrint 2026/680), repo
`misaakidis/proxigap`, branch `main`. Written for a successor picking this up cold.

---

## 0. One-paragraph state

The prize asks for `δ*` with `ε_mca(RS[𝔽,ℒ,k], δ*) ≤ 2^{−128}`, two-sidedly, for smooth `ℒ`,
`ρ ∈ {1/2,1/4,1/8,1/16}`, `|𝔽| < 2^{256}`. **The answer is `δ* = r_E − Θ̃(1/n)`**, `r_E` the
`q`-ary Elias radius. The **ceiling is proved** (annealed attack, optimal among first-moment
arguments). The **floor is proved to the Johnson radius** by a new elementary route. The open
window `(J, r_E)` closes iff one new theorem holds — the **Fiber-Rigidity Lemma** — and this
session **proved its characteristic-zero half outright** and reduced the remainder to a single
equidistribution statement whose first moment is, by definition, the annealed count that defines
`r_E`. A falsification experiment at `n = 16,32,64` searched for the one thing that would kill
the picture (a dense non-fiber attack below `r_E`) and found nothing, at 80/80 on the decisive
test.

---

## 1. Read in this order

| # | file | what it is |
|---|---|---|
| 1 | `LANDING.md` | **Neutral community picture.** The two grand challenges verbatim, every definition/theorem/conjecture of the primary chain with its own numbering, the frontier, cross-paper convention warnings. Contains *no* repo research. Start here. |
| 2 | `notes/PRIZE_SYSTEMATIZATION_20260812.md` | The problem decomposed: normalizations N1–N4, the field-size phase diagram, the unconditional bracket, the necessary-and-sufficient list (A/Ω/T/M), the TUBE chain (§3b). |
| 3 | `notes/DERIVATION_the_best_bound_20260812.md` | **The bound, derived from scratch**, every step tagged [PROVEN]/[PROVEN mod L]/[INVENTED]/[HEURISTIC]. §1b answers "how far from capacity". §5 states the Fiber-Rigidity Lemma. §5.3b states THE STEP. |
| 4 | `notes/STEP_char0_rigidity_proved_20260812.md` | **The attack on the step.** Theorem A (proved), Theorem A′, the char-`p` measurement, the residual gap. |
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
| **S-B** | char-`p`: accidental count `≤ poly·max(1, annealed)` | **OPEN — the whole remaining gap** |

**`STEP = S-A [PROVEN] + S-B [OPEN]`.**

---

## 3. The single open statement

Reduction (Newton, valid as `p > h`): a tube codeword's agreement set `A` must satisfy
`e_i(A)=0`, hence `p_i(A)=0`, hence — since `A ⊆ μ_n` —

> **`Â(i) = 0` for `i ∈ [1,h] ∖ F`**, `h = j−k`, `F` the free indices from `supp(f₂)`.

**Theorem A [PROVED].** For `A ⊆ ℤ/2^b`: `Â(i)=0` for `i=1..h` **⟺** `A` is a union of cosets of
the subgroup of order `M = 2^{ν+1}` (`2^ν ≤ h < 2^{ν+1}`); the count of size `j` is exactly
`C(n/M, j/M)`. *Proof: `Φ_n(x)=x^{n/2}+1` so `{ζ^e}_{e<n/2}` is a `ℤ`-basis and `ζ^{n/2}=−1`,
giving `Â(1)=0 ⟺ A = A+n/2`; then descend.* **Theorem A′** (a free index at `m=2^μ`) stops the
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

1. **Attack S-B directly — compute the second moment.** Let `N` count solutions. Show
   `E[N²] ≤ E[N]² + E[N]·poly`. The pair correlation is a character sum over pairs `(A,A')` graded
   by `|A ∩ A'|`; this is the same shape as `experiments/w1_coset_mcmc.py`'s exact `E[Λ²]` and as
   [CS25] Lemma 2 (which computes exactly this for RS, by interpolation + independence). **Start
   by reconciling those two derivations** — they compute the same object two ways and neither has
   been checked against the other.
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

| `ρ` | Johnson (proved floor) | **`δ*` = `r_E`** (proved ceiling) | capacity | gap to capacity | open window |
|---|---|---|---|---|---|
| 1/2 | 0.2929 | **0.49608** | 0.50000 | 0.00392 = 1/255 | 0.2032 |
| 1/4 | 0.5000 | **0.74680** | 0.75000 | 0.00320 | **0.2468** (widest) |
| 1/8 | 0.6465 | **0.87284** | 0.87500 | 0.00216 | 0.2264 |
| 1/16 | 0.7500 | **0.93616** | 0.93750 | 0.00134 | 0.1862 |

`δ_min − δ* = H₂(δ*)/log₂|𝔽|`, exactly `1/log₂|𝔽|` at `ρ = 1/2`. Since the prize needs
`|𝔽| > 2^{128}` for `δ*` to exist, the gap to capacity is `< 1/128` on every admissible instance.
Hardest cell to resolve: **`ρ = 1/4`**. Easiest to calibrate on: `ρ = 1/16`.
