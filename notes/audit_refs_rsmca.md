# Audit: `rs-mca/` and the prize statement against our corpus

*2026-07-21. Commissioned after eight coordinator proposals landed without a corpus check.
Question: does our corpus cover rs-mca's theorems and techniques, and does anything there prove
what we list as open, contradict a banked [THM], or make an excluded tool class work?
Extends `audit_rsmca_unsafe.md` (2026-07-18, layers 1–2 of the unsafe staircase) from the
numerics to the mathematics. Coverage table in §10.*

---

## 0. Verdict, leading with the red flags

**All three red flags come back NEGATIVE.** The reasons matter more than the verdict.

1. **Nothing proves anything we list as OPEN.** Every unconditional result in `rs-mca/` bearing
   on our object is a *lower* bound. One exception exists — `slackMCA_v4` Thm 15.2, a genuine
   `poly(n)` **upper** bound on the prefix fibre in the `A < 1` region — and it is examined
   adversarially in §6.3. It fails prize applicability on four independent counts, each fatal,
   and its ceiling is *exactly* the `φ(n)` norm loss our corpus already banked.
2. **Nothing contradicts a banked [THM].** Checked item by item against `SESSION_CLOSURES.md` §1
   in §5. Three results are independent re-derivations of things we own (Λ₀ twice, the
   prefix-rigidity `|M∖M'| ≥ w+1`), which is confirmation, not conflict.
3. **No excluded tool class is made to work.** Three classes — **restricted sumsets**,
   **averaging over `p`**, and **distinguished/generic fibre decomposition** — are used by
   Chojecki *successfully*, in every case in the direction our exclusions say they work, and
   each dies at the boundary our exclusions predict. §6 is the detailed accounting; this is the
   most interesting part of the audit and it is **confirmatory**.

**The single most important quantitative fact.** Both `RS_disproof_v3.pdf` §8 and
`cs25_cap_v12.pdf` Remark 10.11 state, independently, that the entire Chojecki unsafe programme
is capped at radius gap

```
    g*(ρ,β) = sup{ g : H₂(ρ+g) ≥ βg },      β = log₂|B|,      g* ≈ H₂(ρ)/log₂|B|
```

**[THM, stated by the author; verified numerically to 3 digits, §4.3]**. That is *exactly* our
saturation boundary `A = C(n,m)/p^w > 1`, i.e. `γ ≲ 1/log p`, i.e. the KKH strip where our
corpus already records (R) as **FALSE**. At deployed KoalaBear parameters their floor is
**vacuous for every `γ > 0.0322`, while our open window is `γ ∈ [0.0476, 0.125]`** — disjoint,
1.48× margin **[MEASURED, §4.3]**.

**The most important qualitative fact.** `slackMCA_v4` **Conjecture 27.1** is (R), restated in
our open window, and stated by them as **open**. Their `(Q)` prefix-fibre flatness is our
residue. An independent, well-resourced, two-month, LLM-driven campaign converged on the same
object, reduced it to the same additive-combinatorics core, hit the same three barriers, and
stopped in the same place. **That is strong external validation of `THE_RESIDUE.md`.**

**Net.** `rs-mca/` is real, competent, largely sound work on the *other* side of the problem, and
it is **behind us where it counts**: their stated open band at `ρ=1/2` is `δ ∈ (0.25, 0.46787)`,
a strict **superset** of our open window. No correction to our corpus is required. Six items are
worth importing (§7); two cautionary items deserve action (§8).

---

## 1. What `rs-mca/` is

