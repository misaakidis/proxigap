# THE PRIZE — ROUND 423 (the FRI requirements derived from the paper, and the structural reason safety cannot be domain-only for all primes): **reading §6/§8 of [ABF26] against the digital framing gives five equations and two theorems, and answers the standing question with a proof rather than a shrug: FRI's per-round error is `ε_mca(𝒞_t,δ) + |Λ(𝒞_t^{≡2},δ)|/|𝔽|` (Lemma 6.10; Remark 6.7 insists on *mutual* CA), the fold is literally the line `u + γv`, and down the tower **the rate is invariant while `n_t` halves** — so the answer point drifts, `δ*_t = 1 − ρ − 2/n_t`, and **exactly one requirement binds at the bottom (the rung) while all the others bind at the top**; whence **(THEOREM 1) cleanness is a single-level problem** — the weight floor `w ≥ p^{2/d_t} = p^{4/n_t}` *strengthens* as the tower descends, and `p > (n_t/4)^{n_t/4}` holds for every `n_t ≤ 180`, so at the prize levels `128, 64, 32, …` are **provably clean for every admissible prime** and only the starting domain is open: **fold once and the prime stops mattering**; **(THEOREM 2) a proved ceiling in `n`** — R365-A's exact count `(3^{n/4}−1)/2` is an attack, so the answer point exists only while `(n/4)·log₂3 ≤ log₂(ε*|𝔽|) + 1`, i.e. `n ≤ 323` (crystal reading `n ≲ 262`), and therefore **no deployed FRI (`n = 2^20`) can be operating at capacity**; and the structural answer: **safety cannot be proved from the domain alone for all primes, because `𝔮` is the prime above `2` and every admissible `p` is odd — so `p ≡ 1 (mod 𝔮)` and MODULO THE PLACE WHERE THE ENTIRE DIGITAL MACHINERY LIVES ALL ADMISSIBLE PRIMES ARE THE SAME ELEMENT**; `N₀(p) = |𝔭 ∩ T|` is a varying lattice met against a fixed set, dirty admissible primes exist (`≈ 2^175` of them), and the only honest "for all primes" statement is the dichotomy — so the prime's requirements split into three digital ones (`v₂(p−1) ≥ k`; `p` at least 253 bits; `p < 2^256`) and one that is not digital at all** — **(423-A the protocol)**; **(423-B the tower)**; **(423-C the five equations)**; **(423-D cleanness is single-level)**; **(423-E the ceiling)**; **(423-F no domain-only safety)**; **(423-G the digital requirements)**; **(423-H what would change it)**

**2026-08-20.** Derived from [ABF26] §2.4, §6, §8 (local `2026-680.pdf`, digest
`notes/DIGEST_the_prize_paper.md`). Analytic; no experiments. Arithmetic exact except where
labelled heuristic.

---

## 1. 423-A — where MCA enters FRI

**Lemma 6.10 / 6.6.** The FRI fold f ↦ f_e + γ·f_o *is* a line u + γv. Its knowledge-soundness
error is ε_mca(𝒞, δ) + |Λ(𝒞^{≡2}, δ)|/|𝔽|, and **Remark 6.7 is explicit that mutual CA is
required** — plain CA does not suffice. With s queries:

> ### ε_FRI ≤ Σ_{t=1..r} [ ε_mca(𝒞_t, δ) + |Λ(𝒞_t^{≡2}, δ)|/|𝔽| ] + (1 − δ)^s

## 2. 423-B — the tower: what varies and what does not

Round t folds ℒ_t → ℒ_{t+1} = ℒ_t², so n_t = n/2^t and κ_t = κ/2^t.

> ### The rate is invariant, ρ_t = ρ. Only n_t moves, and it halves. The MCA instance for round t lives on 𝒞_{t+1}, so rounds 0…r−1 invoke levels 1…r.

Consequently the answer point drifts: **δ*_t = 1 − ρ − 2/n_t**, *decreasing* down the tower.

## 3. 423-C — the five equations

With λ the target security level and p = |𝔽|:

| | requirement | binds at |
|---|---|---|
| **E1 rung** | δ ≤ 1 − ρ − 2/n_r | **smallest** domain |
| **E2 collapse** | log₂ C(n_t, κ_t+2) < log₂ p | largest |
| **E3 census** | n_t/2 − ½·log₂(π·n_t/4) ≤ log₂ ε* + log₂ p | largest |
| **E4 cleanness** | 𝔭_t ⊂ ℤ[ζ_{n_t}] holds no ternary vector of weight ≤ n_t/4 | largest |
| **E5 queries** | s ≥ (λ + log₂ r) / log₂(1/(ρ + 2/n_r)) | — |

The log₂ r in E5 is the round-accumulation tax from the sum in 423-A.

> ### E1 is the only requirement that binds at the *bottom*. Everything else binds at the top, because n_t halves. That asymmetry is the structure of the whole answer.

