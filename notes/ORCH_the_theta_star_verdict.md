# Θ* does not discharge: the theta constant is the wall's dual-side twin

*Priority (2) of the closing plan, run to a verdict — and the verdict is negative in the
most informative way. `Θ_{L_p*}(s)` is not a harmless normalisation: **`Θ* ≤ 1 + 0.016`,
which Thm 185 needs, is exactly the statement that no `j < p` makes
`(j, jω, …, jω^{127}) mod± p` a 128-dimensional simultaneous Diophantine approximation with
every coordinate inside 2.6% of a multiple of `p`.** Expected count of such `j`: `2^{−164.9}`
— certainly none, **heuristically**. But "no `j` in an exponentially large range is
exceptionally good" is a max-over-one-modulus statement with mean far below proof: **the
same genre as the wall itself, transposed to the dual lattice.** Every unconditional
fallback was priced and every one is useless. So Θ\* stays as a fence, and this note names
precisely what it fences.*

Script `experiments/theta_star.py`, data `notes/data_theta_star.txt`.

---

## 1. What Θ* is, exactly

`#(L_p ∩ rB) ≤ e^{πr²/s²}·(s^m/\det L_p)·Θ_{L_p*}(s)`, `Θ_{L*}(s) = Σ_{y∈L*}e^{−πs²‖y‖²}`,
with `s = p^{1/m}` chosen so `s^m/\det = 1` exactly. Since
`L_p = {v : ⟨v,ω⟩ ≡ 0 (p)}` with `ω = (1,ω,…,ω^{m−1})`, the dual is
**`L_p* = ℤ^m + ℤ·(ω/p)`** — a single extra generator. Hence

`Θ* − 1 = [ℤ^m tail] + Σ_{j=1}^{p−1} e^{−πs²d_j²}`, `d_j = ‖(jω^i \bmod± p)‖₂ / p`.

- **The `ℤ^m` tail is free:** `2m·e^{−πs²} = 2.95×10^{−19}`.
- **The `p−1` cosets are the whole question**, and each `d_j` is the normalised length of the
  `j`-th multiple of the geometric progression, reduced mod `p`.

## 2. The requirement, and the heuristic margin

Thm 185's shell count needs `e^{π·27/s²}·Θ* < 256`, i.e. `252·Θ* < 256`, i.e.
**`Θ* < 1.016`**. That forces `d_j > 0.2929` for every `j`:

| needed | forces every `d_j >` | expected `#{j}` below it |
|---|---|---|
| `Θ*−1 < 0.016` | 0.2929 | `2^{−164.9}` |
| `Θ*−1 < 0.1` | 0.2185 | `2^{−219.0}` |

By the Gaussian heuristic `λ₁(L_p*) ≈ 0.7154` (covolume `1/p`), giving
`Θ* − 1 ≈ 2m·e^{−πs²λ₁²} = 4.9×10^{−9}` — **22 bits of margin** against the 0.016 needed.
So the hypothesis is *very* comfortably true if the lattice is generic.

## 3. Why it is not free — the exact statement being assumed

`d_j < 0.2929` means `‖(j, jω, …, jω^{127}) \bmod± p‖₂ < 0.2929p`: all 128 coordinates
within ≈ **2.59%** of a multiple of `p`. That is a simultaneous Diophantine approximation to
a geometric progression, and asserting none exists over `j < p ≈ 2^{252}` is:

> a **maximum** over one modulus, with the mean `2^{−164.9}` far below what proof can reach —
> structurally identical to the wall (`N ≤ 1023` against `E[N] = 2^{−49.3}`), only on the
> dual lattice.

**A short dual vector is not absurd, it is merely rare** — and if one existed it would say
`L_p` lies in widely spaced hyperplanes, which would ultimately *help* the count while
breaking this particular bound. So there is no contradiction to exploit, only a rarity to
assume.

## 4. Unconditional fallbacks, all priced, all dead

| route | value | verdict |
|---|---|---|
| sparsity floor `\|𝒩(v)\| ≤ ‖v‖^m`, `p \| 𝒩` ⟹ `λ₁(L_p) ≥ p^{1/m}` | `‖x‖² ≥ 16` | **UNCONDITIONAL** — and it is the whole of what we get free |
| packing `(1+2r/λ₁)^m` at `r = √m` | `2^{353.3}` | worse than trivial `3^m = 2^{202.9}` |
| packing at shell `‖x‖² ≤ 16` | `2^{205.5}` | need `< 2^8`: useless |
| packing at shell `‖x‖² ≤ 27` | `2^{239.2}` | useless |
| orbit argument alone (256 points, radius ≤ 5.196, pairwise ≥ 3.917) | angular sep. ≥ 44.3°, caps ≈ `2^{100}` | no contradiction |

**No unconditional route to the shell counts exists. Θ\* is load-bearing.**

## 5. The partition — what this does and does not touch

**Θ\*-FREE (untouched, and it is the session's headline):**
- **the GAS side / flagship refutation** — CS25 Thm 4.18 is pure counting, no lattice input;
- the **coset constructions** (all lower bounds; explicit families);
- the **rung-ladder identity** `ℓ+1 = (1−ρ)n/c` and every rung refutation (constructions);
- **`λ₁(L_p)² ≥ 16`**, the sparsity floor;
- the **quenched/annealed measurement** (empirical).

**Θ\*-CONDITIONAL (fenced from here on):**
- **Thm 185** (`λ₁² ≥ 28`), **Thm 186′** (harith closure), **Thm 187** (crystal-phase upper
  side, `δ* ≤ 127/256 − 1/n`), and the pre-existing **`ACC.THETA`** bound `2^{37.8}`.

So the phase diagram survives intact in its *binding* claim (which mechanism wins where),
because the gas side and all constructions are Θ\*-free; what becomes conditional is the
assertion that in the crystal phase nothing *worse* than the coset family exists.

## 6. Standing

**Proved [P]:** the dual is `ℤ^m + ℤ(ω/p)`; the `ℤ^m` tail is `2.95×10^{−19}`; the exact
requirement `Θ* < 1.016 ⟺ ∀j, d_j > 0.2929`; `λ₁(L_p) ≥ p^{1/m}` unconditionally; every
fallback's price.

**Computed [M]:** `λ₁(L_p*) ≈ 0.7154`, `Θ*−1 ≈ 4.9×10^{−9}`, 22 bits of heuristic margin;
expected violator count `2^{−164.9}`.

**Verdict:** **Θ\* is not discharge-able by computation.** It is a second instance of the
program's core difficulty (max-vs-mean at one modulus), on the dual lattice. It should be
carried as a *named hypothesis*, not a technical caveat — and the honest form of every
crystal-side theorem is "conditional on the dual lattice being Diophantine-generic".

**Consequence for the write-up (priority 3):** Thm 187 goes to referee grade as a
**conditional theorem with a named, quantified, falsifiable hypothesis** — which is a
publishable shape, and arguably a *better* one than a lattice bound with an unexamined
constant, which is what `ACC.THETA` has been carrying since it was banked.

**Not claimed:** that Θ\* is false (every estimate says it is true with 22 bits to spare);
that no other route to the shell counts exists (only that packing, orbits, and the sparsity
floor do not give one).