**[MEASURED]** Third-party, not ours. `git remote` → `https://github.com/przchojecki/rs-mca`;
author **Przemysław ("Przemek") Chojecki**, affiliation `ulam.ai`, public site rsmca.xyz.
**193 commits, all between 2026-06 and 2026-07**; last commit `c4856fa`, **2026-07-17**, four
days ago. 4212 files, 4137 under `experimental/`. Workflow is an LLM PR-wave factory (GPT-5.5
Pro + Claude Fable 5, per `readme.md:432`, which also states the work *"still needs proper
revision"*). **Not peer-reviewed.**

An independent attempt at the same Ethereum Foundation Proximity Prize, organised around **MCA
(mutual correlated agreement)** rather than worst-case list size, and pushing the **unsafe**
side — explicit counterexamples pinning `δ*` from above. We push the **safe** side. Same object,
opposite direction.

**Paper inventory** (`tex/`): Paper A = `RS_disproof_v3` (no-slack obstruction); Paper B =
`slackMCA_v4` (slack/quotient/entropy theory — *the substantive one*); Paper C = `snarks_v5`
(protocol ledgers); Paper D = `cs25_cap_v12` (two-sided cap, **the main submission reference**);
plus `towards-prize` (roadmap). `experimental/` holds `cap25_cap_v13_raw.tex` (670 KB),
`grande_finale.tex`, and `RS_MCA_Paving_v9.2.tex` (newest, 2026-07-17 ePrint package).

**Provenance correction.** `open-proximity.pdf` / `.tex` is **not Chojecki's work**. Its header
reads *"Clean reconstructed LaTeX source from the uploaded PDF. This is not the authors' original
TeX source."* — a reconstruction of the prize statement itself. The authoritative copy is
`2026-680.pdf` at repo root: **Gal Arnon, Dan Boneh, Giacomo Fenzi, "Open Problems in List
Decoding and Correlated Agreement", 6 July 2026, 55pp.** Audit that; ignore `open-proximity.pdf`
except as a bibliography.

### 1.1 Relation to ECCC TR25-169 — they engage with it directly

**[MEASURED]** Contrary to my first-pass reading of `RS_disproof_v3`'s reference list alone,
rs-mca **does** engage TR25-169, under its ePrint twin number **2025/2055**:

- `experimental/notes/audits/a0_external_import_source_check_20260618.md:17,41` — they **fetched
  `eccc.weizmann.ac.il/report/2025/169/`** directly, extracted it, and restated its **Theorem
  1.9**. Logged `E8: PARTIAL/OPEN`.
- `experimental/notes/audits/audit_bchks25_thm46_conditional_johnson_import.md` — a long audit of
  **BCHKS25 Thm 4.6** (list-MCA to the Johnson radius) with findings we should know: **Thm 4.6 is
  not proved in BCHKS25** (one-paragraph sketch attributed to [Hab25], then "personal
  communication", since public as ePrint 2025/2110); the mechanism audits out with a
  **quadratic-in-`n`** error, but the **printed linear-in-`n` constant remains unproved**; they
  also flag a `τ=1` corner colliding with BCHKS's own Thm 1.5/4.2, and an `m`-parameter
  undershoot (up to **32×**) in the ABF survey's rendering.
- `cs25_cap_v12` cites it as Thm 2.16 but **deliberately does not lean on it** (Rmk 2.17: *"not
  needed for the main field-size-universal cap"*). `proximity_blueprint_v3` and `slackMCA_v4`
  cite it in their bibliographies.

**Hand to the TR25-169 sibling agent:** the BCHKS25 Thm 4.6 audit above is directly relevant and
independently done. Worth reading before concluding anything about Thm 4.6's constant.

`2026-680.pdf` itself cites BCHKS25, KKH26, CGHLL26 (ECCC TR25-170), Kam26, and devotes
**Appendix C** to concrete restatements of [KKH26] — so the prize statement already incorporates
the KKH our corpus refers to. **It does not cite Chojecki anywhere** [MEASURED, grep].

---

## 2. `RS_disproof_v3.pdf` — the priority document

**"Capacity-Edge Obstructions to Reed–Solomon Mutual Correlated Agreement over Smooth
Multiplicative Domains", P. Chojecki, 11 June 2026, 13pp.** Read in full.

### 2.1 What is being disproved

**Conjecture 1.1**: for `C = RS[F,D,ρn]` smooth-domain, `ρ ∈ {1/2,1/4,1/8,1/16}`, for every
`δ < 1−ρ`, `ε_mca(C,δ) ≤ negl(q)`; list analogue, every received word has `≤ poly(q)` codewords
within `δ`. The **up-to-capacity, no-slack, support-wise line** form of the challenge.

**Their Remark 1.2 is scrupulous** and should be quoted whenever this is cited: they refute *this*
form only. Formulations with explicit slack `τ`, curve variants, or a different agreement notion
are **not** refuted; the results convert into *necessary slack floors* on those formulations.

### 2.2 Theorem 2.1, four parts, with ranges

| part | statement | range | bears on us? |
|---|---|---|---|
| (a) error one on an interval | `ε_mca = 1` for `δ ∈ [1−ρ−1/N, 1]` | needs `ρ(1−ρ)N² ≳ p`, so `N ≳ √p`. Deployed `N=2^18 \| n` | **No** — `γ = 2^{-18}`, deep in KKH strip |
| (b) error `1−1/p` | at `δ = 1−ρ−1/(2log₂n)` | full domain `D=F_p^×`, Fermat `p ∈ {17,257,65537}` | **No** — toy sizes |
| (c) cyclotomic sieve | `ε_mca ≥ (log₂p)^{-6}` at `δ = 1−ρ−1/N`, infinitely many `p` | `n = N = Θ(log p)`, so **`w = 1`** | **No** — `w=1` is the degenerate corner `THE_RESIDUE.md` §7 rules out of scope |
| **(d) worst-case list bound** | for every `F`, `D ≤ F^×` of order `n`, every `N \| n` with `ρN ∈ ℤ`: some `z` with `u_z = x^{k+a}+zx^k` (`a=n/N`) carrying `≥ C(N,ρN+1)/q` codewords at `1−ρ−1/N` | universal, all rates | **This is our object.** §4 |

### 2.3 Soundness — Lemma 3.1 verified line by line

The engine is **Lemma 3.1 (quotient locator)**. I checked the algebra **[DERIV, verified]**:

> `Q = D^a` of order `N`, `a = n/N`, `a | k`, `ℓ = k/a + 1`. For `A ⊆ Q`, `|A| = ℓ`,
> `Σ_{b∈A} b = −z`, put `S_A = {x ∈ D : x^a ∈ A}`. Then
> `L_A(X) = Π_{b∈A}(X^a − b) = X^{k+a} + zX^k + R_A(X)`, `deg R_A < k`.

`deg L_A = aℓ = k+a` ✓; second coefficient `−Σ_{b∈A}b = z` sits at degree `a(ℓ−1) = k` ✓; all
other monomial degrees are multiples of `a`, hence `≤ a(ℓ−2) = k−a < k` ✓; `L_A` vanishes on
`S_A` ✓; `|S_A| = aℓ = k+a` ✓. So `u_z = −R_A` on `S_A`, a degree-`<k` explanation on `k+a`
points, radius `1 − (k+a)/n = 1 − ρ − 1/N` ✓. Distinct `A` → distinct root sets → distinct
codewords ✓; pigeonhole `C(N,ℓ)` sets over `q` values of `z` ✓.

**Verdict: Lemma 3.1 and Theorem 2.1(d) are correct.** Lemma 3.2 (Dias da Silva–Hamidoune) is a
citation to a published theorem (Bull. LMS 26 (1994) 140–146); Lemma 3.4 (Fermat digit lemma) I
read but did not check exhaustively; their appendix A exact-DP verification I did not replay
(`audit_rsmca_unsafe.md` replayed the adjacent pricing layer independently and it passed).

**A confident title backed by a correct proof — of a narrower statement than the title suggests.**
"Disproof" is accurate for Conjecture 1.1 as they state it. It is not a disproof of anything we
are trying to prove, and it is not a proximity-gap or list-size conjecture we rely on.

---

## 3. The other documents, compressed

*(Subagent reports; page/label references theirs. Not personally re-read except where noted.)*

### 3.1 `cs25_cap_v12.pdf` — "Paper D v12", 107pp

**Unsafe.** Thm 4.1 (p.49) universal cap, hypothesis `C(N,ρN+2) ≥ |B|(q/k+1)`; Cor. 5.1 (p.51)
`ε_mca > 2^{-86}` on `δ ∈ [1−ρ−2^{-9}, 1−ρ)` for any `q < 2^256`, `k ≤ 2^40`. **Prop. 10.8**
(p.90) is the graded-prefix generalization pigeonholing over `w` symmetric coordinates:
`Λ_max(m,w) ≥ C(N,m)/|B|^w` — **literally our (R1) fibre count with a pigeonhole lower bound.**

**Safe.** Thm 9.6 (p.74): below **one third** the distance, `ε_mca ≤ (r+1)/q`. Thm 10.1 (p.86):
below **half** the distance, `ε_mca ≤ max(ε_ca, r/q)`. Thm 10.4 (p.88): elementary CA at **half
the Johnson radius**. Cor. 10.7: *importing* BCIKS20, `ε_mca ≤ n/q` for `δ ≤ (1−ρ)/2`.
**The safe side never reaches Johnson.** Table 5 (p.92) prints their open band `(0.25, 0.46787)`.

**Remark 10.11 (p.91)** is the `g*(ρ,β)` envelope — the most valuable single item for us.
**§12 (p.103)** repeats it: smallest certifiable gap `≈ H₂(ρ)/log₂q`; for `q ≥ 2^{H₂(ρ)n/2}`
*"the method is vacuous."*

**Candour to note:** Rmk 3.83 (p.49) concedes the Hankel atlas *"do[es] not prove that all rows
admit small aperiodic eliminants. [It] make[s] the remaining MCA safe-side task concrete."* The
most novel-looking apparatus is **bookkeeping and a scanner, not a proof engine.** Thm 1.2 (p.4)
bills the threshold as known "within a factor smaller than two"; **the factor two is the entire
open region.** Presentational.

### 3.2 `slackMCA_v4.pdf` — 57pp, Paper B, the substantive one

Its object is *exactly ours*: Def. 2.1 `Φ_σ(S) = (e_1,…,e_σ)` on `s`-subsets of `H ≤ F_q^×`,
`|H| = n = 2^m`; **Prop. 2.3: monomial-prefix received words have `|List| = |Φ_σ^{-1}(c)|`
exactly.** Their `s ↔ m`, `σ ↔ w`, `C(n,s)/q^σ ↔ A`. Theorem 1.1 (pp.5–6) labels every item
Proved / Conditional / Conjectural — a genuinely honest ledger.

Key items: **Thm 3.5 / Lemma 10.3** the `q`-free quotient-core lower bound (§4.1 below);
**Thm 10.2** exact slack characterization — the bad set of `x^{k+T}+zx^k` is *literally*
`{(−1)^T e_T(S) : |S|=k+T, e_{<T}(S)=0}`, both inclusions in five lines; **Cor. 10.11** DdS–H
`ε_mca = 1` above `N ≳ √(p/ρ(1−ρ))`; **Thm 11.2** two-moment fullness at every prime for
`p ≤ (ρ(1−ρ)/5)N²`; **Thm 14.1** char-0 inverse quotient theorem; **Thm 15.2** the `A<1` upper
bound (§6.3); **Conjecture 27.1** = (R) (§0).

Safe side (Thms 20.1/20.2/20.4): exact `LD_sw = r+1` for `r ≤ (n−k)/3`. Correct, elementary,
**well inside unique decoding** — billed in the abstract as "the high-agreement boundary layer is
now solved", which is true but is not the hard layer.

### 3.3 `proximity_blueprint_v3.pdf` (24pp) and `snarks_v5.pdf` (23pp)

**Neither contains new mathematics bearing on us.** The blueprint is a research-control memo over
Papers A–D restating others' results and enumerating 14 open problems; its §16 concedes *"We do
not claim the full polynomial-field list theorem or the all-line MCA positive theorem as
proved."* `snarks_v5` is protocol accounting; its Assumption 2.4 (extension-field transfer) is
explicitly an **assumption**, and Rmk 2.5 is candid that new extension-only bad slopes are *"not
excluded."*

Two calibration remarks worth keeping. The blueprint's "corrected reading" (p.5) **concedes the
KKH strip entirely** and targets only `γ ≳ 1/log n` upward with an additional entropy floor `τ*`
— i.e. their programme is *strictly weaker than the prize question in the binding region*. And
`snarks_v5`'s sharp practical point: over a 31-bit FFT prime the generated-field entropy floor is
`τ*(ρ,2^31) ≈ 1/31` at rate 1/2, so **`η = 1/64` is entropy-infeasible no matter how large the
challenge extension** — reserves below `τ*(ρ,q_gen)` sit in the proven-large-list region.

### 3.4 `towards-prize.md` — the roadmap

A plan, not a theorem note. §9 "Non-Claims" is a model of discipline. Two items to record: §0.3(2)
*"the old broad aperiodic-band conjecture is **false** below the envelope"* (their claim; in our
language, the gas is exponential below saturation — the KKH statement, consistent with us); and
§0.4's warning that with next-step margins of `22.2, 22.0, 3.3, 3.1` bits, **"an unspecified
`poly(n)` loss is not a finite certificate"** — worth carrying into `security_bits_ledger.md`.

---

## 4. The mechanisms that matter, and why they cannot reach us

### 4.1 Both lower-bound families are our Λ₀

**[DERIV, high confidence]** Chojecki has *two* lower-bound constructions, and **both are our
characteristic-zero condensate.**

**(i) The pigeonhole family** (`RS_disproof_v3` Thm 2.1(d); `cs25` Lemma 3.1/Prop. 10.8):

| theirs | ours |
|---|---|
| `a = n/N` (quotient exponent) | `d₀` (least power of two exceeding `w`) — caveat below |
| `Q = D^a`, order `N` | `μ_n/μ_{d₀}`, order `n/d₀` |
| `S_A` = union of `ℓ` cosets of `μ_a` | the `μ_{d₀}`-coset exchange |
| `C(N,ρN+1)` | `Λ₀ = C(n/d₀, m/d₀)` |

**(ii) The `q`-free quotient-core family** (`slackMCA` Thm 3.5 / Lemma 10.3): *"`Λ_max(m,w) ≥
C(n/M, m/M)` whenever `M | gcd(n,m)` and `w < M`, independently of `q`."* With `M ≈ d₀` this is
`C(1/γ, ρ/γ) ≈ 2^{H(ρ)/γ}` — **`Λ₀` again, and their route to it is non-counting**, which the
subagent flagged as potentially extending the refuted region off the counting route.

**It does not extend anything, and we already own it.** `char0_general_mw.md:99` states it:
*"Maximised by `M` a union of cosets: `Λ_max = C(n/d₀, m/d₀)` when `d₀ | m`."* And
`lambda0_growth.md` §0 already records that **Λ₀ alone reproduces the KKH lower bound `2^{Ω(1/η)}`
exactly** (`log₂(Λ₀)·η = 0.5000` to four digits at `n = 2^22`). Decisively, `lambda0_growth.md`
also gives the growth rate: **`γ ≥ c/log₂n` ⟹ `Λ₀ = n^{H(ρ)/(2c)+o(1)}`, polynomial**;
superpolynomial only for `γ = o(1/log₂n)`. **So the `q`-free construction is polynomial
throughout our open window and refutes nothing there.** Its `q`-independence is not a surprise —
Λ₀ is the *char-0* count, which is `q`-free by construction.

*Caveat on the dictionary [DERIV, not verified]:* their `a` equals `w` exactly, whereas our `d₀`
is the least power of two *exceeding* `w`, i.e. `2w` when `w` is a power of two — this is the
factor 2 in our `Λ₀ = 2^{(H(ρ)/2)(1/γ)}` versus their `2^{H(ρ)/γ}`. Their count exceeds `Λ₀`
precisely when `2^{H(ρ)N/2} > q`, the same KKH threshold. In that regime the excess over `Λ₀`
is, by definition, a lower bound on our **gas**; see §7(4) and the §8 cross-check.

### 4.2 The `w` conditions collapse to one

Worth stating in our vocabulary: for a coset-union `M`, the elementary symmetric functions
`e_1,…,e_{a−1}` **vanish automatically** (every monomial degree in `Π(X^a−b)` is a multiple of
`a`), so the `w`-dimensional fibre condition `E_w(M)=z` degenerates to the **single** linear
condition `Σ_{b∈A} b = −z`. That is why a `C(N,ℓ)/q` pigeonhole works at all. Any construction
confined to the coset ansatz inherits this collapse — and the `g*` ceiling with it.

### 4.3 The ceiling, verified two ways

**[MEASURED]** Solving `H₂(ρ+g) = βg`:

| `ρ` | `β=21` | `β=31` | `β=64` | `H₂(ρ)/β` at `β=31` |
|---|---|---|---|---|
| 1/2 | 0.04731 | **0.03216** | 0.01561 | 0.03226 |
| 1/4 | 0.04146 | 0.02748 | 0.01299 | 0.02617 |
| 1/8 | 0.02958 | 0.01920 | 0.00887 | 0.01753 |
| 1/16 | 0.01948 | 0.01238 | 0.00561 | 0.01088 |

Reproduces their printed `0.03216 / 0.02748 / 0.01920 / 0.01238` exactly; confirms
`g* ≈ H₂(ρ)/log₂|B|`.

**[MEASURED]** Direct evaluation of the floor `C(N,ρN+1)/q` at `n=2^21`, `ρ=1/2`, `q=2^31`:

| `γ = 1/N` | 0.125 | 0.0625 | **0.0476** | 0.0323 | 0.0312 | 0.0250 | 0.0156 |
|---|---|---|---|---|---|---|---|
| `log₂(floor)` | −25.2 | −17.5 | **−12.6** | −2.8 | −1.9 | +5.9 | +29.6 |
| | vacuous | vacuous | **vacuous** | vacuous | vacuous | active | active |

Crossover between `γ = 0.031` and `0.025`, matching `g* = 0.0322`. **Our open window
`γ ∈ [1/log₂n, 1/8] = [0.0476, 0.125]` is entirely on the vacuous side**, 1.48× margin at the
nearest point, where the floor is `2^{-12.6}` — a factor 6000 short — and worsens exponentially
across the window.

> **Banked.** `[DERIV, verified two independent ways — the author's own §8 scope statement, and
> direct numerics]` **No construction in `rs-mca/` can produce a counterexample inside our open
> window `1/log n ≲ γ ≲ 1/8`.** The programmes are disjoint. rs-mca supplies **no evidence
> against (R)**; their `δ*` upper bounds and our target are compatible.

---

## 5. Red flag 2: does anything contradict a banked [THM]?

Checked against `SESSION_CLOSURES.md` §1.

| our banked [THM] | anything in rs-mca bearing on it? | verdict |
|---|---|---|
| monotonicity in `w`: `Λ_max(m,w+1) ≤ Λ_max(m,w)` | their Lemma 3.3 / cs25 Lemma 2.5: `ε_mca` and list size nondecreasing in `δ` | **compatible** — different variable, both trivially true |
| perfect Sidon, `P_w` is `B_2[1]` for every odd `p`, `w ≥ 2` | not addressed | no contact |
| complement duality `m ↔ n−m` | not addressed | no contact |
| the fold is a bijection `M ↔ (M²,d)` | not addressed directly — but see §8(2) retraction warning | **check recommended** |
| sporadic variety `V_{m,w} = π^{-1}(L)`, `dim = m−1−w`, `deg = w!` | not addressed | no contact |
| `N_sp(n,4,p) ≤ (n−3)/12` uniformly in `p` | not addressed (their `m` is `Θ(n)`) | no contact |
| condensate = torsion locus | their coset families **are** the torsion locus, used as lower bounds | **confirms** |
| char-0 classification = `μ_{d₀}`-coset exchanges (Lean) | their Thm 14.1 "inverse quotient theorem" is the same statement, reached independently | **confirms** |
| `\|M∖M'\| ≥ w+1` (collision separation) | their `prop:prefix-rigidity`, same statement, clean two-line degree proof | **confirms** |
| `G(0) = Λ₀ + Σ_orbits\|O\|` | not addressed | no contact |
| RSR structurally absent | not addressed | no contact |
| `ε = poly(n)` ⟺ residue (`7078dc8`) | not addressed | no contact |
| `dim H ≤ ⌊m/(w+1)⌋ − 1`, maximal cosets = condensate (`7078dc8`) | their maximal constructions are coset families | **no contradiction found**; targeted cross-check in §8(1) |

**No contradictions. Three independent confirmations.**

---

## 6. Red flag 3: excluded tool classes — three are used, all exclusions survive

The subtlest part of the audit and the part most likely to have been a real problem.

### 6.1 Restricted sumsets (Dias da Silva–Hamidoune) — **used, works, exclusion intact**

DdS–H `|r^∧A| ≥ min{p, r(m−r)+1}` is load-bearing for `RS_disproof` Thm 2.1(a),(b), Thm 7.3,
`slackMCA` Cor. 10.11 / Thm 11.2 / Prop. 19.7. It is what upgrades "some `z` is bad" to
"**every** `z` is bad", giving `ε_mca = 1`.

**Our exclusion says:** *"direction mismatch: bounds support from below, we need max from above."*

**That is exactly what happens.** They need a **lower** bound on the support of a restricted
sumset; DdS–H delivers. We need an **upper** bound on a max; DdS–H is silent. The tool works for
them for precisely the reason our note gives for why it cannot work for us. **Confirmed by a live
example, not threatened by one.** `restricted_sumsets.md` and `THE_ROOT.md` §5 ("A type error,
not a shortfall") already state this; this audit supplies the empirical case.

### 6.2 Averaging over `p` — **used, works, exclusion intact, and the loss is exactly `φ(n)`**

Their signature move: `RS_disproof` Thm 4.3 (cyclotomic sieve) and `slackMCA` Thms 15.1(ii)/15.2
hold for *"at least half the primes"* in `(X,2X)` via Siegel–Walfisz, charging each finite-field
excess to a prime dividing a nonzero cyclotomic integer of norm `≤ ‖h‖_1^{n/2}`.

**Our exclusions say:** *"averaging over `p`: Fubini-circular; norm relaxation loses exactly
`φ(n)`"*, and *"Chebotarev / reduction: sporadics are genuinely char-`p`."*

**Both hold, and the second is now quantitatively confirmed.** The norm bound `n^{n/2}` **is** the
`φ(n) = n/2` loss our note names. To conclude at a *fixed* prime one needs `p > n^{n/2}`, i.e.
`log₂ p > (n/2)log₂ n` **[DERIV, verified]**:

| `n` | 2⁴ | 2⁵ | 2⁶ | 2¹⁰ | 2²¹ |
|---|---|---|---|---|---|
| required `log₂ p` | 32 | 80 | 192 | 5.1×10³ | **2.2×10⁷** |

rs-mca's own independently-stated shortfall for per-character/monodromy methods is
**≈2.4×10⁷ bits** (`rs_mca_proximity_prize_status.md` §4). **Same barrier, same number, reached
from two directions.** They also concede the route's weakness in our terms: `cs25` §12 (p.104),
the sieve's *"prime set is given by Siegel–Walfisz and is ineffective"*, and v12 **abandons** it;
`slackMCA` Rmk 19.2 records that the every-prime version is *false as stated* below the norm
threshold (image drops 3280 → 3264 → 3232 at `p = 58337, 66593`).

Decisively: **they may discard bad primes; we may not.** The challenge fixes `p`. Our
`Nsp_prime_dependence.md` result — the `p`-dependence of `N_sp` is pure density, bad primes are
the *small* ones, not a congruence class — is the sharper statement and is not contradicted.

### 6.3 The one `A < 1` upper bound — `slackMCA` Thm 15.2, examined adversarially

This is the closest thing to a red flag in the audit, so it gets its own treatment.

**Claim.** For every `X ≥ n²C(n,s)²`, and at least half the primes `p ≡ 1 (mod n)` in `(X,2X)`,
simultaneously for every monomial base, `#{bad z} ≤ |Φ_{σ−1}^{-1}(c⁰)| ≤ 2^{n/σ} + O(√log n)`.
Mechanism: char-0 rigidity (Thm 14.1) makes slabs quotient-orbit classes of size `≤ 2^{n/σ}`;
every extra finite-field fibre element is a collision charged against the norm bound; average
over the prime window.

**This is a `poly(n)` bound on our prefix fibre in the region `A ≪ 1`.** Four independent escape
hatches, each individually fatal to prize applicability:

1. **Field size.** Requires `p ≥ n²C(n,s)² ≈ 2^{2H₂(ρ)n}`, *exponential in `n`*. **[MEASURED]**
   `log₂X = 35.3, 68.3, 133.3, 519.3` at `n = 16, 32, 64, 256`. The prize allows `p < 2^256` with
   `n` up to `2^40`. **Feasible only for `n ≲ 100`.** Off by an astronomical margin.
2. **Density over primes**, not a fixed `p` — see §6.2.
3. **Ineffective** Siegel–Walfisz threshold (they say so, p.27).
4. **Not uniform in the received word**: only monomial-prefix `U_c`, a measure-zero structured
   slice, not `max_{deg U < n}`. Our `Λ_max` is a max over all words.

**Verdict: not a red flag.** It does not prove (R) in any region we care about, and it is not
uniform in `m`. But the *method* is the sharpest attack on our exact object anywhere in this
corpus, and its ceiling is structural and *identical to the one our corpus already banked* — the
`φ(n)` norm loss. That is a third independent confirmation of an exclusion.

### 6.4 Distinguished-vs-generic fibre decomposition — **used, survives structurally, generic half left open**

Their central structural device in different vocabulary: fibres split into **quotient-periodic**
(distinguished, exactly classified, counted by `A(N',ℓ')`) and **aperiodic** (generic). Our
corpus closed this route because it *dies on a count* — `D_2` has size `p^{⌊w/2⌋} = n^{γn}`, and
is the full instance space at redundancy `w/2`, a strictly harder problem by monotonicity.

**They do not close the aperiodic half either — it is their Conjecture 27.1/27.2.** So the
decomposition survives as a *taxonomy* for them and fails as a *proof method* for both of us.
Consistent, and mildly informative: their version does not hit our counting obstruction because
they never attempt to bound the generic half by averaging. They just name it and stop.

### 6.5 The rest

**[MEASURED, subagents]** Absent from all documents: **Delsarte LP**, **Sidon/`B_h[g]`**,
**random self-reduction**, **`ℓ²`/spectral/operator methods**, **Chebotarev** (they use
Siegel–Walfisz, not Chebotarev). **Geometry of numbers**: only as `ℤ`-lattice verification at
`n=16,32`; no LLL/Minkowski. **Combinatorial packing/GV**: reframing only, no bound proved.
**Moment methods**: used in an *exact* algebraic form (Newton identities, exterior-algebra
certificate Thm 11.1), not as an analytic bound — so our convexity/circularity exclusions are
untouched.

**Exponential sums / Weil** — the important one. `cs25` p.4 **explicitly disavows**: *"No value-set
counting, exponential-sum estimate, or equidistribution hypothesis enters"*; the earlier
value-set route reached only `q ≲ 2^150` and was replaced. `slackMCA`'s "free pool" ladder
(Thm 12.2) is **conditional** on a subgroup exponential-sum hypothesis they do not have, and
Rmk 19.8 states the fixed-prime version *"would require equidistribution for power-of-two
subgroups of order `O(log p)`, far below currently available exponential-sum ranges."*
**That is our degree/capacity dichotomy, reached independently by a party who tried it and
abandoned it.**

---

## 7. Techniques and results we do not have

Six items, descending value.

1. **The entropy–subfield envelope `g*(ρ,β) = sup{g : H₂(ρ+g) ≥ βg}`** (`cs25` Rmk 10.11). We
   have the boundary as `A > 1` / `γ ≳ 1/log p` / the KKH strip, but **not as a closed form in
   `(ρ,β)`**, and not with the observation that it is governed by the **base field `B`, not the
   challenge field `F`**. That subfield refinement is cheap, correct-looking, and is what makes
   deployed extension rows work with no condition relating `n` to `|F|`. Recommend adopting the
   closed form into `THE_RESIDUE.md` §1 as the sharp statement of the window's lower edge.

2. **`prob:entropy-inverse-q`** (`grande_finale.tex:827`) — **the hard core stated RS-free**: an
   entropic inverse theorem for Vandermonde slice sums, `Φ(x) = Σ x_t v_t`,
   `v_t = ρ(t)(1,t,…,t^{R−1})`, at frontier normalization `log|Ω°| − R log|K| = o(N)` (**= `A ≈ 1`**).
   If the normalized Rényi collision excess `Γ_ℓ ≥ exp(ηNℓ)` then either a positive-density
   restriction lies in a removed algebraic cell, or there is a positive-density `U ⊆ T` with
   `rank_K Span{v_t : t∈U} < min(|U|,R)`. **A clean formulation of our residue with all RS/MCA
   language stripped**, which is exactly the form to take to an additive-combinatorics
   specialist. Shipped with two pre-recorded barrier results that will save us dead routes:
   `rem:standard-inverse-gap` (inverse Littlewood–Offord / Green–Ruzsa / GGMT-PFR do **not** plug
   in — they trigger on polynomial concentration, while our fibre scale is `|B|^{-w} = exp(−Θ(n))`
   and a failure may be only `exp(ηn)|B|^{-w}`, still exponentially small) and
   `prop:vandermonde-kills-low-rank` (alternative (b) is self-defeating — distinct moment-curve
   columns are always independent by Vandermonde, so no rank-`o(n)` subspace holds a
   positive-density set).

3. **`experimental/scripts/qsp_fiber_census.py`** — an exact DP computing the **full fibre
   histogram of the depth-`w` power-sum prefix map**: max fibre, null fibre, mean, and the exact
   second moment `Σ_z N_w(z)²`. int64-exact when `C(N,m) < 2^62`, checksum
   `Σ_z N_w(z) = C(N,m)`. **A drop-in `Λ_max(m,w)` calculator** with an independent exhaustive
   cross-check companion (`qsp_modeatnull_structure.py`). Their calibration data is directly
   comparable to ours (`Λ_max/A` at `(17,16,8)` → 1.0012/1.2126/2.6722 for `w=1,2,3`).

4. **An explicit gas lower bound at large `m`.** `grep` finds **no lower bound on `N_sp`/the gas
   anywhere in `notes/`**. The quotient-locator construction supplies one in closed form at
   `m = Θ(n)`: `#{A ⊆ μ_N : |A|=ℓ, Σ A ≡ −z} − Λ₀`. Our gas work is at `m = 4,5,6` plus the
   `w=Θ(n)` measurements in `gas_at_large_w.md`. **Caveat: nonzero only in the KKH strip**, so
   its value is calibration, not progress on (R). Cross-check obligation in §8(1).

5. **`slackMCA` Thm 10.2, exact slack characterization.** The bad-slope set of `x^{k+T}+zx^k` is
   *literally* `{(−1)^T e_T(S) : |S|=k+T, e_{<T}(S)=0}` — both inclusions, five lines. A hard
   reduction, not a proof artifact: MCA for this family ≡ image of a single elementary symmetric
   function on a prefix-vanishing set.

6. **Two cheap structural lemmas worth trying against our minimal configurations.**
   *Self-inversive exclusion* (`slackMCA` Thm 16.3): if `B` is any `σ'+1` points on the complex
   unit circle with `e_2 = … = e_{σ'} = 0`, then `e_1(B) = 0` — because `Π(X−b)` is
   self-inversive, so `c_i = q̄ c̄_{σ'−i}` and the mirror of `c_1` is `c_{σ'} = 0`. Two lines,
   kills minimal direction-one witnesses at every `σ'`. *Ramification parity* (Lemma 16.1): mod
   the ramified prime `λ = 1−ζ_N` every root of unity is `≡1`, so `e_i(B) ≡ C(s',i)`; vanishing
   forces `C(s',i)` even, and Lucas gives `s' ≡ 0,1 (mod M')`. A parity obstruction for free.

**Not adopted, deliberately:** the Hankel/catalecticant eliminant atlas. Our corpus already
imported the dictionary (`merge_lemma_CA_line.md`, `descent_certificate_roadmap.md` §1), and the
author concedes (Rmk 3.83) it closes nothing. Also **Thm 10.1** (MCA ≤ max(CA, r/q) below half
distance) and **Thm 2.6** (deep-point list-to-CA conversion) are worth having but overlap our
`Nt_attack.md` A1−; treat as partial overlap, not gap.

---

## 8. Action items and what must be checked before we rely on anything

Two items warrant real work, then the standing caveats.

1. **Cross-check the gas lower bound against `7078dc8`.** My §4.1 claim that the excess over `Λ₀`
   is gas is **[DERIV, not verified]** and rests on Lam–Leung/Conway–Jones over `μ_N` for `N` a
   power of two. It must be checked against the new **`dim H ≤ ⌊m/(w+1)⌋ − 1`, maximal cosets =
   condensate** theorem (`torsion_translate_components.md`). The two constrain the same kind of
   maximal coset family and **should agree; if they do not, one of them is wrong.** This is the
   single highest-value follow-up in this audit.

2. **Run the Newton-obstruction check against our fold/prefix-slab arguments.** rs-mca
   **retracted** an earlier "all-bases non-dyadic rigidity" theorem as **false** (`slackMCA`
   Example 16.6 / Thm 16.5). The mechanism: in a punctured slab `p_4(A) − p_4(B) = 4e_1Δ`, so the
   dyadic frequency is **not** fixed by the slab unless `e_1 = 0`. Any argument of ours assuming
   prefix-slab rigidity for an arbitrary base has the same hole. Our banked fold identity
   `p_{2j}(M) = p_j(M²)` is an identity rather than a rigidity claim and looks safe (and Newton
   is invertible here since `w ≪ p`), but **`fold_descent_contraction.md` and the (R8) machinery
   should be swept for the arbitrary-base assumption explicitly.**

3. **Heed the "small-`ℓ` mirage".** `experimental/notes/l1/l1_k3_growth_refutation.md` is a
   cautionary datum aimed squarely at our methodology: an empirically flat max-fibre-type
   quantity (`k3 ≤ 7`, believed `O(1)`) turned out to **grow**, with onset only at `ℓ = 43`
   (`k3 = 8` at `ℓ=43`; `k3 = 11` at `ℓ=53, p=1061`). Their `O(1)` reading was *"a small-`ℓ`
   mirage"* from having searched only `ℓ ≤ 31`. **Our `N_sp ≤ 2` at `m=5,6` and "gas EMPTY at
   every `p ≥ 97`" at `n=16` are exactly this shape of evidence.** They are correctly tagged
   [MEASURED] in our corpus and no theorem rests on them — but the mirage should be cited
   whenever they are used for calibration.

**Standing caveats.**
- Before citing `g*` as our boundary: confirm `β = log₂|B|` vs `log₂|F|` matters for us. Our
  object is over `F_p` with `μ_n ≤ F_p^×`, so `B = F = F_p` and the distinction collapses — but
  **not checked**.
- Before importing `cs25` Thm 2.6 or 10.1: replay the proofs. A subagent read them and found no
  error; "no error found on a careful read" is not verification. `audit_rsmca_unsafe.md` §"Still
  NOT audited" item 1 remains the standing task.
- **Do not hard-code any rs-mca integer.** `audit_rsmca_unsafe.md` already carries this for
  `a₀ = 1116047`; it stands.
- **Two rs-mca results are billed in abstracts as theorem-grade but are conditional**: Paper D's
  universal cap depends on an imported Crites–Stewart conversion their own blueprint (item D3,
  p.21) says has *not yet been re-audited*; and the "free pool" ladder depends on an
  exponential-sum estimate they do not have.

---

## 9. Answering the brief's three questions in one line each

- **Proves something we list as open?** No. Their headline conjecture *is* our residue, stated as
  open. The one `A<1` upper bound (§6.3) fails prize applicability four ways.
- **Contradicts a banked [THM]?** No. Three independent confirmations (Λ₀ twice, prefix
  rigidity), zero contradictions.
- **Makes an excluded tool class work?** No. Three classes are used successfully, each in the
  direction our exclusion permits, each dying at the boundary our exclusion predicts — including
  a numerical match of the `φ(n)` norm loss to within 10%.

---

## 10. Audit coverage

| document | depth | by |
|---|---|---|
| `2026-680.pdf` (prize statement, authoritative) | pp.1–4 read; full text grepped for citations | me |
| `RS_disproof_v3.pdf` | **all 13pp read; Lemma 3.1 verified line by line** | me |
| `towards-prize.md` | full | me |
| `open-proximity.pdf`/`.tex` | provenance only — **it is the prize paper, not rs-mca's work** | me |
| `cs25_cap_v12.pdf` | ~42 of 107pp selected; 10 proofs read | subagent |
| `slackMCA_v4.pdf` | abstract, intro, theorem statements, key proofs | subagent |
| `proximity_blueprint_v3.pdf`, `snarks_v5.pdf` | substantially read; low yield | subagent |
| `readme.md`, `agents.md`, `tex/`, `scripts/`, `experimental/`, git log | broad sweep, 31 tool calls | subagent |
| envelope + floor + norm-cost numerics | **computed independently, this audit** | me |

**Not covered:** `cs25_cap_v12` Hankel atlas (pp.30–49) and §§9.3–9.9, 11 — the author concedes
these close nothing; `experimental/` bulk (4137 files) beyond the sweep; rs-mca's exact-DP
verification appendices, not replayed.
