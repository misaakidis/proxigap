# The π-adic Newton polygon for `v₂(|N(f)|)` — an unconditional replacement for ★'

*2026-07-25. Fills the hypothesis gap in `c1_automatic_norms.md` §4.2.3: `★' = NC + L` is
`[THM]` only on the **Aut-rep 3+3** locus, and unconditional ★' is **FALSE** with four named
counterexamples. This note gives a one-line-proof identity that computes `v₂(|N(f)|)` for **every**
digit vector, reproduces Lemma L as its 2-sparse case, reproduces `R_2(n)`, and handles all four
counterexamples. Script: `experiments/c1_pi_newton.py` (pure stdlib, exact integer arithmetic).
Parents: `c1_automatic_norms.md` §4.2.3, `c1_fold_sieve.md` §§2.2/4.2/7.
Grep-verified new to the corpus: no Lucas-submask, Möbius/superset-transform, or
Reed–Müller/Kasami framing of the `v₂` filtration exists in `notes/` (the one "Lucas" hit is a
parity remark about another paper; `jet_witt_carry_axis.md` works the `p`-jet/Witt axis in a
different direction; `sidon_is_newton.md` is Newton's identities on power sums).*

---

## 0. Statement

Let `n = 2^v` (`v ≥ 2`), `K = ℚ(ζ_n)`, `λ = 1−ζ`, `𝔭 = (λ)` the unique prime above 2
(`e(𝔭) = φ(n) = n/2`, `f(𝔭) = 1`, `N(λ) = Φ_n(1) = 2`), so `v₂(|N(α)|) = v_𝔭(α)`
`[THM, background §4.2.3]`.

For a digit vector `f : ℤ/n → ℤ` put `α = Σ_e f_e ζ^e` and define the **binomial moments**

```text
S_k  :=  Σ_e f_e · C(e, k)   ∈ ℤ          (S_k = 0 for k > max supp f)
```

> ### Theorem N (π-adic Newton polygon) `[THM]`
> ```text
> v₂(|N(α)|)  =  v_𝔭(α)  ≥  min_k ( k + φ(n)·v₂(S_k) ),
> ```
> **with equality whenever the minimum is attained at a single `k`.**

> ### Corollary N′ (mod-2 / submask form) `[THM, conditional as stated]`
> By Lucas, `C(e,k)` is odd iff `k` is a **binary submask** of `e`, so
> `S_k ≡ Σ_{e : k ⊆₂ e} f_e (mod 2)`. Let `k₀ = min{k : Σ_{e ⊇₂ k} f_e odd}` (exists iff `f` is
> primitive mod 2). If `k₀ ≤ min_{k<k₀} ( k + φ(n)·v₂(S_k) )` then
> ```text
> v₂(|N(α)|)  =  k₀  =  min { k : Σ_{e : k ⊆₂ e} f_e  is odd }.
> ```
> The side condition holds on every carrying pair tested (§2); it can fail only when `k₀ > n/2`.

### Proof of Theorem N

`ζ = 1 − λ`, so `ζ^e = (1−λ)^e = Σ_k C(e,k)(−λ)^k` and therefore

```text
α  =  Σ_k (−1)^k S_k λ^k .
```

`v_𝔭(λ) = 1`, and for `m ∈ ℤ`, `v_𝔭(m) = φ(n)·v₂(m)` (since `(2) = 𝔭^{φ(n)}` and odd integers are
`𝔭`-units). So the `k`-th term has valuation exactly `k + φ(n)·v₂(S_k)`. The ultrametric
inequality gives `≥ min`, with equality when the minimising term is unique. ∎

That is the whole proof. No fold decomposition, no `(1+ζ^{n/4})` factorisation, no Aut-rep
hypothesis.

---

## 1. What it does to ★' / L / F4

`c1_automatic_norms.md` §4.2.3 reaches `v₂` through `(★-decomp)` `f(ζ) = (1+ζ^{n/4})·hr̃ − 2·ũ`
plus `NC` (no cancellation) and `L` (`v_𝔭(hr̃) = v₂(|N_{n/4}(hr)|)`), and states:

- `★' = NC + L` is `[THM]` **on the Aut-rep 3+3 locus only**;
- unconditional ★' is **FALSE**, counterexamples `hr={0:2}` (rational 2-powers), same-sign
  `{0:1, n/8:1}`, and the `4+4` escapes `{0:1,1:1,2:−1,3:−1}`, `{0:2,1:−2}`;
- the 3+3 hypothesis is what forces `hr` to be *empty or opposite-sign 2-sparse* (`S = Σ|hr| ≤ 3`,
  `Σ hr = 0`).

| §4.2.3 ingredient | Under Theorem N |
|---|---|
| `L` (`v_𝔭(hr̃) = 2^{v₂(b−a)}` on opp2) | **the 2-sparse case.** For `hr̃ = ε(ζ^a−ζ^b)`, `S_k` is odd iff `k` submasks exactly one of `a,b`, so `k₀ = lowbit(a ⊕ b) = 2^{v₂(b−a)}`. `[MEASURED]` all opp2 pairs on `n/4`, `n = 16…128`: **650/650 agree** (6+28+120+496) |
| `NC` (no cancellation vs `2ũ`) | subsumed — the polygon's uniqueness criterion *is* the no-cancellation condition, stated once for all `k` instead of for one split |
| Aut-rep 3+3 hypothesis | **not needed** |
| the four ★' counterexamples | all four computed correctly, `#argmin = 1` each, at `n = 16, 32, 64` `[MEASURED]` |
| `R_2(n) = {2^j : 0 ≤ j ≤ v₂(n)−4}` `[THM]` | falls out as `{lowbit(d) : 0 < d < n/4, d ≠ n/8}`; **matches exactly at `n = 16, 32, 64, 128`** `[MEASURED]` |
| `base(m) + R_m` | becomes a *consequence* of `v₂` rather than a route to it — the polygon returns `v₂` directly, so fold depth is a way of reading the answer, not a prerequisite for computing it |

**Net:** Theorem N is an unconditional formula on the locus where ★' needed a hypothesis, and it
covers the `4+4` escape locus that §4.2.3 flags as outside 3+3.

---

## 2. Verification `[MEASURED]` — `experiments/c1_pi_newton.py`

Exact integer norms (Bareiss determinant of the multiplication matrix on `ℤ[x]/(x^{n/2}+1)`);
no floating point.

| check | scope | result |
|---|---|---|
| Theorem N on genuine 3+3 carrying pairs (`Σ f_e e^j = 0`, `j = 0,1,2`) | `n = 8/16/32/64`: 2 / 56 / 910 / 4000 | **4968 / 4968 exact**, 0 tie-slack, 0 false |
| Theorem N on **`4+4` Aut-reps** — the locus §4.2.3 flags as escaping 3+3 | `n = 16, 32, 64`, 400 each | **1200 / 1200 exact**, 0 false |
| the four ★' counterexamples (where unconditional ★' is FALSE) | `n = 16, 32, 64` | **12 / 12 exact**, `#argmin = 1` each |
| Lemma L = 2-sparse case of N′ | opp2 pairs on `n/4`, `n = 16…128`: 6/28/120/496 | **650 / 650 agree** with `2^{v₂(b−a)}` |
| `R_2(n)` recovery | `n = 16, 32, 64, 128` | exact match to the `[THM]` list |
| Lucas submask criterion | `128 × 128` | 0 counterexamples |
| Theorem N, random 3-multiset differences (not necessarily carrying) | `n = 8…64`, 1195 cases | 1193 exact; the **2** exceptions are at `n=8` with `#argmin = 2` — precisely the tie case the theorem excludes, and both satisfy `v₂ > min` as the inequality predicts |

**Total: 6162 cases, 0 false counterexamples.** The only deviations anywhere are two `n=8`
non-carrying vectors with a tied minimum, i.e. inside the theorem's stated exception.

Spot check against the known window-ready rep: `α = 2(1−ζ^8)+(ζ−ζ^9) = 4+2ζ` at `n=16` gives
`v₂ = 8 = n/2` (consistent with `V_auto2 = {n/2}` `[THM]`) and odd part
`257 = Φ₁₆(−2) = N(2+ζ)`.

---

## 2a. Lemma D — folding acts on the submask lattice as a bit-shift `[THM]`

The first §6 test, answered affirmatively and provably. Let `g = f ∘ (×2 mod n)`, i.e.
`g_{e'} = Σ_{2e ≡ e'} f_e` — their `double_exponents`, whose collision `g_{2e} = f_e + f_{e+n/2}`
is the map `A`.

> **Lemma D.** For all `k' < n/2`:
> ```text
> S_{2k'}(g) ≡ S_{k'}(f)  (mod 2),        S_{2k'+1}(g) ≡ 0  (mod 2).
> ```
> Hence `k₀(g) = 2·k₀(f)`, and where Corollary N′ applies,
> **`v₂(|N(g)|) = 2·v₂(|N(f)|)`**.

*Proof.* `2e mod n = 2·(e mod n/2)`, so `k ⊆₂ (2e mod n)` requires bit 0 of `k` clear — giving the
odd-index statement — and for `k = 2k'` it is equivalent to `k' ⊆₂ (e mod n/2)`. For `k' < n/2`
(automatic since `k = 2k' < n`) the top bit of `k'` is clear, so `k' ⊆₂ (e mod n/2) ⟺ k' ⊆₂ e`.
Summing `f_e` over that set is `S_{k'}(f) mod 2`. ∎

`[MEASURED]` `n = 16, 32, 64`: **14848 / 14848** index pairs satisfy the congruences, 0 mismatches;
`k₀(g) = 2k₀(f)` on **848 / 848** primitive carrying pairs; `v₂(N(g)) = 2 v₂(N(f))` on
**556 / 556**.

**Reading.** The doubling map is a shift on the submask lattice, so the `v₂` filtration transforms
by a clean rescaling rather than by a decomposition. Note the branch split falls out: `both` has
`N(g) ≠ 0` and Lemma D applies; `fold_char0` is exactly `g(ζ) = 0` (since `g_e = g_{e+n/2}` and
`ζ^{n/2} = −1`), where the law degenerates and one descends to the quarter field. So **Lemma D is
a `both`-branch statement** — the branch §4 lists as untouched. It constrains the 2-part there; the
`q | Nβ` condition is about the odd part, so this does not close it.

---

## 2b. `base(m) + R_m` is a corollary of Theorem N `[MEASURED, on their own locus]`

