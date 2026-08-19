# THE_TORSION
### What the torsion is: one finite group scheme, three fibers, the adversary's entire economy
**2026-08-19, round 342.** Companion to `GEOMETRIC_PRIZE.md`, `GRAPH_PRIZE.md`, `INSIGHTS.md`.
Written to answer one question — *what is the torsion?* — which by round 341 had become the
answer to nearly every other question in the campaign. Everything below is cited to its round;
nothing here is new work. Conventions as always: `𝒞 = RS[𝔽_p, μ_{256}, 128]`, `p ≡ 1 (mod 256)`,
`ζ = ζ_{256}`, rung `a = (n-δn)-k`.

---

## 1. The literal object: three fibers of one group scheme

The torsion is the finite-order part of the multiplicative group — seen in three places:

| fiber | the torsion there | what it is in the program |
|---|---|---|
| `𝔽_p^×` | `μ_{256} = \{x : x^{256} = 1\}`, with its filtration `μ_2 ⊂ μ_4 ⊂ \cdots ⊂ μ_{256}` | **the evaluation domain itself**, and the dyadic tree of cells. FRI's "smooth domain" is a coset of a 2-power torsion subgroup; the instance *is* the subgroup |
| `ℤ[ζ_{256}]` | the torsion units `±ζ^i` (the group `μ_{512}`) | the signed cyclic shifts acting freely on the relation lattice `𝔭` — the symmetry of every shell |
| `𝔾_m(ℂ)`, char 0 | the roots of unity as algebraic numbers; their cosets | Laurent's **torsion cosets** — the entire structured side of the char-0 classification |

These are not analogues. `μ_n` is **finite étale over `ℤ[1/2]`** — literally one group scheme,
restricted to three places **[cited: INSIGHTS #19]**. That is why "torsion" appears on both
sides of every reduction the campaign has ever made: it is the only structure that travels
between characteristic `0`, characteristic `2`, and characteristic `p` without loss — the
lifts always worked (certificate, norm, fold), and only the counts, which are not torsion,
ever failed to transfer.

## 2. Why torsion is the adversary's only currency

A pinned condition valued in `𝔽_p` costs `p ≈ 2^{255}` of fiber. A condition valued in torsion
costs `n = 2^8`. A condition valued in the 2-torsion — parity, the pairing `x ↔ -x` — costs
nothing. Two theorems police this economy:

> **278-C (one cheap coordinate).** Exactly one symmetric-function coordinate is
> torsion-valued: the product `e_{|T|}(T) = \prod T ∈ μ_n` — the unique symmetric character of
> `\mathrm{Sym}^m 𝔾_m`. Hence exactly one free address coordinate, hence exactly one free rung,
> hence the placement of both answers. **[cited: 278-C, R125]**
>
> **Amoroso–Dvornicich (torsion is isolated).** In `ℚ(ζ_{256})`, any algebraic number of height
> below `\frac{\log 5}{12}` *is* a root of unity. Nothing lives between torsion and the height
> gap — which is why kissing configurations are exactly torsion orbits (114-A's `≤ 512` = two
> orbits), why the first shells of `\tilde𝔭` and `ℤ^h` cancel (`N_1 = 2h`, one free orbit
> each, R287), and why the kissing ladder of weights dies precisely when the unit-height
> margin crosses the gap (`w = 18` holds at `0.128 < 0.134`; `w = 20` fails — 338-D).
> **[cited: R114, R287, R338]**

"Free = torsion" is also "free = Clifford = enumerable" **[cited: INSIGHTS #6]**: turn is a
torsion rotation, fold is the 2-torsion quotient, together they generate a Clifford group —
and Gottesman–Knill is the explanation of the campaign's oldest empirical law, that every
attack ever found is writable in closed form. The safety half of the prize is literally the
statement *the adversary has no magic beyond torsion*.

## 3. The appearances — one object, every row

| appearance | the torsion's role | round |
|---|---|---|
| the domain | 256 torsion points on the rational normal curve (the arc) | R147 |
| the free moves | turn = `μ_n`-rotation; fold = quotient by `⟨-1⟩`; the `1+n` crystals = the dihedral involutions' branch divisors | R174, R177, R280 |
| the attack fiber | R125's family = one fiber of the *single* torsion-valued coordinate — the sole survivor at the Elias edge, `247` bits above the sub-unit mean | R125, R341 |
| the crystal | classified by 281-A: for `n = 2^v`, nonnegative vanishing sums of roots of unity are antipodally symmetric — structure under the **2-torsion**; Sperner's middle layer lives on the `⟨-1⟩`-cosets | R281 |
| the kissing shells | every shell multiplicity divisible by the torsion order; first shell = one free orbit, cancelling `ℤ^h` | R287, R114 |
| the regularity cells | cells = cosets of the torsion filtration; **the partition is one torsion orbit of cells, which is why it has zero error term** | GRAPH_PRIZE §2.2 |
| the containers | Laurent: all char-0 structure lies in finitely many torsion cosets | R145 |
| the address rows | the Galois group `(ℤ/256)^×` permuting the torsion = the odd (split) rows; the torsion filtration = the even (ramified/tree) rows: the rows *are* `\mathrm{Spec}` over `\{2, p\}` | R337 |
| the involution of the seam | `α^2 = γ`: the glue's `ι` is the residual 2-torsion of the orbit space — fixed-point-free, the last fold | R338 |
| the dynamics | the domain = backward orbit of the fixed point of `z ↦ z^2`: torsion as the periodic points of the fold; Julia set the circle, nothing lost | R170 |
| the design identity | `ε^*|𝔽| = 2^{127} = 2^{\#\text{free antipodal pairs}}` — the allowance is set in **2-torsion units** | R318 |

## 4. What the torsion is not — and that is the open problem

The accidents. A char-`p` accident is a **divisibility event** — `𝔭 \mid (\text{sparse
integer})` — not a torsion phenomenon. 281-C is the exact frontier post: a symmetric value
lands in `μ_n` either for the torsion reason (the crystal; char 0; classified) or for the
divisibility reason (the seam; the named prime; open) — *and for no other reason*.

> ### The two open safety bounds have one common sentence: **T3/T4 assert that the torsion
> list of maximizers is complete, and the seam asserts that the named prime mints no
> counterfeit torsion.** Everything proved in 340-plus rounds — the census, the collapse onto
> rung 1, the Merkle collapse, the involution form, the conversion theorem — is bookkeeping
> around that sentence. The torsion is the adversary's entire legitimate economy, priced and
> classified; the prize asks whether, at one deployed prime, anything else is in circulation.

## Fences

Every row of §3 cites the round where it is proved, measured, or classified; this document adds
no claims and inherits every cited round's fences (in particular: 281-A is char-0; Laurent is
non-effective; 114-A's domain is `\log_2 p ≥ 254.55`; the Clifford/Gottesman–Knill row is a
structural reading, not a bound). The étale statement is standard algebraic geometry, cited
from INSIGHTS #19's use. "Counterfeit torsion" is a name for `𝔭`-divisibility of sparse
cyclotomic integers (281-C), nothing more.

**The prize is not proved.** The torsion is what the prize is made of: the domain is its
points, the attacks are its orbits, the allowance is denominated in its pairs — and the one
question left is whether it has the market to itself.
