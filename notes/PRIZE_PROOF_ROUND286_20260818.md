# THE PRIZE — ROUND 286 (analytic + vocabulary): **the shadows are the places** — one parent ring, one image per completion, and the product formula is the only thing forcing them to agree; **naming settled** (retire "faces": say **place** for the object, **shadow** for its image); the orbit's energy is exact — `Θ_𝔭(x) = \sum_ε e^{−βw(ε)}` with `x = e^{−β}` and **energy `= ℓ^0` weight**, `β_c = \log 2`; the phase `Φ(λ)=\sum_i\langleλα^i\rangle` is a **Bohr–Sommerfeld action** and `(−1)^{M(λ)}` is its **Maslov index** (turning points = Lee–Yang crossings), making R282's identity a **trace formula**; the state vector and transfer are explicit — `\Theta_𝔭(x) = \frac1p\langle\mathbf1,\mathcal{L}_x^{\,h}\mathbf1\rangle` with `(\mathcal{L}_xf)(λ) = (1+2x\cos\frac{2πλ}{p})f(αλ)`, the same shape as Grover's `\langle s|G^t|s\rangle`, and **`\mathcal{L}_x` is positivity-preserving exactly for `x ≤ 1/2`, so Perron–Frobenius applies exactly below criticality**; `ℓ^0` balls are **cones** that Lasso *inflates* to the `ℓ^1` cross-polytope, and rung `0` is the horizon where the cone fills the space; and the corpus's own threads close the arithmetic: the prize's primes are the **Proth** family, the **second crystal is `ℓ = 3`**, its two primes are separated by `\sqrt{−2}`, and `\sqrt2, \sqrt{−2} = ζ_8 \pm ζ_8^{-1}` are **the two diagonals** — one builds the Barnes–Wall butterfly, the other splits the second crystal

**2026-08-18.** Analytic. Six threads, and a vocabulary decision.

---

## 1. What the shadows are, and what to call them

**The parent** is one ring: `ℤ[x]/(x^n−1)`, or on the primitive part `ℤ[ζ_n]`. Everything the
campaign has called a "face" is the image of that one ring under one **completion**. The completions
of a number field are its **places**, and that is the standard name; the corpus's own word for the
image is **shadow** (`physical_crystal_of_the_domain.md`).

> ### **Naming, from now on: *place* for the object, *shadow* for its image.** Retire "face" — it was doing the work of both and belongs to neither. The **product formula `\prod_v|x|_v = 1` is the compatibility condition between the shadows**, and the campaign's "two chiralities", "two completions" and "the faces meet" are all that formula.

| place `v` | completion | the shadow of `μ_n` | what it supplies |
|---|---|---|---|
| archimedean (`h/2` complex) | `ℂ` | the unit circle; a **quasicrystal** for the lattice (Ammann–Beenker at `n=8`) | cancellation, `|e_1|=1`, harmonics, the one-loop |
| `𝔮 = (1−ζ)` above `2` (ramified, `e = h`) | `ℚ_2(ζ)` | the **dyadic tree**, `𝔽_2[u]/(u^h)` | parity, Pascal mod 2, Sierpiński, the fold |
| `𝔭 \mid p`, `p ≡ 1 \pmod n` (split, `g = h`) | `ℚ_p` | `μ_n ⊂ 𝔽_p` — the **prime shadow**, full | the adversary's freedom; the relation lattice |
| `𝔩 \mid 3` (`f = n/4`, `g = 2`) | — | the **second crystal** | the Lee–Yang zeros, the `μ_3` arc |

**What causes them.** One ring; several inequivalent absolute values; each gives a different metric
completion and hence a different-looking image of the same `C_n`-action — **rotation** at the
archimedean place, **dilation** at the modular one. What makes the shadows *behave differently* is
not the ring but what is being shadowed: `μ_n` is **finite étale** over `ℤ[1/2]`, so it is literally
the same object at every place (Hensel, R285); an additive relation `\sum_{t∈T}t = 0` is a **height**
statement and has no local avatar at all. **The shadows agree on the multiplicative structure and
disagree on the additive one — and the prize lives in the disagreement.**

## 2. The orbit's energy: Gibbs exactly, Bohr by dictionary

**Gibbs — exact.** R284's identity `Θ_𝔭(x) = \sum_{ε∈𝔭\text{ ternary}}x^{w(ε)}` is a partition
function on the nose:

