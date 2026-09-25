# THE REDUCTION
### From the Proximity Prize to a single lattice theta inequality
**2026-08-16.** Self-contained. Every link is labelled **proved**, **measured**, or **conjectured**,
and every hypothesis is pinned by an explicit counterexample. Round numbers refer to
`notes/PRIZE_PROOF_ROUND*.md`.

---

## 0. What this document is

The prize (ePrint 2026/680, §1.1, and `LANDING.md`) asks for a threshold `δ*` with **matching**
safety and attack bounds at `ε* = 2^{−128}`, for unfolded Reed–Solomon on a smooth domain:

> `𝒞 = RS[𝔽_p, μ_n, k]`, `n = 256`, `k = 128` (so `ρ = 1/2`), `p ≡ 1 (mod n)`, `|𝔽| ≈ 2^{255}`.

The published window is `δ ∈ (1−√ρ, 1−ρ) = (0.29289, 0.5)`.

This document reduces the **attack half** to one inequality about one explicit lattice, and states
exactly what is missing from the **safety half**.

---

## 1. The two halves, and which one is reduced

| half | statement | status |
|---|---|---|
| **attack** | for `δ > δ*` an attack exists | essentially **done**: `δ* ≤ 1−ρ−2/n = 0.4921875`, and the residual is §6 below |
| **safety** | for `δ ≤ δ*` soundness holds | **no theorem above `1−√ρ` exists at all** (§8) |

Everything in §§2–7 concerns the attack half.

---

## 2. The attack ladder [proved / executed]

**Pontryagin lemma.** For `S ⊆ μ_n` and `H = μ_d ≤ μ_n`: `S` is a union of `H`-cosets iff `1̂_S` is
supported on the annihilator `H^⊥`, iff `p_j(S) = 0` for every `j` with `d ∤ j`. So a `μ_d`-periodic
set satisfies the first `d−1` pinning conditions **identically** — the rungs of the attack ladder are
the **subgroups of `ℤ/n`**.

**The ladder in closed form.** Rung `t = d+1` for `d ∣ n`:
`δ = 1−ρ−(d+1)/n`, family `C(n/d, (ρn+d)/d)`.

| `d` | 1 | **2** | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| `δ` | **0.4921875** | 0.4882812 | 0.4804688 | 0.4648438 | 0.4335938 | 0.3710938 | 0.2460938 |
| `log₂` family | **251.66 ✓** | **124.15** | 60.62 | 29.08 | 13.48 | 5.81 | 2.00 |

Even rungs do not exist (`t` even makes `r = ρn−1+t` odd, so `gcd(n,r) = 1`).

**Availability law.** The family at subgroup `d` is `≈ 2^{n/d}/√(πn/4d)` and must reach
`ε*|𝔽| = 2^{127}`, so `d ≤ n/log₂(ε*|𝔽|) = 2.016`. Only `d = 1` (which breaks, giving
`δ* ≤ 0.4921875`) and — barely — `d = 2`, which fails by **exactly the Gaussian normalisation of the
central binomial coefficient**, `√(πn/4) = 14.2 = 2^{3.83}`:

> `n/2 − ½log₂(πn/4) = 124.17` against `log₂(ε*|𝔽|) = 127`. **Short by 2.83 bits.**

In `n` the threshold is `n ≥ 2(log₂|𝔽| − λ) + log₂(πn/4) = 261.65`, so **`n = 256` is the last power
of two at which `δ* = 1−ρ−2/n`** (R111 §4, READING_THE_BAND).

**The attack is executable.** LANDING C.5's word is `f = Σ_{i≤q}(−1)^iλ_ix^{(r−i)m}`; at `q=1` that is
`x^{rm} − λ_1x^{(r−1)m}` with `e_1(S)` pinned to a **common value** (not to zero). Run at
`n=16, k=8`, it reproduces C.7's constant **exactly** at every in-band rung — `35 = C(7,4)` at `m=1`,
`3 = C(3,2)` at `m=2` — while a generic domain gives the background at `m=1` and **exactly `0`** at
`m ≥ 2`, since `ψ(x) = x^m` must map `ℒ` onto a subgroup (R122, R123).

**What the domain contributes.** The top rung needs only `−1 ∈ ℒ`; every deeper rung needs genuine
multiplicativity. At odd `n`, `μ_n` is statistically indistinguishable from a generic domain
(R117). Since the prize's binding rung is the top one:

> **the deployed domain's multiplicativity contributes nothing at the binding rung — only its
> involution does, and FRI's 2-power requirement forces that involution.**