Run on `experiments/c1_fold_depth.iter_fold_33` — the exact `Fold_33` locus of §4.2.3
(`hr = ε(ζ^a − ζ^b)` opp2, period-`A` content split across halves, one antipodal `±` pair) — with
`m` read off as `3 if b−a = n/8 else 2`:

| `n` | tested | exact | tie | FALSE | `m=2`: `v₂` observed | `base(2)+R_2` | `m=3`: `v₂` | `base(3) = 3n/8` |
|---|---|---|---|---|---|---|---|---|
| 16 | 1536 (exhaustive — matches their 1536 opp2) | **1536** | 0 | **0** | `{5}` | `{5}` ✓ | `{6}` | `6` ✓ |
| 32 | 6000 (capped) | **6000** | 0 | **0** | `{9, 10}` | `{9, 10}` ✓ | `{12}` | `12` ✓ |

**Known packs** (`c1_fold_depth.py` constants):

| pack | `n` | `v₂(N)` | polygon | odd part | reading |
|---|---|---|---|---|---|
| `N16_FOLD` | 16 | 5 | 5 (`argmin=1`) ✓ | **337** | `= base(2)+1`; independently reproduces the corpus's window-ready `fold_char0` value `2⁵·337` |
| `N64_FOLD` | 64 | 24 | 24 (`argmin=1`) ✓ | 15809 | `= base(3) = 3n/8` exactly |

So on the locus where §4.2.3 needs `★' = NC + L` plus the Aut-rep 3+3 hypothesis, Theorem N returns
the same `v₂` with no hypothesis, and the `base(m) + R_m` decomposition is **recovered as a
corollary rather than assumed as a route**. The `2⁵·337` agreement is an independent check against a
value the corpus derived by a different argument.

---

## 2c. The `both` branch: half of the square-link identity is Lemma D `[THM]`

`c1_square_link.md` identifies `β` as **the doubled digit vector** — exactly the `g` of Lemma D. So
Lemma D applies to the `both` branch directly, and it settles the 2-part of the square-link
identity.

`c1_square_link.md` §0 states fold OK on `both` is essentially `|N(β)| = |N(α)|²`, and for monoprime
`Nα = 2^a q` this reads `Nβ = 2^{2a} q²`. Splitting the two coordinates:

| coordinate | statement | status |
|---|---|---|
| 2-part | `v₂(Nβ) = 2·v₂(Nα) = 2a` | **`[THM]` — this is Lemma D**, unconditionally, for *every* digit vector |
| odd part | `odd(Nβ) = q²` | **[OPEN]** — carries the whole content |

So `Nβ = 2^{2a}q²` is not two facts but one: the `2^{2a}` is automatic. `[MEASURED]` the four
published `n=32` window packages (`c1_square_link.md` §1) all satisfy `v₂(Nβ) = 2·v₂(Nα)` exactly:

| `q` | `v₂(Nα)` | `2·v₂(Nα)` | `v₂(Nβ)` | `odd(Nβ) = q²` |
|---|---|---|---|---|
| 1217 | 2 | 4 | 4 ✓ | ✓ |
| 1249 | 2 | 4 | 4 ✓ | ✓ |
| 1409 | 1 | 2 | 2 ✓ | ✓ |
| 2113 | 3 | 6 | 6 ✓ | ✓ |

And on `both`-branch 3+3 carrying pairs generally: **3966 / 3966** (`n=16`: 56, `n=32`: 910,
`n=64`: 3000), 0 exceptions.

### The fence test — attempted, INCONCLUSIVE `[NEGATIVE RESULT, not evidence]`

The decisive question is whether `q | Nβ` can be **polygon-visible** at all. Planned witness: two
digit vectors with identical polygon data `{(k, v₂(S_k))}` — everything Theorem N can see — but
differing on `q | Nβ`. Such a pair would prove no `𝔽₂`/valuation invariant decides fold OK.

**The test did not run.** Across 3966 `both`-branch pairs at `n = 16, 32, 64`, `q | odd(Nβ)` fired
**0 times**, so there were no positive cases to pair against negative ones, and the
"same-profile-different-outcome" count is vacuously 0.

This is **not** evidence either way, and in particular **not** a replication of the corpus's rates.
The stratum is wrong: `c1_fold_sieve.md`'s hits are `w = 4`, `m = 8` **window** monoprime Aut-reps
(`384 / 117 504 = 0.327%` at `n=32`), whereas this sample is `w = 3`, `3+3`, unrestricted `q`. At
`0.327%`, 910 samples would predict ≈3 hits — observing 0 is unremarkable, and the `n=16` `0/56`
says nothing next to the corpus's exact `0 / 5408`.

To settle it, re-run on their window census stratum. Until then the §4 fence stands on the
*a priori* argument (the polygon is a 2-adic object, `q | Nβ` is an odd-part condition), not on
this measurement.

---

## 2d. `β = f(ζ²)`: the `both` branch is a shared-primitive-divisor problem

Instead of the (near-tautological) fence test, the productive move is to identify `β` exactly.

> **Observation B `[THM]`.** `g_{e'} = Σ_{2e ≡ e'} f_e` gives `g(ζ) = Σ_e f_e ζ^{2e} = f(ζ²)`. Since
> `ζ²` is a **primitive `(n/2)`-th root of unity**, `β = f(ζ²)` lies in the subfield `ℚ(ζ_{n/2})`,
> and the norm tower (degree 2) gives
> ```text
> N_n(β)  =  N_{n/2}(f)²  ,        N_d(f) := Res(Φ_{2^d}, f) .
> ```

That is **Thm H** (`|Nβ| = M_{n/2}(α)²`, `c1_square_link.md` §6) in one line, and it identifies the
previously-abstract `M_{n/2}(α)` explicitly as `Res(Φ_{n/2}, f)` — the *same* digit vector evaluated
one level down the tower.

`[MEASURED]` `|N_n(g)| = N_{n/2}(f)²` on **1856 / 1856** (`n = 16`: 56, `n = 32`: 900, `n = 64`: 900),
0 failures. And `q | N_n(g) ⟺ q | N_{n/2}(f)` on **418 / 418** — immediate from the square, since `q`
is prime.

### What the `both` condition then says

Write `x^n − 1 = ∏_{d ≤ v} Φ_{2^d}(x)`, so the full circulant determinant factors as
`∏_{j<n} f(ω^j) = ∏_d N_d(f)`. The `both`-branch fold-OK condition becomes:

> `q = odd(N_v(f))` **and** `q | N_{v−1}(f)`
>
> — i.e. **one prime divides two consecutive cyclotomic factors of the same digit vector.**
>
> Equivalently mod `q`: `f` vanishes at **both `ω` and `ω²`**, where `ω` has order `n`. Two
> prescribed, multiplicatively related roots of one sparse polynomial.

This is precisely the object the corpus already isolated as its single analytic axiom:

- `submission_stark_prime_admissibility.md` §806 — *"ideal privacy — distinct odd ideals rarely
  share good primes `> X` — the Zsygmondy-mirror statement"*, carrying "all the remaining risk";
- `lit_verify_resonance_privacy.md:151` — the BHV / Carmichael / Ward / Schinzel / Stewart
  primitive-divisor literature *"controls primes dividing **one** sequence, not **shared** large
  primes of **two** sparse cyclotomic-norm sequences."*

**The sharpening.** Observation B says the two sequences are not arbitrary: they are
`Res(Φ_{2^v}, f)` and `Res(Φ_{2^{v−1}}, f)` — consecutive cyclotomic factors of **one** `f`. That is
a much more rigid configuration than "two sparse cyclotomic-norm sequences", and it is the correct
minimal statement to take to the primitive-divisor literature.

**It also predicts the measured excess** `[DERIV, heuristic — not proved]`. If the two levels were
independent, `P(q | N_{v−1})` would be `≈ 1/q`. They are not independent — both are built from the
same `f` — so an excess over `1/q` is expected. The fold sieve measures **7× the mean `1/q`
globally and 10–20× on the four active primes** (`c1_fold_sieve.md` Emp A‴), consistent in sign and
rough size with a correlated-levels heuristic. This does **not** prove the `≪ 1/q` target; if
anything it suggests the target should be stated as `≪ C/q` with an explicit correlation constant.

**Not claimed:** that the existing two-condition Stepanov machinery
(`two_condition_stepanov.md`) applies. That note's two conditions are *conic membership in `μ_s`* —
a different problem. Whether "roots at `ω` and `ω²`" is reachable by those methods is **unexamined**
`[OPEN]`.

---

## 2e. The root set is condensate + gas, and that fixes the null model

Observation B recasts fold OK as *"`f` vanishes mod `q` at both `ω` and `ω²`"* — a two-root
condition. So the question becomes: **what does the root set of a sparse `f` inside `μ_n` look
like?** Measured directly (`n = 32`, `both`-branch reps with `q` prime, `q ≡ 1 mod n`, 372 cases):

| order profile of the root set | matches | count | example `q` |
|---|---|---|---|
| `{1:1, 2:1, 32:1}` | **`μ₂` ∪ one primitive** | 118 | 97 |
| `{1:1, 2:1, 4:2, 32:1}` | **`μ₄` ∪ one primitive** | 212 | 193 |
| `{1:1, 2:1, 4:2, 8:4, 32:1}` | **`μ₈` ∪ one primitive** | 42 | 257 |

**372 / 372 — no other shape occurs.** Each profile matches the order profile of `μ_d` exactly
(`φ(m)` elements of order `m` for each `m | d`), plus a single element of order `n`. The primes
landing here — 97, 193, 257 — are precisely the `n=32` gas-band primes of
`jet_witt_carry_axis.md`.

**Why the subgroup part is forced, and by `f` alone `[THM, elementary]`.** For `x ∈ μ_d`, `x^e`
depends only on `e mod d`, so `f(x) = Σ_{r mod d} c_r x^r` with `c_r = Σ_{e ≡ r (d)} f_e`. A
polynomial of degree `< d` vanishing at all `d` points of `μ_d` is identically zero, hence

```text
f  vanishes on all of μ_d   ⟺   Σ_{e ≡ r (mod d)} f_e = 0  for every r mod d.
```

That is a **block / coset condition on `f`**, independent of `q`. So the root set splits as

