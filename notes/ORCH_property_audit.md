# Property audit against the 138.3-bit budget: everything named is already used,
# the one budget-fitting shape is already refuted, and the R(1) quantization is now derived

*My own audit. I checked the corpus before proposing anything, and every candidate I would have
raised was already there — several of them heavily.*

## 1. Coverage: the named families are all in the corpus

Files mentioning each term (excluding `.lake`):

| family | term | files |
|---|---|---|
| cyclotomic | Gauss sums | **122** |
| cyclotomic | Stickelberger | 42 |
| coding | Guruswami | 63 |
| coding | MacWilliams | 56 |
| coding | covering radius | 24 |
| coding | deep holes | 21 |
| coding | Brakensiek / Gopi / Makam | 15 |
| coding | higher-order MDS | 14 |
| coding | GM-MDS | 7 |
| analytic | Burgess / Pólya | 10 / 3 |
| coding | Krawtchouk | 5 |

**Nothing on my candidate list was missing.** That is the honest headline, and it is why the check
came before the claim.

## 2. Why the budget says none of them could have helped

`ORCH_the_bit_budget.md`: the whole proof gets **138.3 bits**, i.e. `1.3 × 10⁻⁴` bits per
coordinate. So the audit question is not "was this property used" but **"is it a per-coordinate
property or a global one"** — and every family above is per-coordinate:

- **cyclotomic norms, places, Gauss sums, Weil/Burgess** price *one syndrome coordinate at a time*.
  Even perfect square-root cancellation per coordinate is a per-coordinate statement.
- **MacWilliams** is an exact identity (0 bits!) but it computes the weight *distribution* — a sum
  over targets. It lands on §5's defect by construction.
- **Delsarte/Krawtchouk, covering radius, deep holes** bound the *furthest* point, not the
  *most-crowded* fibre. Wrong max.
- **Stickelberger** annihilates a class group; our object is not a class group.

> **A property is admissible only if it is exact (0 bits) or global with `poly(n)` loss. Every
> family above is neither.** That is one reason, not eleven.

## 3. The one shape that fits the budget — and it is already refuted

Exactly one banked route has the admissible shape: **higher-order MDS**. It is an exact
combinatorial condition on the evaluation points (0 bits) that implies an optimal, `poly`-size
list. The corpus already carries the reduction, verbatim:

> "THE GRAND LIST CHALLENGE AT ρ = 1/2 IS EXACTLY ONE STATEMENT — ST20 RUNG 127 = HIGHER-ORDER
> MDS(128) FOR μ_{2^20}… Rung 127 delivers |Λ| ≤ 127 — **a 2^121 slack over the budget**."

and the object named:

> "THE OBJECT IS THE CYCLOTOMIC MOMENT-CURVE CONFIGURATION `V = {(1, x, …, x^{k−1}) : x ∈ μ_n}`…
> Define the genericity depth `gd(V) = max l with V higher-order MDS(l)`."

**And it is dead.** `gd(V) ≤ 126` is machine-checked (`Smooth.not_isRung_128` and
`Smooth.not_isRung_127` in `GDCeiling.lean`), and worse:

> "ST20 RUNG 2 IS FALSE FOR RS[F, μ_{2^20}, 2^19] BY A THREE-LINE EXPLICIT CONSTRUCTION — **THE
> LADDER ROUTE IS DEAD**."

The killing family: three cosets of `μ_m`, `m = n/4`, with distinct labels `α_i ∈ μ₄`, and the
syzygy `Σ c_i (X^m − α_i) = 0`, which needs only `Σc_i = 0` and `Σc_i α_i = 0` — two conditions,
three unknowns, so a nonzero kernel always exists.

> **So the answer to "is there an unused property of the right shape" is: there was exactly one,
> the program found it first, and the cyclotomic domain itself refutes it.** `μ_n` is not generic;
> its index-4 coset structure is precisely the obstruction.

## 4. Two things this audit does add

**(a) My measured floor and the ladder-killer are the same phenomenon.** The exact floor of
`80 = 3⁴ − 1` I measured at `n = 16` (`ORCH_minima_profile_result.md` §4) is built from
combinations of index-4 coset indicators of roots of unity — the same structure as the
`μ₄`-labelled coset syzygy that kills the ST20 ladder at `n = 2^20`. At `n = 16` the two coincide
exactly, since `n/4 = 4`. **The obstruction is not a large-`n` accident; it is visible at `n = 16`
and it is the characteristic-zero sector.**

**(b) The `R(1)` quantization is now derived, closing an item I had left open.** I flagged
`R(1) ∈ {2, 4, 12, 16}` as "measured, not explained". The char-0 kernel dimension is

> **`dim = n / 2^⌈log₂(q+1)⌉`** — verified exactly for `q = 1..8` at `n = 16`: `8, 4, 4, 2, 2, 2,
> 2, 1`.

because a vector constant on cosets of `μ_{2^v}` kills `p_k` for every `k` not divisible by `2^v`.
Against the measurements: supercritical `q = 3` gives `R(1) = 4` and `q = 4` gives `R(1) = 2` —
**both exactly the char-0 dimension**, since above criticality nothing but char-0 survives. The
remaining values are `12 = 4 + 8` (char-0 at `q = 2`, plus the 8-dimensional primitive isotypic
part contributed by mod-`p` solutions) and `16` (everything). **All four values accounted for.**

## 5. The observer/verifier angle, answered honestly

The prize is stated **worst-case over the target `z`**. A verifier only ever meets the targets its
own randomness produces, so verifier-side relaxations — round-by-round soundness, mutual
correlated agreement, the specific linear combinations FRI draws — **change the problem rather than
solve it**. They are legitimate for the application and inadmissible for the prize as written. The
corpus already carries mutual correlated agreement on that footing.

## 6. Standing

**BIT-GAIN 0.0000.** No property is newly leveraged and no bound moves.

What the round owns: a coverage audit that found **no gap** in the named families; a single reason
why they could not have helped (per-coordinate versus per-proof); confirmation that the one
admissible-shaped route was found first by the program and is refuted by the domain's own coset
structure; and **one open item closed** — the `R(1)` quantization, now derived from
`n / 2^⌈log₂(q+1)⌉` and matching all four measured values.
