# THE PRIZE — ROUND 98: the per-irrep count executed — three theorems, one of them unconditional, and the angular route closed
**2026-08-16.** The brainstorm's top action was *"run R-M's per-irrep counting on the band problem
to learn **which** angular modes are unconstrained."* Executed. It produces three theorems and one
conclusion I did not expect: **the angular direction is not opened by this, it is closed.**

> **THEOREM 98.1 (weight-dependent certificate).** `Σ_σ |σ(β_d)|² = (n/2)·‖d‖₀` exactly, so AM–GM
> over the `φ(n)` embeddings gives `|N(β_d)| ≤ b^{n/4}`, `b = ‖d‖₀`. As `β_d ≠ 0` for `d ≠ 0` (the
> `ζ^i`, `i < φ(n)`, are a `ℤ`-basis) and `β_d ∈ 𝔭` forces `p ∣ N(β_d)`:
>
> > **`p > b^{n/4}` ⟹ `L_p` contains no ternary vector of weight `b`.**
>
> At the prize (`n=256`, `p > 2^{255}`): `b^{64} < 2^{255}` iff `b < 15.83`, so **no ternary vector
> of weight `≤ 15` exists — proved, with no computation.** R92 verified `b ≤ 6` by exhaustive
> enumeration; R85 §D's uniform certificate was the `b = 128` case (`p > 2^{448}`).
>
> **THEOREM 98.2 (multiplicity).** If `β_d` lies in `m` of the `φ(n)` primes above `p`, then
> `p^m ≤ b^{n/4}`, i.e. **`m ≤ (n/4)·log₂b / log₂p`**. At the prize this is `≤ 1.757 < 2` for every
> `b ≤ 128`:
>
> > **every nonzero ternary vector lies in at most ONE of the 128 primes above `p`** —
> > equivalently, **at most one member of each `G`-orbit of ternary vectors lies in `L_p`.**
>
> **Verified: max `m = 1` in all four cells tested**, including all **1,152** vectors at
> `(n,p) = (32, 41281)`.
>
> **THEOREM 98.3 (R87 made unconditional for `q ≥ 6`).** Two solutions in one class differ by
> `e ∈ {−2,…,2}^{h}` with `Σe_i² ≤ 4h`, so `|N(β_e)| ≤ (4h)^{n/4}` and `m ≤ 2` at level 0, `≤ 1` at
> level 1, `= 0` at level `≥ 2`. Running R87's recursion needs `⌈q/2⌉ ≥ 3` then `⌈⌊q/2⌋/2⌉ ≥ 2`:
>
> > **for `q ≥ 6`, at `n = 256`, `p > 2^{255}`, R87's max-class law
> > `M(n,s,q) = C(n/d₀, s/d₀)` holds UNCONDITIONALLY — no ternary criterion required.**
>
> **Verified: 0 colliding pairs** at every `(n,q)` tested.
>
> **AND THE CLOSURE.** DZ's rigidity needs `m = φ(n) = 128`. Theorem 98.2 says `m ≤ 1`. **The truth
> is not "far from rigidity"; it is at the opposite extreme, with a hard ceiling.** No partial
> angular coverage can help, because a single ternary vector can never satisfy two conjugate
> conditions at once. **The angular route is exhausted.**

---

## 1. The per-irrep decomposition, computed

`G = (ℤ/n)^×` acts on the moment index `r` by `r ↦ cr`. Its orbits are the sets `{r : v₂(r) = a}`
— **the orbits are exactly the radial shells**, and each is a full angular sphere of size
`φ(n/2^a) = n/2^{a+1}`. The band conditions `r = 1..q` meet shell `a` in `⌈q/2^{a+1}⌉` points, so:

| shell `a` | modes `n/2^{a+1}` | constrained `⌈q/2^{a+1}⌉` | **free** |
|---|---|---|---|
| 0 | 128 | `⌈q/2⌉` | `128 − ⌈q/2⌉` |
| 1 | 64 | `⌈q/4⌉` | `64 − ⌈q/4⌉` |
| `a` with `2^a > q` | `n/2^{a+1}` | **0** | all |

