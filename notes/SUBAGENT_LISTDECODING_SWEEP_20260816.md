# SWEEP: upper bounds on RS list size beyond Johnson, for a fixed multiplicative subgroup — August 2026

**2026-08-16. External-literature sweep + corpus reconciliation.** Charge: establish precisely how
true LANDING §11's claim is — *"any safety theorem beyond Johnson requires new list-decoding bounds
and none are known for smooth domains"* — and whether any route exists.

**Verdict in one line.** The claim is **true, and stronger than LANDING states**: not only is no
beyond-Johnson list bound known for a fixed multiplicative subgroup, but at the prize's *concrete*
parameters (`n=256`, `k=128`, `|𝔽| < 2^256`) **the published capacity results do not reach the
Johnson radius even under their own random-domain hypothesis** — the field is ~142 000 bits too
small (§2.2). The gap the prize must close is therefore not "random ⟶ smooth"; it is
"asymptotic-in-`|𝔽|` ⟶ `|𝔽| = 2^255`" **and** "random ⟶ smooth", two independent failures.

Conventions follow `LANDING.md` §12: `ρ = k/n` with `k` the dimension, `δ` a relative radius,
`Λ(𝒞,δ) := max_f |{c ∈ 𝒞 : Δ(c,f) ≤ δ}|`. Tags: **[THM]** = theorem in a named source;
**[DERIV]** = derived here, arithmetic only; **[UNVERIFIED]** = could not check at source.

---

## 0. Method and what is new here

Read: `LANDING.md` (all), `notes/PRIZE_PROOF_ROUND121/125`, the `refs/DIGEST_*` cluster, and ~40
corpus notes via two parallel corpus sweeps. Externally: 14 web searches and 9 source fetches;
primary sources newly read at source for this note are

- **[KRZ26]** M. Kumar, N. Ron-Zewi, *Advances in List Decoding of Polynomial Codes*,
  **arXiv:2603.03841**, 4 March 2026, 92 pp. — the current authoritative survey. **Not in the
  corpus.** Text extracted and read (§§1.3, 3.4, 4.3, 5).
- **[GR06]** V. Guruswami, A. Rudra, *Limits to List Decoding Reed–Solomon Codes*, IEEE-IT
  **52(8):3642–3649**, 2006 (= Rudra thesis ch. 6). In the corpus only as a one-line summary.
- **[CMP15]** E. Cesaratto, G. Matera, M. Pérez, *The distribution of factorization patterns on
  linear families of polynomials over a finite field*, **Combinatorica**; **arXiv:1408.7014**.
  **Not in the corpus at all** (grep for `matera|cesaratto|factorization pattern` in `notes/` and
  `refs/` returns nothing). This is the literature that comes closest in *form* to R125 (§3).
- **[JS26]** F. G. Jeronimo, N. Shagrithaya, *Probabilistic Guarantees to Explicit Constructions:
  Local Properties of Linear Codes*, **arXiv:2510.06185**, STOC 2026. **Not in the corpus.**
- **[BCDZ26]** J. Brakensiek, Y. Chen, M. Dhar, Z. Zhang, *From Random to Explicit via Subspace
  Designs…*, **arXiv:2510.13777** = ECCC TR25-146, STOC 2026. In the corpus only as a citation
  inside the GGSW digest.

New content contributed by this note (everything else is reconciliation): the **concrete-parameter
kill of [AGL24] at `|𝔽| = 2^255`** (§2.2), the **exact unfolding-loss computation** (§4.2), the
**twist-order explanation of why subgroup folding fails where FRS folding succeeds** (§4.3), and
the **[CMP15]/[LW10] placement of R125's incidence object** (§3).

---

## 1. What is proved today, for RS beyond Johnson

### 1.1 The positive ledger, with exact hypotheses

| # | result | evaluation set hypothesis | field size | radius / list | may `ℒ` be a fixed `μ_n`? |
|---|---|---|---|---|---|
| P1 | **[Joh62]/[GS99]** Johnson, ABF26 Cor 3.3 | **any** (domain-blind) | any | `δ ≤ 1−√ρ−η` ⟹ `Λ ≤ 1/(2ηρ)` | **yes** — and this is the *only* line that does |
| P2 | **[BGM23]** arXiv:2206.05256, STOC'23 | **Zariski-generic** evaluation tuple (GM-MDS ⟹ `MDS(ℓ)` ∀`ℓ`) | **exponential in `n`** | `δ = 1−R−ε`, `Λ ≤ (1−R−ε)/ε` | **no** — `μ_n` is provably in the excluded bad locus (see §1.3) |
| P3 | **[GZ23]** arXiv:2304.01403, FOCS'23 | **uniformly random** puncturing | `q = poly(n)` | capacity, `Λ = O(1/ε)` | **no** |
| P4 | **[AGL24]** arXiv:2304.09445, STOC'24 = ABF26 Thm 3.6 | **uniform random `n`-subset** of `𝔽` | `\|𝔽\| ≥ n + k·2^{10ℓ/η}` | `Λ((ℓ/(ℓ+1))(1−ρ−η)) ≤ ℓ` w.h.p. | **no** |
| P5 | **[BDGZ24]** arXiv:2310.12898, STOC'24 | **randomly punctured** AG codes | constant-size | capacity, `Λ = O(1/ε)` | **no** (and a different code) |
| P6 | **[GK16]+[CZ25]+[Sri25]** folded RS / univariate multiplicity | any domain — **but a folded code**, alphabet `𝔽^s` | `\|𝔽\| > n` | `Λ(1−ρ−η) ≤ 1/η` (`η ≥ √(3/s)`), `O(1/η²)` in [Sri25] arXiv:2410.09031 | **n/a** — see §4.2 for why it does not transfer |
| P7 | **[GX13]/[GX22]** RS over **subfield** evaluation points | `ℒ ⊆ 𝔽_q ⊂ 𝔽_{q^s}` — an *explicit, structured* set | `q^s` | radius `→ 1−R`, `Λ ≤ q^{rk} = N^ε` (**sub-exponential**), constant after passing to a subcode | **no** — `𝔽_p` has no proper subfield |
| P8 | **[GG25] Thm 5.15** (MCA, not a list bound) | uniform random `n`-subset of `𝔽_p` | `p > c₂n`, `η > c₁n^{−1/9}` | `ε_mca(1−ρ−η) ≤ (2n(1−ρ)+O(1/η⁴))/(η\|𝔽\|)` | **no** |

