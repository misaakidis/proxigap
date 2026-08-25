# PRIZE ROUND 528 — TIV, precisely: the residue named, its two determinants, why our tools are provably blind to it, and the Ring-SIS/SWIFFT dictionary

**2026-08-25. Consolidation + one qualification of a banked claim.** The program's remaining
residue has had a name since R413 — **TIV**, the ternary ideal vector — but it has never been
written down in the current frame, nor translated for the lattice-cryptography audience that
already owns the object. Both are done here. The round also **qualifies B126**: the radix
certificate needs a prime with a special property that generic primes do not have.

---

## 1. What TIV is, in the current frame

Let `D = μ_N ⊂ F_p` be the base domain, `𝔭 = \ker(ℤ[ζ_N] → F_p)` the prime above `p`.

> ### A **TIV** is a nonzero vector `c ∈ \{−1,0,+1\}^{N/2}` with `Σ_i c_iζ^i ∈ 𝔭` — a ternary relation among domain points that holds mod `p` but not over `ℤ`.

R519's coordinatization makes its role exact. The base certificate map sends a configuration to
its ternary coordinate vector (one symbol per antipodal class), and over `ℤ[ζ_N]` that map is
**injective** — the kernel is antipodal symmetry, i.e. the antichain, and the ternary alphabet
has already quotiented it out. So:

> ### TIV = **does reduction mod `𝔭` lower the minimum distance below the antichain floor?** Over `ℤ` the answer is no, by the alphabet's construction. Mod `𝔭` it is the open question.

**Where it enters each half.** *Safety*: a cancellative solution of the first gap condition is
`Σ_{t∈T}t ≡ 0 (mod 𝔭)` with ternary reduced vector — literally a TIV (the general system is the
simultaneous version). *Attack*: a collision between two certificate values is a **difference**
of ternary vectors, entries in `\{−2,…,2\}` — the same object one notch up in height. Both
halves want scarcity; they differ only in the height.

## 2. The Ring-SIS / SWIFFT dictionary `[for cryptographers]`

The object is not new to lattice cryptography — it is **Ring-SIS in the SWIFFT ring**, with one
decisive difference of regime.

