# THE ALGORITHM
### Deciding the seam for a given field — three procedures, one lemma, and what each settles
**2026-08-18.** Companion to `THE_ANSWERS.md` (the answers), `THE_REDUCTION.md` (the chain),
`INSIGHTS.md` (the understanding). This document specifies, in implementable form, the computation
that R301-A named and R308 sharpened: **the certificate the prize needs for a concrete field.**
Everything here is a *specification*; nothing has been run. **The prize is not proved**, and no
algorithm can prove it — algorithms decide instances, and the prize's remaining content is exactly
one instance (R300's selection problem).

---

## 0. What is being decided, and why it is the whole remaining given-field question

By **281-C** the adversary escapes the characteristic-zero classification (281-B, unconditional)
**only** if `𝔭` divides a nonzero height-one element of `ℤ[ζ_{256}]`; by **287-A/303-A** the
structured given-field gate closes as soon as the *even-weight* ternary part of that budget is under
`0.918`; and by **288-A** each such element serves at most one admissible prime. So:

> ### **THE DECISION.** Given an admissible pair `(p, α)` — `p` prime, `p ≡ 1 \pmod{256}`, `α ∈ 𝔽_p^\times` of order `256` — and a weight bound `W`, decide whether the **relation lattice**
> `\;𝔭 \;:=\; \{\,ε ∈ ℤ^{128} \;:\; \textstyle\sum_{i<128} ε_i\,α^{i} ≡ 0 \pmod p \,\}\;`
> contains a nonzero vector with all entries in `\{0,\pm1\}` and (even) weight `≤ W`.
>
> **"No" ⟹ the given field is clean up to `W`**, and with `W` at the ledger's threshold the
> structured gate closes with `0.94` bits to spare — Banaszczyk-free, RSD-free.

`𝔭` has an explicit basis: rows `(p,0,\dots,0)` and `(-α^{i} \bmod p,\;0,\dots,1,\dots,0)` for
`i = 1..127` (the `1` in position `i`); `\det 𝔭 = p`.

**Two inputs from the campaign, used by every procedure below.**

- **(I1) the norm window (R288-A).** `\deg D_ε < 128 = \deg Φ_{256}` and `Φ_{256}` irreducible give
  `N(D_ε) ∈ ℤ∖\{0\}`; Parseval (`\sum_{j\ \mathrm{odd}}|D_ε(ζ^j)|^2 = 128w`) and AM–GM give
  `p ≤ |N(D_ε)| ≤ w^{64}`. Hence `\|ε\|_2^2 = w ≥ p^{2/128} = 15.83` and the cofactor
  `𝔠 := (D_ε)/𝔭` has `N(𝔠) ≤ w^{64}/p`.
- **(I2) forced flatness (R305-A).** The same window forces the AM–GM defect below
  `Δ_w = 128\log_2 w - 508`, hence the autocorrelation budget
  `\sum_{t≠0}c_t(ε)^2 \lesssim \ln2\,w^2Δ_w/64` — `11.1` at `w = 16` against a typical `256` — and
  a log-embedding vector of norm `\lesssim 0.83` (over the 64 complex places).

---

## 1. Algorithm E — certified enumeration (classical, per field)

> **ROUND 317 — Algorithm E is costed.** The certified enumeration tree at the floor radius is
> **measured** (`10, 84, 506` nodes at `h = 8, 16, 32`; the Gaussian-heuristic node model reproduces
> it to `1.05\times` and converging) and extrapolates with the standard GSA to **`2^{28.63}` nodes at
> `h = 128` on a BKZ-40 basis** — minutes, negligible memory. That beats R312's classical MITM by
> `2^{37}` and R316's Grover route by `2^{8.6}`. Also `λ_1^2` **exact** at three levels (`17, 27,
> 38`), extrapolating to `≈126` at `h = 128` against the threshold `16` — **R170's `λ_1^2 ≈ 28` is
> corrected; it is the `h = 16` value, not the asymptote.** The remaining gap between *computation*
> and *proof* is the enumerator's floating-point GSO; see `notes/PRIZE_PROOF_ROUND317_20260818.md`.

> **ROUND 312.** Two updates. (a) `𝔭` is, matrix for matrix, an instance of the **TU Darmstadt Ideal
> Lattice Challenge** (Plantard–Schneider, ePrint 2013/039, Algorithm 1) with the determinant turned
> down from `2^{10d}` to `2^{2d}` — see `LATTICE_CHALLENGE_ATTEMPT.md`. (b) Algorithm E is
> **reinstated as the only feasible certified route**: round 312 recomputed Algorithm S's cost
> honestly at `2^{66.5}`, so for a certificate of emptiness the lattice geometry beats alphabet
> enumeration by `≈2^{30}` (312-D). S keeps a distinct role — it is arithmetic-only, with no
> floating point and no basis-quality assumption, which is what a *formal* proof wants.


The direct route: the target is a short vector of `𝔭`, and (I1) puts the search radius **at the
proved minimum**, so this is a proof-of-emptiness, not a deep search.

```
ALGORITHM E (per field; classical)
input   p, alpha, weight bound W (even), W <= 25
output  the list of ternary relations of weight <= W  (expected: empty)

E1  build the basis B of p-ideal as above                       (128 x 128 integers)
E2  reduce B  (LLL, then BKZ with increasing block size)
E3  certified enumeration of  { v in p-ideal : ||v||_2^2 <= W }  (Fincke-Pohst / pruned
      enumeration with PROVABLE, not heuristic, pruning)
E4  for each v found: report v if all entries lie in {0, +-1}
E5  if none found: CERTIFICATE -- the field is clean up to weight W
```

**Why the radius is favourable.** With `\det 𝔭 = p = 2^{255}` in dimension `128`, the
Gaussian-heuristic count of lattice points in the search ball is

| `W` | 16 | 20 | 25 | 40 | 125 |
|---|---|---|---|---|---|
| expected points | `2^{-189.3}` | `2^{-168.7}` | `2^{-148.1}` | `2^{-104.7}` | `2^{0.5}` |

so the ball is empty with `≈150$–$190` bits of room, and (E3) is a *certified emptiness* proof
rather than an enumeration of a populated region. The proved floor is `λ_1^2 ≥ 15.83` (I1); the
random-lattice scale is `λ_1^2 ≈ 118.6`; R170's measurement of the ideal lattice suggests
`λ_1^2 ≈ 28`. **Under any of the three, `W ≤ 25` sits at or below `λ_1`, which is the regime
certified enumeration handles.**

*Cost*: the hard part is (E3) in dimension 128 with a **provable** guarantee. This is at the
feasible edge of current lattice practice (SVP-record territory), not beyond it, and — crucially —
the instance is the *easy* direction: certifying that a ball is empty, with 150 bits of margin.

---

## 2. Algorithm F — the flatness filter (classical, `p`-free, **all fields at once**)

The most valuable procedure, because it removes `p` from the problem entirely (R305-B).

```
ALGORITHM F (once, for every admissible field simultaneously; classical)
input   weight w (even), 16 <= w <= 25
output  the set  T_w  of ternary vectors that COULD be a relation at some admissible prime

F1  budget := ln2 * w^2 * (128 log2 w - 508) / 64          # 11.1 at w = 16
F2  DFS over supports S subset of {0..127}, |S| = w, building the difference multiset
      m_t := |S cap (S-t)|  incrementally;
    PRUNE whenever the partial support already forces
      sum_{t != 0} (parity and magnitude lower bound on c_t^2)  >  budget
    [the binding constraints: sum_t m_t = w(w-1)/2 over lags t = 1..127, and c_t = m_t mod 2,
     so at most ~budget lags may have ODD m_t -- almost every lag must be even]
F3  for each surviving support, search the 2^w sign patterns for
      sum_{t != 0} c_t^2 <= budget                          # each even lag needs a sign cancellation
F4  output T_w  (heuristically EMPTY: the demand is a large deviation of a sum of ~127 terms
      from a typical value 256 down to 11, against only 2^82.3 candidate vectors)
```

> ### **If `T_w = ∅` then NO admissible prime has a ternary relation of weight `w`** — the band closes for *every* field at once, unconditionally, with no prime ever entering the computation. This is the single highest-value computation in the campaign: one finite classical search settling the seam's most dangerous band for the whole family of fields the challenge quantifies over.

*Structure that makes it prunable*: at `w = 16` the budget `11.1` permits at most `≈5` nonzero lag
pairs out of `127`, while the difference mass is fixed at `\binom{16}{2} = 120` unordered pairs. So
almost every lag must carry an **even** number of pairs — the support must be a *doubled* difference
configuration (`≈60` lags of multiplicity exactly 2, the rest empty) — and **Sidon supports are
maximally bad** (all multiplicities 1, giving `\sum c_t^2 = 240`, twenty-two times over budget).
The DFS prunes on the parity of partial difference multiplicities, which is severe.

---

## 3. Algorithm P — the ideal-theoretic route (quantum, per field, extends the band)

Uses (I1) to make the instance *principal* and (I2) to make the short generator *unique*.

```
ALGORITHM P (per field; quantum polynomial time per candidate)
input   p, alpha, weight bound W
output  the ternary relations of weight <= W, if any

precompute (ONCE for K = Q(zeta_256), independent of p):
  P0  the class group Cl(K), the unit group, and the cyclotomic-unit basis of the
      log-unit lattice                                    [Biasse-Song, quantum poly]

per instance:
  P1  C := W^64 / p                                        # cofactor norm bound
  P2  enumerate the ideals c with N(c) <= C.  Only q = (1-zeta) (norm 2), the degree-1
      primes above ell = 1 mod 256, and the degree-2 primes above ell = -1, 127, 129
      mod 256 have small norm; everything else has norm >= 3^64.
  P3  for each c:  test whether  p-ideal * c  is principal  [class-group discrete log]
        if principal, obtain a generator g               [PIP; Biasse-Song]
  P4  reduce g to the short generator: Babai round-off of Log(g) against the
      cyclotomic-unit basis of the log-unit lattice       [CDPR]
  P5  sweep the 512 torsion units +- zeta^k (negacyclic shifts of the coefficient vector)
      and test each for ternarity and weight <= W
  P6  if nothing survives for any c: CERTIFICATE
```

**Lemma P (uniqueness up to torsion — unconditional, and it replaces CDPR's distributional
hypothesis).** Let `d_1, d_2` be ternary relations of weight `≤ 25` generating the same ideal. Then
`d_2/d_1` is a **root of unity**.

*Proof.* `u := d_2/d_1` is a unit. By (I2) each `\mathrm{Log}(d_i)` has `\ell^2`-norm `≤ 0.83` over
the 64 complex places, so `\|\mathrm{Log}(u)\|_2 ≤ 1.66`. By **Amoroso–Dvornicich** every
non-torsion algebraic number in an abelian extension of `ℚ` has Weil height `≥ \tfrac{\log5}{12} = 0.1341`;
for a unit, `h(u) = \tfrac{1}{128}\|\mathrm{Log}(u)\|_1`, so `\|\mathrm{Log}(u)\|_1 ≥ 17.17` and
`\|\mathrm{Log}(u)\|_2 ≥ 17.17/8 = 2.146`. Since `1.66 < 2.146`, `u` is torsion. ∎

> ### **Consequence: the short generator is unique up to the negacyclic orbit, with a `29\%` margin.** CDPR's guarantee is distributional; Lemma P is pointwise and unconditional, and it is exactly what step P4 needs — *the campaign's own flatness bound supplies the algorithm's hypothesis.*

**The band.** Cost is entirely (P2):

| `W` | 16 | 18 | 20 | 24 | 26 | 32 |
|---|---|---|---|---|---|---|
| `N(𝔠) ≤` | `2^{2.0}` | `2^{12.9}` | `2^{22.6}` | `2^{39.4}` | `2^{46.8}` | `2^{66.0}` |
| candidate ideals | **3** | `2^{8.8}` | `2^{17.6}` | `2^{33.7}` | `2^{40.8}` | out |

---

## 4. Why all three stop at `w ≈ 25` — one inequality, three faces

> ### The norm window `p ≤ |N(D_ε)| ≤ w^{64}` is tight exactly for `w \lesssim 25`, and when it is tight it says three things at once: the **cofactor is small** (so P applies), the element is **forced flat** (so F's budget bites *and* Lemma P holds), and the **search radius sits at `λ_1`** (so E is a proof-of-emptiness). Above `w ≈ 26` the window opens and all three mechanisms dissolve together. **It is one arithmetic fact wearing three hats.**

Beyond the band, the campaign's tools are R173 (`w ≤ 40`, almost all primes, density `2^{-9.3}`) and
288-A (`w ≤ 128`, densities `2^{-46.2}` zero-form and `2^{-113.0}` mass-form). The band
`w ∈ [26, 92]` remains the honest hard region for a *named* prime.

---

## 5. What each settles

| | scope | model | band | settles |
|---|---|---|---|---|
| **E** | one field | classical, feasible-edge | `w ≤ 25` | that field's low band, certified |
| **F** | **all fields** | classical, finite search | `w ≤ 25` | the low band for **every** admissible prime at once |
| **P** | one field | quantum poly | `w ≤ 24` | that field's low band, cheaply, in the quantum model |

**Priority: F, then E, then P.** F is `p`-free and settles the challenge's whole field family; E is
the classical certificate for a deployed instance; P is the cheapest in its model and the sharpest
statement of *why* the instance is decidable at all.

**None of them proves the prize.** They decide instances. What remains after any of them is the
all-words classification (S2's Lemma D and Lemma M — finite in shape, conditional on cleanliness)
and the band `w ∈ [26, 92]`, where only the density statements apply.

---

## 6. Fences

(I1) and (I2) are proved in R288-A and R305-A with their own fences (305-A's second-order expansion
is safe at `w = 16` and should be redone before quoting constants at `w ≥ 24`). Algorithm E's
Gaussian-heuristic counts are heuristics used only to argue the ball is empty *with margin*; the
certificate is (E3)'s provable pruning, and certified enumeration in dimension 128 is at the edge of
practice — "feasible" is a statement about kind. Algorithm F's pruning is described, not analysed:
**its running time is unknown**, and the claim "heuristically empty" is a large-deviation estimate,
not a bound. Algorithm P uses **Biasse–Song** (quantum polynomial-time class group, unit group and
PIP in arbitrary number fields) and **Cramer–Ducas–Peikert–Regev** (short-generator recovery in
prime-power cyclotomic rings, cyclotomic units as the log-unit basis) — both **flagged for citation
check**; Lemma P is proved here and removes CDPR's distributional hypothesis, but P4 still needs
CDPR's *basis-quality* analysis for the rounding to reach the unique short generator. Amoroso–Dvornicich's
`\log5/12` is used as stated for abelian extensions. Cofactor-ideal counts in §3 use the splitting
structure plus a PNT estimate — grade, not exact. **No computation was run**; every number here is
displayed arithmetic or a cited heuristic.

---

*The certificate the prize needs is an instance of the problem family whose presumed hardness
underwrites post-quantum cryptography — the same lattice, approached from the opposite side: we need
this one instance provably **empty** where that field needs instances practically **unsearchable**.*
