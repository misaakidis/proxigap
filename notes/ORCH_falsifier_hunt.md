# The falsifier hunt: the margin at the prize grid point is 4.83 bits, not 121 —
# I overstated my own prediction's grounds, and the hunt is much more live than I said

*My own work. The correction in §1 is the round's result and it lowers my confidence.*

## 1. THE CORRECTION — my ground (2) was wrong by 116 bits

Two rounds ago I registered `δ* = 520192/2^20` and gave as ground (2):

> "**It is not a marginal call.** If the list at `j = 520192` is `≈ 127`, the prize's `ε*` is
> generous by `2^121`."

**That conflated two different quantities.** `|Λ| ≤ 127` is the *rung's guarantee* — what
higher-order MDS(128) would deliver if it held. It does not hold: the corpus refutes it precisely
because the coset family at that radius has **`C(127,64)` codewords, not 127**. And

> **`C(127,64) = 2^123.17`, against the prize ceiling `ε*|F| = 2^128`.**
> **The margin at the prize grid point is 4.83 bits — a factor of 28.4.**

So the best *known* family at the prize radius already sits within a factor of 28 of the ceiling.
My prediction stands as a prediction, but **ground (2) is withdrawn: the call is marginal, and I
should have caught this when I wrote it.** Confidence drops accordingly — see §5.

This reframes the hunt entirely. **A falsifier does not need to be a fundamentally new structure.
It needs to be about 28× bigger than a family that is already written down.**

## 2. Where the falsifier cannot be ruled out from: combinatorics

A list of `M` codewords within `j` of a common `w` gives agreement sets `A_i ⊆ μ_n` with
`|A_i| ≥ a = n − j = 528,384` and `|A_i ∩ A_j| ≤ b = k − 1 = 524,287` (two distinct polynomials of
degree `< k` agree at most `k−1` times). The standard double count bounds `M` only when
`a² > n·b`. Here

  `a²/n = 266,256` against `b = 524,287` — **short by a factor of 1.97.**

> **The purely combinatorial shadow of the prize is vacuous.** The design-theoretic constraint is
> slack by 2×, so no packing/Fisher/Johnson-type argument can bound `M`, and equally none can
> forbid a falsifier. Whether a non-coset family exists is a question about *which sets are root
> sets of differences of degree-`<k` polynomials* — pure algebra, not design theory.

This is consistent with the Johnson-scheme row being banked closed, and it says why.

## 3. Where the known constructions come from, and what that leaves

There are exactly two classical sources of a low-degree polynomial with a large, *structured* root
set:

- `X^m − α`, whose root set is a **multiplicative coset**;
- linearized polynomials `Σ c_i X^{p^i}`, whose root set is an **additive subspace**.

**The second is unavailable to us.** `F_p` is a prime field, so Frobenius is the identity and
linearized polynomials degenerate. That is a real structural reason the coset families are the
only obstructions found: over a prime field with domain `μ_n`, one of the two known sources simply
does not exist. It is a reason to *expect* coset-only, not a proof of it.

A single common divisor cannot work either: if all `f_i − f_j` shared a factor `g` with many roots,
the family would lie in a coset of `g·(deg < k − deg g)` and need `deg g ≥ n − j = 528,384 > k`.
Impossible. **So the divisors must vary across pairs — which is exactly the syzygy structure the
coset families have, and the only known way to arrange it.**

## 4. The second literature scan: empty, and I can kill its one survivor

The scan's headline was that nothing found beats what is already excluded. Its one surviving lead
was **Shearer's entropy inequality**, `|A| ≤ ∏_{F∈𝓕} |A_F|^{1/t}` — a genuine max-type bound on one
fixed set, with no hidden multiplicative constant. **It is vacuous here, and the reason is the
knife edge itself.**

For `A = σ^{-1}(z) ∩ box` and any coordinate subset `F`, the number of elements of `A` sharing a
given restriction to `F` is the number of completions on `F^c` meeting `q` constraints, i.e.
`≈ 2^{n−|F|}/p^q = 2^{−|F|} < 1` at the knife edge. So **the projection is essentially injective on
`A`**, giving `|A_F| ≈ |A|` and hence `|A| ≤ |A|^{|𝓕|/t}` with `|𝓕|/t ≥ 1` — no information.

> **Shearer gains when a set factorises across coordinate blocks. Ours does not factorise at all:
> every constraint has full support and the density is critical, so no projection loses anything.**
> That is the per-coordinate budget again, wearing an entropy costume.

The scan's other flagged item, **MacMahon's master theorem**, is coefficient extraction from a
product of linear forms — which for us *is* Fourier inversion over `F_p^q`, i.e. the character-sum
formula, i.e. the circle method. Already excluded; the scan said as much itself under C4.

## 5. Standing, and the revised confidence

**BIT-GAIN 0.0000.** No family found, no bound proved.

What the round owns: a **correction to my own registered prediction** (the margin is 4.83 bits, not
121 — ground (2) withdrawn); a derivation that the **combinatorial shadow is vacuous**, so the
falsifier can only be settled algebraically; a structural reason the coset families are the only
known obstructions (prime field ⟹ no subspace polynomials); and a **kill with reason** for the one
lead the second scan produced.

**Revised position on the prediction.** I still expect `δ* = 520192/2^20`, on grounds (1), (3) and
(4) — the upper bound is proven, every known obstruction is a coset family, and the phase diagram
shows only the char-0 coset sector surviving above criticality. But I no longer describe it as
comfortable. **A 28× improvement on a known construction would break it**, and I have no argument
that 28× is out of reach. Downgrade from "well above even odds" to **"more likely than not, and I
would not be surprised to be wrong."**

**Unrun:** the small-cell exhaustive search classifying extremal families as coset-derived or not
(`experiments/orch_noncoset_family_search.py`) was still running when this was written; its result
belongs in a follow-up and is not claimed here.
