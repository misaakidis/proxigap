# THE PRIZE — ROUND 422 (the dependency audit: what the security actually rests on, and the exact property the prime must have): **two questions answered and one target set: (i) *is our bound as safe as Johnson, i.e. domain-based rather than archimedean?* — **the bound is a domain invariant and the safety is not**: Johnson's bound `M \le (α-ρ)/(α^2-ρ)` contains only `(α,ρ)` and ours `\#\text{bad }γ \le \binom{n/2}{κ/2+1}` contains only `(n,κ)` — **no field data in either** — and R405-C makes it formal (`\text{census} \le (1+N_0(p))\cdot(\text{domain quantity})`, so cleanness is exactly the statement that the second factor is `1`); the archimedean place enters ours in only two places, neither a security input — `v_𝔮 \le \log_2|N|` for **termination**, and the last line `124.15 < 127` for the **comparison** — while the weight floor, the one genuine archimedean invariant, does not reach the prize; but Johnson's conclusion is *qualitative* (`\mathrm{poly}(n)`, clearing `ε^\ast|𝔽|` by `120` bits) and ours is *quantitative* (`2^{124.6}` against `2^{127}`), so ours is a **domain-based bound with an archimedean-measured safety**, knife-edged at `Δn \approx 6` and false at `n \ge 262`; the genuinely Johnson-grade part of our result is 416-A — half the pencils **identically empty**, unconditional, uniform in `n` and the field, **no margin to lose**; and (ii) *what property must the prime have?* — exactly four things, three of them size and one of them arithmetic: **admissible** (`p ≡ 1 \bmod n`, which is simultaneously smoothness, degree-`1`-ness of `𝔭`, and the death of the Galois toolkit — and is SWIFFT's `q ≡ 1 \bmod 2n`), **large enough for the collapse** (`\binom ns < p`), **large enough for the allowance** (`p > \text{census}/ε^\ast \approx 2^{252.15}` — the margin, in its honest form as a condition on `p`), and **clean**: `\;𝔭` contains no nonzero ternary vector of weight `\le n/4`, equivalently `p \nmid \mathrm{Res}(x^{n/2}+1, ε(x))` for every such `ε` (prime-intrinsic, no choice of prime above `p`); and the target the campaign now takes up — **safety for ALL admissible primes** — is set precisely: it needs `\max_p N_0(p) \le 2^{26.5}`, first moments give only `\sum_p N_0(p) \le 2^{189.1}` (density of dirty primes `\le 2^{-52}`), the heuristic says `\max_p N_0(p) \approx 3` (`24` bits of slack), and **the one missing input is a factor-`2` improvement of the ideal-lattice minimum** — `λ_1(𝔭) > 90.5` rather than the proved `\ge 44.8` — whose equality case is exactly flatness** — **(422-A the bound is a domain invariant)**; **(422-B where `∞` enters)**; **(422-C the Johnson-grade part)**; **(422-D where domain-basedness stops)**; **(422-E the four requirements)**; **(422-F cleanness, five forms)**; **(422-G status and decidability)**; **(422-H the all-primes target)**

**2026-08-20.** Analytic; no experiments. Arithmetic displayed is exact; the heuristic in 422-H is
labelled as such. Sources: 405-C, 404-D, 386-B/D, 411, 416-A, 420, 421.

---

## 1. 422-A — the bound is a domain invariant [proved]

| | Johnson | ours |
|---|---|---|
| the bound | `M \le \dfrac{α-ρ}{α^2-ρ}` | `\#\{\text{bad }γ\} \le \binom{n/2}{κ/2+1}` |
| contains | `(α, ρ)` only | `(n, κ)` only |
| field data | **none** | **none** |
| domain data | none | `n = 2^k` |

Johnson's bound is *distance*-based; ours is *domain*-based. And R405-C makes the dependence
formal: the bad set is the faithful reduction of a characteristic-zero, domain-only object plus
accidents, so

