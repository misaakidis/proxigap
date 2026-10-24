# STARK safety at the prize ratio: what is proved, the computational residue, and why the rest is believed (2026-10-24)

Status tags as in the campaign: `[P]` proved, `[T]` computed exactly, `[M]` measured, `[C]` conjecture, `[D]` derived. Sources: `notes/CONDITIONAL_THEOREM_20261022.md`
(§§9.2, 9.7, 9.9–9.23), `notes/SPECTRAL_TOWER_20261021.md`, round note §218; harnesses `o026wl`–`o026xc`. This note consolidates; it adds no new claim.

## 0. Summary

For the Reed–Solomon code on the `2^{32}`-adic domain over the BLS12-381 scalar field, the prize-ratio proximity gap (mutual correlated agreement at the prize's
`(ρ, δ)`) reduces exactly to the emptiness of 32 lattice problems `P_v`, one per 2-power level `N_v` of the domain (§2). Levels `N_v ≤ 256` are proved
empty by heights; level 512 is proved for every 256-bit prime and at BLS12-381 reduces to one class-group computation in degree 32 (§3). Levels
`1024` to `2^{32}` are open; each is a planted-short-vector problem whose cost of exploitation is `2^{65}` at 1024, `2^{134}` at 2048 and above `2^{273}` from
4096 on (§4). Against a `2^{128}`-bounded adversary the configuration is therefore sound at every level but one, conductor 1024 in dimension 512, where
soundness rests on the random model (§5). A 320-bit field would remove that level; a 992-bit field would make every level a theorem.

| conductor `N_v` | `d_v = N_v/2` | odd sector `P_v` | source | exploit cost if nonempty |
|---|---|---|---|---|
| `≤ 256` | `≤ 128` | empty `[P]` | heights + 2-adic bit | — |
| 512 | 256 | empty for `b ≥ 256` `[P]`; at BLS12-381 iff `[𝔭] ≠ 0` in `Cl(Q(ζ_64))` `[P]`, computation pending | §3 | `2^{30}` |
| 1024 | 512 | open `[C]` | — | `2^{65}` (classical, lightest accident) |
| 2048 | 1024 | open `[C]` | — | `2^{134}` classical, `2^{121}` quantum |
| `≥ 4096` | `≥ 2048` | open `[C]` | — | `≥ 2^{273}` |

## 1. Setting `[P]`

`RS[F_p, μ_N, k]`, `N = 2^n`, `p ≡ 1 mod N`, `b = log₂ p`; at BLS12-381 `N = 2^{32}`, `b = 254.857`. The prize ratio is the gap `g = 1 − ρ − δ = 1/64`: the window has
`h = N/64` power-sum conditions, of which `h_o = N/128` are at odd frequencies. The line-free count is `𝒩(p; N, j, h) = #{A ⊂ μ_N : |A| = j, p_1(A) = ⋯ = p_h(A) = 0 mod p}`,
and `𝒩_0(N, j, h)` is its characteristic-zero value, the count of fold-closed sets. By the tube reduction (corpus `M.mca_bounded_by_gapped_set_count`; conditional
note §3′, §4) the mutual-correlated-agreement error at the prize parameters is controlled by the counts `𝒩(p; N, j, h)`, and the prize bound follows when every
count equals its characteristic-zero value:
> **Conjecture B at the prize ratio.** `𝒩(p; N, j, h) = 𝒩_0(N, j, h)` for every `j`, at `h = N/64`.
This is the statement whose status is settled below, level by level.

## 2. Reduction to the odd sectors `[P]` (conditional note §9.7)

