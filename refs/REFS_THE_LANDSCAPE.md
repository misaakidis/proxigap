# The reference landscape: what each paper contributes, what method it uses, and what
# this program has taken from (or got wrong about) it

*Written in answer to "I'm not sure we understand the prize correctly." §0 restates the
prize and locates every recent round against the corpus's own banked envelope — which is
the check that was missing. §1–§3 map the references. §4 names the failure mode that
produced the back-and-forth.*

---

## 0. The prize, and where the recent rounds actually sit

**The object.** `𝒞 = RS[𝔽, ℒ, k]`, `ℒ` smooth, `n = 2^20`, `k = 2^19`, `ρ ∈ {1/2,…,1/16}`,
`|𝔽| < 2^256`, `ε* = 2^{−128}`. `Λ(𝒞,δ) := max_f |Λ(𝒞,δ,f)|` (680 Def 2.8), `δ`-ball
one-sided: agreement `≥ (1−δ)n` (Def 2.3). **`δ*` must be pinned two-sided** — a proved-safe
lower bound and a proved-fail upper bound that meet.

**The corpus's banked envelope** (`notes/prize_claim_envelopes_in_phase.md`, 2026-07-22,
witness `p ≈ 2^199.9`, `n = 2^41`):

| `ρ` | Johnson | **BOUND** proved-safe | **ATTACK** proved-fail | **RESIDUAL open** |
|---|---|---|---|---|
| **1/2** | 0.2929 | **0.4180** | **0.4923** (cond.) / 0.4950 (C–S) | **(0.418, 0.492)** |
| 1/4 | 0.5000 | 0.6672 | 0.7459 | (0.667, 0.746) |
| 1/8 | 0.6464 | 0.7915 | 0.8722 | (0.792, 0.872) |
| 1/16 | 0.7500 | 0.8531 | 0.9358 | (0.853, 0.936) |

**Now locate the recent rounds on that axis** (attack side: *smaller* `δ` is *stronger*):

| round | `δ` reached at `ρ = 1/2` | vs banked attack 0.4923 / 0.4950 |
|---|---|---|
| `ACC.PHASE` gas break (gap 4157) | **0.49604** | **weaker than both** |
| corpus flagship conjecture `1/2 − 1/256 − 1/n` | 0.49608 | — |
| `ACC.KKHPROPER` (gap 8192) | **0.49219** | **≈ the banked 0.4923** |

> **This is the answer to the worry, and it is not comfortable.** The last several rounds
> worked the **attack side** and landed either *weaker* than the July envelope
> (`ACC.PHASE`) or *on top of it* (`ACC.KKHPROPER` ≈ 0.4923). **None of them moved the
> BOUND side, which is where the residual (0.418, 0.492) actually lives.** `ACC.COSETID`,
> `ACC.SQUEEZEWIDTH`, `ACC.COSETMOMENTS`, `ACC.THETASUM` are all about `Λ_max`
> *concentration* — understanding, not envelope.

**Mandatory caveat, and the next action.** The July envelope is for `p ≈ 2^199.9, n = 2^41`;
the recent rounds are for `n = 2^20, log₂p = 252.15`. The `δ`-coordinates are comparable
(relative radii at the same rate) but **the witness families differ**, so this is a strong
*indication* of duplication, not proof of it. **Reconciling the two families is the single
highest-value next action** — it decides whether the recent attack-side work added anything
at all. Until that is done, `ACC.PHASE`'s "the flagship conjecture is REFUTED" and
`ACC.KKHPROPER`'s "supersedes the phase table" should both be read as *pending
reconciliation*, not as new ground.

---

## 1. The primary chain

