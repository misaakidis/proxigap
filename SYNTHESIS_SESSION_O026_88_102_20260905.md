# THE FOLD AT EVERY PLACE — synthesis of O026 §§88–102 (2026-09-05)

Companion to `SYNTHESIS_SESSION_O026_81_87_20260905.md` (the elementary theorem), `THE_GEOMETRIC_PROOF.md`,
`THE_BAND_THEOREM.md` and `THE_GENERAL_CHAIN.md`. This document states what §§88–102 added, in the order the ideas
depend on one another rather than the order they were found, and ends with the ledger. Statuses as in `SAFETY.md`.
Reading rule: a later statement wins; retractions are marked `[X]` in the note and repeated here.

---

## 1. One object

For `T ⊆ μ_N` put **`F_T(X) = Π_{t∈T}(X − ζ^t)`** (§99). Its coefficients are the records `e_j(T)`, so every rung is one
coefficient of one polynomial, and every tool the program has used is a classical operation on it:

| tool | on `F_T` |
|---|---|
| Newton–Girard, the unit criterion | the logarithmic derivative `F′/F = Σ 1/(X−t)`, expanded at infinity in the power sums |
| duality `e_{n−j} = e_n\overline{e_j}` | reversal `X ↦ 1/\bar X`: analytic continuation across the unit circle |
| the fold | `F_T(X)F_T(−X) = (−1)^n F_{2T}(X²)` |
| pair-freeness, the strong antichain | `\gcd(F_T(X), F_T(−X)) = 1` |
| energy, Parseval | `Σ_j|e_j|² = \frac1{2π}∫|F_T(e^{iθ})|²dθ` on the circle of `X`; `Σ_c|p_k(c)|² = hn` on the circle of dilations |
| digits, Kummer, the parity laws | the expansion at `X = 1` in `π = 1 − ζ`; `v_𝔮(F_T(1)) = Σ_t 2^{v_2(t)}` |
| rung `j` | the DFT minor with rows `T` and columns `\{0,…,n\}∖\{n−j\}` (Schur function times Vandermonde) |

**The fundamental statement** is then one sentence — *a fold-injective set at a prime-power conductor has a non-lacunary
polynomial* — which is Chebotarev's theorem on roots of unity moved to prime powers, with fold-injectivity in place of
primality. Rungs `1, 2, 3` and their duals are proved. The rest is `[T-enum]` at `N = 16, 32` (every set), `25, 27` (every
set), `49` (`n ≤ 7`), sampled at `64, 81`, and false at composite conductors (`X³ − 1` from a coset of `μ_3` in `ℤ/12`).

## 2. Rung 3 is a cocycle (§98)

Newton's `p₃ = e₁p₂ − e₂p₁ + 3e₃` with `p₃ = σ₃(e₁)` on the `2^m`-gon says
> `e₃(T) = 0 ⟺ σ₃(f) = f·(p₂ − e₂)`, `f = e₁(T)`,
so `u = p₂ − e₂ = σ₃(f)/f` is a **unit**, the 3-cocycle of the resultant, of norm 1 down to `ℚ(\sqrt{−2})`. Two threes meet
here — the rung and the Galois generator — because odd power sums are conjugates. Consequences:
- **first digit**: a unit has odd augmentation, `n(3−n)/2` odd, i.e. `n ≡ 1, 2 \pmod 4` — **Kummer and the 2-adic mass law in
  one parity**; of the masses `≤ 12` only `6, 9, 10` survive, and `(6,6)` dies before any split;
- **second digit**: `(n−1)ΣT ≡ v(e₁) \pmod 2`;
- at `p ≥ 5` rung 3 is the functional equation `2σ₃f + f³ = 3fσ₂f` on the resultant alone;
- the quotient is a root of unity only for `n ≤ 3`; divisibility alone is weak (every interval has it).

## 3. The geometric proof, now five steps (§§95–96, 98)