For `A ⊂ μ_N` let `T = 1_A − 1_{−A}` be its *odd part*, a pair-free ternary function (one value `t_e ∈ {0, ±1}` per diameter `{x, −x}`, `d = N/2` diameters), and let
the *even part* be the multiplicity function of `A` on the folded domain `μ_{N/2}` (`x ↦ x²`). For odd `m`, `p_m(A) = ½ Σ_x T(x) x^m` depends on `T` alone; for even
`m = 2m′`, `p_m(A) = Σ_{y∈μ_{N/2}} mult(y) y^{m′}` is a power sum of the even part. Writing `W = {1, 3, …, 2h_o − 1}` and `a` for a primitive `N`-th root of unity mod
`p`, the odd conditions say exactly that the vector `t` lies in the ideal lattice
```
𝔞_W = { t ∈ Z^d : Σ_{e<d} t_e a^{ke} ≡ 0 mod p  for all k ∈ W },      index p^{h_o} in Z^d.
```
**Definition (the level problem).** For level `v` put `N_v = N/2^v`, `d_v = N_v/2`, `h_v = ⌊h/2^v⌋`, `h_o^{(v)} = ⌈h_v/2⌉` (`= N_v/128` up to rounding), `a_v = a^{2^v}`,
`W_v = {1, 3, …, 2h_o^{(v)} − 1}`, and
```
P_v := { t ∈ {0, ±1}^{d_v} ∖ {0} :  Σ_{e<d_v} t_e a_v^{ke} ≡ 0 mod p  for all k ∈ W_v }.
```
**Theorem 1 (exact shell recursion).** If `P_v = ∅` for every level `v ≥ 0`, then `𝒩(p; N, j, h) = 𝒩_0(N, j, h)` for every `j`: Conjecture B holds at the prize ratio
with no error term. Equivalently, every failure of B produces an element of some `P_v`.
*Proof.* If `P_0 = ∅`, every bad set `A` has `T = 0`, so `A = −A` is a union of diameters, `A = fold^{−1}(B)` for `B ⊂ μ_{N/2}` with `|B| = j/2` (no bad sets of odd size),
and `p_{2m′}(A) = 2 p_{m′}(B)`; since `p` is odd the window conditions on `A` are exactly the window conditions of length `⌊h/2⌋` on `B`: `𝒩(p; N, j, h) = 𝒩(p; N/2, j/2, ⌊h/2⌋)`.
Iterate while the window is nonempty; when `h_v = 0` the count is `C(N_v, j_v)`, which is the characteristic-zero count of sets closed under `μ_{2^v}`. Conversely a
bad set that is not fold-closed has a first level `v` at which its odd part is nonzero, and that odd part lies in `P_v`. ∎
The emptiness of all `P_v` is the natural sufficient condition; a bad set needs in addition a compatible even part, which is a second problem of the same kind one
level down, so exploiting a failure is at least as hard as finding an element of some `P_v` (§4).

## 3. What is proved `[P]`

