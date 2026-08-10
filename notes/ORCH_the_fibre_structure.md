# THE STRUCTURE OF FIBRES, DERIVED: `X_p` is a sum of **relative norms of one cyclotomic unit** over
# Gaussian-period cosets. `N(1 + ζ_p + ζ_p²) = 1` **exactly**, so `∏_{t≠0} P(t) = 1` — an exact
# conservation law, of which the Mahler-measure fact was only the archimedean shadow. The fibre is
# therefore `max` of a **partial sum of the log-unit vector along a 2-power subgroup orbit**, and it is
# large exactly when the orbit **dodges the thirds**. The essence is `3` against `2^8`.

*Asked to get to the essence of fibres and derive their structure analytically. This is a derivation,
not a survey; every step is elementary and checkable, and I mark the arithmetic **[verify]**. It
converges with the exponential-sum dispatch already in flight, which is a good sign rather than a
coincidence.*

---

## 1. Setting up: the exact fibre sum

`p ≡ 1 mod 2^{20}` splits completely, so `ζ ↦ x ∈ 𝔽_p^×` of order `2m = 2^8 = 256`, and

  `X_p = (1/p) Σ_{t=0}^{p−1} P(t)`, `P(t) := ∏_{i=0}^{m−1} ( 1 + 2cos(2π t x^i / p) )`.

`P(0) = 3^m`, giving the banked `3^m/p = 2^{−52.63}`, and `X_p ≤ 3^m/p + B` with
`B = max_{t≠0}|P(t)|`. Everything below is about `P`.

## 2. Step one: each factor is a cyclotomic unit

`1 + 2cos θ` is the Dirichlet kernel `sin(3θ/2)/sin(θ/2)`. Writing `θ = 2πa/p` and using
`|1 − ζ_p^a| = 2|sin(πa/p)|`:

  `1 + 2cos(2πa/p) = (1 − ζ_p^{3a})/(1 − ζ_p^{a}) = 1 + ζ_p^{a} + ζ_p^{2a}`.

Since `p ≠ 3`, both `a` and `3a` are nonzero mod `p`, so `(1−ζ^{3a})/(1−ζ^a)` is a **unit** of
`ℤ[ζ_p]` — one of the classical cyclotomic units. So:

> **Every factor of `P(t)` is a conjugate of the single cyclotomic unit `u := 1 + ζ_p + ζ_p²`.**

## 3. Step two: the norm is exactly 1, hence an exact conservation law

  `N_{ℚ(ζ_p)/ℚ}(u) = ∏_{a=1}^{p−1} (1 − ζ^{3a})/(1 − ζ^{a})`.

As `a` runs over nonzero residues so does `3a` (`gcd(3,p) = 1`), so numerator and denominator are both
`∏_{s≠0}(1 − ζ^s) = Φ_p(1) = p`. Therefore

> **`N(u) = p/p = 1`, exactly.** **[verify]**

And since for each fixed `i` the map `t ↦ t x^i` permutes the nonzero residues,

> **`∏_{t≠0} P(t) = N(u)^m = 1`, exactly — equivalently `Σ_{t≠0} log|P(t)| = 0`.**

**This supersedes the Mahler-measure statement from the previous note.** `∫log|1+2cosθ|dθ/2π = 0` is
the `p → ∞` archimedean shadow of an exact finite algebraic identity: the geometric mean of the `P(t)`
is `1` because a unit has norm `1`. The corpus has been collecting conservation laws; this is one, and
it is exact.

## 4. Step three: `P` lives on Gaussian-period cosets

`P(t)` is invariant under `t ↦ tx`: shifting the orbit replaces the factor at `t` by the factor at
`t x^m = −t`, and `|1 + 2cos(2π(−a)/p)| = |1 + 2cos(2πa/p)|`. So

> **`P` is a function on `𝔽_p^×/H`, `H = ⟨x⟩` of order `2m`** — i.e. on the **Gaussian-period cosets**
> — and takes values in the period field `K = ℚ(ζ_p)^H`, of degree `(p−1)/2m ≈ 2^{247.5}`. In fact
> `P(t)² = N_{ℚ(ζ_p)/K}(u)` up to sign: **the fibre sum is a sum of relative norms of one cyclotomic
> unit, indexed by Gaussian periods.** **[verify]**

That is the answer to "what are these objects": not exponential sums in general, but **the relative
norm of a fixed cyclotomic unit down to the Gaussian-period field**, evaluated at every coset.

## 5. THE ESSENCE: partial sums of a log-unit vector, and the fight is 3 against `2^8`

