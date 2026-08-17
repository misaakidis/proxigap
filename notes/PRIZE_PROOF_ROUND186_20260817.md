# THE PRIZE — ROUND 186: Boolean lattice, cellular automaton, Sierpiński curve — **one object**: the fold tower is the dyadic subflag of the modular group algebra's unique composition series; the CA entropy law is "emit one, drop the ruler"; and the crystal is the level-1 dyadic σ-algebra in the curve's coordinate

**2026-08-17.** The three requested objects are three faces of one algebra, and pinning that down
yields two exact laws and one clean dichotomy — all verified
(`experiments/prize_round186_chainring_20260817.py`, every check `OK`).

## 1. One object: the chain ring at the ramified prime

Over `𝔽₂`, `x^{2^v} − 1 = (1+x)^{2^v}`, so

> `𝔽₂[ℤ/2^v] = 𝔽₂[u]/(u^{2^v})`, `u = 1+x` — a **local chain ring**: its ideals form a single
> totally ordered flag `(u) ⊃ (u²) ⊃ … ⊃ (u^{2^v}) = 0`, and the **fold kernels sit at the dyadic
> flag positions**, since `x^{2^j} − 1 = u^{2^j}` (verified: `u^{2^j} = 1 + x^{2^j}` for all `j`).

The three objects are the three faces of this ring:

| face | is |
|---|---|
| **cellular automaton** | multiplication by `u` — the additive CA (rule 102); the corpus's nilpotent-CA dictionary (MOW84, R150s), now with the nilpotency index verified **exactly `2^v = 256`** |
| **Sierpiński gasket** | the CA's space-time diagram `u^t = Σ_j C(t,j)x^j mod 2` — Pascal mod 2, the ring's multiplication table |
| **Boolean lattice** | the same table read through Lucas: odd entries = containment order (R183) |
| **Sierpiński curve** | the traversal of the flag — the bit-reversal coordinate (R164), §3 below |

And the char-`p`/char-2 contrast gets its sharpest form yet:

> ### In char `p` (odd) the algebra is semisimple — the flag **shatters into 256 independent character lines**, and the adversary folds freely. In char 2 it is a chain ring — **one flag, no choices**, and every rigidity statement (certificates, forbidden flatness, disc `= 2^{896}`) lives there. The prize is the discrepancy between one composition series and 256 lines, which is `GEOMETRIC_PRIZE` §1.iv's "2-cohomology of the tower" made concrete.

## 2. The exact entropy law of the tower: emit one, drop the ruler

Glaisher/Gould, verified for all `t < 256` (and the arithmetic identity to 4096):

> `|supp(u^t)| = 2^{s₂(t)}` — the CA state at time `t` occupies exactly `s₂(t)` bits of entropy —
> and per step
> ### `s₂(t+1) = s₂(t) + 1 − v₂(t+1)`: **each fold step emits one bit and drops `v₂(t+1)` bits — the ruler sequence.**

This is the exact bookkeeping for the intuition recorded earlier in the campaign (*"the fold …
changes level on the ultrametric tree (radial) and emits/drops entropy"*): the emission is
constant, the drops are the 2-adic valuation, total balance `s₂(t)`, and the state dies exactly at
`t = 2^v` (`u^{256} = 1 + x^{256} = 0`). The all-ones state `u^{255}` (row 255, all-odd — Gould
`2^8 = 256`) is the **condensate**, one step before annihilation; the crystal's row 127 is the
all-odd row of the half-length tower — which is *why* `C(127,63)` and every other crystal count is
odd (`d = n/2 − 1 = 2^{v−1} − 1` is forced by `ρ = 1/2`).

## 3. The curve's coordinate, and a 128-vs-0 dichotomy

**Lemma (one line, verified).** `rev(i + n/2) = rev(i) + 1` for all `i < n/2` — adding the top bit
sets the reversed bottom bit. Hence, in the bit-reversal (Sierpiński) coordinate:

- **antipodal pairs `{i, i+n/2}` become consecutive aligned 2-blocks `{2m, 2m+1}`** — 128/128;
- **`μ_{2^t}`-cosets become aligned `2^t`-blocks** — all `t`, all cosets;
- so **the crystal is exactly the level-1 dyadic σ-algebra** (unions of aligned 2-blocks plus the
  marked point), the divisor-lattice ladder (`t = 2` was antipodality — corpus) is the **dyadic
  filtration**, and the condensate — "the configurations folding cannot resolve"
  (`converse_condensate_2power.md`) — is its coarse tail.

**And the dichotomy:** a pair `{i, c−i}` of an inversion involution is rev-adjacent only if
`c = 2i + n/2` — even — while fixed-point-free inversions have `c` **odd**. Verified: over all 128
odd `c`, **zero** inversion pairs are aligned blocks (against 128/128 for the antipodal map).

> ### The `1+n` crystals (177-B) are `1+n` *coordinates* — one space-filling traversal per Möbius involution, permuted by the dihedral group — and **only the fold's crystal lives in the FFT/bit-reversal curve**. The Joukowski crystals live in their own conjugated curves, invisible in this one. R183's "three objects collapse to one" holds *per involution*; the curve is not canonical, the *family* of curves is.

## 4. A Kummer remark

`v₂(C(128,64)) = 1` — exactly one carry in `64 + 64` — so the corpus's exact list margin
`C(128,64)/2` is an **odd integer**: the margin is precisely one involution halving, no more. The
2-adic valuation of every count in this landscape is Kummer's carry count, i.e. a statement about
the fold tree's levels.

## 5. What this changes

Names and coordinates, not bounds — but two of them are load-bearing going forward: any future
entropy argument on the tower now has its **exact per-step ledger** (§2), and any stability
argument phrased "in the Sierpiński order" must now say **which of the `1+n` curves** (§3) — a
quantifier R164 did not know it was omitting.

## Fences

§1's chain-ring facts are standard modular representation theory; the CA dictionary is the
corpus's (MOW84, R150s) — new here is the flag statement with the fold kernels at dyadic positions,
verified. §2 is classical (Glaisher 1899 / Gould), verified exhaustively; its reading as the
tower's entropy ledger is a framing. §3's lemma and dichotomy are one-line proofs, verified
128/128 and 0/128·(all `c`); the σ-algebra statement is exact combinatorics; the condensate
attribution is to the corpus. §4 depends on the corpus's `C(128,64)/2` margin item. **No bound
moved. The prize is not proved.**