**Theorem 2 (heights and the 2-adic bit; conditional note §9.2).** Let `t ∈ P_v` have weight `s`. Parseval for the trace form and AM–GM give `N(T) ≤ s^{d_v/2}`,
while `T ∈ 𝔞_{W_v}` gives `p^{h_o^{(v)}} | N(T)`; hence `s ≥ p^{4h_o^{(v)}/N_v} = p^{1/32}`. Since `s ≤ d_v`, `P_v = ∅` whenever `d_v < p^{1/32}`, and at `d_v = p^{1/32}` only the full
section `s = d_v` survives, which is excluded by its `(1 − ζ)`-adic valuation (`v_{(1−ζ)} = d_v − 1`, forcing `N(T) ≥ 2^{d_v − 1} p^{h_o} > s^{d_v/2}`). So
> `P_v = ∅` for every level with `N_v ≤ 2^{b/32 + 1}`, for every window shape and every prime.
At BLS12-381, `p^{1/32} = 249.7`: conductors `≤ 256` are proved; at conductor 512 (`d = 256`) the weights `250–255` survive AM–GM by at most `3.9` bits and force
`𝔞_W (1−ζ)^j` principal, `j ≤ 3` (§9.4).
**Corollary (field size).** If `b ≥ 32 log₂(N/2)` every level is covered: `992` bits for `N = 2^{32}`, `480` for `2^{16}`. For such primes B at the prize ratio is a
theorem using nothing about the prime but its size (§9.13).
**Theorem 3 (the knife edge at BLS12-381; conditional note §9.11).** `𝔞_W = 𝔭^{θ_W}` with `θ_W = Σ_{k∈W} σ_k^{−1}`. If `𝔞_W` is principal then for every subfield
`K_s = Q(ζ_{2^s})` and odd `ℓ`, `c_ℓ(W)·[𝔭 ∩ K_s] = 0` in `Cl(K_s)[ℓ]`, with `c_ℓ(W) = Σ_{k∈W} ψ_ℓ^{−1}(k)` and `ψ_ℓ` the unique odd character with `B_{1,ψ^{−1}} ≡ 0 mod ℓ`
(Stickelberger, Mazur–Wiles). For `W = {1, 3, 5, 7}`: `c_{17} = 9` on `Cl(Q(ζ_64)) = Z/17`, `c_{21121} = 18729` on `Cl(Q(ζ_128))`, `c_{c₃} ≠ 0` on `Cl(Q(ζ_256))`, all nonzero.
Hence: **if the degree-one prime of `Q(ζ_64)` above `r` is not principal, `P_{23} = ∅` at conductor 512 and level 512 of B is closed at BLS12-381.** This is a
degree-32 `bnfisprincipal` (spectral note item 15); by Chebotarev the test fails for one prime in 17, and all three component tests for one in `10^{19}`.

## 4. The computational residue `[P]` for the reductions, `[D]` for the costs (conditional note §§9.10, 9.23)

For `N_v ≥ 1024` nothing proves `P_v = ∅`. Each `P_v` is a lattice problem: `𝔞_{W_v} ⊂ Z^{d_v}` has determinant `p^{d_v/64}`, so `det^{1/d_v} = p^{1/32} = 249.7` at every
level; the Gaussian heuristic puts `λ₁² ≈ 14.6·d_v`; a ternary vector has `λ² = s ≤ d_v`, a factor `3.82` below; the AM–GM floor `249.7` lies just under the ternary range
`[251, d_v]`. Two computations attach to `P_v`.
- *Certification* (`P_v = ∅`): exact-SVP-sized; `2^{150}` at `d = 512` by the best estimates, with no coNP certificate known for a gap `3.8 < √d` (§9.10). Infeasible at
  every open level; the problem also has no smaller model, since every instance of the first open case is a 512-dimensional lattice of determinant `≈ 2^{2048}`.
- *Exploitation*: an adversary producing words with mutual-correlated-agreement error above the characteristic-zero value exhibits a bad set (§5 of the
  conditional note: the attack words are built from the bad set, and the bad set is read off attack words by decoding the combinations), hence an element of
  some `P_v` (Theorem 1). Finding a planted ternary vector of norm² `s` in `𝔞_{W_v}` costs, by the standard unique-SVP estimate (BKZ-`β` succeeds iff
  `√s √(β/d) ≤ δ_β^{2β−d−1} p^{1/32}`, core-SVP `2^{0.292β}` classical, `2^{0.265β}` quantum), the amounts in the table of §0: `2^{30}` at 512, `2^{65}`–`2^{76}` at 1024,
  `2^{134}`–`2^{170}` at 2048, `≥ 2^{273}` from 4096.