Let `λ_a := log|1 + ζ_p^a + ζ_p^{2a}|` — the **logarithmic embedding vector of `u`**, indexed by the
`p−1` embeddings. Then

> **`log|P(t)| = Σ_{i=0}^{m−1} λ_{t x^i}`, with `Σ_a λ_a = 0`, and `log B = max_{t} Σ_i λ_{t x^i}`.**
>
> **The fibre is the maximum, over orbits of the `2`-power subgroup `H`, of a partial sum of the
> log-unit vector of one cyclotomic unit.**

The shape of `λ` says everything about when that is large:

| `a/p` near | `λ_a` | effect |
|---|---|---|
| `0` | `+log 3` (maximum) | pushes `P` up |
| `1/3` or `2/3` | `−∞` (logarithmic pole — the zeros of `Φ_3`) | crushes `P` |
| generic | `O(1)`, mean zero | neutral |

> **`P(t)` is large exactly when the orbit `tH` clusters near `0` and DODGES THE THIRDS.** The
> alphabet contributes the number `3` — through `Φ_3`, whose zeros sit at `a ≈ ±p/3` — and the domain
> contributes a subgroup of order `2^8 = 256`. **The entire difficulty of the prize is the interaction of
> an odd prime coming from the alphabet with a 2-power subgroup coming from the domain.**

That is the "2 versus 3" the corpus has been circling since the bit budget (`3^{128}` against
`2^{128}`), now with a mechanism instead of a coincidence of numbers.

**Quantitatively:** we need `max_t log|P(t)| ≤ 128 ln 2 = 88.7` nats against the trivial cap
`m log 3 = 140.6` nats — the same `74.9`-bit saving, now as a statement about how biased a
`256`-element subgroup orbit can be toward small residues, with `2^{247.5}` cosets competing for
the maximum and their logs summing to zero. **[verify]**

## 6. What the seven links contribute, each in one line

- **Gaussian period** — the index set: `P` is a function on `𝔽_p^×/H`, exactly the period cosets, valued in the period field. This is the correct home for the object.
- **Circle group / `μ_n` group scheme** — why `H` is the right subgroup and why it is étale away from `2`; the orbit `tH` is a torsor under `μ_{2m}` inside the circle `𝔽_p^×`.
- **Dirichlet character** — `P` is `H`-invariant, so it expands in characters of `𝔽_p^×/H`, i.e. characters of order dividing `2m`; that expansion is the natural route to bounding `max`.
- **Ramanujan's sum** — the `gcd`-orthogonality template: `c_q(n)` is the subgroup-sum with Möbius weights, the model for what `Σ_{h∈H} ζ^{th}` does. Our object is the multiplicative analogue (product, not sum) of the same orbit.
- **Kloosterman sum** — the benchmark for square-root cancellation with an **effective** constant (Weil). Ours is the shape of bound that would clear the effectivity bar.
- **Witt vector** — since `p ≡ 1 mod 2^{20}`, `x` lifts canonically by **Teichmüller** to `ω ∈ ℤ_p^×` of order `2m`, and the `𝔭`-adic filtration on `σ_v` is the Witt-coordinate filtration. **We proved `v_𝔭(σ_v) = 1` exactly, so every relation sits in the first Witt layer and none is deeper** — the unitary-divisor statement in Witt language.
- **Common divisors and units** (the standing thread) — resolved: the object *is* a unit, its norm is exactly `1`, and that is the conservation law.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. The object is identified and the difficulty is localized.

Owned this round: the derivation that **each factor of `P(t)` is a conjugate of the cyclotomic unit
`u = 1 + ζ_p + ζ_p²`**, via the Dirichlet kernel; the **exact norm `N(u) = 1`** and the consequent
**exact conservation law `∏_{t≠0} P(t) = 1`**, which supersedes the Mahler-measure statement as its
archimedean shadow; the identification of **`P` as a function on Gaussian-period cosets**, valued in
the period field, so the fibre sum is a sum of relative norms of one unit; the **essence** —
`log B = max_t Σ_i λ_{tx^i}`, a partial sum of the log-unit vector along a `2`-power subgroup orbit,
large exactly when the orbit clusters near `0` and dodges the thirds; and the resulting statement that
the prize is **`3` (from the alphabet) against `256` (from the cyclotomic index)**.

**Not claimed:** any bound on `B`; the `[verify]` arithmetic, though every step is elementary; and the
relative-norm identification of §4 up to sign, which I have not chased carefully.

