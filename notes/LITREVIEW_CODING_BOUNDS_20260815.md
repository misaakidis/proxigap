# THE CODING-THEORY BOUNDS, THE SMOOTH DOMAIN, AND WHERE `δ*` ACTUALLY COMES FROM
**2026-08-15.** Synthesis of the Round-16 literature review, with the connections made exact.
Companion experiment: `experiments/prize_round17_tower_20260815.py`, data
`notes/data_prize_round17_tower.txt`.

> **The one-line answer.** Every classical bound is a statement about *one* currency — the entropy
> of an error pattern measured in field symbols — and on a generic domain that is the only currency
> there is. A **smooth** domain is a group with a subgroup tower, and the tower is a **second
> currency**: at level `m` the adversary buys the *same* relative radius at surplus `σ/m` instead
> of `σ`, and the field discount `q^{1−σ}` weakens to `q^{1−σ/m}`. The prize threshold is the max
> over the tower of one and the same entropy expression:
>
> > **`B_max(n,k,σ) ≈ max_{m | gcd(n,k,σ)} Floor(n/m, k/m, σ/m)`,  `Floor(N,K,Σ) := C(N, N−K−Σ)·q^{1−Σ}`.**
>
> `m = 1` is the entropy floor the season has been computing all along; `m = σ` is the KKH family
> of Round 16, where the field discount vanishes entirely (`q^{1−1} = 1`) and the count is the
> bare binomial `C(n/σ, k/σ+1)`. **The two "mechanisms" are one formula evaluated at two ends of
> the tower.**

---

## 1. The axis: where every bound sits

One coordinate suffices: the **gap to capacity** `η := (1−ρ) − δ`, in units of coordinates
(`ηn`), at `n = 2^20`, `b = log₂q = 255`, `λ := log₂(1/ε*) = 128`.

| rate | unique decoding | Johnson `1−√ρ` | **KKH ideal** `H₂(ρ)/(b−λ)` | **KKH usable** (power of two) | **GV/Elias** `H₂(δ)/b` | capacity |
|---|---|---|---|---|---|---|
| 1/2 | 262144 | 217167 | 8256.5 | **4096** | **4112.4** | 0 |
| 1/4 | 393216 | 262144 | 6698.3 | **4096** | 3357.2 | 0 |
| 1/8 | 458752 | 239656 | 4487.9 | **4096** | 2260.4 | 0 |
| 1/16 | 491520 | 196608 | 2784.8 | **2048** | 1409.0 | 0 |

Two things to read off. **(i)** The whole prize lives in the last `≈4000` coordinates out of
`1048576` — the interval from Johnson to capacity is 50× wider than the interval that decides the
answer, so every bound that is stated "up to Johnson" is not merely weak here, it is off-scale.
**(ii)** The `H₂(δ)/b` column *is* the banked threshold: `⌈4112.4⌉, ⌈3357.2⌉, ⌈2260.4⌉, ⌈1409.0⌉ =
4113, 3358, 2261, 1409` — **exactly the season's `s*` at all four rates**, computed here from a
closed form rather than from a search.

## 2. What makes the domain special: the tower, and the pullback theorem

`ℒ = μ_n`, `n = 2^ν`, is a group with a complete tower `μ_1 ⊂ μ_2 ⊂ ⋯ ⊂ μ_n`. For `m | n`,
`s := n/m`, the power map `π : μ_n → μ_s`, `x ↦ x^m`, is an `m`-to-1 group homomorphism, and
pullback `π^*g(x) := g(x^m)` satisfies:

> **Theorem (pullback).** `π^*` preserves relative Hamming distance exactly (each fibre has `m`
> points), and `π^*(RS[μ_s, j]) ⊆ RS[μ_n, jm]`. Hence for every `j`, the length-`s` problem embeds
> in the length-`n` problem **at the same rate and the same relative radius**, and every
> proximity-gap / MCA failure at length `s` lifts:
>
> > **`B_n(k=jm, t=t_s·m) ≥ B_s(k=j, t=t_s)`  — `ε_mca` is monotone up the tower.**

*Converse (fibre rigidity).* Write `P(x) = Σ_{i<m} x^i P_i(x^m)`. On a fibre `π^{-1}(y)`, full
agreement with `π^*g` forces (Vandermonde in the fibre) `P_0(y) = g(y)` and `P_i(y) = 0` for
`i ≥ 1`. So a codeword agreeing with a pullback on more than `j` full fibres **is itself a
pullback**. This is the season's descent calculus (P-G1) in one line, and it is what makes the
lifted structure rigid rather than accidental.

