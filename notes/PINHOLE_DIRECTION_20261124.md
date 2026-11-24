# The pinhole direction (2026-11-24)

Working note `notes/FOLD_KERNEL_HORIZON_20261123.md` §96 holds the derivations and tables; round note §265 and harness
`experiments/o026zzzi_forcing_adversary.py` bank the forcing adversary. This note states the direction in one place.
The prize is not proved.

## 1. The picture

- **Ray.** A line `s_u + λ s_v` in syndrome space. Its light at a challenge `λ` is the support `E` with `s(λ) ∈ Π_E`.
- **Mirror.** The fold `x ↦ x²`. Pushforward along squaring splits as `[2]_* O = O ⊕ L_{χ_2}` (even fold = trivial part,
  odd fold = Kummer part). On a singleton fibre (`x ∈ E`, `−x ∉ E`) the odd value is `±√y` times the even value: the signs
  are a `Z/2` gauge field, and the charge of `E` is its number of singletons. Twisted pairs `{x, ζ_{2^{t+1}} x}` become
  antipodal pairs after `t` folds, carrying a `χ_{2^{t+1}}` phase.
- **Pinhole.** The residual `R` left after removing the antipodal pairs (or full cosets) of `E`. Its radius `ρ = |R|`.
  The aperture is `a − 1`, the dyadic-absorption threshold (foldable ⟺ residual uniquely decodable, `n_1 ≤ a − 1`).
- **Image.** The bad set of the line: the configurations visible through the pinhole.

## 2. The pinhole law (measured at `a = 3`) `[T]`

Targets: common residual `R` plus `(e − ρ)/2` antipodal pairs avoiding `R`; the line forced through `⌊(2D − 1)/a⌋` of them
(linear in `(s_u, s_v)` once the challenges are fixed). `N = 16, 32`, `D = 8, 9, 10`, `p = 998 244 353`:

- **Open (`ρ ≤ a − 1`):** every bad support is a pinhole configuration, and a line that captures the family has exactly
  `C(N/2 − ρ, (e − ρ)/2)` bad challenges (21, 15, 56, 105, 91, 560, 35 observed; partial sub-families otherwise).
- ~~**Closed (`ρ ≥ a`):** the line collapses to correlated agreement~~ `[X]` (working note §96(l)): a forcing artefact.
  Lines built directly from the challenge law carry the full family at every `ρ`, and none is CA.

## 2a. The challenge law and the aliasing cutoff `[P]`+`[T]`

With `t_m = Σ_l R_l s_{m+l}`, the Hankel conditions of a pinhole locator `R(X) Q_P(X^M)` are `M(λ)_{j,k} = t_{j+Mk}(λ)`. A
binomial family needs every row but one (`j_0`) to vanish, possible iff a residue mod `M` occurs once among `0, …, a − 1`,
iff **`a ≤ 2M − 1`**; then `λ(P) = −ℓ_u·Q_P / ℓ_v·Q_P`. Lines built from this law have exactly `C(N/M − #cosets(R), q)` bad
challenges (`a = 3, …, 7`, `M = 2, 4`, `N = 16, 32`), all pinhole configurations, never CA. **The pinhole closes in scale,
not in radius:** for `a ≥ 2M` the rows alias (each residue hit twice) and no family exists. The minimal resolvable scale is
`M ≥ (a + 1)/2`; at `a* = 8193` that is `M = 8192`, the census's binding scale (the problem's "Planck scale").

One family per line and the cutoff under attack (§96(m)): two pinhole families with different residuals cannot share a
line (nullspace 0; otherwise only a degenerate point); at `a = 5` antipodal-pair targets (sub-Planck) are never amplified at
`N = 32, 64` while `μ_4`-coset targets carry exactly `C(N/4, 1)` (8 and 16).

Supporting measurements (§96(d)–(j)):
- spread targets are never amplified (`N = 16, 32`); every amplified support is gauge-neutral for an involution of `D_N`;
- Calderón–Zygmund stopping on the fold tree: on lines of radius `≥ e + 2` every amplified support is CZ-close; CZ-far
  extras occur only on lines one point from correlated agreement;
- twisted rays (neutral only after a fold) are either fully reflected (CA) or absorbed (no amplification).

## 2b. The hole and all-or-nothing (working note §96(n))

