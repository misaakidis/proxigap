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