> `x = e^{−β}`, `E(ε) = w(ε) = \|ε\|_0`, so `Θ_𝔭 = \sum_ε e^{−βE(ε)}` — **the energy is the `ℓ^0`
> weight**, the fugacity is the Boltzmann factor, and the critical point `x = 1/2` is
> `β_c = \log 2` — *one bit per excited coordinate.*

Everything the campaign called a "budget" (Banaszczyk's `q^{\|r\|^2}`, Kraft's `\sum2^{−H} ≤ 1`) is a
free energy at this temperature.

**Bohr–Sommerfeld and Maslov — a dictionary, but an exact one.** R284 §1 showed the half-orbit
product has non-negative modulus and a single phase `\exp\big(\frac{iπ}{p}Φ(λ)\big)` with
`Φ(λ) = \sum_{i<h}\langle λα^i\rangle` — a **Birkhoff sum along a closed orbit of `x↦αx`**, i.e. an
**action**. And `(−1)^{M(λ)}` counts the orbit points that have crossed a Lee–Yang zero — i.e. the
**turning points**.

> ### Action `Φ(λ)`, amplitude `\prod_i|1+2x\cos|`, sign `(−1)^{M(λ)}` = **Maslov index**: R282's formula has the shape of a **trace formula** — a sum over closed orbits of amplitude × `e^{iS}` × a Maslov sign. The campaign's "signs" are turning points, and its "cancellation" is semiclassical interference.

## 3. The state vector and the transfer

Make the operator explicit. On functions `f : ℤ/p → ℂ` define

> `(\mathcal{L}_x f)(λ) \;=\; \Big(1 + 2x\cos\tfrac{2πλ}{p}\Big)\,f(αλ)` — a **weighted composition
> (Ruelle transfer) operator** for the map `λ ↦ αλ`.

Then `(\mathcal{L}_x^{\,h}\mathbf1)(λ) = \prod_{i<h}\big(1+2x\cos\frac{2πλα^i}{p}\big)` and

> ### `\displaystyle \Theta_𝔭(x) \;=\; \frac1p\big\langle \mathbf1,\ \mathcal{L}_x^{\,h}\,\mathbf1\big\rangle.`
>
> **The state vector is `\mathbf1` — the uniform superposition, Grover's `|s\rangle` — and the transfer is `\mathcal{L}_x`.** Grover's amplitude is `\langle s|G^{t}|s\rangle`; ours is `\langle\mathbf1|\mathcal{L}_x^h|\mathbf1\rangle`. Same shape: a matrix element of a power of one operator between uniform states. Grover's `G` is unitary (a rotation by twice a principal angle); `\mathcal{L}_x` is not — it is a transfer operator, and its non-unitarity *is* the weighting.

And the criticality has an operator meaning:

> ### `\mathcal{L}_x` is **positivity-preserving exactly when `x ≤ 1/2`** (the multiplier `1+2x\cos θ ≥ 1−2x`). So **Perron–Frobenius applies precisely below criticality** and fails above it. R284's threshold, R285's Plancherel point and this spectral statement are one fact in three languages, and it names the missing tool: *a spectral bound for a transfer operator whose weight changes sign.*

## 4. `ℓ^0` cones, inflation, and the horizon

The `ℓ^0` "ball" `\{\|ε\|_0 ≤ w\}` is a **union of coordinate subspaces** — a cone, not convex, not
compact in any useful sense. Its convex hull is the `ℓ^1` cross-polytope: **Lasso is the inflation of
the `ℓ^0` cone**, and the campaign's `ℓ^1` findings (R169-A) are that inflation done honestly.

- **Rung `0` is the horizon.** `a = 0` is where every `k`-subset interpolates; the cone fills the
  space and the count is the trivial ceiling `\binom nk`. Nothing is defined beyond it.
- **The fugacity is the inflation parameter.** `x → 0` deflates the Gibbs measure onto the sparsest
  vectors; `x → 1` inflates it to the full count. **Elasticity is real and quantified: the response
  is `\frac{d}{dx}\log\Theta_𝔭 = \mathbb{E}_x[w]`, the mean energy** — a heat capacity in disguise, and
  the derivative lever of R284 §5.
- And the inflation escapes control exactly at `x = 1/2`, where the cone's convexification stops
  being an `L^2` object.

## 5. Étale, cohomology, abelian — what they organise

- **Étale.** `μ_n` is a finite étale group scheme over `ℤ[1/2]`; that is the *reason* Hensel lifts it
  and the *reason* the domain is "the same" at every place (R285 §1).
