# SYNTHESIS — ROUNDS 111–131
### Everything found this session, with status labels
**2026-08-16.** Companion to `THE_REDUCTION.md` (the chain) and `READING_THE_BAND_20260816.md` (the
band). This is the complete record: findings, insights, corrections, closed routes, and what a
successor should pick up. Every claim is **proved**, **measured**, or **conjectured**.

---

## 0. The headline

**The prize is not proved.** The window `(1−√ρ, 1−ρ) = (0.29289, 0.5)` is unchanged, and there is
still no safety theorem anywhere above Johnson.

What changed: the **attack half** was reduced to a single inequality about one explicit lattice, that
inequality was given four independent proved partial results and one clean conjecture, and the
**safety half** was shown to be *the same inequality with a different quantifier*. The prize is now
one statement, not two problems.

> ### The residual
> `ρ_σ(𝔭∖0) = Σ_{r ∈ 𝔭∖0} q^{‖r‖²} ≤ 6.2147`,  `q = 0.5052`, `σ = 2.1450`,
> `𝔭 ⊂ ℤ[ζ_{256}]` the prime of norm `p ≈ 2^{255}` in the coefficient embedding.
>
> **Proved: `2^{102.46}`. Needed: `2^{2.64}`. Heuristic truth: `2^{−114.07}`.**
> Gap 99.8 bits; slack in the statement itself 116 bits.

---

## 1. The band, and what `δ*` is

**The Pontryagin lemma [proved].** For `S ⊆ μ_n`, `H = μ_d`: `S` is a union of `H`-cosets ⟺ `1̂_S`
is supported on `H^⊥` ⟺ `p_j(S) = 0` for all `j` with `d ∤ j`. So a `μ_d`-periodic set satisfies the
first `d−1` pinning conditions **identically** — the attack ladder is the **subgroup lattice of
`ℤ/n`**, and LANDING C.5's "one more rung costs one more pinned symmetric function" is paid for by
periodicity.

**The ladder in closed form [proved, and executed].** Rung `t = d+1` for `d ∣ n`:
`δ = 1−ρ−(d+1)/n`, family `C(n/d, (ρn+d)/d)`.

| `d` | 1 | **2** | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| `δ` | **0.4921875** | 0.4882812 | 0.4804688 | 0.4648438 | 0.4335938 | 0.3710938 | 0.2460938 |
| `log₂` family | **251.66 ✓** | **124.15** | 60.62 | 29.08 | 13.48 | 5.81 | 2.00 |

- **Even rungs do not exist**: `t` even makes `r = ρn−1+t` odd, so `gcd(n,r) = 1`.
- **Availability law**: family `≈ 2^{n/d}/√(πn/4d)` must reach `ε*|𝔽| = 2^{127}`, so
  **`d ≤ n/log₂(ε*|𝔽|) = 2.016`** — only `d=1` (breaks) and barely `d=2`, which fails by exactly
  `√(πn/4) = 14.2 = 2^{3.83}`.
- **In `n`**: the threshold is `n ≥ 2(log₂|𝔽|−λ) + log₂(πn/4) = 261.65`, so **`n = 256` is the last
  power of two at which `δ* = 1−ρ−2/n`.**

**Agreement with [CS25] to five decimals.** The repaired Conjecture 3 puts safety at
`H_q(δ) < 1−1/n−ρ`. The rung-2 attack sits **outside** it by `1.46×10^{−5}`; the rung-3 rung sits
inside by `3.9×10^{−3}`. They coincide because `H_q(δ) ≈ δ + 1/log₂|𝔽|`, so the two forms agree
exactly when `log₂|𝔽| = n` — and the prize has 255 against 256.

**Reading**: `δ* = 0.4921757…` (the entropy-form root), the rung-2 attack at `0.4921875` is the
matching upper bound, and the gap is `1.2×10^{−5}`. *(Inference, not proof.)*

---

## 2. The reduction — attack half

**Theorem A [proved; verified class-by-class at 44 primes].** With `h = n/2`, `L = 𝔭`,
`W(k) = C(h−k,(s−k)/2)`:
> `N(λ) = Σ_{u ∈ (L+t_λ) ∩ {−1,0,1}^h, k(u) ≡ s (mod 2)} W(k(u))`.

*Proof:* `Σ_{v∈S}v = Σ_i u_i(S)α^i` with `u_i(S) = [α^i∈S] − [−α^i∈S]`; the `h−k` pairs with `u_i=0`
are wholly in or out, and `(s−k)/2` are in. ∎

