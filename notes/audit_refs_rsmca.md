# Audit: `rs-mca/` and the prize statement against our corpus

*2026-07-21. Commissioned after eight coordinator proposals landed without a corpus check.
Question asked: does our corpus cover rs-mca's theorems and techniques, and does anything there
prove what we list as open, contradict a banked [THM], or make an excluded tool class work?
Supersedes nothing; extends `audit_rsmca_unsafe.md` (2026-07-18, layers 1–2 of the unsafe
staircase) from the numerics to the mathematics.*

---

## 0. Verdict, leading with the red flags

**All three red flags come back NEGATIVE.** Stated precisely, because the reasons matter more
than the verdict:

1. **Nothing proves anything we list as OPEN.** Every substantive result in `rs-mca/` is a
   *lower* bound (an "unsafe" certificate / counterexample). Lower bounds cannot prove (R),
   `N_sp ≤ poly(n)`, `ε = poly(n)`, or the ternary near-min split-BCH count. Their safe side
   never passes half the Johnson radius and is strictly weaker than what we already hold.
2. **Nothing contradicts a banked [THM].** Checked item by item against
   `SESSION_CLOSURES.md` §1 in §5 below. Two results are *independent re-derivations* of things
   we own (Λ₀; the monotonicity direction), which is a positive consistency check, not a clash.
3. **No excluded tool class is made to work.** Two classes on our list —
   **restricted sumsets** and **averaging over `p`** — are used by Chojecki *successfully*, and
   in both cases in the direction our exclusion says they work: bounding support from **below**
   and discarding bad primes. Our exclusions are direction-specific and survive intact. Details
   in §6; this is the most interesting finding of the audit and is **confirmatory**, not adverse.

**The single most important quantitative fact.** `RS_disproof_v3.pdf` §8 and
`cs25_cap_v12.pdf` Remark 10.11 both state, independently, that the entire Chojecki programme is
capped at radius gap

```
    g*(ρ,β) = sup{ g : H₂(ρ+g) ≥ βg },      β = log₂|B|,      g* ≈ H₂(ρ)/log₂|B|
```

**[THM, stated by the author; verified by me numerically to 3 digits, §4.3]**. That is *exactly*
our saturation boundary `A = C(n,m)/p^w > 1`, i.e. `γ ≲ 1/log p`, i.e. the KKH strip where our
corpus already records (R) as **FALSE**. At the deployed KoalaBear parameters their floor is
**vacuous for every `γ > 0.0322`, while our open window is `γ ∈ [0.0476, 0.125]`** — disjoint,
with a 1.48× margin **[MEASURED, §4.3]**. The two programmes do not touch.

**Net assessment.** `rs-mca/` is real, competent, largely sound work on the *other side* of the
problem, and it is **behind us on the side we care about**: their own stated open band at
`ρ=1/2` is `δ ∈ (0.25, 0.46787)`, a strict **superset** of our open window. Nothing here
requires a correction to our corpus. Four items are worth importing (§7).

---

## 1. What `rs-mca/` is

**[MEASURED]** Third-party, not ours. `git remote` → `https://github.com/przchojecki/rs-mca`;
author **Przemysław ("Przemek") Chojecki**, affiliation `ulam.ai`. Last commit
`c4856fa` "Replace RS-MCA Paving package with v9.2 submission". Documents dated April–July 2026,
so **current**, and contemporaneous with our campaign.

It is an independent attempt at the same Ethereum Foundation Proximity Prize, organised around
**MCA (mutual correlated agreement)** rather than worst-case list size. Its strategy is the
mirror image of ours: it pushes the **unsafe** side (explicit counterexamples pinning `δ` from
above) and hopes to meet it with a safe-side ledger. We push the **safe** side.

**Provenance correction.** `open-proximity.pdf` / `.tex` is **not Chojecki's work**. Its own
first line reads `% This is not the authors' original TeX source.` — it is a reconstruction of
the prize statement itself (Arnon–Boneh–Fenzi). The authoritative copy is `2026-680.pdf` at repo
root: **Gal Arnon, Dan Boneh, Giacomo Fenzi, "Open Problems in List Decoding and Correlated
Agreement", 6 July 2026, 55pp.** Audit `2026-680.pdf`, ignore `open-proximity.pdf`.

