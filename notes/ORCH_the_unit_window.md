# THE UNIT WINDOW: the adelic frame brought to bear — the bottom stratum becomes a UNIT-COUNTING
# problem, the decisive lattice computation was run, and it returned a mixed verdict with an exact
# price. **Theorem 123 (the adelic ledger, [P]): an accident is an adele-class balancing act. By the
# product formula, `∏_v|V|_v = 1`: the `𝔭`-adic smallness `|V|_𝔭 ≤ p^{−1}` must be paid at the
# archimedean places (`∏_ζ|V(ζ)| ≥ 2^tp` — the sparsity, polarized, and flatness floors are all
# instances of this payment), while the `λ`-place carries the parity constraints (mixed-parity theorem)
# and Theorem 73 itself is Poisson summation at the finite place. Three places, one ledger — exact, and
# per the closed-loop theorem worth zero bits alone; its value is that it points at the UNIT GROUP as
# the only remaining actor: the class group says WHETHER `(V) = λ^t𝔭` has a generator; the units say
# HOW MANY ternary ones.**
# **Theorem 124 (the unit-orbit reduction, [P]): at weight 16, `\mathcal N(V) = 2^tp` forces
# `(V) = λ^t𝔭` — ONE ideal per `t`-class. Any two weight-16 accidents in the same class are unit
# multiples, torsion units are exactly the negacyclic shifts (the orbit quantization, Thm 113), so**
# > **`N_{16}(p) = u·\sum_{t=1}^{3}\mathbf 1[\,λ^t𝔭\ \text{principal}\,]\cdot\#\{ε ∈ 𝒪^×/\mathrm{tors} : εγ_t\ \text{ternary}\}`,**
# **and the flatness gates force every such `ε` into the log-window `\|{\rm Log}\,ε\|_∞ ≤ 3.6` (`t=1`)
# resp. `2.7` (`t=3`). The bottom stratum of the wall is EXACTLY a count of near-flat units that
# preserve ternarity.**
# **Measurement 125 (the lattice computation, [M]): the cyclotomic log-unit lattice of `ℚ(ζ_{256})`
# (63 generators `η_a = (1−ζ^a)/(1−ζ)`, 64 places, row-sums `0` to `10^{−14}`), LLL-reduced:
# covolume `2^{161.2}`; shortest basis vector `\|·\|_∞ = 2.83`; randomized descent finds a nontorsion
# unit with `\|{\rm Log}\,ε\|_∞ = 2.165` — BELOW BOTH WINDOWS. Near-flat units EXIST (they are the
# almost-roots-of-unity that Amoroso–Dvornicich barely excludes from being actual roots of unity), so
# the volume/disjointness argument alone does NOT force one ternary point per class. Worse, priced
# exactly: window volume `7.2^{63} = 2^{179.4}` vs covolume `2^{161.2}` — the log-geometry admits
# `≈2^{18}` lattice points per window. THE LOG-WINDOW ROUTE CANNOT CLOSE THE STRATUM; the entire
# burden falls on TERNARY RIGIDITY — multiplication by a near-flat unit is still a dense rotation of
# the coefficient cube, and `εγ` ternary for `2^{18}` candidate `ε`'s is the event the wall actually
# forbids. The route is reshaped, not won: from "count lattice points in a window" (fails by 18 bits)
# to "show near-flat units do not preserve ternarity" (open, new, and the right question).**
#
# **AND THE RECENT-PRIMES SHELF, priced: Guth–Maynard's large-value estimates for Dirichlet
# polynomials (the first improvement over the classical bounds in half a century) attack exactly our
# `W(t)`-family's shape — but they bound the MEASURE of large values (the wall is a point, P2 again)
# and their gains lean on the additive structure of `\{\log n\}`, which our frequency set provably
# lacks (`E ≈ 0`, Thm 102). CLOSED for direct use; their matrix/energy method is the one new
# large-values technique to watch. Green–Sawhney-type results (primes captured by thin polynomial
# families via transference) live on the ADVERSARY'S side: they are the modern evidence that primes
# appear at expected density in families like `\{odd part of `\mathcal N(v)`\}` — supporting the
# bet's existential half, not the wall. The Weber problem (`h^+(2^k) = 1`) is now a NAMED HYPOTHESIS
# of this program: the unit-orbit reduction uses cyclotomic units as all units, which is exact iff
# `h^+(256) = 1` — believed, computationally supported, unproved.**
#
# **BIT-GAIN 0.0000. The bottom stratum is now a unit-rigidity question with an exact 18-bit price
# tag on the naive route, one new named hypothesis, and one new builder ticket (act with short units
# on the cube).**

*Round output. **[P]** proved, **[M]** measured (`experiments/unit_lattice.py`: the 63-generator
cyclotomic log-unit lattice, float LLL, randomized short-vector descent). Responds to the directive
to consider adele rings and recent prime-related work; continues the class-group thread of
`ORCH_the_flatness_barrier.md` Thm 111 and the annulus of `ORCH_the_glassy_rung.md` Thm 114. The
physics program's `adelic_atlas` and log-unit notes concern a different object (the domain tower);
this round's object is the accident stratum. No subagents used.*