---

## 3. Step 1 — the class count is an exact weighted ternary sum [proved]

Let `h = n/2 = 128`, `L = {r ∈ ℤ^h : Σ_i r_iα^i ≡ 0 mod p}` (the prime ideal `𝔭 ⊂ ℤ[ζ_n]` in the
coefficient embedding), `W(k) := C(h−k, (s−k)/2)`, `s = 130`.

> **Theorem A (R111-A).** `N(λ) = Σ_{u ∈ (L+t_λ) ∩ {−1,0,1}^h, k(u) ≡ s (mod 2)} W(k(u))`.

*Proof.* For `S ⊆ μ_n` of size `s`, `Σ_{v∈S}v = Σ_i u_i(S)α^i` with
`u_i(S) = [α^i ∈ S] − [−α^i ∈ S]`; the `h−k` pairs with `u_i = 0` are wholly in or wholly out, and
exactly `(s−k)/2` are in. ∎

*Verified* class by class at 44 primes, zero mismatches.

Two consequences: **only weights `k ≡ s (mod 2)` matter** (at the prize, only even ones — measured:
five primes at `n=16` carry only odd-weight relations and still have `N(0) = crystal`), and
`W(k)/W(0) ≈ 2^{−k}`, so **a single relation contributes `2^{−k}` of a crystal**. The criterion was
never "no ternary relation exists".

---

## 4. Step 2 — it is a lattice Gaussian, and Banaszczyk bounds every class by the crystal [proved]

For ternary `u`, `k(u) = ‖u‖²`. Let `q := max_{k>0}(W(k)/W(0))^{1/k}` and `σ := √(π/ln(1/q))`, so
`q^{‖x‖²} = e^{−π‖x‖²/σ²} = ρ_σ(x)`. Then `W(k(u)) ≤ W(0)ρ_σ(u)`, dropping the cube only adds terms,
and Banaszczyk's `ρ_σ(L+t) ≤ ρ_σ(L)` gives:

> **Theorem B (R111-B).** `max_λ N(λ) ≤ C(h, s/2)·ρ_σ(L) = crystal · Σ_{r∈L} q^{‖r‖²}`.

At the prize: `q = 0.5052001`, `σ = 2.1450`, `crystal = C(128,65) = 2^{124.1491}`.
*Verified* in all 25 rows tested at `n=16` (with truncated `ρ`, so conservatively);
Banaszczyk measured at `1.000000` over 3,078 cosets.

---

## 5. Step 3 — the residual is one number [proved]

The attack needs `max_λ N(λ) > 2^{127}`; Theorem B says this requires

> ### `ρ_σ(𝔭∖0) = Σ_{r ∈ 𝔭∖0} q^{‖r‖²} > 6.2147`,  `q = 0.5052`, `σ = 2.1450`.

Everything else in the attack half is settled. **This single number is the whole residual.**

---

## 6. What is proved about that number

| # | statement | value | round |
|---|---|---|---|
| 1 | **cyclotomic norm certificate.** `Tr(β\bar β) = φ(n)Σr_i²` and `\|N(β_r)\| ≥ p`, so by AM–GM `‖r‖² ≥ p^{2/φ(n)}` | `≥ 16` | R98/R111 |
| 2 | hence every single term is `≤ q^{16} = 2^{−15.76}`, so a violation needs `≥ 2^{18.40}` minimal vectors | — | R111 |
| 3 | **kissing bound at the certificate norm.** `‖r‖²=16` forces `(β) = 𝔭𝔞` with `N(𝔞) ≤ 2`; two generators differ by a unit of height `≤ 0.10208 < (log 5)/12`, so by **Amoroso–Dvornicich** it is a root of unity | `#{‖r‖²=16} ≤ 512` | R114-A |
| 4 | **balance.** `β, ζβ, …, ζ^{h−1}β` are equinorm and independent, so `λ_1 = ⋯ = λ_h` | — | R114-B |
| 5 | **class-group bound.** every unramified prime ideal has norm `≡ 1 (mod 256)`, so the only ideals of norm `< 257` are `𝔮_2^e`; with `h⁻(ℚ(ζ_{256})) = 10{,}449{,}592{,}865{,}393{,}414{,}737 = 2^{63.18}` and Chebyshev–Chebotarev | `λ_1² ≥ 18` off density `2^{−60.37}` | R115-A |
| 6 | **density of bad primes.** each `r` kills `≤ log\|N(β_r)\|/log P` primes | `≤ 2^{−107.53}` | R111-C |
| 7 | **best unconditional bound.** the coprime inequality `ρ_σ(A)ρ_σ(B) ≤ ρ_{σ√2}(A+B)ρ_{σ/√2}(A∩B)` applied to two conjugate primes (coprime, isometric, meeting in `𝔭𝔭'` of norm `p²`) — exactly `½·h·log₂θ(e^{−π/2σ²})` with the second factor `= 1` | `ρ_σ(𝔭) ≤ 2^{102.46}` | R119 |
| 8 | **semistability.** every rank-`j` sublattice of `𝔭` has `det ≥ p^{j/128}`; equivalently `p^{−1/128}𝔭` is a **stable** lattice of covolume 1. Proof: the maximal destabilising sublattice is canonical, hence invariant under `ζ·` (a signed permutation), hence an `O_K`-module, hence of full rank. **Item 1 is the rank-1 case.** | — | **R132** |
| 9 | random-lattice value (heuristic) | `2^{−114.07}` | R111 |