**Relation to ECCC TR25-169.** `2026-680.pdf` cites it as **[BCHKS25]** (Ben-Sasson, Carmon,
Haböck, Kopparty, Saraf; ePrint 2025/2055 is the twin of TR25-169) **[MEASURED, grep]**.
`cs25_cap_v12.pdf` also cites it, as Theorem 2.16, but **deliberately does not engage**: Remark
2.17 says "It is not needed for the main field-size-universal cap," and it is used only for an
optional robustness check (Prop. 5.6). `RS_disproof_v3.pdf` does **not** cite it at all, reaching
Haböck instead through Krachun–Kazanin–Haböck 2026/782. **So `rs-mca/` postdates TR25-169 but
does not respond to it.** The sibling agent auditing TR25-169 should not expect a reply here.

---

## 2. `RS_disproof_v3.pdf` — the priority document

**"Capacity-Edge Obstructions to Reed–Solomon Mutual Correlated Agreement over Smooth
Multiplicative Domains", P. Chojecki, 11 June 2026, 13pp.**

### 2.1 What is being disproved

**Conjecture 1.1** (their target): for `C = RS[F,D,ρn]` smooth-domain, `ρ ∈ {1/2,1/4,1/8,1/16}`,
for every `δ < 1−ρ`, `ε_mca(C,δ) ≤ negl(q)`; list analogue, every received word has
`≤ poly(q)` codewords within `δ`. This is the **up-to-capacity, no-slack, support-wise line
form** of the prize challenge.

**Their Remark 1.2 is scrupulous about scope** and should be quoted whenever this paper is
cited: they refute *this* form only. Formulations with explicit slack `τ`, curve variants, or a
different agreement notion are **not** refuted; their results convert into *necessary slack
floors* on those formulations.

### 2.2 Theorem 2.1, the four parts, with ranges

| part | statement | range | bears on us? |
|---|---|---|---|
| (a) error one on an interval | `ε_mca = 1` for all `δ ∈ [1−ρ−1/N, 1]` | needs `(ρN+1)((1−ρ)N−1)+1 ≥ p`, i.e. `ρ(1−ρ)N² ≳ p`, so `N ≳ √p`. Deployed: `N=2^18 | n`, BabyBear/KoalaBear/`3·2^30+1` | **No** — `γ = 1/N = 2^{-18}`, deep in the KKH strip |
| (b) error `1−1/p` | at `δ = 1−ρ−1/(2log₂n)` | full domain `D = F_p^×`, Fermat primes `p ∈ {17,257,65537}` only | **No** — toy sizes |
| (c) cyclotomic sieve | `ε_mca ≥ (log₂p)^{-6}` (inverse-polylog, non-negligible) at `δ = 1−ρ−1/N`, infinitely many `p` | `n = N = Θ(log p)`, so `w = 1` | **No** — `w=1` is the degenerate corner our `THE_RESIDUE.md` §7 explicitly rules out of scope |
| **(d) worst-case list bound** | for every `F`, every `D ≤ F^×` of order `n`, every divisor `N \| n` with `ρN ∈ ℤ`: some `z` with `u_z(x)=x^{k+a}+zx^k` (`a=n/N`) carrying `≥ C(N,ρN+1)/q` codewords at distance `1−ρ−1/N` | universal, all rates | **This is our object.** See §4 |

### 2.3 Is it sound? — Lemma 3.1 verified

The engine is **Lemma 3.1 (quotient locator)**. I checked the algebra line by line **[DERIV,
verified]**:

> `Q = D^a` of order `N`, `a = n/N`, `a | k`, `ℓ = k/a + 1`. For `A ⊆ Q`, `|A| = ℓ`,
> `Σ_{b∈A} b = −z`, put `S_A = {x ∈ D : x^a ∈ A}`. Then
> `L_A(X) = Π_{b∈A}(X^a − b) = X^{k+a} + zX^k + R_A(X)`, `deg R_A < k`.