> **The coverage fraction is `≈ q/n` in *every* shell, and shells above `log₂q` are untouched
> entirely.** At the prize's `q = 1`: one mode of 128 in shell 0, and all of shells 1–7 free.
> That is the Fowler–Guest bookkeeping, and it answers the brainstorm's question — but see §3.

## 2. The two norm theorems

**98.1.** The embeddings send `ζ ↦ ω^c`, `c` odd. `Σ_{c odd} |Σ_i d_i ω^{ci}|² = Σ_{i,j} d_id_j
Σ_{c odd}ω^{c(i−j)} = (n/2)Σ_i d_i²` since `Σ_{c odd}ω^{cm} = (n − n/2)[m=0]` for `|m| < n/2`.
AM–GM on the `n/2` values `|σ(β_d)|²` gives `|N(β_d)|² ≤ (Σ|σ|²/(n/2))^{n/2} = b^{n/2}`. ∎
**Verified**: `max |N|/b^{φ/2} = 1.0000` at `n = 8, 16` (tight) and `0.7503` at `n = 32`, over 4000
random `d` each.

**98.2.** `m` distinct primes of norm `p` dividing `(β_d)` give `p^m ≤ |N(β_d)| ≤ b^{n/4}`. ∎

| `(n,p)` | ternary `d ∈ L_p` | **max `m`** | bound `⌊(n/4)log₂b/log₂p⌋` |
|---|---|---|---|
| (16, 193) | 32 | **1** | 1 |
| (16, 353) | 32 | **1** | 1 |
| (16, 577) | 16 | **1** | 1 |
| (32, 41281) | **1,152** | **1** | 1 |

## 3. Why this closes the angular route rather than opening it

R96 framed the gap as *"width `q` places `β_d` in `⌈q/2⌉` of the `φ(n)` primes; DZ bites at
`q ≥ n−1`"*, and §1 above refines it shell by shell. **Theorem 98.2 makes the framing moot.**

> A nonzero ternary vector lies in **at most one** prime. So `⌈q/2⌉ ≥ 2` — i.e. `q ≥ 3` — is
> already **impossible** for a ternary vector. The interpolation from `m = 1` to `m = 128` that R96
> invited does not exist: `m` is capped at 1 and the question is binary.

This is why Theorem 98.3 comes out where it does. The band's odd conditions cannot be satisfied by
a nonzero ternary vector once there are two of them, and by a nonzero **difference** once there are
three; that is the entire content, and it gives `q ≥ 6` unconditionally.

> **The brainstorm's top-ranked action, executed, is a closure.** The per-irrep count does not
> reveal usable free modes; it reveals that the object cannot occupy two modes at all.

## 4. What is and is not covered

| `q` | status at `n=256`, `p>2^{255}` |
|---|---|
| **`≥ 6`** | **R87's law unconditional** (Thm 98.3) |
| 1–5 | conditional on the ternary criterion, as before |
| — | and weight `≤ 15` is unconditionally empty at every `q` (Thm 98.1) |

**The binding rung is `q = 1`** (R83 §4, R94), with its 2.85-bit deficit. **Theorem 98.3 does not
reach it.** The conditionality now bites precisely on `q ∈ {1,…,5}`, and the deficit lives at the
bottom of that range.

## 5. Fences

98.1 and 98.2 are elementary and unconditional; the cross-term identity is exact and was verified
numerically (ratio `1.0000`, i.e. tight, at `n = 8, 16`). 98.3's level-by-level bookkeeping uses
`Σe_i² ≤ 4h` for differences of ternary vectors, which is the worst case and could be sharpened;
the `q ≥ 6` threshold is therefore an upper estimate of what is needed, not the exact boundary. The
verification of 98.3 is at `n ≤ 16` and found **zero** colliding pairs even at `q = 1`, where the
theorem permits them — so the measurement is stronger than the theorem there, as expected for a
non-exceptional `p`. §1's shell table is exact combinatorics. §3's "closure" claim is about the
angular/Galois route specifically; it says nothing about the lattice route (R97) or the safety
side. **The binding `q = 1` rung remains conditional. The prize is not proved.**