**Gap: `2^{102.46}` proved against `2^{2.64}` needed — 99.8 bits.**

Where it binds: not at the minimum (which would need `2^{191}` times its expected count) but at the
**theta peak `‖r‖² ≈ 92`**, needing `2^{121.6}` (R112). All three arithmetic inputs — certificate,
units, class group — stop at `‖r‖² ≲ 16, 16.13, 31` respectively (R115 §3).

---

## 7. Step 4 — the conjecture that closes it [conjectured]

### 7a. The primary route: semistability + Regev–Stephens-Davidowitz [R132]

> **Theorem 132-A (proved).** For `K = ℚ(ζ_N)` and any nonzero fractional ideal `I`, the lattice
> `ι(I)` is **semistable**. In particular `L̃ := p^{−1/128}𝔭` has covolume 1 and every sublattice has
> covolume `≥ 1` — it is *stable* in the sense of Shapira–Weiss / RSD / Kominers.

This removes the one obstruction to handing §5 to the literature (the objection that rescaling to
covolume 1 destroys stability is generic-lattice-true and **ideal-lattice-false**). The **named**
RSD/Dadush conjecture — `ℤ^n` maximises `Θ_L(t)` over stable lattices, every `t > 0`; proved through
rank 32 for integral unimodular `L` (Kominers, arXiv:2606.01347) — then applies verbatim at
`s = σ/p^{1/128} = 0.539163`:

> `ρ_σ(𝔭∖0) = ρ_s(L̃∖0) ≤ θ(e^{−π/s²})^{128} − 1 = ` **`0.00519854`** against the needed `6.2147` —
> ### 10.22 bits of slack, and `max_λ N(λ) ≤ 2^{124.1565} < 2^{127}` with margin 2.8435 bits.

Robust: the closure holds for every `log₂p ≥ 181.141`, so the prize's `255` has 74 bits of headroom.
Verified numerically (12 ideal lattices, `N = 8,16,32`, ranks 1..7 — **0 violations**, ratios as
tight as `1.0057`; controls: 10/10 random index-`p` sublattices violate, and non-cyclotomic ideal
lattices are unstable at rank 2).

*Reading (2026-09-25, `[D]` on a `[P]` identity).* With `L = p^{−1/128}𝔭` and `B = 0`, the Narain
partition function of the string on `ℝ^{128}/L` is `Z(it)|η|^{256} = t^{−64}Θ_L(it)Θ_L(i/t)`, so the RSD
input above is "the `SU(2)^{128}` point (`ℤ^{128}`) is hottest, at one temperature"; modular methods that
prove RSD at level 1 (Kominers, rank ≤ 32) do not compress at level `∝ p`. See
`notes/STRING_DICTIONARY_NARAIN_20260925.md` §5.

### 7b. The alternative route: Conjecture 126-A [superseded on the critical path]

> **Conjecture 126-A.** For an **integral** lattice `L` of rank `h` that is **balanced**
> (`λ_1(L) = λ_h(L)`):
> ### `det(L)·ρ_q(L∖0) ≤ C·(θ(q)^h − 1)` for all `q ∈ (0,1)`,
> conjecturally with `C = 1`, equality at `ℤ^h`.

**It closes §5.** `𝔭` is integral (a sublattice of `ℤ^{128}`) and balanced (proved, item 4 above),
`det = p = 2^{255}`, `h = 128`:

