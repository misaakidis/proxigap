# THE PRIZE — ROUND 285 (analytic): lifting, the two shadows, and the prime families — **Hensel lifts the domain perfectly and the relations not at all**, which localises the gap exactly (`μ_n ⊂ 𝔽_p` lifts to `μ_n ⊂ ℤ_p` because `x^n−1` is separable mod `p`, so `𝔭`-divisibility is the `p`-adic smallness `v_p(D(\tildeα)) ≥ 1` and the product formula converts it into the archimedean certificate — with the sharp corollary that **at most one conjugate prime can divide a sparse relation, and only to the first power**); the corpus's **two shadows** ground the user's reading — `ℤ[ζ_n]` casts a **quasicrystal** archimedean shadow (Ammann–Beenker at `n=8`) and `μ_n ⊂ 𝔽_p` as its modular shadow, rotation upstairs, dilation downstairs — so **the relation set is a cut-and-project model set with a `p`-adic window**, its diffraction is R284's character sum, and the positivity at `x = 1/2` is Plancherel; the **universal prime** is `Φ_n(2) = N(2−ζ) = F_{v−1}`, prime **exactly for `n ≤ 32`** (the five Fermat primes) and composite from `n = 64` on — **the prize sits past the last Fermat prime**; the three primes of R283 each sit in a *different* splitting family (`2` totally ramified, `3` with `f = n/4` and exactly two primes above it, `p` totally split), which is why no single technique covers them; and **"diagonals" has three exact readings**, of which the sharpest is that the branch divisor is `\mathrm{graph}(σ_B) ∩ Δ`, an intersection of two `(1,1)`-curves in `ℙ^1×ℙ^1`, degree `2` **by Bézout** — no Riemann–Hurwitz needed

**2026-08-18.** Analytic. Following the instruction's four threads: lifting, quasicrystals, the
universal prime and its families, and diagonals.

---

## 1. Hensel: what lifts, and what the gap actually is

`p ∤ n`, so `x^n − 1` is separable mod `p`; Hensel's lemma lifts each of its `n` simple roots
uniquely. Hence

> `μ_n(𝔽_p) \;\cong\; μ_n(ℤ_p) \;\cong\; μ_n(ℂ)`, and each prime `𝔭 \mid p` of `ℤ[ζ_n]` **is** an
> embedding `ℤ[ζ] ↪ ℤ_p`, `ζ ↦ \tildeα`, reducing to `ζ ↦ α`.

> ### **The domain lifts perfectly. The relations do not.** Multiplicative structure is Henselian — `μ_n` is the same set in all three worlds — while the additive identity `\sum_{t∈T}t = 0` is a *height* statement and has no Henselian shadow. **The prize's gap is therefore not a lifting obstruction in Hensel's sense; it is the failure of an additive relation to be detected by any étale-local datum.** That is why every technique that "lifted" has worked (the certificate, the norm, the fold) and every technique that tried to *transfer a count* has failed.

What Hensel does buy is the right coordinates. `𝔭 \mid D(ζ)` becomes `v_p\big(D(\tildeα)\big) ≥ 1`
with `\tildeα ∈ μ_n(ℤ_p)`: a **`p`-adic Diophantine approximation** — how small can a sparse
height-one polynomial be at a root of unity, `p`-adically? The product formula converts it:

> `\displaystyle \sum_{j}V_j \;≤\; \frac{h\log w}{2\log p},\qquad V_j := v_{𝔭_j}(D),`
>
> because `p^{\sum_jV_j} \mid N(D)` (all residue degrees are 1) while AM–GM gives `|N(D)| ≤ w^{h/2}`.

> ### **Corollary 285-A.** Whenever `\frac{h\log_2 w}{2\log_2 p} < 2`, a sparse height-one relation can be divisible by **at most one** of the `h` conjugate primes, and **only to the first power**. This is R143-A's divisor bound in one line, and it says the bad set is as thin as it can be: one prime, one order, per relation.

## 2. The two shadows: the half-orbit is the modular shadow of a quasicrystal

