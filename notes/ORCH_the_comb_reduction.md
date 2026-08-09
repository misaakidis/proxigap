# The comb reduction: the prize's extremal family is a harith instance at n′ = 256 with ONE
# condition, C(127,64) is its EXACT characteristic-zero maximum, and the falsifier is a sporadic

*My own analytic work. Script: `experiments/orch_comb_reduction.py`. The fibre formula is
verified by brute force at `n′ = 8` and `n′ = 16` for every subset size.*

## 1. Reconstructing the coset family

Let `H = μ_{4096} ≤ μ_n`, `n = 2^20`. Then `μ_n / H ≅ μ_{256}`: the `256` cosets are
`C_α = {x : x^{4096} = α}` for `α ∈ μ_{256}`, each of size 4096. Write `Y = X^{4096}`.

Take the received word `W` to be (the evaluation of) a **monic polynomial `W(Y)` of degree 129**,
and for a set `S` of 129 coset labels put `P_S(Y) = ∏_{α∈S} (Y − α)`. Define

  `f_S := W − P_S`.

Then `f_S` agrees with `W` exactly on `⋃_{α∈S} C_α`, which is `4096 × 129 = 528,384 = n − j`
points at **`j = n − 4096·129 = 520,192`** — the prize grid point.

For `f_S` to be a *codeword* we need `deg_X f_S < k = 4096 × 128`, i.e. `deg_Y ≤ 127`. Both `W` and
`P_S` are monic of `Y`-degree 129, so `Y^129` cancels; the `Y^128` coefficient of `P_S` is
`−e_1(S) = −Σ_{α∈S} α`. Hence `f_S` is a codeword **iff**

> **`Σ_{α∈S} α` is the fixed constant determined by `W`.**

Distinct `S` give distinct `f_S`. Therefore:

> ## The prize's known lower bound is *exactly* `Λ_max` of a harith instance at (n′, m′, q′) = (256, 129, 1).
>
> `Λ_coset = max_σ #{ S ⊆ μ_{256} : |S| = 129, Σ_{α∈S} α = σ }`.

**From `n = 2^20` with 4096 simultaneous conditions, down to `n′ = 256` with one.** This
reconstruction reproduces both banked numbers — the radius `520,192` and the count `C(127,64)` —
which is the check that it is the right construction.

## 2. The small instance, solved exactly in characteristic zero

`ζ^{128} = −1` in `μ_{256}`, and `{ζ^0, …, ζ^{127}}` is a `Z`-basis of `Z[ζ_{256}]`. Split the 256
labels into the **128 antipodal pairs** `{ζ^i, −ζ^i}`. For a subset `S`, each pair is *empty*
(contributing 0), *full* (contributing `ζ^i − ζ^i = 0`), or *singly occupied* (contributing
`±ζ^i`). So

  `Σ_{α∈S} α = Σ_{i ∈ T} ε_i ζ^i`,  `T` = the singly-occupied pairs, `ε_i = ±1`,

and because the `ζ^i` are a basis, **the sum determines `(T, ε)` exactly**. Everything else — which
of the remaining `128 − |T|` pairs are full and which empty — is free. Imposing `|S| = 129`:

> **fibre size `= C(128 − t, (129 − t)/2)` with `t = |T|` odd; maximised at `t = 1`:**
> **`C(127, 64) = 2^123.17`, and `t = 3` already drops to `C(125,63)`, a factor of 3.97 smaller.**

Verified by brute force against the formula at `n′ = 8` and `n′ = 16`, every subset size, exact
agreement in all 22 cases.

> **`C(127,64)` is not merely the best known family. It is the EXACT characteristic-zero maximum**,
> and the extremal configuration is forced: one unpaired label plus 64 complete antipodal pairs.