> `ρ_q(𝔭∖0) ≤ C·(θ(q)^{128}−1)/p = C·2^{−114.07}`, and §5 needs `2^{2.636}` —
> ### so any `C ≤ 2^{116.7} = 2^{0.912h}` suffices.

**An exponentially large constant is enough.** This is the reason 126-A is a better target than §5:
§5 is a statement about one cyclotomic ideal with no slack; 126-A is a statement about all balanced
integral lattices with **117 bits of slack in its constant**.

**Evidence.**

| test | result |
|---|---|
| `ℤ^h, cℤ^h, D_h, A_h`, `h=2..5`, `q ∈ {0.3, 0.5052, 0.7}` | 0 violations; `ℤ^h` equality at 1.000000 |
| `D_h` for all `h`: ratio `(θ^h + θ_4^h − 2)/(θ^h − 1)` | **provably `< 1`** since `θ_4(q) < 1` |
| **1,470 generic balanced lattices** (integral Gram, constant diagonal `a`, minimum `= a`), `h=3..5`, `det` from 2 to 197 | **0 violations**, max ratio `0.987` |

**Placement.** At `det = 1` the sharp form is exactly **Regev–Stephens-Davidowitz's
Gaussian-mass-maximality conjecture** (`Θ_Λ(q) ≤ Θ_{ℤ^n}(q)` for integral `Λ`) — proved for
unimodular Construction-A lattices and through rank 32 / even rank 40, open in general. So `C = 1` is
at least as hard as an open conjecture; the form needed here is weaker by `2^{117}`.

**Exact reformulation (Poisson).** With `L ⊆ ℤ^h` of index `N`, 126-A at `C=1` is equivalent to:

> the average of `∏_i Θ(c_i)` over the `N−1` **nontrivial** cosets of `L^*/ℤ^h` is at most its
> average over the whole torus — a cyclic subgroup of the torus must not over-sample the peak of
> `∏Θ`, with the peak itself excluded.

---

## 8. The safety half — what is missing

**Nothing above `1−√ρ` is known.** LANDING §11: any safety theorem past Johnson requires new
list-decoding bounds, and none exist for smooth domains. Quantitatively (R121):

`E_w|Λ(w,δ)| = p^{k−n}Σ_{i≤T}C(n,i)(p−1)^i` exactly, so safety is a **max-to-mean** bound:

| rung | `δ` | `log₂` mean | **`log₂` max/mean required** |
|---|---|---|---|
| 1 | 0.4960938 | −3.34 | 130.34 |
| **2** | **0.4921875** | −258.37 | **385.37** |
| 3 | 0.4882812 | −513.43 | 640.43 |

At `n=16` that ratio is measured at **1.8**. No small-parameter experiment can see the safety side.

**But the two halves are the same inequality.** At rung 3 the required ratio is `2^{640.43}`; the
crystal achieves `2^{124.15}/2^{−513.43} = 2^{637.58}` — **short by exactly 2.85 bits**, the same
number, reached without mentioning ternary vectors, ideal lattices or the fold. And
`max_λ N(λ)` is precisely the coset-structured part of `max_w|Λ|`. The halves differ only in the
quantifier: **structured words versus all words.**

**Exact criterion for the list (R125).** For `|A| = k+j`, `B = ℒ∖A`, `b = |B|`: since
`π_A(x)π_B(x) = x^n−1`, `π_A'(v) = nv^{−1}/π_B(v)`, and interpolability becomes

> `Σ_l (−1)^l e_l(B)·Ĝ(b−l+i) = 0`, `i = 0..j−1`, where `Ĝ` is the DFT of `g_v = v·w_v`.

So `max_w|Λ|` is bounded by the number of the `C(n,b)` points `(e_1(B),…,e_b(B)) ∈ 𝔽_p^b` on a
codimension-`j` affine subspace — an incidence problem on the symmetric-function image.
**[CORRECTED, R133]** This is an *upper bound*, not an identification: the criterion counts subsets,
and `#subsets = Σ_{c∈Λ}C(agree(w,c),k+j) ≥ |Λ|`. The incidence maximum is the trivial **ceiling
`C(n,b)`, attained exactly on the code** — for `w = P ∈ 𝒞`, `Ĝ(m) = n·P_{n−m−1}` is supported on
`{n−k,…,n−1}`, precisely the complement of the window `{0,…,n−k−1}` the criterion reads, so every
condition is vacuous while `|Λ| = 1` (measured at `n=16`, `j=1,2,3`: `11440/11440`, `8008/8008`,
`4368/4368` subsets against `|Λ| = 1`). **The incidence route is closed unless `w ∉ 𝒞` is imposed,
and with it nothing has been reduced.** R125's `715` is *not* affected: measured, its subset count
and its distinct-codeword count are both exactly `715`.
At `j=1` the optimum is the word `w = x^{n−1} + x^k`, family `{A : ∏_{u∉A}u = const}`, size exactly
`C(n, n−k−1)/n` (verified: 715, 66, 8398 at `n=16,12,20`). The factor `1/n` exists because
`e_b(B) = ∏_{u∈B}u ∈ μ_n` takes only `n` values; **every other `e_l` ranges over `𝔽_p`, so the bonus
is one-shot** and lands on the rung that was already free.