**Theorem 4 (computational form of safety) `[P]` for the implication, `[D]` for the costs.** Against an adversary of work `≤ 2^λ`, the prize-ratio mutual correlated
agreement holds at `(p, N)` provided, at every level: `P_v = ∅` (proved), or the exploitation cost of `P_v` exceeds `2^λ`. At BLS12-381 with `λ = 128` this leaves
exactly one level, conductor 1024, dimension 512, where neither holds; at 2048 the classical cost `2^{134}` holds and the quantum cost `2^{121}` does not.
**The field-size rule `[D]`.** The first open level is conductor `2^{⌊b/32⌋+2}`. Its exploitation cost is `2^{64}` for `b ∈ [256, 288)`, `2^{119}` for `[288, 320)`, `2^{229}` for
`[320, 352)`: a 320-bit field makes every level proved or `2^{229}`-protected; 992 bits makes every level proved.
**The challenge instance.** Find `t ∈ {0, ±1}^{512}` of weight `≥ 251` with `Σ_e t_e a^{ke} ≡ 0 mod r` for `k = 1, 3, …, 15`, `a` of order 1024 mod `r` — or prove none exists.

## 5. Why Conjecture B is believed at the open levels `[D]`/`[M]`/`[T]`

Belief here means: the random model predicts emptiness with an enormous margin, every measurable consequence of the random model has been confirmed where it can
be measured, every structural mechanism that could produce an exception has been identified and excluded or counted, and the alternative requires a coincidence
with no known mechanism.
1. **The random model and its margin.** A bad odd part at conductor 1024 is a ternary vector in a lattice of index `r^8`: the expected number is
   `3^{512}·C(256, 8)·r^{−8} = 2^{−1180}` (all windows), and the sum over all open levels at `r` is of the same order. In spin-glass terms the odd sector is the
   number-partitioning problem at `κ = b/(64 log₂ 3) = 2.513`, two and a half times past the transition at 101.4 bits, at every level (§9.15).
2. **The random model is measured to hold where it can be measured `[M]`.** The direction functions obey the exact identities of §9.17; the level density of the
   cyclotomic instance is `1.015 ± 0.027` of the random-energy value and the ground-state gap follows the doublet-corrected law at `N = 16, 32` over hundreds of
   primes (§9.15); the bad counts at `N = 32` are Poisson at the orbit level across 16-bit primes (§9.17); random pencils are Poisson at the TOY32 primes (fold
   note §6.985); the one structural exception found, the Fermat prime 65537, is exactly the one the theory predicts (§9.14).
3. **Theorems for the averaged problem.** The random-weight version of the odd sector is a theorem (Borgs–Chayes–Pittel; local REM by Borgs–Chayes–Mertens–Nair);
   the one-condition and bounded-condition counts are theorems at every prime (round note §218 with Bourgain); B averaged over primes is a theorem; the
   fixed-weight statement differs from these only by the one-coset equidistribution input (§§7, 9.17, 9.19).
4. **The class-group shadow `[D]`.** A failure at 1024 requires the class `−θ_W[𝔭_r]` to lie among the classes of integral ideals of norm `≤ 2^{264}`, a `2^{−208}`
   fraction of `Cl(Q(ζ_{1024}))` (`h⁻ = 2^{483.6}` exactly); at 2048 the fraction is `2^{−162}` (§9.12). Independent of the random model's `2^{−1180}`.
5. **No special structure at `r` `[T]`.** No `2^{32}`-th root of unity has a lift below `2^{20}`; the Proth cofactor has 223 bits; `2` is not a 2-power root of unity;
   the one-condition lattice at conductor 256 has no vector below norm² 242 against a Gaussian heuristic of 124; conductor 128 is certified empty below 700
   (§9.13, spectral note §5.9999). The window ideal acts invertibly on every computable class-group component (`9, 18729, …`, §9.11): no algebraic degeneracy.
6. **Every structured family is accounted for.** Fold-closed sets are counted exactly (Theorem 1); the odd sector has no closed sets over `C` (Lam–Leung);
   Stickelberger windows have the wrong size and the Gauss-sum generators are not ternary (§9.4); Fermat crystals require `ℓ | F_{31}` (§9.14); real-descending
   windows are principal but do not include the interval (§9.12). A structured counterexample would be a new algebraic family of cyclotomic integers with eight
   prescribed conjugate prime factors.
