# PRIZE ROUND 632 — **THE VERIFIER**, built and run on the deployed menu: R631 said the per-prime side is a per-instance decision rather than a theorem, so here is the decision procedure — three layers (unconditional certificates → witness search → reduction handoff) — and its verdicts: **BabyBear, KoalaBear and Goldilocks have EXPLICIT TIVs at rank 128** (weights 8, 10, 27, exhibited and independently re-verified), Mersenne31 has no conductor-256 domain at all, and **Stark252 / BN254 / BLS12-381 are open and cheap to close** — plain LLL is 3.7× short of the regime where a witness would be visible, and the deciding run is `δ₀ ≤ 1.0083` at rank 128, a routine `fpylll`/`g6k` job

**2026-08-28. The deliverable R631 §5 asked for: "a verifier, not a bound."**
`experiments/r632_tiv_verifier.py` — stdlib-only, `--prime`/`--p`/`--all`, exit codes
`0 = proved free`, `1 = TIV exists`, `2 = invalid input`, `3 = undecided`. The whole deployed menu
runs in 37 s. The three small-prime witnesses are the round's new content: R631 could prove a TIV
exists for those primes (pigeonhole) but not exhibit one; now they are exhibited.

---

## 1. What it decides

For a prime `p` with `N* | p−1` (arena `N* = 256`, rank `L = 128`, R631) and `g` of exact order `N*`:

> ### does a nonzero ternary `c ∈ \{−1,0,1\}^L` satisfy `Σ_{i<L} c_i g^i ≡ 0 (mod p)`?

## 2. The three layers

**L1 — unconditional certificates** (exact, instant; R630 §§3–4):
`log₂p > (L/2)log₂L` ⟹ **proved free**; `2^L > p` ⟹ **a TIV exists**; and `w^{L/2} < p` ⟹ **no TIV
of weight `≤ w`** (the reported weight floor).

**L2 — witness search.** A found vector is a *proof*, and every candidate is re-verified exactly, so
the search may only ever cost a miss, never a false positive. Three probes, in order: integral LLL at
the **full arena rank** (that is the actual question), a birthday collision on binary vectors where
`p` is small enough to make it cheap, and integral LLL on sublattices where witnesses are plentiful.

*Design note.* The first implementation used floating-point Gram–Schmidt and **failed silently** at
31-bit entries — dot products reach `2^{68}`, past the double mantissa, and the "reduced" basis came
out at norm 58 against a Gaussian `λ₁ ≈ 2.6`. The shipped version is **integral LLL** (Cohen 2.6.7),
exact integer arithmetic throughout; it reduces the same instance to norm `2.8` in 0.1 s. At these
magnitudes floats are not an optimisation, they are a bug.

**L3 — handoff.** When undecided, the verifier reports what a decisive run would need — the
root-Hermite factor `δ₀ ≤ (√L / p^{1/L})^{1/L}` and the corresponding blocksize — and `--emit-basis`
writes the exact `L × L` kernel basis (determinant `p`) for `fpylll`/`g6k`.

## 3. The verdicts

| prime | `log₂p` | L1 | verdict |
|---|---|---|---|
| BabyBear `2^{31}−2^{27}+1` | 30.9 | pigeonhole | **TIV exists — witness, weight 8** |
| KoalaBear `2^{31}−2^{24}+1` | 31.0 | pigeonhole | **TIV exists — witness, weight 10** |
| Goldilocks `2^{64}−2^{32}+1` | 64.0 | pigeonhole | **TIV exists — witness, weight 27** |
| Mersenne31 `2^{31}−1` | 31.0 | — | **invalid: `256 ∤ p−1`** (`v₂(p−1) = 1`) |
| Stark252 | 251.0 | no TIV of weight `≤ 15` | undecided; heuristic free by 48.1 bits |
| BN254 (Fr) | 253.6 | no TIV of weight `≤ 15` | undecided; heuristic free by 50.7 bits |
| BLS12-381 (Fr) | 254.9 | no TIV of weight `≤ 15` | undecided; heuristic free by 52.0 bits |

The three witnesses were **independently re-verified** — `g` re-derived, order checked exactly
`256`, and `Σ c_i g^i mod p` recomputed from scratch: all zero, all ternary, all nonzero. One of
them in full (BabyBear, `g` of order 256, support `\{1,3,6,12,13,14,17,27\}`):

```
c = 0+0-00+00000-+-00-000000000+0 0…0     (weight 8, rank 128)
```

**Mersenne31 is a structural aside worth keeping**: `v₂(2^{31}−2) = 1`, so it has no 2-power smooth
domain at all — which is why Circle STARKs exist, and why it never enters this question.

## 4. The null result, priced honestly

For the three large primes plain LLL at rank 128 reaches `‖v‖ = 39.7` with `‖v‖_∞ = 12`, against a
ternary bound `√L = 11.3` and Gaussian `λ₁ ≈ 10.8`:

> ### LLL lands **3.7× above** the regime where a ternary vector would have been visible. **The null result therefore carries essentially no evidential weight** — it is not even weak evidence of absence.

What would decide it: `δ₀ ≤ 1.0083` at rank 128 — roughly BKZ-60 to BKZ-85, hours on commodity
hardware with `fpylll`/`g6k`. **The question for the three deployed primes that matter is open and
cheap to close**, and R630 §7's `2^{−37.6}` density says the prior is strongly on "free".

## 5. Fences

- A **TIV existing does not break safety.** B150(iv)'s dichotomy says the *failing difference* must
  be a TIV, not that every TIV is a failing difference; the census difference set is a strictly
  smaller, structured subset of the ternary cube. What the three witnesses kill is the **blanket**
  certificate for those primes.
- A **run that finds nothing is not a certificate.** Exact `ℓ∞`-SVP at rank 128 is out of reach, and
  R630 §6's Door 2 (the `ℓ₂` Gaussian heuristic coinciding with the ternary cube's own radius) is why.
  The verifier says `undecided`, never `free`, on a null search.
- The arena (`N* = 256`, `L = 128`) is the **menu row**; R631 §4 shows it moves with the rate, and at
  `ρ = 1/16` the rank is 256, where the heuristic predicts TIVs. `--rank` takes that as a parameter.
- L1's "proved free" branch is exercised by no deployed prime (R631 §2: it needs `log₂|F| < 32`); it
  is retained because the tool is also run at reduced rank, where it does fire.

## 6. Next

Point `fpylll` at the three emitted bases. That is the whole remaining per-prime task at the menu
row, and it is an afternoon's work for someone with the toolchain. Candidate for graduation into
`linter/` alongside `stark_lint.py` once the verdicts are recorded.

**The prize is not proved.**