---

## 9. The counterexamples that pin every hypothesis

| dropped hypothesis | counterexample | damage |
|---|---|---|
| balance (keep `det` + `λ_1`) | `c·Λ_{48} ⊥ 4ℤ^{79} ⊥ 2^{63}ℤ`: dim 128, `det = 2^{255}`, `λ_1² = 16` | `ρ_σ(L∖0) = 485,879` vs target `6.215` (R114) |
| balance (keep integrality + `det`) | `Pℤ ⊕ ℤ^{h−1}` | ratio `44.4 … 443.7`, growing like `P/θ` (R126) |
| the involution in `ℒ` | `μ_n` for `n` odd | crystal vanishes; indistinguishable from generic (R117) |
| multiplicativity, at `m ≥ 2` | any generic domain | fold family is exactly `0` (R123) |
| ladder tightness | `w = x^{n−1}+x^k` | beats C.5 by `20×` at `j=1` (R124) — but one-shot (R125) |

Also closed with reasons: Cohn–Elkies LP (infeasible in two lines), the modular/Siegel–Weil route
(gives the genus average, never one member's Petersson norm), Freiman (doubling constant `2^{330}`),
second moment over primes (`E[ρ²] ≤ 2^{36}` against a mean of `2^{−106.6}`), the fold recursion
(the certificate is its fixed point), and averaging over `α` (exactly vacuous — all `L_α` are
isometric).

---

## 10. Open problems, ranked

1. **Conjecture 126-A with `C = 2^{0.9h}`.** Closes the attack half. Self-contained lattice theory;
   the hypothesis is proved for `𝔭`; the necessity of the hypothesis is demonstrated twice; 1,470
   generic tests pass. Still needs a `139.8`-bit gain over the trivial bound `θ(q)^h−1`, where the
   best available tool (R119) gains `38.5`.
2. **A past-Johnson list bound for smooth domains.** Closes the safety half. R125's incidence
   criterion is the sharpest available formulation.
3. **Is `max_w|Λ|` equal to crystal + background?** Measured at one cell (`n=16, p=6529`): best found
   `38` against crystal `35` and background `1.75`. Establishing this would be the first exact
   safety statement.
4. **Identify the `j ≥ 2` optimum** in R125's framework. Sparse `Ĝ` supports give `7` at `n=16`; a
   dense `Ĝ` is unexplored.

---

## 11. Status of each link

| § | link | status |
|---|---|---|
| 2 | ladder, availability law, `δ* ≤ 0.4921875` | **proved**; attack executed at `n=16` |
| 3 | Theorem A | **proved**; verified 44 primes |
| 4 | Theorem B | **proved**; Banaszczyk standard |
| 5 | residual `ρ_σ(𝔭∖0) ≤ 6.2147` | **exact restatement** |
| 6 | items 1–8 | **proved**; items 5–6 are density statements about *most* primes, not the prize's field |
| **7a** | **Theorem 132-A (semistability of `ι(I)`)** | **proved**; verified 12 lattices × 7 ranks, 0 violations; controls 10/10 violate |
| **7a** | RSD/Dadush stable-lattice conjecture | **conjectured, named, external**; proved to rank 32 (unimodular). Closes §5 with 10.22 bits of slack |
| 7b | 126-A | **conjectured**; tested, never violated — **no longer needed** for `𝔭` |
| 8 | safety half | **open**; no theorem above `1−√ρ` |

**The prize is not proved.** The attack half is reduced to §5, and §5 to a *named external
conjecture* — under RSD the `d = 2` rung provably carries no attack, so the ladder terminates at
`d = 1` and `δ* = 1−ρ−2/n = 0.4921875` is the attack half's final answer. The safety half is
untouched: the reduction says what it would take, not that it can be done.