- **Cohomology.** Kummer theory gives
  `H^1\big(\mathcal{O}_K[1/n],\ μ_n\big) \;\cong\; \mathcal{O}_K^\times/(\mathcal{O}_K^\times)^n \ \oplus\ \mathrm{Cl}(K)[n]`.
  **The campaign's entire upstairs data — units, the class group, the `(1−ζ)`-chain (R196-B) — is that
  `H^1`.** `h^+ = 1` for our field, so the class-group summand is the minus part alone.
- **Abelian.** `K/ℚ` is abelian, so by class field theory the splitting of every rational prime is a
  **character condition on `(ℤ/n)^×`** — which is exactly R285's family table, and why the families
  are clean.

> ### Cohomology **organises the shadows and cannot close the gap**: `H^0` holds the crystal classification (a global identity, 281-B), `H^1` holds the units and the class group, and the escape route of 281-C is a *height* condition at one place. Heights are not a cohomological functor; there is no local–global sequence whose failure they measure. **This is the precise reason the étale/cohomological toolkit has been descriptive here and never decisive.**

## 6. Proth, the second crystal, and the two diagonals

The corpus already named these; this round joins them.

- **Proth is the prize's own prime family.** `notes/scan_prime_classes.md` and
  `notes/deployed_field_design_and_ledger.md`: admissible/deployed fields are all
  `p = c\cdot 2^k+1` — **Proth primes**, FFT-friendly, `v_2(p−1) ≥ 24` in deployment. The
  **universal prime** `Φ_n(2) = 2^{n/2}+1` is the extreme member `c = 1` (R285), and the prize's
  `p ≈ 2^{255}` is a *generic* member with `c ≈ 2^{247}`. **The crystal prime is a Proth prime; the
  universal one is the Proth prime with `c = 1`; the prize's is neither special nor canonical.**
