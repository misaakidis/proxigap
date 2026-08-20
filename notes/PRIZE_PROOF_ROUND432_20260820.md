# PRIZE ROUND 432 — the axioms behind the chain: digits are derivatives, the census is a localization, accidents are cuspidal — and the pair law

**2026-08-20. Symbolic only.** A re-think of the chain's foundations toward a *necessary and
sufficient and non-vacuous* form, through four lenses (information theory, coding theory,
lattices, analytic continuation). One new proved lemma (§1 — the pair law, which advances the
kernel law at every `t`); the rest is organizing structure, tagged `[I]` (intuition/reframe) with
its `[P]` anchors named. Companion to R431.

---

## 1. The pair law `[P]` — and the Hessian-descent route to K1

From the move form `Φ_C(α) = α·e_{j−1}(T̂∖α)` (B34), delete two singles at once
(`S′ = T̂∖{α, α′}`, `E = e_{j−1}(S′)`, `F = e_{j−2}(S′)`):
`Φ_C(α) = α(E + α′F)`, `Φ_C(α′) = α′(E + αF)`, so the cross terms cancel **exactly**:

> **Pair law.** `Φ_C(α) + Φ_C(α′) ≡ (α + α′)·e_{j−1}(T̂∖{α, α′}) (mod 2)` — for *any* two
> singles, at *any* carry grade `t`.

Consequently, for any even kernel support `B` and **any** pairing `π` of `B`:

> `Σ_{c∈B} Φ_C(α_c) ≡ Σ_{pairs p∈π} (α_{p,1} + α_{p,2})·e_{j−1}(T̂∖p) (mod 2)`.

Each summand is (tree-distance unit `u^{lowbit(a−a′)}·unit`) × (a doubly-deleted invariant): the
kernel condition is an **Abel resummation along the derivative tower**, and B37's deep-pairing
phenomenon is now visible at every `t`, not just `t = 2`: a pair-supported kernel vector exists
iff `ord(α+α′) + ord(e_{j−1}(T̂∖pair)) ≥ h` — the pair must be 2-adically deep *or* the
doubly-deleted configuration must itself be nearly degenerate (= deeper structure). **Proposed K1
route ("Hessian descent"):** order `B`'s addresses by tree depth, pair greedily, and induct — each
step trades one pair for one deeper deleted invariant; the base is B34's `t = 1`. This is the
move calculus differentiating itself: gradient differences are second derivatives
(`e_{j−1}(S∖a) − e_{j−1}(S∖b) = (b−a)e_{j−2}(S∖{a,b})`, exact, char-free), and the whole tower
stays inside B33.

## 2. Digits are derivatives; the census is an equivariant localization `[I]`

Read B33 as a **Taylor expansion with `ε = 2`**: the gauge `T̂` is the base point, sign flips are
the tangent directions, `Φ_C` is the discrete **gradient** of the constraint `e_j` along them
(`|W| = 1`), the `|W| ≥ 2` terms are the higher jets, and `2 = 𝔮^h` makes the expansion 𝔮-adically
convergent — digit calculus *is* calculus, at the infinitesimal `2`.

Then the strata story is **Morse–Bott / equivariant localization**: the critical locus of `e_j` on
the sign-cube should be exactly the symmetry locus (global `−1` = the universal kernel B35; local
fold pairings = B37), and the census the chain is converging to is a localization formula

> `#bad ≈ Σ_{fixed loci F of the fold-tower symmetries} (enumerator of F) · 2^{−codim F} · (image factor)`

with K2's measured `2^{−2t}` as the localization weight and **K1 = nondegeneracy** (no critical
directions off the symmetry locus — precisely the kernel law). The digital theorem is the deepest
instance: mod `𝔮` the whole domain collapses to the *Frobenius-fixed point* (B1/B2), and B10 is
the fixed-point-count comparison. **The necessary-and-sufficient form of the final theorem is a
Burnside-complete identity, not a bound**: an equality over symmetry types, from which the attack
half (the biggest stratum exceeds the allowance past the cliff) and the safety half (the total
fits inside it in the band) are both read off. Non-vacuity is then structural: the identity's
leading stratum is the antipodal family, exactly realised (B15).

## 3. The product formula is the master axiom `[I; P instances]`

Every census object is an algebraic integer of `ℚ(ζ_n)`, and the **product formula** rations its
smallness across the three places. The chain's instances:

| place(s) | instance | chain id |
|---|---|---|
| polynomial case | a nonzero codeword cannot out-vanish its degree — the subtraction lemma | A6 |
| `𝔮` vs `∞` | digit termination `v_𝔮 ≤ log₂‖N‖` | SCO.NORTH |
| `𝔭` vs `∞` | the weight floor `w ≥ p^{2/d}`; one-vector-one-prime | C4 |
| `𝔮` vs `𝔭` | no purely digital `ε`-bound (𝔮 carries no `p`) | A18 |