7. **What a counterexample must be.** A ternary vector of weight `≥ 251` in a 512-dimensional ideal lattice, with norm `r^8` times a cofactor below `2^{264}`,
   whose class lies in a `2^{−208}` subset, found by no structure anyone can name, in an instance whose every measurable statistic is that of a random energy
   model. At the level where it would be computationally exploitable (1024), nothing in the mathematics distinguishes `r` from a random 255-bit prime, and for a
   random prime the statement is a theorem on average.
8. **Honest limits.** Items 1–7 are evidence, not proof. The belief at conductor 1024 does not rest on hardness (an accident there would be found in `2^{65}`); it
   rests on the random model, its measured validity, and the absence of mechanisms. Above 1024 it is reinforced by lattice hardness; below, it is a theorem.

## 6. For designers

Assumption SR of the conditional note is, in this language, the single statement `P_{1024} = ∅` at the deployed prime (plus `P_{2048} = ∅` against quantum
adversaries). It can be bought three ways: a 992-bit field (theorem), a 320-bit field (theorem or `2^{229}` lattice problem at every level), or the random model
with the evidence of §5 at 255 bits. The prize is not proved.

## 7. The parametric statement: everything is a function of `β = g·b` and the level `d`

**Parameters.** Field bits `b = log₂ p`; gap `g = 1 − ρ − δ`, which is also the number of odd window conditions per spin (`m/d = g` at every level); domain
`N = 2^n`; level dimension `d = N_v/2`; security parameter `λ`. The one combination that matters is the number of constraint bits per spin,
```
β := g·b ,        κ := β / log₂ 3 .
```
At the prize `β = 254.857/64 = 3.98`, `κ = 2.51`, the same at every level. Harness `o026xd`.

**Per level `d`, three regimes `[P]`.**
- *Heights* prove the odd sector empty iff `d < 2^{2β}` (weight `s ≥ p^{2g} = 2^{2β}` is forced and `s ≤ d`). The slack is `d(½ log₂ d − β)` bits.
- *Knife edge* iff `0 ≤ d(½ log₂ d − β) ≤ ~13` bits (the cofactor's norm is then below the smallest non-`(1−ζ)` ideal norm, `7681`–`12289`, so the cofactor
  is a power of `(1 − ζ)` and the residue is principality of `𝔞_W`, decided by the class-group lift of §3 for all but a `1/ℓ_1` fraction of primes, and for one
  prime by one computation). This happens only when `2β` is within a few hundredths of an integer `log₂ d`; BLS12-381 (`2β = 7.96`) is such a case, with
  `4.6` bits of slack at `d = 256`.
- *Open* otherwise, with exploitation cost `C(d, β)` from the planted-uSVP estimate (lightest accident `s = 2^{2β}`, heaviest `s = d`).

**Global conditions.**
- *Hard odd phase*: `β > log₂ 3` (`b > 101.4` bits at `g = 1/64`). Below it the odd-sector reduction is not sharp and accidental odd parts exist at every level
  (small base fields: `b = 64`, `g = 1/64` gives `β = 1`); the count must then be handled in its full form, exponent `N(H(τ) − β)` per level.
- *Full proof*: `β ≥ ½ log₂(N/2)`, i.e. `b ≥ log₂(N/2)/(2g)`: `992` bits at `g = 1/64`, `496` at `g = 1/32`, `1984` at `g = 1/128`, for `N = 2^{32}`.
- *Proved or λ-protected at every level*: `C(d_1, β) ≥ 2^λ` at the first open level `d_1 = 2^{⌊2β⌋+1}`. For `λ = 128`: `β ≥ 4.5` (first open `d_1 = 1024`, `2^{133}`);
  `β = 5` gives `2^{273}`; `β = 6` gives `2^{1118}`.
  `[X]` §9.23 of the conditional note quoted `2^{119}` and `2^{229}` for 288 and 320 bits using the BLS floor `s = 251`; the lightest accident at those sizes has
  `s = 2^{2β} = 512, 1024`, and the costs are `2^{133}` and `2^{273}`. The BLS12-381 numbers (`2^{65}` at 1024, `2^{134}` at 2048) are unchanged.
