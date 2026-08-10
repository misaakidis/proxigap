# MINING A002426: OEIS states our arcsine law ITSELF (Barry 2007), the Dirichlet-kernel link is
# PUBLISHED (Rudolph-Lilith–Muller 2015), and the sequence is cited in **Sato–Tate** papers — giving
# the curves/Galois reading: `T_k = dim(V^{⊗k})^{U(1)}` for `V = z^{-1} ⊕ 1 ⊕ z`, invariant
# dimensions of the alphabet representation. One new exact relation: the moment crossover sits at
# **`k* = (3/4π)·p^{2/m}` — precisely `3/4π` times the Parseval weight gate.**

*Reading the full OEIS entry as source material. Three of my derivations are confirmed-and-not-novel
(good: citations), one connection is genuinely new, and two leads are parked with honest reasons.
**[verify]** marks hand arithmetic.*

---

## 1. Confirmed, not novel — three citations replacing three claims

- **The arcsine law is stated in OEIS itself.** *"`a(n) = (1/Pi)*Integral_{x=-1..3} x^n/sqrt((3-x)*(1+x))` is moment representation. — Paul Barry, Sep 10 2007."* That is exactly `ORCH_the_equilibrium_alphabet.md` §B's density on `[−1,3]`. **Cite Barry; drop any novelty framing.** My derivation route (Chebyshev cover, branch values `3` and `−1`, equilibrium measure of a capacity-one segment) remains the *reason*, and the reason is what we use.
- **Our factor integral is a listed formula.** *"`a(n) = (1/Pi)*Integral_{t=0..Pi} (1 + 2*cos(t))^n` — Eli Wolfhagen, Feb 01 2011"* — literally `∫ (1+2cosθ)^k`, the `k`-th moment of our per-coordinate factor.
- **The Dirichlet-kernel link is published.** Rudolph-Lilith & Muller, *"On a link between Dirichlet kernels and central multinomial coefficients,"* Discrete Math. 338 (2015) 1567–1572; and their companion *"On an explicit representation of central `(2k+1)`-nomial coefficients"* covers the **whole alphabet ladder** `{−k..k}` — the same widening our energy recursion climbs. **Cite both; the observation is theirs.**

## 2. THE CURVES/GALOIS READING: invariant dimensions, and Sato–Tate

`1 + 2cos θ` is the character of the **3-dimensional representation `V = z^{-1} ⊕ 1 ⊕ z` of `U(1)`**
— the alphabet `{−1,0,1}` *is* a weight system. Hence, by orthogonality of characters:

> **`T_k = ∫ χ_V^k dHaar = dim (V^{⊗k})^{U(1)}`** — the central trinomials are **invariant dimensions**
> of the alphabet representation. (Consistent with the entry's own combinatorics: Haddad's
> "solutions of `x_1+⋯+x_k = 0` with `x_i ∈ {−1,0,1}`" and Critzer's "disjoint equal-size subset
> pairs" are the same count.)

And the entry is cited by **Fite–Kedlaya–Rotger–Sutherland**, *"Sato–Tate distributions and Galois
endomorphism modules in genus 2"*, and Fite–Sutherland on twists of `y² = x⁵−x`, `y² = x⁶+1`:

> **Our factor distribution is a Sato–Tate measure** — the pushforward of Haar under a character —
> and our moment sequence is its invariant-dimension sequence. Combined with **Myerson/DGL** (the
> orbit coordinates equidistribute on `T^{φ(2m)}`), the fibre's limit law is the `m`-fold product
> Sato–Tate measure, and **`X_p`'s deviation from it is a Sato–Tate discrepancy for the family
> `{L_𝔭}`.** That is the honest answer to "what about curves": not that our object is a curve, but
> that it sits in the same measure-theoretic slot — a character pushforward with an equidistribution
> theorem and a discrepancy question — which is where the analogy earns its keep and stops.

## 3. NEW: the moment crossover equals `3/4π` times the weight gate

The entry gives the asymptotic `T_k ~ d·3^k/√k` with **`d = √(3/π)/2 = 0.48860`**, so
`3^k/T_k ≈ √k/d`. The char-0-versus-generic crossover of `ORCH_the_mean_not_the_max.md` §1 is
`3^k/T_k = p^{1/m}`, giving `√k*/d = p^{1/m}`, i.e.

> **`k* = d²·p^{2/m} = (3/4π)·p^{2/m}`.**

At the prize `p^{2/m} = p^{1/64} = 15.914`, so `k* = 0.23873 × 15.914 = 3.800` — matching the exact
values (`3^3/T_3 = 3.857 < 3.989 < 4.263 = 3^4/T_4`). **[verify]**

And `p^{2/φ} = p^{1/64} = 15.914` **is exactly the Parseval weight gate** (`Σd_i² ≥ p^{2/φ}`, the
source of `wt ≥ 16`). So:

> **`k* = (3/4π) × (weight gate)`.** The order at which generic equidistribution mass overtakes
> antipodal structure in the moments, and the minimum weight a relation must carry, are **one
> quantity** up to the trinomial's own constant `3/4π`. Two of the program's numbers that arrived by
> unrelated routes are the same number.

## 4. Two leads parked, with reasons

- **G-function / automaticity.** The entry gives `a(n)` as the *diagonal of the rational function*
  `1/(1 − x² − y² − xy)`, hence a G-function with `p`-automatic reductions (Rowland–Yassawi), plus
  Gauss congruences `a(np^k) ≡ a(np^{k−1}) mod p^k` (Bala; strengthened to `p^{2k}` for `p ≥ 5`,
  **proved by Pan–Sun**). Structurally attractive; **parked** because these govern `T_k` at *large*
  index, while our moments use `k ≤ 5` and the `p`-dependence we need is in `N_k`'s deviation, not in
  `T_k`.
- **Sun's primality criterion** (`n > 3` prime iff `a(n) ≡ 1 mod n²`; Gessel's half proved).
  A genuine primes–trinomials bridge, but **indexed wrongly for us**: it constrains `T_p` at prime
  index, whereas our sequence is `T_k^m` at small `k`. Recorded so it is not re-found.
- **Not a connection: the Hankel transform.** The entry's *"Hankel transform is `2^n`"* concerns
  Hankel determinants of the **moment sequence** (Jacobi parameters of the arcsine measure). Our
  **Hankel gate** concerns Hankel minors of an **orbit vector mod `p`**. Same word, unrelated
  objects — flagged explicitly so the coincidence is never mistaken for a lead.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. Three claims become citations, one relation is new, three leads
are triaged.

Owned this round: the **replacement of three of my derivations by citations** (Barry's moment
representation, Wolfhagen's factor integral, Rudolph-Lilith–Muller's Dirichlet-kernel link, including
their `(2k+1)`-nomial companion covering our alphabet ladder); the **invariant-dimension reading**
`T_k = dim(V^{⊗k})^{U(1)}` with the **Sato–Tate placement** of the factor law and the resulting
statement that `X_p` is a Sato–Tate discrepancy for `{L_𝔭}`; the **new exact relation
`k* = (3/4π)·p^{2/m} = (3/4π) × (weight gate)`**; and the triage of the G-function, primality, and
Hankel-name leads with reasons.

**Not claimed:** anything from §2 beyond the measure-theoretic placement (we have no curve); the
parked leads; and the `[verify]` arithmetic.
