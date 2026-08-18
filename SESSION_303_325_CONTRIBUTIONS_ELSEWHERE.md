# WHAT THIS SESSION GAVE OTHER FIELDS
### Contributions outside the prize — rounds 303–325 and PR #4

*(The last synthesis closed at round 302. This one opens at 303.)*

**2026-08-18.** Everything here is separable from the proximity prize: it would stand (or fall) on
its own. Graded **[PROVED]** / **[MEASURED]** / **[PROPOSED]** / **[NEGATIVE]**, with the prior-art
status stated, because none of it has been checked against the literature.

---

## 1. Quantum algorithms

### 1.1 The Fiber Lemma — entanglement is arithmetic incompatibility **[PROVED]**

> For a period-finding state on a transform of size `N` with mixed-radix place values, the Schmidt
> rank across a cut is governed by **the part of the period that no place value divides**. In radix
> `2` with period `r = 2^e m` (`m` odd): `\mathrm{rank}_k = \min(2^k, 2^{v-k-e}, m, S)`, so the
> **maximum bond dimension is exactly `m`**.

Measured at `351/351` (round 314), then **proved and generalised off radix 2**, verified
`12036/12036` (PR #4). Three consequences that are about quantum computing, not about us:

- **The quantum-resource twin of Pohlig–Hellman.** Pohlig–Hellman says a discrete log is easy to the
  extent the group order factors into small primes; the Fiber Lemma says a period is *classical* to
  the extent it factors along the transform's place values.
- **Shor's arithmetic requirement and its quantum resource are disjoint.** The extraction step needs
  `r` **even** (`\gcd(a^{r/2}\pm1,N)`); the even part is exactly the part carrying **zero**
  entanglement. Shor = quantum order-finding on the odd part + classical Miller extraction on the
  2-part.
- **A dequantization test.** MPS simulation costs `O(vm^2)` — and `m` is essentially the answer, so
  cheap simulation and useful simulation are mutually exclusive. It also **prices the published
  small-`N` demonstrations**: `N=15 → 1` (a literal product state), `N=21,35 → 3`, `N=143 → 5`,
  which is Smolin–Smith–Vargo's "oversimplifying quantum factoring" objection *with a number on it*.

*Prior art: MPS simulation of Shor is studied; the exact rank law and its derivation from
`ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}` are what is offered. **Not searched.***

### 1.2 Reed–Solomon states have bond dimension `\deg+1` **[PROVED]** (PR #4)

Hence the whole low-degree regime is classically simulable and closed to quantum advantage — a
statement about where quantum speedups can *not* live.

### 1.3 `\ell_2` proximity is one stabilizer measurement **[STRUCTURAL]**

An RS code of rate `2^{-r}` is `\mathrm{QFT}^\dagger(|0\rangle\langle0|^{⊗r}⊗I)\mathrm{QFT}`, so
membership is `r` commuting measurements and one `r`-qubit measurement returns the relative `\ell_2`
distance to the code.

> **The design principle:** proximity in `\ell_2` is free; proximity in **Hamming** is the entire
> cost. Anything that narrows the `\ell_2 →` Hamming conversion is worth more to a proximity test
> than a better sieve.

### 1.4 Bond dimension across a cut **is** Prony rank **[STRUCTURAL]** *(round 307-A)*

For a state whose amplitudes are a sum of `R` exponentials, the Schmidt rank across a cut is `R`.
Stated in one line it is a dictionary — MPS bond dimension `\leftrightarrow` Hankel rank
`\leftrightarrow` number of frequencies — and it is what makes §1.1 provable. It appeared four times
this session: as the quantum-resource measure (§1.1), as the campaign's `8`-versus-`255` bits, as the
FRI fold's cut, and as the **degeneracy classifier** for Reed–Solomon words (§3.3).

### 1.5 Short-PIP as the right home for a flatness bound **[APPLICATION]** *(round 308)*

The seam's low band is a **Short-PIP** instance, decided in quantum polynomial time by
Biasse–Song + CDPR — and the hypothesis CDPR needs is *exactly* a flatness bound
(`\|\mathrm{Log}(d)\|_2 ≈ 1.17`, deep inside the cyclotomic-unit rounding radius). The transferable
observation: **a norm-window/AM–GM bound is CDPR's precondition in disguise**, so any problem that
produces one has a quantum ideal-SVP route available. Sharpened by **Lemma P** (Amoroso–Dvornicich):
the flat representative is unique up to the `2h` torsion units, with a `29\%` margin — which would
replace CDPR's probabilistic rounding by a deterministic `2h`-element sweep.

### 1.6 Magic-state distillation **[PROPOSED, untested]**

The fold `D(z) = A(z^2)+zB(z^2)` is the `(u\,|\,u+v)` Plotkin recursion that builds Reed–Muller codes
and Barnes–Wall lattices (`τ(BW_{2^m}) = \prod_i(2^i+2)` = # real stabilizer states). Quantum RM
codes are the workhorse of distillation, whose error analysis consumes list-decoding behaviour — so
**better proximity gaps should give better distillation thresholds.** The most valuable untested item
here; someone can check it against a published threshold in an afternoon.

---

## 2. Lattices and lattice-based cryptography

### 2.1 One matrix, three problems **[VERIFIED]**

| | modulus | root | dimension | short vector means |
|---|---|---|---|---|
| the prize | `p ≈ 2^{255}` | `α` of order 256 | 128 | a ternary relation |
| **TU Darmstadt Ideal Lattice Challenge** | `\det ≈ 2^{10d}` | root of `Φ_n` | `d` | the challenge answer |
| **NFS base-`m` polynomial selection** | `N` | `m ≈ N^{1/(d+1)}` | `d+1` | `f` with `f(m)≡0`, small coefficients |

Plantard–Schneider's Algorithm 1 *is* `relation_lattice(\det,α,d)` — read from the paper (312-E),
then **verified against downloaded challenge files** (PR #4). And with `(p,α)\to(N,m)` it is NFS's
own polynomial-selection lattice (315-A).

### 2.2 LLL buys nothing on the NFS polyselect lattice **[MEASURED]**

Six parameter sets, `96`–`192` bits, `d = 3,5,7`: LLL returns `\max|c_i|` **equal to base-`m`'s to
`0.00` bits**, because `λ_1 = \det^{1/(d+1)} = m` is achieved in closed form by writing `N` in base
`m`. A clean negative for anyone tempted to reduce that lattice.

### 2.3 The sign observation **[STRUCTURAL]**

`Δ(v) = \tfrac d2\log_2\|v\|_2^2 - \log_2|N(v)| ≥ 0`, zero at flatness.

> **Ideal-lattice certification minimises `Δ`; factoring maximises it.** NFS relation collection and
> polynomial selection both want `|N(a-bα)|` *small for a given size* — maximal **anti**-flatness.
> Same functional, opposite extremum. And the degree axis is fully occupied: `d=2` real is CFRAC,
> `d=5,6` is NFS at `L[1/3]`, general `d≥3` norm equations take the factorisation as **input**. The
> `L[1/3]` optimum is the crossing point of the very tradeoff `Δ` measures.

### 2.4 Certified emptiness: geometry beats alphabet by `≈2^{30}` **[MEASURED + EXTRAPOLATED]**

For proving a ball **empty** (not for finding a vector), cost scales differently by method:
combinatorial search scales with the **alphabet** (`3^h`, cut by the fold to `2^{66.5}`); lattice
enumeration scales with the **emptiness of the ball** (`2^{-189}` expected points ⟹ a nearly empty
tree). Measured node counts `10, 84, 506` at `h = 8,16,32` with the Gaussian-heuristic model
converging (`3.4× → 1.4× → 1.05×`), extrapolating to `2^{28.63}` at `d=128` on a BKZ-40 basis. A
general lesson about **certified** short-vector search, and one that also beats the quantum route.

### 2.5 A free correctness check for ideal-lattice challenges **[SOLID, trivial]**

For any nonzero `v` in an ideal lattice `I`, `\|v\|_2^2 ≥ |N(v)|^{2/d} ≥ N(I)^{2/d}` (Parseval +
AM–GM). So any submitted vector with `\|v\| < \det^{1/d}` is **provably not in the lattice** — one
FFT, no false negatives, basis-independent. Checked on ~24 000 foreign vectors, **0 violations**.
Offered because the site's sibling Lattice Challenge is currently disabled for having accepted
incorrect solutions.

### 2.6 Flatness scoring loses **[NEGATIVE, with a structural reason]**

`Δ`-based candidate selection vs length: `\mathrm{corr}(Δ,\log\|v\|) = +0.011`, **6/6 losses**, and
the reason is not empirical — **`Δ` is scale-invariant, so it can never order candidates by length**.
A negative result worth publishing so nobody re-derives it.

### 2.7 The ternary-SIS pigeonhole line **[ELEMENTARY]**

Ternary-secret SIS over `ℤ_q^h` has solutions in expectation iff `\log_2 q < h\log_2 3 = 1.585\,h`.
Stated as the **ratio** `\log_2 q/h` it is a one-glance parameter check, distinct from the usual
`β\sqrt{h\log q}` Minkowski line: pigeonhole says *no solution exists*, Minkowski says *a solution
exists and is short*.

---

## 2A. Sequences, autocorrelation and statistical mechanics *(rounds 305, 306, 309, 310)*

### 2A.1 The minimum autocorrelation energy of sparse ternary sequences is exactly `w/2` **[MEASURED, exhaustive]**

For a `\{0,\pm1\}` sequence of weight `w`, `\min\sum_{t≠0}c_t(ε)^2 = w/2`, measured exhaustively at
`w = 4,6,8,10` (round 310). A clean extremal statement about sparse ternary autocorrelation, of the
Barker/Golay/merit-factor family, and **independent of everything else here**.

### 2A.2 Flatness forces an autocorrelation budget **[PROVED, with a repaired constant]**

An algebraic norm window `p ≤ |N(D)| ≤ w^{d/2}` forces the AM–GM defect below
`Δ_w = 128\log_2 w - 508` and hence `\sum_{t≠0}c_t^2 \lesssim \ln2\,w^2Δ_w/64`, with an exact
crossover (binding below, vacuous above) at `w = 26` (305-A; the honest form carries a cross term,
repaired in 310). A norm constraint converted into a **flatness/autocorrelation** constraint — the
transferable move, not the constant.

### 2A.3 Esseen's inequality is an identity exactly at fugacity `1/2` **[STRUCTURAL]**

Reading the relation count as a Littlewood–Offord concentration function makes Esseen's bound the
magnitude bound, and the two coincide **exactly** at the Lee–Yang / Plancherel threshold `x ≤ 1/2`.
"Cancellation versus magnitude" is the gap between Fourier inversion and Esseen, and it **opens at
`x = 1/2` on the nose** (309). A sharp statement about where the classical LO bound stops discarding
information.

### 2A.4 The central binomial as a symmetry-sector density of states **[STRUCTURAL]**

`\binom{128}{64}/2^{128} = 1/\sqrt{64π} = 2^{-3.826}` exactly: the one-loop margin is the density of
the **zero-magnetisation sector** in the full space (306). Pascal supplies the Gibbs weights —
`W(k{+}2)/W(k) → 1/4`, one Pascal step per unit of relation weight, with `β_c = \log 2` (309).

---

## 3. Coding theory

### 3.1 The complement identity **[PROVED, elementary]**

For `S ⊂ μ_n`, since `\prod_{x∈μ_n}(1-xt) = 1-t^n`,

> `h_m(S) = (-1)^m e_m(S^c)` for `m < n`.

The residual conditions of Reed–Solomon interpolation therefore live on the **complement**, and the
**top** symmetric function of a set of `n`-th roots of unity is its **product**, which lies in `μ_n`.

### 3.2 The list-size condition **[DERIVED, verified two ways]**

> `|Λ(w)| = \#\{T ⊂ μ_n,\ |T| = n-s : \sum_{d}(-1)^de_d(T)\,w_{(m-|T|+d)\bmod n} = 0,\ m = n-1..k+n-s\}`

— the word enters **only** as `s-k` overlapping cyclic windows paired against the complement's
symmetric-function vector. A clean reformulation of RS list decoding in which the word is `s-k`
linear forms rather than `n` field elements.

### 3.3 The Prony degeneracy law **[MEASURED, exact at 7 ranks]**

> If the word's top window is a rank-`r` Prony sequence `u_d = \sum_iA_i\mu_i^d`, the conditions
> become a Vandermonde system forcing `V_T(\mu_i) = 0`, i.e. `\mu_i^{-1} ∈ T`. The family is
> `\{T ⊇ \{\mu_i^{-1}\}\}` of size `C(n-r,|T|-r)` — **and it is one codeword**: the word is at
> Hamming distance exactly `r` from the code. With the ratios outside `μ_n`: the list is **empty**.

Confirmed `5005/2002/715/220/55/10/1` and `3003/1001/286/66/11/1` against `C(16-r,7-r)` and
`C(16-r,6-r)` on the nose. **A complete classification of one family of RS words by the Prony rank
of their top coefficients.**

### 3.4 MDS codes attain the *maximum* trellis state complexity **[STRUCTURAL]** *(round 307-D)*

The free families attain the minimum, so the prize reads *"can a high-state-complexity family of
agreement sets be large?"*. A restatement of list-decoding difficulty in trellis-complexity terms.

### 3.5 Agreement sets vs codewords **[STRUCTURAL]**

`\#\{\text{agreement sets}\} = \sum_c\binom{|A_c|}{s}` while `|Λ(w)| = \#\{c:|A_c| ≥ s\}` — the set
count is the **binomial transform** of the agreement-weight profile, the list is its **support**.
Maximising the former rewards words *close to* the code. A trap worth signposting: we fell into it
(321-C/D) and climbed out one round later.

---

## 4. Additive combinatorics

### 4.1 An explicit inverse Littlewood–Offord theorem for `μ_{2^v}` **[our reading of a classical theorem]**

General inverse-LO (Tao–Vu, Nguyen–Vu, via Freiman / Green–Ruzsa) says: large small-ball probability
⟹ the coefficients lie in a GAP. It does **not** bound `|\mu_s ∩ Q|` for small `Q` (recorded
"not applicable" in `notes/lit_sweep11`). For `n = 2^v` the general machinery is not needed:

> By the prime-power classification of vanishing sums of roots of unity, the **only** additive
> structure in `μ_{2^v}` is the **antipodal pairing** — so the only GAP is that pairing, of **rank
> one**. Existential structure is replaced by a named, rank-one structure.

Strictly stronger than the general theorems on this set, and available **only** because `n` is a
prime power.

### 4.2 One object, two roles **[STRUCTURAL]**

`α^{n/2} = -1` is simultaneously **the 2-part of a period** (the classical, product-state part, §1.1)
and **the whole additive structure of `μ_{2^v}`** (the rank-one GAP, §4.1). The dictionary between
quantum place-value structure and additive structure runs through this one identity.

---

## 5. Ranked by how likely each is to matter elsewhere

1. **The Fiber Lemma** (§1.1) — proved, general, and it is about quantum computing rather than about
   us. The dequantization test is immediately usable.
2. **The Prony degeneracy law** (§3.3) — an exact classification, verified at seven ranks, that any
   coding theorist can check in an hour.
3. **`\ell_2` vs Hamming** (§1.3) — the cleanest statement of what a proximity test costs.
4. **Certified emptiness: geometry vs alphabet** (§2.4) — a method-selection rule for anyone proving
   a lattice region empty.
5. **The explicit inverse-LO theorem** (§4.1) — sharp, but it is a reading of a classical
   classification and the framing is what is new.
6. **The negatives** (§2.2, §2.6) — cheap to state, and they save someone a month.
7. **The minimum autocorrelation energy law** (§2A.1) — `w/2`, exhaustively measured, and
   entirely separable from everything else in this document.
8. **Magic-state distillation** (§1.6) — the highest upside and entirely untested.

---

## Fences

- **No prior-art search was performed for anything in this document.** Several items are very likely
  known in some form: MPS simulation of Shor, the Smolin–Smith–Vargo critique, the Griffiths–Niu
  semiclassical QFT, skewness-as-flatness in NFS polynomial selection, the algebraic-norm lower bound
  on `λ_1`, and the prime-power vanishing-sum classification. **What is offered is the exact form and
  the derivation, not the discovery.**
- §2A.1 is measured at `w = 4,6,8,10` only.
- §1.1's proof is from PR #4 (merged `1b907263`), whose own fences flag the prior-art gap.
- §2.4's `2^{28.63}` is a GSA extrapolation validated only to `d = 32`.
- §3.3 and §3.4 are measured at `n = 16`, one prime, exhaustive.
- §4.1's phrasing as "an inverse-LO theorem" is **our reading** of what the classical classification
  does in this context.
- Citations flagged and unverified: Pohlig–Hellman; Smolin–Smith–Vargo; Griffiths–Niu; Plantard–
  Schneider; Morrison–Brillhart; Murphy; Kleinjung; Tao–Vu; Nguyen–Vu; Freiman; Green–Ruzsa;
  Lam–Leung; de Bruijn; Nebe–Rains–Sloane; Bravyi–Haah; Knill–Laflamme.

**The prize is not proved** — and none of the above depends on it being proved.