- *Expected accidents at level `d` (interval window)*: `2^{d(log₂ 3 − β)}`; all windows: `2^{d(log₂ 3 + H(g) − β)}`. At the prize: `2^{−1.2d}`.

**Designs.** (`g`, `b`) → `β`, and the consequences:

| design | `β` | `κ` | heights to conductor | first open level, exploit cost |
|---|---|---|---|---|
| BLS12-381, `g = 1/64` | 3.98 | 2.51 | 256 (512 knife edge) | 1024, `2^{65}` |
| 288 bits, `g = 1/64` | 4.50 | 2.84 | 1024 | 2048, `2^{133}` |
| 320 bits, `g = 1/64` | 5.00 | 3.15 | 2048 | 4096, `2^{273}` |
| 992 bits, `g = 1/64` | 15.5 | 9.78 | `2^{32}` | none |
| BLS12-381, `g = 1/32` | 7.96 | 5.02 | `2^{16}` | `2^{17}`, beyond estimate (`> 2^{2000}`) |
| BLS12-381, `g = 1/128` | 1.99 | 1.26 | 32 | 64, exhaustive `2^{25}` |
| 128 bits, `g = 1/64` | 2.00 | 1.26 | 32 | 64, `2^{51}` |
| 64 bits, `g = 1/64` | 1.00 | 0.63 | — | easy odd phase |

**The frontier `[D]`.** The attack half of the conditional theorem puts the conjectured frontier at `g* = c*(ρ)/(2(b − λ))`, `c*(½) = 3.96`, so a design *at*
the frontier has `β* = c* b/(2(b − λ))`: `3.98, 3.30, 2.64, 2.26` at `b = 255, 320, 512, 1024`, tending to `c*/2 = 1.98` (`κ* → 1.25`). Designs at the frontier
stay in the hard phase with a thin margin at every field size, heights cover almost nothing, and the first open level is tiny and exhaustively searchable.
**Protection is bought with `β`, not with `b`:** a larger field helps only if the gap is held fixed (or widened). At 255 bits, giving up `1/64` of proximity
(`g = 1/32`) makes every level proved to conductor `2^{16}` and lattice-protected above it.

## 8. The framings and identifications of B, with their parameter and their stopping point