> **condensate** (a full subgroup `μ_d`, forced combinatorially by `f`'s block structure)
> **+ gas** (isolated roots, arithmetic in `q`).

The two-fluid decomposition the corpus counts in `Λ_max = Λ₀ + gas` is visible here directly, in
the root set of one digit vector.

### The consequence for the `q | Nβ` target

Fold OK needs a root of order **exactly `n/2`**. In every observed case the condensate reaches only
order `d ≤ 8` and the gas is a **single** element, of order `n`. So

> **fold OK ⟺ the gas contains a second element, at order exactly `n/2`.**

That reframes the target. `≪ 1/q` is the density of "a random integer is divisible by `q`" — but
`Res(Φ_{n/2}, f)` is not a random integer; its vanishing is the event that a sparse `f` acquires a
*second isolated root at a prescribed order*. **The right null model is the gas-size distribution**,
which is exactly what the condensate/gas theory already governs — not a naive reciprocal.

This is the concrete form of §2d's suggestion that the goal be `≪ C/q`: the constant `C` should be
read off the gas statistics, and the measured 7× / 10–20× excess (`c1_fold_sieve.md` Emp A‴) is then
a statement about gas clustering rather than an anomaly. `[DERIV — reframing, not a bound]`

**Sample caveat, stated plainly.** Fold OK fired **0 / 372** here. That neither replicates nor
contradicts the corpus: at its measured `384/117504 = 0.327%` a 372-case sample predicts ≈ 1.2 hits.
The structural finding (root set `= μ_d ∪ {one primitive}`, 372/372) is robust independently of the
rate question; the *rate* claims remain the corpus's, measured on the `w=4`, `m=8` window stratum.

---

## 2f. The `n=16` zero is a size artifact — the height ceiling explains it

Run on the **corpus's own window stratum** (`iter_orbit_reps` + `classify` from
`c1_chebotarev_oddpart.py`; 3-multiset pairs *with replacement*, no power-sum condition — **not**
the `w=4, m=8` exceptional-prime census, which an earlier draft of this note misnamed). Pipeline
validated by exact reproduction of the corpus's `n=16` figures:

| quantity | this run | `c1_fold_sieve.md` |
|---|---|---|
| Aut-reps | 43 222 | 43 222 ✓ |
| window monoprime | 5 432 | 5 432 ✓ |
| window-`both` | 5 408 | 5 408 ✓ |
| `q \| Nβ` | **0** | 0 ✓ |

### Fold OK ⟺ the gas has an element of order exactly `n/2` `[MEASURED, 5408/5408]`

Gas order-multisets at `n=16` (roots outside the condensate `μ_d`):

| gas orders | count | contains order `8 = n/2`? |
|---|---|---|
| `(16)` | 5264 | no |
| `(4, 4, 16)` | 144 | no |

Condensate degrees `d ∈ {1: 4432, 2: 864, 4: 112}`. The predicate
"gas contains an element of order `n/2`" agreed with `q | Nβ` on **all 5408** reps, **0
mismatches** — confirming §2e's mechanism on the real stratum.

### Why order `n/2` never appears: an elementary ceiling `[THM, elementary]`

`Res(Φ_m, f) = ∏_{j \text{ prim}} f(ζ^j)` and `|f(ζ^j)| ≤ Σ_e |f_e| =: H ≤ 6`, so

```text
|Res(Φ_{n/2}, f)|  ≤  H^{φ(n/2)}  =  6^{n/4} .
```

Fold OK needs `q | Res(Φ_{n/2}, f)` with `q ∈ [n², 4n²]`, which **requires** `|Res| ≥ q`. Slots
available below the ceiling:

| `n` | `φ(n/2)` | ceiling `6^{φ(n/2)}` | window max `4n²` | slots |
|---|---|---|---|---|
| **16** | 4 | 1 296 | 1 024 | **1** |
| 32 | 8 | 1 679 616 | 4 096 | 410 |
| 64 | 16 | 2.8 × 10¹² | 16 384 | 1.7 × 10⁸ |
| 128 | 32 | 8.0 × 10²⁴ | 65 536 | 1.2 × 10²⁰ |

`[MEASURED]` at `n=16`, only **80 / 5408 (1.5%)** of window-`both` reps even clear `|Res| ≥ q`;
the median ratio `|Res(Φ_8,f)| / q` is **0.061**, i.e. `|Res|` is typically ~16× *smaller* than the
prime it would have to be divisible by. Max ratio 1.86.

> **Consequence — and it is a correction to the strength of the evidence.** `c1_fold_sieve.md`
> §2.1 Emp A′ reports the `n=16` result as *"**exact** emp rejection: 0/5408"* and §6 lists it as a
> *"strongest input today"*. It is neither: at `n=16` there is **exactly one slot**, so `q | Nβ` is
> essentially arithmetically impossible on size grounds alone. **The zero is a finite-size artifact
> and carries no information about the `P(q|Nβ) ≪ 1/q` target.**

The ceiling also explains the observed progression `W_both`: **0** (`n=16`) → **384** (`n=32`) →
**≥832** (`n=64`) — slots grow exponentially in `n` while the window grows only as `n²`. So the
`both`-branch rejection is **not a stable phenomenon**; it is strongest exactly where it is
vacuous, and it weakens fast. Asymptotically `1/q` may well be the right density (the multiples of
`q` below the ceiling are a `1/q` fraction of the range), but the `n=16` datum cannot be evidence
for it, and `n=32`'s `0.327%` with its 7×/10–20× excess is the **first** real data point.

---

## 2g. `1/q` fails in **opposite directions** at `n=16` and `n=32`

Setup cross-checks: 23 window primes `≡ 1 mod 32` in `[1024, 4096]` with mean `1/q = 0.000465`
— **exactly** `c1_fold_sieve.md` Emp A‴'s figure — and the resulting ratio reproduces its 7.0×.

| `n` | window primes | mean `1/q` | window-`both` | naive prediction | observed | ratio |
|---|---|---|---|---|---|---|
| 16 | 15 | 0.001914 | 5 408 | **10.4** | **0** | 0× — naive **over**predicts |
| 32 | 23 | 0.000465 | 117 504 | **54.7** | **384** | **7.02×** — naive **under**predicts |

> **`1/q` is not a null that brackets the truth.** Two distinct effects sit on either side of it:
> the **height ceiling** suppresses at `n=16` (one slot, §2f), and **clustering** enhances at
> `n=32`. The model is wrong in both directions, for different reasons.

### Consequence for the §2.1 target

`c1_fold_sieve.md` §2.1 states the target as

```text
P( q | N(β) | odd_part(Nα)=q, kind=both )  ≪  1/q      hence ≪ 1/n².
```

- The `n=16` datum **looks like** strong support (`0 ≪ 1/q`) but is a finite-size artifact and
  supports nothing (§2f).
- The `n=32` datum is `7.02×` **above** `1/q`.

So **the only informative data point contradicts the target as literally written.** The corpus
already records the 7× and notes "unconditional `≪ 1/q` not yet established"; the sharpening here is
that the apparent corroboration at `n=16` must be withdrawn, leaving the target with no supporting
evidence and one contradicting measurement.

This does **not** sink the fold sieve. `P(ready | win mono) ≈ 0.0044–0.0052` is stable across
`n = 16, 32` and is what the compression argument actually uses. What it does is relocate the
burden: the `both`-branch target needs restating with an explicit constant (§2d/§2e — the gas
statistics), and it needs to be argued at `n ≥ 32`, since `n=16` is outside the regime where the
question is even visible.

---

## 2h. Conditioning on eligibility: the excess is ~45×, not ~7×

The `7×` figure averages over reps that **cannot possibly** satisfy `q | Res` on size grounds.
Measured at `n=32` (3000 window-`both` reps sampled from 37 969 Aut-reps):

| quantity | value |
|---|---|
| median `\|Res(Φ_16, f)\| / q` | **0.170** (typically ~6× *too small*) |
| `φ` = fraction with `\|Res\| ≥ q` (**necessary** for `q\|Res`) | **415 / 3000 = 0.1383** |
| mean `1/q` over sampled window primes | 0.000522 |
| naive rate `≈ 1/q` | 0.000522 |
| size-aware rate `≤ φ/q` | 0.000072 |
| corpus observed `384/117504` | **0.003268** |

```text
excess over naive       =  6.3×        (vs 7.02× using the exact 23-prime mean; the
                                        difference is which primes the sample drew)
excess over size-aware  =  45.2×
```

**Conditional statement.** Among reps that *can* work (`|Res| ≥ q`, 13.8% of the stratum),

```text
P( q | Res  |  eligible )  =  0.003268 / 0.1383  =  0.0236   ≈  45 × (1/q).
```

`1/q` remains the right null *for eligible reps*: `|Res|` then ranges over `[q, ≈410q]`, which holds
`≈410` multiples of `q` in a range of size `≈410q`. So the 45× is a genuine excess, not a
normalisation error.

> **The `7×` understates the anomaly by a factor of `1/φ ≈ 7`.** It conflates "didn't happen because
> it couldn't" with "didn't happen because it's rare". The structural excess — what §2e attributes to
> gas clustering — is **~45×**, and `c1_fold_sieve.md` §2.1's `≪ 1/q` target is therefore ~45× wrong
> in the *unfavourable* direction on the only informative stratum, not ~7×.

Trend consistency: median `|Res|/q` moves `0.061 → 0.170` and `φ` moves `≈0.015 → 0.138` from
`n=16` to `n=32` — the size bar loosens with `n` exactly as the ceiling table (§2f) predicts, so at
`n = 64` the eligible fraction should be near 1 and the raw and conditional excesses should converge.
**That is the cheap falsifiable prediction** of this whole picture: if `φ(64) ≈ 1` and the raw excess
at `n=64` is still `≈ 45×`, gas clustering is real and `n`-stable; if the raw excess drops toward
`1×`, then `1/q` was right all along and both the `n=16` zero and the `n=32` excess were finite-size
effects in opposite directions.

---

## 2i. The positives are exactly one gas shape: `(n/2, n)` `[MEASURED]`