Every step checks: `deg L_A = aℓ = k+a` ✓; second coefficient `−Σ_{b∈A}b = z` sits at degree
`a(ℓ−1) = k` ✓; all other monomial degrees are multiples of `a` hence `≤ a(ℓ−2) = k−a < k` ✓;
`L_A` vanishes on `S_A` ✓; `|S_A| = aℓ = k+a` ✓. So `u_z = −R_A` on `S_A`, a degree-`<k`
explanation on `k+a` points, i.e. radius `1 − (k+a)/n = 1 − ρ − 1/N` ✓. Distinct `A` give
distinct root sets hence distinct codewords ✓, and pigeonholing `C(N,ℓ)` sets over `q` values of
`z` gives `≥ C(N,ℓ)/q` at some `z` ✓.

**Verdict: Lemma 3.1 and Theorem 2.1(d) are correct.** Lemma 3.2 (Dias da Silva–Hamidoune) and
Lemma 3.4 (Fermat digit lemma) I did **not** verify; 3.2 is a citation to a published theorem
(Bull. LMS 26 (1994) 140–146), 3.4 is a self-contained digit argument I read but did not check
exhaustively. Their appendix A reports exact dynamic-programming verification of the finite
instances; I did not replay it (our `audit_rsmca_unsafe.md` replayed the adjacent
pricing layer independently and it passed).

**A confident title backed by a correct proof, then — but of a narrower statement than the title
suggests.** "Disproof" is accurate for Conjecture 1.1 as they state it; it is not a disproof of
anything we are trying to prove.

---

## 3. The other rs-mca documents

*(Subagent reports; page numbers theirs. I did not personally re-read these.)*

### 3.1 `cs25_cap_v12.pdf` — "Paper D v12", 107pp, the main submission reference

**Unsafe side.** Theorem 4.1 (p.49) "universal cap": needs hypothesis
`C(N,ρN+2) ≥ |B|(q/k+1)`, gives `ε_ca > (1/2k)(1−n/q)` on `δ ∈ [1−ρ−2/N, 1−ρ−1/n]`. Corollary
5.1 (p.51): `ε_mca > 2^{-86}` for `δ ∈ [1−ρ−2^{-9}, 1−ρ)` at any `q < 2^256`, `k ≤ 2^40`.
Proposition 10.8 (p.90) is the **graded-prefix generalization**, pigeonholing over `w` symmetric
coordinates rather than one: `Λ_max(m,w) ≥ C(N,m)/|B|^w`. **That is literally our (R1) fibre
count with a pigeonhole lower bound.**

**Safe side.** Theorem 9.6 (p.74): any `F`-linear code, `3r ≤ w−1` (below **one third** the
distance) ⟹ `ε_mca ≤ (r+1)/q`. Theorem 10.1 (p.86): below **half** the distance,
`ε_mca ≤ max(ε_ca, r/q)`. Theorem 10.4 (p.88): elementary CA at **half the Johnson radius**.
Corollary 10.7 (p.89): *importing* BCIKS20, `ε_mca ≤ n/q` for `δ ≤ (1−ρ)/2`.

**The safe side never reaches Johnson, let alone past it.** Their Table 5 (p.92) prints the
residue honestly: KoalaBear sextic MCA open band `(0.25, 0.46787)`. Their Open Problem 9.11
(p.76, the "aperiodic band conjecture") and Open Problem 12.2 (p.105) are the missing inputs, and
12.2 says the error-one question at gap `1/64` "remains exactly as open as before."

**Remark 10.11 (p.91)** is the closed-form envelope `g*(ρ,β)` quoted in §0 — the most valuable
single item in the paper for us. **Section 12 (p.103)** repeats it: smallest certifiable gap
`≈ H₂(ρ)/log₂q`; for `q ≥ 2^{H₂(ρ)n/2}` "the method is vacuous."

**Candour to note:** Remark 3.83 (p.49) concedes the Hankel atlas theorems "do not prove that all
rows admit small aperiodic eliminants. They make the remaining MCA safe-side task concrete." The
most novel-looking apparatus in the paper is **bookkeeping and a scanner interface, not a proof
engine.**

**Billing caveat [flagged by the subagent]:** Theorem 1.2 (p.4) bills the threshold as "known
within a factor smaller than two". The factor two *is* the entire open region. Presentational.

### 3.2 `proximity_blueprint_v3.pdf`, `slackMCA_v4.pdf`, `snarks_v5.pdf`

*(Report pending at time of writing — see §9. Nothing in the completed reports suggests these
change the picture; `slackMCA_v4` is by title the "slack floors" companion [14] cited by
`RS_disproof_v3` §8, i.e. the development of the necessary-slack theory, which by construction
lives at or below the `g*` envelope.)*