This is the transcendence-theory template ("a nonzero integer has absolute value ≥ 1"): the open
kernel law asks how much `𝔮`-vanishing (structure) a ternary object can carry, K3 asks how much
`𝔭`-vanishing (accident) — the same question at two places, refereed by the archimedean size.

## 4. One summation identity; accidents are cuspidal `[I]`

The only summation device the vacuity theorems license is an identity — and the licensed
identities are **one identity**: Poisson summation = MacWilliams = the theta functional equation
(= the mechanism of analytic continuation à la Riemann/Hecke). Consequences:

- Block-1 (horizon) counting = an `𝔽₂` weight enumerator = MacWilliams (R431 §8): the *digit*
  place's summation.
- The `𝔭`-place count of ternary vectors in the ideal is a lattice-point sum: Poisson over `𝔭`
  with the ternary product test function reproduces R385's Weyl factorization `∏(1+2z\cosθ)`
  exactly. The **mean over primes is the Eisenstein part** — exact, computable, and *retired* for
  the instance (C5); the **per-prime deviation is a cusp coefficient**. That is the analytic
  reason C5/C17 are right: individual cusp coefficients are precisely what analytic methods
  cannot pin without RH-grade inputs, so per-instance certification is forced — "dirt is
  cuspidal" is C17's modular face.
- Honesty: plain theta coefficients of the rank-`h` ideal lattice overcount wildly (all vectors
  of a norm, not ternary ones); the ternary constraint forces the product test function, whose
  non-smoothness is exactly the pointwise-vs-mean gap. No shortcut hides here.

## 5. The information-theoretic reading `[I]`

- The budget `X ≤ A` is source-vs-allowance: the family's entropy `(n/2)H(ρ)` against `Q − E`
  bits. The prize's calibration `E = Q/2` (C11) is where source entropy meets the collapse
  ceiling — the challenge is posed at the balance point, and its answer is an error-exponent
  (reliability-function) question at fixed reliability, not a Shannon-capacity question; hence an
  integer grid answer with a Stirling-term margin (C9).
- **Signs are information**: each unpaired cell carries one bit; the kernel law says a bit is
  free only when a symmetry makes it redundant — *no free information off the symmetry locus*.
  K2's `2^{−2t}` is this conservation law measured. The antipodal stratum is the max-entropy
  family given the symmetry constraint — which is why the census target is its enumerator and why
  a lossy argument cannot suffice (B23): the extremal family saturates its entropy.

## 6. The axiom set a final chain should rest on `[I]`

- **AX1 (integrality).** The domain is torsion; all census objects live in `ℤ[ζ_n]`. *(Feeds the
  product formula, §3.)*
- **AX2 (chain ramification).** `n = 2^k` ⟺ the divisor lattice of `x^n−1` over `ℚ` is a chain ⟺
  one totally ramified prime above 2. *(Feeds shells B27, digits, fold = Frobenius; R1.)*
- **AX3 (calibration).** `ρ = 1/2`, `E = Q/2`: the fixed point of complement ⊗ fold, where the
  collapse binds and the band holds one length. *(Feeds A13, C9–C12.)*
- **AX4 (equivariance).** The dihedral × tower symmetries act on everything; census objects are
  equivariant. *(Feeds grain B7, image collapse, universal kernel B35.)*

Two mechanisms operate over the axioms: **differentiation** (the move calculus B33, §1–2) and
**summation** (the Poisson-class identity, §4). Two theorems remain to be proved inside them:
**nondegeneracy** (K1, the kernel law — a differentiation statement) and **the cusp evaluation at
the named prime** (K3 — a computation, provably not a theorem by C17). Everything else in the
chain is either an axiom's direct consequence or bookkeeping between the two mechanisms.

## 7. Owed

(i) Push the pair law through general even `B` (cross-pairing independence of `π` gives identities
among the doubly-deleted invariants — check these are the Plücker-type relations, not new
constraints); (ii) write the localization form of the census as a conjecture with exact weights
and check it at `n = 16` against the known counts when experiments resume; (iii) the Morse–Bott
framing suggests computing the "Hessian rank" `= rank{e_{j−2}(T̂∖pairs)}` — relate to B37's open
`q_{J−1} ≠ 0` case.

## Fences

§1 is proved (two-line algebra from B34, checked by direct expansion). §§2–6 are organizing
reframes: no census number changes, no open item closes; their value is that K1 acquires a
standard name (nondegeneracy of a critical locus), a concrete route (Hessian descent via the pair
law), and a clean reason why K3 cannot be theorem-ized (cusp coefficients). **The prize is not
proved.**