**Verified** (`part A`, 36 base pairs, three families, `q = 97`): monotonicity holds on every
pair, with no exception. Where the base floor is large the lift *strictly gains* every time
(`B_base 41–49 → B_lift 52–65`); where the base floor is negligible the lift reproduces the base
**exactly** (`0→0, 1→1, 2→2` on all 12 pairs). That is the two-currency law visible in a single
table: **the lift carries the structured part across unchanged and adds the entropy part of the
longer code on top.**

> **This is why generic evaluation points behave differently, and it is a proof rather than the
> measurement of `GV_CONNECTION_20260815.md`.** A generic domain is not a group; it has no
> quotient, hence no pullback, hence no second currency — only `m = 1` survives, and the structured
> excursion the season measured on `μ_16` but not on random points is exactly the `m > 1` terms.

## 3. The two currencies, and the closed form of the threshold

Per bad slope the adversary must pay for its witness. There are exactly two ways.

| currency | what a witness costs | what it is paid | crossing |
|---|---|---|---|
| **field entropy** (`m = 1`) | `(σ−1)·b` bits of linear constraint | `log₂C(n,t)` bits of witness choice | `η_GV = H₂(δ)/b + λ/(nb)` |
| **tower entropy** (`m = σ`) | **nothing** — the constraint is absorbed by the quotient | `log₂C(n/σ, k/σ+1)` bits of coset choice | `η_KKH = H₂(ρ)/(b−λ)` |

Both crossings are the same shape, `H₂(·)/(resource)`:

> **`η_GV = H₂(δ)/b`**  — error-pattern entropy **per bit of field**;
> **`η_KKH = H₂(ρ)/(b−λ)`** — rate entropy **per bit of allowance** (`b−λ = log₂(ε*q) = 127`).

Consequences, all confirmed numerically in `part C`:

1. **The ratio is universal.** `η_KKH/η_GV = (b/(b−λ))·(H₂(ρ)/H₂(δ)) = 2.0079/1.9952/1.9854/1.9765`
   at the four rates. Since `δ ≈ 1−ρ` and `H₂` is symmetric, `H₂(ρ)/H₂(δ) ≈ 1`, so the ratio is
   `b/(b−λ) = 255/127 ≈ 2` — **a property of the prize's choice `ε* ≈ q^{−1/2}`, nothing else.**
2. **The crossover in the security parameter.** The two mechanisms coincide at
   `λ_cross = b(1 − H₂(ρ)/H₂(δ)) = −0.01 / 1.57 / 2.79 / 3.89` bits. **For any security level above
   ~4 bits the tower mechanism dominates at every rate** — in the continuum. The prize is at
   `λ = 128`, far above.
3. **Only granularity saves rate 1/2.** The tower of `2^20` offers levels at powers of two only, so
   `η_KKH` must be rounded down to one: loss factors `2.02 / 1.64 / 1.10 / 1.36`. At rate 1/2 the
   granularity loss (`2.02`) *just* exceeds the mechanism's advantage (`2.0077`), leaving
   `m_max = 4096 < s* = 4113` — **rate 1/2 survives by 17 coordinates out of `2^20`, i.e. by 0.4%
   of the threshold, on the fourth decimal place of a ratio.** It is not a structural fact; it is
   an arithmetic near-miss.
4. **The prize's own definition of "smooth" is doing the work.** [ABF26] Def 2.12 requires the
   domain to be a coset of a subgroup of **power-of-two order** — the *coarsest possible tower*,
   `2^20` having only 21 divisors. A domain with a denser divisor lattice would lose the
   granularity discount and fall at every rate.

**Master formula.** With `Floor(N,K,Σ) = C(N,N−K−Σ)q^{1−Σ}` the entropy floor of the length-`N`
problem,

> **an attack at surplus exactly `σ` exists at every level `m | gcd(n,k,σ)`, with count
> `Floor(n/m, k/m, σ/m)`; and the threshold is `s* = 1 + max{ m : Floor(n/m,k/m,1) > ε*q }`**,
> maxed against the `m = 1` requirement.

The `m = σ` term is the KKH family because `Floor(s, k/m, 1) = C(s, k/m+1)·q^0` — **at surplus 1
there is no field discount at all**, which is the entire mechanism in one clause.

## 4. The deep connections to the established bounds

**(a) Our entropy floor *is* the `q`-ary GV radius, which the list-decoding literature calls the
Elias radius `r_E(ρ) = max{θ : ρ + H_q(θ) ≤ 1}`.** Expanding the `q`-ary entropy for large `q`,
`H_q(θ) = θ + H₂(θ)/b + O(1/(b·q))`, the defining equation `ρ + H_q(θ) = 1` becomes
`θ = (1−ρ) − H₂(θ)/b` — i.e. **`η_E = H₂(δ)/b`, our floor, to the digit.** This identification
matters because the literature's map of the terrain is drawn in these terms: random RS codes are
optimally list-decodable *up to* `r_E` [RW14, ST20, BGM23, GZ23, AGL24]; [GG25] gives random-domain
RS codes optimal proximity gaps up to `r_E`; [CS25] proves the BCI⁺20 conjecture **cannot** hold
above `r_E`. So the season's "GV crossing" is the field's own `r_E`, and the half-coordinate law
`η* = H₂(δ)/b + λ/(nb)` is exactly `r_E` shifted by the `128`-bit allowance.