**Delegated (in flight):** the scanner is already out on exactly the right question — effective bounds
for exponential sums over **small** multiplicative subgroups (Bourgain–Konyagin, Heath-Brown–Konyagin,
Shkredov) and whether anyone bounds the **maximum** rather than the average. Our subgroup has order `256`, i.e. `≈ (log₂ p)^{1.0004}` — the polylogarithmic regime. **Additional item to send on its return:**
the discrepancy/equidistribution of small multiplicative subgroups relative to *intervals* — because
§5 shows the only thing that matters is how much an orbit can be biased toward small residues while
avoiding neighbourhoods of `p/3`.

---

## 8. ADDENDUM — the scan landed while I was writing, and it corrects me and then rescues the route

**My error, corrected.** I told the scanner the subgroup had order `2^{21}`, conflating the STARK
domain `μ_{2^{20}}` with the cyclotomic index. It is `|H| = 2m = 2^8 = 256`. The scanner flagged the
discrepancy rather than picking one, which was right. Fixed throughout above.

**And the correction makes the regime worse, decisively.** Kowalski's note on Bourgain–Glibichuk–
Konyagin (arXiv:2401.04756) states the theorem as: for `|H| ≥ p^γ`, `Σ_{x∈H} e(ax/p) ≪ |H|p^{−ν}`,
uniformly in `a` — already a max, not an average. But immediately after:

> *"One can wonder about even smaller subgroups, but some restriction is certainly needed since `H`
> could be of bounded order… It would be interesting to see if one could say something interesting for
> subgroups `H` of size `≍ (log p)^C` for some constant `C > 0`."*

Our `|H| = 256` and `log₂ p = 255.5`, so **`|H| ≈ (log₂ p)^{1.0004}` — we sit exactly in the
polylogarithmic regime Kowalski names as open.** Worse, across our prime family `2m = 256` is
**fixed** while `p` ranges over `2^{228.5}` primes, so `|H|` is *bounded*, which is the case he says
"some restriction is certainly needed" for. And the scanner found no bound for **products** of a fixed
factor over an orbit at all — the whole BGK line is additive-character sums.

> **BGK and its descendants are unusable here, and not for lack of effort: our regime is the one the
> experts name as unresolved.** That would be fatal if the route needed them.

**It does not, and this is the rescue.** The passage from `X_p` to `Σ_t P(t)` is **MacWilliams/Poisson
duality**, and our code is lopsided: `L_𝔭` has dimension `127`, so its dual is **dimension 1** — the
`p−1` multiples of the single vector `(1, x, …, x^{127})`. We are not summing over a subgroup because
we need subgroup-sum theory; we are maximizing over `p−1` explicit points of a **rank-one** object.

And the pigeonhole is immediate: `|t x^i| < p/K` for all `128` coordinates is `128` conditions of
density `1/K`, expected count `p/K^{128}`, so a solution needs

  `K ≲ p^{1/128} = 3.989`.

> **`p^{1/128} = 3.989` — the same constant as the Hadamard floor `det^{1/n}` and the Parseval gate.**
> It governs the primal side as `λ_1 ≥ det^{1/n}` and the dual side as the maximal orbit concentration.
> That is the self-duality of the object showing up numerically, and it is a consistency check on both
> derivations rather than a coincidence. **[verify]**

**A registered prediction, cheap to test.** At `K ≈ 4` the angle reaches `π/2`, where
`1 + 2cos(π/2) = 1` and `λ = 0`. So the maximally-concentrated orbit contributes *nothing* per
coordinate: the heuristic says **`B` is small — polynomial rather than exponential in `m`** — not the
`2^{202.9}` trivial cap. **This is directly measurable at toy scale: compute `max_{t≠0} |P(t)|` for
small `m` and a range of `p`, and compare to `3^m`, to `1`, and to `e^{c√(m log p)}`.** If `B` is
small the prize's `74.9`-bit target is not merely reachable but generous; if `B` tracks `3^m` the
route is dead. Either way one cheap computation decides it, and it is the same measurement as the
fibre profile, in dual form.

**Three smaller scan results, banked.** Kronecker's theorem (Mahler measure `1` ⟺ cyclotomic times a
monomial) and Jensen's formula are confirmed at EoM and ProofWiki respectively — but **nobody has used
the vanishing of `∫log|Φ_k|` to bound products over subgroup orbits**; treat that as ours. The
**variance of `log|1+2cos θ|` is unpublished in closed form** and would have to be derived; it is the
constant controlling the large deviation. And the **AFP has nothing** relevant — no cyclotomic
polynomials, no Dedekind domains, no Mahler measure, no Weil/Deligne; `Gauss_Sums` (Apostol ch. 8,
through Pólya–Vinogradov) is the nearest and stops short. **mathbases.org** is a directory of external
databases, not a source — thin for us, useful only as a pointer to LMFDB.