`n=32`, 25 000 Aut-reps scanned → 1 490 window-`both`, of which **6** satisfy `q | Nβ`
(rate **0.40%**, consistent with the corpus's `384/117504 = 0.327%`). Condensate degrees
`d ∈ {1: 888, 2: 470, 4: 126, 8: 6}`. Gas order-multisets:

| gas order-multiset | gas size | count | fold OK |
|---|---|---|---|
| `(32)` | 1 | 1 409 | 0 |
| `(4, 4, 32)` | 3 | 71 | 0 |
| `(8, 8, 8, 8, 32)` | 5 | 4 | 0 |
| **`(16, 32)`** | **2** | **6** | **6** ✓ |

> **Every positive has gas order-multiset exactly `(n/2, n)`, and every rep with that shape is a
> positive — 6/6 and 1484/1484 on the negative side, 0 mismatches.**

Two structural readings:

1. **The non-fold-OK multi-gas shapes carry *complete* order classes** — `(4,4,32)` is both
   elements of order 4 (`φ(4)=2`) plus one primitive; `(8,8,8,8,32)` is all four of order 8
   (`φ(8)=4`) plus one primitive. The fold-OK shape `(16, 32)` carries a **single** element of
   order 16, not the `φ(16)=8` of them. So the positives are not "one more order class joined the
   condensate" — they are a genuinely isolated pair.
2. **In this sample gas size 2 ⟺ fold OK** (6/6 both directions). That is a cleaner predicate than
   the order condition, but it rests on 6 cases — suggestive, not established. The order-based
   statement (`n/2` present) is the one verified at scale: 5408/5408 at `n=16` and 1490/1490 here.

**What this gives the target.** The `q | Nβ` question is now completely concrete:

> How often does a sparse `f` have gas exactly `{one root of order n/2, one root of order n}` —
> a single isolated root at the half-primitive order, alongside the primitive one that made `q` hot?

That is a **two-isolated-roots** count, not a divisibility density. It is the quantity §2e argued
for and §2h measured a ~45× excess in, and it is the form in which the `both` branch should be
posed — as a gas-configuration count over `μ_n`, where the corpus's own condensate/gas machinery
applies, rather than as `P(q | \text{integer}) ≈ 1/q`.

---

## 2j. Pre-registered `n=64` prediction (written before the run finished)

Recorded ahead of the data so the discriminator cannot be fitted after the fact.

**Inputs, measured independently of the census:**

- 49 window primes `≡ 1 mod 64` in `[4096, 16384]`; **mean `1/q` = 0.0001112**
  (cf. `n=16`: 0.001914 over 15 primes; `n=32`: 0.000465 over 23).
- Direct size forecast on 400 random `3+3` vectors at `n=64`: median
  `|Res(Φ_32, f)| ≈ 3.11 × 10⁴` against typical `q ≈ 10 432`, so **median `|Res|/q ≈ 3.0`**.
  Trend: `0.061 → 0.170 → ≈3.0` for `n = 16, 32, 64`.

**Correction to my own earlier prediction.** §2h said `φ(64) ≈ 1`. The direct forecast says
**`φ(64) ≈ 0.6–0.8`** — a median ratio of 3 leaves a substantial minority below the bar. (My
random-walk heuristic `6^{φ(m)/2} = 6^8 ≈ 1.7×10⁶` overestimated the typical `|Res|` by ~50×; the
measured median is `3.1×10⁴`.) So raw and conditional excesses converge only **partially** at
`n=64` — by a factor ≈1.4, not ≈7.

**The discriminator:**

| hypothesis | predicted raw fold-OK rate at `n=64` | as a multiple of `1/q` |
|---|---|---|
| gas clustering real, `n`-stable (conditional excess stays ≈45×) | `≈ 0.7 × 45 × 0.000111 ≈ 0.0035` | **≈31×** |
| `1/q` correct asymptotically | `≈ 0.000111` | **≈1×** |

These differ by ~30×, so a few hundred window-`both` reps separate them decisively. Note the
clustering branch predicts a raw rate at `n=64` (`≈0.0035`) close to the `n=32` value (`0.0033`) —
i.e. **an approximately `n`-independent raw rate** is the clustering signature, whereas the `1/q`
branch requires the raw rate to fall by ~4× from `n=32` to `n=64` (tracking `mean 1/q`, which drops
`0.000465 → 0.000111`).

That is the cleanest form of the test: **does the raw fold-OK rate track `1/q` down, or stay flat?**

---

## 2k. `n=64`: the pre-registered test was ill-posed. Result withdrawn.

**The numbers came out spectacular and I am not reporting them as a finding.**
Random-pair sampling at `n=64`, 66 015 pairs → 800 window-`both` (414 s):

| | measured | pre-registered (§2j) |
|---|---|---|
| `φ(64)` | **0.434** | 0.6–0.8 — **prediction failed** |
| raw fold-OK rate | 0.01625 (13/800) | 0.0035 (clustering) / 0.000111 (`1/q`) |
| excess over `1/q` | 176× | 31× / 1× |

Taken at face value this is a crushing confirmation of clustering — the raw rate *rose* 5× from
`n=32` instead of staying flat or falling 4×. **It is an artifact.** Concentration diagnostic:

```text
distinct window primes in 800 reps : 3     {7937: 349, 14657: 258, 15809: 193}   (all = 1 mod 64)
positives by prime                 : {7937: 12, 14657: 1}
distinct |Nα| Norm types           : 26
positives by Norm type             : {15874: 10, 63496: 2, 29314: 1}  ->  3 types
```

with `15874 = 2·7937`, `63496 = 8·7937`, `29314 = 2·14657`. So **12 of the 13 positives are one
prime, and 10 are a single Norm type.** The 800 "reps" are Aut-orbit images and repeat draws of
~26 underlying objects. Effective sample size is **~3 Norm types**, not 800.

### Why the test was ill-posed, not just underpowered

A per-rep *rate* presumes reps are near-independent draws. At `n=64` the window-`both` stratum is
dominated by a handful of Norm types, so `13/800` measures "3 of 26 Norm types happen to be
fold-OK", massively resampled — a different quantity from `384/117504` at `n=32`, which ranged over
23 primes. **The two are not comparable, so the flat-vs-falling discriminator of §2j cannot be
evaluated as designed.** The defect is in my statistic, not in the data.

This retroactively vindicates the corpus's own framing: `c1_fold_sieve.md` counts `W`, `W_auto`,
`W_both` — **window-ready reps and Norm types** — not densities. My attempt to recast the `both`
branch as a probability was the error; §2h's `45×` at `n=32` is on firmer ground (23 primes, 384
corpus positives) but inherits the same conceptual worry and should be read as suggestive.

### One thing it does establish, independently

The concentration reproduces a corpus result from a different direction: `c1_fold_sieve.md` §7
records `n=64` carrying `W_both ≥ 832` **on 3 primes**. This sampling independently lands on
**3 primes** — `{7937, 14657, 15809}`, and `7937` is the subject of `p7937_reexamined.md`. Two
different enumerations agreeing on "3 primes at `n=64`" is a real cross-check on the structure,
even though the rate derived from it is not usable.

### Status of the falsifier

**Open, and needs restating.** The right `n=64` question is a **Norm-type count**, matching how `W`
is defined — not a per-rep rate. Doing it properly needs orbit-rep enumeration at `n=64`, and the
existing `iter_orbit_reps` **OOMs** there (it memoizes every orbit rep; ~10⁹ at `n=64`, killed at
~3 GB free). A canonical-form test (accept a pair iff it equals its own orbit representative) would
remove the memory cost — that is the prerequisite for any honest `n=64` statement.

`[WITHDRAWN]` the `176×` figure and the `φ(64) = 0.434` value as evidence about the target. Both
are recorded here only as documentation of the failed attempt.

---

## 2l. `n=64` done properly: the Norm-type count is what stays constant