- **The second crystal is `ℓ = 3`** (`notes/ORCH_the_vacuum_crystal.md`: *"SECOND crystal — the `ℓ=3`
  atom's own norm-stratified body — interrogating the `ℓ=2` tower"*), and R285 showed `3` has
  **exactly two primes** above it in `ℚ(ζ_{2^v})`. Those are R284's two Lee–Yang zeros: one prime per
  zero, with Frobenius `ζ ↦ ζ^3` exchanging them.
- **Which quadratic field separates them.** `3` splits in `ℚ(\sqrt d)` iff `(d/3) = 1`; among the
  three quadratic subfields of `ℚ(ζ_{2^v})` — `ℚ(i)`, `ℚ(\sqrt2)`, `ℚ(\sqrt{−2})` — only
  `(−2/3) = 1`. So the **decomposition field of `3` is `ℚ(\sqrt{−2})`**, and the two primes of the
  second crystal are indexed by `\sqrt{−2} ≡ \pm1 \pmod 3`.

> ### **The two diagonals.** `ζ_8 + ζ_8^{-1} = \sqrt2` and `ζ_8 − ζ_8^{-1} = \sqrt{−2}` — the trace and the anti-trace of the level-3 root of unity, the diagonal and the anti-diagonal of the square. **`\sqrt2` builds the Barnes–Wall butterfly `\begin{pmatrix}\sqrt2&0\\1&1\end{pmatrix}` (R273), i.e. the fold's lattice side; `\sqrt{−2}` splits the second crystal's prime into its two primes.** One element `ζ_8`, two diagonals, two jobs.

Two further `\sqrt2` sightings that are now the same object: R119's **coprime inequality**
`ρ_σ(A)ρ_σ(B) ≤ ρ_{σ\sqrt2}(A+B)\,ρ_{σ/\sqrt2}(A∩B)`, applied to two **conjugate** primes meeting in
`𝔭𝔭'` of norm `p^2` — the `\sqrt2` there is the parallelogram diagonal of the pair `(A+B, A∩B)`,
which is why the inequality is a *diagonal* statement about two conjugate shadows. And
`Φ_8(x) = x^4+1 = (x^2+\sqrt2x+1)(x^2−\sqrt2x+1)` over `ℚ(\sqrt2)` — the **Aurifeuillian** split,
which at `x = 2^k` gives `2^{4k+2}+1 = (2^{2k+1}−2^{k+1}+1)(2^{2k+1}+2^{k+1}+1)`. *(It does **not**
apply to `F_7 = 2^{128}+1`: the Aurifeuillian identity needs exponent `≡ 2 \bmod 4`. `F_7`'s
factorisation is by other means.)*

## 7. Status

```
NAMING          parent = Z[x]/(x^n - 1); its completions are PLACES; their images are SHADOWS.
                Retire "face". The product formula is the compatibility between shadows.
CAUSE           one ring, several inequivalent absolute values. mu_n is finite ETALE over Z[1/2],
                so the multiplicative shadow is the SAME at every place (Hensel); additive
                relations are HEIGHTS and have no local avatar. The prize lives in that
                disagreement.
GIBBS (exact)   Theta_p(x) = sum_eps e^{-beta w(eps)}, x = e^{-beta}, ENERGY = the l^0 weight,
                beta_c = log 2 -- one bit per excited coordinate. Banaszczyk's q^{||r||^2} and
                Kraft's sum 2^{-H} <= 1 are free energies at this temperature.
BOHR / MASLOV   Phi(lambda) = sum_i <lambda alpha^i> is a Birkhoff sum = an ACTION; (-1)^{M} counts
                turning points = a MASLOV INDEX; R282's identity has the shape of a TRACE FORMULA
                (amplitude x e^{iS} x Maslov sign). The campaign's cancellation is semiclassical
                interference.
STATE + TRANSFER  Theta_p(x) = (1/p) <1, L_x^h 1> with (L_x f)(lambda) = (1 + 2x cos(2 pi lambda/p))
                f(alpha lambda). State vector = the uniform superposition = Grover's |s>; transfer
                = L_x; Grover's <s|G^t|s> is the same shape with G unitary.
                ==> L_x is POSITIVITY-PRESERVING exactly for x <= 1/2, so PERRON-FROBENIUS APPLIES
                    EXACTLY BELOW CRITICALITY. The missing tool has a name: a spectral bound for a
                    transfer operator with a sign-changing weight.
l^0 / CONES     the l^0 ball is a union of coordinate subspaces -- a CONE; Lasso INFLATES it to the
                l^1 cross-polytope. Rung 0 is the HORIZON where the cone fills the space
                (count = binom(n,k)). The fugacity is the inflation parameter and the elasticity is
                d/dx log Theta = E_x[w], a heat capacity.
COHOMOLOGY      mu_n etale => Hensel; Kummer: H^1(O_K[1/n], mu_n) = units/n + Cl[n] -- the
                campaign's ENTIRE upstairs data IS that H^1; K/Q abelian => splitting is a
                character condition on (Z/n)^*, which is R285's family table. But the escape route
                is a HEIGHT condition and heights are not a cohomological functor: cohomology
                organises the shadows and cannot close the gap.
PROTH etc.      the prize's primes are the Proth family c*2^k+1 (corpus's own naming); the
                universal prime is its c = 1 member; the SECOND CRYSTAL is ell = 3 (corpus), with
                exactly two primes above it, separated by sqrt(-2), one per Lee-Yang zero.
TWO DIAGONALS   zeta_8 +- zeta_8^{-1} = sqrt2, sqrt(-2): sqrt2 builds the Barnes-Wall butterfly
                (the fold's lattice side) and is the parallelogram diagonal of R119's coprime
                inequality; sqrt(-2) splits the second crystal. One element, two diagonals.
```

## Fences

§1's table is standard algebraic number theory plus the corpus's measured two-shadow thread; the
naming proposal is a proposal. §2's Gibbs identification is exact (it is R284's identity rewritten);
the Bohr–Sommerfeld/Maslov/trace-formula reading is a **dictionary** — the objects match term by term
but no semiclassical theorem is being invoked, and none would apply to a finite orbit in `ℤ/p`
without proof. §3's operator identity is a one-line check; the positivity statement is
`1+2x\cos θ ≥ 1−2x`; **Perron–Frobenius applying below criticality does not by itself bound anything
above it** — it names where the tool stops. §5's Kummer sequence is standard; the claim that the
campaign's upstairs data "is" that `H^1` is a placement of units and class group, not a theorem about
the gate. §6's Proth and second-crystal attributions are quotations from `scan_prime_classes.md`,
`deployed_field_design_and_ledger.md` and `ORCH_the_vacuum_crystal.md`; the decomposition field of `3`
is the Legendre computation `(−2/3) = 1`, displayed; the Aurifeuillian identity is checked at `k=0,1`
and **explicitly does not apply to `F_7`**. No computation was run this round.

**The prize is not proved.** But the vocabulary is now honest — there is one parent and several
shadows, and they differ only where heights live — and the last quantity has an operator: a transfer
operator on `ℤ/p` whose weight turns negative at exactly one bit per coordinate, evaluated between
two copies of the uniform state.