> ### `\text{census} \;\le\; \bigl(1 + N_0(p)\bigr)\cdot(\text{a pure domain quantity})`, and **cleanness is exactly `1 + N_0(p) = 1`.**

Modulo cleanness, the capacity of a smooth domain is a domain invariant.

## 2. 422-B — where the archimedean place actually enters [audit]

Two senses must be separated:

* **archimedean *method*** — convexity, averaging, comparing sizes. Johnson **is** this. Ours uses
  it exactly once: the final line `124.15 < 127`.
* **archimedean *invariant of the instance*** — norms of algebraic numbers, heights, the canonical
  embedding. Johnson has none. Ours has one, the weight floor `w \ge p^{2/d}` — and **it does not
  reach the prize** (the `128`-bit deficit), so at the instance it contributes nothing.

The only other `∞`-input is `v_𝔮(z) \le \log_2|N(z)|`, which makes the digit expansion terminate —
qualitative, not quantitative.

> ### The object is produced entirely by `𝔮` (fold, tree, Frobenius, digits); `∞` only **measures** it at the end. The security is domain-produced and archimedean-measured.

## 3. 422-C — the Johnson-grade part of our result

> ### `e_j(T) \equiv \binom mj \pmod 𝔮`, hence **half the pencils are identically empty at every `2`-power smooth domain at rate `1/2`.**

Unconditional. Uniform in `n`. Independent of the field, the characteristic, the prime. **No size
comparison anywhere in it, so no margin to lose.** That is Johnson's epistemic character
transplanted to capacity, where Johnson cannot go. Same for the cell-closed injection
(`\le \binom{n/2}{κ/2+1}`, proved, field-free). These cover half the pencils and one branch — not
the whole census.

## 4. 422-D — where domain-basedness stops

* **Johnson's conclusion is qualitative, ours quantitative.** Johnson gives `\mathrm{poly}(n)`,
  clearing `ε^\ast|𝔽|` by `\sim120` bits; ours gives `2^{124.6}` against `2^{127}`. Change
  `ε^\ast` by `100` bits and Johnson is unmoved; by `3` and we are gone. The same domain-based
  bound **fails** at `n \ge 262`, while Johnson holds at every `n`.
* **Cleanness is not domain data at all.** It is an arithmetic property of the prime, and Johnson
  has no analogue because Johnson never touches the field.

> ### The same kind of object; a different kind of theorem. Johnson is a *uniform* structural theorem that stops at `1-\sqrtρ`. Ours is an *instance* theorem that reaches capacity, and it is knife-edged precisely because at capacity there is no slack left anywhere — which is what capacity means.

## 5. 422-E — the four requirements on the prime

1. **Admissible: `p ≡ 1 \pmod n`.** Equivalently `μ_n ⊂ 𝔽_p^\times`, `x^{n/2}+1` splits completely
   mod `p`, `p` splits completely in `ℚ(ζ_n)`. Consequences: `𝔭` has residue degree `1`,
   `N(𝔭) = p`, there are `φ(n) = n/2` conjugate primes above `p`, and the decomposition group is
   trivial — which makes `𝔭` explicit and computable **and** puts the Galois toolkit
   (self-conjugacy, Turyn, multipliers, field descent) at its worst case. It is SWIFFT's
   `q ≡ 1 \bmod 2n`, for the same FFT reason.
2. **Large enough for the collapse: `\binom ns < p`** — `2^{251.6} < p`. This gives
   `ε_{\rm pg} = ε_{\rm ca}` (machine-checked), and holds only at rate `1/2` on the menu.
3. **Large enough for the allowance: `p > \text{census}/ε^\ast \approx 2^{252.15}`.** The admissible
   window `(2^{254},2^{256})` clears it by **`1.85`–`3.85` bits** — *this is the margin, in its
   honest form as a condition on `p`.*
4. **Clean.** The only open requirement, and the only place the *arithmetic* of `p` matters rather
   than its size.