| framing | B becomes | parameter / threshold | proves | stops at |
|---|---|---|---|---|
| counting (prize statement) | `𝒩(p; N, j, h) = 𝒩_0(N, j, h)` | `(N, j, h, p)` | exhaustive at `N ≤ 32` | everything else |
| direction space, Laws 1–4 (spectral §1–5) | `Σ_{ξ≠0} Z_j(ξ) = p^h 𝒩_0 − C(N, j)`: first-moment cancellation among tilted directions | second moment = projective collisions | half the margin | the first moment |
| odd sector, (U), shell recursion (§9.7, §2 here) | `P_v = ∅` at every level; `ν(T) < 2N/b` | `β`, levels `d` | conductors `≤ 2^{2β}` | the first open level |
| Galois-prime / window form (spectral §5⅞, §9.8) | `T ∉ 𝔞_W`; ball windows descend fibrewise, the interval does not | ball vs interval | balls at every prime | the interval |
| lattice / gap-SVP (§9.10) | `λ₁(𝔞_W) > GH/3.82` suffices; AM–GM floor `p^{2g}` is the free certificate | gap `3.82`, constant in `d` | AM–GM = heights | certification `2^{150}` at `d = 512` |
| powerful value (§9.10) | `p^{gd} ∤ N(T)` through `gd` distinct degree-one primes | cofactor norm `≤ s^{d/2}/p^{gd}` | knife edge | cofactor free above |
| class group / Stickelberger (§9.11, §9.12) | `𝔞_W 𝔟^{−1}` not principal; `c_ℓ(W) = Σ_W ψ_ℓ^{−1}(k)` on each component | components `17, 21121, c₃, …`; shadow `2^{−208}` | knife edge via `Cl(Q(ζ_64))` | `𝔟` ranges over all classes |
| polynomial / code (§9.10) | no ternary multiple of degree `< d` of the `q`-Pochhammer `R_W`; negacyclic BCH | Hamming distance `m + 1` (MDS) | weight `> h_o` | Euclidean minimum |
| Pell / relative norm / fold (spectral §5.95, §9.14) | `T(ζ)T(−ζ) = E² − ζ′O²`, the fold as a difference of squares | descent | ball windows | the interval |
| positivity / Sanov (§9, §9.1) | odd directions positive; exponential moment of the tilt `≤ P(N) p^{h_o}`; types | large deviations | random count is a lower bound | the type-class bound |
| number partitioning / REM (§9.15) | the cyclotomic instance is a random energy model (quenched = annealed) | `κ = β/log₂ 3`, `κ_c = 1` | random weights (BCP), measured at `N ≤ 32` | fixed weights |
| local limit theorem / aperiodicity (§9.17, §9.19) | `S = Σ_{θ≠0}(φ − 1) = 1 − 3^d`; one-coset gap `η < 1 − τ` | easy phase `β < log₂ 3` | bounded conditions, every prime | the hard phase |
| equidistribution / Arakelov (§9.9) | packet `{𝔞_W}` out of the cusp; exact membership in `Pic⁰` | error `2^{−0.116 d}` needed | random model | measure-blind to one point |
| Siegel zeros / GRH (§7′, §9.12) | silent below `√p`; no Siegel zeros for complex characters; components generic | `h⁻` sizes, Hecke degree `2^{484}` | component sizes exactly | one prime |
| tree of primes / ultrametric (§9.6, §9.8) | rung `r = v₂(ℓ−1)`; non-split primes see only balls; (U) self-similar | `(r − 1)/8` | `r ≤ 9` | rung 10 |
| crystal / glass (§9.14, §9.19) | Fermat primes: `ν ≡ 0` by digit uniqueness; generic: REM | `2 ∈ μ_{2^k}` iff `ℓ ∣ F_{k−1}` | Fermat primes | none at `2^{32}` |
| automata, Rule 30, the carry (conditional note §9.16, §9.18, parallel agent) | the `qr` carry term as the source of complexity | — | dictionary | — |
| across moduli (conditional note §9.22, parallel agent) | one ternary integer and its accidents at all primes | — | — | — |
| fold/unfold tower (`FOLD_UNFOLD_TOWER_20261021.md`, parallel agent) | fold-injectivity `(K1)_FI`, layers, depth laws | odd `p`, `p = 2` | layer theorems | the closing lemma |
| conditional theorem (§4–§7) | `δ* = 1 − ρ − c*(ρ)/(2(b − λ))` under (H); attack half `[P]` | `c*(½) = 3.96` | the attack half | (H) |
| the unproved window (§9.21) | `log₂ 3 < β < ½ log₂ d` | `β`, width `½ log₂(d/9)` | both edges | the inside |
| computational (§9.23, §4 here) | exploit cost `C(d, β)` per level; 320-/992-bit rules | `λ` | protected levels | conductor 1024 at BLS |

Every row is the same statement — a named deterministic object has no additive relation with `≥ 2^{2β}` ternary terms beyond the symmetry-forced ones —
seen through one structure; each proves the part of the window its structure controls and stops where the other structure takes over (§9.21). The prize
is not proved.

## 9. In the prize's variable: everything as a bound on δ*

The prize states its conjecture through `δ*`, the largest proximity parameter at which mutual correlated agreement holds with error `2^{−λ}`. With
`β = (1 − ρ − δ)·b`, every threshold of §§3–7 is a bound on `δ`. At BLS12-381 (`b = 254.857`), `λ = 128`, rate `ρ = ½` (harness `o026xg`):