**(b) The KKH ceiling is the same expression with `(b, δ) → (b−λ, ρ)`.** That substitution is not
cosmetic: `b` is the price of a *field* constraint and `b−λ = log₂(ε*q)` is the price of a *slope*
in the allowance; `H₂(δ)` counts error positions and `H₂(ρ)` counts chosen cosets. The tower is
precisely the device that converts the first accounting into the second.

**(c) BKR and KKH are the same theorem in two group structures.** Ben-Sasson–Kopparty–Radhakrishnan
break RS list decoding over `𝔽_{2^m}` with **subspace polynomials** `P_V(X) = X^{2^d} + Σ_i b_iX^{2^i}`
— sparse because `V` is an `𝔽_2`-subspace, i.e. because the *additive* group has a tower. The
multiplicative analogue is `∏_{x∈H}(X − cx) = X^{|H|} − c^{|H|}`: a binomial, sparse for exactly
the same reason. **Sparsity ⟺ the vanishing set is a union of cosets ⟺ the polynomial descends to
a quotient.** The general principle behind both:

> **a structured domain is one that has quotients, and every quotient is an attack.**

**(d) Johnson is the last radius at which the witness *design* is atypical.** The Fisher/Johnson
double count over witness sets `S_i` of size `m = n−t` gives `r ≤ (m−a)/(m²/n − a)`, usable only
when the pairwise overlap `a` is below the entropy-typical value `m²/n`. Two bad slopes force
`f₂` to agree with a codeword on `S_i ∩ S_j`, and the covering radius of an MDS code forces
`a ≥ k` — so admissibility needs `m² /n > k`, i.e. `m > √(kn)`, i.e. **`δ < 1 − √ρ`: the Johnson
radius is exactly the boundary of the counting method, not an artefact.** At the prize the method
misses by `kn/m² = 1.97 / 3.90 / 7.73 / 15.33`, and at the typical overlap it degenerates to the
tautology `r ≤ r·n/(n−m)`.

**(e) The two grand challenges decouple at the prize radius.** At `t*` the single-word list size is
`≈2^{20.6}` (first moment over all centres) while the MCA count's floor is `2^{106.6}`: a ratio of
`2^{86}`. `ε_mca` sums over the `q+1` points of a line, so it sees `q·μ` where a list sees `μ`.
**Resolving the list-decoding challenge would not resolve MCA**, and conversely the MCA threshold
is set far below the list threshold.

**(f) The generalized Singleton / higher-order-MDS bound is the shape a proof cannot have.** A code
meeting the average-radius Singleton bound (Roth's LD-MDS; equivalently `C^⊥` is `MDS(ℓ)`, by
Brakensiek–Gopi–Makam, whose generic intersection formula
`dim(W_{A₁}∩⋯∩W_{A_ℓ}) = max_{partitions} Σ_i |∩_{j∈P_i}A_j| − (s−1)k` is the right language for
our shortening lattice) would give `B ≤ ⌈t/(σ−2)⌉ = 127/234/406/698`. That is **false by `2^{97}`**
against the floor. Any correct method must therefore be sharp to within the allowance — which
excludes every clean combinatorial bound in the literature *a priori*, and explains fifteen rounds
of near misses in one sentence.

## 5. The transfer ledger, with the reason each technique cannot cross

| technique | needs | why it does not transfer |
|---|---|---|
| Johnson / Guruswami–Sudan | `δ < 1−√ρ` | off-scale: `η_J/η* ≈ 50` |
| Generalized Singleton, LD-MDS, `MDS(ℓ)`, GM-MDS | **generic** evaluation points; `q ≥ exp(Õ(n/ε))` | our domain is the *opposite* of generic — it is a group; and `1/ε = n/s* = 255…744`, so even the linear-field results need `q ≥ 2^{Ω(744)}` vs `2^{255}` |
| Randomly punctured RS at capacity (GZ23, AGL24) | random domain, `q ≥ 2^{poly(1/ε)}·n` | same two failures |
| Subspace designs / periodic subspaces (Guruswami–Kopparty) | freedom to pass to a **subcode** | the prize fixes `𝒞 = RS` |
| Folded RS / multiplicity codes | folding `h` with `t < n/h` | `n/t = 1.068` ⟹ `h = 1` |
| Delsarte LP / MacWilliams / Krawtchouk | the weight enumerator determines the target | it does not (Round 15: same `A_w`, different `B`); and the LP optimum is exactly the trivial `q+1` |
| Syndrome-space + witness reduction (2605.07595) | random parity-check model, `q ≥ n·2^{O(ε^{−3})}` | the code is fixed; `2^{O(4×10^8)}` field |
| BKR subspace polynomials | an **additive** tower | transfers *as an attack*, in its multiplicative form — this is KKH |