**P7 is the single most important row and is new to the corpus.** [KRZ26] §4.3/§5.3 (read at
source) is explicit: RS codes over **subfield** evaluation points are list-decodable up to capacity,
with list size *"only slightly sub-exponential `N^ε`"* and, for a carefully chosen **subcode**, with
constant list size. So there *does* exist a beyond-Johnson list-size upper bound for a structured,
explicit, non-random evaluation set. **The structure it consumes is a subfield**, via the identity
`(f(a))^q = Σ (f_i)^q a^i` for `a ∈ 𝔽_q`, i.e. Frobenius acts on evaluations at subfield points as a
coefficient-wise twist — a *free folding*. **A prime field has no proper subfield, so P7 is
inapplicable to the prize by hypothesis, not by parameter.** [KRZ26] §1.3 also confirms the global
picture verbatim: *"Finding explicit evaluation points satisfying this property … constitutes a
major open problem in this area by the time of writing of this survey."*

### 1.2 The negative ledger (lower bounds), for orientation

| # | result | domain | what it shows |
|---|---|---|---|
| N1 | **[BKR10]** IEEE-IT 56(1) (FOCS'06), arXiv-free; [KRZ26] Thm 3.11 | **whole** `𝔽_{2^m}`, `𝔽_2`-subspace polynomials | `n^{(γ−β²)log n}` codewords at agreement `n^β`, `β ∈ (γ,√γ)`; **char 2 only**, rate `→0` |
| N2 | **[GR06]** IEEE-IT 52(8) | (a) whole `𝔽_{q^m}`, values in `𝔽_q`; (b) **cosets of prime fields**, high rate | RS is **not list-recoverable / polynomial-reconstructable beyond Johnson**; the prime-field half is explicit but high-rate **[UNVERIFIED at source — PDF text is font-garbled; see §6]** |
| N3 | **[KKH26]** ePrint 2026/782 | **`H ⊆ 𝔽_p^×` multiplicative, `\|H\| = n = 2^b`, `p ≡ 1 mod n`, `p = Θ(n^β)`** | `Λ(δ*−η) ≥ n^{τ−o(1)}` at `η = Θ(1/log n)` — the prize's exact setting, but only at `capacity − Θ(1/log n)` and `\|𝔽\| = poly(n)` |
| N4 | **ABF26 Cor C.6 / C.7** | smooth `ℒ`, `ψ: x ↦ x^m` onto `G`, `\|G\| = s` | `Λ ≥ C(s,r)` resp. `C(s/2,r/2)` — the corpus's "crystal" |

### 1.3 The one theorem the field actually has about `μ_n`

**[DERIV, but forced].** P2 and N3 together *prove* that list-decodability past Johnson depends on
the evaluation set: generic domains reach capacity with `O(1/ε)` lists; `μ_{2^b}` fails at
`capacity − Θ(1/log n)`. Hence `μ_n` **provably lies in the bad locus that [BGM23]'s genericity
excludes**. This is the corpus's own observation (`notes/audit_refs_listdecoding.md` §1.2) and it is
the closest thing to a theorem *about* `μ_n` in the beyond-Johnson literature — and it points the
wrong way.

**Why Johnson is exactly the wall, and why it is domain-blind.** [GS99]'s interpolation budget is a
Bézout/degree count; the two budgets cross at agreement `√(kn)` and **nothing about the evaluation
points is used** (`refs/DIGEST_gs99_guruswami_sudan.md` §3). [GR06] is the external confirmation of
the same fact from the other side: for *polynomial reconstruction* — the generalisation that keeps
"`n` distinct points + per-point candidate sets" and forgets everything else about `ℒ` — the Johnson
bound is **tight**. So:

> **[DERIV] Methodological barrier.** Any upper-bound method whose input is only "`n` distinct
> evaluation points and per-position candidate sets" is provably capped at Johnson by [GR06]. A
> beyond-Johnson bound for `μ_n` *must* consume an arithmetic property of `μ_n` that survives
> deleting the candidate-set formalism. (This is the literature version of
> `notes/CRACKING_JOHNSON.md` §2's "GV = Johnson, packing is exhausted".)

---

## 2. The closest existing result, and exactly why it falls short

### 2.1 Which result is closest

Two candidates, for different reasons.

- **Closest in conclusion**: **[AGL24]** (P4). It gives exactly the object the prize wants —
  `max_f |Λ(𝒞,δ)| ≤ ℓ` for `δ` past Johnson, for RS over a prime field. Its only defect is the
  hypothesis "`ℒ` uniform random".
- **Closest in hypothesis-type**: **[GX13]/[GX22]** (P7). It gives a beyond-Johnson upper bound for
  a **fixed, explicit, highly structured** `ℒ`. Its defect is that the structure is a subfield.

### 2.2 [AGL24] fails at the prize *twice*, and the first failure is not about the domain

**[DERIV, arithmetic on the corpus's transcription of ABF26 Thm 3.6 = AGL24 Thm 1.1.]**
Hypothesis: `|𝔽| ≥ n + k·2^{10ℓ/η}`, conclusion `Λ((ℓ/(ℓ+1))(1−ρ−η)) ≤ ℓ`.

**(a) At the prize's radius.** Need `(ℓ/(ℓ+1))(0.5−η) ≥ 0.48828125`. Optimising `ℓ`:

| `ℓ` | max admissible `η` | required `10ℓ/η` | required `log₂\|𝔽\|` |
|---|---|---|---|
| 50 | 0.001953 | 256 000 | ≳ 2.6×10⁵ |
| 70 | 0.004744 | 147 555 | ≳ 1.5×10⁵ |
| **82** | **0.005764** | **142 262** | **≳ 1.42×10⁵** ← minimum |
| 100 | 0.006836 | 146 284 | ≳ 1.5×10⁵ |
| 200 | 0.009277 | 215 587 | ≳ 2.2×10⁵ |

> **Even for a uniformly random domain, [AGL24] at `δ = 1−ρ−3/n = 0.48828125` requires
> `|𝔽| ≳ 2^{142 000}`. The prize allows `|𝔽| < 2^{256}`. Shortfall: ~141 700 bits.**

**(b) At the prize's field size.** Invert: `|𝔽| = 2^255`, `k = 2^7` ⟹ `10ℓ/η ≤ 248` ⟹
`η ≥ 0.040323·ℓ`. Then `r(ℓ) = (ℓ/(ℓ+1))(0.5 − 0.040323ℓ)`:

| `ℓ` | 1 | 2 | **3** | 4 | 5 |
|---|---|---|---|---|---|
| `r(ℓ)` | 0.2298 | 0.2796 | **0.2843** | 0.2710 | 0.2487 |

> **`max_ℓ r(ℓ) = 0.2843 < 1−√ρ = 0.29289`.** At `n = 256`, `|𝔽| = 2^255`, the [AGL24] bound does
> **not reach the Johnson radius even for a uniformly random evaluation set.** Johnson (P1) is
> strictly better at every point of the prize's parameter box.

This is a sharper statement than anything in the corpus (`notes/PRIZE_PROOF_ROUND16` bounds the
field requirement at `2^{Ω(744)}` via a coarser `1/ε` accounting; the direct plug-in is far worse).
**Consequence for strategy:** derandomising the random-domain results — [ABF26] §7.6, and the
corpus's candidate route (c) — would, *even if completely successful*, still deliver nothing at
`n = 256`, `|𝔽| = 2^255`. Derandomisation is necessary but nowhere near sufficient; the
`ℓ`-dependence `2^{10ℓ/η}` would have to be improved to roughly `poly(ℓ/η)` as well. I have not
found any paper that improves that dependence for unfolded RS. **[NOT FOUND]**

### 2.3 [GX13]/[GX22] fails for one reason only

`𝔽_p` is prime; there is no subfield; the free folding does not exist. Note the *shape* of what P7
buys even when it applies: `Λ ≤ N^ε` where `N = |𝒞|`. At the prize `N = p^k = 2^{255·128} = 2^{32640}`,
so `N^ε ≤ 2^{127}` needs `ε ≤ 0.00389`; the construction's `r,s` would be `Θ(1/ε) = Θ(257)` and
`Θ(1/ε²) = Θ(66\,000)`, exceeding `n = 256`. **So even the subfield mechanism, granted for free,
would not close the prize at `n = 256` — the sub-exponential list bound is too weak.** Only the
*subcode* refinement ([KRZ26] §5.3) gives constant lists, and it is a strict subcode, i.e. a
different code from `RS[𝔽_p, μ_n, 128]`.

---

## 3. Round 125's incidence reformulation vs. known machinery — the main item

### 3.1 The object, restated invariantly

R125 §A: for `A ⊆ μ_n`, `|A| = k+j`, `B = μ_n∖A`, `b = n−k−j`, interpolability of `w|_A` is
`Σ_l (−1)^l e_l(B) Ĝ(b−l+i) = 0`, `i = 0..j−1`. Since `p ≡ 1 mod n`, `x^n−1` splits with distinct
roots over `𝔽_p`, so `B ↦ π_B` is a **bijection from `b`-subsets of `μ_n` to monic degree-`b`
divisors of `x^n−1` in `𝔽_p[x]`**, and a linear condition on `(e_l(B))_l` is a linear condition on
the coefficient vector of `π_B`. Therefore

> **(R125′)** `max_w |Λ(w,δ)| = max{ #{monic degree-`b` divisors of `x^n−1` lying in `V`} : `V ⊆ 𝔽_p^b`
> an affine subspace of codimension `j` }`, `b = n−k−j`, `δ = 1−(k+j)/n`.

Two placements worth recording:

1. **[ABF26] Def C.3 is the coordinate-subspace case of (R125′).** A `(G,r,q)`-useful family pins
   `e_1,…,e_q` to fixed values — i.e. `V` is a *coordinate* flat. R125 generalises "pin the top `j`
   symmetric functions" to "pin any `j` linear functionals of them". The corpus's own attack
   (crystal / C.7) is therefore the coordinate-flat corner of the exact criterion, and R125 §C's
   "only `e_b` is group-valued" is precisely the statement that only **one** coordinate direction is
   cheap. This is a genuine unification and I did not find it stated anywhere in the literature.
2. **The list count is a coset weight-distribution count.** `max_w |Λ(w,δn)|` is the maximum, over
   cosets of `RS[𝔽_p,μ_n,k]`, of the number of coset elements of weight `≤ δn`. `RS[𝔽_p,μ_n,k]` with
   `n | p−1` is **cyclic** (multiplication by a generator of `μ_n` is a cyclic shift), so this is a
   *coset weight distribution of a cyclic MDS code*. The MDS weight enumerator depends only on
   `(n,k,q)` — hence the corpus's "MacWilliams blindness" — but **coset** distributions do not; they
   are exactly where the evaluation set enters. I could not find a source computing or bounding
   coset weight distributions for non-primitive RS/BCH codes in this regime. **[NOT FOUND]**

### 3.2 Does (R125′) connect to known machinery? — the answer is **formally yes, substantively no**

There is a well-developed literature counting exactly this shape of object **with the roots
unrestricted**, and it is the closest match I found:

- **[CMP15]** Cesaratto–Matera–Pérez, arXiv:1408.7014 (Combinatorica): for `𝒜` a **linear family of
  monic degree-`n` polynomials over `𝔽_q` of codimension `m`** (e.g. prescribed coefficients) and a
  factorisation pattern `λ`, `|𝒜_λ| = 𝒯(λ)q^{n−m} + O(q^{n−m−1/2})`, improving to `O(q^{n−m−1})` for
  *sparse* families; `char > 2`, explicit constants. Companions: arXiv:1807.08052 (nonlinear
  families, J. Algebraic Combin.), arXiv:2105.07550 (enumeration by factorisation pattern, FFA).
- **[LW08]/[LW10]** Li–Wan, *On the subset sum problem over finite fields* (FFA 14, 2008;
  arXiv:0708.2456) and *A new sieve for distinct coordinate counting* (Sci. China Math. 53 (2010)
  2351–2362): the distinct-coordinate sieve, replacing `2^{C(k,2)}` inclusion–exclusion terms by
  `k!`, plus character-sum estimates.
- **[ZW11]** Zhu–Wan, arXiv:1101.0289 (in `refs/`): the `j = 1` case with `D` a multiplicative
  subgroup `H` of index `m`.
- **Zhang–Wan**, *Rational points on complete symmetric hypersurfaces over finite fields*,
  arXiv:2007.11162: `≥ 6q^{k−3}` points, roots over all of `𝔽_q`.

**Take [CMP15] at `λ = 1^b` (all roots distinct and in `𝔽_q`) and `𝒜` the codimension-`j` linear
family.** That is *literally* (R125′) with `μ_n` replaced by `𝔽_q`. So the object is not exotic; it
has a name and a machine. **But the machine is an equidistribution theorem and (R125′) is outside
its regime by an enormous margin**, for a reason that is structural, not technical:

> **[DERIV] Why the equidistribution machinery is vacuous here.** [CMP15]-type results assert that a
> *positive-dimensional* family (dimension `n−m` over `𝔽_q`) is equidistributed among factorisation
> patterns, with a square-root error. In (R125′) the total number of objects is `C(n,b) = C(256,127)
> ≈ 2^{252}`, living in `𝔽_p^{127}` with `p ≈ 2^{255}`; the "expected" count on a codimension-2 flat
> is `2^{252}/p^2 = 2^{−258}`. There is no positive-dimensional variety to equidistribute — the
> restriction `roots ∈ μ_n` cuts the family down to a **finite point set of density `2^{−32 000}`** in
> the ambient family. Every error term in [CMP15], [LW08], [ZW11] is a power of `q` and swamps the
> whole point set. This matches the corpus's own measured verdict for [ZW11] (`notes/core_object.md`
> lit footer: "true but vacuous, gap `≤ −238` bits at `k=2`, worsens in `k`").

**So: the answer to "does R125 connect to known machinery" is a qualified NO, with a precise
reason.** The *identity* (Li–Wan's `N(k,b,D) = (1/q)Σ_a e_q(−ab) e_k((e_q(ad))_{d∈D})`) is the same
bookkeeping the corpus already runs as `e_s(z(w))` since R88; the *estimates* attached to it in the
literature are square-root-of-`q` estimates, and the prize needs a statement about a point set of
size `q^{0.99}` inside `𝔽_q^{127}` where square-root-of-`q` is meaningless. The corpus's R108 already
measured the loss of that route as **46 bits** and identified it as the discarded phases; nothing in
[CMP15] repairs that, because [CMP15] is bounding the same kind of error term.

### 3.3 The specific searches that returned nothing

Each of these was searched and returned **no matching literature** (stated as absence of found
results, not as proof of non-existence):

1. Counting **monic divisors of `x^n−1` over `𝔽_p` with prescribed coefficients** / lying in a
   prescribed affine flat. **[NOT FOUND]**
2. Counting **subsets of a multiplicative subgroup with prescribed elementary symmetric functions**
   for `j ≥ 2`. **[NOT FOUND]** (the `j=1` case is [ZW11], regime-vacuous).
3. Polynomials with **prescribed coefficients whose roots all lie in a prescribed multiplicative
   subgroup**. **[NOT FOUND]**
4. **Coset weight distributions of non-primitive / subgroup-domain RS codes** in the beyond-Johnson
   regime. **[NOT FOUND]** (corroborates corpus `lit_sweep30` TARGET E).
5. Incidence bounds for **points in high-dimensional flats where the point set is a symmetric-function
   image of a subgroup**. **[NOT FOUND]** — and see §5.1 for why this is the right answer.

**Vanishing-sums literature is adjacent and already banked.** Lam–Leung, *Vanishing sums of `m`-th
roots of unity in finite fields* (FFA 2 (1996); arXiv:math/9605216, in `refs/`) characterises which
*weights* admit a vanishing sum over `𝔽_p`: `W_p(m) = ℕ·p₁ + … + ℕ·p_r + ℕ·p`. For `m = n = 2^b` and
odd `p` this gives `W_p(n) = 2ℕ + pℕ` — i.e. the only cheap relations are **antipodal pairings**,
which is exactly the corpus's R118 finding (`μ_n` has `n/2` antipodal pairs, a random `n`-set has
`2^{−241}` of one). So the char-0/char-`p` rigidity literature *does* explain the `j = 1, e_1`
corner, and it explains it as: the cheap structure is `−1 ∈ μ_n`, nothing more. **[VERIFIED shape;
the `W_p(2^b) = 2ℕ + pℕ` specialisation is my [DERIV] from the quoted general form.]**

---

## 4. Folded RS / subspace designs: exactly what breaks on unfolding

### 4.1 The prize's domain already carries the folding structure

For `ζ ∈ μ_n`, `f(ζX) = Σ f_i ζ^i X^i` — evaluation at `ζa` equals evaluation at `a` of a
coefficient-wise **twist** of `f`. This is the same mechanism as [GX13]'s Frobenius twist (P7) and
is why folded RS is defined on multiplicative structure at all. **The prize's `ℒ = μ_n` is not
short of structure; the folded code `FRS_s` on `μ_n` reaches capacity ([GK16], [CZ25], [Sri25]) and
its MCA reaches capacity ([GG25] Thms 4.13/4.14).** The corpus's `notes/fri_folded_subspace_design.md`
already establishes that `log b` FRI rounds *are* decoding of the `μ_b`-folded code.

### 4.2 The unfolding loss, exactly

**[DERIV].** Let `FRS_s` bundle `μ_n` into `N = n/s` blocks; its rate is `k/n = ρ`, unchanged. If
`c` agrees with `w` on `(1−δ)n` unfolded positions, each unfolded error spoils at most one block, so
the folded distance is `≤ sδ`. Hence

> `Λ_{RS[μ_n,k]}(δ) ≤ Λ_{FRS_s}(min(1,sδ))`, and this is the **only** general transfer.

To use the folded bound one needs `sδ ≤ 1−ρ−η`:

- With the idealised `η → 0`: `δ ≤ (1−ρ)/s ≤ (1−ρ)/2 = 0.25` = **exactly the unique-decoding
  radius**, attained only in the unreachable limit `s=2, η=0`.
- With the actual constraint `η ≥ √(3/s)` ([GK16]/[CZ25], as transcribed in ABF26 Thm 2.18):
  `δ ≤ (1−ρ−√(3/s))/s`, maximised at `s ≈ 27` giving **`δ ≤ 0.0062`** — a factor **40 below the
  unique-decoding radius**.

> **Conclusion: folding transfers *nothing* to the unfolded list problem. There is no partial
> transfer at any folding parameter, at any rate, for any of the current FRS list bounds.** The
> loss is not an artefact of a lossy reduction — it is the definition of the two metrics, and the
> adversary who corrupts one position per block realises it.

### 4.3 Why folding by a *subgroup* fails, and what that says about the prize

**[DERIV].** Fold by `ζ` of order `m`: blocks are `μ_m`-cosets. The twist operator `T_ζ : f ↦ f(ζ·)`
acts on coefficients by `f_i ↦ ζ^i f_i`, so **`T_ζ` has order `m`** and its fixed space inside
`𝔽[X]^{<k}` is `span{1, X^m, X^{2m}, …}`, of dimension `⌈k/m⌉`. Folded-RS decoding needs this fixed
space to be trivial, which is why [GR08] takes `γ` of order `≥ n` (a generator): then the fixed
space is the constants.

**And the fixed space of the subgroup fold is exactly where [KKH26]/[ABF26 App. C] live**: their bad
codewords are `u_S = V̂_S(x^m) − f`, i.e. polynomials in `X^m`. So

> **[DERIV] The KKH/crystal attack is precisely the statement that folding `μ_n` by a proper subgroup
> `μ_m` has a `⌈k/m⌉`-dimensional twist-invariant subspace, and the attack lives in it.** FRS folding
> (by a generator) has no such subspace and reaches capacity. The prize's code is the *unfolded* one,
> which sees both.

This is, as far as I can tell, not stated in the literature, and it is a clean structural account of
why the attack side and the folding side coexist without contradiction.

---

## 5. Can Thm 5.2's requirement be dodged?

**Thm 5.2 = [BCHKS25] Thm 1.9**: if `ε_ca(𝒞, δ+2/n, 1−ρ−1/n) < 1/(2n)` then `|Λ(𝒞,δ)| < |𝔽|`. Since
`ε* = 2^{−128} ≪ 1/(2n) = 2^{−9}` at `n=256`, any MCA safety proof supplies the hypothesis
(via `ε_ca ≤ ε_mca`, ABF26 Fact 4.5). So the *conclusion* — that a beyond-Johnson list bound for
`μ_n` is **true** — cannot be dodged.

**What can be dodged is the proof order.** Three externally verified data points:

1. **[YZ26]** Yuan–Zhu, arXiv:2605.07595 (v2, 10 July 2026): proximity gaps and CA for random linear
   and **random RS** codes *"without relying on list decoding as the main engine of the proof"*, via
   syndrome space + rank reduction. **This is an existence proof that the ordering is not forced.**
   The corpus already banked this as Correction 20 (`notes/yuan_zhu_syndrome_space.md`) and also
   established why it does not transfer: the final step is a union bound over the random
   parity-check matrix, or the **local-profile theorem of [LMS25]**, which holds w.h.p. over the
   evaluation set; and `μ_n` **provably violates** the local-profile hypothesis, the violating
   objects being the `μ_{d₀}`-coset indicators (`notes/yuan_zhu_local_profile_exclusion.md`).
   > ⚠ **Internal inconsistency in the corpus, flagged for repair.** `notes/audit_TR25-169.md` §3
   > states *"there is no route to a beyond-Johnson gap result that bypasses the list quantity"*,
   > which contradicts `notes/yuan_zhu_syndrome_space.md` §2. The Yuan–Zhu note is right about the
   > logical form of Thm 1.9; the audit note's prose should be corrected.
2. **[GGSW26]** arXiv:2607.08516 (row-span-constrained LCL) — random ensembles only.
3. **The derandomisation technology has a systematic cost, newly pinned here.**
   - **[LMS25]** Levi–Mosheiff–Shagrithaya, FOCS 2025, *Random Reed–Solomon codes and random linear
     codes are locally equivalent*: an equivalence between two **random ensembles**.
   - **[JS26]** Jeronimo–Shagrithaya, arXiv:2510.06185 (STOC 2026): derandomises LCL properties via
     Alon–Edmonds–Luby, producing explicit codes *"with an **enlarged yet constant alphabet
     size**"*.
   - **[BCDZ26]** Brakensiek–Chen–Dhar–Zhang, arXiv:2510.13777 = ECCC TR25-146 (STOC 2026): local
     equivalence between random linear codes and near-optimal **subspace-design** codes; the explicit
     output is *"folded linear codes"*.

> **[DERIV] Every published derandomisation of a local property pays in alphabet — AEL
> concatenation ([JS26]) or folding/subspace design ([BCDZ26]).** Combined with [ABF26] Thm 3.10
> ([BDG23] arXiv:2212.11262, [AGL23]): *hitting the generalized Singleton bound exactly requires
> exponential alphabet*, and [BCDZ26 Thm 1.11]: the `s = O(1/η²)` alphabet growth is inherent. So
> the derandomisation programme, as currently constituted, **cannot** output a fixed-alphabet
> unfolded RS code on a prescribed domain. Whether smooth domains satisfy a row-span-constrained LCL
> property (the corpus's sharpest open question, `refs/DIGEST_ggsw26_2607.08516.md` §3) is *not*
> answered by any of these; but §4.3 gives a reason for pessimism: `μ_n` contains the twist-invariant
> subspace that the KKH bad words occupy, and any "local" transference would have to see it.

---

## 6. Candidate routes, ranked, with what would have to be true

**R1 — Prove a beyond-Johnson list bound for `μ_n` directly, from subgroup arithmetic.**
*What must be true:* a statement of the form (R125′) — max incidences of the `C(n,b)` divisor points
with a codimension-`j` flat. The corpus already has one real theorem here (`ORCH_the_spread_theorem.md`:
`Λ(c) ≤ spread(c)·C(u,b)/u`, closing the main syndrome sector at the `δ*` rung 4.87 bits under
budget) and one exact criterion (R125 §A). *Assessment:* **highest value, and the only route with a
theorem already on the board.** The literature offers no tool (§3); it must be built. The two live
sub-questions are (i) syndromes with `c_1 = c_{b+1} = 0` (outside Spread's hypothesis), (ii) whether
a dense `Ĝ` can beat the sparse `j = 2` optimum (R125 §D fence, measured at one cell only).

**R2 — Attack MCA directly, bypassing the list (the [YZ26] template).**
*What must be true:* a deterministic substitute for the last step of rank reduction — some property
`P'` that `μ_n` has and that rules out high-rank witnesses. *Assessment:* logically open (Thm 1.9
does not forbid it), but the corpus measured that the transported rank-reduction bound `2^{n−w}` is
weaker than its own determinism bound, and that block-free witnesses are in general position (no
rank collapse). **Honest assessment: the mechanism has no fuel on the block-free stratum**; would
need a genuinely new collective inequality.

**R3 — Improve the `ℓ`-dependence of the random-domain bounds, then derandomise.**
*What must be true:* **both** (a) `2^{10ℓ/η} → poly(ℓ/η)` in [AGL24]-type bounds, and (b)
derandomisation to a fixed `μ_n`. §2.2 shows (b) alone buys nothing at `n = 256`. *Assessment:*
**downgraded relative to the corpus's ranking.** Two independent open problems, each of which is a
major result on its own, and (a) is not on anyone's stated agenda that I could find.

**R4 — Find a prime-field substitute for the subfield mechanism of [GX13].**
*What must be true:* an operator on `𝔽_p[X]^{<k}` playing Frobenius's role, with small invariant
subspaces, definable from `μ_n`. §4.3 says the natural candidate (`T_ζ`, `ζ ∈ μ_n`) has a large
invariant subspace exactly when `ord(ζ) < k`, and the KKH words live there. *Assessment:* the
obstruction is identified and looks intrinsic; but this is the only route that would import a
*working* beyond-Johnson technique rather than invent one. Worth one focused attempt at:
**does `T_γ` with `γ` of full order `n` (not a proper subgroup) give a usable unfolded bound?** The
answer is presumably no by §4.2, but the failure mode there is metric, not algebraic, so it is worth
checking whether a *weighted* transfer (agreement-profile-aware, not worst-case block accounting)
survives. **[UNEXPLORED]**

**R5 — Higher-order MDS: decide whether `RS[𝔽_p, μ_256, 128]` is `MDS(ℓ)` for `ℓ ≈ 42`.**
*What must be true:* by [ST20]/[BGM23], `Λ(0.48828125) ≤ ℓ` needs `ℓ ≥ 42` (since
`0.48828125/0.5 = 0.9765625 = ℓ/(ℓ+1)` at `ℓ = 41.67`). `MDS(ℓ)` is a **concrete determinantal
condition on the Vandermonde of `μ_n`** — a finite, if astronomical, check. *Assessment:* **almost
certainly false**, because [BDG23] arXiv:2212.11262 proves *"even for a list size of 2, a code which
meets the optimal list-decoding Singleton bound requires exponential field size"*, and
`|𝔽| = 2^255` with `n = 256` is not exponential in the relevant sense; also `μ_n` is in the bad
locus (§1.3). Recorded so it is not re-run. **Verdict: closed by field size, not by structure.**

---

## 7. Dead ends, with reasons

| route | why it is dead |
|---|---|
| **Incidence geometry** (Rudnev, Stevens–de Zeeuw, Szemerédi–Trotter, Bourgain–Katz–Tao) | Three independent reasons, all in the corpus and all confirmed by this sweep: (i) the incidence quantity `Σ_L\|Q̃∩L\|²` is **arithmetic-free** — identical for any `N` points in general position (`notes/rudnev_applied_...md`); (ii) the ambient dimension in (R125′) is `b = 127 = Θ(√p)`, where no incidence technology survives; (iii) incidence theorems bound **total** incidences, an average, while (R125′) is a **max over flats**. Externally: no result exists for point sets constrained to a symmetric-function image of a subgroup. |
| **Li–Wan / distinct-coordinate sieve / subset sums over subgroups** | The *sieve identity* is importable (and is already the corpus's `e_s(z(w))`); the *estimates* are `√q`-type and the prize sits at index `≈ 2^{247}`, deep in the small-subgroup regime. [ZW11] is nonvacuous only for `\|H\| ≳ √q`; at the prize `\|H\| = 2^8` against `√p = 2^{127.5}`. Measured loss of the route: **46 bits** (corpus R103/R108), attributable to discarding phases. |
| **[CMP15] factorisation-pattern equidistribution** | Right shape, wrong regime: it equidistributes a positive-dimensional linear family with square-root error; (R125′) restricts roots to a 256-element set, cutting the family to relative density `2^{−32 000}`. Every error term swamps the object. (§3.2.) |
| **Folding / subspace designs / FRS transfer** | Quantified in §4.2: the block-metric conversion costs a factor `s`, so the best transfer is `δ ≤ 0.0062`, **40× below unique decoding**. No partial transfer exists at any `s`. |
| **[BKR10] subspace polynomials, transported to `μ_n`** | Mechanism is `𝔽_q`-linear subspaces of `𝔽_{q^m}`; over `μ_n` it produces block-**full** configurations, i.e. the `O(1)` condensate, not a superpolynomial list (corpus `condenser_lower_bound_verdict.md`). Also char-2 and rate `→0`. |
| **[GR06] transported as an upper bound** | It is a *limitation*: it says any method that only sees "distinct points + candidate sets" caps at Johnson. Useful as a barrier (§1.3), useless as a bound. |
| **Deep holes / covering radius (Cheng–Murray, Li–Wan, Kaipa, …)** | Deep holes sit at `w = 0`, where the count is trivially maximal; already on the corpus's DO-NOT-SEARCH list, and this sweep found nothing new. |
| **Apolarity / Waring / power-sum varieties** | Corpus R101 and `hessian_binary_invariants_scan.md`: the reformulation is clean but returns the union bound via Bézout-against-secant; "no apolarity, no Waring". Externally, the symmetric-hypersurface literature (Zhang–Wan arXiv:2007.11162) counts over all of `𝔽_q` and gives **lower** bounds. |
| **MacWilliams / weight enumerator / LP** | MDS weight enumerator is a function of `(n,k,q)` alone, hence blind to `ℒ`, while the answer provably depends on `ℒ` (§1.3). LP dual value **is** Johnson. |

---

## 8. Answering LANDING §11 exactly

LANDING §11 says: *"any safety theorem [beyond Johnson] must come with new list-decoding bounds
(Thm 5.2) — none are known for smooth domains."* After this sweep:

1. **"None are known for smooth domains" — TRUE and confirmed at source.** [KRZ26] (March 2026), the
   field's own survey, states the explicit-evaluation-point problem as *open*. The only structured
   domain with a beyond-Johnson upper bound is a **subfield** ([GX13]/[GX22]), which prime fields do
   not have. **Amendment for LANDING §5.1:** the sentence "Random evaluation domains reach capacity …
   These are existential — not for structured (smooth) domains" should be amended to note the
   subfield exception, which is *explicit and structured but not smooth*.
2. **The claim understates the difficulty in one direction.** Even granting a random domain, the
   published bounds are vacuous at `n = 256`, `|𝔽| = 2^255` — they do not reach Johnson (§2.2).
3. **The claim overstates in one direction.** Thm 5.2 forces the list bound to be **true**, not to be
   **proved first** ([YZ26] is the counterexample to the stronger reading). LANDING's wording
   ("must come with") is correct; `notes/audit_TR25-169.md` §3's wording is not.

---

## 9. Addendum — the underlying NP problem, read at source

*Added on request. Round 27 identified this thread from search summaries and flagged "neither paper
was read at source". Both are now read at source; two of its claims sharpen, one may need
correcting, and a third paper it never saw is the important one.*

### 9.1 The problem has a name, and it is R125's object verbatim

**[GGG16]** V. Gandikota, B. Ghazi, E. Grigorescu, *NP-Hardness of Reed–Solomon Decoding, and the
Prouhet–Tarry–Escott Problem*, **arXiv:1611.03069** (FOCS 2016). Read at source. Its Definition 2.3:

> **Symmetric Subset-Sum, `SSS(d)`.** Given `A = {a_1,…,a_N} ⊆ 𝔽` distinct, an integer `k`, and
> `E_1,…,E_d ∈ 𝔽`: decide whether some `S ⊆ A` with `|S| = k` has `e_i(S) = E_i` for all `i ∈ [d]`.

**That is Round 125 §A, verbatim**, with `A = μ_n`, `k = b`, `d = j`, and coordinate-pinning
relaxed to arbitrary linear conditions. [GGG16] Lemma 2.4 is the reduction `SSS(d) → RS-BDD(d)`;
their Lemma 2.2 maps an `SSS(d)` instance on `N` points of size `k` to an RS code of length `N+1`,
dimension `k−d+1`, at radius `(N−K)−d`. `MSS(d)` (prescribed power sums) `≡ SSS(d)` by Newton's
identities whenever `char 𝔽 = Ω(d!)`. So:

> **The underlying decision problem is `RS-BDD(d) ≡ SSS(d) ≡ MSS(d)`, and the prize's list-size
> question is its counting version `#SSS(j)` at `A = μ_n`.** `d` is exactly the corpus's surplus:
> radius `(N−K)−d` errors, so `δ = 1−ρ−d/n` and **the prize's binding rung `δ = 0.48828125` is
> `d = 3`.**

### 9.2 The ladder, with all four thresholds at the same place

**[DERIV, arithmetic]** at `n = 256`, `k = 128`, `p ≈ 2^255`:

| `d` | `δ = 1−ρ−d/n` | what sits there |
|---|---|---|
| **1** | 0.4960938 | ML-decoding radius. **[GV05]** NP-hard (`A` as input). Mean list size crosses 1 (R121: `log₂ mean = −3.34`). **Cheng–Wan's DL barrier begins** — their threshold "least `t` with `C(n,t)/q^{t−k} ≤ 1`" is `t = 129`, i.e. `d = 1`. Corpus attack already succeeds (R125 §1). |
| **2** | 0.4921875 | **[GGG15]** NP-hard. Corpus's `δ* ≤ 0.4921875` sits exactly here. |
| **3** | **0.4882812** | **[GGG15]** NP-hard — and `d = 3` was the *largest* surplus with a hardness proof before [GGG16]. **The prize's binding rung.** Corpus residue 2.85 bits. |
| `≤ c·log N/log log N` | — | **[GGG16]** Thm 1.1 NP-hard, `K = N/2−d+1` (**rate exactly 1/2**), `\|𝔽\\| = 2^{poly(N)}`, `A` part of the input. **PTE is the stated barrier to going further.** |
| `≈ 53` | 0.2929 (Johnson) | polynomial-time (**[GS99]**) |

Four independent thresholds — ML decoding, the first-moment crossing, the Cheng–Wan discrete-log
barrier, and [GV05]'s NP-hardness — **all land on `d = 1`**, because all four are the same counting
inequality `C(n,t) ≷ p^{t−k}`. This is R121 §C's mean, rediscovered four ways in the literature.

**⚠ Possible correction to Round 27 §2.** R27 concluded `σ_hard ≈ 5 ≪ σ_prize ≈ 2049–4113`, i.e.
the prize is far outside the hardness window. That used `n = 2^20` and a δ\*-derived surplus. Under
**this charge's parameters** (`n = 256`, `δ ≤ 1−ρ−3/n`) the surplus is `σ = d = 3`, which is
**inside** [GGG15]'s window, not far above it. The two statements use different conventions for
"the prize's radius"; whichever is authoritative, R27's inequality should not be quoted at
`n = 256`.

**What the hardness does and does not say — stated carefully.**
- It **does not** forbid a combinatorial upper bound on `|Λ|`. `RS-BDD(d)` asks whether the list is
  *non-empty*; the prize asks how *big* it is. No implication either way.
- It **does** confirm R27 §1: a poly-in-`n` witness-enumeration engine is blocked, and this is a
  hardness result, not an engineering gap.
- **[DERIV] It is a second domain-blindness barrier, sharper than [GR06]'s.** [GR06] caps
  domain-blind *methods* at Johnson. [GGG15]/[GGG16] say that at `d ≤ 3` — the prize's own rung —
  the problem is NP-hard **once `A` is allowed to vary**. So any proof of a `d = 3` bound for `μ_n`
  must consume arithmetic of `μ_n`; a uniform argument over evaluation sets cannot exist in
  algorithmic form unless P = NP.
- **The quantifier defect is identical to §1's.** [GGG16] needs `A` as input and `|𝔽| = 2^{poly(N)}`;
  [BGM23]/[AGL24] need `A` random and `|𝔽|` huge. **The positive and the negative literatures fail
  on the prize for the same reason: both quantify over the evaluation set, and the prize fixes it.**

### 9.3 PTE — the corpus and the complexity literature are at the same barrier

[GGG16] §1.1: extending Thm 1.2 past `d = ω(log N)` needs explicit PTE solutions of size
`t = o(2^k)`, and none are known after 100 years; they cite **Erdős–Szekeres [ES59]** and
**Borwein–Ingalls [BI94]** — *"problems about minimizing the norm of cyclotomic polynomials"*.

The corpus's own residue is the same object: `notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md` and
`notes/pte_bridge_and_pure_products.md` already identify block-free collisions
`E_w(M) = E_w(M')` on `μ_n` as **generalized PTE solutions on `μ_n`**, and R98's archimedean
`|N(β_d)| ≤ b^{n/4}` is an Erdős–Szekeres-type norm bound. So R27's headline stands and is now
confirmed at source: *the two threads are at the same barrier from opposite sides.*

**The new content is which way the barrier points.** The classical PTE folklore — that essentially
all known ideal solutions are **symmetric** (obtained from an involution `x ↦ c−x`), with no
asymmetric family found in 250 years — is, under the R125/`SSS` dictionary, **the exact analogue of
the corpus's central open conjecture** ("no unstructured word beats the crystal", where the crystal
is the antipodal involution `−1 ∈ μ_n`, R94/R98/R110). That is simultaneously:

- **encouraging** — the conjecture is the μ_n-shadow of a statement that a large, old literature
  believes and has tested hard; and
- **discouraging** — the classical version is *itself open*, so an elementary proof of the corpus's
  version would be surprising.

### 9.4 The paper the corpus does not have: Cheng–Wan 2008, and its open problem

**[CW08]** Q. Cheng, D. Wan, *Complexity of Decoding Positive-Rate Reed–Solomon Codes*,
**arXiv:0802.1220**, ICALP 2008. Read at source. **Absent from the corpus** (grep for `0802.1220`
and `positive-rate` returns nothing; the corpus has only the earlier `math/0405082` via a summary).
Its `D = 𝔽_q` or `𝔽_q^* = μ_{q−1}` — **the full multiplicative group**, the structural cousin of the
prize's `μ_n`. Three items matter:

- **Thm 2 (explicit dense balls at positive rate).** For any `c ∈ (0,1)` there is a deterministic
  `i^{O(1)}` algorithm outputting `q = Θ(i²log²i)`, `k = (c+o(1))q`, and `v ∈ 𝔽_q^q` such that the
  ball of radius `q−k−q^{1/4+o(1)}` around `v` contains `exp(Ω(q))` codewords of `RS_q[q,k]`. This
  is an **explicit large-list construction at constant rate on a full multiplicative domain** — the
  full-domain analogue of the crystal. **Relative radius → 1**, so it lives at `d = q^{1/4+o(1)}`,
  far above the prize's `d = 3`; and it needs `n = q`, whereas the prize has `n = 256 ≪ q = 2^255`.
  **It does not threaten `δ* ≤ 0.4921875`.**
- **Thm 3.** Relative radius any constant `ρ_rel ∈ (2/3,1)` with `q^i` codewords — but only at rate
  `1−o(1)`.
- **Their stated open problem, verbatim in substance:** *"It would be interesting for future
  research to extend the result to all `ρ ∈ (1/2,1)`, and to prove a similar result with the
  information rate positive and the relative radius less than 1."*

> **[DERIV] That open problem is the shape of the prize's attack side.** The prize needs relative
> radius `0.48828125/0.5 = 0.9765625 ∈ (2/3,1)` at rate exactly `1/2` — *"positive information rate
> and relative radius less than 1"*. [CW08] could achieve positive rate only with relative radius
> `→ 1` (their Thm 2), and constant relative radius only at rate `→ 1` (their Thm 3).
>
> **⚠ Corrected 2026-08-16 (see `notes/SUBAGENT_EXTERNAL_LEVERAGE_20260816.md` M6).** I first wrote
> that [KKH26] Cor C.7 / the corpus's crystal *answers* this. That is too strong. **[CW08]'s question
> is asymptotic in `n`**, and neither the crystal nor R125's word gives a family with relative radius
> bounded away from 1 as `n → ∞`: R125's word has `δ/δ_min = (n−2)/(n+2) → 1`. What is true is the
> weaker statement — at **fixed** `n = 256` the smooth domain supplies a constant-rate, relative-radius-
> `0.9766` dense ball, which `𝔽_q^*` at `n ≪ q` does not, and the reason is `−1 ∈ μ_n` with `n` small.
> **[CW08]'s asymptotic question remains open.**

### 9.5 Four techniques this framing actually suggests

1. **Upgrade R125 §C from measurement to theorem, in two lines.** The "cheap" symmetric function is
   `e_b(B) = ∏_{u∈B} u`, and in exponent coordinates it is `Σ_{i∈I_B} i mod n` — the **`ℤ/n`-grading
   by exponent sum**. `Aut(𝒞)` acting by the cyclic shift `ζ` multiplies it by `ζ^b`, so the image
   of the grading has size exactly `n/gcd(b,n)`. Hence **[DERIV]**: the R125 bonus is
   `n/gcd(b,n)`, not `n`; it is `256` at `j=1` (`b=127`, `gcd=1`) and would be `128` at `j=2`
   (`b=126`, `gcd=2`). And **there is exactly one such grading**, because the only small-image
   invariants of `B` are characters of `μ_n` applied to `∏u`. This proves R125 §C's "exactly one
   cheap symmetric function" rather than inferring it, and it makes a falsifiable prediction
   (`gcd`-dependence) that is cheap to test at `n = 12, 16, 20`.
2. **Use the `MSS ↔ SSS` dictionary deliberately.** [GGG16] Lemma 2.2 makes power sums and
   elementary symmetric functions interchangeable whenever `char > Ω(d!)`; at the prize `d = 3` and
   `p ≈ 2^255`, so the dictionary is free. The corpus's collision machinery lives in power sums
   `E_w`; R125 lives in `e_l`. **R125 §D's open fence — "a dense `Ĝ` could beat the sparse
   optimum" — should be re-run in power-sum coordinates**, where the corpus already has the
   archimedean and Galois tools (R96, R98, R110) that the `e_l` coordinates lack.
3. **Import the PTE constant, not the PTE size bound.** The size bound `t ≥ w+1` is just the MDS
   bound and gives nothing. The Borwein–Ingalls constant `K_n` (`∏(z−u_i) − ∏(z−v_i) = K_n`) and
   its forced prime divisors (Filaseta–Markovich, 2-adic valuations via Newton polygons) are the
   part the corpus has only partially mined (`pte_bridge_and_pure_products.md` §33). The corpus's
   R105 result ("`≤ 2^{−36.7}` of admissible primes are exceptional") is a *forced-prime-divisor*
   statement in disguise; the PTE literature's version of it is sharper and worth transcribing.
4. **Stop looking for a global certificate; the barrier predicts a sector union.** R99's
   proof-complexity barrier (SoS_ℂ/PC_ℂ cannot capture divisibility) plus §9.2's hardness say a
   single global bound is unlikely to be certifiable. The Spread Theorem already closes the main
   sector; the framing predicts the safety proof must be **a finite union of sector-specific
   certificates**, which is what the programme is in fact doing. That is a reason to keep going,
   not to stop.

---

## 10. Fences

- §2.2 is arithmetic on the corpus's transcription of ABF26 Thm 3.6; I did **not** open [AGL24]
  itself, so the constant `10ℓ/η` is taken on trust. If the true constant is `cℓ/η²` or similar the
  numbers change but the sign of the conclusion (vacuous at `2^{255}`) does not, since even
  `2^{ℓ/η}` at `ℓ=3, η=0.04` already needs `2^{75}` and the radius optimum moves little.
- §1.2 row N2 ([GR06] prime-field construction, Thms 6.10–6.13) is **[UNVERIFIED]**: the only copy I
  could reach (Rudra thesis ch. 6) has font-garbled math and I could not extract the parameters. Its
  prose is legible and says the construction uses *"cosets of certain prime fields"* and that
  *"the results in [BKR] do not work for prime fields while the results on explicit received words in
  this chapter do work for prime fields"*. **Someone should read the IEEE-IT version.** If it gives
  explicit large-list words over prime fields at *constant* rate and moderate radius it would be a
  new attack-side input for the prize; the chapter's own text suggests it is **high-rate only**,
  which would make it harmless, but I could not confirm.
- §3.2's placement of [CMP15] is mine; the papers do not mention subgroups and I am asserting only
  that they are the closest formal relatives, not that anyone has considered the restricted problem.
- §4.3's twist-order argument is a derivation. It reproduces known facts (FRS needs a
  large-order `γ`; KKH's words are `m`-gap polynomials) and joins them; I have not seen the joint
  statement in print, and I have not checked whether [GR08]'s decoding proof literally requires
  `ord(γ) ≥ k` or something weaker.
- Every "[NOT FOUND]" in §3.3 is a statement that **my searches returned nothing**, not a proof of
  non-existence. Search was English-language web + arXiv/ePrint; no MathSciNet or zbMATH access.
- §9: [GGG16] arXiv:1611.03069 and [CW08] arXiv:0802.1220 were read at source (PDF → text, clean).
  **[GGG15]** (the `d ∈ {1,2,3}` predecessor) and **[GV05]** were **not** read at source — I take
  their scope from [GGG16]'s own sentence *"Our results significantly extend [GV05, GGG15], which
  only show NP-hardness for `d ∈ {1,2,3}`"*, and from [GGG16]'s statement that these results also
  require exponential field size. The `d = 3` coincidence with the prize's binding rung therefore
  rests on that sentence; **someone should read [GGG15] before the coincidence is relied on.**
- §9.2's ⚠ is a flag, not a correction: I do not know which surplus convention Round 27 intended,
  and the two are consistent if R27's `σ_prize` comes from a different `δ*`.
- §9.3's "PTE folklore that ideal solutions are symmetric" is folklore as I state it — verified only
  that [GGG16] cites [ES59, BI94] as the barrier, **not** that any source states the symmetry
  folklore in that form. Treat as a hypothesis about the literature until checked.
- §9.5 item 1 is a two-line derivation I believe but have not machine-checked; its `gcd(b,n)`
  prediction is falsifiable at `n ≤ 20` with the corpus's existing exact-`|Λ|` tool (R121 §A).
- **No bound on the prize is proved here. The prize is not proved.**
