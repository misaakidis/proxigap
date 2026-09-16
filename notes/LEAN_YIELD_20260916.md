# The lean yield of 2026-09-14 … 16

*Branch `claude/lean-yield-20260916`, branched from `main` at `4a6e0292`. This branch carries the part
of the run `c47a78e5..4a6e0292` (28 commits, 32 files added) that survived audit, and nothing else.
`main` keeps the full record with every retraction in place — that is what the never-delete convention
is for. This is the presentation layer, not a replacement.*

*Harness: `experiments/ns1003es_yield.py` — `PASS P1 P2 P3 P4 P5 N1 … N9`, 2 s, stdlib only.*

---

## 0. READ THIS BEFORE ADDING ANYTHING

Three quarters of that run re-derived material that was already banked, because it was written without
reading the following. Read them first.

- **`PRIZE_GRAPH.md`, the O2 row — O026 §§115–125.**
  §121 already states piercing as a **linear recurrence** of the line's sequence, with the annihilators
  a *two-generated module* because the window is shorter than `2t`.
  §115 already has the census `3^{n/2M}/(n/M)` for the **two-term family**.
  §117 already states the descent to periodicity of order `2^{⌈log₂ a⌉−1}` **as the open conjecture**
  (O2ℤ) — true for `D = ∅`, open for the general line.
- **`M.parity_dichotomy` (corpus, PROVED).** `v(e_j(T)) = min_i(h·v₂(N_i) + i)` **iff** the minimiser
  count is odd, and strictly greater when even. Any class set, any section, every layer, every
  conductor; two lines from the residue field being `𝔽₂`. **An "`r*` theorem" is a corollary of this.**
- **`M.binomial_form`, `M.mass_bound` (corpus, PROVED).** The second is the energy / Cauchy–Schwarz
  bound — Link 3 of `THE_GENERAL_CHAIN.md`. A "Galerkin energy gate" is that mechanism.
- **The corpus `negative_ledger`.** In particular `M.echo_does_not_recurse` (*"(ONE OCTAVE) is FLAT,
  not inductive"*), `M.single_functional_is_insufficient` (*"the obstruction has codimension ≥ 2"* —
  so a single-criterion chain is impossible, not merely undiscovered), and
  `K.crystalline.the_locus_generation_conjecture_is_false_at_32` (orbit count grows `1, 4, 16`).

**And the chain you are probably looking for already exists**: `PRIZE_GRAPH.md` §3½, four lines, three
proved. Line 4 — *for every `T ⊆ ℤ/2h` with no two elements `h` apart, the triple-sum count is not
`h`-periodic mod 4* — is the open problem. Elegance was never the bottleneck.

---

## 1. What survives

### P1 — the descent theorem, exact, with no defect `[P] [T]`

With `L = ⌈log₂ a⌉`,

```
    e_1(T) = ⋯ = e_{a−1}(T) = 0    <=>    T is a disjoint union of mu_{2^L}-cosets
```

over `ℤ[ζ_n]`, so `2^L | t`, and `e_a(T) = 0` unless `2^L | a`. Exhaustive over **all** `(t, a)` at
`n = 8, 16`, zero mismatches.

**What is new relative to §117**: §117 states this with a *census-free defect* allowed and marks it
true for `D = ∅`. At rate ½ over `ℤ[ζ_n]` the defect is **empty** — the descent is exact. §65's shell
closure gives period `n/2^{⌊log₂(a−1)⌋}`, one octave weaker.

### P2 — the rate-½ coordinate-line census, closed form `[P] [T]`

```
    census(n, a)  =  (3^{n/(2a)} − 1)/2     if a is a power of two,
                  =  0                       otherwise.
```

Exact at every rung of `n = 4, 8, 16`. The `3` is the three states of an antipodal pair of `μ_{n/a}` —
absent, this representative, the other — and the census counts those choices of the right parity. This
is the **coordinate-line companion** to §115's two-term `3^{n/2M}/(n/M)`.

Octave invariance is a corollary, not a measurement: `n/(2a)` is invariant under `(n,a) → (2n,2a)`.