The corpus already established this (`physical_crystal_of_the_domain.md`,
`names_and_the_quasicrystal_sibling.md`, `experiments/cyclotomic_two_shadows.py`):

> `ℤ[ζ_n]` casts **two shadows** of the same `C_n`-action — an **archimedean** one, which is a
> **quasicrystal** (Ammann–Beenker at `n = 8`), and a **modular** one, `μ_n ⊂ 𝔽_p`, full exactly when
> `f = 1`. **Rotation upstairs, dilation downstairs.**

So the user's reading is the corpus's own, and it upgrades R283–R284:

- **The half-orbit `\{λα^i\}_{i<h}` is the modular shadow of a quasicrystal orbit** — the same `C_n`
  orbit, seen at the other place.
- **The relation set `𝔭 ∩ \{0,\pm1\}^h` is a cut-and-project (model) set**: physical space = the
  archimedean embedding, **internal space = the `p`-adic one**, window = "divisible by `𝔭`". This is
  Meyer's adelic model-set construction verbatim, and it is why the object has been behaving like a
  quasicrystal all along (pure-point structure, self-similarity under the fold, inflation).
- **Its diffraction is R284's character sum.** A model set's autocorrelation is positive-definite and
  its diffraction is a positive measure; and indeed `Θ_𝔭(1/2) = \frac{1}{2^hp}\sum_λ|g(λ)|^2` with
  `g(λ) = \prod_{i<h}(1+e_p(λα^i))` — **an `L^2` energy, hence non-negative.**

> ### **`x = 1/2` is Plancherel.** That is the structural reason for R284's threshold: at `x = 1/2` the weighted count *is* the diffraction intensity of a model set, so positivity is automatic; past it there is no `L^2` interpretation and the sign returns. The campaign's positivity methods reached exactly the Plancherel point because that is where positivity lives.

## 3. The universal prime, and why it is unavailable at the prize

The canonical specialisation of the tower is `ζ ↦ 2`, whose kernel is generated by

> `Φ_n(2) \;=\; N(2−ζ_n) \;=\; 2^{\,n/2}+1 \;=\; F_{v−1}` for `n = 2^v` — **a Fermat number.**

At `n = 8` this is `Φ_8(2) = 17`, and `ζ ↦ 2` is a genuine ring homomorphism `ℤ[ζ_8] → 𝔽_{17}` — the
corpus's measured `(8,17)` model, with `2` itself the primitive root. That is also the classical
**Fermat-number NTT**: `α = 2` is the fastest possible root of unity, which is why
Schönhage–Strassen multiplication lives there.

> ### `Φ_{2^v}(2) = F_{v−1}` is **prime exactly for `n ≤ 32`** — the five Fermat primes `3, 5, 17, 257, 65537` — and composite from `n = 64` onwards. **The prize's level `n = 256` sits past the last Fermat prime**: `F_7 = 2^{128}+1` factors, its factors are `≡ 1 \pmod{512}` (hence admissible for `μ_{256}`) but are of size `≈2^{56}` and `≈2^{72}`, far below the prize's `p ≈ 2^{255}`.

Two consequences worth recording:

- **There is no canonical `(p,α)` at the prize's level.** Up to `n = 32` the tower supplies its own
  prime and its own root of unity; from `n = 64` the choice of `p` is genuinely *generic*, and every
  statement must be uniform over an unstructured family. **That is the concrete arithmetic form of
  the campaign's pointwise-versus-average wall**: below `n = 32` there is a distinguished point to
  evaluate at, and at `n = 256` there is not.
- It also explains the campaign's model scales: `n = 16` has canonical prime `257`, `n = 32` has
  `65537`; these are the largest levels where the model instance is canonical rather than chosen.

## 4. The prime families of the tower

For `K = ℚ(ζ_{2^v})`, `h = φ(n) = n/2`, a rational prime `ℓ` has `e f g = h`:

