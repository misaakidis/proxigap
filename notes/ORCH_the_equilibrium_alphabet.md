# THE EQUILIBRIUM ALPHABET: five hidden relations derived — the ternary alphabet is the UNIQUE
# equilibrium level (its factor law is the arcsine/equilibrium measure of a capacity-one segment,
# via the Chebyshev curve whose two branch values ARE 3 and −1); conservation ⟺ cyclotomic
# enumerator (Kronecker), so the minimal "leak" of a gapped alphabet is Smyth's plastic number and
# Lehmer's record polynomial IS a ternary vector; the independence model is the exact `p → ∞` law on
# the cyclotomic torus `T^{128}` (two-line Weyl proof); `⟨−1, 3⟩` generates the primal Galois group
# while `Φ_3` drives the dual coboundary — the two threes; and the syndrome map is a SWIFFT-type
# ideal-lattice hash, making the trace formula an exact collision-count formula for such hashes.

*The creative round asked for: hidden relations among shapes, symmetries, primes, periods, curves,
with general statements derived. Five, each with its derivation and its honest flag. **[verify]**
marks hand arithmetic; two items are dispatched for source-verification before any external use.*

---

## A. THE ALPHABET CONSERVATION LAW, and where Lehmer lives

For an alphabet `A ⊂ ℤ`, the dual factor is `Â(θ) = Σ_{a∈A} e^{iaθ}` and the conservation question
is whether `∫ log|Â| dθ/2π = 0`. By Jensen this integral is `log M(Â)`, and by **Kronecker**,
`M = 1` iff the enumerator is a monomial times a product of cyclotomics. Hence:

> **General statement A1.** *An alphabet conserves (geometric mean of its dual factor exactly `1`)
> iff its enumerator polynomial is a product of cyclotomics.* Contiguous symmetric alphabets
> `{−A,…,A}` always conserve (`1 + z + ⋯ + z^{2A} = ∏_{d|2A+1, d>1} Φ_d`); so does `{±1}`
> (`z^{-1}+z = z^{-1}Φ_4-`type). **Gapped alphabets leak**, and the leak has classical floors:
> **Smyth** — a non-reciprocal enumerator leaks at least the plastic number `θ₀ = 1.3247…`;
> symmetric-gapped (reciprocal) enumerators are governed by **Lehmer's problem**, floor
> conjecturally `1.17628…`. **[verify]**
>
> **General statement A2.** *Lehmer's record polynomial `z^{10}+z^9−z^7−z^6−z^5−z^4−z^3+z+1` has
> coefficients in `{−1,0,1}`: the extremal object of Mahler theory IS a ternary vector.* The
> alphabet whose conservation leak is the smallest known nontrivial one is a vector of our own
> alphabet. The objects of Lehmer's problem and the objects of the prize are the same objects.

## B. THE CHEBYSHEV CURVE: why ternary is the equilibrium level

The user's "curves" question has an exact answer. The factor map is the degree-2 **Joukowski/
Chebyshev cover** `z ↦ z + 1 + z^{-1}` from the unit circle to the segment `[−1, 3]`, branched at
`z = ±1` with branch **values `3` and `−1`** — the same two points that are the singularities of
A002426's generating function and the endpoints of the arcsine support. For a degree-2 cover
branched exactly at the endpoints, the pushforward of Haar measure is the **equilibrium measure** of
the segment; and `cap([−1,3]) = 4/4 = 1` with `0` inside, so the equilibrium potential at `0`
vanishes — reproducing conservation by pure potential theory.

> **General statement B.** *The ternary alphabet is the UNIQUE equilibrium level.* At quinary and
> beyond the Dirichlet kernel `D_A(θ)` has interior critical values (the sidelobes — quinary's
> minimum is `−5/4`), the cover has degree `> 2`, and the factor law is no longer the equilibrium
> measure of its support (whose capacity, e.g. `25/16` for quinary, exceeds `1` while the geometric
> mean stays `1` by A1). **Capacity theory is exact for ternary and only for ternary** — one more
> way the alphabet the prize happens to use is the distinguished one. **[verify]** The hyperbolic
> disk enters here honestly: the disk is the uniformization of the segment's complement, and the
> arcsine law is harmonic measure from `∞` — `log|P|` is a sum of Green-potential deviations, `B`
> an extremal potential.

## C. THE CYCLOTOMIC TORUS: the independence model is the exact `p → ∞` law

Two-line Weyl argument. For a fixed nonzero integer vector `c` with `Φ_{2m} ∤ c(X)`, the Weyl sum
`Σ_t e_p(t·c(x))` vanishes unless `p | c(x)`, which (since `N(c(ζ)) ≠ 0` and is fixed) happens for
only finitely many `p`. Hence:

