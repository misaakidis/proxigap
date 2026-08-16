# THE PRIZE — ROUND 115: harmonics compute the class number, the class number bounds `λ_1`, and every prime ideal has norm `≡ 1 mod 256`
**2026-08-16.** The third arithmetic input R114 §5 named as missing — the class group — turns out to
be **computable**, and it bites much harder than expected, because of an elementary fact about
`ℤ[ζ_{256}]` that nothing in the programme had used: **every unramified prime ideal has norm
`≡ 1 (mod 256)`.** Small-norm ideals are therefore almost absent, and the class group gets to speak.

> **A. THE CLASS NUMBER, COMPUTED FROM HARMONICS.** The relative class number is a product of the
> **first moments of the odd characters** — `h⁻ = Q·w·∏_{χ odd}(−B_{1,χ}/2)`, `B_{1,χ} = (1/f)Σ_aχ(a)a`.
> Evaluating the 64 odd characters mod 256 at 400-bit precision:
>
> | `m` | 8 | 16 | 32 | 64 | 128 | **256** |
> |---|---|---|---|---|---|---|
> | `h⁻(ℚ(ζ_m))` | 1 | 1 | 1 | **17** | **359057** | **10,449,592,865,393,414,737** |
>
> The first five reproduce the published values exactly, so the sixth is
> > **`h⁻(ℚ(ζ_{256})) = 10,449,592,865,393,414,737 = 2^{63.18}`.**
>
> **B. THE ELEMENTARY FACT THAT MAKES IT BITE.** An unramified prime of `ℤ[ζ_{256}]` has norm
> `ℓ^f` with `f = ord_{256}(ℓ)`, so `N(𝔓) = ℓ^f ≡ 1 (mod 256)`:
>
> > **every unramified prime ideal has norm `≥ 257 = 2^8+1` — a Fermat prime — and `2` is totally
> > ramified, so THE ONLY IDEALS OF NORM `< 257` ARE `𝔮_2^e`, `e = 0..7`.**
>
> **C. THEOREM 115-A.** `‖r‖² = j` forces `(β) = 𝔭𝔞` with `N(𝔞) ≤ j^{64}/p`. At `j = 17` that is
> `96.8 < 128`, so `𝔞 = 𝔮_2^e` with `e ≤ 6`: **at most 7 ideals.** Chebotarev for the Hilbert class
> field makes the primes equidistribute over the `h_K` classes, so
>
> > **`λ_1(𝔭)² ≥ 18` for all but a density `7/h_K ≤ 2^{−60.37}` of primes `p ≡ 1 (mod 256)`.**
>
> (`h_K = h⁺h⁻ ≥ h⁻`, so Weber's conjecture is *not* needed — the inequality runs the right way.)
>
> **D. THE GENUS IS INDEPENDENT OF `p`.** The syndrome vector `v = (1,α,…,α^{127})` is **isotropic**:
> `‖v‖² = Σ_iα^{2i} = 0` because `α²` has order `128` and the sum is a full period **(verified at six
> `(n,p)`)**. So `L ⊗ ℤ_p ≅ ⟨1⟩^{126} ⊥ (`hyperbolic plane scaled by `p)` and the genus of `L` is the
> same for every `p`. Since the Eisenstein part of the weight-64 modular form `Θ_L` is the genus
> average (Siegel–Weil),
>
> > **the Eisenstein part of `Θ_𝔭` is a universal formula, and *all* the `p`-dependence of
> > `ρ_σ(L)` lives in the CUSPIDAL part. Open 111-A ⟺ the cusp form is small at `τ_0`.**

---

## 1. The ladder, and where it stops

| `j` | `Y = j^{64}/p` | ideals of norm `≤ Y` | density of bad `p` |
|---|---|---|---|
| 16 | `2^{1.00}` | exactly 2: `𝔮_2^0, 𝔮_2^1` | `2^{−62.18}` |
| 17 | `2^{6.60}` | exactly 7: `𝔮_2^0..𝔮_2^6` | **`2^{−60.37}`** |
| 17.26 | `2^{8.00}` | exactly 8: `𝔮_2^0..𝔮_2^7` | `2^{−60.18}` |
| 18 | `2^{11.88}` | `𝔮_2^e` **and** primes of norm `257+` | — |

Past `j = 17.26` the split primes enter and the count grows like `κ_K·Y`. The route runs out when
`κ_K Y` reaches `h_K`, i.e. at

> **`j ≈ (p·h_K)^{1/64} = 31.4`** — against the certificate's `16` and the Gaussian heuristic's `124`.

So the class group is worth about **one doubling of `λ_1²`**, and no more.

## 2. What this does and does not buy for Open 111-A

- **Buys**: the norm-16 level is now not merely bounded (R114: `≤ 512` vectors) but **empty for all
  but `2^{−60.4}` of primes**, and the same for norm 17. Two independent mechanisms —
  R111-C's counting (`2^{−107.5}`) and this one — now bound the exceptional set, and they are
  *different* exceptional sets.
- **Does not buy**: R112 located the binding regime at `‖r‖² ≈ 92`, and there
  `Y = j^{64}/p = 2^{162.4} ≫ h_K`, so every class contains ideals of that norm and the argument is
  vacuous. **The class group controls the bottom of the spectrum and nothing else** — exactly the
  same range limitation as the height argument in R114 §3.

## 3. The difficulty is self-similar in all three inputs

R114 §5 split a proof into three arithmetic inputs. Each one, pushed, reproduces the original
problem one level down:

| input | how far it reaches | why it stops |
|---|---|---|
| **norm certificate** (AM–GM) | every vector, `‖r‖² ≥ 16` | it is a **fixed point of the fold** (R113 §C) and of ideal multiplication — squaring `𝔭` squares both sides |
| **unit group** (Amoroso–Dvornicich) | `‖r‖² ≤ 16.13` | counting units in a region is a **reverse-Minkowski problem for the log-unit lattice** — the same question, rank 63 |
| **class group** (Chebotarev + `h⁻`) | `‖r‖² ≲ 31` | `#{𝔞 : N𝔞 ≤ Y}` overtakes `h_K` |

> **Three different arithmetic mechanisms, three different ranges, and all three stop far below the
> binding regime `‖r‖² ≈ 92`.** That is not three failures; it is one structural fact seen three
> ways, and it says the binding regime is *not* governed by the arithmetic of `K` at all — it is
> governed by the counting function of `L`, which is the modular-form question of §D.

## 4. The Hamiltonian picture, and the one-parameter reading

`F(τ) := Σ_{x∈L}e^{−πτ‖x‖²}` is the **heat trace of the flat torus `ℝ^{128}/L`**; `Poisson
summation is the high/low-temperature duality**, and the corrections to Weyl's law are indexed by the
closed geodesics, which are exactly the lattice vectors. In this variable:

- `F(τ) ≥ max(1, τ^{−64}/p)` — the ground state and the Weyl term;
- the two cross at `τ_c = p^{−1/64} = 0.0631`;
- **our target sits at `τ_0 = 1/σ² = 0.2173 = 3.44·τ_c`**, and `(τ_0/τ_c)^{64} = 2^{114.07}` — the
  same `114` bits R111 measured.
- `log F` is convex decreasing in `τ` with `−F'/F = π·⟨‖x‖²⟩_{Gaussian}`, and `F(∞) = 1`.

> **Open 111-A is: "past the crossover, how fast does the heat trace fall to its ground state?"**
> For a *balanced* lattice the fall is immediate (R114 §B); the `Λ_{48}` counterexample of R114 §A is
> exactly a lattice whose fall is slow because 48 of its directions are far denser than the average.

## 5. Ledger — where each of the named tools actually sits

| tool | its place in this problem |
|---|---|
| **frequencies / harmonics** | Gauss periods = Cayley-graph eigenvalues (R108); the odd characters mod 256 whose first moments `B_{1,χ}` give `h⁻` (§A) |
| **factorials** | `V_h = π^{h/2}/Γ(h/2+1) = 2^{−190.3}` — the ball volume that fixes the Gaussian heuristic; the crystal `C(128,65)` |
| **Hamiltonian** | `ρ_σ(L)` is the heat trace; Poisson = temperature duality (§4) |
| **derivatives** | `−d\logF/dτ = π⟨‖x‖²⟩`; `log F` convex in `τ` |
| **limits of sums of sums** | the ideal-counting Dirichlet series `ζ_K(s) = Σ a_m m^{−s}`; `κ_K = Res_{s=1}` |
| **generating functions** | `Θ_L(τ) = Σ_m n_m q^m`, a weight-64 modular form (§D) |
| **eigenvalues** | the Gram spectrum of `βℤ[ζ]` is exactly `{\|σ_cβ\|²}` (R114 §2) |
| **diagonals** | the Gram *diagonal* is `‖r‖²`; balance says the diagonal equals every minimum |
| **symmetries** | the `ζ`-action forces `λ_1 = λ_h`; Galois acts by **signed permutations**, so `ρ_σ(L)` depends only on `p` (R114 §4) |
| **abelian** | why Amoroso–Dvornicich applies at all — `ℚ(ζ_{256}) ⊂ ℚ^{ab}` has the Bogomolov property |
| **norms** | the AM–GM certificate `‖r‖² ≥ p^{2/φ(n)}`, and `N(𝔞) ≤ j^{64}/p` (§C) |
| **reciprocals** | `P_w` is self-reciprocal (R111 §6); the dual lattice `L^* ⊇ ℤ^{128}`; the inverse ideal `𝔭^{−1}` |
| **primes & the lattice in `ℂ`** | the `φ(n)` conjugate moduli `\|σ_cβ\|`; AM–GM equality ⟺ they all coincide ⟺ the `ζ`-orbit is orthogonal ⟺ `β` lies on a rational circle (R110) |

## 6. Fences

§A's class numbers are computed at 400-bit precision from the analytic formula; the first five agree
with the published values to the integer, which is the check, but the sixth is **my computation, not
a citation** (the imaginary part came out `10^{−99}`, and the value rounds to an integer, which is a
consistency check, not a proof). The relevant OEIS entry for `h⁻` in general is A061494; I did not
locate the 2-power subsequence there. §B is elementary and exact. §C uses Chebotarev for the Hilbert
class field — a theorem, but the density statement is asymptotic and its error term is ineffective
without GRH; and the argument bounds a **density**, not the prize's fixed field, exactly as R111-C
did. §D's isotropy is proved and verified at six cells; the identification of `L ⊗ ℤ_p` and the
Siegel–Weil reading are standard but I have not verified the level or the exact Eisenstein
coefficients, and **no bound on the cuspidal part is established** — naming it is not bounding it.
§3's table is an organising claim. §4 is a reframing, not a result. **No new bound on the prize is
proved; one new density theorem (115-A) and one structural identification (§D). The safety side is
untouched. The prize is not proved.**