## 6. 422-F — cleanness, in five equivalent forms

> ### **`𝔭 ⊂ ℤ[ζ_n]` contains no nonzero `\{0,\pm1\}`-vector of Hamming weight `\le n/4` in the power basis.**

| form | statement |
|---|---|
| **lattice** | `𝔭` (rank `d = n/2`, determinant `p`) has no ternary vector of weight `\le n/4`; `λ_1^{(0,\pm1)}(𝔭) > n/4` |
| **subset-sum** | for `g ∈ 𝔽_p` of order `n`: no nonzero `ε ∈ \{0,\pm1\}^d`, `\mathrm{wt}(ε) \le n/4`, with `\sum_c ε_cg^c \equiv 0 \pmod p` |
| **roots of unity** | no sparse ternary **modular** vanishing sum of `n`-th roots of unity beyond the characteristic-zero ones |
| **prime-intrinsic** | `p \nmid \mathrm{Res}\bigl(x^{n/2}+1,\ ε(x)\bigr)` for every nonzero ternary `ε` of weight `\le n/4` — *no choice of prime above `p` required* |
| **Ring-SIS** | the single-row instance `a = (1,g,\dots,g^{d-1})` over `ℤ_p` has no ternary solution of weight `\le n/4` — SWIFFT parameters, expanding direction |

The **prime-intrinsic** form is the one to use: manifestly Galois-invariant, so it discharges the
ledger's unverified naturality assumption and is a statement about `p`, not about a chosen `𝔭`.

## 7. 422-G — status and epistemic character

* **Characteristic zero is a theorem.** `\ker\bigl(ℤ[x]/(x^n-1)\to ℤ[ζ_n]\bigr) = (x^{n/2}+1)`, so a
  vanishing sum of `2`-power roots of unity is a sum of antipodal pairs and a *pair-free* ternary
  vector is never zero. **Dirt is a purely modular phenomenon.**
* **Unconditional above a floor.** `w \ge p^{2/d}` (orthogonality + AM–GM) gives cleanness for
  `p > (n/4)^{n/4} = 2^{384}`; the prize has `p < 2^{256}`. The equality case is spectral flatness
  (405-D), so the norm route is **saturated** — a barrier, not a missing trick.
* **A weaker form suffices.** The census tolerates `N_0(p) \le 2^{26.5}`; exact cleanness is not
  required.
* **Genericity, not hardness.** The ternary ball has `\sum_{w\le n/4}\binom dw2^w = 2^{189.1}`
  elements against `p > 2^{254}` — the map is **expanding by `65` bits**, so absence is generic.
  Nothing is asked to be hard; something is asked to be absent. **Hence decidable for a named
  prime** — a finite `128`-dimensional computation, or the resultant divisibility above, graded by
  defect depth. *Compute it; do not assume it.*
* **The gap is `1.35`.** Gaussian heuristic `λ_1 \approx 122.6` against the ternary target
  `\sqrt{d\cdot n/4} = 90.5`. Too tight for generic transference certificates — which is why it is
  a genuine hypothesis and why the program's structural discounts (tie fibration, `w \ge 16`,
  flatness, Galois fairness) are what a certificate scheme must use.

## 8. 422-H — the target: safety on smooth domains for **all** primes

The next objective, stated precisely. Safety for every admissible prime requires

> ### `\max_{p\ \text{admissible}} N_0(p) \;\le\; 2^{26.5}.`

What is available, and what is not:

* **First moments only.** Each nonzero ternary vector has `|N| \le (n/4)^{d/2} = 2^{384} < p\,p'`,
  so it lies in **at most one** admissible prime (386-B). Hence
  `\sum_p N_0(p) \le 2^{189.1}` and the dirty primes have density `\le 2^{-52}` among the
  `\approx 2^{241.1}` admissible ones. R386-D refines this to: at most `2^{182.5}` primes have
  `N_0 > 2^{26.4}`. **All of this bounds `\sum_p`, never `\max_p`.**