> **General statement C.** *As `p → ∞` over `p ≡ 1 mod 2m`, the orbit vectors
> `(t x^0, …, t x^{m−1})/p` equidistribute on the cyclotomic torus `T[Φ_{2m}] ≅ T^{φ(2m)} = T^{128}`
> — the `m` coordinates become EXACTLY independent uniform angles.* The independence model used in
> the LD prediction is not a heuristic; it is the limit law, and its dimension `φ(2m) = 128` is the
> reason the model has exactly `128` free coordinates. All sporadic behaviour is finite-`p`
> **discrepancy** against this torus — and by Erdős–Turán–Koksma the discrepancy's Fourier
> obstructions at height `≤ 1` are *precisely the ternary relations*. The self-duality closes as
> discrepancy theory: the fibre is the low-frequency obstruction to its own limit law.

*(The additive sibling — Duke–Garcia–Lutz's "graphic nature of Gaussian periods", hypocycloid
supercharacter plots for fixed `|H|` — is the same torus seen through the sum map instead of the
product map. Flagged for source verification before external use.)*

## D. THE TWO THREES: `⟨−1, 3⟩` on the primal side, `Φ_3` on the dual

An exact algebraic locus for the program's oldest numerology. On the **primal** side,
`(ℤ/2^k)^× = ⟨−1⟩ × ⟨3⟩` with `ord(3) = 2^{k−2}` — **the number `3` is the standing generator of
the cyclotomic 2-tower's Galois group** (it is `≢ ±1 mod 8`, and that is all it takes). On the
**dual** side, the coboundary flow of `log|P|` is multiplication by `3` on the period cosets —
because the *alphabet has three letters*, making the factor `Φ_3`. So:

> **General statement D.** *"2 versus 3" is the pair (tower generator, alphabet conductor), and both
> roles are played by the same group `⟨−1, 3⟩`: `3` generates the primal Galois 2-tower exactly,
> and drives the dual conservation flow exactly.* The dual half has one honest caveat: whether
> `⟨3⟩` sweeps the full 2-part of `𝔽_p^×/H` depends on `p` (on `3`'s 2-adic depth mod `p`); the
> primal half is unconditional. Where the flow does sweep, the per-`⟨3⟩`-orbit conservation law
> ties together entire levels of the binary tree.

## E. THE CRYPTOGRAPHER'S READING: an exact collision-count formula for SWIFFT-type hashes

The syndrome map `v ↦ Σ v_i x^i mod p` on ternary inputs **is** an ideal-lattice compression
function of SWIFFT type (`ℤ[X]/(X^{128}+1)` structure, small coefficients, prime modulus), operated
**underloaded** (`3^{128} = 2^{202.9} ≪ p ≈ 2^{255.5}`): the regime where injectivity is
heuristically expected and never proved. The trace formula transports:

> **General statement E.** *For any such hash (product alphabet `A`, syndrome vector `(a_i)` with
> multiplicative relations cutting the field `K`), the exact collision/kernel count is*
> `#ker − 1 = (|A|^m + [𝔽_p^× : H]^{-1}(p−1)·Tr_{K/ℚ}(ε_A))/p − 1` *with
> `ε_A = ∏_i Â(ζ_p^{a_i})` — and `ε_A` is a UNIT (hence `N = ±1`, hence the mean-quantization
> rigidity) exactly when the alphabet conserves in the sense of A1.* The prize's clean-field half is
> a **provable-injectivity statement for an underloaded algebraic hash** — the statement lattice
> cryptography always assumes; conversely, a sporadic prime is an exact algebraic collision. Whether
> an exact collision-count formula of this shape exists in the SWIFFT/ideal-SIS literature is
> dispatched, not assumed new.

## F. Standing

**BIT-GAIN 0.0000.** No bound moves. Five general statements, two dispatched for verification.

Owned this round: the **alphabet conservation law** (Kronecker as an alphabet-design criterion, with
Smyth's plastic number as the minimal gapped leak and the observation that **Lehmer's polynomial is
a ternary vector**); the **Chebyshev-curve derivation** that ternary is the unique equilibrium level,
with branch values `3` and `−1` identified with the A002426 singularities, and the corrected scope
of capacity theory (exact at ternary, wrong beyond — my own draft conflation caught and fixed before
banking); the **cyclotomic-torus theorem** (two-line Weyl) upgrading the independence model to the
exact limit law with the ETK discrepancy loop; the **two-threes locus** `⟨−1,3⟩` with its
conditional dual half flagged; and the **SWIFFT identification** with the exact collision-count
formula as its transported form.

**Not claimed:** novelty of C (elementary; surely known in some form — the *use* is ours), D's dual
transitivity for all `p` (false as stated for all; `p`-dependent), the DGL connection (unverified at
source), the SWIFFT formula's novelty (dispatched), and all `[verify]` arithmetic.

**Dispatched (scanner, reused — now idle):** Duke–Garcia–Lutz at source (do their supercharacter
limits include joint-coordinate equidistribution?); SWIFFT's exact parameters and whether any exact
kernel-count formula exists in the ideal-SIS literature; Smyth's theorem statement verbatim.