### P3 — the antiperiodic law, proved `[P] [T]`

On the ray `a = t = n/4` with `s = t/2`, a `μ_s`-coset with representative `r ∈ ℤ/8` has product
`−ω^r` (`ω = ζ^s`, order 8), so a union of two cosets has `w = ω^{r₁+r₂}` and `w⁴ = (−1)^{r₁+r₂}`. The
census is the number of unordered pairs of `ℤ/8` with that sum — the orbit count of the involution
`r ↦ (r₁+r₂) − r`: **4** when the sum is odd (no fixed point), **3** when even (two).

> **census 4 ⟺ `w⁴ = −1` ⟺ the recurrence modes are roots of `X^n + 1`, not `X^n − 1`.**

The extremum is **antiperiodic** — it lives in `ℤ[X]/(X^n+1)`, the ring this campaign calls the
fundamental object, reached here from the counting side. Verified `n = 16 … 256`. It is a fixed-point
count, not a coincidence.

### P4 — the prize's rung is empty for the coordinate line `[P]`

`a* = 8193` is **odd**, so `t* = 2^19 − 8193 = 516095` is odd, and `e_1(T) = 0` forces `|T|` even.
Hence `census(2^20, 8193) = 0`: nothing pierces the coordinate line at the prize's rung. Narrow but
exact — it closes the coordinate-line stratum there, and nothing more.

### P5 — Kummer coverage at the prize `[T]`

`popcount(516095) = 18`, so `2^18/(t*+1) = 50.8 %` of layers are decided by the digit-0 Kummer
condition. Coverage is governed by the **popcount**, not the size: total on `t = 2^r − 1`, worth `1/t`
on `t = 2^r`.

### Also carried on this branch

- **`notes/ROUTE_A_DIGIT_LAW_20260915.md`** + `experiments/ns1003ed_digitlaw.py` — §89's cancellation
  rule generalised from `v(2) = 4` to `v(2) = h`, computing the middle layer exactly. The only note of
  the 28-commit run with **no retractions**, and it credits §89 and `M.parity_dichotomy` correctly.
- **`notes/HOW_TO_PROVE_SAFETY_20260914.md`** + `experiments/ns1003ea_duality.py` — the route, the five
  equivalent forms of (K1), the lower-bounds-are-abundant / upper-bounds-are-scarce asymmetry, and four
  general lemmas. Its two `[X]` are sound in-place corrections, one of which is P5 above.

---

## 2. What was dropped, and why

| dropped | reason |
|---|---|
| the `r*` theorem and the g-expansion route | corollary of `M.parity_dichotomy` / inside `M.binomial_form`, both PROVED and banked. The note cited **no** banked source. |
| the Galerkin energy gate | Link 3 / `M.mass_bound`'s mechanism. Cited no banked source. |
| the recurrence dictionary, the octave map, the "unitary evolution" framing | O026 §121 and §115 |
| the ternary chain | §31(b) already proves the ternary/antipodal-balance iff |
| the free points (R1) | already named `(S1-rec)`, O026 §§126(d), 127 |
| (ZOS), (THRESH), the middle-window trichotomy | refuted — witnesses kept in the negative ledger |

Net: 32 files to 7.

---

## 3. The open position, unchanged

O2 is **false at `a* = 4097` and open at `a* = 8193`**; the margin at 8193 is **3.8 bits** (§123). The
named target is (S1) of §124 — *every pencil's pierced family lies in ≤ 14 classes* — which §125 shows
is field-independent. O3 is a `≈2^84`-node enumeration. O4, O5, O6 are open.

Nothing on this branch touches any of them.

**Fence.** P1–P3 are characteristic zero, computed exactly in `ℤ[ζ_n]` on the basis
`1, z, …, z^{n/2−1}` with `z^{n/2} = −1`; the one arithmetic input is
`ker(ℤ[ℤ/n] ↠ ℤ[ζ_n]) = (1 + x^{n/2})` for `n` a power of two. P4, P5 are arithmetic on the prize's own
parameters. Nothing here is measured-only.

**The prize is not proved.**