### 3.3 `towards-prize.md` / `.pdf` — the execution roadmap

Read in full. It is a **plan, not a theorem note**. Its §9 "Non-Claims" is a model of discipline
and explicitly forbids claiming "full Proximity Prize solved", "aperiodic local limit from
quotient/tangent examples", etc.

Two items in it are worth recording:

- **§0.3(2)**: "The old broad aperiodic-band conjecture is **false** below the envelope:
  identity-prefix floors produce exponentially many generic, hence aperiodic, witnesses there."
  **[Their claim.]** In our language: below the saturation boundary the gas is exponential —
  which is the KKH statement, and consistent with our corpus.
- **§0.4**: four adjacent unsafe/safe agreement pairs with next-step margins of only
  `22.2, 22.0, 3.3, 3.1` bits, and the observation that **"an unspecified `poly(n)` loss is not a
  finite certificate."** This is a fair warning about the shape of any endgame certificate and is
  worth carrying into our own security-bits ledger.

Their §2.1 finite result — `RS[F_{17^32}, H, 256]`, `|H|=512`, threshold pinned at
`LD_sw(C,506)=7`, `LD_sw(C,507)=6` — is a genuine, checkable, finite partial result. Tiny
parameters, no bearing on the asymptotic residue.

---

## 4. The one mechanism that matters, and why it cannot reach us

### 4.1 It is our Λ₀, re-derived as a lower bound

**[DERIV, high confidence]** Chojecki's quotient-locator family **is our characteristic-zero
condensate**. Dictionary:

| theirs | ours |
|---|---|
| `a = n/N` (quotient exponent) | `d₀` (least power of two exceeding `w`) — see caveat below |
| `Q = D^a`, order `N` | `μ_n/μ_{d₀}`, order `n/d₀` |
| `A ⊆ Q`, `|A| = ℓ = ρN+1` | choice of `m/d₀` cosets out of `n/d₀` |
| `S_A` = union of `ℓ` cosets of `μ_a` | the `μ_{d₀}`-coset exchange |
| `C(N,ρN+1)` | `Λ₀ = C(n/d₀, m/d₀)` |

`char0_general_mw.md:99` already states it: *"Maximised by `M` a union of cosets:
`Λ_max = C(n/d₀, m/d₀)` when `d₀ | m`."* And `lambda0_growth.md` §0 already records that **Λ₀
alone reproduces the KKH lower bound `2^{Ω(1/η)}` exactly** (`log₂(Λ₀)·η = 0.5000` to four digits
at `n=2^22`). **So the construction underlying the entire rs-mca unsafe programme was already
banked in our corpus, in closed form, and validated against KKH.**

**Caveat on the dictionary [DERIV, not verified]:** their `a` equals `w` exactly (`w = m−k = a`),
whereas our `d₀` is the least power of two *exceeding* `w`, i.e. `2w` when `w` is a power of two.
So the correspondence is not term-by-term identical, and their count `C(N,ℓ)/q ≈ 2^{H(ρ)N}/q`
exceeds our `Λ₀ ≈ 2^{H(ρ)N/2}` precisely when `2^{H(ρ)N/2} > q` — the same KKH threshold again.
**In that regime the excess over `Λ₀` is, by definition, a lower bound on our gas `N_sp`.** This
is the one genuinely new object here for us; see §7(4).

### 4.2 The `w` conditions collapse to one

Worth stating in our own vocabulary because it explains why the construction is so cheap: for a
coset-union `M`, the elementary symmetric functions `e_1,…,e_{a−1}` **vanish automatically**
(every monomial degree in `Π(X^a−b)` is a multiple of `a`), so the `w`-dimensional fibre
condition `E_w(M)=z` degenerates to the **single** linear condition `Σ_{b∈A} b = −z`. That is
the whole reason a `C(N,ℓ)/q` pigeonhole works. Any construction confined to the coset ansatz
inherits this collapse — and inherits the `g*` ceiling with it.

### 4.3 The ceiling, verified

**[MEASURED, this audit]** Solving `H₂(ρ+g) = βg`:

