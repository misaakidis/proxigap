# KYBER’S LATTICE VS OURS, AND THE COPRIME ORBIT
**2026-08-13.** Follow-up: how is the Kyber lattice different, and does it live
in our domain (e.g. the coprime / odd indices)? Not a cryptanalysis. Identification
only. Prior: `pq_crystals_connections.md`, `ORCH_freezing` §1 (odd = coprime),
`THEOREM_B` (negacyclic ideal).

---

## 0. Two lattices in one cyclotomic field

Same number field: power-of-two cyclotomic `ℚ(ζ_{2N})`. Different `ℤ`-lattices
and different moduli.

| | **ours** (proximity / MCA) | **Kyber / ML-KEM** |
|---|---|---|
| ring polynomial | `x^n − 1` (full `μ_n`) | `x^N + 1 = Φ_{2N}` (primitive `2N`-th roots only) |
| ambient | `𝔽_p^n`, coordinates indexed by `μ_n` | module `R_q^k`, `R = ℤ[x]/(x^N+1)`, `k=2,3,4` |
| matrix | `h × n` Vandermonde on `μ_n` | random `A ∈ R_q^{k×k}` (public) |
| short vectors | `{0,1}` (or `{−1,0,1}`) of Hamming weight `j` in `ker H_h` | CBD coefficients in `{−η,…,η}^N` per polynomial (`η=2` or `3`) |
| metric | Hamming / Boolean kernel | Euclidean / `ℓ_∞` on coefficients |
| problem | count / exist 0-1 in a fixed fibre `Φ_h=0` | search/decision **Module-LWE** (and Module-SIS) |
| splitting | prize: `n \| p−1`, residue degree `f=1` | `q=3329`, `v₂(q−1)=8<9`, **`f=2`** |
| unique-SVP | no (crystal sublattice) | not Kyber’s problem either (approx-SVP / LWE) |

The shared field is identity (`pq_crystals_connections`). The cryptographic
lattice is not the Vandermonde kernel.

---

## 1. Where “the coprime” sits

For `n=2^b`, `gcd(k,n)=1` iff `k` is **odd**. Those indices are a Galois orbit
(`rowEnergy_coprime`) and a geometric subset of the torus:

```text
    { ζ^k : k odd }  =  primitive n-th roots  =  roots of Φ_n = x^{n/2}+1.
```

That is Kyber’s evaluation support: `x^N+1` is the **negacyclic / odd / coprime**
factor of `x^{2N}−1`, not the full cyclic group we evaluate RS on.

```text
    x^{2N} − 1  =  (x^N − 1)(x^N + 1)
                 =  (full μ_{2N}, including the subgroup tower)
                    × (coprime orbit, Φ_{2N}).
```

So: **the Kyber ring lives on our coprime orbit, as a domain.** It does not live
there as our SIS instance.

- Our code crystal: functions on **all** of `μ_n`, consecutive power sums
  `p_1,…,p_h` (a band of **low** frequencies, including even rows).
- Kyber: polynomials modulo `Φ_{2N}`, i.e. the regular representation of the
  coprime orbit, with **coefficient** shortness, not spectral vanishing on a
  band.

Odd modes of a configuration on full `μ_n` *are* the coprime rows
(`ORCH_freezing`: every sporadic moves an odd mode). That is a statement about
*our* vectors’ Fourier transform, not about Kyber secrets.

---

## 2. Kyber still does not sit in `𝔽_q` on that orbit

Even as a domain, Kyber’s coprime orbit is **not** a subset of `𝔽_{3329}^×`.

Needs `μ_512 ⊂ 𝔽_q^×` for linear factors of `x^{256}+1`. Has only `μ_256`.
The primitive 512-th roots live in `𝔽_{q^2}`: 128 quadratics, residue degree
`f=2` (incomplete NTT). Our prize domain is the opposite choice: `f=1`, every
root in the prime field.

Dilithium (`q=8380417`, `v₂=13`) and Falcon (`q=12289`, `v₂=12`) **do** put the
coprime orbit inside `𝔽_q`. Those are `f=1` crystals on `x^N+1`. Still module
lattices with CBD secrets, not Vandermonde 0-1 kernels.

---

## 3. Why the lattices are not interchangeable

1. **Cyclic vs negacyclic.** Fold `x↦x²` on `μ_n` preserves the group. On
   `x^N+1` the NTT is still radix-2, but the underlying group of points is not
   `μ_N`; it is the odd coset of `μ_{2N}`. Our Proposition G / U′ / mixed
   trichotomy is written for `x^n−1` and the involution `α↦−α` *inside* the
   rotation group. Kyber’s ring already quotiented by that half-turn (it is
   the odd part). Mixed, as we named it, is a phenomenon of the *full* torus.

2. **Hamming 0-1 vs coefficient `ℓ_2`.** A Kyber short vector is dense in
   Hamming weight (almost every coefficient nonzero, just small). Our shorts
   are sparse indicators. Gaussian heuristic, BKZ, and quantum sieving target
   the first; crystal / mixed target the second.

3. **Module rank.** Kyber is `R^k` with `k≥2` and a *random* `A`. Ours is a
   *fixed* Vandermonde, rank-1 over the group algebra (one copy of the cyclic
   code). Random module vs structured RS dual.

4. **Error geometry.** LWE error is additive CBD. Our “error” is a subset of
   `μ_n` whose moments vanish. ELOS/Peikert weak Ring-LWE instances are
   splitting/error defects of *their* hypotheses, not our exceptional primes
   (`pq_crystals_connections` §2: 3329 is inert at the `n=32` census).

5. **What “short” means for SVP.** Kyber hardness is approximate-SVP /
   Module-SIS in a q-ary **module** lattice of rank `kN`. Ours is exact 0-1
   SIS in rank `n` with a Vandermonde kernel. Crystal extras in `ℤ[ζ_n]`
   (units, Stickelberger) are coefficient-short in the Minkowski embedding;
   they are our Theorem A when read as functions on `μ_n`. Finding them does
   not decode Kyber, and Kyber’s decoder does not list our mixed locators.

---

## 4. The one honest overlap

Theorem B already says the *counting* form of our residual is lattice points of
an ideal of `ℤ[x]/(x^{n/2}+1)` in a `{−1,0,1}` box — **NTRU/Ring-LWE shape**,
negacyclic, i.e. on the coprime factor. That is the same *ring* as Kyber, used
as a **bound** on our 0-1 kernel after folding out the even part, not as
Module-LWE.

So: the coprime/negacyclic orbit is a **subdomain** of our torus and the
**home ring** of Kyber. The Kyber lattice is a random module over that ring
with small coefficients. Our lattice is the Vandermonde kernel on the full
(or folded) group with 0-1 coordinates. Same cyclotomic, different lattice.