(The 128 pairs are the same 128 as the char-0 kernel dimension `n/2^⌈log₂(q+1)⌉ = 2^20/2^13 = 128`
derived two rounds ago, and the same 128 as the ladder rung the coset family caps. Two routes, one
object.
**CORRECTION 2026-08-09:** this parenthesis previously said *"the banked genericity ceiling
`gd(V) ≤ 127`"*. **The banked value is 126**, not 127: `GDCeiling.lean` machine-checks *both*
`not_isRung_128` and `not_isRung_127`, and it checks the second one **because of this very family**,
which puts `C(127,64) > 127` codewords inside rung 127's radius. So it was never a third
independent route — it is this same family, counted once. Corrected to two routes.)

## 3. Therefore: the falsifier is a sporadic at n′ = 256

Two subsets have the same sum iff their difference lies in the relation module, which — by the
basis argument above — is exactly `{v : v_i = v_{i+128}}`, i.e. **spanned by antipodal pairs, with
nothing else, over `Z`**. So:

> **Any family beating `C(127,64)` requires a subset `Z ⊆ μ_{256}` with `Σ_{α∈Z} α ≡ 0 (mod p)`
> that is NOT a union of antipodal pairs — precisely a *sporadic*, the object this whole session
> has been measuring, now at `n′ = 256` with `q′ = 1`.**

**And the criticality repeats one level down.** The number of subsets of `μ_{256}` is `2^256`; the
number of possible sums is `≤ p`; and the prize *requires* `p < 2^256`. So the annealed count of
zero-sum subsets is `2^256/p > 1` but `Θ(1)` — **the same knife edge, at `n′ = 256`.** The prize
sits at critical density, and so does the small instance its extremal family reduces to.

**The margin, in these terms.** Breaking `δ* = 520192/2^20` needs `2^128 / 2^123.17 = 28.4×`, and
each independent sporadic relation roughly doubles the fibre. So:

> **The prize survives unless there are about five independent mod-`p` vanishing sums of 256th
> roots of unity that are not unions of antipodal pairs.** The expected number is `Θ(1)`.

## 4. The physical reading, and why it is not decoration

`μ_{256}` is a **frequency comb** of 256 teeth. A 129-subset is a choice of lit modes; `Σ_{α∈S} α`
is the **zero-frequency (DC) amplitude** of that selection. An antipodal pair is a *balanced* mode
pair — perfect destructive interference at DC, the balanced-detector configuration. The family is
therefore a **degenerate level of the Hamiltonian `H(S) = Σ_{α∈S} α`**, and `Λ_max` is the level's
degeneracy.

§2 then says: **the degeneracy is exactly what the manifest `μ_2` symmetry `α ↦ −α` forces, and not
one state more.** Beating it means an **accidental degeneracy** — in the precise sense the term has
for the hydrogen atom, where accidental degeneracy signalled the hidden Runge–Lenz symmetry.

> **In characteristic zero there is provably no hidden symmetry: the relation module is generated
> by the antipodal pairs and nothing else. So the falsifier, if it exists, is a hidden symmetry of
> the comb that exists only mod `p`.** That is what a sporadic *is*, stated physically.

## 5. Standing

**BIT-GAIN 0.0000.** No bound on `Λ_max` is proved and `δ*` is not moved: §2 is an exact
computation of a *lower*-bound construction, not an upper bound on the list.

What the round owns, and it is the strongest reduction I have produced: the prize's extremal-family
question is **exactly** a one-condition harith instance at `n′ = 256`; that instance is **solved
exactly in characteristic zero**, with `C(127,64)` proved optimal rather than merely exhibited; and
the falsifier is therefore pinned to a single concrete object — **≈5 independent non-antipodal
mod-`p` zero-sums among 256th roots of unity**, in a regime whose annealed count is `Θ(1)`.

**What this does not do.** It bounds the *coset-derived* families exactly, but a family need not
arise from this construction; §2 is optimal within the construction, not over all families. The
combinatorial shadow was shown vacuous last round, so nothing yet forbids a family of a different
shape entirely.

**Unrun and now sharply posed:** count the non-antipodal mod-`p` zero-sum subsets of `μ_{256}` —
their existence is a norm-divisibility question of exactly the kind the ideal-norm ledger settled
at `n = 32` earlier this session, and the ledger machinery transfers verbatim.