| statement | bound on `δ` | at `ρ = ½`, `N = 2^{32}` | status |
|---|---|---|---|
| Johnson bound | `δ ≤ 1 − √ρ` | 0.2929 | known, any field |
| proved at every level (heights, §3) | `δ ≤ 1 − ρ − log₂(N/2)/(2b)` | 0.4392 (0.4549 at `2^{24}`, 0.4627 at `2^{20}`, 0.4706 at `2^{16}`) | `[P]` via the tube reduction, §2, §3 |
| proved or `2^{128}`-protected, classical (§4, §7) | `δ ≤ 1 − ρ − 4.5/b` | 0.4823 | `[P]` + `[D]` costs |
| proved or `2^{128}`-protected, quantum | `δ ≤ 1 − ρ − 5/b` | 0.4804 | `[P]` + `[D]` costs |
| conjectured frontier (B, Assumption SR) | `δ* = 1 − ρ − c*(ρ)/(2(b − λ))`, `c*(½) = 3.96` | 0.4844 | `[C]`; the attack half `[P]` |
| unconditional attack (conditional note §5) | `δ* ≤ 1 − ρ − H(ρ)/(b − λ)` | 0.4921 | `[P]` |

So at BLS12-381 with the `2^{32}` domain the proximity gap is a theorem for `δ ≤ 0.439`, well beyond the Johnson bound `0.293`; it is a theorem or a
`2^{128}` lattice problem for `δ ≤ 0.482`; the conjectured `δ*` is `0.484`; and the gap certainly fails above `0.492`. **The unprotected sliver is
`δ ∈ (0.4823, 0.4844)`, of width `0.002`**: the prize's `δ*` exceeds the proved-or-protected proximity by two parts in a thousand, and that sliver is
exactly conductor 1024 of §4. The protection threshold does not move inside a level, because the lightest accident `2^{2β}` and the determinant `2^{β}`
scale together; the classical threshold is the level step at `β = 4.5` and the quantum one the step at `β = 5`.

The proved bound improves with smaller domains and larger fields, `δ_H = 1 − ρ − log₂(N/2)/(2b)`, and reaches capacity `1 − ρ` as `b/log₂ N → ∞`;
the conjectured frontier approaches capacity as `c*(ρ)/(2(b − λ))`, faster, which is the window of §9.21 of the conditional note read in `δ`. For other
rates the heights and protection rows hold with the same formulas (at `ρ = ¼`, `N = 2^{32}`: proved `0.689`, protected `0.732`, Johnson `0.500`); the
frontier row needs `c*(ρ)`, computed so far at `ρ = ½`. The dependency of the proved row is the tube reduction (corpus item
`M.mca_bounded_by_gapped_set_count`) composed with Theorems 1 and 2; its error term is the characteristic-zero count, at most `2^{1/g}` fold-closed sets,
below `2^{64}` for every `δ` in the row. The prize is not proved.

## 10. Correction: the step from set counts to the protocol error is proved for the model line only (2026-10-24)

`[X]` §1 says the mutual-correlated-agreement error is controlled by the counts `𝒩(p; N, j, h)` through the tube reduction (corpus
`M.mca_bounded_by_gapped_set_count`), and §9's row "proved at every level (heights) … `[P]` via the tube reduction" builds on it. The tube reduction is
derived for the model line `f₁ = x^j` only (`notes/STEP_char0_rigidity_proved_20260812.md` §1 fence). Theorems 1–3 stand as statements about the set counts
and the level problems `P_v`. The protocol statements built on them — the δ-table of §9, the per-level soundness of §4, the designer rules of §6–§7 — are
conditional on (G0′), that every line's bad challenges are controlled by those counts, an open rich-line problem
(`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §7). In particular "proved beyond Johnson, `δ ≤ 0.4392`" reads "heights-conditional beyond Johnson".
The prize is not proved.