On the `2^m`-gon, with the circle, Euclidean triangles, closed polygons and the tree: **energy** (`n ≤ 12`), **the unit
parity** (`n ∈ \{6, 9, 10\}`), **the polygon counts** (every `(3,m)` by the sieve, `(4,5)` by unit vectors), **the symmetric
hexagon** (`(4,6)`), **Pell** (`(5,5)`: `σ₃(a)/a` of modulus one is the half's own cocycle). The tree is used only to split.
The isosceles rule of §96 is no longer needed at rung 3 but remains the geometric reading of the mass law.

## 4. Why the constant is 12 and why there are cases (§97)

The energy step uses four facts (the pointwise triangle inequality and three Parseval sums), and the flat aligned profile
`|f| = |p₂| = |p₃| = \sqrt n` satisfies all four exactly when `n ≤ 12`: **no weighting of the summed argument beats 12.**
Read at one dilation instead — *some `c` with `|f_c|³ > 3|f_c||f_{2c}| + 2|f_{3c}|`* — the inequality kills every `n ≥ 6`
in every test (exhaustive `h ≤ 16` at `n = 6, 7`, sampled to `h = 512`), which with the duality for `n ≤ 5` would be a
two-step proof with no split; that **alignment conjecture** is `[M]`, its extremal set `\{3,5,8,16,26,30\}` on the 32-gon has
margin `0.734`, and its threshold `6` is exactly the smallest mass with two halves of three. `[X]` §97 first said no
pair-free set is flat; exactly flat sets exist for `n = 2, 3, 7`, all killed by the parity, none at the surviving masses.

## 5. The modular half (§§100–102)

**Transfer (§100).** Dilations permute the primes above `p`, so *the fraction of configurations silent at one prime equals
`(1/h)` times the average number of primes above `p` dividing one record* — exactly. With ℤ-safety(3) the norm of the record
is a positive integer bounded by energy, and `\mathrm{avg}_T|e_j(T)_c|² = C(n,j)` exactly (sign averaging), so the silent
fraction is `≤ \frac12\log_p C(n,3)`: a constant (`≤ 5/64` in the prize regime), unconditional, and the first link from the
proved half to the open half.

**TIV at rung 3 is a theorem (§101).** Pair-freeness makes the configuration space a product over the `h` antipodal
classes, additivity of the power sums makes their joint Fourier transform a product,
`Ĝ(α,β,γ) = Π_s(1 + 2ψ(βx_s²)\cos\frac{2π(αx_s+γx_s³)}{p})`, and `e₃ = 0` is a graph surface with `|Ŝ| = p` off the zero
frequency. Hence, **exactly**, `\#\{T : e₃(T) = 0\} = 3^h/p + E`, `|E| ≤ p\max_{≠0}|Ĝ|`. Each factor loses a fixed fraction
unless `βx² ≡ 0` and `αx + γx³ ≡ 0`, and the total loss is a subgroup exponential sum: additive characters on `μ_h`
(Bourgain–Glibichuk–Konyagin) and the sparse phase `αx + γx³` on `μ_{2h}` (Bourgain's Mordell estimate). For `h > p^ε`:
`\max_{≠0}|Ĝ| ≤ 3^h e^{−h/36}` and the count is `(3^h/p)(1 + O(p²e^{−h/36}))`, fixed size likewise. Exact at `p = 17`;
relative error `10^{−16}` at `p = 257, h = 128`.

**Improved by the geometry (§102).** The class factor is convex in `\cosθ`, so every frequency is bounded by the **shadow
frequency alone**: the modular error is the additive equidistribution of the subset sums of the fold subgroup `μ_h`, and the
signs never make it worse. The identity holds at every rung (`j = 3, 4` enumerated), rung `j` seeing the folds `μ_{2h/2^i}`.
For `h > \sqrt p + 1` Gauss and Weil replace Bourgain: `|θ| ≤ p²e^{−(h−\sqrt p−1)/18}`, every constant explicit — BabyBear
covered for `h ≥ 2^{16}`, Goldilocks (`h < \sqrt p`) not.

## 6. The three places, each with one sentence

| place | what decides | statement |
|---|---|---|
| archimedean | energy | an exact zero has at most 12 points, and no summed inequality does better |
| ramified | the unit's digits | `n ≡ 1, 2 \pmod 4`, then polygons, the hexagon, Pell |
| unramified | the fold subgroup's subset sums | the silent count is `3^h/p` up to `p²e^{−h/36}` |

*The fold is the whole story at every place.* That is the content of the band theorem restated: a self-similar coarsening,
an exclusion at the finest scale, and a correlation record; the continuous place bounds, the discrete place decides, the
statistical place counts.

## 7. Ledger of this arc

| statement | status |
|---|---|
| ℤ-safety(3) on every `p^a`-gon | `[P]` (§§79, 86) |
| the unit criterion; Kummer + mass law as one parity | `[P]` (§98) |
| the five-step geometric proof | `[P]` (§§95–98) |
| rigidity of the constant 12 | `[P]` (§97) |
| the alignment conjecture (one-dilation energy, `n ≥ 6`) | `[M]` (§97) |
| non-lacunarity of `F_T` (all rungs) | `[T-enum]` at `16, 32, 25, 27` (all), `49` (`n ≤ 7`); `[C]` in general (§99) |
| the transfer bound on `p`-silence, `≤ \frac12\log_p C(n,3)` | `[P]` (§100) |
| **TIV at rung 3**, `h > p^ε` | **`[P as marked]`** (BGK 2006, Bourgain 2005; ineffective) (§101) |
| TIV at rung 3, `h > \sqrt p + 1` | **`[P]`**, explicit constants (§102) |
| TIV at every rung `j < p` | `[P as marked]` (§102) |
| the prize's budget accounting re-read against §§101–102 | not done (fence) |
| the attack half | `[P as marked]` (unchanged) |
| **the prize** | **not proved** |

## 8. What would close the rest

1. **Non-lacunarity at rung 4** — the first open coefficient. The unit criterion generalizes to a cocycle
   `σ_j(f) ∈ (f, σ₂f, …)` with explicit coefficients; the finite step past a half of size 3 is the wall (§80).
2. **The alignment conjecture** — a Diophantine statement on the dilation group; its extremal cases live on the 32-gon.
3. **Effective TIV for `p^{1/3} < h < \sqrt p`** (Goldilocks): chase the constants in Heath-Brown–Konyagin / Shkredov.
4. **The prize's accounting**: re-read `THE_PROOF.md` §§8–9 and R537–R538 against §§101–102 — the corpus named the missing
   input as exponential sums over `μ_N`; §101 supplies them for the family of pair-free subsets; the identification of that
   family and budget with the prize's is the remaining audit.

**Safety(3) is proved on every regular `p^a`-gon. TIV at rung 3 is proved as marked, and explicitly for `h > \sqrt p`. The
prize is not proved.**