---

## 1. Theorem 123 — the adelic ledger **[P]**

For a ternary `v` with `V = V_v(ζ)`, the product formula over the places of `ℚ(ζ_{256})` reads
`∏_v |V|_v = 1`. An accident makes `|V|` small at one finite place (`𝔭`); the ledger must balance:

| place | constraint on an accident | which banked theorem is its shadow |
|---|---|---|
| `𝔭` (the accident place) | `|V|_𝔭 ≤ p^{−1}`, exactly `v_𝔭 = 1` | the definition + no-double-accidents |
| `λ` (the 2-place) | `v_λ(V) = t`, set by Mahler parities | mixed-parity theorem, `t`-trichotomy |
| the 64 archimedean pairs | `∏_ζ x_ζ = \mathcal N^2 ≥ (2^tp)^2` with `Σ_ζ x_ζ = mw` | sparsity floor, polarized floor, flatness gates |

Poisson summation at `𝔭` is Theorem 73; the archimedean payment is the entire flatness program. The
frame is exact and, by Thm 108, gains nothing by itself — but it isolates what is *not yet used*: the
multiplicative structure between the places, which is the **unit group** (norm-1 global objects, the
kernel of the ledger). The class group decides existence of a generator; units count its ternary
dressings. Everything the program has proved is a statement about one column; the units are the rows.

## 2. Theorem 124 — the unit-orbit reduction **[P]**

At `w = 16`: `\mathcal N(V) = 2^tp` (Thm 111) and `V(ω) ≡ 0` pin the ideal: `(V) = λ^t𝔭`, the *same*
ideal for every accident in the `t`-class. Hence any two are unit multiples; the torsion
`μ = ⟨ζ⟩` (order 256, since `−1 = ζ^{128}`) acts as the negacyclic shift group — exactly Thm 113's
orbit quantization. Quotienting:

> `N_{16}(p) \;=\; u·\sum_{t=1}^{3}\ \mathbf 1\big[[λ^t𝔭] = 1\ \text{in Cl}\big]\cdot
> \#\big\{ε ∈ 𝒪^×/μ \;:\; ε\,γ_t ∈ \{0,±1\}^m\big\}`, `γ_t` any fixed generator.

And the flatness gates (Thm 114) bound the window: two ternary points of one orbit have profiles
`x, x'` in the annulus, so their ratio `ε` satisfies `|\log|σ_b(ε)|| ≤ \tfrac12\log(x_{\max}/x_{\min})`:

> **`\|{\rm Log}\,ε\|_∞ ≤ 3.6` at `t=1`, `≤ 2.7` at `t=3`.** The bottom stratum of the wall is a count
> of near-flat units preserving ternarity — a statement in the unit group, with the prime `p` gone
> except through the window's exact width.

*(Hypothesis made explicit: to compute with this, "units" must be realized; the cyclotomic units are
explicit and have index `h^+(256)` in the full units of the real subfield. `h^+(2^k) = 1` is Weber's
problem — believed, verified low in the tower, henceforth a **named hypothesis (W)** of this program.)*

## 3. Measurement 125 — the lattice computation **[M]**

`experiments/unit_lattice.py`: log-vectors `\ell_a[b] = \log|\sin(πab/256)| − \log|\sin(πb/256)|`,
`a` odd in `[3,127]` (63 generators), `b` odd in `[1,127]` (64 places); row-sums vanish to `10^{−14}`
(the internal product-formula check). Float LLL, then randomized combination + greedy descent:

```
covolume                      2^161.2
shortest LLL basis vector     sup-norm 2.826   (five smallest: 2.826, 2.826, 3.277, 3.671, 3.671)
after descent (40k seeds)     sup-norm 2.165   -- nontorsion
windows                       3.6 (t=1)   2.7 (t=3)
LLL basis vectors under 3.6   3 of 63
window volume vs covolume     7.2^63 = 2^179.4  vs  2^161.2   ->  ~2^18 lattice points per window
```

**Verdict, in three parts.**
1. **The disjointness criterion fails.** Near-flat units with `\|{\rm Log}\,ε\|_∞ ≈ 2.2 < 2.7 < 3.6`
   exist — these are the "almost-roots-of-unity" whose height (`≈ Σ_+\ell/64 ≈ 0.13`-scale) sits just
   above the Amoroso–Dvornicich floor `(\log 5)/12 = 0.134` for abelian fields. The unit window is not
   empty, so volume alone does not force one ternary point per class.
2. **The naive count is 18 bits over budget.** `2^{18}` window points per class, times `u = 2^8`,
   times 3 classes: the log-geometry alone permits `≈2^{27}` bottom-stratum accidents against a budget
   of `2^{10}`. **The log-window route cannot close the stratum. Priced and filed with the other
   200-bit-short routes — though at 18 bits, this is the CHEAPEST shortfall of any route the program
   has priced, by a factor of ten.**