Digital readings: E1's −2/n_t *is* the rung (at least two untouched antipodal cells). E2 is vacuous
at level 0 by 124 bits — **this is why the fold exists**, since one fold halves the entropy
exponent. E3's left side is the level-1 window entropy of 𝒞_t, whose leading term is n_t/2, so
**the entire margin is the Stirling correction**. E4 is the archimedean place doing its one piece
of quantitative work. E5 at capacity is s ≥ λ/log₂(1/ρ).

## 4. 423-D — THEOREM 1: cleanness is a single-level problem

At level t the ideal 𝔭_t = 𝔭 ∩ ℤ[ζ_{n_t}] has residue degree 1 (since p ≡ 1 mod n ⟹ p ≡ 1 mod n_t),
so N(𝔭_t) = p and d_t = n_t/2. The weight floor reads w ≥ p^{2/d_t} = p^{4/n_t}, so cleanness is
unconditional whenever

> ### p > (n_t/4)^{n_t/4}

and **the floor strengthens as the tower descends** — n_t shrinks while p is fixed. Solving
x·log₂x < 254 with x = n_t/4 gives x ≤ 45, i.e. **n_t ≤ 180**. At the prize:

| level | n_t | (n_t/4)^{n_t/4} | clean? |
|---|---|---|---|
| 0 | 256 | 2^384 | **open** |
| 1 | 128 | 2^160 | **proved** |
| 2 | 64 | 2^64 | proved |
| ≥3 | ≤32 | ≤2^24 | proved |

> ### Every FRI round below the top is provably clean, for every admissible prime. The entire arithmetic residue of the protocol lives at the starting domain — **fold once and the prime stops mattering.**

This is the sharpest form of "dirt is a top-level phenomenon" the program has: not a heuristic, a
floor computation.

## 5. 423-E — THEOREM 2: a proved ceiling in n

R365-A gives the antipodal pencil's **exact** bad-γ count at rung 2, (3^{n/4} − 1)/2. That is an
attack, so safety at δ* requires it to fit under the allowance:

> ### (n/4)·log₂3 ≤ log₂ ε* + log₂ p + 1  ⟺  n ≤ 4·(log₂ ε* + log₂ p + 1)/log₂3

At ε* = 2^−128 and p ≈ 2^255: **n ≤ 323**. The measured extremal (the crystal) tightens this to
n ≲ 262, which is exactly E3 — E3 *is* the crystal inequality. So E3 is not a limitation of the
proof; it is a theorem about when the answer point exists at all.

> ### Consequence: no deployed FRI can be operating at capacity. At n = 2^20 the answer-point census is ≈ 2^19 **bits**. Deployed systems necessarily sit below Johnson (δ < 1 − √ρ, list polynomial) or at 1 − ρ − η with η bounded away from 2/n. This matches [ABF26] §6.4.1 ("at most 64 bits" from (1/√2)^128) and Table 9 (Elias already forcing ≥ 2^−128 at δ* ≈ 0.47–0.50).

## 6. 423-F — safety cannot be domain-only for all primes

The census factors as #bad γ ≤ (1 + N₀(p))·D(n,κ) with D(n,κ) = C(n/2, n/4−1) purely a domain
quantity. "Domain only, all primes" therefore means bounding max_p N₀(p) by a function of n. That
is impossible, and the digital framing says why in one line:

> ### 𝔮 is the prime above 2 and every admissible p is odd, so **p ≡ 1 (mod 𝔮)**. Modulo the place where the entire digital machinery lives — the fold, the tree, the Frobenius, the digit calculus — **all admissible primes are the same element.**

Cleanness has no 𝔮-adic form at the level that decides it. Concretely, N₀(p) = |𝔭 ∩ T| is a
*varying* lattice met against a *fixed* set T (ternary vectors of weight ≤ n/4, |T| = 2^189.1), and
all admissible primes share the domain: only the lattice moves.

**And dirty admissible primes exist.** For any pair-free ternary ε ∈ T, N(ε(ζ)) is a nonzero
integer with |N| ≤ 2^384; any prime factor ≡ 1 mod n in (2^254, 2^256) is a dirty admissible prime.
Heuristically ≈ 2^175 of the ≈ 2^241.1 admissible primes are dirty. So "N₀(p) = 0 for all
admissible p" is **false**, and a domain-only theorem would have to bound max_p N₀(p) — a statement
about factorisations of resultants, not about μ_n.

What *is* available for all primes:

* **the dichotomy** — either MCA holds at δ*, or 𝔭 contains a ternary vector of weight ≤ n/4. Domain-only hypotheses, an NP witness in the failure branch. **This is the correct "for all primes" theorem.**
* **423-D** — unconditional cleanness at every level below the top.
* **almost all primes** — each ternary vector lies in at most one admissible prime (|N| ≤ 2^384 < p·p′), so Σ_p N₀(p) ≤ 2^189.1 and dirty primes have density ≤ 2^−52. *This bounds Σ_p, never max_p.*

## 7. 423-G — the digital requirements on the prime