Every positive result in the table needs either randomness of the domain or freedom to change the
code. **The prize has neither**, and that is the whole difficulty, stated structurally.

## 6. The same story in the geometry

In syndrome space `𝔽^L`, `B` counts directions of a 2-plane `P` lying in the sparse cone
`𝒮 = ⋃_{|T|=t} V_T`, `V_T = ⟨h_x : x ∈ T⟩`, excluding `T` with `P ⊂ V_T` (Round 13 P-L1, Round 15
(★₂)). The tower shows up as a **sub-arrangement**: the `T` that are unions of cosets of `μ_m`
number `C(s, s−r) = C(s,r)` against `C(n,t)` in total — exponentially thinner — yet they catch
exponentially *more* of the plane, because they are not in general position: they are the pullback
of the whole length-`s` arrangement, sitting inside `𝔽^L` as a linear section of dimension
`L/m`. **The cone of a smooth-domain code contains a linearly embedded copy of the cone of every
shorter smooth-domain code at the same rate**, and the density of a cone rises as its ambient
shrinks. In the locator form (Round 15 §5.3, `Λ | X^n − 1` with `Λ` in the kernel of a Hankel
pencil), the same statement reads: **the divisors of `X^n−1` that are polynomials in `X^m` are the
divisors of `X^s−1` pulled back** — the multiplicative-tower analogue of sparsity.

## 7. What must now be proved, and where the knife-edge is

The safe half is no longer a concentration statement outside rate 1/2 (at the corrected radii the
floor is `2^{−187371}`…`2^{−160619}`). It is a **completeness statement**:

> **(★₃)** At surplus `σ`, no pair beats `max_{m ≥ σ} C(n/m, k/m+1)` by more than the allowance.

Two concrete sub-questions, both registered for Round 17:

1. **Does anything interpolate the tower's granularity?** A hybrid witness — `a` cosets of `μ_m`
   plus `c` free points, `am + c = t` — would fill the gaps between powers of two. If such a family
   exists with a count above `C(n/m,k/m+1)`, then **rate 1/2 falls too** (its 17-coordinate margin
   is precisely the granularity discount) and all four rates become tower-governed. If it provably
   does not, the corrected table of Round 16 is the answer to the MCA challenge's upper side.
   *Note:* within the KKH shape the count is **rigid** — the numerator `x^{rm} + λ − q(x)(x^m−ζ)`
   is monic of degree `rm`, so it must *equal* `v_S(x^m)`; there is no slack to exploit, and any
   interpolation needs a genuinely different shape.
2. **Is `Floor(n/m,k/m,σ/m)` maximal over all mechanisms?** Verified in miniature (`part B`,
   `q=97, n=16, k=4`): measured `max B` versus `max(floor, coset)` at surplus `2,3,4,5` gives
   `58` vs `55.5` (saturating floor `q(1−e^{−μ})`), `4` vs `3`, `6` vs `6` (`= C(4,2)`, attained by
   the KKH pair — the Lemma-3 factor `½` is a bound, not the count), and `0` vs `0`. The model
   tracks the measurement at every surplus, with the binding mechanism switching from floor to
   coset exactly where the formula says it should.

## 8. Fences

The pullback theorem and the fibre-rigidity converse are proved above; the monotonicity is verified
on 36 pairs at `q = 97`, `n ∈ {8,16}` — an identity check on those pairs, not a proof of the
lifted-exclusion clause in general (the KKH construction avoids that gap by exhibiting a partner
`u₁` that is provably far). `η_GV = H₂(δ)/b + λ/(nb)` reproduces the banked `s*` at all four rates
by ceiling; it omits the Stirling term (`≈10` bits, `<0.05` coordinates). `η_KKH = H₂(ρ)/(b−λ)` is
the continuum value; the usable value is the largest power of two `m | k` with
`C(n/m,k/m+1) ≥ 2^{b−λ}`, and the two differ by the granularity factors quoted. The identification
of `r_E` with our floor is an identity of the leading terms, checked numerically, not a claim
about the literature's constants. `part B` is a bounded adversarial search at one small cell: its
`max B` values are **lower** bounds. **The prize is not proved.** `HANDOFF.md` untouched per
instruction.