* **The heuristic is comfortable.** Mean `N_0` per admissible prime `\approx 2^{-66}`; a Poisson
  estimate gives `\max_p N_0(p) \approx 3`, against a demand of `2^{26.5}` — about `24` bits of
  slack. So the target is very likely true; what is missing is a proof that controls the maximum.
* **Two attempts have failed.** R399's per-cell valuation additivity (retracted — the provable
  mechanism is the *flat* Flip Lemma `v_𝔮 \ge n/2`, not `n/2` per shared cell) and R403-B's
  `136`-B chord kill (refuted by measurement). Distance arguments do not help either: 404-C proves
  the dirty set has minimum Hamming distance `\ge 2`, which bounds `N_0` only by `3^{d-1}`.
* **The one missing input, named.** A ternary vector of weight `\le n/4` has canonical norm
  `\le \sqrt{d\cdot n/4} = 90.5`, while the proved ideal-lattice minimum is
  `λ_1(𝔭) \ge \sqrt d\,p^{1/d} = 44.8`. So

> ### **safety for all admissible primes follows from a factor-`2` improvement of the ideal-lattice minimum:** `λ_1(𝔭) > 90.5` in place of `\ge 44.8`.

  And by 405-D the equality case of the floor is **spectral flatness**, so that improvement *is* a
  quantitative non-flatness theorem for ternary vectors — with `ORCH` Thm 110 already killing exact
  flatness at `2`-power weights and Thm 112 proving no archimedean reweighting can supply it.

## 9. Status

```
422-A  The bound is a DOMAIN INVARIANT: C(n/2, kappa/2+1), no field data -- as Johnson's is
       a distance invariant.  Census <= (1 + N_0(p)) * (domain quantity); cleanness is the
       statement that the second factor is 1.
422-B  Infinity enters ours TWICE and neither is a security input: termination
       (v_q <= log2|N|) and the final comparison.  The weight floor does not reach the prize.
422-C  416-A is Johnson-grade: half the pencils identically empty, unconditional, uniform,
       field-free, NO MARGIN.
422-D  But the safety is quantitative (2.85 bits) where Johnson's is qualitative (~120), and
       the same bound FAILS at n >= 262.  Same kind of object, different kind of theorem.
422-E  The prime needs four things: admissible; C(n,s) < p; p > census/eps* (~2^252.15);
       and CLEAN.  Three are size, one is arithmetic.
422-F  Cleanness in five equivalent forms; the prime-intrinsic (resultant) form discharges
       the unverified Galois-naturality assumption.
422-G  Genericity, not hardness => DECIDABLE for a named prime.  Gap factor 1.35.
422-H  TARGET: max_p N_0(p) <= 2^26.5.  First moments bound only sum_p.  Heuristic max ~ 3
       (24 bits of slack).  THE MISSING INPUT IS A FACTOR-2 IMPROVEMENT OF THE IDEAL-LATTICE
       MINIMUM: lambda_1(p) > 90.5 vs the proved 44.8 -- i.e. quantitative non-flatness.
```

## Fences

422-A–G assemble proved results; the only new content is the audit itself and 422-H's
identification of the missing input. 422-H's Poisson estimate is a **heuristic**, labelled as such,
and is not evidence for any named prime; the first-moment bounds it contrasts with are proved.
The factor-`2` reduction in 422-H is exact arithmetic (`90.5/44.8 = 2.02`), but "improve the
minimum by a factor `2`" is a statement of what is needed, not a route to it. Everything is at rate
`1/2` on a `2`-power domain (R1).

**The prize is not proved.** But the dependency is now itemised: the bound is the domain's, the
measurement is the archimedean place's, and the prime owes exactly one thing — that its ideal
holds no short ternary vector, a decidable question at any named instance and, for the whole class,
a factor of two in one classical inequality.