Consequences: **only weights `k ≡ s (mod 2)` matter** (measured: five primes at `n=16` carry only
odd-weight relations and still have `N(0) = crystal`); and `W(k)/W(0) ≈ 2^{−k}`, so **a single
relation contributes `2^{−k}` of a crystal — the criterion was never "no ternary relation exists".**

**Theorem B [proved].** `k(u) = ‖u‖²` for ternary `u`, so `W(k(u)) ≤ W(0)ρ_σ(u)` is a Gaussian;
dropping the cube only adds terms; Banaszczyk's `ρ_σ(L+t) ≤ ρ_σ(L)` gives
> `max_λ N(λ) ≤ C(h,s/2)·ρ_σ(L) = crystal · Σ_{r∈L}q^{‖r‖²}`.

Verified in all 25 rows at `n=16`; Banaszczyk measured at `1.000000` over 3,078 cosets.

**Where the residual binds [measured].** Not at the minimum — a violation there needs `2^{191}` times
the expected count — but at the **theta peak `‖r‖² ≈ 92`**, needing `2^{121.6}`. A single vector
would need `‖r‖² ≤ 2`, and the certificate forbids it (`≥ 16`). Heuristically `λ_1(𝔭)² ≈ 124`, so
**`𝔭`'s real shortest vectors are `2^{121}` times too long to matter** — that, not cancellation, is
what the 114-bit margin is.

---

## 3. What is proved about the residual

| # | statement | value | round |
|---|---|---|---|
| 1 | **norm certificate**: `Tr(β\barβ) = φ(n)Σr_i²` and `\|N(β_r)\| ≥ p`, so `‖r‖² ≥ p^{2/φ(n)}` | `≥ 16` | R98/R111 |
| 2 | hence each term `≤ q^{16} = 2^{−15.76}`; a violation needs `≥ 2^{18.40}` minimal vectors | — | R111 |
| 3 | **kissing bound at the certificate norm** via **Amoroso–Dvornicich** | `≤ 512` | R114-A |
| 4 | **balance**: `λ_1(𝔞) = ⋯ = λ_h(𝔞)` for every ideal lattice | — | R114-B |
| 5 | **class group**: every unramified prime ideal has norm `≡ 1 (mod 256)`, so norm `≥ 257 = 2^8+1`; only ideals of norm `< 257` are `𝔮_2^e`; with `h⁻ = 2^{63.18}` and Chebotarev | `λ_1² ≥ 18` off density `2^{−60.37}` | R115-A |
| 6 | **density of bad primes**: each `r` kills `≤ log\|N(β_r)\|/log P` primes | `≤ 2^{−107.53}` | R111-C |
| 7 | **best unconditional bound**, via the coprime inequality | `2^{102.46}` | R119 |
| 8 | random-lattice value *(heuristic)* | `2^{−114.07}` | R111 |

**Theorem 114-A in detail.** `‖r‖² = 16` forces `|N(β)| ∈ {p,2p}`, so `(β) = 𝔭𝔞` with `N(𝔞) ≤ 2`
and `𝔭𝔞` is **principal**; two generators differ by a unit `u` with `Σ_c(log(b_c/16))² ≤ 5.335`,
hence `h(u) ≤ 0.10208 < (log 5)/12`, so by Amoroso–Dvornicich (`ℚ^{ab}` has the Bogomolov property)
`u` is a root of unity. Exact domain: `log₂p ≥ 254.55`, and the prize's `2^{255}` is inside.

**Theorem 119-A [proved, apparently new].** For lattices `A,B ⊆ ℝ^h` and any `σ`:
> `ρ_σ(A)·ρ_σ(B) ≤ ρ_{σ√2}(A+B)·ρ_{σ/√2}(A∩B)`.

*Proof:* reparametrise by `u = a−b ∈ A+B`; for fixed `u` the `a` range over a coset of `A∩B`;
complete the square `‖a‖²+‖a−u‖² = 2‖a−u/2‖²+‖u‖²/2`; apply Banaszczyk. ∎ Verified 0 violations in
4,535 trials. Applied to two conjugate primes (coprime, **isometric**, meeting in `𝔭𝔭'` of norm
`p²`, whose certificate is `251` and whose exact tail is `2^{−176}`) it gives `2^{102.46}`.
`k = 2` is optimal: the `k`-fold version has `min Q = 1−1/k → 1` and degrades to trivial.