3. **What survives: ternary rigidity.** Multiplication by `ε` acts on coefficients as negacyclic
   convolution with `ε`'s (non-sparse) coefficient vector — a dense rotation of the cube. The event
   "`εγ` ternary" for a given window unit is, heuristically, a `3^m/\text{(coefficient entropy)}`-rare
   coincidence; `2^{18}` candidates each needing it is exactly the kind of union the wall claims never
   completes. **The stratum's question in final form: does any near-flat unit map a ternary vector to
   a ternary vector?** New, concrete, and prime-free — the second such question the program has
   produced (the first, conjecture v2, is its autocorrelation shadow: `ε` with `εγ, γ` both ternary
   forces the pair-overlap and covariance structure of Thm 121).

**Builder ticket (queued):** track integer combinations through the reduction, reconstruct the three
shortest units as ring elements (power products of `(1−ζ^a)`), and act on random ternary vectors —
measure the coefficient spread of `εv` (how far from ternary a near-flat unit throws the cube). One
number: `\min_v \#\{j : (εv)_j ∉ \{0,±1\}\}`.

## 4. The recent-primes shelf, priced

- **Guth–Maynard (large values of Dirichlet polynomials).** The first genuine improvement on the
  classical large-value estimates in ~50 years, and the wall's `W(t)`-family is a generalized
  Dirichlet polynomial — the shape match is exact. Priced: their theorems bound the *measure* of
  `\{t : |D(t)| > V\}` (P2: measure statements cannot reach the point `t=0`), and the mechanism
  exploits additive structure in the frequency set `\{\log n\}` — our frequencies have measured
  additive energy `≈ 0` (Thm 102), the opposite regime. **Closed for direct import; watch the
  method** (their matrix/energy decomposition is the only new tool in the large-values toolbox).
- **Green–Sawhney-type transference (primes in thin polynomial families).** Modern results that thin
  families (`x^2+4y^2` with constraints, incomplete norm forms) capture primes at expected density.
  For us this is the **adversary's literature**: the existence half of the bet — that some `p` attains
  nontrivial `N` — is exactly a "primes represented with multiplicity by the ternary-restricted
  `Φ_{256}` norm form" statement. Their machinery (Gowers norms, transference) is built for lower
  bounds on prime counts, not upper bounds on multiplicity. Supports the bet; does not threaten the
  wall's budget.
- **Weber's problem, `h^+(2^k) = 1`.** Now hypothesis (W) of this program (§2). Computationally
  verified low in the tower, believed at 256, unproved — and notable that the program's route through
  the bottom stratum runs through one of the oldest open questions about the 2-cyclotomic tower it
  lives in. If (W) fails, extra non-cyclotomic units only *widen* the window — (W) is used in the
  safe direction for the adversary, the dangerous one for the wall; state it, don't lean on it.
- **Breuillard–Varjú** (affine walks / Bernoulli convolutions): banked last round; the adelic frame
  strengthens the match — their object is also an average over the multiplier, i.e. over `𝔭`, and
  the pointwise question is again the unit-window one place over.

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 123 (the three-place ledger; every banked structure theorem is one place's
column); Thm 124 (the bottom stratum as a torsion-quotiented unit count with the flatness windows;
hypothesis (W) isolated).

**Measured [M]:** the cyclotomic log-unit lattice of `ℚ(ζ_{256})` — covolume `2^{161.2}`, shortest
nontorsion unit found at sup-log `2.165`, both windows non-empty, `≈2^{18}` window points by volume.

**Priced/closed:** the log-window disjointness route (18 bits short — the cheapest shortfall on the
books); Guth–Maynard direct import (measure-vs-point + wrong frequency structure).

**Named:** hypothesis (W); the ternary-rigidity question as the bottom stratum's final form; the
Green–Sawhney line as the adversary's literature.

**Not claimed:** that `2.165` is `λ_1^∞` (randomized search gives an upper bound); that the `2^{18}`
volume count is attained by actual lattice points in the *translated* windows (Babai-type effects
could cut it); that ternary rigidity is hard for the adversary (it is unexamined — that is the
point of the ticket).

**Method note.** The directive was adele rings plus recent prime work, and the adelic frame did what
frames are for: it did not add a bit, but it identified the one actor the program had never put on
stage — the unit group — and reduced the wall's bottom stratum to a question about it. The
measurement then did what measurements are for: it killed the easy version of the new route within
the round (near-flat units exist; the window holds `2^{18}` of them) and left the hard version
standing with its price printed. Three of the program's threads now converge on the same object from
different places: the flatness gates (archimedean), the Mahler parities (`λ`-adic), and now the unit
window (global). The recurring lesson of the last several rounds repeats exactly: every route that
ignores the ternary box pays a computable price; every route that uses it survives. The box — the
`ℓ^∞` geometry that no classical invariant of the field sees — is where the wall actually lives.