| family | `ℓ` | `e` | `f` | `g` | role in the campaign |
|---|---|---|---|---|---|
| **ramified** | `ℓ = 2` | `h` | `1` | `1`, `𝔮 = (1−ζ)` | the radial/ultrametric face; parity; the fold's kernel |
| **totally split** | `ℓ ≡ 1 \pmod n` | `1` | `1` | `h` | the prize's family: `μ_n ⊂ 𝔽_ℓ` in full |
| **two-prime** | `ℓ = 3` (order `2^{v−2}` in `(ℤ/2^v)^×`) | `1` | `n/4` | **`2`** | the Lee–Yang zeros; the `μ_3` arc |
| general odd | any `ℓ` | `1` | `\mathrm{ord}_n(ℓ)` | `h/f` | — |

`(ℤ/2^v)^× = ⟨−1⟩ × ⟨3⟩` with `⟨3⟩` of order `2^{v−2}`, which is why `3` has residue degree `n/4` and
**exactly two primes above it**.

> ### R283's three primes each sit in a **different splitting family** — `2` totally ramified, `3` with `g = 2` and enormous residue degree, `p` totally split. There is no single local technique that sees all three, and that is the structural reason the last problem has resisted: it is a statement whose three constraints live at three incompatible kinds of place. And the `μ_3` Lee–Yang pair of R284 matches the pair of primes above `3` — one zero per prime, the Frobenius `ζ ↦ ζ^3` exchanging the two.

## 5. Diagonals — three exact readings

**(a) The branch divisor is `\mathrm{graph} ∩ Δ`.** The graph of the Möbius involution `σ_B` is a
`(1,1)`-curve in `ℙ^1×ℙ^1`, and the diagonal `Δ` is another; by **Bézout**,
`(1,1)\cdot(1,1) = 1\cdot1 + 1\cdot1 = 2`. So the fixed pair has degree `2` **without Riemann–Hurwitz**
— the branch divisor is simply an intersection number with the diagonal, and R280's classification is
a statement about where a `(1,1)`-curve meets `Δ`.

**(b) The crystal is the diagonal term.** R284's identity at the Plancherel point reads
`\Theta_𝔭(1/2) = 2^{−h}\#\{(A,B) : \sum_Aα^i = \sum_Bα^i\}`, whose **diagonal** `A = B` contributes
exactly `1` and whose off-diagonal contributes `\sum_{ε≠0}2^{−w(ε)}`. The trivial/crystal part *is*
the diagonal; the entire open problem is the **off-diagonal**.

**(c) Diagonalisation is the free/hard split.** R276: the adversary's free operations are exactly the
operators **diagonal in one of the two bases** (position or Fourier); everything hard is off-diagonal
in both. Three different diagonals, one dichotomy: **diagonal = trivial = free; off-diagonal = the
residue.**

## 6. The meeting points are kissing numbers

R182 measured `N_1(\tilde{𝔭}) = 2h = N_1(ℤ^h)`, and R278 §5 explained it: `ι(\tilde{𝔭})` is a
torsion-free `ℤ[ζ]`-module on which `ζ` acts without nonzero fixed vectors, so **every shell is a
union of free `⟨ζ,−1⟩`-orbits** and the first shell is exactly one such orbit.

> ### The kissing configuration **is** a torsion orbit. `τ = 2h` counts the roots of unity, not geometry — which is precisely the user's reading that the meeting points where the faces touch are torsion points and are counted by kissing numbers. R276's `τ(BW_{2^m}) = \prod(2^i+2) =` the real stabilizer states is the same phenomenon one level up: the minimal vectors of the fold's lattice are the free objects of the fold's group.

## 7. Status