| `ρ` | `β=21` | `β=31` | `β=64` | `H₂(ρ)/β` at `β=31` |
|---|---|---|---|---|
| 1/2 | 0.04731 | **0.03216** | 0.01561 | 0.03226 |
| 1/4 | 0.04146 | 0.02748 | 0.01299 | 0.02617 |
| 1/8 | 0.02958 | 0.01920 | 0.00887 | 0.01753 |
| 1/16 | 0.01948 | 0.01238 | 0.00561 | 0.01088 |

Reproduces their printed `0.03216 / 0.02748 / 0.01920 / 0.01238` exactly, and confirms
`g* ≈ H₂(ρ)/log₂|B|`.

**[MEASURED]** Direct evaluation of the floor `C(N,ρN+1)/q` at `n=2^21`, `ρ=1/2`, `q=2^31`:

| `γ = 1/N` | 0.125 | 0.0625 | **0.0476** | 0.0323 | 0.0312 | 0.0250 | 0.0156 |
|---|---|---|---|---|---|---|---|
| `log₂(floor)` | −25.2 | −17.5 | **−12.6** | −2.8 | −1.9 | +5.9 | +29.6 |
| | vacuous | vacuous | **vacuous** | vacuous | vacuous | active | active |

Crossover between `γ = 0.031` and `0.025`, matching `g* = 0.0322`. **Our open window
`γ ∈ [1/log₂n, 1/8] = [0.0476, 0.125]` is entirely on the vacuous side, with 1.48× margin at the
nearest point.** The rs-mca floor is `2^{-12.6}` — a factor 6000 short — at the *closest* point
of our window, and gets exponentially worse across it.

> **Conclusion, banked.** `[DERIV, verified two independent ways — the author's own §8 scope
> statement, and my direct numerics]` **No construction in `rs-mca/` can produce a counterexample
> inside our open window `1/log n ≲ γ ≲ 1/8`.** The programmes are disjoint. This also means
> rs-mca supplies **no evidence against** (R); their `δ*` upper bounds and our target are
> compatible.

---

## 5. Red flag 2, item by item: does anything contradict a banked [THM]?

Checked against `SESSION_CLOSURES.md` §1.

| our banked [THM] | anything in rs-mca bearing on it? | verdict |
|---|---|---|
| monotonicity in `w`: `Λ_max(m,w+1) ≤ Λ_max(m,w)` | their Lemma 3.3: `ε_mca` and max list size nondecreasing in `δ`; cs25 Lemma 2.5 same | **compatible** — different variable (radius at fixed `k`, vs redundancy at fixed `m`), both trivially true, no clash |
| perfect Sidon, `P_w` is `B_2[1]` for every odd `p`, `w ≥ 2` | not addressed | no contact |
| complement duality `m ↔ n−m` | not addressed | no contact |
| the fold is a bijection `M ↔ (M²,d)` | not addressed | no contact |
| sporadic variety `V_{m,w} = π^{-1}(L)`, `dim = m−1−w`, `deg = w!` | not addressed | no contact |
| `N_sp(n,4,p) ≤ (n−3)/12` uniformly in `p` | not addressed (their `m` is `Θ(n)`) | no contact |
| condensate = torsion locus | their coset-union family **is** the torsion locus, used as a lower bound | **confirms**, does not contradict |
| char-0 classification = `μ_{d₀}`-coset exchanges (Lean, `CharZeroGeneral.lean`) | their Lemma 3.1 family is exactly this, mod `p` | **confirms** |
| `G(0) = Λ₀ + Σ_orbits|O|` (corrected form) | not addressed | no contact |
| RSR structurally absent | not addressed | no contact |
| ε = poly(n) ⟺ the residue (new, `7078dc8`) | not addressed | no contact |
| `dim H ≤ ⌊m/(w+1)⌋ − 1`, maximal cosets = condensate (new, `7078dc8`) | **their maximal construction is a coset family** — worth a targeted cross-check, see §8 | **no contradiction found**, but not exhaustively checked |

**No contradictions.** Two confirmations.

---

## 6. Red flag 3: excluded tool classes — two are used, and our exclusions survive

This is the subtlest part of the audit and the part most likely to have been a real problem.

### 6.1 Restricted sumsets (Dias da Silva–Hamidoune / Erdős–Heilbronn) — **used, works, exclusion intact**