| | SWIFFT (LMPR'08) | TIV (this program) |
|---|---|---|
| ring | `ℤ[x]/(x^{64}+1)` | `ℤ[x]/(x^{N/2}+1)` — at the safety rung `N/2 = 64`: **the same ring** |
| modulus | `q = 257` | `p ≈ 2^{256}` (the field's prime) |
| ring elements | `m = 16` | **`m = 1`** — the single element `ω` fixing `ℤ[ζ_N] → F_p` |
| witness | binary `\{0,1\}` coefficients | **ternary** `\{−1,0,+1\}` (attack side: height 2) |
| input vs output | `2^{1024}` in, `≈2^{512}` out — **compressing** | `3^{64} = 2^{101.4}` in, `2^{256}` out — **expanding** |
| the question | *find* a short kernel vector (collisions exist; hardness is finding one) | whether a short kernel vector **exists at all** |

> ### The regime is inverted. SIS/SWIFFT is interesting **because** the map compresses: collisions must exist by pigeonhole, and security rests on their being hard to find. TIV-freeness asks that our map be **injective** — the regime where no short kernel vector exists at all. Same ring, same shape, opposite side of the counting bound.

Consequences a cryptographer should take from this:

- **Ring-SIS hardness is the wrong tool.** "Hard to find" implies nothing about existence. What
  we need is a **coNP-type** statement, or the counting/Minkowski regime where existence is
  excluded outright.
- **The relevant parameter is the covolume.** `𝔭` is a full-rank sublattice of index `p` in
  `ℤ^{L}`; a TIV is a short vector in an ideal lattice of covolume `p`. Expected count `3^L/p`,
  crossing 1 at **`L^* = \log_2p/\log_23 = 161.5`** for a 256-bit prime.
- **Root-Hermite / BKZ-style security metrics do not apply**, because we are not asking for
  hardness. The right comparison is a cube against a covolume.

## 3. The two determinants `[P]`

The proof runs on one determinant and is governed by another — that mismatch *is* the residue.

| | object | governs | status |
|---|---|---|---|
| **transfer** | `\mathrm{Res}(A_U,B_U) = ±∏(u_i+u_j)` | rank, rigidity, the fold's descent | **unit mod `𝔭`, unconditionally** |
| **lattice** | `N(𝔭) = p` (covolume) | whether a short ternary vector lies in `𝔭` | the residue |

Each factor is `u_i(1+ω^e)` with `e ≠ n/2` by pair-freeness, and `ω` has exact order `n` in
`F_p`, so no factor vanishes: the transfer determinant is a **unit** mod `𝔭` with or without a
TIV — it cannot distinguish the cases. Structurally it certifies **two-term** relations only
(the antichain's minimal ones); a TIV is a **long** relation, invisible to it.

## 4. Bellman is provably blind to it `[P]`

Inside the recursion every step is multiplication by a twist, hence by a unit mod `𝔭`. Enrich
the Bellman state with the `𝔭`-adic valuation and it is a **conserved** coordinate: it starts at
0 for any nonzero integral value and can never change. So no refinement of the dynamic program
can emit a value in `𝔭`.

> **Consequence**: `census_{mod\,p} = \mathrm{Bellman} − (\text{collisions}) + (\text{cancellative extras})`, both corrections TIV counts; **non-TIV ⟺ Bellman is exact**. Safety's use (an *upper* bound, `|⋃| ≤ Σ`) is TIV-robust; the attack's use (a *lower* bound) is not — which is why ★ sits on the attack side. The residue is a lattice statement, not a recursive one, and cannot be reached by more recursion.

## 5. The horizon reading, and the abundance flow

**On the horizon there are no TIVs at all** — the ternary alphabet *is* the antichain quotient,
so injectivity is what the alphabet means, not a theorem. And `p` is not a horizon object: the
horizon is instance-free and characteristic-free. TIV is the shadow the instantiation casts.

In the program's own idiom: the tower's carries are internal (2-adic, between digits, tracked by
the fold and taxed by slack); **a TIV is a carry *out of the top digit* — the wrap at `p`**, for
which the horizon has no digit. Non-TIV means the computation fits in the register.

**The flow.** With `E(L) = L\log_23 − \log_2p`, one fold acts by `E ↦ (E+P)/2 − P` — affine,
**eigenvalue ½**, fixed point `E = −\log_2p`:

| folds | rank | `\log_2(\#TIV)` |
|---|---|---|
| 0 | 524288 | +830 720.8 |
| 11 | 256 | +149.8 |
| **12** | **128** | **−53.1** — first TIV-free level |
| 13 | 64 | −154.6 |

The crossing is at `11.66` folds and **the attack's base sits at 12 — the first level at which
the ternary cube fits inside the prime.** Not a design choice: the threshold rank is
`\log_2p/\log_23` and the base rank is `A`, both set by the same budget.

## 6. Qualification of B126 (the radix certificate) `[correction]`

B126/R523 states the radix certificate as "one instant check per menu prime". That **overstates
its availability**. The certificate needs a *small integer of exactly the base 2-power order*
(`\mathrm{ord}_p(r) = N^*`), i.e. the unique subgroup of order `N^*` must contain a small
integer — probability `≈ φ(N^*)/p ≈ 2^{−249}` for a generic 256-bit prime. Checked, `r ≤ 64`:

| prime | small integers in `μ_{2^h}` |
|---|---|
| **Goldilocks** `2^{64}−2^{32}+1` | **`8` (order 64), `64` (order 32)** |
| BabyBear `2^{31}−2^{27}+1` | `21` (order `2^{24}`), `52` (order `2^{26}`) — orders far too large to serve as a base |
| KoalaBear, Mersenne31, Stark252, BN254, BLS12-381 | **none** |

So the elementary route is **prime-special, not generic**. And the reason Goldilocks has one is
instructive: production primes are chosen **sparse** for fast reduction, and sparsity *is* a
short relation among powers of 2. For Goldilocks `\mathrm{ord}(2) = 192`, `2^{96} ≡ −1`, and

> `2·8^{21} − 4·8^{10} + 1 ≡ 0 \pmod{2^{64}−2^{32}+1}` — an explicit **3-term relation of
> height 4** among its own smooth-domain points (`8` generates a 64-point domain). *(Verified;
> no ternary relation of support ≤ 4 exists, so it is not literally a TIV — one notch up.)*

**The optimization that makes a prime fast is the same structure that seeds short vectors in its
ideal.** For sparse primes the generic heuristic `3^L/p` understates the risk; Goldilocks is the
existence proof. (No consequence at deployed radii — see the scope note — but it is the wrong
kind of prime to push toward capacity with.)

## 7. What this changes

Nothing is proved or disproved here; the residue is *named, located, and translated*. Its
statuses: the two determinants `[P]`, Bellman's blindness `[P]`, the flow `[P — arithmetic]`,
the horizon reading `[identification]`, §6's qualification `[correction to B126]`, the
Ring-SIS/SWIFFT dictionary `[exposition]`. The open item is unchanged: whether reduction mod `𝔭`
adds relations beyond the antichain, at the base rank, for the named prime.

## Fences

§§1–5 restate proved facts and identifications; the abundance figures are the Gaussian/counting
heuristic, exact only as expectations. §2's table is exposition — the regime inversion is the
load-bearing claim and it is arithmetic. §6 is a **correction to a banked claim** (B126), with
the prime data computed. **The prize is not proved.**
