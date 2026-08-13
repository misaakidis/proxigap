# FIVE IMPORTS ON THE LAST LINE
**2026-08-13.** Inspiration for the remaining cell of `PROOFCHAIN_elementary`:

```text
P | x^n−1,   gcd(P(x), P(−x)) = 1,   gap h,   deg P ≥ 4,   large excess.
```

Not a tour. Each field is asked for one identity or bound that lands on this polynomial. Several are translations of the same last line; two suggest a next elementary move.

---

## 0. The cell, in one formula

`1_A ∈ {0,1}^n ⊂ 𝔽_p^n` lies in the narrow-sense BCH/RS dual `𝒟_h = { v : v̂(1) = ⋯ = v̂(h) = 0 }`, `A` is not a union of antipodal pairs, and `A` is minimal among such supports. `P = z_A` is its locator.

---

## 1. Coding theory — Blahut, Games-Chan, BCH locator

**Blahut’s theorem** (same field, `n | p−1`): the linear complexity of a periodic sequence equals the Hamming weight of its DFT. Applied to `1_A` as an `𝔽_p`-sequence of period `n`,

```text
    LC_p(1_A)  =  #{ i : Â(i) ≠ 0 }  ≤  n − h.
```

The gap is a linear-complexity *upper* bound. Crystal has many more spectral zeros, so `LC_p(1_A) = n/M`. Residual: `h < LC_p(1_A) ≤ n−h` (the lower bound because `Â(0) = j ≠ 0` and not all remaining coefficients vanish — otherwise `A` is empty or full).

**Games-Chan** (period `2^b`, originally over `𝔽_2`): split `1_A = (L | R)`; if `L = R` then `LC_2 = LC_2(L)`, else `LC_2 = n/2 + LC_2(L+R)`. The first step is exactly `gcd(P(x), P(−x))`:

- `L = R`  ⇔  `A = A + n/2`  ⇔  `P(x) = H(x^2)`  ⇔  the recursive case of Proposition U′.
- `L ≠ R`  ⇔  `gcd(P(x), P(−x)) = 1` at this level  ⇔  `LC_2(1_A) ≥ n/2`.

> **Lemma GC.**  **[ELEM, Games-Chan restated]**
> A residual `P_U` has `LC_2(1_A) ≥ n/2`. Iterating: if unpaired at `ℓ` successive levels,
> `LC_2 ≥ n(1 − 2^{−ℓ})`. Full unpaired descent gives `LC_2 = n`.

Theorem A over `𝔽_2` *is* Games-Chan always taking the `L = R` branch until depth `log₂ M`. The remaining cell is: **a period-`n` binary sequence of Games-Chan complexity `≥ n/2` whose `𝔽_p`-DFT vanishes on `{1,…,h}`.** Mixed characteristic `(2, p)`: complexity large over `𝔽_2`, spectrum gapped over `𝔽_p`.

**BCH decoding / Berlekamp–Massey.** The locator `P` is the connection polynomial of the syndrome sequence `S_k = Â(k)`. The first `h` syndromes are zero, so BM does not update for `h` steps; the first nonzero `S_{h+1}` jumps the complexity to `h+1` (this is D1). Consistency of the remaining `n−h−1` syndromes with a degree-`s` LFSR of period `n` *is* `C^n = I`. No new equation; it names the recurrence of `PROOFCHAIN_elementary` §5 as the BM connection polynomial.

**Griesmer / RM tower** (already in `BRAINSTORM` §1). Conjecture MW — binary minimum distance of `𝒟_h` equals `M`, not `h+1` — is the lightest residual being empty. Griesmer on the `{0,1}`-subcode would prove MW and close D1’s neighbourhood. It does **not** bound large-excess minimals. Complementary to the last line, not a substitute.

**Ashikhmin–Barg** bound minimal-codeword counts from below. We need an upper bound `m₀ = O(n/M)`. The literature’s direction is wrong for us.

---

## 2. Information theory — Blahut again, polarisation, extractors

**Source polarisation (Arikan).** The occupancy process of `CHAIN` is the Arikan transform of a Bernoulli(`δ`) source on the binary tree of depth `b`. Synthetic bits polarise to entropy `0` (crystal / `L = R`) or `1` (noise / unpaired). The unpolarised fraction is `O(n^{−μ})` for a BMS; for exact-weight plus `Φ_h = 0` the channel is not BMS, but the *transform* is the same Games-Chan / fold kernel.

FB* (“no intermediate occupancy entropy on the residual kernel”) is the claim that **conditioning on `Φ_h = 0` does not populate the unpolarised set**. Polar coding does not prove that. What it does give is the shape: the two-case split is polarisation, and the strip is the unpolarised synthetic bits, of which there are `o(n)`. If a residual locator were supported on those `o(n)` bits, D3 (excess vs `h`) might finish.

**Killed as a finish at `n=16`, 2026-08-13.** Residual unpaired fraction is `Θ(1)` (median `≈1/4`, not `o(1)`), and min `s/n` *rises* with `p` until residual vanishes. Large `p` kills small-`s` first. Polarisation-then-D3 does not match the fibres. See `CENSUS_lc_residual_20260813.md`.