---

## 4. The conjecture that closes it

> **126-A.** For an **integral** lattice `L` of rank `h` that is **balanced** (`λ_1 = λ_h`):
> `det(L)·ρ_q(L∖0) ≤ C·(θ(q)^h − 1)`, conjecturally `C = 1`, equality at `ℤ^h`.

**It closes the residual**: `𝔭` is integral and balanced (proved), so
`ρ_q(𝔭∖0) ≤ C·2^{−114.07}` against `2^{2.636}` — **any `C ≤ 2^{116.7} = 2^{0.912h}` suffices.
An exponentially large constant is enough.**

**Evidence.** `ℤ^h, cℤ^h, D_h, A_h` at `h=2..5`, three `q`: 0 violations, `ℤ^h` equality at
`1.000000`; `D_h`'s ratio `(θ^h+θ_4^h−2)/(θ^h−1)` is **provably `< 1`**; and **1,470 generic
balanced lattices** (integral Gram, constant diagonal `a`, minimum `= a`, `h=3..5`, `det` 2–197):
**0 violations, max ratio 0.987.**

**Placement.** At `det = 1` the sharp form is exactly **Regev–Stephens-Davidowitz's
Gaussian-mass-maximality conjecture** — proved for unimodular Construction-A and through rank 32/40,
open in general. So `C=1` is at least as hard as an open conjecture; the form needed is weaker by
`2^{117}`. **That is why 126-A is a better target than the residual itself**: the residual is a
statement about one cyclotomic ideal with no slack; 126-A is about all balanced integral lattices
with 117 bits of slack in its constant.

**Poisson reformulation [exact].** 126-A at `C=1` ⟺ the average of `∏_iΘ(c_i)` over the `N−1`
**nontrivial** cosets of `L^*/ℤ^h` is at most its average over the whole torus.

---

## 5. The safety half

**Nothing above `1−√ρ` is known**, confirmed at primary source: [KRZ26] Kumar–Ron-Zewi,
arXiv:2603.03841 (Mar 2026, 92pp) states verbatim that finding explicit evaluation points achieving
capacity "constitutes a major open problem."

**Safety is a max-to-mean bound [proved].** `E_w|Λ(w,δ)| = p^{k−n}Σ_{i≤T}C(n,i)(p−1)^i` exactly, so:

| rung | `δ` | `log₂` mean | **`log₂` max/mean required** |
|---|---|---|---|
| 1 | 0.4960938 | −3.34 | 130.34 |
| **2** | **0.4921875** | −258.37 | **385.37** |
| 3 | 0.4882812 | −513.43 | 640.43 |

At `n=16` that ratio measures **1.8**. **No small-parameter experiment can see the safety side.**

**But both halves are the same inequality.** At rung 3 the required ratio is `2^{640.43}`; the
crystal achieves `2^{124.15}/2^{−513.43} = 2^{637.58}` — **short by exactly 2.85 bits**, reached
without mentioning ternary vectors, ideal lattices or the fold. `max_λ N(λ)` is precisely the
coset-structured part of `max_w|Λ|`. **The halves differ only in the quantifier: structured words
versus all words.**

**The exact list criterion [proved, R125].** Since `π_A(x)π_B(x) = x^n−1`, `π_A'(v) = nv^{−1}/π_B(v)`,
so interpolability of `w|_A` becomes
> `Σ_l (−1)^l e_l(B)·Ĝ(b−l+i) = 0`, `i = 0..j−1`, `Ĝ` = DFT of `g_v = v·w_v`.