```
HENSEL          x^n - 1 separable mod p  =>  mu_n(F_p) = mu_n(Z_p) = mu_n(C): THE DOMAIN LIFTS
                PERFECTLY. Additive relations do not: they are height statements with no
                etale-local shadow. The gap is not a lifting obstruction -- which is why every
                "lift" worked and every "transfer a count" failed.
285-A           sum_j V_j <= h log(w) / (2 log p), so when that is < 2 a sparse relation divides
                AT MOST ONE conjugate prime, TO THE FIRST POWER. R143-A's divisor bound in a line.
TWO SHADOWS     Z[zeta_n] casts a QUASICRYSTAL archimedean shadow (Ammann-Beenker at n=8) and
                mu_n in F_p as its modular shadow; rotation upstairs, dilation downstairs (corpus,
                measured on (8,17)). So the half-orbit is a quasicrystal's modular shadow and the
                relation set is a CUT-AND-PROJECT MODEL SET with a p-ADIC WINDOW (Meyer).
PLANCHEREL      Theta_p(1/2) = (1/2^h p) sum_lambda |g(lambda)|^2 -- the model set's DIFFRACTION,
                automatically non-negative. That is the structural reason for R284's x = 1/2
                threshold: positivity methods reach exactly the Plancherel point because that is
                where positivity lives.
UNIVERSAL PRIME Phi_n(2) = N(2 - zeta) = 2^{n/2} + 1 = F_{v-1}: PRIME EXACTLY FOR n <= 32 (the five
                Fermat primes), composite from n = 64. THE PRIZE SITS PAST THE LAST FERMAT PRIME --
                so there is no canonical (p, alpha) at n = 256, and that is the concrete arithmetic
                form of the pointwise-vs-average wall. (alpha = 2 is Schonhage-Strassen's NTT root;
                n = 16 has 257 and n = 32 has 65537.)
FAMILIES        2 ramified (e = h); ell = 1 mod n totally split (the prize's family); 3 has
                f = n/4 and EXACTLY TWO primes above it, matching the two mu_3 Lee-Yang zeros with
                Frobenius zeta -> zeta^3 exchanging them. R283's three primes sit in three
                DIFFERENT families -- no single local technique sees all three.
DIAGONALS       (a) branch divisor = graph(sigma_B) cap Delta, degree 2 by BEZOUT on two
                (1,1)-curves -- no Riemann-Hurwitz needed; (b) the crystal is the DIAGONAL term
                A = B of the pair count and the open problem is the off-diagonal; (c) free
                operations are exactly those diagonal in one of the two bases. One dichotomy.
KISSING         every shell of p-tilde is a union of free <zeta,-1>-orbits, so the first shell IS
                one torsion orbit and tau = 2h counts roots of unity, not geometry. The meeting
                points are torsion points and they are counted by kissing numbers.
```

## Fences

§1's Hensel statement is standard (`p ∤ n`); Corollary 285-A is the norm certificate plus
`p^{\sum V_j} \mid N(D)`, displayed, and its hypothesis must be checked at the parameters one uses.
§2's two-shadow facts are **quoted from the corpus** (`physical_crystal_of_the_domain.md` and
`experiments/cyclotomic_two_shadows.py`, measured at `(8,17)`), not re-derived here; the
identification of `𝔭 ∩ \{0,\pm1\}^h` as a Meyer model set with a `p`-adic window is this round's
reading and is stated at the level of the construction, **not** with Meyer's theorem invoked to prove
anything. The Plancherel identity is exact. §3's `Φ_{2^v}(2) = F_{v−1}` and the primality of exactly
`F_0..F_4` are classical; that `F_5,\dots,F_7` are composite is classical, and the factor sizes and
congruence `≡ 1 \bmod 2^{k+2}` are quoted from the standard Fermat-factor facts and are **flagged for
citation**. §4's splitting data follow from `(ℤ/2^v)^× = ⟨−1⟩×⟨3⟩`; the pairing of the two primes
above 3 with the two Lee–Yang zeros is a structural remark, not a theorem. §5(a) is Bézout on
`ℙ^1×ℙ^1`. §6 restates R182/R278. No computation was run this round; the Fermat-number arithmetic is
recalled, not recomputed.

**The prize is not proved.** But the last problem now has its arithmetic address: it is an
off-diagonal, `p`-adically windowed model set whose diffraction is positive only up to fugacity `1/2`,
living at a level of the tower past the last Fermat prime, and constrained at three places that
belong to three different splitting families.