**Mrs. Gerber’s lemma.** Binary entropy of a folded pair: `H(X+Y) ≥` a convex function of `H(X), H(Y)`. Occupancy entropy of a fibre is a two-bit Mrs. Gerber step. The chain rule of `CHAIN` §8 is Mrs. Gerber iterated along the tree. Not a bound on the kernel; a name for the entropy calculus already used.

**Leftover hash / extractors.** `Φ_h` as a polynomial hash. Universality would give `H_2(Φ_* μ) = min(S, T)`. Vandermonde is not a universal hash over a multiplicative subgroup (the crystal is a collision family). Re-keying by dilation fails (`BRAINSTORM` §4). Lattice crypto says the same: leftover hash wants a random matrix; we have a structured one.

---

## 3. Lattice crypto — q-ary SIS, NTRU, Coppersmith

**The q-ary lattice.** Let `H` be the `h × n` Vandermonde on `μ_n`. Residual solutions are the `{0,1}`-vectors of weight `j` in

```text
    Λ^⊥(H)  =  { x ∈ ℤ^n : Hx ≡ 0 (mod p) }
```

that do not lie in the crystal sublattice (indicators constant on `μ_M`-cosets). This is SIS with a Vandermonde matrix, instance size `(n, h, p)`, target a 0-1 vector of weight `j`.

Gaussian heuristic: the number of such 0-1 vectors is `C(n,j)/p^h`. **The sandwich upper half is the statement that this SIS instance is Gaussian-heuristic off the crystal sublattice.** Crypto assumes random `H` is GH; the prize is to prove the Vandermonde instance is GH except for the known kernel `Λ_cryst`.

**NTRU shape.** `x^n − 1 = P Q` with `P = x^j + f`, `deg f ≤ j − h − 1`. That is a factorisation of `x^n − 1` in which one factor is a small-degree perturbation of a monomial — an NTRU equation in the *degree* (x-adic) metric, not the coefficient (p-adic) metric. Standard Coppersmith/Howgrave-Graham wants small *coefficients*. We have small *degree of the perturbation*. The x-adic analogue of Coppersmith is Padé approximation / Berlekamp–Massey, which is already the locator. Lattice reduction in the coefficient embedding of `f` does not apply: the coefficients of `f` are elementary symmetric functions of roots of unity, hence large.

**What lattice crypto actually contributes.** (i) The GH restatement, which makes honest that we are proving a structured SIS is not easier than random except for `Λ_cryst`. (ii) The warning that cyclotomic structure *does* create extra short vectors (NTRU, Stickelberger, cyclotomic units) — and those extra shorts, for us, *are* the crystal. The open question is whether power-of-two cyclotomic SIS has a *second* family of 0-1 shorts. (iii) Coppersmith will not finish the cell: the smallness is in the wrong valuation.

---

## 4. Number theory — lacunary cyclotomic factors, Chebotarev, primes

**The inverse Schinzel problem.** Filaseta–Conway–Jones–Schinzel: a *lacunary* `f ∈ ℤ[x]` (few terms) has a cyclotomic factor iff it has one of controlled order, testable in time depending on the number of terms. Our `P` is the inverse: a *factor* of `x^n−1` that is lacunary (a long gap, possibly many terms below the gap). Char 0: Theorem A / Lam–Leung. There is no off-the-shelf char-`p` inverse-Schinzel for a gap of length `h` rather than a bound on the number of terms. A gap of length `h` is `h` vanishing coefficients, which is *more* vanishing than “few terms” when `j − h` is still large. Inverse-Schinzel in the gap metric over `𝔽_p` *is* the last line.

**Chebotarev of the discriminant.** Identity 4: residual at `p` iff `p | 𝒩_k(A)` for all `k ≤ h`. The integers `𝒩_k(A)` generate an extension; the bad primes are a Chebotarev set in `Gal(ℚ(ζ_n, e_•(A))/ℚ)` or in the splitting of `Δ_{n,j,h}`. Density of bad `p` is then `1/|G|`. Theorem C already bounds *how many* fields are bad, which is the horizontal Chebotarev. The prize wants a *fixed* `p < 2^{256}`. Chebotarev does not give pointwise control at one prime. It explains why Theorem C worked and why the bound side cannot average over `p`.

**Dirichlet / Thorner–Zaman.** Primes `p ≡ 1 (mod n)` exist in the KKH range `p = Θ(n^β)`, `β > 12/5`. At the prize `p < 2^{256}`, `n = 2^{20}`, we are far above that range (`p` may be `≈ 2^{255}`). The construction that needs small `p` (KKH) is the attack side, already closed. No new prime-number input on the bound side.

**Stickelberger.** The cyclotomic class group is annihilated by Stickelberger elements; norms of Gauss sums factor explicitly. `Â(i)` is a Gauss-sum-like element in `ℤ[ζ_n]` (a sum of roots). The hope was that `𝒩(Â(i))` is a power of 2 (or of ramified primes) unless `A` is a coset — a sharpening of Theorem B that would kill every split `p`.