Their Lemma 3.2 is DdS–H: `|r^∧A| ≥ min{p, r(m−r)+1}`. It is the load-bearing input for
Theorem 2.1(a),(b) and Theorem 7.3 — it is what upgrades "some `z` is bad" to "**every** `z` is
bad", giving `ε_mca = 1`.

**Our exclusion (`THE_RESIDUE.md` §5) says:** *"restricted sumsets — direction mismatch: bounds
support from below, we need max from above."*

**That is exactly what happens.** They need a **lower** bound on the support of a restricted
sumset, and DdS–H delivers it. We need an **upper** bound on a max, and DdS–H is silent. The
tool works for them for precisely the reason our note gives for why it cannot work for us.
**Our exclusion is confirmed by a live example, not threatened by one.** `restricted_sumsets.md`
and `THE_ROOT.md` §5 ("Direction mismatch … A type error, not a shortfall") already state this;
this audit supplies the empirical case.

### 6.2 Averaging over `p` — **used, works, exclusion intact**

Their Theorem 4.3 (cyclotomic sieve) counts collisions of the reduction map `θ_𝔭 : ℤ[ζ_N] → F_p`
on a ternary value family, bounding `|N_{K/ℚ}(δ)| ≤ N^{N/2}` and then the number of large primes
dividing it, plus Siegel–Walfisz and a Markov argument to keep **half the primes**.

**Our exclusions say:** *"averaging over `p`: Fubini-circular; norm relaxation loses exactly
`φ(n)`"* and *"Chebotarev/reduction: sporadics are genuinely char-`p`."*

Both hold. The `N^{N/2}` norm bound **is** the `φ(N) = N/2` loss our note names — and it is
affordable for them *only* because `N = Θ(log p)` is tiny. More decisively: **they may discard
bad primes; we may not.** The challenge fixes `p`. Their conclusion is "infinitely many `p`
fail"; ours must be "for this `p`, at every fibre." `cs25_cap_v12.pdf` §12 (p.104) concedes the
route's own weakness in the same terms: the sieve's *"prime set is given by Siegel–Walfisz and is
ineffective"*, and v12 **abandons** it. Our `Nsp_prime_dependence.md` finding that the
`p`-dependence of `N_sp` is pure density and that bad primes are the *small* ones — not a
congruence class — is the sharper statement, and it is not contradicted.

### 6.3 The rest

**[MEASURED, subagent]** Absent entirely from `cs25_cap_v12.pdf`: moment methods, geometry of
numbers/lattices, Delsarte LP, difference sets/Galois/multipliers, Sidon/`B_h[g]`, random
self-reduction, `ℓ²`/spectral/operator methods. **Explicitly disavowed:** exponential
sums/Weil/equidistribution — p.4, *"No value-set counting, exponential-sum estimate, or
equidistribution hypothesis enters"*, and the earlier value-set route reached only `q ≲ 2^150`
and was replaced. That is an independent party reaching our degree/capacity-dichotomy conclusion
by trying it and abandoning it.

**Distinguished-vs-generic fibre decomposition** appears in a weak form as Theorem 9.6's
tangent-pair / generic-pair dichotomy (p.74) and does work — but only below **one third** of the
distance, far short of Johnson, and so far short of where our version dies on the `D_2` count.
No tension.

---

## 7. Techniques and results we do not have

Four items, in descending order of value.

1. **The entropy–subfield envelope `g*(ρ,β) = sup{g : H₂(ρ+g) ≥ βg}`** (cs25 Rmk 10.11;
   `towards-prize.md` §0). We have the boundary as `A > 1` / `γ ≳ 1/log p` and as the KKH strip,
   but **not as a closed-form envelope in `(ρ,β)`**, and not with the observation that it is
   governed by the **base field `B`, not the challenge field `F`**. That subfield refinement is
   cheap, correct-looking, and is what makes the deployed extension-field rows (KoalaBear sextic)
   work with no condition relating `n` to `|F|`. Recommend adopting the closed form into
   `THE_RESIDUE.md` §1 as the sharp statement of the window's lower edge.

2. **Theorem 10.1 (cs25 p.86): below half the distance, `ε_mca ≤ max(ε_ca, r/q)`.** An
   elementary reduction stripping the support-mismatch layer off MCA. We hold an analogue
   (`Nt_attack.md` A1−, "concentration below half-distance", flagged "empty above Johnson"), so
   this is **partial overlap, not a gap** — but their form is cleaner and explicitly additive.