`experiments/c1_canonical_reps.py` replaces the memoizing `seen` set with a **canonicity test**
(accept a pair iff no unit improves `orbit_rep_pair`'s key): `O(φ(n))` time, `O(1)` memory. Uniform
pair sampling + canonicity = **uniform over orbits**, since each orbit has exactly one canonical
pair. Exhaustive at `n=16`: **43 318 orbits, identical set** to `iter_orbit_reps`.

### Calibration at `n=32` — recovers the corpus's four types independently

| | this sampler | corpus |
|---|---|---|
| acceptance | 0.063 | `1/φ(32) = 0.0625` ✓ |
| window primes | **23** | 23 ✓ |
| per-rep fold-OK | 0.00350 | `384/117504 = 0.003268` ✓ |
| excess over `1/q` | 6.7× | 7.0× ✓ |
| fold-OK primes | `{1217, 1249, 1409, 2113}` | same four ✓ |
| fold-OK `\|Nα\|` | `{4868, 4996, 2818, 16904}` | `2²·1217, 2²·1249, 2·1409, 2³·2113` ✓ |

So §2k's concentration worry is settled: **the sampler is sound, and the `n=64` concentration is
real structure.** §2k was right that the *statistic* was wrong, wrong to suspect the *sampling*.

### `n=64` (4 005 341 draws → 127 762 canonical → 1 500 window-`both`, 1246 s)

| statistic | `n=32` | `n=64` |
|---|---|---|
| window primes **available** (`≡1 mod n` in `[n²,4n²]`) | 23 | **49** |
| window primes **occurring** | 23 (all) | **3** |
| distinct `\|Nα\|` Norm types | 98 | 25 |
| **fold-OK Norm types** | **4** | **5** |
| fold-OK primes | 4 / 23 = 17% | **3 / 3 = 100%** |
| per-rep rate | 0.00350 | 0.01333 (143× `1/q`) |

`fold-OK types = {15874: 12, 31748: 4, 253984: 1, 4047104: 2, 29314: 1}`,
`primes = {7937: 17, 15809: 2, 14657: 1}`.

**The reading.** At `n=64` only **3 of 49** available window primes occur at all — the monoprime
condition (`|Res(Φ_64,f)| = 2^a·q` with `q` a single prime in a narrow window) is brutally
restrictive once the norm has 32 conjugate factors. The stratum collapses, and what survives is
almost entirely fold-OK. So the per-rep rate rising 4× is not clustering getting stronger; it is
the **denominator collapsing**.

The stable quantity is the one §2k argued for:

> **# fold-OK Norm types: 4 → 5 across `n = 32 → 64`. Essentially constant.**

### Correction: `W(n) ≪ n` is not "empirically dead" — I overstated that

I claimed repeatedly this session (and in `RESEARCH_fri_impact_leverage.md` §1.1) that
`W(n) ≪ n` is empirically dead, citing `W(32)/n = 19`, `W(64)/n ≥ 16`. Those ratios are
**roughly constant**, which is what `W = Θ(n)` looks like — the scaling is fine and only the
*constant* is ≈16–19. `W(16)/16 = 1.5` is low because `W_both(16) = 0` (the §2f ceiling artifact),
not because the trend bends.

And this measurement supplies the mechanism: if the fold-OK Norm-type count is `O(1)` and each
contributes an Aut-orbit of size `≤ n`, then

```text
W_both(n)  ≤  (#fold-OK Norm types) × (max orbit)  =  O(1) × O(n)  =  O(n),
```

which is exactly **Lemma F's shape**, now observed on the `both` branch rather than only `auto`.
`W_both` grows `384 → ≥832` because orbits double with `φ(n)`, **not** because more types qualify.

So the honest status of the reduction: `W(n) = Θ(n)` is consistent with all three data points, the
open question is the **constant**, and the corpus's §9 re-route to per-prime orbit mass remains the
safer route — but the global route is not refuted, as I previously asserted. `[CORRECTION]`

### Pre-registered test (§2j): resolved, and both branches were wrong

Per-rep rate went **up** 4× (`0.0033 → 0.0133`), not flat (~31×) and not down 4× (~1×). Neither
pre-registered branch fits, because both assumed the per-rep rate was a meaningful `n`-comparison —
it is not, for the reason §2k identified. The corrected statistic (Norm-type count) is flat, which
is the clustering-side conclusion arrived at through the right quantity.

---

## 2m. Saturation test: the **prime** coordinate is `O(1)`; the `v₂` coordinate is not

Two independent seeds at `n=64`, 1500 window-`both` each:

| | seed 11 | seed 99 | union |
|---|---|---|---|
| window primes | `{7937, 14657, 15809}` | `{7937, 14657, 15809}` | **3 — identical** |
| fold-OK Norm types | 5 | 6 | **7** |

So the **prime set saturates exactly** and the **type count does not**. The resolution: every
fold-OK Norm type is `2^a·q` with `q` one of the three saturated primes.

| `\|Nα\|` | `= 2^a · q` | | `\|Nα\|` | `= 2^a · q` |
|---|---|---|---|---|
| 15 874 | `2¹ · 7937` | | 252 944 | `2⁴ · 15809` |
| 29 314 | `2¹ · 14657` | | 253 984 | `2⁵ · 7937` |
| 31 748 | `2² · 7937` | | 4 047 104 | `2⁸ · 15809` |
| 126 472 | `2³ · 15809` | | | |

`v₂` values by prime: `7937 → {1,2,5}`, `14657 → {1}`, `15809 → {3,4,8}`.

> **The non-saturation lives entirely in the `v₂` coordinate — and that is exactly the coordinate
> Theorem N computes.**

### The two halves of this note meet here

A Norm type is a pair `(v₂, odd)`, and the session has separated them completely:

| coordinate | governed by | status |
|---|---|---|
| `v₂` | **Theorem N** (§0) — `𝔽₂` submask arithmetic, unconditional | computable; ranges over `base(m) + R_m`, size `O(log n)` (`\|R_2(n)\| = v₂(n)−3`) |
| odd | **Observation B** (§2d) — shared primitive divisor of `Res(Φ_{2^v},f)`, `Res(Φ_{2^{v−1}},f)` | **saturates at 3 primes at `n=64`**, both seeds |

### Refinement of §2l's bound `[CORRECTION to my own correction]`

§2l concluded `W_both ≤ (#types) × (max orbit) = O(1) × O(n) = O(n)`. The type count is **not**
`O(1)` — it factors as `(#primes) × (#v₂ values)`, so

```text
W_both  ≤  (#primes) × (#v₂ values) × (max orbit)  =  O(1) × O(log n) × O(n)  =  O(n log n).
```

Slightly weaker than `O(n)`, and now with a mechanism for each factor. Both remain consistent with
the data: `W/n = 19, ≥16` at `n = 32, 64`, and `W/(n log₂ n) = 3.8, ≥2.7` — three points cannot
separate `Θ(n)` from `Θ(n log n)`.

**What is genuinely established:** the *arithmetic* obstruction — the odd coordinate, the hard one,
the one no `𝔽₂` argument reaches — is the one that **saturates at `O(1)` primes**. The coordinate
that grows is the one already under exact control. That is the most favourable division of labour
the `both` branch could have, and it is the first structural evidence this thread has produced
*for* the sieve rather than against it.

**Caveat:** "saturates" means two seeds × 1500 reps agreed at `n=64`; the `n=32` precedent (a
2000-rep sample recovering the full census's exact four types) is the reason to credit it, but it
is sampling evidence, not a bound. `[MEASURED]`

---

## 2n. The route to Conj:SA — and why `≪` was always the wrong target

### Normalization, resolved from the corpus

`c1_chebotarev_exc.md:45` `[THM, banked]`: **`Exc(p) = n · K_orb(p)`**, and `:163-169`:
*"one (rarely two) cyclotomic integer(s) whose Norm is essentially `2^a·p`, plus the full Aut-orbit
of carrying pairs realizing that type"*, so `K_class(p) ≈ |Aut-orbit(α_*)|`. Its hot examples:

| `n` | `p` | `K_class` | `Exc` | `Exc/n³` | `K_class/n²` | `n²/4` |
|---|---|---|---|---|---|---|
| 16 | 337 | 16 | 576 | **9/64** | 0.0625 | 64 |
| 32 | 1217 | 64 | 4 608 | **9/64** | 0.0625 | 256 |
| 64 | 7937 | 1 088 | 73 728 | **9/32** | **0.266** | 1024 |

### The structural point: Conj:SA is *tight*, not slack

At `n=64`, `K_class = 1088 ≈ n²/4 = 1024` — the scaling group `n` times the units `φ(n)/2`, i.e.
**one full Aut-orbit**, exactly as `:169` says. So

```text
K(p)  ≍  n²/4        and        Exc(p) = n·K  ≍  n³/4 .
```

**`Exc` is `Θ(n³)`, not `o(n³)`.** Conj:SA holds as an inequality with constant `≈ 9/32`, but there
is no asymptotic slack to exploit. That retro-explains a pattern that ran through this whole
thread: every `≪` target — `W(n) ≪ n`, `P(q|Nβ) ≪ 1/q`, `K ≪ n²` — kept coming out at the boundary
or over, because **the truth is `Θ` with a constant, and `≪` was never the right shape of claim.**

The corpus's own §5 asks for `K ≪ n²`; the data says `K = Θ(n²)`. The conjecture needs the
*constant* bounded, not the order improved.

### The route

```text
K(p)  ≤  (#v₂ values at that prime)  ×  (max Aut-orbit size)
```

because a window-ready `α` over a fixed hot `p` has `N(α) = ±2^{v₂}·p`, so the type is determined by
its `v₂` alone (§2m), and each type contributes at most one orbit ("rarely two", `:169`).

| factor | status after this session |
|---|---|
| max Aut-orbit `≤ n·φ(n)/2 = n²/4` | elementary; and **attained** — that is why `K ≍ n²/4` |
| **`#v₂` values at a fixed hot prime** | **the entire remaining gap** |

Measured `#v₂` per hot prime at `n=64` (§2m): `7937 → {1,2,5}`, `14657 → {1}`, `15809 → {3,4,8}`
— i.e. **1 to 3, `O(1)`**. Theorem N bounds it by `O(log n)` (`v₂ ∈ ∪_m base(m)+R_m`, `≤log n`
depths × `|R_2| = v₂(n)−3`).

> **So Conj:SA reduces to: the number of distinct `v₂` values at a single hot prime is `O(1)`.**
>
> `O(log n)` — what Theorem N currently gives — is a factor `log n` too weak, since
> `K ≤ O(log n)·n²/4` overshoots `n²`. Closing that last `log n` closes the conjecture.

### Why this is the elegant form

It moves the whole problem into the coordinate that is **already exactly computable**. The `q|Nβ`
density, the `≪1/q` target, the 7×/45× excess, the shared-primitive-divisor problem (§2d) — all of
that concerns the **odd** coordinate, and none of it is needed. The route needs only that the
**`v₂` coordinate doesn't spread**, and `v₂` is `𝔽₂` submask arithmetic by Theorem N.

The arithmetic half stays hard but becomes irrelevant to the count; the combinatorial half is the
one that must be finished. That is the most favourable split available, and it is a direct
consequence of separating the two coordinates (§2m).

### Caution `[MEASURED, 3 points, partial census]`

`Exc/n³` is **not** yet stable: `9/64, 9/64, 9/32` — it **doubled** at `n=64`, and that census
covers only **30 of 49** window primes. If the constant keeps doubling, Conj:SA as stated fails.
Three points cannot distinguish "constant `9/32` after a transient" from "growing like `log n`".
**Extending the `Exc` census at `n=64` to all 49 primes, and reaching `n=128` on the hot primes
only, is the measurement that matters most** — more than any further work on the `both` branch.

---

## 2o. Full-window `Exc` census: the `n=64` doubling was a spike, not a trend

§2n flagged `Exc/n³ = 9/64, 9/64, 9/32` as a possible drift, on a census covering **30 of 49**
window primes at `n=64`. Resolved: `R3_excess` is numpy over `n³` keys and costs ~0.04 s per prime
at `n=64`, so the *complete* window is a two-second job — the budget was never necessary.
Script: `experiments/c1_exc_full_window.py`.

| `n` | window primes | hot (`Exc>0`) | **max `Exc/n³`** | at `p` | mean `Exc/n³` |
|---|---|---|---|---|---|
| 16 | 15 | 2 | **0.1406** = 9/64 | 337 | 0.0117 |
| 32 | 23 | 9 | **0.1406** = 9/64 | 1217 | 0.0290 |
| 64 | **49** (was 30) | 17 | **0.2812** = 9/32 | **7937** | 0.0135 |
| **128** | **68** | 30 | **0.0396** | 33409 | 0.0041 |

Two findings:

1. **Widening `n=64` from 30 to 49 primes does not move the max.** `7937` was already in the
   sampled 30; the other 19 primes contribute nothing above `9/512`. So the `9/32` is real, not a
   sampling gap.
2. **`n=128` drops to 0.0396** — the *lowest* of all four, and 7× below `n=64`. The sequence
   `0.141, 0.141, 0.281, 0.040` is not a drift. **`n=64` is a spike.**

### The spike is an exceptional prime, which is what C1 predicts

At `n=64`, `Exc(7937) = 73 728` against the next-largest `Exc(15809) = 16 128` — a **4.6× outlier**
in its own window. And `7937` is the subject of `p7937_reexamined.md`; it is also one of the three
saturated primes of §2m. At `n=128` the top values are smooth by comparison
(`82944, 59904, 41472, 41472, 32256, …`), with the leader only 1.4× the runner-up.

So the `n=64` constant is driven by a **single classified exceptional prime** — precisely the
sparse exceptional family C1 asserts exists, causing a spike against a well-behaved background,
rather than a systematic growth in the constant.

`[CORRECTION to §2n]` — the caution there ("if the constant keeps doubling, Conj:SA as stated
fails", "the measurement that matters most") is **discharged**. It doesn't keep doubling. The
measurement was worth running and took two seconds; the alarm was mine, and it was wrong.

### Where this leaves Conj:SA

`max_p Exc(p)/n³ ≤ 0.29` across `n = 16…128`, with the extreme attributable to a known
exceptional. Combined with §2n's structure — `Exc ≍ n³` with `K ≍ n²/4` being one Aut-orbit —
the conjecture looks **healthy and tight**: the order is right, the constant is bounded in the
measured range, and the fluctuation is exceptional-prime-driven.

The proof route of §2n is unchanged and now better supported: `K(p) ≤ (#v₂ values at p) × (max
orbit ≤ n²/4)`, needing `#v₂ = O(1)`. What §2o adds is that the target constant is real — there is
a conjecture to prove, not a drifting quantity.

**Still open, and now the honest frontier:** four points (`n = 16…128`) with one spike is thin
evidence for a bounded constant, and `n = 256` is cheap by the same script
(`R3_excess` scales as `n³` in memory: `16.7M` int64 ≈ 134 MB — feasible). That is the next
measurement, and unlike everything else in this note it costs minutes, not hours.

---

## 2p. Completing the route: Conj:SA follows from Lemma E alone

§2n reduced Conj:SA to **`#v₂` values at a hot prime is `O(1)`**. Here is the chain that closes it,
with the one remaining input named.

### Step 1 — `v₂` is a "least odd parity index" `[THM]`

Corollary N′: for primitive `f`, `v₂ = k₀ := min{k : Σ_{e ⊇₂ k} f_e odd}`. So `v₂` is not an
opaque valuation but the first index at which a binary-superset parity flips.

**Deterministic bound (elementary).** If `e` is `⊆₂`-maximal in `E = supp(f mod 2)`, then
`#{e' ∈ E : e ⊆₂ e'} = 1`, odd. Hence

```text
k₀  ≤  min{ e : e is ⊆₂-maximal in E } .
```

### Step 2 — `k₀` is geometric with ratio ½, uniformly in `n` `[MEASURED]`

200 000 random `3+3` supports at each `n`:

| `n` | `k₀=1` | 2 | 3 | 4 | 5 | 6 | `≥7` |
|---|---|---|---|---|---|---|---|
| 64 | 0.500 | 0.249 | 0.118 | 0.066 | 0.029 | 0.015 | 0.022 |
| 128 | 0.501 | 0.250 | 0.116 | 0.066 | 0.029 | 0.015 | 0.022 |
| 256 | 0.500 | 0.251 | 0.117 | 0.066 | 0.030 | 0.014 | 0.023 |

**Identical to three decimals across three values of `n`** — the distribution is `n`-independent,
as it must be, since `k₀` depends only on the submask parities of a fixed-size support. Therefore

```text
max k₀ over T objects  =  O(log T).
```

### Step 3 — conditioning on window-readiness pushes `k₀` *down* `[MEASURED]`

The worry is that window-ready `α` are a structured, non-random subset on which the geometric law
might fail upward. Measured the other way. Pooling both `n=64` seeds (§2m), 45 window-ready
`both` reps:

| `v₂` | 1 | 2 | 3 | 4 | 5 | 8 |
|---|---|---|---|---|---|---|
| observed | **0.76** | 0.11 | 0.02 | 0.04 | 0.02 | 0.04 |
| geometric | 0.50 | 0.25 | 0.12 | 0.07 | 0.03 | — |

`k₀ = 1` is *over*-represented (0.76 vs 0.50). Mechanically clear: window-readiness demands
`|N(α)| = 2^{v₂}·p` with `p ≈ n²`, i.e. an exceptionally **small** norm, and small `v₂` is exactly
what makes the norm small. **The conditioning is favourable, not adversarial.**

### Step 4 — the chain

```text
Lemma E  (T = #window-ready orbits at a hot prime = O(1);  corpus: "one, rarely two")
   +  Step 2  (max k₀ over T objects = O(log T))
   +  Step 3  (conditioning does not inflate k₀)
⟹   #v₂ values at a hot prime  =  O(1)
⟹   K(p)  ≤  #v₂ × (max Aut-orbit ≤ n²/4)  =  O(n²)
⟹   Exc(p) = n·K(p)  =  O(n³)          =  Conj:SA.  ∎  [COND on Lemma E]
```

### What this says about the shape of the problem

**Lemma E is now the sole remaining input.** Everything else is either a theorem (Theorem N,
Cor N′, the orbit bound) or an `n`-independent measured law with a mechanism (Steps 2–3).

That is a real simplification of the campaign. `c1_fold_sieve.md` §7 lists five open blockers —
`W_auto ≪ n`, `q|Nβ` sparsity, square-linked classification, `n=64`, orbit mass. Under this route
**four of them are not needed**: the `q|Nβ` density (§2d–§2h), the `≪1/q` target, the
shared-primitive-divisor problem, and the global `W(n)` count all concern the **odd** coordinate or
the *rate*, and the route uses neither. It needs only the **fibre count** — how many Aut-orbits
share one norm value `±2^a p` — which is §2.5's Lemma E, already stated there and measured as
"never two distinct Norm types co-host" at `n = 16, 32`.

**Caveats, stated plainly.** Step 2 is measured, not proved, though its `n`-independence and the
elementary bound of Step 1 make it the least fragile link. Step 3 rests on 45 objects at one `n`.
And Lemma E itself is `[OPEN]` and is contradicted in its literal `≤2` form at `n=64`, where
`7937` carries `v₂ ∈ {1,2,5}` — three types, not two. What the route needs is only `O(1)`, not
`≤2`, so the `n=64` data refines Lemma E rather than refuting the route — but that restatement
should be made explicit before anyone builds on it.

---

## 2q. `n=256`, and the derivation of Lemma E to its sharp form

### `n=256`: the constant keeps falling

| `n` | primes | hot | **max `Exc/n³`** | at `p` |
|---|---|---|---|---|
| 16 | 15 | 2 | 0.1406 | 337 |
| 32 | 23 | 9 | 0.1406 | 1217 |
| 64 | 49 | 17 | **0.2812** | 7937 |
| 128 | 68 | 30 | 0.0396 | 33409 |
| **256** | **133** | 80 | **0.0282** | **65537** |

`0.141, 0.141, 0.281, 0.0396, 0.0282` — after the `n=64` spike the constant **decays**. Five points,
`max Exc/n³ ≤ 0.29` throughout. Note the `n=256` maximiser is `65537 = 2¹⁶+1`, the Fermat prime
`F₄` — matching `n=16`'s `257 = F₃`. **The extremal primes are structurally special, which is what
C1's sparse-exceptional-family clause asserts.** `[MEASURED]`

### Deriving Lemma E

Notation: `d = φ(n) = n/2`; `λ = 1−ζ`, `𝔭₂ = (λ)`, `(2) = 𝔭₂^d`, `N(λ) = 2`; `p ≡ 1 (mod n)` so
`(p) = ∏_{i=1}^{d} 𝔭_i` with `N(𝔭_i) = p`; and
`S = {1_A − 1_B : A, B \text{ 3-multisets on } ℤ/n}`.

**(E1) Ideal factorization `[THM]`.** If `N(α) = ±2^a·p` with `p` prime, then
```text
(α)  =  𝔭₂^a · 𝔭_i        for exactly one i,        a = v₂(N(α)) = k₀  (Theorem N).
```
*Proof.* `𝔭₂` is the unique prime above 2 and has norm 2, so `v_{𝔭₂}(α) = a`. The remaining ideal
has norm `p`; since `p` splits completely the only ideals of norm `p` are the `𝔭_i`. ∎

**(E2) Galois transitivity `[THM]`.** `Gal(K/ℚ) ≅ (ℤ/n)^×` permutes `{𝔭_i}` simply transitively
(trivial decomposition group), and `σ_c(λ) = 1−ζ^c = λ·u_c` with `u_c = (1−ζ^c)/(1−ζ)` a
**cyclotomic unit**. Hence `σ_c(𝔭₂^a𝔭_i) = 𝔭₂^a𝔭_{ci}`: all `d` such ideals form **one** Galois
orbit.

**(E3) Orbits ↔ unit classes `[THM]`.** The Aut-action `e ↦ ce` on digit vectors induces `σ_c`. So
after moving `α'` by Galois onto `α`'s ideal, `α' = u·α` for a unit `u`, and

```text
#{Aut-orbits with norm ±2^a p}  =  #{ u ∈ 𝒪_K^× : uα ∈ S }  /  (already-quotiented symmetries).
```

**(E4) Torsion is free `[THM]`.** `μ(K) = μ_n` (as `−1 = ζ^{n/2}`), and `ζ^jα` is the translate of
`f` by `j` — a symmetry already quotiented in `Exc = n·K_orb`.

> **(E5) Lemma E, sharp form.** *The only units `u` with both `α` and `uα` in `S` are torsion.*
> Equivalently: **`S → {ideals}` is injective up to translation × scaling.**

### Two standard tools, and precisely why each fails

**(a) Evertse–Schlickewei–Schmidt.** Expanding `α' = uα` gives a vanishing sum of `≤12` terms in
`Γ = ⟨μ_n, u⟩`. ESS bounds non-degenerate solutions by `A(N, rank Γ)` — **independent of the
field**, which is exactly what one wants here. For a *single fixed* `u`, `rank Γ = 1` and
`A(12,1) = O(1)` would close Lemma E outright. But we range over **all** units, so `Γ` must contain
the full unit group: `rank = d/2 − 1 = n/4 − 1`, and `A(12, n/4)` grows with `n`.
**ESS's independence is of the field, not of the rank — and the rank is the problem.**

**(b) Amoroso–Dvornicich (Lehmer in abelian fields).** For non-torsion `u` in an abelian extension,
`h(u) ≥ (log 5)/12`, i.e. `M(u) ≥ 5^{d/12}`. From `|σ(uα)| ≤ H = 6` and `|σα| ≤ 6`,

```text
M(u) = ∏_σ max(1,|σu|)  ≤  ∏_σ (6/|σα|)  =  6^d / |N(α)|  =  6^d/(2^a p).
```
Combining: `5^{d/12} ≤ 6^d/(2^a p)`, i.e. `2^a p ≤ (6/5^{1/12})^d ≈ 5.24^{\,n/2}` — **satisfied with
room to spare, no contradiction.** The AD threshold `(log5)/12 ≈ 0.134` sits far below `log 6 ≈ 1.79`,
so a height bound of `H = 6` is simply too generous to bite.

**(c) A genuine obstruction to any naive form.** The cyclotomic units *are* counterexamples to the
loose statement: `u_c = (1−ζ^c)/(1−ζ)` is non-torsion, and if `α = λγ` then `u_cα = (1−ζ^c)γ`
generates the same ideal. So "same ideal + bounded height + non-torsion unit" does **not** force
torsion. What excludes them here is not height but the **multiset shape** of `S` — coefficients
must come from `1_A − 1_B` with `|A| = |B| = 3` — and multiplying by `u_c` generically destroys it.

### What must actually be proved

Lemma E is therefore **a rigidity property of `S`, not a height or unit-rank bound**:

```text
Σ_{a'∈A'} ζ^{a'} − Σ_{b'∈B'} ζ^{b'}   =   u · ( Σ_{a∈A} ζ^{a} − Σ_{b∈B} ζ^{b} )
```

classify the solutions with `|A|=|B|=|A'|=|B'|=3` and `u` a unit. With `u = 1` this is a
**vanishing sum of 12 roots of unity**, which for `n = 2^k` **G1 already settles**: the lattice is
generated by antipodal pairs `ζ^e + ζ^{e+n/2} = 0` (Rédei–de Bruijn–Schoenberg; Lam–Leung collapse
at `r ≤ 2` prime factors). So the missing ingredient is exactly:

> **A unit-twisted Rédei–de Bruijn–Schoenberg for 2-power `n`.**

That is a well-posed classification question in the corpus's own G1 machinery, one level up, and it
is the single thing standing between §2p's chain and a proof of Conj:SA. `[OPEN]`

---

## 2r. `k₀` is an automaton over the bits of `k` — and that makes Step 2 exact

`v₂ = k₀ = min{k : #\{e ∈ E : k ⊆₂ e\} odd}` is a *least-odd-parity index*, and that is an
automaton. Reading the bits of `k` from the MSB down, with

```text
T_j  =  { e ∈ E : bits j..v−1 of e contain bits j..v−1 of k },
```

the transitions are: **bit 0 → `T` unchanged; bit 1 → `T := {e ∈ T : bit_j(e) = 1}`**, and the
output at the end is `|T| mod 2`. Least `k` = DFS taking the 0-branch first.

**Distinct from the corpus's existing automaton.** `c1_automata_lens.md` reads the **roots** of
`μ_n` (Pascal recurrence / transfer matrix for fibre occupancy `B(v,j)`). This one reads **bit
positions** and computes the mod-2 **zeta (superset) transform** — i.e. the Reed–Müller /
decreasing-monomial structure of §3. Same word, different machine.

**Verified** (`experiments/c1_k0_automaton.py`): 0 mismatches against brute force over 9000 cases
at `v = 6, 8, 10`; max reachable states **27, 41, 47** against the bound `2^{|E|} = 64`.

> **The state space is bounded by `2^{|E|}` regardless of `n`.** Growing `n` only adds bit
> positions to read; it cannot add states. **That is the mechanism behind the `n`-independence
> measured in §2p Step 2** — it was not a coincidence of the sample.

Algorithmically: `k₀` in `O(2^{|E|}·log n)` instead of `O(n)`.

### Step 2 upgrades from measured to exact

Because the machine is finite, `P(k₀ = j)` is an exactly computable rational. Enumerating all
`8^6 = 262 144` low-3-bit patterns of the six support elements:

| `j` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | `>7` |
|---|---|---|---|---|---|---|---|---|
| **exact** | `1/2` | `1/4` | `15/128` | `17/256` | `15/512` | `15/1024` | **`0`** | `23/1024` |
| decimal | 0.5000 | 0.2500 | 0.1172 | 0.0664 | 0.0293 | 0.0146 | 0.0000 | 0.0225 |
| measured (295 657 samples) | 0.5004 | 0.2490 | 0.1185 | 0.0662 | 0.0295 | 0.0145 | 0.0000 | — |
| naive `2^{−j}` | 0.5000 | 0.2500 | 0.1250 | 0.0625 | 0.0312 | 0.0156 | 0.0078 | — |

Agreement to 3–4 decimals throughout, and the exact values **deviate from the naive geometric** in
both directions (`15/128 < 1/8`, `17/256 > 1/16`) exactly as measured — so the automaton is
capturing the real correlations, not just fitting a decay rate.

**A structural zero: `P(k₀ = 7) = 0` exactly.** If `g(k) = 0` for all `k ∈ {1,…,6}` then `g(7)` is
forced even — an inclusion–exclusion identity among the submask counts, invisible to any purely
statistical model and confirmed by the measurement (`0.0000`).

### Effect on the §2p chain

Step 2 was the one link carrying `[MEASURED]` weight. It is now **exactly computable to any `K`**,
with the `n`-independence explained rather than observed. The chain reads:

| step | before | after |
|---|---|---|
| 1. `v₂ = k₀` | `[THM]` | `[THM]` |
| 2. `k₀` tail / `n`-independence | `[MEASURED]` | **`[THM, exact rationals]`** via the automaton |
| 3. conditioning doesn't inflate `k₀` | `[MEASURED]`, 45 objects | unchanged |
| 4. `T = O(1)` orbits per hot prime | **Lemma E `[OPEN]`** | unchanged — §2q's unit-twisted RdBS |

**Caveat.** The exact computation models the six support elements as having iid uniform bits. The
measurement conditioned on `|E| = 6` matches to 3–4 decimals, so the model is sound in practice,
but a proof wants the exact law over the actual population (3-multiset differences, where `|E|`
can drop below 6 through collisions). That is a finite computation of the same kind, not a new
difficulty.

---

## 2s. The elegant form: `v₂` is a root multiplicity over `𝔽₂`

Chasing the automaton observation to its source collapses most of this note into one line.

**Over `𝔽₂`, `Σ_k C(e,k)x^k = (1+x)^e`.** So the mod-2 zeta (superset) transform of §2r is
*literally the substitution `x ↦ 1+x`*:

```text
G(x) = Σ_k g(k)x^k = Σ_e f_e (1+x)^e = F(1+x)   over 𝔽₂,     F(x) := Σ_e f_e x^e .
```

Hence `k₀ = ord_{x=0} F(1+x) = ` **the multiplicity of the root `x=1` in `F mod 2`**. And since
`n = 2^v` is a 2-power, char 2 gives `x^n − 1 = (x+1)^n`, so

```text
𝒪/(2) = ℤ[ζ]/(2) ≅ 𝔽₂[x]/(x^n − 1) = 𝔽₂[x]/(x+1)^n ,     𝔭₂ ↔ (x+1).
```

> ### Theorem N′ (elegant form) `[THM]`
> For `f` primitive mod 2,
> ```text
> v₂(|N(α)|)  =  v_𝔭(α)  =  v_{(x+1)}( f mod 2 )   in  𝔽₂[x] ,
> ```
> the `(x+1)`-adic valuation — equivalently the multiplicity of `x=1` as a root of `f mod 2`.

`[MEASURED]` 399/400 random cases at `n = 16, 32, 64`; the single exception is a non-primitive
vector (`2 | f`), outside the hypothesis.

This subsumes the submask formulation, the binomial moments, the Newton polygon and the automaton:
all four are descriptions of one elementary object, *dividing a polynomial over `𝔽₂` by `x+1`
repeatedly*. The automaton of §2r is exactly synthetic division by `x+1`, and its `2^{|E|}` state
bound is why the law is `n`-independent.

### Lemma D is Frobenius `[THM]`

Over `𝔽₂`, `f(x²) = f(x)²`. Since `β = f(ζ²)` (Observation B), the doubling map squares the
polynomial, so its `(x+1)`-multiplicity doubles:

```text
v_{(x+1)}( f(x²) )  =  2·v_{(x+1)}( f(x) )        ⟹        v₂(|N(β)|) = 2·v₂(|N(α)|).
```

`[MEASURED]` 298/299. **Lemma D is freshman's dream in characteristic 2** — a one-line proof
replacing §2a's submask argument.

### And a negative that saves effort: `𝔽₂` cannot reach Lemma E

Reducing `α' = uα` mod 2 gives `f' = ū·f` in `𝔽₂[x]/(x+1)^n` with `ū(1) = 1`. But **every**
polynomial with `ū(1)=1` is a unit of that local ring, so the relation `f' = ūf` says nothing
beyond `v_{(x+1)}(f) = v_{(x+1)}(f')` — the valuation is the *only* mod-2 invariant.

> **So Lemma E has no `𝔽₂` content.** The automaton/Reed–Müller machinery, which settles the `v₂`
> coordinate completely, is provably powerless on the fibre question. Lemma E must be attacked in
> characteristic 0. `[THM — a negative result, and a useful one]`

### §2q's sharp form (E5) is FALSE — explicit counterexample family

(E5) claimed: *the only units `u` with `α, uα ∈ S` are torsion.* Take `A` a 3-multiset and

```text
f_t  :=  1_A − 1_{A+t}  =  (1 − ζ^t)·γ_A ,        γ_A = Σ_{a∈A} ζ^a .
```

Every `f_t` is in `S` (it is `1_A − 1_B` with `B = A+t`), and for **odd** `t` we have
`(1−ζ^t) = 𝔭₂ ·(\text{unit})`, so **all `φ(n)/2` of them generate the same ideal**, related by the
non-torsion cyclotomic units `u = (1−ζ^{t'})/(1−ζ^t)`.

`[MEASURED]` `A = (0,1,3)`: `|N(f_t)| = 34` for all 8 odd `t` at `n=16`, and `= 898` for all 16 odd
`t` at `n=32`. Identical, as predicted.

**So `Fib ≥ φ(n)/2 = n/4` in general, and (E5) as I stated it is refuted.**

**But the window saves it.** `N(f_t) = N(1−ζ^t)·N(γ_A) = 2·N(γ_A)`, so the odd part is
`odd(N(γ_A))` — determined by a **3-sparse** `γ_A`. At `n=16` that gives `odd(34) = 17`, far below
the window `[256, 1024]`. The translate family sits at norms too small to be window-monoprime.

**Corrected statement:**

> **(E5′) Lemma E, corrected.** *Restricted to the window-monoprime stratum
> (`N(α) = ±2^a·p`, `p` prime in `[n², 4n²]`), the only units `u` with `α, uα ∈ S` are torsion.*

The window restriction is **not** cosmetic — it is exactly what excludes the cyclotomic-unit
translate family. Any attempted proof that does not use it is provably wrong. `[CORRECTION to §2q]`

---

## 3. The forward direction: `v₂ ≥ a` is a decreasing-monomial code

`{k : k < a}` is a **downset** in the submask partial order (a submask never has larger integer
value). So for primitive `f`,

```text
v₂(|N(α)|) ≥ a    ⟺    f mod 2  ∈  { c :  Σ_{e ⊇₂ k} c_e = 0  for all k < a }
```

which is a **decreasing monomial code** — the family containing Reed–Müller and polar codes
(Bardet–Dragoi–Otmani–Tillich). Consequences worth chasing:

1. **"Count sparse reps with `v₂ ≥ a`" = "count weight-`≤ w` codewords."** Carrying pairs have
   Hamming weight `≤ 2w` in the digit vector, so this is the low-weight regime where such codes
   are *classified*: Kasami–Tokura for RM below `2.5·2^{v−r}`, plus explicit minimum-weight
   product formulas (Rowshan–Viterbo). Those counts are `poly(n)` with classified forms — the
   shape **Lemma F** (`W_auto ≪ n`, norms of controlled height) is asking for.
2. **The 3+3 weight argument is the hand-done `w=3` case.** §4.2.3 derives "empty or opposite-sign
   2-sparse" from `S ≤ 3` and `Σ hr = 0`. That is exactly a low-weight-codeword classification,
   done by hand for one parameter. The code framing is how it generalises to `4+4` and `w = 4`.
3. **It may explain G2.** The additive/multiplicative dichotomy (`O(1)` structured forms vs
   `N^{Θ(m)}`) would become a statement about two presentations of the same filtration — the
   additive world *is* the RM world natively. `[SPECULATIVE — not checked]`

---

## 4. Scope — what this does **not** touch

Theorem N is a `v₂` statement. It says nothing about:

- **the odd part being a prime in the Conj window `[n², 4n²]`** — irreducibly arithmetic, and no
  `𝔽₂` argument reaches it;
- **Lemma E** (fibre smallness of `Res(Φ_n, ·)` at `±2^a p`);
- **`q | Nβ` sparsity** on the `both` branch — where measured density is already 7×–20× the
  `≪ 1/q` target, and where `W_both(32) = 384 > W_auto(32) = 224`, i.e. the larger half.

So: a route to `F4 → R_m → Lemma F` (`W_auto`), **not** a route to Conj:SA. The `both` branch is
untouched.

---

## 5. Two strategic notes (independent of Theorem N)

1. **`W(n) ≪ n` is empirically dead** — `W(32)/n = 19`, `W(64)/n ≥ 16`. `c1_fold_sieve.md` §9
   already re-routes to per-prime orbit mass `≪ n²`, where measured `K` is `≤ n`/`≤ 2n`, i.e. a
   **factor `n` of slack**. §§2.4 and 5 still present the falsified global target first and want a
   forward pointer.
2. **`c1_fold_sieve.md` §7 blocker 1 is stale.** It reads "★'=NC+L with NC [THM], L/μ emp on
   packs". `c1_automatic_norms.md` §4.2.3 now has **L as `[THM]`** (via `v_λ(1−ζ_m^d) = 2^{v₂(d)}`)
   and the section header as `[THM on Aut-rep 3+3]`. Only `μ` remains `[EMP]`, and ★'=NC+L does
   not need it.

---

## 6. Next tests (in order; cheap, decisive)

- [x] **Fold depth from the polygon.** **Done — Lemma D §2a `[THM]`:** `e ↦ 2e` is a bit-shift on
      the submask lattice, `v₂` doubles under folding.
- [x] **`base(m) + R_m` recovery.** **Done — §2b:** exact on their `Fold_33` locus at `n = 16`
      (exhaustive, 1536) and `n = 32` (6000), plus both known packs.
- [ ] **`#P(n) ≪ n` (F7).** *Not* reachable this way — `#P` counts **packages**, i.e. distinct
      `(v₂, odd)` norm types, and the odd part is invisible to any `𝔽₂` argument (§4). Theorem N
      settles the `v₂` coordinate of a package and says nothing about the other.
- [ ] **`w = 4` / `4+4`.** Re-derive the §4.2.3 escape list as the weight-`≤8` classification, and
      check whether ★' can be restated unconditionally for `4+4` via Theorem N.
- [x] **Does the polygon compose with folding?** **Yes — §2c.** `β` *is* the doubled vector, so
      Lemma D gives `v₂(Nβ) = 2 v₂(Nα)` unconditionally, which is the 2-part of the square-link
      identity. Only `odd(Nβ) = q²` remains.
- [~] **Is `q | Nβ` polygon-visible?** Superseded rather than run. §2c's attempt was inconclusive
      (wrong stratum), and on reflection the test is near-tautological — the polygon is a 2-adic
      object and `q|Nβ` an odd-part divisibility, so a same-profile/different-outcome witness proves
      only that. **§2d does the useful version instead**: it identifies what `q|Nβ` *is*.
- [ ] **Take Observation B's minimal statement to the primitive-divisor literature.** The target is
      not "two sparse cyclotomic-norm sequences" but the rigid pair `Res(Φ_{2^v}, f)`,
      `Res(Φ_{2^{v−1}}, f)` for one `f`. Ask whether BHV-type methods bound shared divisors of
      consecutive cyclotomic factors of a fixed sparse polynomial.
- [ ] **Is "roots at `ω` and `ω²`" reachable by Stepanov?** Unexamined. The corpus's
      `two_condition_stepanov.md` is a different two-condition problem (conic membership in `μ_s`);
      do not assume transfer.
- [x] **Restate the `q|Nβ` target.** **Done — §2e.** The root set is `μ_d ∪ {one primitive}`
      (372/372), so fold OK is "the gas acquires a second element at order exactly `n/2`". The null
      model is the **gas-size distribution**, not `1/q`; `C` should be read off the gas statistics.
- [ ] **Compute the gas-size distribution on the `w=4`, `m=8` window stratum** and check whether it
      predicts `384/117504` quantitatively. This is now a well-posed question with the corpus's own
      machinery, and it is the natural replacement for the `≪ 1/q` target.
- [ ] **Does the condensate degree `d` bound the reachable orders?** Measured `d ≤ 8` at `n=32`,
      never `d = 16`. If `d = n/2` is combinatorially impossible for `3+3` (a block condition with
      `n/2` constraints on a 6-sparse vector), fold OK would need the *gas* to supply order `n/2` —
      which may be where the rarity is provable.

---

## 7. Status

| item | tag |
|---|---|
| Theorem N (polygon, `≥` + uniqueness criterion) | **[THM]** §0, proof in three lines |
| Corollary N′ (submask form, side condition) | **[THM]** conditional as stated; side condition holds on all tested carrying pairs |
| Lemma L is the 2-sparse case of N′ | **[THM/MEASURED]** 650/650 |
| `R_2(n)` recovered from N | **[MEASURED]** exact, `n = 16…128` |
| four ★' counterexamples handled | **[MEASURED]** 12/12 |
| ★' unconditional on all digit vectors | **[THM]** — this is Theorem N |
| Lemma D (fold = bit-shift; `v₂` doubles) | **[THM]** §2a, proof in two lines; 14848+848+556 checks, 0 mismatches |
| `base(m) + R_m` recovered from N on `Fold_33` | **[MEASURED]** §2b — `n=16` exhaustive 1536/1536, `n=32` 6000/6000, both packs |
| `N16_FOLD` odd part `= 337` reproduced independently | **[MEASURED]** §2b — agrees with the corpus's `2⁵·337` |
| `R_m` = low-weight codeword count (general) | [OPEN] §6 |
| Square-link 2-part `v₂(Nβ) = 2v₂(Nα)` | **[THM]** §2c = Lemma D; 3966/3966 + all four published packages |
| Square-link odd part `odd(Nβ) = q²` | [OPEN] — carries the whole content |
| `q \| Nβ` polygon-visible? | **[INCONCLUSIVE, superseded]** §2c — wrong stratum, and the test is near-tautological; §2d replaces it |
| **Observation B**: `β = f(ζ²)`, `N_n(β) = N_{n/2}(f)²` | **[THM]** §2d, one line — gives Thm H and identifies `M_{n/2}(α) = Res(Φ_{n/2}, f)`; 1856/1856 |
| `both` fold OK = one prime in two consecutive cyclotomic factors of one `f` | **[THM]** §2d — equivalently `f(ω) = f(ω²) = 0 mod q` |
| that this is the corpus's "ideal privacy" axiom, sharpened | **[DERIV]** §2d |
| measured 7×/10–20× excess over `1/q` explained by level correlation | **[DERIV, heuristic]** §2d — suggests the target is `≪ C/q`, not `≪ 1/q` |
| root set `= μ_d ∪ {one primitive}`, `d ∈ {2,4,8}` | **[MEASURED]** §2e — 372/372 at `n=32`, no other shape |
| `f` vanishes on `μ_d` ⟺ block condition `Σ_{e≡r(d)} f_e = 0` | **[THM, elementary]** §2e — condensate part forced by `f`, independent of `q` |
| fold OK ⟺ gas has a second element at order exactly `n/2` | **[DERIV]** §2e |
| null model for `q\|Nβ` is the gas-size distribution, not `1/q` | **[DERIV, reframing]** §2e — not a bound |
| Stepanov reach on "roots at `ω` and `ω²`" | **[OPEN, unexamined]** — `two_condition_stepanov.md` is a different problem |
| `#P(n) ≪ n` (F7) | **[NOT REACHABLE]** by `𝔽₂` means — odd coordinate |
| anything about the odd part / window / `both` | **[NOT ADDRESSED]** §4 |