- **The hole `[T]` (§96(o)).** An aliased pair of rows carrying a pencil of functionals makes each configuration pay one
  determinant condition (the framework's piercing test, verified exactly against full lines). What passes for free: captures
  (configurations through the pencil's evaluation points) and a fixed-product class (density `≈ 1/n`). So the edge `a = 2M`
  has families, but not the full binomial. ~~Pascal's rule on the projective quotient line~~ `[X]`: not what this produces;
  the reconciliation with the census's twisted-layer weight is open.
- **All-or-nothing `[T]`.** A law line with 105 bad challenges keeps 105 along the law and drops to 0 after any one-coordinate
  perturbation off it. Families are exact subspaces of line-space; in `a` the count is a staircase with steps at `a = 2M + 1`,
  and `a* = 8193` is the step where the `M = 4096` family vanishes.
- **Local search is blind `[T]`.** Parallel tempering finds the family at `N = 16` but not at `N = 32, 64`; with no
  gradient towards coherence, its zero spread excess is weak evidence.

## 3. The conjecture `[C]`

**Pinhole law at every scale.** For a line `ℓ` and a dyadic scale `M`, a support is visible only through a pinhole: `E` =
(union of `μ_M`-cosets) ∪ `R` with `|R|` within the scale-`M` aperture. With the pinhole open, the bad set is the binomial of
the cosets visible through it; one unit beyond the aperture, the line is CA. The census `C(N/M + 1, D/M − 1)` is the pinhole
count maximised over the pinhole position, the `+1` being the hole at the ramified point (§52).

If this holds, the safety half reduces to:
1. the pinhole law at every scale with challenge-aligned lines (for `a ≥ 4` the challenge of a pinhole configuration is fixed
   by a rational map, round note §260(e), Lemma C);
2. nothing passes outside a pinhole (the spread side): every adversary built so far supports it at `N ≤ 32`.

## 5. Architecture: Duursma classification + one analytic step (GRH) `[C]`

**Strata of lines** (each with its Duursma signature for `C' = RS ⊕ ⟨u, v⟩`, working note §96(w)):

| stratum | definition | Duursma `P_{C'}` | count | status |
|---|---|---|---|---|
| clean | no bad challenges below excess 2 | `P = 1` (`C'` MDS) | 0 | `[P]` |
| coherent | line in a law subspace `W_α(R, M)` or a Schubert cell | inner zeros near the critical circle | exact binomials `C(n − i, q − i)` | per family `[P]` (§96(q)–(s)) |
| near-CA | line inside an `(e + 1)`-plane | inner pair at `|t| ≈ 2.8–4.8` | simplex, `≤ C(e + 1, e)` per plane | `[P]` |
| spread | everything else | inner zero far from the circle | forced + glass in every test | **open** |

**Steps.**

| step | statement | status |
|---|---|---|
| 1 | classify every line by `P_{C'}` / law subspaces | largely done: per-family converse, one family per line, normal-bundle rigidity, Schubert values `[P]`+`[T]` |
| 2 | coherent count = census `C(129, 63) = 2^{125.12}` at the Planck scale `M_P = 8192` | structure `[P]`; twisted-layer weight reconciliation open |
| 3a | **descent lemma**: every bad support pays its full field cost or descends to an incidence on the Planck quotient (129 points with the hole, over `Z[ζ_256]`) | structured side descends exactly `[P]`+`[T]`; spread supports have no full fibre (sub-Planck), so they need the refined descent: quotient multiset × character sums over `μ_M` cosets (§96(y)) — **open** |
| 3b | under GRH for the Hecke L-functions of `Q(ζ_256)`: spread `≤ 2^{126}` for every line, for all split `r` outside an explicit exceptional set `𝓔` | `[C]`, conditional |
| 4 | `r ∉ 𝓔` for BLS12-381: a finite lattice-membership certificate over `Z[ζ_256]` | feasible after 3a |

**Accounting.** The 1.74-bit margin constrains only step 2, which must be exact. Step 3 needs only `≤ 2^{126}` against a heuristic
size `≈ C(N, e) r^{−(a−1)} ≈ 0`, so it can absorb `poly(N)`, log and GRH-constant losses.

**Why GRH, and why a fixed prime is delicate.** Duursma's own Riemann hypothesis fails for `C'` (the exceptional pair at `T ≈ 1/q`,
`T ≈ 1` on every bad line), and Deligne is already a theorem whose obstacle is Betti numbers `≈ 2^N`. The analytic input is GRH
for Hecke L-functions of `Q(ζ_{2^k})`, which control character sums over `μ_N` cosets (Gauss and Jacobi sums are Grössencharacter
values at `𝔭`) and the distribution of the transversal resultants mod `𝔭`. GRH speaks about averages over primes, so the theorem
shape is "for all split `r` outside `𝓔`", with `r ∉ 𝓔` checked separately. In the full field (`n_K = 2^{19}`, `log d_K ≈ 7·10^6`) GRH
error terms are useless at `x ≈ r`; after descent the degree is `2^7`. The result would be conditional on GRH.

## 4. Next

- Reconcile the census's twisted layer (`C(128, 62)`, weight `3.871·C_1`) with the determinant mechanism: which lines realise it, and with what count per line.
- Prove the cutoff for all lines, not only rank-1 constant-row families.
- The pinhole law at scale `M = 4` (targets from `μ_4`-cosets plus residual).
- A proof of the open count: the polyphase reduction (§260) turns a pinhole line into a line of the folded code with a fixed
  residual; the count is then the number of `D/M`-dimensional coordinate choices, which should follow from the defect
  filter `K_R`.

The prize is not proved.
