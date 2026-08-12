# BOUNDING THE MINIMAL SOLUTIONS — four reductions, one simpler theorem, and an exact threshold law
**2026-08-12.** Attacks `notes/SBpp_gap_divisors_20260812.md` §3.
Code `experiments/SBpp_minimal_count.py`, data `notes/data_SBpp_minimal_count.txt`.

> **Not closed, but the target has moved a long way.** Three things:
> 1. **A better-shaped target.** `m ≤ n·m₀/(h+1)` where `m₀` is the number of minimal solutions
>    **through a fixed point**, and `m₀ = 1` *exactly* in char 0. So S-B″ ⟸ **`m₀ = O(1)`** —
>    *"through any point there is `O(1)` minimal solution"*.
> 2. **A simpler and sharper Theorem B.** One resultant over `x^n−1` uses all `h` conditions at
>    once and is sharp in the weight: `p^h ≤ s^{n/2}`. Applied to *minimal* solutions (weight
>    `≈ 2h` rather than `≈ n/2`) it cuts the residual factor from **9.49 to 6.5**.
> 3. **An exact threshold law, measured 4/4 on exhaustive cells:** accidental solutions exist
>    **iff `h·log₂p < n(1 − 1/M)`** — precisely when the annealed total `2^n/p^h` overtakes the
>    structured total `2^{n/M}`. *Entropy beats structure at an exactly computable point.*

---

## 1. Theorem B′ — the same certificate, one line, sharp in the weight

Let `P_A(x) = Σ_{a∈A}x^a`, `|A| = s`. Take the resultant against the **whole** of `x^n−1`, not
against a single cyclotomic factor:

> ### THEOREM B′ [PROVEN]
> `Res(P_A, x^n−1) = ∏_{i<n} P_A(ζ^i) ∈ ℤ`. Fixing the prime `𝔓` over `p` with `ζ ↦ w` (which is
> unramified of residue degree 1, as `p` splits completely), each hypothesis `Â(i) ≡ 0` contributes
> `v_𝔓(P_A(ζ^i)) ≥ 1`, so **`p^h | Res(P_A, x^n−1)`**. Parseval over *all* `n` roots gives
> `Σ_i |P_A(ζ^i)|² = n·s`, so by AM–GM `|Res| ≤ s^{n/2}`. Hence
> > **either `P_A(ζ^i) = 0` for some `i` (char-0 structure), or `h·log₂p ≤ (n/2)·log₂ s`.**

Compared with the previous formulation this uses **all `h` conditions** rather than the `⌈h/2⌉`
coprime ones, needs no Galois bookkeeping and no descent, and carries the **weight `s` explicitly**.
At `s ≈ n/2` it reproduces Theorem B exactly (`9.50n`). Its value is that `s` is now a lever:

> **Accidental solutions of weight `s` require `h·log₂p ≤ (n/2)log₂ s`.**

**Consequence [conditional on the weight claim].** In char 0 minimal solutions have weight exactly
`M ≤ 2h`. *If* that persists in char `p`, Theorem B′ applied to minimal solutions needs only
`h·b > (n/2)log₂(2h)`, i.e. `1−δ−ρ > log₂(2n(1−δ−ρ))/(2b)`. At `ρ = 1/2, n = 2^20, b = 255` that
solves to

> **`δ ≤ 0.46861`, against Theorem B's `0.46296` — an improvement of 5926 grid steps**, and the
> residual factor to `r_E` drops from **9.49 to 6.5**.

## 2. Four reductions for `m := #{minimal solutions}`

> ### R2 (point multiplicity) [PROVEN] — the useful one
> `𝒟_h` is cyclic, so the solution set is invariant under `A ↦ A+1`; hence
> `m₀ := #{minimal solutions containing a}` is independent of `a`. Counting incidences,
> `m·(h+1) ≤ Σ_{A minimal}|A| = n·m₀`, so
> > **`m ≤ n·m₀/(h+1)`.**
> In char 0 the minimal solutions are the `μ_M`-cosets, which **partition** `μ_n`, so `m₀ = 1`
> exactly. **S-B″ ⟸ `m₀ = O(1)`.**