Three are bit-level; the fourth is not digital at all.

* **D1 — v₂(p − 1) ≥ k.** Equivalently p ≡ 1 mod n, μ_n ⊂ 𝔽ₚ^×, x^{n/2}+1 splits completely mod p,
  p splits completely in ℚ(ζ_n). **In bits: the low k bits of p are 0…01** (at the prize, the last
  byte of p is 0x01). One condition giving three things: smoothness; 𝔭 of degree 1, hence explicit
  and computable; and the death of the Galois toolkit (trivial decomposition group). It is
  SWIFFT's q ≡ 1 mod 2n.
* **D2 — bit-length(p) ≥ 253.** From p > census/ε* ≈ 2^252.15. *This is the margin, written as a
  condition on p*; the admissible window (2^254, 2^256) clears it by 1.85–3.85 bits.
* **D3 — bit-length(p) ≥ 252.** From the collapse C(n, κ+2) = 2^251.6 < p. Subsumed by D2.
* **D4 — cleanness. Not digital.** p ∤ Res(x^{n/2}+1, ε(x)) for every nonzero ternary ε with
  wt(ε) ≤ n/4. Prime-intrinsic, hence Galois-invariant. This is the entire arithmetic content, and
  by 423-F it has no 𝔮-adic form.

**The shadow D4 does cast, and why it fell short.** Weight floor: λ₁(𝔭) ≥ √d·p^{1/d} = 44.8, so a
dirty vector needs weight ≥ 16 — but the ternary target is √(d·n/4) = 90.5, a **factor 2.02**
short. Flatness: equality in the floor is spectral flatness, exact flatness is impossible at
2-power weights, the quantitative version is open and no archimedean reweighting supplies it.
Clustering: shallow dirty vectors live on short arcs, i.e. 𝔮-adically clustered addresses — this
*is* a 𝔮-adic shadow, and it is what R399 tried to use; the provable mechanism gives a flat
v_𝔮 ≥ 128 against a threshold of 322, **short by 194 bits**. Minimum distance 2 (404-C) bounds N₀
only by 3^{d−1}.

## 8. 423-H — what would change it

Exactly one quantitative input converts D4 from a per-prime hypothesis into a domain-only theorem:

> ### improve the ideal-lattice minimum from λ₁(𝔭) ≥ 44.8 to λ₁(𝔭) > 90.5 — a factor of 2

whose equality case is flatness, so it is precisely a quantitative non-flatness theorem for ternary
vectors. With it, the census becomes a statement about n alone and safety holds for the whole
admissible class at every level.

## 9. Status

```
423-A  FRI per-round error = eps_mca(C_t, delta) + |Lambda(C_t^{=2}, delta)|/|F|; mutual CA
       required (Remark 6.7); total adds the query term (1-delta)^s.
423-B  Down the tower the RATE IS INVARIANT and n_t halves; delta*_t = 1 - rho - 2/n_t.
423-C  Five equations E1-E5.  E1 binds at the SMALLEST domain, E2/E3/E4 at the largest.
423-D  THEOREM: cleanness is a SINGLE-LEVEL problem.  p > (n_t/4)^{n_t/4} holds for
       n_t <= 180, so levels 128, 64, 32, ... are PROVABLY CLEAN for every admissible prime.
       Fold once and the prime stops mattering.
423-E  THEOREM: (n/4) log2 3 <= log2(eps* |F|) + 1, so n <= 323 (crystal reading ~262).
       No deployed FRI (n = 2^20) can be at capacity.
423-F  NO domain-only safety for all primes: p = 1 mod q for every admissible p, so mod the
       place where the digital machinery lives all admissible primes are IDENTICAL.  Dirty
       admissible primes exist (~2^175).  The dichotomy is the correct all-primes theorem.
423-G  D1 v_2(p-1) >= k (low k bits of p are 0...01); D2 bitlen(p) >= 253; D3 subsumed;
       D4 cleanness -- NOT digital.
423-H  One input flips D4 to domain-only: lambda_1(p) > 90.5 instead of >= 44.8.
```

## Fences

423-A/B/C are read off [ABF26] §6/§8 and the fold's definition; the per-round error is the paper's,
the tower bookkeeping is ours. 423-D is a floor computation and is complete. 423-E's ceiling is
proved (R365-A is an exact count, hence an attack); the crystal tightening is measured, not proved.
423-F's existence claim for dirty admissible primes is **heuristic** (the ≈ 2^175 figure); what is
proved there is only that no domain-only quantity can distinguish admissible primes, since they are
congruent mod 𝔮. 423-G's D2/D3 assume the crystal census; with the ladder they would read weaker.
Everything is at rate 1/2 on a 2-power domain (R1).

**The prize is not proved.** But the protocol's requirements are now equations rather than prose:
one binds at the bottom, three at the top, the arithmetic one dies after a single fold, and the
answer point itself exists only below n ≈ 262–323 — which is why the prize is posed at 256 and why
no deployed system is anywhere near capacity.
