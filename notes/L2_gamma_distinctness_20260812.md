# L2 ATTACKED — `γ`-distinctness by averaging over the FIELD. The ladder fires at `ρ = 1/2, 1/4`
**2026-08-12.** Attacks `notes/THEOREM_B_norm_descent_20260812.md` §3.3 (the ladder's one named input).
Code `experiments/L2_gamma_distinctness.py`, data `notes/data_L2_gamma_distinctness.txt`.

> **Result.** L2 is **PROVED at `ρ = 1/2` and `ρ = 1/4`, for all but a `2^{−8}` fraction of
> admissible fields**, across the entire prize range `|𝔽| < 2^{256}`. Consequently
> > **`δ* < 0.7460938` at `ρ = 1/4` — 739 grid steps below `r_E = 0.7467988`** — is now
> > unconditional for almost all admissible fields.
>
> The trick is to stop asking any single norm to beat `p`, and instead use the **multiplicity of
> admissible fields as a resource**: one nonzero algebraic integer of bounded norm can be killed
> by only `O(1)` primes of the right size, so a union bound over the difference set beats the
> pointwise norm bound by `~2^{200}`. At `ρ = 1/8, 1/16` the same method is short by **13** and
> **46** bits, and §4 says exactly why.

> ### ⚠ SUPERSEDED — `ρ = 1/8` and `1/16` ALSO CLOSE. See `experiments/L2_close_low_rates.py`, `notes/data_L2_close_low_rates.txt`.
> The two shortfalls below were **artefacts of a loose count**, not real obstructions. Three fixes:
> **(1)** the difference set obeys **`t + a ≤ 2s_max`** (`t = |supp η|`, `a = #{|η_β| = 2}`) — a
> coordinate reaches `|η_β| = 2` only when *both* `ε, ε'` are nonzero there, so disjointly-supported
> sparse vectors differ by a `{−1,0,1}` vector. Correct count `2^{217.3}` versus the naive
> `Σ_t C(128,t)4^t = 2^{256.5}` — **39.3 bits**. **(2)** *the generator is ours to choose*: `p` is
> good as soon as **one** of the `φ(N)` primes above it misses the difference set, so
> `#bad p ≤ (1/φ(N))·Σ_η ν(η)` — **7 bits**. **(3)** `ν` is an integer (`⌊·⌋`) and is `0` for short
> `η`. **Result: all four rates fire**, with margins **+17.5 / +17.1 / +5.0 / +5.5** bits at a bad
> fraction `≤ 2^{−20}`, across the whole range `|𝔽| < 2^{256}`. §4.3's "diagnosis" below is therefore
> **wrong** — sparsity was not the obstruction; my difference-set bound was. §5's table is corrected
> in `notes/SYNTHESIS_three_certificates_20260812.md` §6. Everything else in this note stands.

---

## 1. What L2 asks

The coset ladder (`THEOREM_B` §3) gives, for `m | k` a power of two, `N = n/m`, `r = ρN+1`:

> `ε_mca(𝒞, δ_N) ≥ |{γ_B : B ⊆ μ_N, |B| = r}| / q`,  `γ_B = −Σ_{b∈B} b`,  `δ_N = 1−ρ−1/N`.

The rung **fires** iff that image exceeds `ε*q = q·2^{−128}`. [KKH26] Lemma 1 gives injectivity of
`B ↦ Σ_B b` but only under `p > (N/2)^{N/4}` — at `N = 256` that is `p > 2^{448}`, against the
prize's `p < 2^{256}`. Every `N = 128` rung is safe. **So the biting rung had no proof.**

## 2. Coordinates: it is `Ψ` again

`Φ_N(x) = x^{d}+1` with `d := N/2`, so `{ζ^β}_{β<d}` is a `ℤ`-basis of `ℤ[ζ_N]` and

> `Σ_{b∈B} b = Ψ(ε_B)`,  `ε_B(β) := 1_B(β) − 1_B(β+d) ∈ {−1,0,1}`,  `Ψ : ℤ^d → 𝔽_p`, `ζ ↦ w`.

`ε_B` determines `γ_B`; two families members share a `γ` exactly when their `ε`'s differ by an
element of `ker Ψ`. Write `E` for the set of achievable `ε` and `D := E − E`. Then

> **`|image| ≥ |E| / (1 + K_p)`,  `K_p := #{η ∈ D∖{0} : Ψ_p(η) = 0}`.**

`ε` is achievable by some `B` with `|B| = r` iff its number of nonzeros `s` satisfies
`s ≡ r (mod 2)` and `s ≤ min(r, 2d−r)` (fill `c = (r−s)/2` of the `d−s` zero coordinates with a
full pair). *So at low rate `ε` is forced to be sparse* — that is the whole story of §4.

## 3. Theorem C — counting bad fields instead of bounding norms

> ### THEOREM C [PROVEN, effective]
> Let `E ⊆ ℤ^d` and `D = E − E`, and suppose `‖η‖₂² ≤ W` for every `η ∈ D`. Then the number of
> primes `p ∈ (2^{B−1}, 2^B)` for which `Ψ_p` fails to be injective on `E` is at most
> > **`|D| · ν`,  `ν := (d/2)·log₂W / (B−1)`.**
>
> *Proof.* For `η ≠ 0`, `x_η := Σ_β η_β ζ^β ≠ 0` in `ℤ[ζ_N]` (it is a `ℤ`-basis). `Ψ_p(η) = 0`
> means `x_η` lies in the prime `𝔭₀` over `p` with `ζ ↦ w`, so `p | N(x_η)`. Lemma B2
> (`THEOREM_B` §2) bounds `|N(x_η)| ≤ (‖η‖²)^{d/2} ≤ W^{d/2}`, and a nonzero integer that size has
> at most `(d/2)log₂W/(B−1)` prime divisors exceeding `2^{B−1}`. Union bound over `η ∈ D∖{0}`. ∎

**Why this beats the pointwise bound by `~2^{200}`.** [KKH26]'s condition asks *every* norm to
exceed `p` — a `p > W^{d/2}` demand. Theorem C asks only that **one prime cannot divide too many
of the `|D|` norms at once**, and pays `|D|` instead of `W^{d/2}`. The exchange rate is the number
of admissible fields.

**The analytic input, isolated.** To turn "at most `|D|ν` bad primes" into "almost all primes" one
needs a lower bound on `P :=` `#{p ∈ (2^{B−1},2^B) : p prime, 2^{20} | p−1}`. The standard value
is `P ~ 2^{B−1}/(2^{19}·ln 2^{B})`, i.e. `log₂P ≈ 225.5` at `B = 253`. This is Siegel–Walfisz at
the **fixed** modulus `2^{20}`; the only real primitive characters of 2-power conductor are
`χ_{−4}, χ_{±8}`, whose `L`-functions are explicitly zero-free near `s = 1`, so an effective
version is available. *I have not chased the explicit constant* — and none of the margins below
are within `2^{15}` of needing it.

## 4. The families, and where each rung lands

Two extremes, and an interpolation. Fix a sign pattern `σ ∈ {±1}^d` and a set `U` of `u`
coordinates:

> `E_u := {ε : ε_β ∈ {0, σ_β} for β ∉ U, ε_β ∈ {−1,0,1} for β ∈ U}` (subject to §2's achievability).

`u = 0` is the **box** — the largest family whose differences stay in `{−1,0,1}^d`, so `|D| = 3^d`
is as small as possible. `u = d` is the **full** family: `|E|` maximal, but `D ⊆ {−2,…,2}^d`.
Growing `u` multiplies `|E|` by `≈2^{u·s̄/d}` and `|D|` by `(5/3)^u` — so the optimum sits where
`K_p` crosses 1.

### 4.1 The clean form (`u = 0`), spelled out at `ρ = 1/4`

`N = 256`, `d = 128`, `r = 65`, `p ∈ (2^{252}, 2^{253})`:

| | |
|---|---|
| `E = {ε ∈ {0,1}^{128} : wt odd, wt ≤ 65}` | `|E| = 2^{126.35}` |
| `D ⊆ {−1,0,1}^{128}`, `‖η‖² ≤ 128` | `|D| < 3^{128} = 2^{202.9}` |
| `|N(x_η)| ≤ 128^{64} = 2^{448}` | `⟹ ν ≤ 1.78` prime divisors above `2^{252}` |
| bad primes `≤ |D|ν = 2^{203.7}` vs `P = 2^{225.5}` | **bad fraction `≤ 2^{−21.8}`** |
| `⟹` for `≥ 1 − 2^{−22}` of admissible `p`, `Ψ` is **injective on `{−1,0,1}^{128}`** | `|image| = 2^{126.35}` |
| | **`ε_mca ≥ 2^{126.35}/2^{253} = 2^{−126.65} > 2^{−128} = ε*`** |

`ρ = 1/2` is identical with `|E| = 2^{127.00}` and margin 2.00 bits.

### 4.2 The optimized form (`u ≈ 21`) — covers the whole prize range

| `B` | `ρ` | `N` | best `u` | `log₂|E|` | `log₂|D|` | `log₂K` | `log₂ image` | need | **margin** | |
|---|---|---|---|---|---|---|---|---|---|---|
| 253 | 1/2 | 256 | 18 | 137.5 | 216.1 | −8.2 | 135.4 | 125 | **+10.4** | **FIRES** |
| 253 | 1/4 | 256 | 18 | 136.3 | 216.1 | −8.4 | 134.3 | 125 | **+9.3** | **FIRES** |
| 253 | 1/8 | 256 | 42 | 114.6 | 214.9 | −9.8 | 113.5 | 125 | −11.5 | short |
| 253 | 1/16 | 512 | 0 | 138.2 | 272.9 | 49.2 | 79.0 | 125 | −46.0 | short |
| **255** | 1/2 | 256 | 21 | 139.3 | 218.4 | −8.0 | 137.0 | 127 | **+10.0** | **FIRES** |
| **255** | 1/4 | 256 | 21 | 137.9 | 218.4 | −8.2 | 135.7 | 127 | **+8.7** | **FIRES** |
| **256** | 1/2 | 256 | 22 | 139.9 | 219.1 | −8.3 | 137.8 | 128 | **+9.8** | **FIRES** |
| **256** | 1/4 | 256 | 22 | 138.5 | 219.1 | −8.4 | 136.5 | 128 | **+8.5** | **FIRES** |
| 256 | 1/8 | 256 | 47 | 116.0 | 217.6 | −10.1 | 115.0 | 128 | −13.0 | short |
| 256 | 1/16 | 512 | 0 | 138.2 | 272.9 | 46.2 | 82.0 | 128 | −46.0 | short |

> **`ρ = 1/2` and `ρ = 1/4` fire across the entire admissible range `|𝔽| < 2^{256}`, with
> 8.5–10 bits to spare, for all but `2^{−8}` of admissible fields.**

### 4.3 Why the low rates resist — a clean diagnosis

The method's hard ceiling is `|D| < P ≈ p/(φ(n)·ln p) ≈ 2^{225}`: *the difference set must be
smaller than the number of admissible fields.* Within that ceiling one wants `|E|` as large as
possible, and for a box of alphabet `a+1` per coordinate `log|E|/log|D| = log(a+1)/log(2a+1)`,
which at `a = 1` is `0.631` — room to spare in principle.

**What actually bites at low rate is §2's sparsity constraint**: `ε` may have at most
`r = ρN+1` nonzeros. At `ρ = 1/8`, `r = 33` of `d = 128`, capping `|E| ≤ Σ_{s≤33}C(128,s)2^s
= 2^{134.8}` before the `|D|` ceiling trims it to `2^{116}` — against a requirement of `2^{128}`.

> **Shortfall: 13 bits at `ρ = 1/8`, 46 bits at `ρ = 1/16`.** To close them one needs either a
> family with a *dissociativity* structure (small `D` for its size, beyond the box), or the same
> counting-vs-determinant upgrade that `THEOREM_B` §2.3 already isolates. It is the same wall.

## 5. Consequences for the prize

> ### THE CEILING, RESTATED
> | `ρ` | `r_E` (all fields) | coset rung | L2 status | **best proved ceiling** |
> |---|---|---|---|---|
> | 1/2 | **0.4960786** | 0.4960938 | **PROVED** (a.a. fields) | `r_E` — rung lands 16 steps above |
> | 1/4 | 0.7467988 | **0.7460938** | **PROVED** (a.a. fields) | **0.7460938, −739 steps** |
> | 1/8 | **0.8728448** | 0.8710938 | short 13 bits | `r_E` (rung would give −1836) |
> | 1/16 | **0.9361568** | 0.9355469 | short 46 bits | `r_E` (rung would give −640) |

1. **At `ρ = 1/4` the improvement is no longer conditional.** `δ* = r_E − Θ̃(1/n)` is *false*
   there for almost all admissible fields.
2. **At `ρ = 1/2` the ladder independently re-derives the ceiling** by an explicit construction
   rather than a first-moment count — it lands 16 grid steps above `r_E`, so `r_E` still wins,
   but the two now agree to `1.5×10^{−5}` by completely different arguments. That is the
   strongest consistency check the program has.
3. **`δ*` is field-dependent, or at least the best known bound is.** Theorem C is an
   *almost-all* statement. For a concrete field it becomes a finite check: "does `ker Ψ` meet
   `{−1,0,1}^{128}`" is an SVP-flavoured problem in dimension 128, squarely in BKZ range. (The
   Gaussian-heuristic `λ₁ ≈ 10.8` is close to the box's circumradius `√128 = 11.3`, but that is
   not the right test — the ball of that radius has far more volume than the `3^{128}` box. The
   right test is the count `3^{128}/p = 2^{−50}`, which Theorem C makes rigorous on average.)
4. **The remaining open cells are exactly `ρ = 1/8, 1/16`,** with quantified shortfalls, and they
   fail for a *different* reason than S-B″ does — sparsity of `ε`, not the determinant bound.

**Fences.** Theorem C is unconditional and effective; the "almost all" corollary needs only a
crude lower bound on `P`, for which I quote the standard Siegel–Walfisz value without chasing the
constant (all margins are ≥ `2^{15}` clear of needing it). The result is *almost all fields*, not
all: no statement is made about any specific `p`, and none of §4's margins survive if a particular
`p` happens to be bad. The `|D|` bounds in §4.2 are upper bounds on the difference set, not exact
counts, so the tabulated margins are conservative.