3. **Theorem 2.6 (cs25 p.7): deep-point list-to-CA conversion.** `Λ(RS[F,D,k+1], δ) ≤
   ⌈qε_ca/(1−η)⌉` under stated hypotheses, via simple-pole lines `f_α = U/(X−α)` for `α ∈ F∖D`.
   A quantitative bridge **from** CA/MCA **to** worst-case list size. Our corpus treats the two
   objects largely separately. `audit_rsmca_unsafe.md` §"Still NOT audited" already flagged the
   deep-point conversion as unreplayed; it remains so.

4. **An explicit gas lower bound at large `m`.** `grep` finds **no lower bound on `N_sp`/the gas
   anywhere in `notes/`**. Chojecki's construction supplies one in closed form at `m = Θ(n)`:
   `#{A ⊆ μ_N : |A|=ℓ, Σ A ≡ −z} − Λ₀`. Our gas work is at `m = 4,5,6`
   (`sporadic_variety_m5_m6.md`) plus the `w=Θ(n)` measurements in `gas_at_large_w.md`. A
   verified two-sided handle on the gas at large `m` would be new. **Caveat: it is only nonzero
   in the KKH strip**, so its value is calibration and sanity-checking, not progress on (R).

**Not adopted, deliberately:** the Hankel/catalecticant eliminant atlas. Our corpus has already
imported the dictionary (`merge_lemma_CA_line.md`, `descent_certificate_roadmap.md` §1), and the
author himself concedes (Rmk 3.83) it closes nothing.

---

## 8. What would need checking before we rely on any of this

Stated precisely, per the corpus standard.

- **Before citing `g*` as our window boundary:** confirm that `β = log₂|B|` (base field) rather
  than `log₂|F|` is the right normalisation for *our* object, which is stated over `F_p` with
  `μ_n ≤ F_p^×`, i.e. `B = F = F_p` and the distinction collapses. Likely trivial for us;
  non-trivial for the deployed extension rows. **Not checked.**
- **Before using the gas lower bound (§7.4):** verify that `#{A : ΣA ≡ −z}` genuinely exceeds
  `Λ₀` rather than being absorbed by it — i.e. that the mod-`p` solutions are not all char-0
  coset exchanges in disguise. My §4.1 argument that the excess is gas is **[DERIV, not
  verified]** and rests on the Lam–Leung/Conway–Jones classification over `μ_N` for `N` a power
  of two. **Cross-check against the new `dim H ≤ ⌊m/(w+1)⌋ − 1` theorem
  (`torsion_translate_components.md`, `7078dc8`)**, which constrains exactly this kind of maximal
  coset family — the two should agree, and if they do not, one of them is wrong.
- **Before importing Theorem 2.6 or 10.1:** replay the proofs. The subagent read them and found
  no error, but "no error found on a careful read" is not verification, and neither has been
  replayed numerically. `audit_rsmca_unsafe.md` §"Still NOT audited" item 1 is the standing task.
- **Do not hard-code any rs-mca integer.** `audit_rsmca_unsafe.md` already carries this
  instruction for `a₀ = 1116047`; it stands.
- **`slackMCA_v4.pdf` / `proximity_blueprint_v3.pdf` / `snarks_v5.pdf` remain unaudited** at time
  of writing (§9).

---

## 9. Audit coverage

| document | depth | by |
|---|---|---|
| `2026-680.pdf` (prize statement, authoritative) | pp.1–4 read; full text grepped for citations | me |
| `RS_disproof_v3.pdf` | **all 13pp read; Lemma 3.1 verified line by line** | me |
| `towards-prize.md` | full | me |
| `cs25_cap_v12.pdf` | ~42 of 107pp selected; 10 proofs read | subagent |
| `open-proximity.pdf`/`.tex` | provenance only — **it is the prize paper, not rs-mca's work** | me |
| `proximity_blueprint_v3.pdf`, `slackMCA_v4.pdf`, `snarks_v5.pdf` | **pending** | subagent |
| `readme.md`, `agents.md`, `scripts/`, `tex/`, `experimental/` | **pending** | subagent |

Sections 3.2 and §7 will need updating when the pending reports land.