So `max_w|Λ|` is **the maximum number of the `C(n,b)` points `(e_1(B),…,e_b(B))` on a
codimension-`j` affine flat**. The decision version is **`SSS(d)`, Symmetric Subset-Sum**
([GGG16] Gandikota–Ghazi–Grigorescu, FOCS'16, arXiv:1611.03069, Def 2.3) — their `d` is exactly the
corpus's surplus, so **the prize's binding rung is `d = 3`, the largest surplus with a hardness
proof.**

---

## 6. The attack, executed

Three rounds turned LANDING C.5–C.7 from a citation into a working model.

- **The correct word** is `f = Σ_{i≤q}(−1)^iλ_ix^{(r−i)m}`; at `q=1`, `f = x^{rm} − λ_1x^{(r−1)m}`,
  pinning `e_1(S)` to a **common value**, not to zero.
- **C.7's constant is hit exactly** at every in-band rung: `35 = C(7,4)` at `m=1`, `3 = C(3,2)` at
  `m=2` (`n=16, k=8, p=6529`), while generic domains give the background at `m=1` and **exactly 0**
  at `m ≥ 2`.
- **Design rule for any future cell**: need `n > 2/(√ρ−ρ) = 9.66` (else the band holds no rung) *and*
  `p > C(n,r)/crystal` (else the background swamps it). Violating either makes the measurement blind
   — which is what went wrong twice.
- **`max_w|Λ| ≈ crystal + background`**: best found 38 against crystal 35 and background 1.75. The
  crystal is the dominant structured term but **not** exactly the maximum.

**The ladder is not tight [R124–R125].** The word `w = x^{n−1} + x^k` gives family
`{A : ∏_{u∉A}u = const}` of size **exactly `C(n,n−k−1)/n`** (715 at `n=16`, 66 at `n=12`, 8398 at
`n=20`) — **20× the C.5 value** at the `j=1` rung, and a factor 89 over generic domains. The `1/n`
exists because `e_b(B) = ∏_{u∈B}u ∈ μ_n` takes only `n` values while every other `e_l` ranges over
`𝔽_p`, so **the bonus is one-shot**: `j=1 → 715`, `j=2 → 7`, `j=3 → 1`. It lands on the rung that
was already free, so `δ* ≤ 0.4921875` survives — **now with a mechanism, not an absence of
counterexamples.**

**Refinement [R131]**: class sizes are constant on cosets of `⟨b⟩ ≤ ℤ/n`, so `gcd(b,n)` bounds the
number of **distinct class sizes**; when `gcd(b,n) = 1` the shift acts transitively and every class
has **exactly** `C(n,b)/n` members. At the prize's `j=1` rung `gcd(127,256) = 1` — the clean case.

---

## 7. What the domain contributes

**The top rung is bought by the involution alone; multiplicativity buys every rung below it.**

| rung | needs | available to |
|---|---|---|
| `m=1, q=1` (antipodal, full resolution) | only `−1 ∈ ℒ` | **any negation-closed domain** |
| `m ≥ 2` (the fold) | `ψ(x)=x^m` onto a subgroup | **only a multiplicative subgroup** |

Measured: at odd `n`, `μ_n` is statistically indistinguishable from a generic domain; at `m ≥ 2` a
generic domain gives exactly 0. And the prize's binding rung is the top one, so:

> **the deployed domain's multiplicativity contributes nothing at the binding rung — only its
> involution does, and FRI's 2-power requirement forces that involution.** A negation-closed
> non-multiplicative domain has the same `δ*`; a domain avoiding negation-closure collapses the top
> rung from `2^{124.15}` to `2^{−3.4}`.

**And `μ_n` is the *cleanest* negation-closed domain**: exactly at the crystal with zero accidental
extras in all 14 primes tested, while random negation-closed domains routinely exceed it. That is
the coding-side shadow of "the ideal lattice is sparser in short vectors than a random lattice"
(measured ratios 0.70–0.96 at `h=16`), and it gives the band one sentence:

> **The prize's domain is simultaneously the source of the attack and the reason it falls short.**
> It has the involution, so the crystal `2^{124.15}` exists; it is a prime-ideal lattice, so it has
> essentially no arithmetic accidents. The 2.85 bits is the gap between what the involution gives
> free and what the accidents would have to supply.

**The derandomisation gap, quantified [R118].** For a domain with `m` antipodal pairs,
`maxclass(m) = max{C(m,j) : max(0,⌈(s−n+2m)/2⌉) ≤ j ≤ min(m,s/2)}`. Verified exactly at large `m`.
At the prize, breaking `63` pairs leaves `2^{61.65}` — **not** the baseline; reaching it takes `127`
of `128`. And a random `n`-subset has `E[#pairs] = n²/(4(p−1)) = 2^{−241}`, so **[GGSW26] Thm 1.2's
"random evaluation points" excludes every FRI domain**, for that one structural reason.

---

## 8. Closed routes, with reasons

| route | why it fails |
|---|---|
| **det + `λ_1` alone** | `c·Λ_{48} ⊥ 4ℤ^{79} ⊥ 2^{63}ℤ`: dim 128, `det = 2^{255}`, `λ_1²=16`, `ρ = 485,879`. Leech version 4.979 — a *near miss* at 0.80 of target |
| **det alone** | `pℤ ⊕ ℤ^{127}` gives `2^{139.79}` |
| **Cohn–Elkies LP** | infeasible in two lines: `ĝ ≤ 0` off 0 ⟹ `g ≤ 0` everywhere, contradicting `g ≥ ρ_σ > 0` |
| **modular / Siegel–Weil** | gives the mass-weighted *average* over the genus, never one member's Petersson norm |
| **valuation counting** | unrolls to `2^{135.6}` — the same as averaging over `α` |
| **averaging over `α`** | **exactly vacuous**: Galois acts by signed permutations, so all `L_α` are isometric |
| **Freiman** | doubling constant `≤ 2^{330}`; rank bound vacuous |
| **second moment over primes** | `E[ρ²] ≤ 2^{36}` against a mean of `2^{−106.6}` |
| **the fold recursion** | the certificate is its **fixed point**: `‖r‖² ↦ (‖r‖²)²` and `p^{2/d} ↦ p^{4/d}` |
| **the fold, single step** | `2^{104.62}` — worse than R119; the certificate rises to 251 but the nome rises to `√q` and the ambient tail is `2^{66.02}`, not 1 |
| **deeper rungs (`d ≥ 4`)** | `q_d = 2^{−1/ν(d)}`; `d=2` is the **only ternary level** (`#deviant cosets = ‖u‖²`), so `q → 1` and the theta blows up faster than the target relaxes: short 238.7 bits vs 99.6 |
| **Li–Wan / subset-sum literature** | their sieve computes `e_k(z(w))` — this programme's own object since R88 — so it reproduces R103/R108 and stops there |
| **folding to FRS** | `Λ_RS(δ) ≤ Λ_{FRS,s}(sδ)` needs `δ ≤ 0.0062` at optimum — 40× below unique decoding |
| **derandomising [GG25]/[GGSW26]** | vacuous at the prize's parameters *independently* of the domain: reaching `δ=0.488` needs `\|𝔽\| ≳ 2^{142,000}`, and at `2^{255}` the best radius is `0.2843` — **below Johnson** |

**Every structural feature of the domain is worth about the same 37 bits** — conjugate primes 38.5,
the fold 36.3, the norm certificate 0 — and the target needs 138.3. That is strong indication no
single-structure argument closes it, and that **balance**, which none of those three uses, is the
different ingredient.

---

## 9. Self-corrections

Fifteen this session. Recorded because the pattern is the calibration.

1. **max-class law is false** without a threshold hypothesis (`n=16, p=113`: `N(1)=120 > N(0)=102`).
2. **R109's table**: five of its eight primes are exceptional; its "trend in `p`" was a trend in
   exceptionality.
3. **111-E refuted** — my own backwards-guess, killed by an extremal 48-dimensional lattice.
4. **Discriminant off-by-one**: `|d_K| = 2^{896}`, root discriminant exactly `n/2 = 128`.
5. **READING_THE_BAND §2(iv) corrected**: the top rung is the involution, not the subgroup chain.
6. **R94's "63 pairs" corrected**: breaking 63 leaves `2^{61.65}`; you need 127 of 128.
7. **Strategic reading corrected**: the two halves are one inequality, so the attack-side rounds were
   not spent on the wrong half.
8. **The `x^r` word** was `q=0`'s, whose window forces `r=k`; and I pinned `e_i` to **zero** instead
   of to a common value. Both produced a spurious `|F| = 0`.
9. **R121's search** stalled at 0 — a uniformly random `w` has an empty list and empty neighbours, so
   the hill climb had no gradient.
10. **The "`p^{3.0}` exponent"** was an artifact: with `max` at its floor, `max/mean = 1/mean`.
11. **`A_2` "violation"**: `det(A_h) = √(h+1)` is not an integer and I rounded it.
12. **The fold bound**: I claimed `2^{38.6}` by assuming a tail was negligible; it is `2^{66.02}`.
    A certificate bounds the smallest norm — whether the tail is negligible depends on the *nome*.
13. **The margin table**: the "trivial bound" `θ(q)^{n/d}` is the `d=2` bound and does not carry;
    corrected, it is `≈ 2^{252}` at every rung, i.e. just "max ≤ total".
14. **The inequality test** reported violations because it truncated the sumset.
15. **The subagent's `gcd` correction** refuted — it confused the orbit of one value under shifts
    with the image of the whole map.

**The shared pattern**: extrapolating a quantity from a regime where it was measured to one where it
was not — usually by assuming a tail, a bound, or a structure carries when the governing parameter
has changed underneath it.

---

## 10. Literature, from the subagent

- **[KRZ26]** arXiv:2603.03841 — confirms LANDING §11 at source.
- **Guruswami–Xing** (STOC'13 / JACM 69(2)) — the *one* beyond-Johnson list bound for a fixed,
  explicit, structured domain: RS over **subfield** evaluation points, consuming Frobenius as free
  folding. `𝔽_p` has no proper subfield, so it fails **by hypothesis, not by parameter**. LANDING
  §5.1's "not for structured domains" is too strong as written.
- **[GGG16]** arXiv:1611.03069 — `SSS(d)` is R125's object verbatim. Four thresholds collapse onto
  `d=1`: ML decoding, R121's first-moment crossing, Cheng–Wan's discrete-log barrier, and [GV05]'s
  NP-hardness — all the same counting inequality.
- **Both literatures fail for one reason**: [GGG16] needs the evaluation set as *input*;
  [BGM23]/[AGL24] need it *random*. **Both quantify over it; the prize fixes it.**
- **PTE**: pushing past `d = ω(log N)` needs Prouhet–Tarry–Escott solutions of size `o(2^k)`, citing
  Borwein–Ingalls on minimising cyclotomic norms — R98's archimedean object. The folklore that all
  known **ideal PTE solutions are symmetric** is the `μ_n`-shadow of this programme's conjecture that
  nothing beats the antipodal crystal. Encouraging and discouraging in equal measure.
- **Cesaratto–Matera–Pérez** (Combinatorica, arXiv:1408.7014) — factorisation patterns on linear
  families; literally R125's object with `μ_n` replaced by `𝔽_q`; **absent from the corpus**, and
  useless here because restricting roots to `μ_{256}` cuts the family to relative density
  `2^{−32,000}`.
- **[CW08]** Cheng–Wan arXiv:0802.1220 — their stated open problem ("positive rate, relative radius
  `< 1`") **is the prize's attack side**, answered by the corpus at rate 1/2, radius 0.9766.
- **Two corpus fixes**: an internal contradiction (`audit_TR25-169.md` §3 vs
  `yuan_zhu_syndrome_space.md` §2 — the latter is right); and [GR06] Thms 6.10/6.13 unverified
  (font-garbled source).

---

## 11. Open problems, ranked

1. **126-A with `C = 2^{0.9h}`.** Closes the attack half. Self-contained lattice theory; hypothesis
   proved for `𝔭`; necessity demonstrated twice; 1,470 generic tests pass. Still needs a `139.8`-bit
   gain where the best tool gains `38.5`.
2. **A past-Johnson list bound for smooth domains.** Closes the safety half. R125's incidence
   criterion is the sharpest formulation; `SSS(d)` is its name.
3. **Is `max_w|Λ| = crystal + background`?** Measured at one cell: 38 vs 35 + 1.75. Would be the
   first exact safety statement.
4. **The `j ≥ 2` optimum in R125's framework.** Sparse `Ĝ` gives 7 at `n=16`; dense `Ĝ` unexplored.
   The subagent suggests re-running it in **power-sum coordinates**, where R96/R98/R110's archimedean
   and Galois tools exist and the `e_l` coordinates have none.
5. **Whether M1 (the coprime inequality) is genuinely new** and useful outside this problem —
   a subagent is on it at time of writing.

---

## 12. Methodological record

- **The house style held**: exact computation at small parameters → extract an identity → verify →
  extrapolate with a stated asymptotic; every note carries fences; every round ends "the prize is not
  proved." It caught all fifteen errors above.
- **R113 §4's observation survived another eighteen rounds**: everything that survived scrutiny was
  proved in `ℂ` or `ℤ[ζ_n]`; everything that failed was proved by counting in `𝔽_p`.
- **Two blindness thresholds, both discovered the hard way**: a measurement needs
  `n > 2/(√ρ−ρ)` *and* `p > C(n,r)/crystal`. Small-`n` agreement is worthless below either — the
  Cauchy–Schwarz loss alone is `0.145·n` bits, so `n=16` understates the prize by 35.
- **Testing a conjecture against the subject's extremal objects before trying to prove it** killed
  111-E in one computation. It should be the first move, not the last.

**The prize is not proved.**