> ### R3′ (separation, twice the MDS bound) [PROVEN]
> Distinct solutions of the **same** weight `s` satisfy `|A ∩ A'| ≤ s−h−1`, hence
> `|A Δ A'| ≥ 2h+2`. *Proof.* If `|A∩A'| ≥ s−h`, pick `C ⊆ A∩A'` with `|C| = s−h`; by D3, `C`
> determines the unique weight-`s` solution containing it, so `A = A'`. ∎
> (The MDS bound alone gives only `h+1`. Note this *is* D3's packing bound, seen as a code.)

> ### R4 (disjointness route) [PROVEN]
> If distinct minimal solutions are pairwise **disjoint** they partition a subset of `μ_n`, so
> `m ≤ n/(\text{min weight})`. Combined with **min weight `= M`** this gives `m = n/M` and hence
> `N_j = C(n/M, j/M)` — **exactly the char-0 count**.
> **Both halves are needed.** `m ≤ n/(h+1)` alone is *not* enough at the prize: `n/(h+1) = 255`
> and `C(255,128) = 2^{251}`, against the budget `2^{127}`. It is the *weight `M`, not `h+1`*
> that supplies the factor two in block size, and `C(128,64) = 2^{124}` fits.

> ### R5 (the prize's minimum weight) [PROVEN, unconditional]
> D1 says a weight-`(h+1)` solution is a coset of `μ_{h+1}`, which exists iff `(h+1) | n`. At the
> prize `h+1 = 4113 = 3²·457` is **not** a power of two, so **there are no weight-`(h+1)` solutions
> at all**. The open window for the minimum binary weight is `h+2 … M−1 = 4114 … 8191`.

## 3. The measurement — three quantities snap together, and an exact threshold

Exhaustive over all `2^{16}` subsets, `n = 16`, nine primes × four `h` (`data` §1):

| `n` | `p` | `h` | `M` | `m` | `n/M` | `m₀` | min wt | `= M`? | disjoint? | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 17 | 1 | 2 | 232 | 8 | 63.00 | 2 | ✓ | ✗ | accidental |
| 16 | 193 | 1 | 2 | 40 | 8 | 12.00 | 2 | ✓ | ✗ | accidental |
| 16 | **257** | 1 | 2 | **8** | 8 | **1.00** | 2 | ✓ | **✓** | **RIGID** |
| 16 | 17 | 2 | 4 | 148 | 4 | 65.00 | 4 | ✓ | ✗ | accidental |
| 16 | **97** | 2 | 4 | **4** | 4 | **1.00** | 4 | ✓ | **✓** | **RIGID** |
| 16 | **17** | 3 | 4 | **4** | 4 | **1.00** | 4 | ✓ | **✓** | **RIGID** |

**Three findings.**

1. **`m₀ = 1 ⟺ m = n/M ⟺ pairwise disjoint ⟺ no accidentals.** All four snap together at the same
   prime, in every cell.** So R2 and R4 are not merely sufficient — they are *tight* at the
   transition, and `m₀` is the right single scalar to bound.
2. **`min wt = M` in every cell — 32/32, including the accidental ones.** Even where accidental
   minimal solutions exist, none of them is lighter than `M`. This is stronger than D1 (which only
   reaches weight `h+1`) and is exactly the "(i)" half of R4:
   > **CONJECTURE (registered).** The minimum weight of a nonzero binary codeword of `𝒟_h` is
   > exactly `M`, the least power of two exceeding `h` — not the MDS value `h+1`.
3. **The threshold is exactly where entropy overtakes structure.** Accidental solutions exist iff
   the annealed total `2^n/p^h` exceeds the char-0 total `2^{n/M}`:
   > **accidental ⟺ `h·log₂p < n·(1 − 1/M)`.**
   Verified **4/4** on the exhaustive cells: `h=1` predicts `p < 2^8 = 256` (observed: accidental at
   193, rigid at 257 ✓); `h=2` predicts `p < 2^6 = 64` (17 accidental, 97 rigid ✓); `h=3` predicts
   `p < 16` (17 rigid ✓); `h=5` predicts `p < 7` (all rigid ✓).

### 3.1 What the threshold law would say at the prize — and why I am not claiming it

Written in prize variables (`h·b = n·H₂(δ)` at the counting threshold, `M ≈ 2h`), the law reads
`H₂(δ) > 1 − 1/M`, which at `ρ = 1/2, n = 2^20` solves to **`δ ≲ 0.49451`** — *below*
`r_E = 0.49608` by about 1646 grid steps. **I am not claiming that as a bound.** It is a measured
law at `n = 16` with four data points, the prize is `n = 2^20`, and the law is about *rigidity*
(no accidentals at all) rather than about the prize's actual budget `N_j ≤ 2^{b−128}`, which
tolerates accidentals. It is registered as a **falsifiable prediction**, and the cheapest test is a
larger exhaustive `n` (24 is feasible; 32 is not, exhaustively).

**Fence on the `n = 32` rows.** Those enumerate only weights `≤ 6`, so their `m` column is not a
total and must not be compared with `n/M`. They do confirm `min wt = M` and D1 independently.

## 4. Where this leaves S-B″

```
S-B''  <==  m_0 = O(1)                                   [R2; m_0 = 1 exactly in char 0]
       <==  (min binary weight = M) + (minimal disjoint)  [R4; both measured true, 32/32]
```

- **Proved and unconditional:** Theorem B′ (sharper and simpler than Theorem B), R2, R3′, R4, R5.
  R5 kills the prize's weight-`(h+1)` layer outright.
- **Conditional and quantified:** if minimal solutions have weight `≤ 2h`, Theorem B′ moves the
  floor from `0.46296` to `0.46861` and the residual factor from `9.49` to `6.5`.
- **Measured, not proved:** min weight `= M`; `m₀ = 1` above threshold; the threshold law itself.
- **Still open:** any *pointwise* bound on `m₀`. Every combinatorial route I tried — Johnson and
  Frankl–Wilson packing on the constant-weight code of R3′, Sperner on the antichain of minimal
  solutions, linear independence in `𝒟_h` — gives bounds exponential in `h`, never `O(1)`. The
  content of `m₀ = O(1)` is arithmetic, not combinatorial, and that is consistent with the
  threshold law being a statement about `p`.

**Fences.** Exhaustive verification is `n = 16`, `h ≤ 5`, nine primes; `n = 32` is weight-capped at
6. Theorem B′ is unconditional and characteristic-free given `p > h`. The `0.46861` figure is
conditional on the unproven weight claim and is stated as such. The threshold law is a measured
regularity on four cells — a prediction, not a theorem.
