# THE PRIZE — ROUND 179: the fact — **FRI's own design plants an open lattice problem inside its soundness proof**, and the LO route is that problem in a second language

**2026-08-17.** The interesting fact about LO, the prize, FRI, and open lattice problems, stated
and checked.

## 1. The chain, end to end

1. **FRI needs a 2-power multiplicative domain.** The fold `x ↦ x²` must be 2-to-1 at every level,
   so `|L| = 2^k` and `L = μ_{2^k}` (prize paper Def. 2.12). This is an *efficiency* requirement —
   it is what buys the logarithmic prover.
2. **That makes the relation lattice an ideal.** `𝔭 = {d ∈ ℤ^h : Σ dᵢαⁱ ≡ 0 (p)}` is a prime ideal
   of `ℤ[ζ_{2^k}]` in the coefficient embedding — **one fixed, maximally structured lattice**, not
   a random one.
3. **Safety is a Gaussian mass bound on it.** Theorem A writes `N(λ)` as a weighted lattice-coset
   sum; Banaszczyk's coset domination (`ρ(L+t) ≤ ρ(L)`) gives
   `max_λ N ≤ crystal · ρ_σ(𝔭)`, and the whole residual is **`ρ_σ(𝔭∖0) ≤ 6.2147`**.
4. **That is a reverse-Minkowski statement**, and it needs the **stable-lattice (RSD/Dadush)
   conjecture at rank 128** — proved only **through rank 32** (unimodular; Kominers 2026).
   Quantitatively the needed smoothing ratio is `η* ≲ 1.85`; RSD's theorem yields
   `10(log n + 2) = 68.52`; the truth for `ℤ^128` is `1.243`.

> ### So the one ingredient of a STARK that carries no computational assumption — the proximity gap — is, at capacity, conditional on an open problem in the geometry of numbers. And it is FRI's own design choice that put it there.

## 2. The measurement: the 2-power domain plants *structure*, not danger

Relations `d ∈ {−2..2}^{16}`, `p = 1000033`, `μ_n` versus random 16-element domains:

| domain | total relations | min `‖d‖²` | every shell divisible by `2h = 32`? |
|---|---|---|---|
| **`μ_n` (FRI's)** | 152,832 | **9** | **yes** |
| random #1 | 152,508 | 6 | no (shells 4, 6, 8, 18, …) |
| random #2 | 152,416 | 7 | no |
| random #3 | 152,682 | 7 | no |

Three things at once:

- **The counts are identical** (`152.4k–152.8k`). The ideal lattice is not denser.
- **Its minimum is *larger*** (9 vs 6/7/7). The ideal lattice is, if anything, *better* — matching
  the campaign's earlier measurement that it is at least as sparse in short vectors as random.
- **Only `μ_n`'s shells are `2h`-divisible** — the free negacyclic Galois action (R173-A step 6).

> **The structure does not make the lattice dangerous. It makes it *rigid* — a single fixed
> instance instead of a random draw.** And every tool that would settle the question works by
> averaging: reverse Minkowski is easy for random lattices and open in the worst case; Halász/LO
> is easy for generic dispersed increments and needs the sharp inverse theorem for one fixed
> geometric progression. **The prize sits precisely at the "one fixed instance" point of two
> different averaging theories.** (The corpus recorded the combinatorial shadow of this long ago:
> *"structured domains are known to be dangerous and random domains are known to be good, with
> nothing in between for adversarial subsets of `μ_n`"*, `lit_sweep3_mixed_coset_subset.md`.)

## 3. The two languages are one statement

| | lattice language | Littlewood–Offord language |
|---|---|---|
| hypothesis | `𝔭` has no unusually short vectors (the certificate) | the increments `{αⁱ}` are dispersed (exponential separation) |
| conclusion | `ρ_σ(𝔭∖0)` is small (theta/mass bound) | the fiber landscape is flat (anti-concentration) |
| the theorem | **reverse Minkowski / RSD** — *effective but off by `Θ(log n)` vs `Θ(√log n)`* | **Hochman's inverse entropy theorem** — *proved but **ineffective*** |
| the bridge | Banaszczyk (proved) | Banaszczyk (the same theorem) |

Both say **separation ⟹ mass bound**; both are blocked in the same place, in complementary ways —
one has a constant that is too weak, the other has no constant at all. Banaszczyk's coset
domination is simultaneously the sharp lattice tool and the sharp LO tool, which is *why* the two
languages coincide here rather than merely rhyming.

## 4. The sting, and the counter-sting

**The sting.** A prime-order (non-group) domain would give a *random* relation lattice, where
reverse Minkowski is routine and this whole question would be a lemma. FRI cannot use one — the
fold requires the 2-power subgroup chain. **FRI buys its logarithmic prover cost by planting a
cyclotomic ideal lattice inside its own soundness proof**, in the same ring `ℤ[ζ_{2^k}]` whose
geometry Ring-LWE and NTRU rest on. R170's measured `Res/p = 1` — `𝔭` principal with a short
generator — is precisely the Cramer–Ducas–Peikert–Regev *weak* configuration there, and (R170 §4)
the worst case for the certificate here. **Both prefer non-principality, for the same reason.**

**The counter-sting.** The structure is a *gift* as often as an obstacle: Theorem 132-A proves the
cyclotomic ideal lattice is **semistable** (Bost/Coulangeon), which is exactly the hypothesis RSD
needs — a random lattice would not come with that for free. And §2 shows the truth is fine: the
ideal lattice's minimum is *larger* than random. **The security is almost certainly real; what is
blocked is the proof.** The prize is not evidence that FRI at capacity is unsound — it is evidence
that our lattice theory is not yet effective enough to certify one fixed structured instance.

## 5. Net

The prize's conditional half now has a one-line external statement:

> **Prove the stable-lattice conjecture at rank 128** (it is known through rank 32), or equivalently
> **effectivise Hochman's inverse theorem** for one fixed geometric-progression increment system.
> Either closes the given-field residual `ρ_σ(𝔭∖0) ≤ 6.2147`.

That is a considerably more useful thing to say to an outside reader than "the prize is open".

## Fences

§1's chain is the campaign's proved reduction (Theorem A + Banaszczyk, R111/R146; 132-A;
`THE_REDUCTION.md` step 7a) plus externally-sourced status for RSD (rank 32, Kominers
arXiv:2606.01347) — the numbers `1.85 / 68.52 / 1.243` are R132/R134's. §2 is one prime at
`h = 16`, three random domains; the count/minimum comparison is measured, the "rigidity" reading
is interpretation. §3's equivalence is a structural correspondence, not a formal reduction in
either direction — neither theorem is derived from the other here. §4's CDPR link is the same
observation recorded in R170/R176, not a new attack. **No bound moved. The prize is not proved.**