> **Where the digests live.** Every entry below has a full digest. They are all in `refs/`
> **except the prize paper's**, which is `notes/DIGEST_the_prize_paper.md` (737 lines) — that
> location is why it repeatedly looked missing. Digest files:
> `notes/DIGEST_the_prize_paper.md` (§1.1), `refs/DIGEST_cs25_2025-2046.md` (§1.3),
> `refs/DIGEST_kkh_eprint_2026-782.md` (§1.4), `refs/DIGEST_kambire_2604.09724.md` (§1.5),
> `refs/DIGEST_bch25_2025-2055.md` (§1.6), `refs/DIGEST_bci20_2020-654.md` (§1.2), plus
> `refs/DIGEST_wolf_1999_prime_gas.md` and `refs/DIGEST_ggsw26_2607.08516.md`.
> **The primary chain is now complete: every one of §§1.1–1.6 has its PDF in the repo and a
> digest enumerating all of its numbered items.**

> ### ⚠ The numbering cross-reference — read this before citing anything
> Downstream papers renumber. Verified at source:
> - **"BCI⁺20 Conjecture 1"** = **BCI⁺20 Conjecture 8.4**. "Conjecture 1" is *KKH's own local
>   number*; CS25 quotes it as 8.4 verbatim from the J. ACM version, matching the ePrint exactly.
> - **"BCI⁺20 Lemma 3"** = **KKH's own Lemma 3**, merely *attributed* to [BCI⁺20]. **No statement
>   of that shape exists in BCI⁺20 ePrint 2020/654 (all 61 pp. read).** KKH's own proof pointer is
>   **[BCH⁺25, Section 6]** — which is unread. Aim W4 there.
> - **"BCI⁺20 Thm 5.1"** (BCH⁺25's factor-`n` improvement target) = **BCI⁺20 Theorem 5.1**. ✔
> - **BCI⁺20's rate is `(k+1)/n` and its `k` is the *degree*, not the dimension.** Every numeric
>   comparison against the prize's `k = 2^19` must fix this off-by-one.

### 1.1 Arnon–Boneh–Fenzi, **ePrint 2026/680** — *the prize paper* (`2026-680.pdf`, repo root)
- **Contributes:** the challenge itself; the **mutual correlated agreement (MCA)** framework;
  Def 2.3 (one-sided `δ`-ball), Def 2.8 (`Λ` as a max over `f`), Fact 4.5 (`ε_ca ⟹ ε_mca`,
  correct direction), Thm 4.17/4.18 (the attack template needing a family `F` with `Λ_F`
  large).
- **Method:** reduce proximity-gap soundness to list-decodability, then to a
  *worst-case-word* list bound.
- **We used:** the definitions (verified at source), Thm 4.18 as the gas branch of
  `ACC.PHASE`, and its own admission (line 1949) that it cannot instantiate the attack.
- **Watch:** the paper's `m` is the **interleaving degree**; the corpus's `m` is the
  **agreement size**. Banked as a standing hazard; still the easiest way to misread a claim.

### 1.2 Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, **J. ACM 70(5) 2023 / ePrint 2020/654** (BCI⁺20)
`refs/bci20_eprint_2020-654.pdf` (61 pp.) — **read in full**; digest `refs/DIGEST_bci20_2020-654.md`.
- **Contributes:** **Definition 1.1** (proximity gap, the definition everything else instantiates);
  **Theorem 1.2** (RS affine spaces have a `(δ,ε)`-gap for all `δ < 1−√ρ`, with `ε_U = n/q` below
  unique decoding and `ε_J = O(n²/((ηρ)^{O(1)}q))` up to Johnson); **Corollary 1.3** (concentration
  at the divergence `δ*`); **Theorem 1.4** (correlated agreement over lines — *the* main theorem,
  and the notion the prize paper's MCA strengthens); **Theorem 1.5** (curves) and **Theorem 1.6**
  (affine spaces); **Theorem 3.1** (interleaved/distributed test); **Theorem 4.1** (`|S| > n` ⟹
  `S = 𝔽_q`); **Lemma 4.3** (the *repaired* Polishchuk–Spielman lemma); **Theorem 5.1/5.2**
  (Johnson radius, `a = Θ(n²)`); **Theorems 7.1–7.4** (weighted CA); **Theorem 8.3** (batched FRI
  soundness); and **Conjecture 8.4** — the thing KKH kills.
- **Method:** run a Reed–Solomon decoder on the *formal* word `w = u₀ + Zu₁` over `𝕂 = 𝔽_q(Z)`.
  Berlekamp–Welch below unique decoding (+ Polishchuk–Spielman to upgrade divisibility from
  fibres to the plane); Guruswami–Sudan above it, factoring `Q(X,Y,Z)` into `Y`-linear factors by
  **Hensel lifting in `𝕂̄[[X]]`** and bounding vanishing of algebraic functions via a weight
  function on an algebraic function field. Descends from **Arora–Sudan**, with `Z` pushed into the
  base field rather than treated as a third variable.
- **Findings the corpus must respect:** `ε_U = n/q` is **sharp**, by an explicit affine line
  (Remark 1.1); whether correlated agreement is *necessary* for a proximity gap is **open**, and
  the paper flags bypassing it as the route past `1−√ρ`; the §8.2 worked example runs at
  **`n = 2^20`, `q ≥ 2^256`, `ρ = 2^{−4}`** — the prize's own cell — reaching `ε_C < 2^{−133}` and
  `ε_FRI < 2^{−128}` at `s = 65`.
- **We used:** Conjecture 8.4 is the target of the whole attack literature. **Correction earned
  here:** the corpus's "Lemma 3" is KKH's number, not BCI⁺20's, and the statement is absent from
  this paper — **W4 must be re-aimed at BCH⁺25 §6.**

### 1.3 Crites–Stewart, **ePrint 2025/2046** (CS25) — `refs/cs25_eprint_2025-2046.pdf`
- **Contributes:** Conjecture 1 cannot hold above the Elias radius; **Theorem 1 / Corollary 1**
  (single field, `D ⊆ 𝔽_q` arbitrary) and **Theorem 3** (extension fields).
- **Method:** annealed/covering union bound with the `H_q(δ) ≤ 1−ρ−η` modification.
- **We used:** the gas branch of `ACC.PHASE`. **Our error, self-caught:** we first applied
  **Thm 3** at `d = 1`, but Thm 3 sits in §5 under the standing hypothesis `q_ext = q_sub^d`,
  `d ≥ 2`, and its proof twice uses "`a` not in any subfield". Re-sourced to Thm 1/Cor 1,
  which are single-field *and stronger*. **The attack number 0.4950 in §0 is theirs.**

### 1.4 Krachun–Kazanin–Haböck, **ePrint 2026/782** (KKH) — `refs/kkh_eprint_2026-782.pdf`
- **Contributes:** kills **both** BCI⁺20 Conj. 1 and BGKS20 Conj. 2 for RS over smooth
  multiplicative subgroups of prime fields, at `η = Θ(1/log n)`. Thm 1 Item 1 is a genuine
  **codeword-count** lower bound; Item 2 the proximity-gap failure. **Prop 4:** count
  `≥ p/(2n)`, i.e. `ε ≥ 1/(2n)`, needing only `β > 12/5`.
- **Method:** project `H → G` onto a subgroup of *logarithmic* size `s`; vanishing polynomials
  of `r`-subsets of `G` give `m`-gap polynomials whose leading coefficient is `c₁ = −Σ_{x∈S}x`;
  count the distinct sums. **Lemma 1** (`p > s^{s/2}` ⟹ `≥ 2^r·C(s/2,r)`) via resultants
  against `Φ_s` — equivalently a cyclotomic norm (Remark 2). **Remark 5** removes the additive
  combinatorics entirely: *different subsets have different vanishing polynomials*.
  **Appendix A** replaces it with quotienting + BCI⁺20 Lemma 3. Prime existence via
  **Thorner–Zaman** refinement of PNT in APs (the source of `12/5`).
- **We used:** `ACC.KKHPROPER`. **Our errors — four:** dropped the `2^r`; asserted `ρ = 1/2` was
  structurally exempt (that was Kambiré's restriction); called the `p > s^{s/2}` fence fatal
  when Remark 5 makes it route-specific; and imposed a spurious `β > τ+1` gate.

### 1.5 Kambiré, **arXiv 2604.09724** — `refs/kambire_2604.09724.pdf`
- **Contributes:** the explicit companion to KKH's §2, "making all bounds and parameter choices
  explicit"; concrete Linnik-based parameter chain.
- **Method:** same construction, all constants written out.
- **We used:** `ACC.KKHSIZE` — built on it *alone*, which is exactly why §1.4's four errors
  happened. **Lesson: a companion paper is not the theorem.** Digest:
  `refs/DIGEST_kambire_2604.09724.md` — it also records that `log₂ n` is a power of two in
  Kambiré's family, so **`n = 2^20` is outside his stated theorem** (20 is not a power of two);
  KKH proper carries no such restriction.

### 1.6 Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, **ePrint 2025/2055** (BCH⁺25) — `refs/2025-2055.pdf`
- **Read this session** (§§1–1.5 in full; §§2–8 proofs not yet). Digest:
  `refs/DIGEST_bch25_2025-2055.md`.
- **Contributes, positive:** Thms 1.3/1.5 drop BCI⁺20's `a` **by a factor `n`** (`a = O(1)` up
  to `δ/2`; `a = O_ρ(n/η⁵)` up to Johnson), Cor 1.4 optimal on its range.
  **Negative:** Thm 1.6 refutes Conjecture 1.2 **for every `τ`** in char 2 (random `𝔽₂`-subspace
  domain, subspace polynomials + second moment); Cor 1.7 makes Thm 1.5 tight.
- **Method:** BCI⁺20's Berlekamp–Welch/Guruswami–Sudan skeleton over `𝕂 = 𝔽_q(Z)`, but with the
  linear system made far more under-determined — *"a polynomial analogue of Siegel's Lemma"*.
- **The two items that bind this program:**
  - **Theorem 1.9** — past the Johnson radius, *proximity-gap progress requires list-decoding
    progress* ("improved bounds on the LDR are a prerequisite for any new proximity gaps
    results beyond the Johnson radius"). **This puts the corpus's `Λ_max` work on the critical
    path, not adjacent to it.**
  - **§1.4.3 (Defs 1.10/1.11, Conj 1.12, Thm 1.13)** — the prime-field limits, stated
    *conditional on an additive-combinatorics conjecture about `E^{(+ℓ)}`*, distinct-element
    sumsets of multiplicative subgroups. **That is the corpus's own central object, stated by
    the field**, and **KKH 2026/782's whole contribution is to discharge it.** Reading this is
    what makes §1.4 legible; §1.5 is its explicit-constants companion.
- **Also:** §1.5 names **[Hab25]** (RS have MCA up to the **Johnson** radius) — the bound-side
  incumbent. The banked proved-safe `0.4180` at `ρ = 1/2` is past Johnson (`0.2929`), so the
  corpus's bound side is ahead of it *for the base code*; that comparison is unchecked.
- **Next:** **§7 (prime-field proofs) is the highest-value remaining read** — it is the
  construction KKH inherits.

---

## 2. Supporting mathematics we have actually used

| ref | contributes | method | used for |
|---|---|---|---|
| **Lam–Leung**, `math/9511209` | weights of vanishing sums of `n`-th roots of unity lie in `ℕp₁+…+ℕp_k` | group ring / character theory | the crystal's rigidity; `⟨2⟩` = even-only is why dyadic domains are maximally rigid (`ACC.DIVLATTICE`) |
| **Sivek**, *Integers* 10 A31 | refinements of vanishing-sum structure | explicit constructions | `Proxigap/CosetVanishing.lean` |
| **Brakensiek–Gopi–Makam**, `2206.05256` | generic RS codes achieve list-decoding capacity | higher-order MDS / GM-MDS | the "generic is optimal" baseline the crystal must beat |
| **Wolf**, *Physica A* **274** (1999) | the prime **gap gas**: `E_n = p_{n+1}−p_n`, `kT = ln N`, `Z` = harmonic oscillator with `ℏω = 4` | Boltzmann reading of the gap histogram + Cramér cutoff | `ACC.THERMO` — our gas is a Wolf gap gas at *reciprocal* temperature (`kT = 1/ln q < 1` always) |
| **Micciancio–Regev** (via the smoothing parameter) | `η_ε(L)`; the max-vs-sum gap | Gaussian lattice sums | `ACC.THETASUM` — `Θ*` **is** `η_ε`, and the banked (DG) threshold was the max, not the sum |
| **Thorner–Zaman**, *Math. Z.* **306** (2024) | PNT in APs for smooth moduli | analytic NT | KKH's `β > 12/5` |

## 3. Present in `refs/`, identified but **not read this session**

`arxiv_2607.08516` + `gyxk_2607.10572` (digests exist),
`zhu-wan_1101.0289`, `gottig-perez-privitelli_2401.06964`, `mansfield-mudgal_2310.02950`,
`2205.05705v2`, `1807.02721v3`, `kt18_141` + `10325400` (Katz–Tiep),
`fu_local_fourier_transformations`, `laumon_1987`, `FKM_study_in_sums_of_products`.
**Listed without invented content.** Anything the corpus asserts about these rests on earlier
rounds, not on this one.

---

## 4. The failure mode that produced the back-and-forth

Every substantive reversal in the recent rounds is the **same error**: *a computable proxy
was substituted for the object, and then the substitution was forgotten.*

| the object | the proxy I used | how it broke |
|---|---|---|
| `Λ_max` of a coset | packing bound + the MDS identity | packing is **banked dead-end #2**; the identity is weaker below capacity |
| KKH's requirement | "a `2^128` codeword family" | it is `≥ n^C` **scalars**; wrong in form |
| KKH's count | Kambiré's `C(s/2,r)` | KKH's is `2^r·C(s/2,r)`, and `ρ = 1/2` is not exempt |
| `Θ*` (a **sum**) | the per-vector threshold (a **max**) | off by the kissing number; 8/12 cells flip |
| the coset load distribution | uniform-`T` importance sampling | proposal exponentially mismatched; returns 0 at `n = 64` |
| `δ*` | "the annealed radius" | `δ*` sits a million bits below it |

> **And the direction is never random: every correction moved the same way — the true object
> was larger, harder, or further away than the proxy said.** Max < sum. Companion < theorem.
> Necessary < sufficient. Annealed radius > `δ*`. That systematic sign is the single most
> useful thing the recent rounds produced, and it is a *prior* for the next ones: **when a
> proxy and the object differ, assume the object is worse until measured.**

**The second-order lesson, from §0:** the corpus's own July envelope was not consulted before
running attack-side rounds. `R309` already banked that "consult backwards" catches this class
of error, and it did — twice this session (the packing bound, the `n`-direction) — but not
before `ACC.PHASE`/`ACC.KKHPROPER`. **The envelope table in §0 should be the first thing any
prize-track round reads.**

## 5. What the recent rounds *did* earn

Stripping the re-derivations, three things survive as genuinely new:

1. **The MDS coset identity** (`ACC.COSETID`): `Σ_{e, wt≤r} C(n−wt(e), r−wt(e)) = C(n,r)` for
   every coset of every MDS code — exact, elementary, verified on 127,570 cosets, and it
   yields `Λ_max(t) ≤ C(n,t)/C(r,t)` field-free.
2. **The exact second moment of the coset load** (`ACC.COSETMOMENTS`): `E[Λ²]` in closed form
   for any MDS code at any `n`, validated to every digit — which replaced a Monte Carlo that
   provably cannot work, and gave the sub-Poisson Fano (0.38–0.55, flat in `n`).
3. **`Θ*` is the smoothing parameter, and Poisson checks the framework end-to-end**
   (`ACC.THETASUM`): dual and primal theta series agree to six decimals, 4/4 — the first
   validation of the whole `Θ*` construction — plus the max→sum correction that moves the
   (DG) crossover from `m = 8` to `m = 32`.

**All three are about `Λ_max` and `Θ*` — the *understanding* side. None of them moved the
prize envelope.** That is the honest accounting.