**Killed, residual side, 2026-08-13.** `experiments/lc_residual_20260813.py`, `notes/CENSUS_lc_residual_20260813.md`. At `n=16` a residual 7-set has `d₁(A) = 1649 = 17×97`. Vanishing at `p=17` leaves leftover `97`; vanishing at `p=97` leaves leftover `17`. The leftover is another split prime of the same `n`, not a power of 2. Combined with `targetE_stickelberger_route.md` (excess is a `𝔭`-adic unit on the annealed side): do not retry.

---

## 5. Primes, specifically `p` and `2`

The two primes in the problem are `2` (the ramified prime of `X_n → Spec ℤ`) and `p` (the split prime of the fibre). Games-Chan / polarisation / Theorems V, W live at `2`. Blahut / BCH / SIS live at `p`. The remaining cell is their interaction:

```text
    LC_2(1_A)  ≥  n/2     (residual at 2: unpaired)
    LC_p(1_A)  ≤  n − h   (residual at p: spectral gap)
```

For a random 0-1 sequence, `LC_2` is typically `n` (full) and `LC_p` is typically `n` (DFT rarely zero). Imposing `LC_p ≤ n−h` is `h` independent conditions over `𝔽_p`, cost `p^{−h}`. Imposing `LC_2 ≥ n/2` is the complement of a subspace of codimension `n/2` over `𝔽_2` (the even sequences `L = R`), which deletes a factor `2^{−n/2}` of sequences but we already restrict to weight `j` unpaired. The two constraints are in different characteristics, so they do not multiply as `2^{−n/2} p^{−h}`. That non-multiplicativity *is* the problem, and it is why a product formula over places was the right first-moment language: `2` and `p` are two places, and the second moment at a single `p` does not factor through `2`.

---

## 6. What to do with this — ranked

| import | lands on the last line as | moves the proof? |
|---|---|---|
| **Games-Chan = first fold** | `LC_2 ≥ n/2` for residual | already Proposition U′; names it |
| **Blahut** | `LC_p ≤ n−h` | identity; the cell is the pair of LC bounds |
| **BM / Padé** | locator recurrence | already §5 of the elementary chain |
| **Source polarisation** | unpolarised set is `o(n)` | **no** at `n=16`: `s/n=Θ(1)`, rises with `p` (`CENSUS`) |
| **q-ary SIS / GH** | sandwich = GH off `Λ_cryst` | restatement; honest crypto translation |
| **Coppersmith / NTRU** | small *coefficients* | **no** — smallness is x-adic |
| **Inverse Schinzel** | gap-metric cyclotomic factors over `𝔽_p` | names the last line; no theorem |
| **Chebotarev / Stickelberger** | splitting of `𝒩(Â)` | C used the horizontal half; leftover-2-smooth **killed** (`d₁=17×97`) |
| **Griesmer / MW** | min residual weight `= M` | closes light minimals, not large excess |
| **Tao uncertainty** | forbids the cell when `n` is prime | already recorded; fails at `n = 2^b` exactly on crystal |

Blahut + Games-Chan remains the right *name* of the last line. Source polarisation as a reason residual support is `o(n)` is **killed at `n=16`** (`CENSUS`): unpaired fraction is `Θ(1)`, median `≈1/4`, and rises with `p` until residual vanishes. Stickelberger leftover-2-smooth is **killed** (leftover is another split prime). What is not already spent is still the lacunary recurrence itself.

---

## 7. Continuation of the elementary chain

Append to `PROOFCHAIN_elementary` §6:

```text
  ──GC──►    residual ⇒ LC_2(1_A) ≥ n/2                    [ELEM]
  ──Blahut──►  gap ⇒ LC_p(1_A) ≤ n − h                      [ID]
  ──►        a 0-1 sequence of period 2^b with
             LC_2 ≥ n/2 and LC_p ≤ n−h                      [the cell]
```

A next lemma that would finish, stated so it can be false:

> **Lemma LC.**  **[OPEN as a count; emptiness FALSE]**
> Let `s ∈ {0,1}^n`, `n = 2^b`, `wt(s) = j`, `LC_2(s) ≥ n/2`, and `LC_p(s) ≤ n−h` with
> `h` on the strip and `p ≡ 1 (mod n)`. Then no such `s` exists, except
> `n^{O(1)}` sequences (or none).

**Census 2026-08-13.** Emptiness is false at `n=16`: `3600` residual sequences at `(p,h)=(17,1)`. The `n^{O(1)}` reading is untested (`3600` vs `16^3=4096`). Polarisation-then-D3 is false at this scale: residual unpaired fraction is `Θ(1)` and *increases* with `p`. Stickelberger leftover-2-smooth is false: `d₁ = 17×97` on a residual 7-set.

Do not start with Coppersmith, leftover hash, Griesmer-for-the-whole-count, polarisation-as-`o(n)`, or Stickelberger-as-2-smooth. They solve a different smallness, a different randomness, a different weight regime, or are empirically false.
