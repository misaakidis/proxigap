## 2026-12-03 — Fold axes, the orthocentre, and the groups on the polygon (round note §362)

- `[P]` The sign is translation by `n/2` and the mirror is inversion. Both fixed labels square to `1`, so the two axes fold onto one. The trace keeps the even wing and the relative norm of the two wings is quadratic.
- `[T]` All `3584` altitude triples of the `32`-gon fold to non-concurrent triples. Klein orbits have size `4` except two orbits of size `2`. The affine group has order a power of `2`.
- `[P]` The rotation groups of the tetrahedron, octahedron and icosahedron have orders divisible by `3`, so they do not embed in that affine group and do not explain the symmetric, mirror, periodic, or orbit-pencil families. The BLS12-381 scalar is `1` modulo `2^{20}`.
- **Next action.** Unchanged from §361: the safe side is still that no condition other than the group law is cheap. The Platonic solids are not that condition.

## 2026-12-09 — Session synthesis: the fold at the prime (§§385–392)

- **Read first:** `notes/THE_FOLD_AT_THE_PRIME_SYNTHESIS_20261209.md` — the picture (pole to infinity, light cone, fold), the table of results §§385–392, and the conjectured mechanism `[C]`: at a fixed prime the shifted-label curve meets torus subgroups only where characteristic 0 forces it, because extra meetings are codimension-≥2 events paid in the norm of an elimination ideal supported on small primes.
- **Guessed proof.** Prize ⇐ `W ≤ 3.12` off the structured set (§390) ⇐ no non-structured point of `C_{256}` on a codimension-≥`1.26 s` short-character subgroup (§391) ⇐ effective fixed-prime Bombieri–Masser–Zannier: `log₂ N(J) < log₂ r` once `k ≥ 1.26 s` relations are imposed.
- **Next action.** `N(J)` versus the number of relations `k` at `n = 16, 32`; `S_32` and `W` on it; literature on effective unlikely intersections and their reductions mod `p`.

## 2026-12-09 — Bad poles are unlikely intersections (round note §392)

- `[P]` Relations at `β` = the curve `β ↦ (β − y)` meeting subgroups of `𝔾_m^n`; by Bombieri–Masser–Zannier the rank ≥ 2 poles form a finite set of bounded height (`|S_16| = 9,952`). Accidents are vertical: a prime must divide the gcd of two resultant norms (odd part 1 in 95.5% of triples at `n = 16`).
- **Next action.** A fixed-prime BMZ: `r ∤ N(J)` for configurations of short characters at `n = 256`; equivalently lemma (R).

## 2026-12-09 — W is phase dependence; one remaining lemma (round note §391)

- `[P]+[T]` `1 + W(β) = E_{χ,ψ,θ}∏(1 + cos φ_y)` exactly. `[X]` The fold recursion (dropping wing differences) gives 3,498.6 at every pole. `[P]` A bad pole needs `k_s ≥ 1.26 s` independent relations at some scale.
- **Next action.** Lemma (R): `W ≤ 3.12` off the structured poles, via a per-pole bound on medium relations (Stepanov / large sieve, or rank/Bézout over swap-rich subspaces).

## 2026-12-09 — Fibre² ≤ energy; the budget is one bit above √diagonal (round note §390)

- `[P]+[T]` Parseval at `r`: `max|F| ≤ √E_N`, `E_N/C − 1 = Σ_s m_s(β) w_s`, `w_s ≈ 2^{−2s}` (exact check). `½ log₂ C(256,128) = 125.84` vs budget 126.86: a pole is safe once `W(β) ≤ 3.12`, uniformly in swap length.
- **Next action.** A crude rigorous bound `m_s(β) ≲ 2^{2s−3}` for `5 ≤ s ≲ 40` off the structured poles.

## 2026-12-09 — Northcott–Liouville and the rank/Bézout mechanism (round note §389)

- `[P]` Bad poles are shadows of small algebraic points; Liouville seals while `φ(n)·m(s) < log₂ r`, and `D·h` is fold-invariant. A separation bound for every `s`, with cofactors, seals 4-swaps at `r` for `n ≤ 32`.
- `[P]+[T]` Relations at a pole form a swap-rich kernel subspace; heavy poles are characteristic-0 kernels (210/210 structural pairs at the horizon); rank-`k` accidents cost `k − 1` resultants (Poisson extremes).
- **Next action.** Simultaneous resultant divisibility at `r` (rank ≥ 2, `4 ≤ s ≤ 31`); 4-swaps at `n = 64`.

## 2026-12-09 — The swap gas and a Landau-type orbit bound (round note §388)

- `[P]+[T]` Per-pole swap counts = characteristic-0 clusters + accidents; `Var/mean − 1 = M₂/M₁` for an ideal gas. Structure share 7.41, 0.63, 0.04 for `s = 3, 4, 5`; Poisson for `s ≥ 5` at the `n = 16` horizon.
- `[T]` 4-swap clusters per product class double per level (3, 7, 14 at `n = 16, 32, 64`). `[P]` Each Galois orbit holds at most `⌊B/log₂ r⌋` accidents.
- **Next action.** 4-swap clusters at `n = 128` (class 1, in C): do they keep doubling? Then equidistribution of one Frobenius over the swap family at fixed `r`.

## 2026-12-09 — No 3-swap accidents at r, through level 256 (round note §387)

- `[T]` Exhaustive census of all 56,228,361 3-swap poles on `μ_256` mod `r`: 0 accidents, 14,234,376 characteristic-0 pairs (control prime: chance rate). With §386: at `r`, 3-swap coincidences are exactly the characteristic-0 ones for `n ≤ 256`.
- **Next action.** The s-swap census for `4 ≤ s < 32` (sampled seal edge: `n ≤ 64` at `s = 4`; random swaps per pole cross 1 at `s = 32`).

## 2026-12-09 — Light-cone geometry and the seal through level 128 (round note §386)

- `[P]` Over `F_r` the circle is the hyperbola `uv = 1`: the group law is the light cone, the mirror swaps the rays, the fold doubles rapidity, the 3-swap pole is the Laguerre slope `v(Δ)/u(Δ)`. Swap polynomials are self-inversive; Cayley makes them real over `K⁺`.
- `[P]+[T]` A 3-swap accident at `r` is a nonzero light-cone area in `𝔭`; the product formula with area ≤ lengths, `‖c‖² ≤ 8`, and a Jensen deficit (`Σ R² ≥ 8`, exact) seals every level `n ≤ 128`. Only the last fold (256) can leak. `r + 1` contains a 164-bit prime.
- **Next action.** Level 256 (the tail `m(y) ≥ 1.99`) and the seal for `s ≥ 4` via `Res(Q, Q′)`.

## 2026-12-08 — 3-swap poles are cyclotomic phases (round note §385)

- `[P]` `β = Δ*/Δ` with `Δ = Σ_A y − Σ_B y`; swaps share a pole iff `Δ'/Δ ∈ K⁺`. Pole to infinity turns the fibre into the group-law fibre of `σ_β(μ_L)`.
- `[T]+[X]` Per-pole multiplicity ≤ 5 at `n = 32, 64`; the "50" is a rotation-class count. Descended poles are exactly the `σ`-stable ones; 448 heavy poles at `n = 64` have neither descent nor symmetry.
- **Next action.** Enumerate the sporadic solutions of `Δ'/Δ ∈ K⁺ ∖ ℚ` at `n = 64, 128`; at `r`, count short `x − x̄` divisible by `𝔭`.

## 2026-12-07 — Angular/radial split of coincidences (round note §384)

- `[P]+[T]` The s-plane at r splits into ℤ/2^32 (angular: torsion, rotations, reflections, group law; handled by dyadic rigidity) and the odd torus (radial: the fold permutes it). Fibres are contained in odd-torus fibres. At chiral poles the counts match exactly (3-subsets 50/50 and 0/0; 4-subsets 12,596/12,596 and 0/0). At the achiral half label the radial part is degenerate and the angular condition cuts it.
- **Next action.** Prove radial anti-concentration at chiral poles. This is the one remaining arithmetic lemma, and it is invariant under the fold.

## 2026-12-07 — Fibre recursion, saturation, chirality (round note §383)

- `[P]` Fibres are Johnson-scheme codes whose distances are swaps. The bound is unconditional for ≥ 72% of poles; an earlier "all but `2^{−4.5}`" claim is `[X]`. The fibre recursion with partition by short-swap labels gives `2^{118.7}` at the heaviest pole (|Z| = 28 on `μ_64`).
- `[T]` 3-swap multiplicities saturate at 50 (n = 64, 128 in characteristic 0; n = 256 at r). They are Galois-equivariant and mirror classes pair exactly; strict localization is `[X]`. Reflection collisions occur only at achiral poles (`β² ∈ μ_L`, the half labels).
- **Next action.** Prove saturation from dyadic rigidity (antipodal cancellation of vanishing sums). Then 4-swap saturation, and medium-swap sparsity (sizes 5–38) at chiral poles.

## 2026-12-07 — Characteristic-0 descent and the exact fibre form of (B′) (round note §382)

- `[P]+[T]` Rich lines of split locators are folds in characteristic 0 (Bézout plus cubing, threshold 6; the observed threshold is 4). (B′) is exactly `Θ(Λ'_β) ≤ 2^{37.9}`, via fibre ≤ `(4/π)^{255}Θ`.
- `[T]` At `r`: 3-swap roots carry ≤ 50 swaps at every off-domain `β`; 4-swaps number 96 at the heaviest roots and 0 at random `β`. Half labels have fibre `2^{115}` (corrected from `2^{122}`). The moment route is retracted `[X]`.
- **Next action.** The exponential-scale inverse Littlewood–Offord bound for the discrete-log vector of `β − μ_256` in `ℤ/(r−1)`. This is the remaining arithmetic step, at the Weil scale. Also remove the Ritt caveat in the descent lemma.

## 2026-12-04 — The Lagrangian picture (round note §381)

- `[P]+[T]` With the challenge as time: the heard row along a pathline has degree `ε − 1`, so straight pathlines are flat classes (§378) and curved ones spread over classes (the births). A pathline carries at most `ε·n/t` colours (visit conservation), with equality only for power maps. The vertex is the label space, and pole-value trajectories are §360's Möbius graphs.
- `[T]` Bending the orbit pencil with any third pole, dihedral ones included, drops 502 colours to at most 2.
- **Next action.** The births: bound how many curved pathlines of one line can each carry a colour. Then (B′): how many points of `Γ` a straight trajectory can cross.

## 2026-12-04 — Lüroth hulls and the swap census (round note §380)

- `[P]+[T]` The mechanism in one line: a family costs (its rung in its Lüroth hull `F(g)`) − 1 linear conditions. The domain admits only those `g` whose fibres lie in it, and the torus waives only the group law. The rule is tight on every family tested, and the fold of each family is detected automatically.
- `[P]+[T]` Conjecture B's energy is a swap census (`V_U(β) = V_{U'}(β)` iff `β` is a root of `(V_A − V_B)/X`). Exhaustively over every pole at three primes, the excess sits at reflection fixed points (`μ_{2L}`) and 3-swap roots.
- **Next action.** Enumerate the `2^{34.8}` 3-swap roots at `r` (a C program with an external sort) for pile-ups, and the births.

## 2026-12-04 — Heard-row pricing for every line; the smooth torus of r (round note §§378–379)

- `[P]` Every line's witnesses split by heard row `ψ = [H_vΛ]`. A class with ≥ 2 colours needs codim `≥ c − 1` (in fold hulls: `⌊a/M⌋ − 1`). The rank-R lemma makes a minimal rich class unique per core. The conditions are Hankel kernels of the line's pole moments, and the group law is the pole set `{0, ∞}`.
- `[P]+[T]` `r − 1` is fully smooth (primes below `2^{28}`). Two-label cyclotomic ratios have zero torus coherence at `r` (all 255 gaps), and the group law has index `2^{246.86}`. The spectrum outside the group law and cores is random-like.
- **Next action.** The two remaining pieces: the energy of pole-value subset products in the full torus (Conjecture B, Weil scale) and the births (split locators on the generic witness scroll of degree `a` and codimension `a − 1`).

## 2026-12-04 — The scroll conjecture fails as stated; restricted flatness (round note §377)

- `[T]+[X]` Curved lines (`D = 2`, `Π` everything) through 7 antipodal or reflection witnesses carry 56 colours at `n = 16`, more than the 18 that §376's conjecture allows. Their restriction to the fold flat is flat (`{0:2,1:1}`), and they carry the Nyquist families.
- `[T]` The flat attack is rigid: keeping a 3-dimensional part of `V_0` forces the orbit pencil, and keeping 2 dimensions kills every colour. The unstructured excess is local (21/26 new colours one swap from a prescribed witness, at most 7 per line).
- **Next action.** Restricted flatness: characterise the flats `Φ` on which a restricted Hankel pencil can be flat (conditions on `(u, v)`), and check that they are the fold, dihedral and group-law flats of the block economy. Then the census is the split-locator count of those flats.

## 2026-12-04 — Pivot root budget and Kronecker flatness (round note §§375–376)

- `[P]+[T]` Around one witness at `3M`, two-fibre neighbours lie in the kernel of the `M × 3` fold matrix `S_T`. At rank one the kept points are roots of one `P_T` of degree `< M`, so the total shortfall is at most `M − 1` (sharp at `n = 64`). Four labels give at most `M + 1` profiles, and one pivot carries at most `2^{58.35}` colours.
- `[P]` The tensor criterion is a Hankel pencil `H_u + γH_v` (`a × (t+1)`). The Kronecker minimal basis gives a flat `Π` and a scroll of degree `D`, and colours ≤ `a − D` + split locators in `Π ∖ V_0`. For `D = 1`, every split locator in `Π` is bad.
- `[T]` Random lines are curved (`D = a`). The orbit pencil is flat: `{0:4,1:1}` at `n = 16`, where `Π` is the group-law hyperplane and 504/504 split locators are bad, and `{0:10,1:1}` at `n = 64`.
- **Next action.** The scroll conjecture (curvature never helps). Test it at the `n = 16` horizon by searching for curved lines with more colours than the dimension count. Then count split locators in flats of small codimension (line-free; prices the economy and (I)).

## 2026-12-04 — Polyphase rank above 1 never helps (round note §366)

- `[P]` Normalising on the defect `S` (`s ≤ k`) gives an exact reduction: `T` bad iff `(u+γv)/R_S` agrees with a degree-`< k−s` polynomial on the full fibres. The polyphase rows split exactly, and a generic projection shows any line is dominated, per defect, by a rank-1 label line at label rung `≥ ⌈(a+1)/M⌉ − 1`.
- `[T]` Exact at `n = 64`; a generic second row kills all of the orbit pencil's 186 challenges.
- **Next action.** (G2): bound the gain from many defects at once and from supports with fewer than `a/M` full fibres (spread supports).

## 2026-12-04 — The mechanism, consolidated (round note §365, `notes/THE_MECHANISM_20261204.md`)

- **Read this first:** `notes/THE_MECHANISM_20261204.md` states the whole picture: Riemann–Roch on the polygon priced by the torus. Rung = `M·(blocks) − 1`; core and pole free, group law `log₂ L`, coefficients `log₂ |F_coef|`. The attack at `3M − 1` is `[P]` (BLS12-381: `δ* ≤ 0.488282`). Safety at `a* = 3M_c` (12288) holds modulo (G) geometric completeness and (I) incoherence.
- `[P]+[T]` The pricing lemma now covers every pole configuration (confluent Vandermonde, `Q ≤ b′` gives at most one challenge).
- **Next action.** (G) for polyphase rank `> 1` (heard rows plus the pole column) and for spread supports; (I) through the Stickelberger factorisation of `𝔭` (Jacobi sums).

## 2026-12-04 — Residue coherence: how the prime enters (round note §364)

- `[T]+[P]` At the Fermat prime 65537, the reflection ratio is coherent (dlog constant mod `2^8 = L`) exactly for `c = α²`, where the poles coincide and the condition becomes a product of labels that can never equal 1 (0 accidents). All other grid pairs are incoherent (depth 0).
- `[D]` A condition costs log₂ of the smallest torus coset holding its values; the group law is the one coherent condition. The prime enters through the subgroup lattice of its torus (factors of `r ∓ 1`): Fermat all tower, Mersenne on the circle group, BLS12-381 with 2-adicity 32 and an odd part ≈ `2^{223}`. Conjecture B becomes "no condition other than the group law is coherent".
- **Next action.** Test the circle (Mersenne) analogue of the group-law block and the orbit pencil; classify coherent conditions on the tower via power-residue symbols / Jacobi sums (the generators of `𝔭`).

## 2026-12-04 — The missing butterfly at level 256 (round note §363)

- `[D]` Two signs: the geometric sign survives modulo `r`; the Galois sign (wing swap of the fold) is lost, one bit per level. Butterfly descent is the norm argument level by level, so the prime absorbs about 7 butterflies (`S = 108`), up to level 128.
- `[T]+[M]` At level 256, cyclotomic pole relations (reflection, half-turn) hold for random subsets at chance rate `1/p` per sign, the same as at level 128 (primes up to 786433, up to `6·10^6` samples). At BLS12-381 that is about `2^{−12.3}` accidents per line.
- **Next action.** The open case is poles that are general elements of `F_r` (no cyclotomic identity). Alternatively, write the binary-track Lean certificate predicted by §361.

## 2026-12-04 — The cheap block is the group law (round note §361)

- `[P]+[T]` Additive orbit pencil: on an `F_2`-subspace fibred by a subspace polynomial, labels with equal **sum** give rung `3M − 1` (checked exactly in `GF(2^{20})`). The product on `μ_n` and the sum on subspaces are the same block: the domain's group law.
- `[D]` Block economy: rung = `M·(blocks) − 1`; core and pole free, group law `log₂ L` bits, coefficients `log₂|base field|` bits, budget `log₂(ε|F|)`. It reproduces BLS12-381 (12287) and koalaIRS12 (8703, the better.codes record) and predicts rung 49151 for the better.codes binary profile (119.54 bits against the current 128.00).
- **Next action.** Write the binary orbit pencil as a Lean upper certificate (the KoalaBear `OrbitPencil.lean` is the template), if the user wants to submit. On the safe side, prove that no condition other than the group law is cheap (Conjecture B, §360).

## 2026-12-04 — The counting step: exact symmetric part, generic energy (round note §360)

- `[P]` With minimal poles the bad pole values lie on a Möbius graph through the origin. Dihedral dependencies are lines through it, and their exact census at BLS12-381 is at most `2^{123.1}` above rung 12287 (3.73 bits under the budget).
- `[M]` Generic pole pairs: energy exactly `#U` (no collisions) at `L = 16, 32, 64`. Only dihedral pairs on lines through the origin concentrate.
- `[C]` Conjecture B (energy form) plus Parseval gives `≤ 2^{121.3}` generic bad subsets per line, 5.5 bits under the budget. Positivity over `F_r` cannot prove it: the family is below `r` and the budget is `≈ √r`, the Weil scale.
- **Next action.** Compute the energy exactly with fold transfer matrices at larger `L`; look for a label-side (unitary-fold) positivity argument for Conjecture B.

## 2026-12-03 — Pole-aware heard-rows lemma for orbit-type lines (round note §351)

- `[P]` Residue formula: `D_j(U, 1/(Y−β)) = −β^j/V_U(β)`, `D_j(U, 1/Y) = −[j=0]/V_U(0)`, `D_j(U, Y^m) = h_{m+j−N+1}(U)`. The bad set is the preimage of a fixed determinantal set under the invariant map `U ↦ (x_0, x_β, h_s, …)`, where only the product invariant `x_0` is torsion-valued.
- `[P]` Lines with simple poles `P` and polynomial parts of degree `≤ k′` need `|P| ≥ b′ − 1` poles to have two challenges at label rung `b′`, and bad `U` pay `≥ b′ − 2` field-valued conditions per product class. The core reduction is exact (full rung `M(b′+1) − 1` ↔ label rung `b′`), so orbit-type families pay `⌈(a+1)/M⌉ − 3`. `[T]` Constructive checks at `L = 16`.
- **Next action.** (1) Extend the dimension count to higher-order poles and polynomial parts (where palindromic families live). (2) Prove the counting step: multiplicative independence of `V_U(β)` on subsets of `μ_L` up to dihedral symmetry. (3) Polyphase rank `> 1` via §312.

## 2026-12-03 — The three-block conjecture at the label horizon (round note §350)

- `[D]` Block accounting: the rung is `M·b − 1`, with core and pole free, the product at `log₂ L` bits and each top coefficient at `log₂|F|` bits; palindromic families buy two blocks per paid coefficient at half the entropy.
- `[T]` At `L = 16` (label rung = full rung after dividing out the core), the orbit pencil gives 504 at rung 2 and 0 at rung 3. Random, rational, constructive and hill-climbing searches stay at the generic count, and the one excess (21, reflection pool) is the two-block pencil.
- `[C]` Conjecture: `a* = 12288` at BLS12-381 (rates 1/2–1/8), `6144` at 1/16.
- **Next action.** Prove the pole-aware heard-rows lemma (a family bad at rung `a` pays `⌈(a+1)/M⌉ − 3` field-valued conditions) and redo the safety budget at 12288.

## 2026-12-03 — The orbit pencil attacks rung 12287; answer point 8193 retracted (round note §349)

- `[P]` Over `N = k/M + 2` fibre labels with a fixed product, the line `f_2 = −R/(z−α)`, `f_1 = R·V_{U_0}(z)/(z(z−α))` is bad at `γ(U) = ΔV_U(α)/α` with agreement `k + 3M − 1`. The core, the product and the free root `α` are the three blocks. Taken from the better.codes `OrbitPencil` record.
- `[P]+[T]` At BLS12-381, `M = 4096`: averaging over `α` gives more than `r·2^{−128}` distinct bad challenges at rung 12287, so `δ* ≤ 0.488282` and **`a* = 8193` is retracted `[X]`**. Rates 1/4 and 1/8 also reach 12287; rate 1/16 reaches 6143. Exact checks at `n = 256, 512`.
- **Do not** cite safety at 8193, the CONDITIONAL_SAFETY theorem, or the Nyquist answer-point reading as live.
- **Next action.** Re-derive the safe side with off-tower records (a free pole `α ∈ F_r`), starting from the `(256, 3)` cell. Look for a fourth cheap block, and find the first rung above 12287 where a census bound can hold.

## 2026-12-03 — Galois averaging over the primes above r (round note §348)

- `[P]` Power maps permute the configurations and the primes above `r`, so the embedding drops out: accidents at the prize prime equal the average of `#\{𝔓 | r : 𝔓 | α_C\}`, at most `log|Norm α_C| / log r` per power-map orbit.
- `[P]+[T]` With energy `108` there is no accident at level 128, at most one per orbit at 256, and a density of at most `1.33 %` at any level. The bound is attained at small primes.
- **Next action.** (H1) is the divisibility of the orbit norms (Theorem A resultants) by `r`; the averaging cannot make it exponentially small. Try level 256 on the higher layers of (H2) with an averaged census bound. Safety at 8193 remains open.

## 2026-12-03 — Cubic line capacity of the doubles (round note §347)

- `[P]` Contracting the pencil's two blossom tensors with an `(m−2)`-core leaves a line of cubics. Mean completions per base are at most `1 + 3K/(n'−m+2)`, with `K` the number of near-CA sets per core.
- `[P]+[T]` At level 128 a trace-energy bound and a real-subfield norm show that `F_r` adds no collinear cubic locators. The census gives `K = 3`, hence `1.129 ≤ 1.560`: layer-one (H2) holds. Schrijver's three-point SDP gains only `0.005 %` over Delsarte at `J(32,15)`. Do not repeat it.
- **Next action.** Carry the contraction to the higher layers of the inherited census, and prove `K ≤ 3` at every dyadic level (three complete fibres of a cubic map in `μ_{2^k}`). Safety at 8193 remains open.

## 2026-12-03 — Unbalanced moment tensors (round note §346)

- `[P]` With one extra exceptional deletion the unknown locator lies in an explicit affine pencil. The cyclotomic parity split gives uniqueness for either imbalance in characteristic zero.
- `[P]+[T]` A 56-label core at the prize prime recovers two constant and one reflection deletion. The local arithmetic check admits the mixed/even phenomenon at the small-field horizon.
- **Next action.** Extend the named-prime rigidity to larger or opposite unbalanced markings and charge the corresponding middle-range deficits. Safety at 8193 remains open.

## 2026-12-03 — Coupled phase tensor at each fold (round note §345)

- `[P]` The selector contracts a joint phase tensor through its coarse and checkerboard channels. The carry sign is exact and the checkerboard energies bound the bias.
- `[P]+[T]` Uniform marginals need not give a uniform record under coupled restrictions. On the 128-label fixture a coupled phase constraint gives 600 against the uniform mean 564.
- **Next action.** Bound the checkerboard tensor for joint constraints in the actual middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Complement identity for forced phases (round note §344)

- `[P]` The record bias is exactly the centered score on excluded phase pairs times the product of the excluded-to-retained ratios.
- `[P]+[T]` Forcing in reference-zero cosets bounds the exclusions by forced-label and defect counts. Forcing in a reference-hole coset can leave only a few phases. One-phase exclusions on the 128-label fixture give biases `+36/49` and `-12/49`.
- **Next action.** Count the diffuse and localized rotation families in the remaining middle range. Safety at 8193 remains open.

## 2026-12-03 — Fold detail correlation of the product record (round note §343)

- `[P]` Selector bias is the scale-by-scale correlation of the profile detail with the negacyclic product of the two phase details.
- `[P]+[T]` Complementary dyadic balances can give a uniform relative record even with two nonuniform forced phase sets. Aligned filters on the same fixture give an upward bias of `44/3`.
- **Next action.** Bound the simultaneous phase imbalances of the real middle-range representation families. Safety at 8193 remains open.

## 2026-12-03 — Fold-time tensor balance (round note §342)

- `[P]` The normalized convolution and biharmonic source commute with quotient averaging. The source sums to boundary flux at each level.
- `[P]+[T]` The fine energy tensor splits into coarse and positive detail tensors. Antiperiodic Green functions bound the selected peak by the energy lost across scales.
- **Next action.** Estimate the fold losses of the actual middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Torsion fibre collisions and endpoint poles (round note §341)

- `[P]` The endpoint local degrees give an exact intersection budget for coincidences with a rotation, with an extra resonant deduction when the corresponding leading term cancels.
- `[P]+[T]` Full torsion fibres with endpoint degrees summing above the map degree force a power map up to an output change of coordinates. The mirror sits at equality. The complex reciprocal pole has an exact chord energy.
- **Next action.** Determine the endpoint orders of the pencil fibre functions on the remaining families and use the partial full-fibre inequality. Safety at 8193 remains open.

## 2026-12-03 — Exact punctured CA cover (round note §340)

- `[P]` When one joint agreement set contains all joint witnesses, puncturing it in just enough places gives an exact CA union for the MCA set at the same agreement size.
- `[P]+[T]` Detached slopes have binomial multiplicity in that cover. At 8193 with a common set of exactly the threshold size, the cost is less than 65. One- and two-puncture horizons pass.
- **Next action.** Bound CA on the needed punctured domains and extend the cover to pencils with dispersed joint supports. Safety at 8193 remains open.

## 2026-12-03 — Final phase norm for mixed-pair incidence (round note §339)

- `[P]` The quadratic norm is a two-term interference law. A direct relative trace and a weighted Cauchy bound retain phase loss uniformly over the odd pivot.
- `[P]+[T]` The two bounds eliminate 65,004 of the 99,156 residual triples of §338. All 34,152 remaining scalar tests pass at the prize prime.
- **Next action.** Use a related arithmetic certificate on larger core constraints or obtain the missing joint bound for the middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Subfield trace inequalities for mixed-pair incidence (round note §338)

- `[P]` Conditional mean squares retain cyclic autocorrelations. The first norm bound is `(S²−2C²)^32`, followed by the same inequality on the dyadic tower.
- `[P]+[T]` These bounds eliminate 234,528 of the §336 residuals, leaving 99,156 scalar checks, all passing.
- **Next action.** Extend these arithmetic inequalities to larger core constraints, where the middle-range support tally is still open.

## 2026-12-03 — Projective closure and the dyadic chord law (round note §337)

- `[P]` Mixed-pair incidence is a chart-invariant cross-ratio comparison. At the prime above 2, unequal chord-product valuations give the determinant valuation exactly. Ties in every ordering require the two dyadic distance matrices to match.
- `[P]+[T]` The distance-based norm cut excludes 25,047 above-energy triples, recovering most of the ramified exclusions of §336. This is a local incidence result.
- **Next action.** Extend the projective and ramified constraints to larger cores in the outstanding middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Cyclotomic trace energy and modular incidence (round note §336)

- `[P]` Trace energy and a uniform ramified norm factor rule out mixed non-reflection triples of energy at most 16. Higher energy requires two independent exponent collisions.
- `[P]+[T]` Out of 128,024,001 normalized triples, 333,684 need the scalar check. All pass at the prize prime. This gives another proof of the prime-specific rigidity of §320.
- **Next action.** Seek comparable arithmetic cuts for larger core constraints in the outstanding middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Least biharmonic action with observed reflections (round note §335)

- `[P]` Green responses have an exact signed cross term. The least-action profile constrained at observed reflections is their unique linear combination.
- `[P]+[T]` Conditioning on two observations and an energy bound certifies a selected count below 22 in a 128-label fixture. The unconditioned bound still permits 25.
- **Next action.** Obtain uniform energy bounds and observations for the actual middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Product-selector defect charge under forcing (round note §334)

- `[P]` The two relative phase multipliers for a product record are odd. On phase pairs in `U × V` a defect location is selected at most `min(|U|,|V|)` times.
- `[P]+[T]` The positive fine charge is bounded by the defect convolution mass on the selected coset times that multiplicity. A forced 128-label fixture agrees exactly with the phase formula.
- **Next action.** Cover or weight the actual middle-range representations by these phase families and deal with their coarse profiles. Safety at 8193 remains open.

## 2026-12-03 — Cyclic biharmonic profile and symmetry defects (round note §333)

- `[P]` The biharmonic source of the reflection profile is `(La)*(Lb)`. Variation within a subgroup coset is the convolution of the two fine masks.
- `[P]+[T]` The quartic Green function and its difference give conditional bounds from the coset mean or another profile value. The two-defect fixture gives an exact response on one coset.
- **Next action.** Bound symmetry defects and selector positions on the remaining middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Balanced deletion recovery and the joint deficit (round note §332)

- `[P]` Any equal numbers of constant and reflection deletions are uniquely recovered from a full moment sequence and an interior one on the same core.
- `[P]+[T]` Six deletions of each type pay the ordinary-charge deficit below `0.000101436·C_1` for the stated high mixed range. The sixth forest level fits the extended covered classes below `11.199981·C_1`.
- **Next action.** Handle the residual middle states with few deletions of at least one exceptional type or smaller total exceptional count. Safety at 8193 remains open.

## 2026-12-03 — Two-reflection correlation plane and integer refinement (round note §331)

- `[P]` The sum and difference of two centered reflection profiles are orthogonal. Their norms, hence the Bessel ellipse, are fixed by the translation autocorrelation of the stationary holes.
- `[P]+[T]` Four occupancy cells retain the exact binary count. The exponent residue filters the product-selected record on the same conditional family.
- **Next action.** Bound the conditional coefficients over the relevant stationary sets in the middle-range families. Safety at 8193 remains open.

## 2026-12-03 — Reflection forest overlap at five scales (round note §330)

- `[P]+[T]` The composition of two reflections gives the cycle length in the joint histogram. A forest of these overlaps deducts more than `0.003917·C_1` from the uncoupled charge.
- `[P]+[T]` At 26 empty pairs, the exception budgets rise to 22 with pinned mate absent and 19 with pinned mate present. The covered states and the 14/14 class fit below `11.199931·C_1`.
- **Next action.** Count middle-range supports above the state budgets by their joint compatible label images. Safety at 8193 remains open.

## 2026-12-03 — Joint Boolean support and twist projection (round note §329)

- `[P]` Each optional pair has three exclusive roles. One coefficient yields both exact label images, preserving the empty-pair conditions for the twist.
- `[P]+[T]` The constant-representation normalized square tag has reciprocal complement symmetry. Both label projections agree with direct enumeration in all tested 8- and 16-label fibers.
- **Next action.** Bound the union of these images across middle-range singleton fibers and handle the other thin families. Safety at 8193 remains open.

## 2026-12-03 — Singleton selection with arbitrary forced labels (round note §328)

- `[P]` The singleton labels determine the product-law reflection through an odd coefficient modulo 64. The remaining choices are whole pairs and admit an exact binomial count with arbitrary forced labels.
- `[P]+[T]` The integer group algebra counts supports and the Boolean group algebra gives the exact distinct sums within each singleton fiber. Both agree with enumeration at the horizon.
- **Next action.** Count the joint support-sum and allowed-twist images of the middle-range singleton fibers. The other thin families and safety at 8193 remain open.

## 2026-12-03 — Product-selector rotation (round note §327)

- `[P]` A parity-class rotation shifts the profile by its translation and the product-selected record by an even multiple of it. The odd relative multiplier gives a bijection to the fixed-reflection profile on rotation-invariant record cosets.
- `[P]+[T]` The pure pinned product pencil has exact mean empty-pair weight `977262/3175`. The full rotation law requires a free parity class, with a subgroup version for constraints preserved by some rotations.
- **Next action.** Control the middle-range supports of §326 when forced labels break the product-law rotations or the record follows a different law. Safety at 8193 remains open.

## 2026-12-03 — Opposite-reflection overlap and variable deletion budgets (round note §326)

- `[P]+[T]` Pairing the two reflections with opposite parameters makes a disjoint four-cycle histogram. Their shared charge saves more than `0.002386·C_1`.
- `[P]+[T]` The new joint bound with the 14/14 compressed class is `11.199525·C_1`. It covers every uncompressed support with at most 16 or at least 27 empty pairs, and the intermediate budgets of §326.
- **Next action.** Control supports with 17–26 empty pairs and an exceptional count above the state budget, using the shared moment and representation constraints. Safety at 8193 remains open.

## 2026-12-03 — Joint ordinary charge with one exception (round note §325)

- `[P]+[T]` The pinned-mate state and the capped core maximum improve the all-ordinary bound to `10.940837·C_1`.
- `[P]+[T]` The joint zero-or-one class is below `11.151474·C_1` and fits with the 14/14 compressed class below `11.176913·C_1`.
- **Next action.** Count supports with at least two exceptional deletions in total and at most 13 of either type in the same tally. Safety at 8193 remains open.

## 2026-12-03 — Pinned occupancy and Johnson positivity (round note §324)

- `[P]+[T]` The pair containing the pin has one fewer allowed occupancy. Combining its exact count with the Johnson-scheme bound lowers the 14/14 cap to `0.025439·C_1`.
- `[P]+[T]` The 13-constant, 14-reflection cut together with all-ordinary is below `11.198573·C_1`. Interchanging the cutoffs also fits.
- **Next action.** Jointly count the supports with some exceptions and at most 12 constant and 13 reflection deletions, or the interchanged range. Safety at 8193 remains open.

## 2026-12-03 — Fixed-size occupancy controls reflection labels (round note §323)

- `[P]` Nearby two-reflection cores have the same evaluation representation on their intersection and the two extreme points. Their distinct representation families have disjoint radius-one neighborhoods.
- `[P]+[T]` Exact support size and a joint count of the sum and product bound the class with at least 14 deletions of either exceptional type by `0.054833·C_1` distinct labels. With the all-ordinary class this is below `11.190258·C_1`.
- **Next action.** Obtain a joint bound that includes supports with exceptional deletions and at most 13 of each type. Safety at 8193 remains open.

## 2026-12-03 — Forced evaluation points and compressed exceptional families (round note §322)

- `[P]` At a 56-label parent two constant children force a fixed record across its children, and two reflection children force a product law. A constant and reflection child cannot coexist.
- `[P]+[T]` Distinct same-type representations use at least 60 even labels in their union. Counting their mandatory labels in the orbit patterns bounds the combined class with at least 21 deletions of either type by `0.891202·C_1` distinct labels.
- **Next action.** Combine the compressed classes with a direct tally for supports below 21 deletions of each type. Safety at 8193 remains open.

## 2026-12-02 — Recovering mixed deletions from four moments (round note §321)

- `[P]` A two-deletion core admits at most one ordered constant/reflection completion pair and odd record. A nonzero two-by-two moment determinant determines the even and odd roots.
- `[P]+[T]` The weighted overlap with multiplicity `c(U)i(U)` is below `293.346557·C_1`. Supports with at least ten deletions of each type have combined weight below `2.933466·C_1`.
- **Next action.** Bound the ranges where one exceptional type is scarce and combine all classes in a joint tally for the single-anchor pencil.

## 2026-12-02 — Mixed record involutions and short evaluation representations (round note §320)

- `[P]+[T]` An ordinary non-reflection involution has at most two even-to-odd pairs at the prize prime. The exact charged upper bound for supports with every deletion ordinary is `11.135425·C_1`.
- `[P]` For a single even capture, interpolation weights identify the constant and reflection deletions. Thirty of either type force a single short representation and at most `0.152675·C_1` odd-record labels in that class. The two short-representation types cannot coexist.
- **Next action.** Handle supports with 1–58 exceptional deletions and at most 29 of either type, and obtain a joint tally for the single-anchor pencil. General even captures and the full safety bound remain open.

## 2026-12-02 — From Fourier uniqueness to product-fibre tests (round note §319)

- `[P]` Two-point swaps at fixed product span the interior locator coefficients. The product class spans the hyperplane linking the extremes.
- `[P]+[T]` A test reading the interior fails on more than 35.3140% of each prize product slice with one even anchor. Two records holding on 65% of their slices force the extreme-moment form and at most `0.152675·C_1` distinct odd-record labels in this class.
- **Next action.** Bound dispersed record hits within each slice and extend beyond one even evaluation. The full safety bound remains open.

## 2026-12-02 — Involution tails close the middle band (round note §318)

- `[P]+[T]` Two disjoint pairs determine the completion involution. Counting the cores with many free pairs bounds the odd-record layer by `11.017941·C_1` uniformly over split fields for pencils without small even captures, including the former 4–32-label gap.
- `[P]+[T]` A degree-61 even evaluation extended by a degree-62 coefficient gives a rank-two horizon example with raw weight above `15.092984·C_1` and distinct labels below `0.152675·C_1`. The label only sees the first moment, the record, and a four-term twist product.
- **Next action.** For small even captures, classify when the remaining functional has many polygon records and bound distinct labels on those families. Other record types, higher layers, and full-scale structure and births remain open.

## 2026-12-02 — Capture propagation and exact deletion charges (round note §317)

- `[P]` The empty-pair count after deleting two labels has an exact three-outcome distribution. A monotone charge makes the resulting tail bound pay for the actual completed part.
- `[P]` A parent of at most 56 even labels without an odd base point has at most two one-label extensions with an odd base point. A surviving short anchor reduces the corresponding off-anchor cap to one. The proof uses disjoint chords and six independent evaluations.
- `[P]+[T]` Without small even captures, the odd-record weight fits the `11.2·C_1` reference allowance if the smallest one-odd capture uses `0–3` or at least 33 even labels. With no such capture through 57 even labels the upper bound improves to `9.650040·C_1`.
- **Next action.** Bound the intermediate captures with 4–32 even labels, and handle pencils with small even captures. The upper bound at `8193` remains open.

## 2026-12-02 — Genus and Bézout bound pointing (round note §316)

- `[P]` A base-point-free cubic pencil uses each record once. A birational plane quartic allows at most three pointed completions. Its conic double-cover exceptions use quadric cones through a degree-five space curve, whose degree allows at most one cone per smaller base.
- `[P]` The exceptional share is at most `1/72`, so the varying odd-record weight is at most `10.981758·C_1` under the even and extended small-capture exclusions of §316. The exact horizon and tail harness passed.
- **Next action.** The remaining odd-record case has a small evaluation capture. Analyze those capture families and count distinct challenge labels across them. Other records, higher layers, full-scale structure and arithmetic births still need bounds.

## 2026-12-02 — The odd record is the second root (round note §315)

- `[P]` For pencils without small captures a base selects at most one completion across all odd records. The record and completion are the two roots of the base quadratic and lie in disjoint cosets.
- `[P]` Counting weights directly gives `7.623559·C_1` for a fixed record and `12.258205·C_1` across varying odd records. The latter still exceeds the full twisted allowance.
- **Next action.** Use the joint distribution of empty pairs across reflections or restrict which reflection the quadratic can select. Include the other record types, captures, higher layers, and births in the upper bound. Safety remains open.

## 2026-12-02 — Pierce and weight jointly (round note §314)

- `[X]` The universal average in (H3) fails. At a common record and with rank two, a pencil can select only whole reflection pairs, all of weight `1122` against a population mean of `307.799`. Its sparse family does not imply an attack.
- `[P]` Counting two empty reflection pairs before peeling gives `11.748690·C_1` at a fixed reflection for pencils without small captures. The full upper bound needs the record condition, the varying-record case, and the other layers. The attack at `8192` stands. Safety at `8193` is open.
- **Next action.** Bound the compatible weighted sum in §164(b) using the record equation together with piercing. A product-coset average alone cannot prove it.

## 2026-12-02 — Symmetry and the prime: handoff (notes/SYMMETRY_AND_THE_PRIME_20261202.md)

**Result:**
- `[D]` One principle: every coincidence is forced by a symmetry (subgroups via Poisson/Nyquist, the fold, the Johnson scheme, Galois) or paid for by the prime. Answer point `a* = 2M_c + 1`, `M_c = 2^{⌊log₂(c·n/A)⌋}`, `c(½) = log₂3/2`; at the prize `M_c = 4096`, `a* = 8193`.
- `[P]` conditional theorem (notes/CONDITIONAL_SAFETY_20261202.md): safety at `a*` from (H1) births at `r` `≤ 2^{118}`, (H2) chord closure `c̄ ≤ 1.562` (positivity gives `1.574`), (H3) average twisted weight.
- `[T]` characteristic-`0` near-CA coincidences are 2-integral (78/78); symmetric only up to cones; no matched 2-adic depth profiles.

**Next action:** (H3) by Young/Hölder with coset equality; then (H2) by three-point positivity; (H1) is the only arithmetic.

**Do not repeat:** the falsified routes listed in §7 of the handoff note.

## 2026-12-02 — Positivity bounds the doubles, the fold conserves the challenge, births are forced (round note §313, `o026zzzzzg`)

**Result:**
- `[P]` A double base forces the pencil into `span\{ev_U\}`, `|U| = m + 1`. For a non-degenerate pencil these sets form a code in `J(n', m+1)` of distance `≥ 3`. Delsarte's bound, exact: `C(128, 59)/3188.8`, so the mean completion count per base is at most `1.574` (§398 needs `1.560`).
- `[T]` On `μ_16`, `m = 2`: all 64 extra families are fixed by `x ↦ ux + c`, `u ∈ \{3, 7\}`. Scratch: at most `m + 2` near-CA sets on non-degenerate pencils for `m ≤ 8`.
- `[P]`+`[T]` Challenges descend unchanged (§215(a)). On law lines every challenge is inherited, and forcing adds exactly the forced challenges or collapses the family.

**Next action:** close the chord lemma's last `0.9 %` with a three-point (triangle) positivity bound, or prove `m + O(1)` near-CA sets for a non-degenerate pencil; or prove the birth lemma in the pair-free layer of one fold level.

**Do not repeat:** reading the Delsarte bound as closing the chord lemma (it misses by `0.9 %`); reading affine symmetry as the source of every near-CA coincidence (false at `m = 3`); reading the birth counts on law lines at `N ≤ 32` as a cap at rung `8193`.

## 2026-12-02 — A structured family hears only the rows its word reaches (round note §312, `o026zzzzzf`)

**Result:**
- `[P]` For locators `Q(x) f(x^M)` the pencil is a stack of Toeplitz blocks in `h_m = Σ w Q x^m`, by class mod `M`. A word `(x − x_0) A(x^M) x^c` is matched to the hole `x_0` and reaches one class. A pattern is bad for at most one parameter unless it is bad for all.
- `[T]` On `μ_{128}`, `F_{65537}`, `M = 8`, `a = 9`: one reached row gives `4791`–`4842` bad parameters (all `5005` patterns less birthday collisions), two rows give none. One matched line is bad at its own hole only (`4835`), and the matched spaces of distinct holes meet in zero. A second fold makes all `35` antipodal patterns bad. The §304 carriers reach two rows, and their further supports are consistent with the rank-`2` random rate.

**Next action:** prove the rank lemma for stacked Toeplitz pencils over every field, and the disjointness of matched spaces for distinct holes at scale `M ≤ 4096`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the matched-filter disjointness on `μ_{128}` as a cap at rung `8193`; reading the second fold as a proof of the descent, which is §§215–216; reading the rank-`2` random rate over a small field as a structural count.

## 2026-12-02 — Past the odd shell, depth at most 2 is empty (round note §311, `o026zzzzze`)

**Result:**
- `[P]` A tangent `A + Bz + Cz^2` with `C` a unit, `v(B) ≥ 1` and `v(A) ≤ 2` has no root of depth `≥ 2` on `μ_{2^n}`. Any root on the circle has depth `1`.
- `[T]` On orders `8`, `16`, `32` and `64`, a constant of depth `2` keeps depth exactly `2` at every deeper point.

**Next action:** bound the weighted share of bases whose constant term has depth at least `3`, the patterns that can keep a legal tie. The layer fits if the mean number of dark places per pattern is at most `1.56`, and if the doubles carry the whole mean that share is at most `0.78`. Or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** walking another empty shell, or depth `3` for its own sake, as the step that closes the chord lemma; reading the empty shells of depth `≥ 2`, or the odd shell, as a cap on the chord lemma at rung `8193`; reading two roots of one base, or one proportional jet, as a cap on the union of slopes at rung `8193`.

## 2026-12-02 — The odd shell is empty for a shallow tangent (round note §310, `o026zzzzzd`)

**Result:**
- `[P]` On `μ_{2^n}`, `v(ζ^a − 1) = 2^{v_2(a)}`. A tangent quadratic `A + Bz + Cz^2` with `C` a unit, `v(A) = 1` and `v(B) ≥ 1` has no root on the circle. `x^2 + 1` meets the circle at the two primitive fourth roots, both of depth `2^{n−2}`.
- `[T]` The depths and the two fourth roots on the circles of order `8`, `16`, `32` and `64`.

**Next action:** continue the chord lemma at depth `2` and deeper, on the tangent and degenerate bases; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the empty odd shell as a cap on the chord lemma at rung `8193`; reading two roots of one base, or one proportional jet, as a cap on the union of slopes at rung `8193`; reading the Euler factor `X^2 − χ`, or the collapse to two taps, as a cap on the number of ratios at rung `8193`.

## 2026-12-02 — Peeling one root is one quadratic (round note §309, `o026zzzzzc`)

**Result:**
- `[P]` For a two-tap shift register, the locator `(Y − a) Q` certifies exactly on the roots of one quadratic in `a`, the three minors of the jets `(S_0, S_1, S_{−1})`. At most two roots, unless the jets are proportional, in which case every peel has the slope `−λ`.
- `[T]` The expansion on random jets in `𝔽_{97}` and `𝔽_{193}`. On `μ_{64}` the grating star is the proportional jet at slope `172`, and the other grating bases have one root.

**Next action:** bound the union of these quadratics over bases, which is the chord lemma; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading two roots of one base, or one proportional jet, as a cap on the union of slopes at rung `8193`; reading the Euler factor `X^2 − χ`, or the collapse to two taps, as a cap on the number of ratios at rung `8193`; reading the fresh counts `5, 3, 7, 6, 6, 9, 8, 10`, or the one star of ten, as a cap at rung `8193`.

## 2026-12-02 — The hole locks the two sidebands (round note §308, `o026zzzzzb`)

**Result:**
- `[P]` For `(x − c) f(x^q)`, the Fourier transform satisfies `ŝ(q s) = −c ŝ(q s + 1)` and vanishes off those two classes. For the hole at `1`, the kernel `1+X+X^2+X^3` cancels every complete pair. On `μ_{64}` the rate-`1/2` window keeps two taps, and a coarse tone `χ` advances by `u_{i+2} = χ u_i`.
- `[T]` The lock on `μ_{32}`, `μ_{64}` and `μ_{128}`, several holes and spacings. The register on all eight coarse tones of `μ_{64}`.

**Next action:** bound the distinct ratios of a sum of tones `X^2 − χ`, which are the fresh slopes past the grating star; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the Euler factor `X^2 − χ`, or the collapse to two taps, as a cap on the number of ratios at rung `8193`; reading the fresh counts `5, 3, 7, 6, 6, 9, 8, 10`, or the one star of ten, as a cap at rung `8193`; reading the quantum `16`, or `E_2 ≥ 25`, as a cap at rung `8193`.

## 2026-12-02 — The star of a grating reuses one slope (round note §307, `o026zzzzza`)

**Result:**
- `[P]` `(Y − a) Q = (Y + 1) Q − (1 + a) Q`. A slope is a linear condition on the locator, so the star of a grating inherits that slope whenever the even pullback lies on it. Every mask of energy `25` is one such star.
- `[T]` On the eight carrier envelopes this happens once: ten masks, slope `172`, on the first envelope. The gratings occupy `21, 21, 21, 20, 21, 21, 20, 21` slopes. The loud slopes outside that set number `5, 3, 7, 6, 6, 9, 8, 10`.

**Next action:** bound the fresh slopes, the directions a positive quantum opens past the grating slopes; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the fresh counts `5, 3, 7, 6, 6, 9, 8, 10`, or the one star of ten, as a cap at rung `8193`; reading the quantum `16`, or `E_2 ≥ 25`, as a cap at rung `8193`; reading the absence of energy `33` on these eight envelopes as a vanishing law; reading the one-wave count `21`, or the omission of frequency `4`, as a cap at rung `8193`.

## 2026-12-02 — The break is one quantum at the octave above the hole (round note §306, `o026zzzzz`)

**Result:**
- `[P]` A one-hole mask on `μ_{64}` has octave energies `E_0 = E_1 = 1`. The next energy is `(3 − 4ε)^2 + 16β`, where `ε` fills the partner bin and `β` counts antipodal pairs taken once. It equals `1` exactly on the `21` gratings, and every break has energy at least `25`.
- `[T]` On the eight carrier envelopes, every grating certifies. The further certificates have energies `25, 57, 65, 89`, and the further counts are `15, 5, 9, 9, 6, 11, 12, 12`. The energy `33` does not occur on these eight envelopes.

**Next action:** count the slopes of the masks with a positive quantum at the first octave above their period; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the quantum `16`, or `E_2 ≥ 25`, as a cap at rung `8193`; reading the absence of energy `33` on these eight envelopes as a vanishing law; reading the one-wave count `21`, or the omission of frequency `4`, as a cap at rung `8193`.

## 2026-12-02 — A grating is one wave, and a break is two (round note §305, `o026zzzzy`)

**Result:**
- `[P]` `(X^M - x_0^M)/(X - x_0) · (X^M + x_0^M) = (X^{2M} - x_0^{2M})/(X - x_0)`, the Dirichlet kernel of length `2M`. The locators `(Y + 1)(Y^2 - s_1)(Y^2 - s_2)` are that kernel times an even polynomial, and there are `C(7, 2) = 21` of them on the seven fibres.
- `[T]` On `μ_{64}` those `21` locators induce one wave, on the syndrome frequencies `{4, 5, 6, 7}` of `μ_8`. The other `2982` five-subsets induce two waves. For `2832` of them the second wave is supported on `{5, 6, 7}` and omits the order-`2` character.
- `[T]` On one envelope every one-wave locator certifies, and fifteen two-wave locators certify.

**Next action:** count the parameters on which the two waves agree, at scale `M ≤ 4096`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the one-wave count `21`, or the omission of frequency `4`, as a cap at rung `8193`; reading the degree bound as a bound on a singular pencil; reading the `21` coarse supports, or the further supports on `μ_{64}`, as a cap at rung `8193`.

## 2026-12-01 — The one-hole minor bounds every non-singular line (round note §304, `o026zzzzx`)

**Result:**
- `[P]` For a hole at scale `M`, with `d = (t+1)/M` and window `a ≥ d`, a maximal minor of the locator pencil has degree at most `d`. A non-zero minor leaves at most `d` parameters on that hole and at most `n d` on the line. A null locator would make the minor identically zero.
- `[P]` At the prize `t + 1 = 63 · 2^{13}`. The pencil is tall for every `M = 2^e` with `e ≥ 6`, and the largest union bound is `63 · 2^{27}`, which lies under the room above `\binom{128}{63}`.
- `[T]` On `μ_{64}` at excess `9`, five random lines have minor degree `6` and at most `6` rank drops. Eight carrier envelopes are singular, realize all `21` coarse supports, and realize `15, 5, 9, 9, 6, 11, 12, 12` further supports.
- `[X]` Those further supports are certificates. The fine kernel of a carrier is not the coarse pullback.

**Next action:** bound a singular one-hole pencil at scale `M ≤ 4096`, which is the structured remainder of (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the degree bound as a bound on a singular pencil; reading the `21` coarse supports, or the further supports on `μ_{64}`, as a cap at rung `8193`; reading the five orbits, or the vanishing trace, as a cap at rung `8193`.

## 2026-12-01 — The coordinate line meets the triple arrangement in five orbits (round note §303, `o026zzzzw`)

**Result:**
- `[P]` Three eighth roots of unity sum to a group element exactly when the subset is that element plus an antipodal pair, three ways for each element, and no triple sums to `0`. The other `32` sums are the orbits `(1+√2)μ_8`, `(√2−1)μ_8` and `(1±i√2)μ_8`.
- `[P]` On the coordinate line in the length-`4` syndrome space the witness parameter of a triple is the reciprocal of the sum of its inverses. The witness set is five orbits, `μ_8` with three sheets and four simple orbits, and each orbit has trace `0`.
- `[T]` The forty sums are distinct over `ℤ[√2, i]`, and every pairwise norm is of the form `2^a 3^b 5^c 7^d 17^e`. Through `F_641` the multiplicity on the group stays `3`. In `F_17` it rises to `4` on `μ_8` and the odd coset of `μ_16` carries multiplicity `3`. The element `(1−i√2)/3` lands in `μ_8` there.
- `[D]` The trace test reads each orbit as a complete component. The antipodal orbit is the structured component, and the four exotic orbits are the remainder on this line. The same separation at rung `8193` is (RB).

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the five orbits, or the vanishing trace, as a cap at rung `8193`; reading the collision at `17` as the field lemma for a general line; reading a coordinate-line witness set as the census of a pencil.

## 2026-12-01 — The logarithm of a shell is the same comb, with amplitudes 1/k (round note §302, `o026zzzzv`)

**Result:**
- `[P]` The elements of order exactly `2^m` are the roots of `X^φ + 1` with `φ = 2^{m−1}`, and `∏ (1 − ζ X) = 1 + X^φ`. The formal logarithm is `Σ_{k≥1} (−1)^{k−1} X^{k φ}/k`: the positive teeth of the §301 comb, amplitudes `1/k`, constant term `0`.
- `[T]` The product through order `64` in `F_17`, `F_97`, `F_257`, `F_641` and `F_65537`; the series through degree `24` over `ℚ`; the complex branch through order `64`. For the BLS12-381 scalar, `4 · C(128, 62) · 2^{128} < r < 8 · C(128, 62) · 2^{128}`, `C(256, 126)` has `log₂` at least `251`, and `127 · 8193 < 2^{20} < 128 · 8193`.
- `[D]` The bit-count threshold is `log₂ r − 128 ∈ [126, 127)`. The rate-`1/2` deficit below capacity has reciprocal in `(127, 128)`. Subtracting `log₂ r` once from the `256`-block entropy marks the attacked scale as safe.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the harmonic comb, or the quotient by `log r`, as a cap at rung `8193`; reading one subtraction of `log₂ r` from a block entropy as the distance below capacity; reading the alternating octave sum as a bound on the number of codewords.

## 2026-12-01 — The exact-order shells are gratings, and a codeword hears only their Bragg peaks (round note §301, `o026zzzzu`)

**Result:**
- `[P]` On `μ_{2^v}` the elements of order exactly `2^m` are the odd coset of the subgroup of order `2^{m−1}`, a grating of `2^{m−1}` points. A monomial sums to zero around it unless the frequency is a multiple of that spacing, and the odd representative contributes the sign `(−1)^t`.
- `[P]` The indicator of the shell is the inverse Fourier transform of this alternating comb. A polynomial `Σ_{r<k} a_r X^r` therefore sums over the shell as `2^{m−1} Σ_t a_{t·2^{m−1}} (−1)^t`, the sum running over the teeth inside the degree window. At rate `1/2` the generator shell meets the window only at frequency `0`, and the sum is `(n/2) a_0`.
- `[T]` Every shell and every monomial through order `128`, in `F_17`, `F_97`, `F_257`, `F_641` and `F_65537`, including the reconstruction of each shell from its comb.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the alternating octave sum as a bound on the number of codewords, or as a cap at rung `8193`; reading the quarter-turn phase `−i` as a bound on the number of codewords; reading the one-window budget as a bound on the number of codewords that meet a near-coset.

## 2026-12-01 — The rate-1/2 code crosses the circle with phase −i (round note §300, `o026zzzzt`)

**Result:**
- `[P]` On the smooth domain a Reed–Solomon word of dimension `k` is an arbitrary function on any coset of size `k`. The Lagrange weight of that coset is the Dirichlet kernel `(1/k) Σ_{s<k} (β/α)^s`, and the word everywhere else is the convolution of the samples against this kernel.
- `[P]` Two such cosets, parametrized in the same angular order, are coupled by a map diagonal on the monomials. The eigenvalue of `X^r` is the transport `(η/ζ)^r`, and the determinant is `(η/ζ)^{k(k−1)/2}`. At rate `1/2` and order at least `8` the determinant is `−i`.
- `[T]` The kernel and the phase in `F_17`, `F_97`, `F_257`, `F_641` and `F_65537`, through order `64`, at rates `1/2`, `1/4` and `1/8`.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the quarter-turn phase `−i` as a bound on the number of codewords, or as a cap at rung `8193`; reading the one-window budget as a bound on the number of codewords that meet a near-coset; reading the distance `S ≤ ω(ρ) n` as a cap at rung `8193`.

## 2026-12-01 — The fold spends one window on the whole tower (round note §299, `o026zzzzs`)

**Result:**
- `[P]` Along the antipodal tower, `A_0 = 2^t A_t + Σ_{i<t} 2^i s_i` and `α_t = α_0 − Σ_{i<t} σ_i`, with `σ_i = s_i/n_i`. The summands are disjoint layers of clean blocks whose partners are dirty. The remainder is a union of cosets of the subgroup of order `2^t`, and the symmetric distance to that union equals the broken mass `S`. The distance to a nearest union of the same cosets is at most `S`.
- `[P]` If `A_0² ≤ k n` and `2^t A_t ≥ k`, then `(S + k)² ≤ k n`, so `S/n ≤ ω(ρ)`. The allowance is not reset when the domain is halved. An agreement farther than `(α_0 − ρ) n` from every such union, at any one depth, has folded agreement strictly below the rate. Under the Johnson hypothesis that threshold is at most one window `ω(ρ) n`.
- `[T]` Every subset of the antipodal domains of orders `8` and `16`, at half and quarter rate, through every depth.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the one-window budget as a bound on the number of codewords that meet a near-coset; reading the distance `S ≤ ω(ρ) n` as a cap at rung `8193`; reading the determinant `2^{N−2}`, or the cotangent product `1`, as a bound on the syndrome window or on a line.

## 2026-12-01 — The odd flag of the half-arc has determinant a power of two (round note §298, `o026zzzzr`)

**Result:**
- `[P]` The half-turn cuts the partial flag `0 ⊂ (code ∩ E_−) ⊂ E_− ⊂` (whole space), of signature `(N/4, N/2, N)`. The odd characters are a frame of `E_−`. In that frame the half-arc is diagonal: the zero frequency has mass `(N/2)^2`, every nonzero even frequency has mass `0`, and an odd frequency has mass `4/((1−ω^m)(1−ω^{−m}))`.
- `[P]` The product of the odd masses is `2^{N−2}`, and the product on the odd frequencies inside the rate-`1/2` window is `2^{N/2−1}`. The sum of the reciprocals is `N/4`. The Gaussian integral on the odd coordinates is `(2π)^{N/4} · 2^{1−N/2}`, multiplied by `exp(½ Σ b_m²/λ_m)` when a linear term is present. The algebraic cotangents of the complementary angles `m` and `N/2−m` are reciprocals, and the product over the odd angles below a right angle is `1`.
- `[T]` Both products, both sums, the eigenvalues and the reciprocity in `F_65537` and `F_257`, and the archimedean product of cosecants.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the determinant `2^{N−2}`, or the cotangent product `1`, as a bound on the syndrome window or on a line; reading a null even frequency as a cap on spread supports; reading the flat real defect `1/4`, or the logarithmic conjugate, as a bound on the syndrome window.

## 2026-12-01 — The Gibbs defect is conjugate to the code (round note §297, `o026zzzzq`)

**Result:**
- `[P]` The tail energy of an arc of length `M` on a circle of even order `N` is `NM/2 − ⌊M²/2⌋`, in every odd characteristic. Arc length is geodesic, so the Riemannian Hessian along the endpoint is the second difference: `0` at even length and `−2` at odd length. The same number is the Dirichlet kernel of the discarded band. The half-arc is a critical point, and the value `N²/8` is constant on the three lengths `N/2 − 1`, `N/2`, `N/2 + 1`.
- `[P]` For even length the Nyquist coefficient vanishes, and the rate-`1/2` projection satisfies `Π + Π^σ = word + mean`. A half-arc has symmetric part `3/2` on its support and `1/2` off it: real part `3/4` and `1/4` over `ℂ`. The two defects have equal squared mass `N/16`. The conjugate defect at an endpoint is `C(N)/N`, at least `1/4` along the dyadic tower, and unbounded by the integral of the cotangent. The first symmetric harmonic exceeds `1` for every `N = 2^n` with `n ≥ 3`.
- `[T]` The count, the Hessian, the projection and the cotangent identities in `F_65537` and `F_257`.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the flat real defect `1/4`, or the logarithmic conjugate, as a bound on the syndrome window; reading the vanishing Hessian on even arcs as a cap on spread supports; reading the three-point plateau of the tail energy as three bad parameters of a line; reading the two Cramer relations as the whole degree-`6` piece.

## 2026-12-01 — The fold writes two of the five sextics (round note §296, `o026zzzzp`)

**Result:**
- `[P]` Rotation by `ζ` permutes the sixteen transversal spans and grades their ideal by `Σ j e_j` modulo `8`. The five sextics are one line in each of the weights `0, 1, 5, 6, 7`. The weights `2, 3, 4` are empty in degree `6`. Inversion `x ↦ x^{−1}` is the reversal `s_j ↦ s_{5−j}` and pairs weight `0` with `6` by `+1`, weight `1` with `5` by `−1`, and sends weight `7` to its negative.
- `[P]`+`[T]` The fold splits a syndrome into even moments `(s_0, s_2, s_4)` and odd moments `(s_1, s_3, s_5)`. Fibre coefficients on the two affine preimages satisfy `a_k^2 = b_k^2`. That is a Veronese condition on a `4×5` matrix, and the two Cramer relations are the weight-`0` and weight-`6` sextics. The cubic factors are Hankel brackets `Δ(i, j) = s_i s_{j+1} − s_{i+1} s_j`. With the odd moments set to zero, the weight-`0` sextic is `(s_4^3 + s_0^2 s_4 − 2 s_0 s_2^2)^2`.
- `[T]` At codimension `7` the same grading leaves one cubic in each weight `3, 5, 7`. Each vanishes on every span over `F_73` and over `F_257`.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the degree-`6` cap as a bound on a line inside the base locus; reading five projective meetings, or the private root of one sextic, as six spread parameters; reading the codimension-`7` cubic as a cap on a line inside its base locus; reading this sextic as a bound at excess `8193`; reading the two Cramer relations as the whole degree-`6` piece.

## 2026-12-01 — The sixteen transversal spans lie on five sextics (round note §295, `o026zzzzo`)

**Result:**
- `[T]` On `μ_8` at codimension `6` and weight `4` the only spread supports are the `16` full transversals. Over `F_73` and `F_257` they lie on five independent integer sextics, term counts `40, 39, 32, 39, 40`, and on no form of degree at most `5`. Each pullback vanishes on a grid of side `7`, so the sextic vanishes on the span. The sample rank is `457 = 462 − 5`. In five coordinates no form of degree at most `6` contains the spans.
- `[P]` A line on which one sextic is not identically zero meets the union in at most six projective points, because the restriction is univariate of degree at most `6`.
- `[T]` The line through `(22, 61, 19, 8, 58, 24)` and `(28, 39, 49, 9, 35, 11)` over `F_73` has affine parameters `0, 23, 38, 42` and one meeting at infinity. The common finite zeros of the five sextics are exactly those four parameters; the private roots are `64, 27, 41, 60, 51`. Over `F_257` the line through `(127, 133, 135, 8, 93, 94)` and `(141, 174, 77, 50, 88, 21)` has affine parameters `0, 116, 167, 233` and one meeting at infinity. Seeded joins that lie in no span reach affine maximum `4`.
- `[T]` Over both primes, `88` pairs of spans meet in dimension `2` and `32` meet in dimension `3`. A line in an intersection lies in a span and is bad at every parameter. At codimension `7` the spans lie on a `3`-dimensional space of cubics and on no form of lower degree. A line outside that base locus meets them in at most three points.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the degree-`6` cap as a bound on a line inside the base locus; reading five projective meetings, or the private root of one sextic, as six spread parameters; reading the codimension-`7` cubic as a cap on a line inside its base locus; reading this sextic as a bound at excess `8193`.

## 2026-12-01 — The geodesic equation is an arc on the circle and the fold on the disk (round note §294, `o026zzzzn`)

**Result:**
- `[P]` On the circle in arc length the Christoffel symbol vanishes and the geodesic equation is `θ'' = 0`. The solutions are constant-speed arcs. Their syndromes keep Hankel rank equal to their length.
- `[P]` On the Poincaré disk `Γ^ρ_{ρρ} = 2ρ / (1 − ρ²)`. The ray `ρ = tanh(t/2)` is unit speed and solves the geodesic equation. Its time-2 map is `2ρ/(1+ρ²)`, which in the pole coordinate is the fold `T(p) = p² / (p² − 2p + 2)`.
- `[P]` The radial Laplacian of the conformal factor is `4 / (1 − ρ²)²`, so the curvature is `−1`. The Jacobi field with `J(0) = 0` and `J'(0) = 1` is `sinh`, whose odd Taylor coefficients are positive. It has no later zero. On the sphere the same initial condition returns at the antipode, one fibre of `z ↦ z²`.
- `[T]` The rational identities at the sample radii and slopes, the series cancellation through order `13`, and the second differences of an arc and of a broken path.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the vanishing Christoffel symbol of the arc-length circle as the connection on the disk; reading geodesic deviation as the fold's factor `1/2`; reading an arc, the solution of `θ'' = 0`, as a dropped locator rank.

## 2026-12-01 — Differentiation multiplies by the frequency, and an arc keeps its rank (round note §293, `o026zzzzm`)

**Result:**
- `[P]` The forward difference has Fourier transform `(1 − γ^m) s_m`. Translation multiplies by `γ^{t m}`, modulation shifts the frequency, reversal negates it, convolution becomes a product, and decimation is the butterfly.
- `[P]` An arc of length `L` clears to two endpoints, so the cleared sequence has Hankel rank `2`. The syndrome is still `L` distinct geometrics, and its Hankel minor is the square of their Vandermonde product.
- `[P]` A half-arc vanishes at even frequencies, and `(1 − γ^m) s_m = 2` at odd frequencies. Inside the syndrome window the largest odd coefficient is the lowest frequency. The absolute mass exceeds the odd harmonic series. `e < 14/5` and `(14/5)^2 < 8`, so `log 2 > 2/3`.
- `[P]` For odd curvature and even `n ≥ 2`, the quadratic Gauss sum on `2^n` equals `(1 + i^a) 2^{n/2}`. Odd samples cancel in pairs once `n ≥ 4`, and completing the square is illegal because `2` is not a unit modulo `2^n`.
- `[T]` The rules, the arc minor, the half-arc, and the Gauss sums through level `12`, in `F_65537`. The odd harmonic sum through `2^{10}` exceeds `7/2`.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the cleared rank `2` as the locator degree of an arc; reading the sinc, or Riemann–Lebesgue decay, as a bound on the syndrome window; reading the Gauss sum phase `1 + i` as decay on the spread side.

## 2026-12-01 — On `μ_8` the degree-2 cut stops at the first spread weight (round note §292, `o026zzzzl`)

**Result:**
- `[P]` The first Hankel minor of a syndrome line has degree at most `2`. The sum of two geometrics of distinct ratios has minor `−(a − b)^2`, so no line is made of geometrics. A line has at most two weight-`1` bad parameters, over every field.
- `[P]` Three geometrics of length at least `3` are independent, so at weight `2` the correlated lines are exactly the `28` pairs.
- `[T]` Over `F_17` every one of the `89030` lines obeys the weight-`1` cap; off the pairs, weight `2` has at most `7` bad parameters; at weight `3` a non-correlated line is bad at all `18` parameters. Over `F_41` the line `(34, 38, 6, 7)`, `(34, 29, 6, 28)` is bad at all `42` parameters, `22` of them only by spread supports.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the weight-`1` cap, or the two-chord cap, as a bound on supports of size greater than `2`; reading the weight-`2` maximum `7` over `F_17` as a bound in every field; reading a filled line at the first spread weight as a count of challenges at the prize.

## 2026-12-01 — A Fibonacci billiard misses the circle (round note §291, `o026zzzzk`)

**Result:**
- `[P]` The straight line from `(0, 0)` to `(F_{n+1}, F_n)` meets no earlier lattice point. Cassini's minor `F_{n+1} F_{n−1} − F_n^2 = (−1)^n` is a unit at every step. The diagonal slope hits the corner at once.
- `[P]` The series `z/(1 − z − z^2)` has a pole at `(-1 + √5)/2`, inside the unit disk. It diverges on the circle. The Hankel rank is `2`.
- `[P]` Doubling `π/5` cycles through four angles and never meets a pole of the tangent. `μ_{2^{20}}` has no element of order `5`. Modulo `2` the Fibonacci matrix has order `3`.
- `[T]` Cassini through `F_40`, the empty segments through `n = 20`, the angle orbit, and the matrix over `𝔽_2`.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the Fibonacci billiard as a trajectory on `μ_{2^n}`; reading the order-`3` reduction as a new family (it is §128); reading Cassini's unit as a bound on hull-free sets.

## 2026-12-01 — The series at the critical rung terminates (round note §290, `o026zzzzj`)

**Result:**
- `[P]` The locator of a clique minus one point is the partial geometric sum `(1 − z^M)/(1 − z)`. The remainder after `M` terms is `z^M/(1 − z)`, a second copy of the same series, with the same pole. At the other `M`-th roots the partial sum is `0` and the tail holds the whole sum.
- `[P]` Off-multiple power sums jump from `0` to one root of unity. Inside a block of length `M` the common ratio is constant. The first Hankel minor that sees degree `M` equals `−α^{2M−2}`, a unit.
- `[P]` At the prize, rung `8192` has disagreement `63 · 8192` and rung `8193` has one hole. The agreement binomial changes by `516096/532481`, strictly between `1/2` and `1`.
- `[T]` The identities hold over `ℚ` and over `F_{97}` on `μ_{32}`, and the block ratio breaks from `1` to `−5`.

**Next action:** bound a line whose disagreement set is far from every coset union, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the one-hole geometric series as a bound on hull-free sets; reading the rational factor `516096/532481` as the size of (RB); reading the factor between `4` and `8` as a count of non-clique challenges.

## 2026-12-01 — The pole continues as 1 + tanh, and the lines that survive fill a plane (round note §289, `o026zzzzi`)

**Result:**
- `[P]` The pole of the chord from `1` to `e^{iφ}` is `1 + i tan(φ/2)` on the tangent line. On the unfolded plane it continues as `1 + tanh(w/2)`, with simple poles of residue `2` at the odd multiples of `iπ`.
- `[P]` The fold `w ↦ 2w` acts on the pole by `T(p) = p² / (p² − 2p + 2)`. On the tangent line this is the double-angle formula for the tangent. Its poles are the right-angle points `1 ± i`, sent to infinity.
- `[P]` Three exponentials span a plane in every codimension. The lines of that plane meet the three chords, and there are `(q − 1)²` that miss the vertices. The third chord has the same ratio only when that ratio has order `3`. A point of the plane is a syndrome supported on those three domain points.
- `[T]` The rational identities hold over the tested slopes and over the primes from `5` through `41`. Over `F_7` the triangle has `36` interior transversals.

**Next action:** bound a line whose distinct supports use more than three domain points, which is (RB) at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading a plane of three exponentials as a bound on supports larger than three; reading the equilateral planes as configurations on `μ_{2^n}`; reading the factor between `4` and `8` as a count of non-clique challenges.

## 2026-12-01 — From codimension 6 every 2-power ring meets a line in at most two chords (round note §288, `o026zzzzh`)

**Result:**
- `[P]` The poles of two adjacent equal chords have midpoint equal to the shared vertex. The pole of the doubled chord lies on that ray, and the ray meets the line at infinity exactly when the doubled chord is a diameter.
- `[P]` In the moment space the signed sums `ν(α)+ν(ρα)`, `ν(ρα)+ν(ρ²α)`, `ν(ρ²α)−ν(α)` are collinear in every codimension. They meet the parent ring twice and the child ring once. The child is a diameter when `ρ² = −1`, and it is the third side of the same triangle when `ρ³ = 1`.
- `[P]` For codimension at least `6`, a line meets at most two chords of a ratio that is not of order `3`. On `μ_{2^n}`, and at the prize codimension `2^{19}`, every ring is capped at two chords.
- `[T]` Over `F_{17}` the `μ_8` maxima are `4, 3, 2` at codimensions `4, 5, 6` for the non-antipodal steps and `4, 4, 2` for the antipodal step. The equilateral line over `F_7` and `F_13` meets all three sides in every tested codimension.

**Next action:** lift the cap of two from weight `2` to the supports that enter (RB), the non-clique challenges at rung `8193`; or prove the branch `σ ≤ ω(ρ)` cannot occur.

**Do not repeat:** reading the cap of two chords as a bound on supports of size greater than `2`; reading the equilateral line as a line on `μ_{2^n}`; reading the factor between `4` and `8` as a count of non-clique challenges.

## 2026-12-01 — The allowance lies between four and eight clique layers (round note §287, `o026zzzzg`)

**Result:**
- `[P]` The chord product `∏ 2|sin(π j/n)| = n` is the radial limit of `−Σ z^k/k`. Stirling's sequences give `√(2π n)(n/e)^n < n! < √(2π n)(n/e)^n e^{1/(12n)}` for `n ≥ 22`.
- `[P]` The powers of `e` cancel in `C(128, 63)`. One factor `√(2π)` remains. With `8/3 < π < 4` the BLS12-381 allowance lies strictly between `4 · C(128, 63)` and `8 · C(128, 63)`. The ternary count satisfies `3^{82} · 2^{128} > r`.
- `[T]` The exact binomial lies in the same window.

**Next action:** fill the factor between `4` and `8`, which is (RB), the non-clique challenges at rung `8193`; or a cap on a non-antipodal ring.

**Do not repeat:** reading the factor between `4` and `8` as a count of non-clique challenges; reading the square as the pair-free law.

## 2026-12-01 — The half-factorial is √π, and it is the margin at 130 blocks (round note §286, `o026zzzzf`)

**Result:**
- `[P]` `(-1/2)! = Γ(1/2) = √π`, by the Gaussian integral in polar coordinates.
- `[P]` The same circle constant is the Wallis constant of the central binomial. With `8/3 < π < 4`, `C(130, 65)·2^{128}` lies under the BLS12-381 scalar and `C(131, 65)·2^{128}` lies over it. The pure power `2^{258}` lies over the scalar, so the half-factorial is the whole margin.
- `[T]` The squared comparisons `2^{514}·3 < 130 r²` and `2^{516}·131² > r²·66²·262` hold, and the closed bounds hold for every `n` from 1 to 40.

**Next action:** a bound on a non-antipodal ring by the scroll of §285, or a proof that the branch `σ ≤ ω(ρ)` cannot occur; an obstruction for the heavy bath past 130 fibres; an obstruction for step `1` at smaller shift `s ≥ 127` that does not ask the auxiliary factor of the fold to lie on `μ_{N/2}`.

**Do not repeat:** reading the Wallis sandwich as a bound on a polynomial with 131 fibres, or as a bound on `max N_{a^*}(ℓ)`; reading the square as the pair-free law.

## 2026-12-01 — Unfolding the circle straightens only in dimensions 4 and 5 (round note §285, `o026zzzze`)

**Result:**
- `[P]` Develop the circle to a segment and fold by the half-turn. The rate meets the diagonal at `ρ`, the independent parabola at `√ρ`, and the section line at `(1+ρ)/2`. The opening between the diagonal and the rate, read at the parabola, is the window `ω(ρ)`.
- `[P]` The antipodal chords of the rational normal curve sweep a scroll cut out by quadrics. A line off the scroll meets at most two of them. A straight directrix, meeting every antipodal chord, exists only for codimension `4` and codimension `5`. From codimension `6` on the only lines on the scroll are the ruling chords.
- `[T]` Over `F_{17}`, both small directrices meet all four antipodal chords of `μ_8`. In codimensions `6` and `7` no line meets three of them.

**Next action:** a bound on a non-antipodal ring by the same scroll, or a proof that the branch `σ ≤ ω(ρ)` cannot occur; an obstruction for step `1` at smaller shift `s ≥ 127` that does not ask the auxiliary factor of the fold to lie on `μ_{N/2}`; an obstruction for some step `δ ≠ 1` at a larger shift `s' ≥ 65`.

**Do not repeat:** reading a straight unfold of the child circle as a line in the prize space (the directrix has degree `2^{18} − 1` there); reading the antipodal cap of two as a bound on the other rings; reading the square as the pair-free law.

## 2026-12-01 — One window for every rate (round note §284, `o026zzzzd`)

**Result:**
- `[X]` Section 283(a) assigned the square `α²` to a pair-free error set. The count is `α' = α − σ`. A pair-free set meets `max(2α − 1, 0)`. The square is the mean under independent retention.
- `[P]` The window `ω(ρ) = √ρ − ρ` is the Johnson-to-capacity gap, the defect that drops a Johnson agreement to the rate, and the mean defect of an independent error set at Johnson. No nonnegative defect carries an agreement of at most `√ρ` into the region Cauchy–Schwarz already bounds.
- `[P]` The shortened gap is `tD − G`. It is positive for every agreement from the dimension up to the Johnson threshold, and for no smaller agreement. A block fraction `θ` would move the distance along `δ(θ, ρ)` from `1 − √ρ` to `1 − ρ`.
- `[T]` The budgeted reach is one function of `(n, k, B)`. It equals `13` at `(2^{20}, 2^{19}, 2^{126})`, `1` at `(40, 10, 2^{10})`, and it meets the dimension at `(32, 16, 2^{40})`.

**Next action:** rule out the branch `σ ≤ ω(ρ)` inside agreements between the rate and Johnson, or prove a positive block fraction and read the radius off `δ(θ, ρ)`; an obstruction for step `1` at smaller shift `s ≥ 127` that does not ask the auxiliary factor of the fold to lie on `μ_{N/2}`; an obstruction for some step `δ ≠ 1` at a larger shift `s' ≥ 65`.

**Do not repeat:** reading the square as the pair-free law; reading a generic fold as a certificate for any radius strictly between Johnson and capacity; reading a block fraction, or the thirteen coordinates, as a proved constant-fraction improvement.

## 2026-12-01 — The fold squares agreement, so Johnson is the preimage of capacity (round note §283, `o026zzzzc`)

**Result:**
- `[P]` On a pair-free error set the child agreement is the square of the parent agreement. The Johnson agreement `√ρ` is the unique positive number whose square is the rate, so one generic fold of the Johnson radius is capacity.
- `[P]` At length `2^{20}` and dimension `2^{19}` the integral threshold is agreement `741455`, hence `307121` errors. Shortening by `207` coordinates keeps the list at most `2^{126}` through `13` further errors. No shortening below `420` coordinates reaches a fourteenth under the same budget.
- `[D]` Those thirteen coordinates are a relative `1.24 · 10^{-5}`. A constant gap past Johnson needs errors that fill fibres.

**Next action:** a proved positive fibre fraction inside every bad agreement past agreement `741442`; an obstruction for step `1` at smaller shift `s ≥ 127` that does not ask the auxiliary factor of the fold to lie on `μ_{N/2}`; an obstruction for some step `δ ≠ 1` at a larger shift `s' ≥ 65`.

**Do not repeat:** reading a generic fold as a certificate for any radius strictly between Johnson and capacity; reading the thirteen coordinates as a constant-fraction improvement; reading the block-fraction `1/4`, which would reach relative radius `0.317`, as proved.

## 2026-11-30 — The mirror of a step of 1 is a fold (round note §282, `o026zzzzb`)

**Result:**
- `[P]` The antipode `x ↦ −x` is the deck transformation of `x ↦ x²`. If `Y` is not symmetric, a step-1 target meets its mirror in at most `s − 1` points. If `Y` is symmetric, the target is an antipodal set plus one point and the equation is the pullback of a graph at conductor `M/2`, with the same fibre count `q`.
- `[P]` In every case `w^{M/2} − H(w) = (w − π²) L(w)` with `deg H ≤ ⌊s/2⌋` and `deg L = M/2 − 1`. At `s = 127` the half-size radical budget is `8066` against `8064`. The roots of the auxiliary factor of `L` are not the squares of the target.
- `[T]` Over `F_{97}`, the `7`-subsets of `μ_{32}` on which `x^8` has degree at most `3` are `32` holes and `32` graphs of degree `3`. Each degree-`3` graph has empty overlap, folded degree `1`, and an auxiliary factor with no root in `F_{97}`.

**Next action:** an obstruction for step `1` at smaller shift `s ≥ 127` that does not ask the auxiliary factor of the fold to lie on `μ_{N/2}`; an obstruction for some step `δ ≠ 1` at a larger shift `s' ≥ 65`; and, separately, the spread side.

**Do not repeat:** reading the half-size deficit of `2` as a Mason contradiction (the auxiliary factor need not meet the circle, and `⌊s/2⌋` is attained); reading the overlap bound as a ban on step `1` past larger shift `127`; treating a symmetric `Y` as still open (it is the pullback of the half-size graph).

## 2026-11-30 — The Euler tail closes step 1 through larger shift 127 (round note §281, `o026zzzz`)

**Result:**
- `[P]` For a step of `1`, `Y^q − 1` is the product of the local factors `Y − η`. The target divides that product and leaves a tail `S` of degree `q s − M + 1`. The constant term of `Y` is the second beta, so the extra root `ρ` is not `0` at any step-1 shift.
- `[P]` The abc sum has degree `q s + 1`. Its two large terms have gcd of degree at most `1`. The radical budget is `U(s) = s(2q + 2) − 2M + 4`. At `q = 128` and `M = 8192`, `q s ≥ U(s)` for every `s ≤ 126`, with equality `16128` at `s = 126`, and it fails at `s = 127`. The BLS12-381 characteristic exceeds `16129`.
- `[T]` Over `F_17`, outside the budget, the two-ratio family at `(16, 4)` has `16` sources and no second beta, at both step-1 pairs. Over `F_257`, inside the budget, `(128, 32)` has no source at shifts `8`, `9`, `10`, and none at the uncovered shift `11`.

**Next action:** an obstruction for step `1` at smaller shift `s ≥ 127`, where `q s` sits at least `130` under the radical budget; an obstruction for some step `δ ≠ 1` at a larger shift `s' ≥ 65`; and, separately, the spread side.

**Do not repeat:** reading the budget as a ban on step `1` past larger shift `127` (at `s = 127` one has `16256` against `U = 16386`); treating `ρ = 0` as still open for a step of `1` (the constant term is the second beta); reading the empty census at shift `11` as an instance of the inequality.

## 2026-11-30 — The step-1 boundary fails Mason–Stothers at the prize prime (round note §280, `o026zzzy`)

**Result:**
- `[P]` For a step of `1`, every root `γ` of a two-beta target satisfies `γ^M = Y(γ)` for one polynomial `Y` of degree `s`. At shifts `64` and `65`, `q s = M` with `q = 128`, so `Y^q − 1` and `x^M − Y` give an abc identity of degree `M + 1`.
- `[P]` Mason–Stothers applies whenever the characteristic exceeds that degree. The radical has degree at most `2s + 4 = 132`, and `M + 1 = 8193` does not fit. The BLS12-381 scalar is larger than `M`. The ratios `ρ = ρ_2` and `ρ = 0` fail by a degree comparison that does not divide by the characteristic.
- `[T]` Over `F_29` the model identity at `(q, s, M) = (4, 2, 8)` has no solution, and the subleading quadratic does occur. Over `F_17`, sixteen step-1 ratio breaks lie on `μ_16` and none has a second beta.

**Next action:** an obstruction for step `1` at some shift `s' ≥ 66`, where `Y^q` has degree at least `8320` and the quotient by the target is no longer linear; an obstruction for some step `δ ≠ 1` at a shift `s' ≥ 65`; and, separately, the spread side.

**Do not repeat:** reading Mason's bound as a ban on every step-1 shift (it sees only `s = 64`); treating a Gauss sum, or the Fresnel integral it completes, as a replacement for the sector count (square-root cancellation stops at §219); treating the sixteen sources over `F_17` as a second beta.

## 2026-11-30 — A second beta is a torque on the sectors of `x^M` (round note §279, `o026zzzx`)

**Result:**
- `[P]` Two twisted shifts at betas `β ≠ β'` meet each fibre of `x ↦ x^M` in at most `s' − 1` points. The count uses no division and no lift, so it holds in every characteristic, including at the BLS12-381 scalar. At `M = 8192` this forbids every larger shift `s' ≤ 64`: `128 · 63 = 8064 < 8191`, while `128 · 64 = 8192 = 8191 + 1`.
- `[P]` A hole has constant-to-leading ratio `β/σ` at every shift, so its line-level count is `1`.
- `[P]` Over `C`, a step-`1` ratio break has no equal-modulus root set when `M` is a power of `2`. The exponent `2s − M + 1` is odd and nonzero. This does not descend to `F_r`.
- `[T]` Over `F_257` the censuses at `(16, 4)` and `(16, 8)` have `0` two-beta targets, with `1072` and `2480` splitting triples.

**Next action:** an obstruction for a second beta at some shift `s' ≥ 65`, where one fibre is allowed to be short by one point, and, separately, the spread side. The step-`1` case is closed over `C` and open modulo `r` past shift `64`.

**Do not repeat:** reading the sector bound as `f_line = 1` (the capacity at shift `65` is `8192 = 8191 + 1`); treating the equal-modulus argument as a statement at the prize prime.

## 2026-11-29 — Squared residues of the heavy values (round note §278, `o026zzzw`)

**Result:**
- `[P]` Above the half-coverage line, a nonzero sum of squared residues `E = Σ 1/h'(t_l)^2` makes `deg G = 2 n' s − d`, with leading coefficient `−N E`. If `s(n' − 1) < b`, the sum cannot vanish. A polynomial at `(131, 4097, 16)` would have cofactor degree `79`.
- `[P]` The moments of `P − P(0)` on `μ_N` vanish through `m = ⌊(N − 1)/d⌋`. Then `(b − 1) n' ≤ N − m − 1`.
- `[T]` Over `F_17` the remainder degree and the exponent `b − 1` are attained. Over `F_7` the energy can vanish. On the band rectangle the moment difference is at least `1`, and equals `1` at three corners.

**Next action:** a construction or an obstruction for one polynomial at `(131, 4097, 16)`, whose cofactor would have degree `79`, and, separately, the record-side condition that lets the quadratic fold descend. Neither is `N_{a^*}(ℓ)` by itself.

**Do not repeat:** reading the moment inequality as a removal of the heavy range (it holds at every packing-feasible corner, with difference `1` at three of them); putting a zero sum of squared residues into the range `s(n' − 1) < b` (the sum is nonzero there).

## 2026-11-29 — Rethinking the core problem (round note §277, `o026zzzv`)

**Result:**
- `[P]` The deciding statement remains `max N_{a^*}(ℓ) ≤ 2^A` and `max N_{a^*−1}(ℓ) > 2^A`. Above the half-coverage line, `deg G ≤ 2 n' s − d`. Two or more proper fibres force `G ≠ 0`, so a configuration that clears the line is a heavy bath. A slack root `c ≠ 0` of multiplicity `m` occurs in `G` with multiplicity `m − 1`.
- `[P]` For `n' ≥ 131` and `4097 ≤ b ≤ 8193`, every slack clears the line by at least `16645`. Packing stops at `255` blocks. The point `(131, 4097, 16)` is heavy and packs.
- `[T]` `C(130, 65)·2^{128} ≤ r` and `C(131, 65)·2^{128} > r`. Over `F_{17}`, `X^4 + X^3 + 9X` has six square-free fibres and `deg G = 20`; `X^5 + X^3 + 3X` realises multiplicity `m − 1`. The fold of `1 + γX + γX^2` has `γ^2`-coefficient `Y^2 − Y`.

**Next action:** a heavy-bath bound on `131 ≤ n' ≤ 255` for one polynomial, and, separately, the record-side condition that lets the quadratic fold descend. Neither is `N_{a^*}(ℓ)` by itself.

**Do not repeat:** treating a fibre bound as the uniform bound on lines; stretching the light-bath vanishing into the heavy range (the cofactor degree is attained).

## 2026-11-24 — Meaning of the core statement, forcing adversary, gauge charge, Lee–Yang (working note §96; round note §265, `o026zzzi`)

**Result:**
- `[D]` The core statement means: on `μ_N` at the split prime, lines are close to the code many times only through the involutions of `D_N` (fold, reflections); otherwise `μ_N` is a pseudorandom domain. The missing trick has three equivalent forms (gauge: charged supports never amplify; compression: dependencies are relations of length `f(D, a)` independent of `N`; identity: census + charged terms `≤ r^{−1/2}`).
- `[T]` Forcing adversary: spread targets never amplified at `N = 16, 32`; anchored orbits amplify by 16 / 100. Gauge charge of every amplified support `≤ a − 1`.
- `[X]` Lee–Yang / Kurasov–Sarnak for incidence polynomials. `[T]` Rigid strata of the `μ_8` line census are constant in `p`.

**Next action:** collect the Waldschmidt runs (scratch `wald/`; predictions W1–W3 written before the runs); test the dihedral half of the gauge conjecture at `N = 64` (needs supports with `q_dih ≥ a`); a mod-`p` Beukers–Smyth-type count of torsion points off cosets on the incidence hypersurface.

**Do not repeat:** the Lee–Yang test of `F_ℓ` (fails generically; fold-anchored stability is `F ≡ 0` on the pair coset); random forcing at large `p` (zero amplification, as dimension count says).

## 2026-11-23 (later) — Pencil rigidity, the dimension-count split by rate, the pairwise barrier (working note §§34–45; round note §262, `o026zzzf`)

**Result:**
- `[P]` Off-base-locus theorem (working note §40): forms of degree `d` vanishing to order `m` on all secant planes exist once `C(N,e)·c_m < C(D+d−1,d)`; lines outside their base locus have `≤ d/m` bad challenges. Safe excess from this count: 8771 / 7265 / 4952 / 3123 at rates ½ / ¼ / ⅛ / 1/16 against `a* = 8193 / 8193 / 8193 / 4097`. At ¼, ⅛, 1/16 the prize is equivalent to a base-locus structure statement (BLS); rate ½ falls short by 69 918 bits of condition dependence.
- `[P]` Orders 1–2 of the moment hierarchy are prime-free (MDS); the domain and the prime first enter at order 3 (§38). `[P]` Galois averaging over the primes above `r` gains only `1/log r` (§38). `[X]` §37's "deterministic glass count" (the generic part is trivial or zero).
- `[D]` Pairwise barrier (§41): every pairwise framework (Johnson, Delsarte LP, `L²`, antichains, König) sees only the distance and stops at Johnson.
- `[P]` Section matroid and recursion (§43): split locators in a linear section = `e`-element hyperplanes of its evaluation matroid; the double-counting recursion is exact on flats and fold sections; pencil lemma `V ≤ (N−t)/(e−t)`.
- `[T]` Round note §262: characteristic-0 extremal pencils are dihedral or Frégier-concurrent; no fibre-size-2 accident at split primes 257–65537 (glass predicts `~10^4`); fibre-size-3 accidents glass-consistent; small-prime involution accidents below `N^{2/3}`. `[D]` One mechanism for both parts: the fibre-incidence curve = torsion cosets (structure) + Stepanov/Corvaja–Zannier-bounded components (prime part), at bounded degree.

- `[P]`/`[D]` Later in the same session (working note §§46–60): ruling compression and the rank dichotomy for foldable supports (§47, tested); dyadic absorption, under which foldable means the residual is uniquely decodable (§54); the single-hole identity and criterion (§52, exact); free layers are polyphase rank one, "kernel × fold-invariant" (§58); one word tunes one defect at a common residue (§57, proof), with line-level count 1 at every tested horizon (`twisted_shift.py`). `[T]`/`[X]` The π-pencil census `≈ C(129,63)` to `0.08%` (`λ_2 = 0.953` against `63/66`), so the projective census conjecture is an upper bound, not an identity (§§51, 59). `[D]` Organizing principle (§60): the only relation among `2`-power roots of unity is `ζ + (−ζ) = 0`, so characteristic-0 coincidences are fold-by-fold cancellations; mod `𝔭` a coincidence has an accident level `j ≥ 1 + log_2(log r / log(LH))`, about 5 at the prize.

**Do not repeat:** pointwise Fourier / circle-method bounds for the per-challenge count (rare event below square root, §42); the glass model for low-height (`L = 2`) accidents; §37's generic part as a bound.

**Next:** a degree-uniform bound on the non-coset part of the forcing correspondence of a section (§45), and the Hartshorne–Hirschowitz-type lower bound for rich lines (§40e). The prize is not proved.

## 2026-11-23 — Fold kernel at the horizon, ring theorem, pole–polar form of the missing statement (`notes/FOLD_KERNEL_HORIZON_20261123.md`, working note, not banked)

**Result:**
- `[D]` The 2026-11-20 Lean RH/GRH (Dirichlet) proof moves no open item; it would make `ORCH_the_three_critical_lines` Theorem 142 and Miller's GRH-conditional `h(Q(ζ_512)^+) = 1` unconditional if accepted (the latter not checked).
- `[T]` At `D = 4`, `e = 2`: first forms in degree `k + 3` at `(8,4)` and `(16,12)`, identical Hilbert functions at small and large primes; base locus `= U ∪ C` (no prime-dependent part, no extra lines). `I^{(2)}_{14} = (I_7)^2` at `(8,4,2)`. Smooth domain worst line `6` vs random `7` at excess `2` (`p = 41, 73, 89`).
- `[X]` on the bound: round note §249 already proves `N − 1` for every domain (clique packing); the ring theorem's `2N − 1` is dominated, its structural content stays. `[P]`/`[T]` **Ring theorem** (§7): for `RS[F, μ_N, N−4]`, `e = 2`, each rotation ring carries `≤ 4` bad challenges and the antipodal ring `≤ 2`, unless the line lies in a torus-invariant surface; the antipodal chords sweep the **fold quadric** `X_0X_3 = X_1X_2`, whose transverse lines carry exactly `N/2`. Total `≤ 2N − 1`. Exhaustive at `p = 41`, `N = 8` (654 342 lines).
- `[P]` **Orbit lemma** (§8.5): `≤ 2e` vertices per rotation orbit on `W_ℓ` unless the orbit closure lies in it; vacuous at rate ½ (`2e ≈ N`), so only the fold tower can carry a proof.
- `[D]` **Multiplicity Siegel law** (§9): `(d/m)^a > C(N,e) C(D−1,a)`; rungs at rate ½: `9718` (no multiplicity), `8772` (multiplicity), `8264` (perfect), answer `8193`; deficit `G ≈ 8.5` bits; `c = ½ log₂ 3` is the profile entropy (sign layer removed).
- `[P]`/`[C]` **Pole–polar form** (§10–§11): Brocard = apolarity; locator = pole of a secant hyperplane; fold = half-turn about `O` with polar fixed spaces `E_±`, `E₊ ∩ V_{N,e} = π*V_{N/2,e/2}`; syndrome-side Segre `Σ_N` with rulings `L_τ ⊇ ι_τ(U_{N/2,e/2})`. Missing statement (B): all excess intersection of `W_ℓ` with `V` is carried by the polar fixed spaces of dihedral involutions and fold iterates. Matroid/graph duality are domain-blind (uniform `U_{k,N}`; graphic only at `k ∈ {1, N−1}`).

**Banked:** round note §261 (`o026zzzd`): `α(I^(7))/7 ≤ 48/7 < 7` on `μ_8` at two primes (multiplicity drop); §260's margins corrected (rate-½ margin ≈ 1.74 bits, π-pencil). Round note §260 (`o026zzze`): polyphase reduction at every scale, the defect filter `Λ_E = Λ'_{I'}(x^M)·K_R`, absorbed conditions = left-kernel recurrences, Lemma B (constant or list-regime row-index-1 left kernel ⇒ CA or ≤ 1 bad challenge), census law with margins 2.78/23.61/55.17/36.25 bits. Lemma C of the working note §24 corrected in §26.

**Do not repeat:** the lattice-slope/height diagnostic for integral forms (heights do not enter vanishing on `V_e`); the unconditional antipodal-ring bound `2`; fold-equivariant (bigraded) Siegel counts as a source of the missing bits; testing multiplicity gains at `m ≤ a`; the full `μ_N` orbit count at rate ½.

**Next:** (A) Theorem 2's co-syndrome forms lifted to symbolic powers `I^{(m)}`, `m ≫ a`, measured against the generic multiplicity count; (B) the pole–polar excess-intersection statement, first at `D = 2e`, `e = 3, 4` (Sylvester regime). The prize is not proved.

## 2026-11-18 — Split-bialgebra tomography, co-syndrome gap calculus, and correction of `d_0 = k + 3` (`notes/SPLIT_BIALGEBRA_COSYNDROME_CALCULUS_20261118.md`, sparse-syndrome note §13, scroll note §71, `o026zzab`)

**Result:**
- `[X]`/`[P]` Single-locator linearity of `(Λ ⋆ (a + z b))_r = 0` bounds roots *per fixed `Λ`* by `1`, giving only the union bound `C(N, e)`; for excess `a = D − e ≥ 2`, `a − 1` collinearity conditions across the window govern all bounds past `C(N, e)`.
- `[P]`/`[T]` **Dyadic fiber-rank tomography (Theorem 1):** along `1 → μ_M → μ_N → μ_s → 1` (`M = 2^r, s = N/M`), `F_p^{μ_N} ≅ ∏_{y ∈ μ_s} F_p[T]/(T^M − y)` makes `RS[μ_N, k] = RS[μ_s, k/M]^M` (`M | k`) and `wt(w) = Σ_{y ∈ μ_s} rank_{F_p} C_{M, y}(w(y))` iff `N | p − 1` (at non-split `p = 41`, `C_{2, y}` takes only ranks `{0, 2}`). At `M = k = N/2`, `dist(w, RS[μ_N, N/2]) = min_{a − b = 2 s(w)} (rank C_+(a) + rank C_−(b))` (exhaustive on `5^4` words).
- `[P]`/`[T]` **Universal co-syndrome gap identity & pair extractor (Theorem 2):** in `Z[μ_N][X]/(X^N − 1)`, `Λ̃(X) S_W(X)^r ≡ (−1)^r Λ̃(X) S_G(X)^r (mod X^N − 1)` for every frequency split `W ⊔ G` and `r ≥ 1`, giving clean-zone rows `[r(k − 1) + 1, N − 1 − e]` and integral invariants in `I_e(Z)` past unique decoding (`deg = 8, 14, 17` at `(16, 4, 6)` and `(32, 8, 12..13)`). The sign-twist `S(X) S(−X) mod (X^N − 1)` kills all singletons (`0` on pair-free sets) and extracts only antipodal pairs on `μ_{N/2}` with non-increasing relative density `d_2/(N/2) ≤ e/N`.
- `[X]`/`[P]`/`[T]` **Correction to `SPARSE_SYNDROME_IDEAL` §7:** unrestricted `d_0 = k + 3` at `D = 2e` fails when `e ≥ k + 2`: at `(16, 12, 6, 4)`, `(I_6)_d = 0` across all `16` weights for `d ≤ 7 = k + 3`, and `d_0 = 8 = e + 2` with `3e − N + 1 = 3` quadratic co-syndrome forms `Φ_J^{(2)}(s) = [X^J](Λ̃(s; X) S_W(X)^2 mod (X^N − 1))` (`2, 3, 6, 5` forms at `(8,6,3), (16,12,6), (16,14,7), (32,24,12)`; at `(8,6,3)`, `Φ_3^{(2)}` is identically the `28`-term primitive integer quintic). Conjectured complete law `[C]`: `d_0 = max(k + 3, e + 2)` with `max(2, 3e − N + 1)` forms.
- `[P]`/`[T]` **Graeffe–Bezout descent (Theorem 3):** in `Z[μ_N][X]`, `Λ_rev(X) S_W(X) = X^k P_L(X) − X^N P_R(X)`, and multiplying `A_L(Z) ≡ Z^{2k'} A_R(Z) (mod Λ_0(Z))` by `Λ_0(−Z)` halves `k ↦ k/2` uniformly across singletons and antipodal pairs without case splits, terminating at `c_e^{2^n} (U − 1)^e`.

**Do not repeat:** treating single-shift linearity `(A_e + A_o) + z(B_e + B_o) = 0` as a bound past `C(N, e)` or a proof of H1; quoting `d_0 = k + 3` at `D = 2e` for `e ≥ k + 2` (`ρ ≤ 1/4`).

**Next:** lift the 1-slot co-syndrome identity `Λ̃ S_W^r ≡ (−1)^r Λ̃ S_G^r` to the `d`-slot symmetric tensor torus `Z[X_1, …, X_d]^{S_d} / (X_i^N − 1)` using `𝒯^±` across slots to build integral forms of degree `≲ C(N, e)^{1/a}` cutting out lines outside `V_e ∪ Sec_a(C)`, and prove the `k + 3` half (`e ≤ k + 1`) in polarized form. The prize is not proved.

## 2026-11-18 — The trace theorem, and where it stops (scroll note §70)

**Result:** a vertex-free pencil has at most one bad challenge per split locator, in characteristic 0 and in every field, because the key equation is linear in `z` `[P]`. On a sector quotient, pullback locators contribute at most one challenge per image locator, and the distinct challenges from those locators number at most the number of image locators; for quotient excess 1 this matches the section 42 lower bound `[P]`. The structured half would follow if every challenging locator were a pullback of a quotient of positive excess, or if that same count held for locators that are not pullbacks. That repetition is open. The `N = 2` cancellation shows a root can come from a sum of two classes that each give none. Equidistribution is not a separate step: the equation is linear in every field, and the prime part is the same linearity after reduction. The repetition for non-pullback locators, and the bound on their number, are still open. The prize is not proved.

**Do not repeat:** reopening the one-locator trace; treating equidistribution as a missing step of this argument.

**Next:** whether the one challenge repeats across locators that are not pullbacks, and a bound on the number of such locators. The prize is not proved.

## 2026-11-18 — Common vanishing is one locator (scroll note §68)

**Result:** `A_e + A_o = B_e + B_o = 0` means `⟨Λ, S(u)⟩ = ⟨Λ, S(v)⟩ = 0` for the one locator `Λ = Λ_e(X^2) + X Λ_o(X^2)`, so `Λ ⋆ a = 0` and `Λ ⋆ b = 0` `[P]`. The common vanishing is a vertex. On a vertex-free pencil a locator with `B_e + B_o ≠ 0` contributes one challenge, and a locator with `B_e + B_o = 0` contributes none. The sector saving is the repetition of that one challenge across many locators, which section 65 gives for pullbacks. Equidistribution was not used. The prize is not proved.

**Do not repeat:** reading a cancellation between the two sector pairings as the absence of a locator.

**Next:** the repetition of that one challenge across locators that are not pullbacks. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The split key equation stays linear (scroll note §67, `o026zzy`)

**Result:** the key equation is `(A_e + A_o) + z (B_e + B_o) = 0` `[P]`. The sector pairings do not depend on `z`, so the left side is affine. Two roots force both `A_e + A_o` and `B_e + B_o` to vanish, which is a vertex or a dependency between the sectors, not an extra challenge. At the section 66 integers, `48 + 28z = 0` has the one root `−12/7` `[T]`. The prize is not proved.

**Do not repeat:** looking for a new splitting; reading a cancellation of sectors as a second root.

**Next:** when both sector sums vanish for a pencil with no vertex. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The moment splits into two sectors (scroll note §66, `o026zzy`)

**Result:** for `N` even, `⟨Λ, S(u)⟩ = ⟨Λ_e, S(u_e)⟩ + ⟨Λ_o, S(u_o)⟩`, where the even pairing is `Σ a_r · 2 S_r(u_e)` and the odd pairing is `Σ b_r · 2 S_{r+1}(u_o)` `[P]`. The crossed sums vanish. The pullback case is the absent odd pairing and recovers the factor `2` of section 65. A bad challenge is a root of the sum of the two sector forms, which may cancel, and that cancellation is the remaining structured gap. Checked at `N = 4`: pairings `20 + 28 = 48` `[T]`. The prize is not proved.

**Do not repeat:** reproving the pullback theorem; treating the odd sector as unshifted.

**Next:** whether the two sector forms can cancel for a pencil with no vertex. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — A pulled-back locator is the quotient ratio (scroll note §65, `o026zzy`)

**Result:** if `u` and `v` are pullbacks along `x ↦ x^m` and `Λ(X) = Λ'(X^m)`, then `⟨Λ, S(u)⟩ + z ⟨Λ, S(v)⟩ = m (⟨Λ', S(ũ)⟩ + z ⟨Λ', S(ṽ)⟩)` `[P]`. The root is the section 42 ratio of the image locator, so these challenges number at most the number of image locators. Checked at `N = 4`, `m = 2`, `Λ(X) = X^2 − 3`, both ratios `−2/5` `[T]`. Pencils that are not pullbacks remain open. The prize is not proved.

**Do not repeat:** reproving the weight-1 sector saving.

**Next:** bad challenges of a pencil that is not a pullback, at error weight greater than 1. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — A pullback ratio is constant on cosets (scroll note §64, `o026zzy`)

**Result:** if `u` and `v` are pullbacks along `x ↦ x^m` for `m > 1`, then `S_1` vanishes and the section 63 ratio is the constant `−S_2(u)/S_2(v)`, or the zero form when `m` does not divide `2` `[P]`. So `z(α) = z(βα)` whenever `β^m = 1`, and the image has size at most `1`, hence at most `N/m`. On the quotient for `m = 2` this is `−S_1(ũ)/S_1(ṽ)`. This is the weight-1 case of the sector saving. Weight `t > 1` is still open. The prize is not proved.

**Do not repeat:** reproving the weight-1 bound; adding branches for the proportional or vanishing cases.

**Next:** the characteristic-0 upper bound for error weight greater than 1. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — Bad challenges lie under one Möbius map (scroll note §63, `o026zzy`)

**Result:** for `RS[k]`, `1 ≤ k < N`, `v ≠ 0` and no vertex, the bad challenges at `t = 1` are contained in the image of one Möbius transformation, so there are at most `N` of them `[P]`. When `ν(α) = α S_1(u) − S_2(u)` and `δ(α) = S_2(v) − α S_1(v)` are not proportional, `z(α) = ν(α)/δ(α)`. This is `(iα − 1)/2` for the section 58 pencil and `(α + 1)/(α − 1)` for the section 62 pencil, whose bad set `{0, i, −i}` is the finite image. When the two forms are proportional the image is a constant, or an affine map through that constant and one further root. The prize is not proved.

**Do not repeat:** demanding a value at every point of `μ_N`; restricting the domain to `{v ≠ 0}`.

**Next:** the characteristic-0 upper bound for error weight greater than 1. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — Three bad challenges are not a Möbius image (scroll note §62, `o026zzy`)

**Result:** the t=1 statement for `RS[k]` on the whole domain is false `[X]`. At `N = 4`, `k = 2`, `u = (0, 1, 0, 0)`, `v = (1, 0, 0, 0)` on `{1, −1, i, −i}`, there is no vertex and the bad challenges are exactly `{0, i, −i}`. A Möbius image of four points has four values or one. At `N = 2` every constant pencil has a vertex, so `N = 4` is the smallest. This does not settle the structured claim at `t = 1`. The prize is not proved.

**Do not repeat:** restricting the domain of `z`; repairing this by another bound on `k` or on the words.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The support of v is not the t=1 domain (scroll note §61, `o026zzy`)

**Result:** the t=1 statement for `RS[k]`, `1 ≤ k < N`, is false `[X]`. At `N = 4`, `k = 2`, `u = (0, 0, 0, 1)`, `v = (0, 0, 1, 1)` on `{1, −1, i, −i}`, there is no vertex and the four bad challenges are the values of `z(α) = (iα − 1)/2`. `v` is nonzero only at `{i, −i}`, where that function takes only `−1` and `0`. At `N = 2` every constant pencil has a vertex, so `N = 4` is the smallest. This does not settle the structured claim at `t = 1`. The prize is not proved.

**Do not repeat:** restricting the domain of the Möbius function to `{v ≠ 0}`; repairing this by a bound on `k`.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — A nonzero v is not a t=1 Möbius list (scroll note §60, `o026zzy`)

**Result:** the t=1 statement with `v ≠ 0` and no vertex is false `[X]`. At `N = 2`, with only the zero polynomial, `u = (1, 1)` and `v = (1, 0)` on `{1, −1}`, there is no vertex and the only bad challenge is `z = −1`. This does not settle the structured claim at `t = 1`. The prize is not proved.

**Do not repeat:** repairing this by restricting `k` or excluding the word; treating `v = 0` as a pencil.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The t=1 Möbius list fails at N=2 (scroll note §59, `o026zzy`)

**Result:** the statement that a vertex-free pencil of error weight 1 has exactly the N values of one Möbius function is false for unrestricted degree `[X]`. At `N = 2`, `k = 1`, `u(1) = 0`, `u(−1) = 1`, `v = 0`, every challenge is bad: the constants `0` and `1` each agree off one point. Both points are error points for every challenge. The bad set is the whole line. This does not settle the structured claim at `t = 1`. The prize is not proved.

**Do not repeat:** repairing the statement by restricting `k`; returning to pullbacks under `z ↦ z^2`.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The four roots are excess-1 values (scroll note §58, `o026zzu`)

**Result:** all four roots `0`, `−1`, `(−1 ± i)/2` are bad challenges of the section 57 pencil, and they are the values of `z(α) = (iα − 1)/2` on `μ_4` `[T]`. That is the section 42 count `N/m = 4` for the excess-1 quotient by the trivial subgroup. The quadratic pair is not one challenge of the degree-2 quotient: that equation is `z = −1/2`, which is not bad. The pencil does not refute the structured claim `[D]`. The pullback formulation was too crude. The prize is not proved.

**Do not repeat:** reading this divisor as a counterexample to the structured claim; repairing it by requiring stability under `z ↦ −z`.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The bad divisor is not a pullback (scroll note §57, `o026zzs`)

**Result:** the smallest pencil is `N = 4`, `t = 1`, words `u = (0, 0, 0, 1)` and `v = (0, 0, 1, 1)` on `μ_4 = {1, −1, i, −i}`, code of degree less than 2. The bad divisor is the simple roots of `2Z^4 + 4Z^3 + 3Z^2 + Z`, namely `0`, `−1`, `(−1 ± i)/2`. Degree 4 exceeds `t + 1 = 2`, and the support is not stable under `z ↦ −z`, so it is not a pullback under an iterate of `z ↦ z^2` `[X]`. The structured claim does not follow. The prize is not proved.

**Do not repeat:** repairing the ideal inclusion; returning to minors, norms, cross terms, or column types; splitting this pencil into a sector and a line.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The minor ideal does not descend (scroll note §56, `o026zzr`)

**Result:** `I_N · (1 + X^{N/2}) ⊂ ι(I_{N/2})` is false `[X]`. At `N = 4`, `t = 1`, `w = 2`, supports `{0}` and `{1}`, the locator-column minor is `X − 1`, and `(X − 1)(1 + X^2) = −1 + X − X^2 + X^3` is not in the image of `ι`. The minor one level down is `Y − 1`, with image `X^2 − 1`. The structured claim does not follow. The prize is not proved.

**Do not repeat:** the norm identity; the cross-term descent of one minor; repairing this inclusion by splitting the ideal into summands.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The cross term is not a lower minor (scroll note §§54–55, `o026zzn`)

**Result:** the product rule is `(A + XB)(A' + XB') = (AA' + Y BB') + X(AB' + A'B)` `[P]`. For a `2×2` determinant the cross term is `Y det(B)` `[P]`. With the challenge in place of the fold, `(Λ_e + z Λ_o)(u + z v) = (Λ_e u + Y Λ_o v) + z(Λ_e v + Λ_o u) + (z^2 − Y)Λ_o v`, and `z^2 − Y = (z − X)(z + X)` has degree 2 `[P]`. From size 3, `Y σ_2` is a sum of mixed-column minors and not one minor one level down `[X]`. Smallest: `N = 4`, supports `{0,1}`, `{0,3}`, `{1,2}`, cross term `2(X^2 − 1)`. The term that is not an integer times any lower minor is `1 − 3X^4 + 2X^6` at `N = 8` on `{0,1}`, `{2,3}`, `{4,7}`. Degree 2 is a fibre, not a line of section 18. The structured claim does not follow. The prize is not proved.

**Do not repeat:** the norm identity; repairing `σ_2` by a split into pure and mixed columns, or by allowing an integer content; reading degree `≤ t+1` as a section 18 line; reading divisibility by `1 + X^{N/2}` as the vanishing of a half-minor.

**Next:** the characteristic-0 upper bound for a pencil with no vertex, the open half of section 42. The cross term `1 − 3X^4 + 2X^6` is not a lower minor, not a fibre equation of the bad set, and not a line. Equidistribution was not reached. The prize is not proved.

## 2026-11-18 — The norm identity fails at two points (scroll note §§52–53, `o026zzm`)

**Result:** one locator factors as `P_{E'}(Z) · P_{O'}(XZ)` `[P]`. For two points, `D_N({a},{b}) = ι(D_{N/2}(T_0)) + X ι(D_{N/2}(T_1))`, and the field norm equals `D_0^2 − Y D_1^2` with no extra monomial `[P]`. The identity `D_N = u · Norm(D_{N/2}(T_0), D_{N/2}(T_1))` fails at `N = 4` on `{0}`, `{1}`: `D = X − 1`, norm `2` `[X]`. The additive reading fails at `N = 8` on `{0,1}`, `{2,6}`, `{3,4}`: the group-ring minor is `2X(1 − X^2)(1 + X^4)`, zero in `Z[ζ_8]`, while the even-half determinant is `2` `[X]`. Supports in one coset still descend, by `ι` or by `X^{m(m−1)/2} ι` `[P]`. The structured claim does not follow. The prize is not proved.

**Do not repeat:** reading the field norm of a minor as a minor of the interleaved supports; repairing the failure by a split into pure and mixed columns; treating the zero polynomial as both half-determinants vanishing.

**Next:** name the mixed-column cancellation in `2X(1 − X^2)(1 + X^4)` and bound it for the pencil minor. Equidistribution was not reached. The prize is not proved.

## 2026-11-17 — Even fold at `N = 64`, and the sector challenge polynomial (scroll note §§48–51, `o026zzl`)

**Result:** for the group-ring determinant of four disjoint 3-subsets, an even fold is exactly `ν_{X+1}(D̃ mod 2) ≥ N/2`, and characteristic-0 singularity is that event times exact balance `[P]`. On `400000`, `400000` and `4000000` samples the even-fold rate is `0.7412`, `0.08359`, `0.001246` and the conditional balance is `7.32·10^{−4}`, `4.79·10^{−4}`, `4.01·10^{−3}` `[T]`. Of the `20` singularities at `N = 64`, `19` are the zero polynomial and none is dihedral. The `t' = 1` challenges of a sector pencil are the subgroup, their monic polynomial reduces to `Z^{N/m} − 1`, and the full set is the unique nonempty `0`-`1` set balanced at every level `[P]`. H3 at `t' = 1` has `κ = 1`. KKH 2026/782 §2.1 is this pencil for the sum, with Lemma 1 the distinct-value bound when `p > s^{s/2}`.

**Do not repeat:** an independent or symmetric even/odd split (joint over product is `4.93`, `109`, `1650`, and the odd part dominates); section 45's mean sparsity as a property of the non-zero singular determinants; a constant factor per doubling for either piece of the mod-2 factorisation; rotation orbits of 3-subsets as the balanced configurations (depth `0` on all `64` and `896` orbits).

**Next:** why the locator determinant is the zero element of the group ring, at rate about `N^{−3}` (`N^3` times the rate is `1.10`, `1.15`, `1.25`). The mod-2 factor has no formula. The prize is not proved.

## 2026-11-17 — `t+2` challenges inside the unique radius need not be one line (round note §252, `o026zf`)

**Result:** on `μ_8 ⊂ F_17`, degree `3`, radius `2` (`d+2t+1 = N`), the line in `o026zf` has distance exactly `2` at `β ∈ {2,7,10,15}` and nowhere else in `F_17` `[T]`. The codewords are `1+x+2x^2`, `9+5x+x^2`, `9+12x+x^2`, `1+16x+2x^2`, which are not collinear. The supports are the four pairs of product `9`, locator `X^2 − β X + 9`. The syndrome window has length `5 = 3t−1`.

**Do not repeat:** treating `t+2` as a theorem inside `d+2t+1 ≤ N`; trying to promote `ρ^N=1` at `t+2` challenges to an identity. The `(7,2,2)` census is not this configuration (four disjoint pairs do not fit in `μ_7`).

**Next:** the third-of-the-domain theorem is the one the second variation proves, and §252 shows the next integer fails. A stronger threshold, if one exists, has to live strictly between `⌊(N−d)/3⌋` and the Polishchuk–Spielman count. The prize is not proved.

## 2026-11-17 — A moving node produces a `k^2` moment (round note §251, `o026ze`)

**Result:** the coefficient of `β^2` in `(α+βγ)(ρ+βμ)^k` is `ρ^{k-2} μ k (α μ (k-1)/2 + γ ρ)`, with leading term `(α μ/2) k^2` `[P]`. For two distinct nonzero nodes the `6×6` confluent Vandermonde has determinant `-4 ρ^3 σ^3 (ρ-σ)^9`. Three jets per node, hence `3t` moments, force every velocity to vanish. On `μ_N` that is `t ≤ (N-d)/3`. If a node satisfied `ρ^N=1` identically, `N ρ^{N-1} ρ'=0` and the split prime makes `N` invertible, so the velocity vanishes with no moment count.

**Do not repeat:** expecting fewer than `3t` moments to kill a free node; differentiating `ρ^N=1` at finitely many challenges as if it were an identity.

**Next:** show that `ρ(β)^N=1` at `t+2` challenges, for a node of a catalecticant pencil, is an equation of degree at most `t+1`. The prize is not proved.

## 2026-11-16 — Lines of locators through `μ_7`-pairs keep a fixed node past three pairs (round note §250, `o026ze`)

**Result:** the `21` pairs from `μ_7 ⊂ F_29`, plotted as `(r+s, rs)`, have `126` lines through at least three of them. Any line through four or more pairs has one element of `μ_7` in every pair. The longest has six pairs, all through that fixed node. A line with no common node meets at most three `[T]`.

**Do not repeat:** reading a degree-`2` coefficient family as this linear picture (the Cramer degree is `2`).

**Next:** the same count for locator curves of degree `2`, which is the degree of a Berlekamp–Welch cofactor. The prize is not proved.

## 2026-11-16 — A moving locator survives until the window has length `2t` (round note §247, `o026ze`)

**Result:** for a primitive locator `μ + β ν` of exact order `t`, the affine syndromes on `m` convolution windows have dimension `max(2t − m, 0)` `[T]`, for `t ≤ 4`. The dimension hits zero at `m = 2t`. On `μ_N` the Berlekamp–Welch window has length `N − d − t`, which is at least `2t` exactly when `t ≤ (N − d)/3`. Above that radius the dimension `3t − (N − d)` is positive: `3` at `(16, 4, 5)`, `1` at `(7, 2, 2)` `[D]`.

**Do not repeat:** expecting the convolution length alone to kill a moving root inside the open interval; treating a trailing zero coefficient as order `t`.

**Next:** use that the roots lie on `μ_N` and that the quotient has degree `< d`, which cuts the remaining `3t − (N − d)` dimensions. The prize is not proved.

## 2026-11-16 — One line for every challenge past the divisibility threshold (round note §246, `o026zd`)

**Result:** if `t+2` challenges lie on one codeword line, the weight sum `|U|(|A|−1) ≤ |A|t` forces `|U| ≤ t`, so every challenge is within distance `t` `[P]`. The §245 sentence that `|U| ≥ t+2` admits no close challenge is false `[X]`. Berlekamp–Welch over `F(β)` and the Polishchuk–Spielman test produce the line once `|S| > (t+1)N/(N−d−t+1)`, inside `d+2t+1 ≤ N` `[P]`. At positive rate that threshold has order `N`. The sharp count `t+2` holds by census at `(7,2,2)` `[T]`. At length `8`, degree `< 2`, radius `3`, exactly `8` challenges are close and the joint disagreement has size `6` `[T]`.

**Do not repeat:** reading `|U| ≥ t+2` as an empty close set; using `t+2` as a proved threshold at positive rate; dropping the hypothesis `d+2t+1 ≤ N`.

**Next:** a divisibility lemma that reaches `|S| = t+2` when `N` is only a little larger than `d+2t+1`. The prize is not proved.

## 2026-11-16 — A disagreement set larger than `t` admits at most `t+1` close challenges (round note §245, `o026zc`)

**Result:** for a fixed codeword pair, each disagreement cancels at most one challenge `[P]`. If the disagreement set has size `≥ t+2`, no challenge is within distance `t` of that line. Size `t+1` with distinct ratios gives exactly those `t+1` challenges; size `≤ t` gives every challenge, and inside `d+2t+1 ≤ N` the codeword is unique. The monic Berlekamp–Welch locator of a fixed support satisfies the key equation for both `u_0` and `u_1`, at `(8,2,2)` and at the gap point `(16,4,5)` `[T]`.

**Do not repeat:** treating `t+1` close challenges as already a global line (the distinct-ratio example meets `t+1` and stops); folding to cross the unique-radius gap.

**Next:** show the leading `β`-coefficient of a content-1 kernel locator is a scalar multiple of the constant term. The counting lemma then puts their common zero set at size `≤ t`, which is one line for every challenge. The prize is not proved.

## 2026-11-16 — BW minors of a line have β-degree `t+1` (round note §244, `o026zb`)

**Result:** on `μ_N ⊂ F_p` the Berlekamp–Welch matrix of `u_0+β u_1` is `M_0+β M_1` with `M_1` supported on the `t+1` locator columns `[P]`. Every minor has degree `≤ t+1`. Inside the unique radius `d+2t+1 ≤ N`, at least `t+2` challenges of distance `≤ t` make every maximal minor identically zero. Fixed-support errors share one monic locator on every 1-dimensional fiber; `t+1` distinct cancellation ratios produce exactly `t+1` close challenges and stop `[T]`. Four private one-point errors on `μ_8` collapse to global lines `[T]`.

**Do not repeat:** expecting a fold to cross from `⌊(N−d)/3⌋` to the unique radius (a split support doubles relative distance); treating the §243 degree-2 witness as inside this regime (`d+2t+1 = 9 > 8`).

**Next:** from a kernel vector of `β`-degree `≤ t+1`, deduce that its locator part is independent of `β` up to a scalar. The leading coefficient is then a common error locator for `u_0` and `u_1` via the FFT convolution on `k ≥ d+t`. The prize is not proved.

## 2026-11-16 — One affine line at half the domain, degree 1 only (round note §243, `o026za`)

**Result:** even \(N\), agreement \(k=N/2+1\), at least \(N/2+1\) challenges: the nearest-value curve is one affine symbol, multiplicity \(k\) `[P]`. A second line costs at least \(N+2\) positions because the surplus is \(2\). Sharp at \(|A|=N/2\) and at agreement \(N/2\) `[T]`. Degree \(<2\) on \(\mu_8\subset\mathbb{F}_{17}\): five challenges at agreement \(5\), every codeword line matches \((u_0,u_1)\) in at most \(4\) positions `[T]`. For degree \(<d\), triple intersections give one codeword line at distance \(\lfloor(N-d)/3\rfloor\) `[P]`. The open interval is from that radius up to the unique radius when \(d>1\).

**Do not repeat:** reading a fold of a split support as a distance-preserving step (relative distance doubles); treating the degree-1 half-domain count as valid for degree \(\ge 2\).

**Next:** close \(\lfloor(N-d)/3\rfloor < t \le \lfloor(N-d-1)/2\rfloor\) for \(d>1\), or show the degree-2 witness is the start of a family that occupies the whole interval. The prize is not proved.

## 2026-11-16 — The sparse-syndrome ideal: a pattern-free root bound (`notes/SPARSE_SYNDROME_IDEAL_20261114.md`, harness `experiments/sparse_syndrome_ideal_audit.py`)

**Result:** a form of degree `d` vanishing on every syndrome of weight `≤ e` bounds the close challenges of any line not inside one secant space by `d` (root bound, `[P]`). The ideal is defined over `Z`, so one form serves every split prime and `p` enters only through `ε^* p`. The prize reduces to the cut-out degree (regularity) of one subspace arrangement: the `e`-secant spaces of `μ_N` on the rational normal curve; the union bound is its Derksen–Sidman worst case. First degrees `[T]`: `d_0 = N − 1` for chords (`D = 4`) on `μ_8, μ_16`; `[C]` `d_0 = k + 3` at `D = 2e` on 2-power domains (six cases; fails off 2-powers). The fold rewrites the ideal as a 2-interleaved arrangement at level `N/2` with cost 1 per single and 2 per pair. Exact fold monotonicity of the bad count is false at `N = 8` (6 against 4). At `D = 2e` the lowest forms vanish on the whole `(e−1)`-secant variety of the rational normal curve (to order 2 along the curve for `e = 2`); by the MDS property of the whole curve that component is harmless, so the needed statement is a *line* cut-out degree (note §9). At `(8, 4, 2)` the forms of degree `≤ 8` cut out the chords plus the twisted cubic (Hilbert function `31d − 99` at `d = 11..13`), giving at most 8 bad challenges per line at that prime against an observed 6–7.

**Line cut-out test (note §10):** the forms of low degree cut out the arrangement up to the harmless curve component at three points: `(8,4,2)` by degree 8, `(16,4,2)` by degree 20, and the list-decoding point `(8,5,3)` by degree 14 (the arrangement plus 32 points; degree 15 generates the whole ideal). Against the baseline (points in general position with the same incidence: 10, 24, 20) the saving is 0.26–0.51 bits (computed at one prime; persistence checked on finitely many degrees). At the prize the baseline degree fits under `ε^* p` from `a ≈ 9750` (`δ ≈ 0.4907` at rate ½) and is `2^{146.95}` at `a = 8193`: proving `c_line ≤` baseline would give a safety rung near 9750; the rung 8193 needs about 20 more bits from the smooth domain, which the small cases do not show. Rate-½ point `(16,8,4)`: `d_0 = 11 = k + 3`, as predicted. Polarization form `[P]`: degree-`d` forms are symmetric polynomials of degree `≤ D − 1` in each of `d` variables vanishing on the points of `μ_N^d` with at most `e` distinct coordinates.

**Target 1 worked symbolically (note §12):** baseline `= D · C(N,e)^{1/a}` exactly (attack scale times `D`); `c_line ≥ max(M_max, d_0)`, so Target 1 is the safety half at the baseline rung, not an easier statement. Proved: the locator duality (`s ∈ W_E` iff `H(s)σ_E = 0`; close challenges are split divisors on an `a × 2` determinantal scroll in `Sym^e P^1`); the members' Plücker coordinates are the degree-`a` Veronese of `Sym^e P^1` (Schur functions in the `e × a` box); the slice by an `(a+1)`-space through the line is a projection of that Veronese image. Slice bound: if the slice imposes independent conditions in degree `d_U = (a/𝑒) C(N,e)^{1/a}`, the line has at most `d_U + 1` close challenges; sharp at `N = 8`, `p = 17` (7). Conjecture S (slice independence) would give safety from `a ≈ 9150` (`δ ≈ 0.4913`), not 8193.

**Do not repeat:** fold monotonicity of the bad-challenge count alone (false at the horizon, note §8); pull-backs from locator space as low-degree forms (degree `2N − 2` against `N − 1`).

**Next:** a regularity theorem `c_line ≤` baseline for the secant arrangement of `μ_N` on the rational normal curve (would give the rung near 9750); measure whether the saving grows in the list-decoding regime (it does not from `N = 8` to `16` at the unique-decoding edge); a proof of `d_0 = k + 3` in the polarization form (interpolation on the fat diagonal of `μ_N^d`). The prize is not proved.

## 2026-11-14 — `N = 64`, two singles: window rigidity holds outright (round note §238, `o026yv`)

**Next:** six singles via the case split of dyadic note §32.8 (non-descending `S` need `rank[v_7; v_m] ≤ 1`, a scan over `U` alone; descending `S` are joined against `v_7 × v_m`), at two primes; even windows with four singles. The prize is not proved.

## 2026-11-14 — `N = 64`, four singles: every odd-window zero needs antipodal pairs at level 32 (round note §237, `o026yu`); pair-free 13-subsets of `μ₃₂` never make a two-column minor vanish

**Do not repeat:** listing codimension-one matches at `N = 64` (hundreds of millions; count only); single-prime zero counts without a second prime.

**Next:** the same census for `|S| = 2, 6` and for the even windows (they involve `R_S^{even}`); the level-32 rigidity of `U` with pairs, which is the next descent step. The prize is not proved.

## 2026-11-14 — Codimension three removes the sporadic zeros at `N = 32` (round note §236, `o026yt`); energy route retired (dyadic note §31.4–31.5)

**Do not repeat:** energy (`κ²`) inverse theorems as the closing route (sporadic and structured zeros are equally coherent in codimension one).

**Next:** prove `e_5 = e_7 = e_9 = 0 ⟹ antipodal` for 14-subsets of `μ₃₂` by the odd-power-sum descent; test codimension-three rigidity at `N = 64` (sampled); identify the mechanism of the 16 608 structured sets of the `(e_7, e_3)` window. The prize is not proved.

## 2026-11-14 — Ruler law proved for complete supports (round note §235, `o026ys` claim 8); joint status: the structural part reduces to an inverse theorem for the union-middle energy (dyadic note §31)

**Do not repeat:** rotation-only arguments for Conjecture L's exponential families (they bound `s ≤ N`, not the number of classes).

**Next:** an inverse theorem for `E(D) = Σ |e_t(T ⊎ T′)|²` (many split divisors in a low-dimensional `W` force dihedral structure); two-hole universality of the ruler law. The prize is not proved.

## 2026-11-14 — 2-adic profile calculus for pair-free coefficients (round note §234, harness `o026ys`; joint with dyadic note §§28–30): exact tie-set valuation formula; mod-4 nonvanishing true at `N ≤ 32`, false from `N = 64`; two-hole profile law; flip module = ruler partial sums

**Do not repeat:**
- finite-digit (mod 4, mod 8) uniform closings of the pair-free conjecture (two-hole family reaches `2d` at `N = 64`; BC 13 reaches `3d`);
- tropical (valuation-profile) certificates inside one support (profiles coincide below the hole threshold);
- reading the flip-module rank `~2d/log₂ d` as a cap on `k(A)`: it caps second-order certificates only.

**Next:** prove the ruler law (q-Vandermonde elementary divisors); identify the fourth-hole invariant (tie-set parity at the tied depth); in the dyadic note's framework, control complete-section families through their rotation sets `k(F_S)`. The pair-free conjecture, Conjecture L and the prize are not proved.

## 2026-11-14 — The field half in spin-1 character form (round note §233, harness `o026yr`): the coordinate line at rung 8193 is the tripotent statement; size-based certificates stop at constraint/freedom 1.284 against the answer rung's 1.256; a proof needs 72 % of square-root cancellation

**Do not repeat:**
- `L¹`, large-sieve or Fourier-majorant certificates for the field half (capped at `1.436^D`, attained by the dual code);
- `ℓ²`, norm, Minkowski or theta-series certificates at the answer rung (about `2^{23406}` lattice points in the relevant ball);
- spin, Clebsch–Gordan or fold-factorization rewrites offered as bounds (they are identities).

**Next:** Conjecture P₇₂ (partial square-root cancellation of `∏ χ_1` over the dual Reed–Solomon code in the sparse regime), or an obstruction to it; for lines other than the coordinate line, (L1) and (L2) remain. The prize is not proved.

## 2026-10-26 — Sine ratios are Dirichlet kernels (round note §232, harness `o026yq`): size-1 compatible relations `≤ h(h−1) = 2^{12}`, so (D0) reduces to relations of size `≥ 2`

**Do not repeat:**
- anti-concentration or volume bounds for size-`≥ 2` relations (long kernels on structured sums defeat them);
- the trivial `h^{2r}` count.

**Next:** an inverse theorem: a size-2 compatible relation (convolution with two kernels) forces the transversal sum into an
explicit structured family; then bound that family's skeleton weight at `n = 256`. Start by classifying the 432 size-2 relations
at `n = 32`. The prize is not proved.

## 2026-10-26 — `[X]` of the §229 harness (round note §231): signed-zero key bug and `pinv` cutoff bug; corrected censuses; compatible associates `1.68 → ~4.8` (`n = 32 → 64`)

**Do not repeat:**
- `np.round(...).tobytes()` keys without `+ 0.0` (signed zeros);
- `np.linalg.pinv` without an explicit `rcond` on rank-deficient log-unit matrices.

**Next:** a third point for the compatible-associate growth (`n = 128`, sampled); or a proof bounding compatible relations.
The prize is not proved.

## 2026-10-26 — `[X]` of §229 (round note §230, harness `o026yp`): full-support associate classes at `n = 64` are large (max 12 906; the unit class is one class of 180 464); the (D0) target is compatible associates (about 6 per sum at 64), not class size

**Do not repeat:**
- windowed (support-limited) associate censuses (they undercount by orders of magnitude);
- bounded associate-class forms of Conjecture U (false at `n = 64`).

**Next:** measure the growth of the compatible-associate count from `n = 32` (exhaustive) to `n = 64` (the o026yp sampler), then
a sampled estimate at `n = 128`. A sparsity proof should target compatible relations (exponents in `{−2..2}` with the support rules).
The prize is not proved.

## 2026-10-26 — §229 addendum: parity lemma (associate ratios have even sine-degree); non-unit classes ≤ 5 at `n = 64` (support ≤ 6), singletons at 128 (support ≤ 4); embedding geometry cannot prove (U_C)

**Do not repeat:** Blichfeldt, Henk or regulator-volume bounds for (U_C). The slack is about 300 bits at rank 64, so they lose
`e^{205}`. **Next:** a sparsity proof through `Δ_{f−}Y = ±2^mΔ_{f+}X` in `Z[t]/(t^N+1)`, or full-support class counts at `n = 64`
(`3^16/2` sums, a C job). The prize is not proved.

## 2026-10-26 — (D0) reduced to bounded associate classes (round note §229, harness `o026yo`): non-unit classes `≤ 2` / `≤ 3` / `1` at `n = 32` / `64` / `128` (windows); (D0) needs `≤ 2^{13}` at 256

**Result:** the ideal-sharing bound is §184(f)'s Conjecture U. The form the rate-½ attack on 8193 needs is weak: a bounded
constant `C ≤ 2^{13}` for non-unit classes, plus `f_unit ≤ ½`.

**Do not repeat:**
- product-to-sum chains as the generator of associate relations (`[X]`, 14/37);
- B.20/§228's norm filter as new (it is §184(d)).

**Next:** prove (U_C) for some explicit `C` at conductor 256. A height argument is the candidate: both sums have every conjugate at
most `2h`, so the unit ratio lies in a box in log-space against the regulator of `Q(ζ_{256})^+`. The box-to-covolume heuristic
gives `O(1)` lattice points away from small conjugates.

The prize is not proved.

## 2026-10-26 — Klein-stratum collisions live on small-norm denominators (round note §228, harness `o026yn`): exact `n = 32` census (81 unit-type plus 9 of norm `31²`); small-norm share `1 → 0.27 → 0 → 0` at `n = 32…256`; prize-horizon odd norms `2^{222}`–`2^{276}`

**Result `[T]`/`[M]`/`[C]`:** (D0) for the rate-½ reflection attack on rung 8193 is supported structurally, not only by the flat
`σ = 1.11`. The collision-carrying fibres (unit and tiny odd norm) disappear by `n = 128`.

**Do not repeat:**
- "unit fibre only" as the collision class: `31²`-norm collisions exist at `n = 32`;
- the 5-hour §181 rerun for this question: sampling with exact norms answers it.

**Next:** bound the number of signed transversal sums sharing an odd ideal of norm `≥ 2^{200}` (that would prove (D0)); then the
named-prime certificate for the rung-8193 attack at BLS12-381, which is a (★′)-type lattice run.

The prize is not proved.

## 2026-10-26 — Crystal strata (round note §227, harness `o026ym`): the answer point is an entropy balance of pulled-back hyperplane arrangements at the coset scale; random-plane (glass) rung `4115`, crystal `8193`; RSB §32's cavity route is capped by the crystals; (D0) is cross-skeleton sharing, flat at `1.11`

**Result `[P]`/`[T]`/`[D]`/`[C]`:**
- MCA is a line meeting the codim-`a` secant planes of `ν(μ_n)`. The first two replica moments are MDS-universal, so the REM is exact
  there and its frontier is `a_REM = 4115`.
- The clique (G1.2), twist (G28–G29) and two-term (§115) families are pull-back hyperplane arrangements with free incidences. The
  frontier is `n′H_X ≈ log₂q − λ`. The rotation census reproduces NS1003 §31's last attacked rungs at all four rates, the clique gives
  `8193`, and the ratio to REM is `≈ 2.009`.
- The `ρ = ⅛` row is attacked iff `log₂q < 257.29`.
- The cavity loss of RSB §32 is at most `log q − log M_L` on every line.
- (D0) for the `ρ = ½` reflection attack needs skeletons per `γ` `≤ 2^{14.9}` at `n = 256`. Measured: `1.111` (n = 32), `≥ 1.110`
  (n = 64).
- `[X]` (working note): an almost-all-primes attack lemma = §178(c)/§180.

**Do not repeat:**
- "certificates per challenge" as the (D0) statistic: within-skeleton sharing is already absorbed by G7's `comp ≥ 1` floor;
- REM/glass or Parisi-type evaluations of the frontier: the answer point is crystalline;
- averaging over primes for safety: the disorder is `≈ 227.5` bits, less than a rung;
- randomising coset representatives: the clique crystal survives on every union of `μ_M`-cosets.

**Next:**
- the norm filter is derived (B.20: colliding skeletons share `(D)_odd`; the systematic fibre is 2-power-norm sums). Next: tests
  (T1) at `(32,16,3)`, (T2) generating the unit fibre at `n′ = 32, 64` against buckets64's tail, and (T3) the unit fibre alone at `n′ = 128`;
- if needed, a §181 rerun (`--full`, about 5 h, 59 GB) keeping the 3 576 `γ` with more than 64 skeletons, to look for a systematic
  identity.

The prize is not proved.

## 2026-10-25 — Ruler kernel `(K(z)−1)(K(w)−1) = 0` linearises every fold digit: `D(S) ≡ M_Y + Σ P_s c_s`, `c_s = [z^jw^k](w−z)(z^s+w^s)H_YH_Y`; **theorem: every section over a two-defect base `{m₀, m₀+m}` has depth exactly `2^{v₂(m)}(2^{v₂(k−j)}−1)` on every window where this is `< d`, every N** (per-term closed forms); **the carry of two rulers is the ruler of the sum**: `C_aC_b/2 ≡ (x+1)^{d−2^a−2^b}(1+(x+1)^{d/2})` with `C_a = Π(1+ζ^{2^c})`, so `e_se_{s′} ≡ 2(Q + P_sb_{s′} + b_sP_{s′}) mod 4`: the carry layer of the record automaton is explicit; Frobenius carry layer: zero mod 4 reachable only at `(j,k) = (7,23), (8,24)` at N = 64 (conditional note §9.49, harness `o026yk`)

**Result `[P]`/`[T]`:** rung 2 fold digit proved; second digit computable from rulers P, B, Q and the hole series; the rung-2 question = joint vanishing of
fold and carry digits, which happens at N = 64 on two Frobenius windows. **Do not repeat:** fold-digit computations on two-defect bases (theorem);
numerical carry-layer rank searches (explicit columns). The prize is not proved.

## 2026-10-25 — Frobenius base `Z/d ∖ {0, d/2}`: the particle `y = x^{d/2} = 1 + (x+1)^{d/2}` is one plus half a carry, so the fold digit of every window minor is explicit: `M + R`, depth `0` (g odd), exactly `d/2` (`g ≡ 2 mod 4`), `≥ d` (`4 | g`, fold digit `= 0`) for every section, every N `[P]`; all-plus carry depths: exactly `d` for `g ≡ 4 (8)`, `d + f < 2d` for `8 | g` (max `2d − 6`) `[T]`; carry rulers of the records `b_{2^a} = (x+1)^{d−3i/2} + (x+1)^{d−i/2} + (x+1)^{d−i/4}` `[T]` (conditional note §9.48, harness `o026yj`)

**Result:** rung 2 reduced to the carry digit of `D` on the Frobenius base, windows `4 | g`; depth census of flipped sections delegated to a peer session
(results to follow). **Do not repeat:** fold-digit computations on the Frobenius base (closed form); (L2″)-type rigidity there (fails for `8 | g`).
The prize is not proved.

## 2026-10-25 — The record automaton and the defect calculus: for a base `Z/d ∖ Y` the fold digit of the window minor is the minor of the hole, `D(S) ≡ h_jh_{k−1} + h_{j−1}h_k (x^Y) mod (x+1)^{d/2}`; **theorem: P′ one rung below the horizon (all pair-free `T` of size `d−1`) at every N, depth exactly `d + 2^{v₂(k−j)} − 2^{v₂(j)} − 2^{v₂(k)}`** (arc closed form `D(A_{d−1})(1−ζ^j)(1−ζ^k) = 2e_{j−1}e_{k−1}(ζ^{j−1}−ζ^{k−1})`: a defect is a carry; (L2′) `H_jH_{k−2}+H_{j−2}H_k = y^{j−1}(1+y^{k−j})`); two defects `{0,m}`: depth `2^{v₂(m)}(2^{v₂(k−j)}−1)` when `< d`, carry decides above, and flip-rigidity fails exactly at the Frobenius pairs (`m = 8` at N = 32; `m ∈ {8,16,24}`, `v₂(k−j) ≥ 3` at N = 64) (conditional note §9.47, harness `o026yi`, figure `tex/figures/record_automaton.png`)

**Result `[P]`/`[T]`/`[D]`:** rungs 0 and 1 of P′ closed at every N; rung 2 holds at N = 32 by the carry layer, but at N = 64 the Frobenius bases {m, m+16} reach depth ≥ 2d at window (7,22) (2^24 of 2^30 sections each); from rung 2 the proof must follow the carry
digit (mod 4) — the lane's two-defect regime. **Do not repeat:** rigidity checks on one-defect bases (theorem); (L2″) as a route (fails at Frobenius pairs);
fold-digit-only arguments on windows where the minor of the hole has valuation ≥ d/2. The prize is not proved.

## 2026-10-25 — **Theorem: Conjecture P′ holds on every complete section at every N** (one point per antipodal class, all d classes): `D_{j,j′}(T) ≡ D_{j,j′}(T_+) mod π^{δ+1}`, depth exactly `δ(j,k) = V(j−1)+V(k−1)+1+2^{v₂(k−j)}−2^{v₂(j)}−2^{v₂(k)} ≤ 5d/2 − 5 < 3d` (never divisible by 8). Proof = flip expansion `D(T_F) = Σ (−2)^{|F′|} ζ^{ΣF′} D^{(|F′|+1)}(T_+∖F′)` + (L1) `e_i(Z/d) = (x+1)^{d−2^{v₂(i)}}` mod 2 + the all-plus q-binomial closed form + (R2₀): for the pair {0,m} the only surviving group-ring term is `ΣH_iH_{i′} = (1+y)y^{j−2}(1+y^{k−j})`; rotation carries (R2₀) to every pair and every single flip (valuation exactly δ+1). Census at N = 32 complete (no pair-free zero, all sizes); Walsh descent closed form (conditional note §9.46, harness `o026yh`)

**Result `[P]`/`[T]`:** horizon case of P′ closed at all levels; confirmations exhaustive at N = 16, 32 and via the expansion for all 2^d sections at
N = 32, 64, 128. Partial bases (t < d): carry layer consistent at t = 7–13 (N = 32), all-plus rigidity fails (t = 5 at 16; t = 11–14 at 32) — the
defect breaks the translation symmetry behind (L1); P′ there remains the census. **Do not repeat:** rigidity/depth runs on complete sections
(proved); layer-2-only closure for partial bases; census of P′ at N = 32 (complete). The prize is not proved.

## 2026-10-25 — The lifting lemma: every line over `F_p` is a characteristic-0 line or an elimination accident; §4's "every line" retracted and restated (conditional note §9.45; harness requested, spectral note item 19)

**Result `[P]`/`[X]`/`[D]`:** a line is a point of its incidence scheme `𝒳_𝒯(ℓ)` over `Z[ζ_N]_𝔭` (linear Plücker forms `Λ²K_T` plus the Plücker quadrics); if the
point is on the flat closure it lifts to an algebraic line with every error set and challenge (`|Bad| ≤ Λ₀`, the complex-line maximum), otherwise `𝔭`
divides an elimination constant. Theorem 1: for fixed `(N, k, a)`, `Λ_mca(F_p) ≤ Λ₀` outside a finite set of primes (generic flatness). Corollary 2:
after pinning, accidents are Statement 5's excess zeros of fixed algebraic lines. §4's conclusion for every line `[X]` (tube reduction is model-line
only); restated with (A_C) all complex lines, (S₀) characteristic-0 strong clause, (T_p) transversality at `p`; `(H)` not needed. **Do not repeat:**
lifting a line coefficient-wise (height `≈ p`); line-free hypotheses as a stand-in for every line. The prize is not proved.

## 2026-10-25 — Conjecture P′: no pair-free subset of `μ_{2^n}` is a zero of any two-column window (exact: all 6544 pair-free sets at N = 16, 81 648 incidences, 0 zeros; N = 32 sizes ≤ 4 exact, ≤ 9 numeric, census to 16 running); = `(K1)_FI` at the infinite place; depths finite (max 15 at 16, 26 at 32); Lucas shadow decides depth 0; with P′ the pair polynomial is nonzero and A's sporadic clause reduces to P′ + a torsion count (conditional note §9.44, harness `o026ye`)

**Result `[T]`/`[P]`/`[C]`:** Lemma P is vacuous; P′ is the lemma; the closing structure of A: peel pairs, nonzero pair polynomial over a fold-injective
core, isolated torsion points = sporadics (all with pairs), Laurent/Aliev–Smyth count summed over ≤ 3^d cores vs Burnside 0.455. **Do not repeat:**
Lemma P tests (pair-free zeros do not exist in the computed range); finite Lucas-type checks for P′ (depths grow with the level). The prize is not proved.

## 2026-10-25 — Correction to Ethereum note §12: the mixed stratum (reflections × antipodes on Klein orbits) breaks the sum form (G0″) and the uniform product form (G0′) near capacity (§12.10)

**Result `[X]`/`[D]`:** if the ungated mixed-stratum law (06dd051c, `o026gb`) holds, at rate ½, `h = 3` it exceeds `n + Γ_per` from `n = 128` and `n·Γ_per` at
`n = 256` (`2^{143.08}/s` vs `2^{132.15}`). Reflections `x ↦ ζ^c x^{−1}` are a sixth symmetry missing from §12's five axes. At `N* ≤ 16` (all STARK
configurations) every known family sits under `Γ_per`; (G0′) should be restated for that region with a dihedral shape term. 12.4 = round note §176.
**Do not repeat:** a shape envelope over rotation-periodic sets only. The prize is not proved.

## 2026-10-25 — The per-line count across orbits, harmonics, rungs, octaves and folds: positions plus shapes (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §12; harness requested, spectral note item 18)

**Result `[P]`/`[T]`/`[C]`:** record form (harmonic `x^t` reads `e_j(T)`, `j ∈ [t−m+1, t−k]`, of the disagreement set); five laws proved: orbits (graded
lines, `Bad ∖ {0}` a union of `μ_{r/gcd(r,a−b)}`-cosets), rungs (window `≈ gN`; two-harmonic witnesses need `M | a−b`, so orbit `≤ N`), octaves
(`Bad_N(ℓ) ⊆ Bad_n(π^*ℓ)`), folds (`fold_α R_c = R_{c²} fold_{cα}`, Graeffe on witnesses). §10's 448 is the `M = 1` two-term line, a pure shape count (exact,
`Z[ζ_16]`) — `[X]` "product nearly attained". Sum form (G0″) `n_i + Γ_per` `[C]`: BabyBear quintic 133.5 bits without grinding; at the prize menu it
reproduces the answer point `a* = 8193`, the product form is one bracket lower. §10 "none in sight" `[X]`: DKT26, Jeronimo, Jo prove per-line bounds
past Johnson (large/prime characteristic, `n`-exponents 2, `C(γ)`, 6). **Do not repeat:** reading product numerology (`(n/2)·C(8,5)`) as positions
times shapes without the record form. The prize is not proved.

## 2026-10-25 — A and B in one framework: the valuation vector of the window element (A: `α ≠ 0`, B: `v_{𝔭_k}(α) = 0`, same statement for the ideals `(0)` and `𝔞_W`); pair peeling `E_T = E_{T′}E_Y(−z²)`, `D(T) = Σ(−1)^{i+i′}e_i(Y)e_{i′}(Y)·[shifted quadrics](T′)`; a pair is the carry `2 = π^d u`; A closes modulo Lemma P (pair-free rigidity) + a torsion count on the pair polynomial; at `r` the carries are units, so the descent conserves B (conditional note §9.43, harness `o026yd`)

**Result `[P]`/`[C]`/`[D]`:** peeling identity checked (300 configurations; §82.3 class peels to its core); pairs = carries; at the 81 split primes
2, π, u are units with `π^d u = 2` in `F_r`. Programme for A: Lemma P [C, data t ≤ 8] + Laurent/Aliev–Smyth count on the pair polynomial, descending `Y`
to the horizon; the structured clause, counts and recursion already [P]. B: same object, same descent, no carry at r. **Do not repeat:** carry
arguments at the split prime; pair-peeling as a lever for B. The prize is not proved.

## 2026-10-25 — The carry automaton plotted (tex/figures/carry_automaton.png) and classified: not an elementary rule (unbounded upward carries, as Wolfram's 3^n), but chip-firing with threshold 2 and kernel `u·z^d`, abelian (toppling preserves the element, unique normal form); `d = 1` is the radius-1 binary counter on {0,1,2}; for `d > 1` the kernel is infinite; Z_2 panel has periodic bottom and archimedean front (slope log₂3), the C_8 panel a 48-digit structured band and no front (conditional note §9.42, harness `o026yc`)

**Result `[P]`/`[T]`:** abelian stabilisation checked (200 sums × 5 orders); period doublings at positions 1,3,4,5,6,7 (Z_2) vs 8,24,32,40,48,56 (C_8);
`3^t` infinite in C_8, finite in Z_2; densities 0.345 / 0.451. **Do not repeat:** searching for a finite-radius two-state form of the carry
automaton (the kernel `u` is infinite for `d > 1`). The prize is not proved.

## 2026-10-24 — The algebra that contains the carries: `C_d = Z_2[ζ_N]`, the 2-adic (Witt) lift of Rule 60's ring, with the single structure constant `2 = π^d u`, `u = Π_{k odd}[k]_ζ` (carry pattern = the odd `q`-integer product, jumps `d` positions); its automaton is `×3 = 1 + π^d u`, Wolfram's digits-of-`3^n` for `d = 1`; Rule 30 is a full adder with the carry folded back (conditional note §9.41, harness `o026yb`)

**Result `[P]`/`[T]`/`[D]`:** unique Teichmüller `π`-digits (300 checks mod `π^{48}`); `π^8 u = 2` exact at N = 16 with `u`'s digits printed; schoolbook
addition with `u`-pattern carries at distance `d` reproduces exact sums (300 pairs); `3^t` digit strings in `C_8`: all digits periodic in `t` with 2-power
periods growing with position (structured low digits), density 0.25; `3^t mod 2^k` period `2^{k−2}`. Reading: tilt/untilt (Fontaine); the prime `r` is
a third place; propagation (solvable) vs fold-back (Rule 30, the residue). **Do not repeat:** carry-algebra constructions aimed at r (it contains
2-adic carries, not the wrap). The prize is not proved.

## 2026-10-24 — The algebra of `1 + z`: local ring `F_2[z]/(1+z)^d = Z[ζ]/(2)` (depth < d, Jennings = fold), involution `S² = I` (support ↔ moments), Weierstrass `μ = 0`, `λ = depth` (Iwasawa reading), Euler products (binary, balanced ternary) with Stern's recursion for signed binary at Fermat primes, the chain 60 → 90 → 150 → 30, and `F = Σ_k e_k(2cos)` with `Σ_ξ e_k = p^h 𝒩_k` (weight grading of B) (conditional note §9.40, harness `o026ya`)

**Result `[P]`/`[D]`:** all identities checked at `N = 16`: `S² = I`, depth = first odd moment = `v_2(norm)`, depth `< d` (Loewy length), `T_t(1+T)` has
`μ = 0`, `λ = depth`; `Π(1 + z^{2^i}) = Σ z^n`, `Π(z^{−3^i} + 1 + z^{3^i}) = Σ_{|n|≤…} z^n`, signed-binary multiplicities = Stern recursion with `a(0) = 1`;
Rule 150 = Rule 90 ⊕ identity, Rule 30 = Rule 150 ⊕ carry; `Σ_ξ e_k(x(ξ)) = p^h 𝒩_k`, zero for `k ≤ h` (Vandermonde), the weight-graded lemma (17: profile
`0,0,32,80,96,96,64,16`; 97, W = {1,3}: all zero). **Do not repeat:** Iwasawa-invariant framings beyond `λ = depth`; Stern-sequence computations off the
Fermat case. The prize is not proved.

## 2026-10-24 — Rule 60 is the ramified place as an automaton: step = multiplication by `1 + z` (the uniformiser `1 − ζ` mod 2), spacetime = Pascal mod 2 = the Möbius matrix `[j ⊆ e]`, column depth `x + 1`, period `2^{⌈log₂(x+1)⌉}`, no transient; depth of a ternary vector = first odd Rule-60 moment = `v_2(norm)`; left-permutive like Rule 30 (metric entry identical, seed fully periodic) (conditional note §9.39, harness `o026xz`)

**Result `[P]`/`[T]`:** Rule 60 = Pascal mod 2; columns periodic from `t = 0`, depth `x+1`, density `2^{−popcount x}`; symbols: 60 = `1+z` (binary alphabet),
90 = `(1+z)²` shifted (Frobenius = fold), 150 = `Φ_3` shifted (ternary alphabet); `depth(t) = min{j : Σ_e s_e [j ⊆ e] odd} = v_2(N(α))` on all 6560 vectors at
N = 16; Rule 30's integrator step is a Rule 60 step and its reset is the carry (depth linear vs ≤ 16). One layer (structure) vs two (Rule 30) vs three (the
problem); Rule 60 = the Fermat prime of the dictionary. **Do not repeat:** additive-rule variants as levers. The prize is not proved.

## 2026-10-24 — (G0′) envelope widened to `N ≤ 2/g` (periodic two-term lines); BabyBear quintic needs one bit of commit grinding or a sextic extension (Ethereum note §11, harness `o026xw`)

**Result `[X]`+`[D]`:** the round note's two-term lines on `μ_M`-periodic sets reach `h ≤ 2M`, i.e. `N ≤ 2/g` (§115(c): 113 at `n = 32`, 277,537 at `n = 64`); the
`n = 16` "binomial = monomial" result is the known small-conductor coincidence. Corrected (G0′): per line per round `≤ n_i·max_{N ≤ 2/g} C(N, (1−δ)N)`. BabyBear
quintic at the protected radius: 127.4–127.7 bits (short < 1 bit) → one bit of commit-phase grinding (`commit_pow_bits`) or sextic (158.3). Goldilocks cubic
157.5. Rust, linter (`--commit-pow-bits`), Plonky3 patch, harness updated. Open: (G0′) itself; lane items 15–17. The prize is not proved.

## 2026-10-24 — The sporadics of Rule 30 are the transients of the diagonals: inherited (`pre(k) ≤ max(pre(k−1), pre(k−2)) + max(P) + 1`), absent at the horizon (`pre(0) = 0`), made of antipodal copies (reset cells `= ¬d_{k−2}`); every centre cell is a transient cell, so in Rule 30 the sporadic layer and the random layer coincide (conditional note §9.38, harness `o026xy`)

**Result `[P]`/`[T]`/`[D]`:** transients = sporadics: inheritance bound checked for all `k < 512` (mean increment 0.76 over the drivers' max, `pre(k) ≈ 1.26k`);
first transients `0,1,2,2,2,2,2,0`; 49 683 reset cells are sign-flipped copies of the diagonal two below (30% of transient cells). `pre(t) > t` for
`64 ≤ t < 512`: the centre column consists of transient cells; the transient strip is 21% of the left half. Rule 30 has two layers (structure,
transients) where the problem has three (structure, sporadics, prime). **Do not repeat:** looking for Rule 30 analogues of accidents modulo a prime
(there is no third layer). The prize is not proved.

## 2026-10-24 — Plan Phase 3 gate: (G0′) is the Grand MCA Challenge in the heights regime; not proved; regimes stay conditional (Ethereum note §10, harness `o026xx`)

**Result:** per-line bad challenges = line members within `δ` of the code; three of them give `Σ λ_i z_{A_i}Q_i ∈ F[x]_{<k}` with the line eliminated; (G0′) is
the prize's per-line MCA statement, not a lemma. `[T]` at `n = 16`: binomial lines never beat monomial lines for `h ≥ 3` (orbit counts); at `h = 2` the line
`(x^8, x^9 + x^15)` has `448 = (n/2)·C(8,5)` bad challenges, inside `n·Γ_rung = 896` (product form nearly attained). Lane item 17: `n = 32` census. **State of the
plan:** Phase 1 (labels corrected), 2 (Lean shrinking lemma), 4 (conditional regimes in crystalline, linter, Plonky3 patch; (G0′) corrected to one factor
`n`) done; Phase 3 gate not passed; Phase 5 not triggered. The prize is not proved.

## 2026-10-24 — (G0′) corrected to one full factor of `n` per round (Ethereum note §9, harness `o026xw`); code, linter and patch updated

**Result `[X]`:** the orbit-factor form `n/s_min·Γ` of (G0′) contradicted ABF26 Lemma 4.16 (`⌊δn⌋` bad challenges on some line for every `δ < δ_min`).
Corrected (G0′): per line per round `≤ n_i·Γ_rung(ρ, g)`, rungs `1/ρ ≤ N ≤ 1/g` (exact `ρN`; the rounding bug removed). BabyBear quintic still fits at the
protected radius (131.5 / 130.9 / 133.5 bits at rates ½ / ¼ / ⅛); Goldilocks cubic 165.2; KoalaBear EF4 refused. Radii and queries unchanged. The prize is
not proved.

## 2026-10-24 — Conditional FRI regimes implemented: crystalline, linter, Plonky3-shaped patch (Ethereum note §8, harness `o026xw`); Lean shrinking lemma (`bc810540`)

**Result:** `rust/crystalline/src/security.rs`: `UniqueDecoding`, `JohnsonBound` (proved) + `HeightsConditional` (G0′), `HeightsProtected` (G0′ + lattice),
`assumptions()`, lattice estimator, (G0′) commit formula summed over rounds, `recommend()` proved-only / `recommend_allowing`; 7 tests. Linter: `CONDITIONAL
(heights|protected)`, `--assume g0prime|lattice`, `--lattice-exponent`, exit 3. `integrations/plonky3/heights_security.patch` (+README): FRI-only module
`security/src/heights.rs` for `p3-security` at `9734387`, `git apply --check` OK, 5 standalone tests, not upstreamed. Numbers: BabyBear quintic rate ¼ `δ_P = 0.6044`,
96 queries, commit 130.9; Goldilocks cubic 205/158; KoalaBear EF4 refused. Lean: `TerminalLean.Chain.Shrink` (one witness size suffices), axioms clean.
**Next (plan):** Phase 3, the rich-line research on (G0′), gated. The prize is not proved.

## 2026-10-24 — Conjecture A (structured part) through the fold: the closed-class descent is Littlewood's 2-quotient; `E_T(z)E_T(−z) = E_{T²}(−z²)` makes the fold's `e_m` explicit quadrics in `e(T)`; every isolated two-column zero at `N = 16` (all `t ≤ 8`) and `N = 32` (`t ≤ 7` sample) contains an antipodal pair: no pair-free sporadics (conditional note §9.37, harness `o026xv`)

**Result `[P]`/`[T]`/`[C]`:** A = (A1) coset classification [(M2′) open], (A2) counts [P], (A3) descent-form sporadic clause [C], (A4) closed-class
recursion [P]. Session frameworks prove (A4) in general (2-quotient: `e_k(x,−x) = (−1)^{k/2}e_{k/2}(x²)`, quadric window ⟹ product of two linear windows
one level down) and (A2); fold identity gives `e_m(T²) = (−1)^m Σ_{a+b=2m}(−1)^a e_a e_b`. Data: isolated zeros (no torsion direction in `{0,±1}^t`,
exact in `Z[ζ_N]`): 584 incidences/30 orbits at 16 (the §82.3 class among them), 172/90 sets at 32 — all contain an antipodal pair; closed residue
class reached within `log₂N − 1` steps for all. Sharpened **Conjecture A_spor (pair-free form):** no pair-free set is an isolated torsion point of a
two-column variety. Not provable by the per-prime frameworks; the torus/Galois engines are the tools. **Do not repeat:** support-level fold tests
of sporadics (the content is in the parity classes); counting sporadics without the pair criterion. The prize is not proved.

## 2026-10-24 — CORRECTION: the heights radius is conditional for general lines; STARK tooling relabelled (Ethereum note §7, safety note §10, conditional note §9.36)

**Result `[X]`:** the corpus tube reduction `M.mca_bounded_by_gapped_set_count` (status PROVED) is derived for the model line `f₁ = x^j` only
(`STEP_char0` §1 fence: a cofactor appears for general lines). So every "proved radius / proved beyond Johnson / proximity gap as a theorem" claim of
2026-10-24 (Ethereum note §1–§5, safety note §0/§9, conditional note §9.13/§9.23, the designers' page) is **conditional on (G0′)**: every line's bad
challenges are controlled by the set counts — a rich-line problem for the subspaces `top(z_A·F[x]_{<n−m})`, open. Proved and standing: the set counts
(B) at `δ ≤ δ_H`; `Bad(L) = image(S ↦ γ_S)` (Lean); one witness size suffices; orbit lines; model-line control. **Code:** `HeightsProved` →
`HeightsConditional`; `recommend()` proved-only, `recommend_allowing` for conditional; linter heights band → `CONDITIONAL`, exit 3, `--assume g0prime`.
**Next (approved plan, `~/.claude/plans/immutable-humming-storm.md`):** Lean shrinking lemma (terminal-lean); rich-line research with a gate; conditional
regimes (heights, protected) + Plonky3-shaped patch. The prize is not proved.

## 2026-10-24 — The exact per-line count of bad challenges; orbit lines carry one genuine factor `n` (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §6, harness `o026xu`)

**Result `[P]`:** a bad challenge determines its witness and every bad challenge has a witness of the single size `m` (shrinking lemma), so the per-line
count is the number of distinct challenges over size-`m` witnesses — no sum over agreement sizes; base-field words have base-field bad challenges. Monomial
pencils `(x^m, x^{m−s})`: witnesses ⟺ `Π(1 − az) ≡ 1 + γz^s mod z^{h+1}`. **Orbit lines:** for `s + 1 ≤ k ≤ n/2`, `δ ≥ ½ − s/n`, the line `(x^{n/2+s}, x^{n/2})`
has `n/s` bad challenges `−c^s` at every prime — a genuine factor `n` at rates `≤ ¼` beyond `δ = ½`. `[T]` at `n = 16`: for every monomial pencil and
every `h ≥ 3` the maximum is exactly the orbit count (+1 at rate ⅛); rungs exceed it only at `h = 2`; orbit and rung do not multiply. `[C]` (G0′): per line
`≤ n/s_min(δ)·Γ(ρ, g)` + accidents. Quintic 31-bit budgets then hold at the protected radius (8 bits at rate ½, 21–24 at rate ¼ of 27). `[X]` §5's
"quintic needs τ = 0". The prize is not proved.

## 2026-10-24 — The right goal for small-field STARKs (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §5, harness `o026xs`)

**Result:** two field sizes, two roles: `b_dom` prices accidents, `b_line − λ` (27 bits for 31-bit quintic) prices bad challenges per line. (G0) the
tube reduction's unpinned factor `n^τ` is the first-order obstacle on small fields (`τ = 1` costs 20 of 27 bits); one bad challenge per agreement set is
exact `[P]`, so the goal is a constant-loss line-to-set translation (combinatorics). (G1) the crystal binds before the gas on every extension budget
(KoalaBear EF5: attack 0.463, conjectured 0.427, gas 0.468). (G2) "few accidents" moves δ by `< 10^{−6}` — `[X]` that suggestion; B at the frontier has
`κ ≈ 1.25–1.46`. Reachable now: proved-or-protected `δ ≤ 1 − ρ − 4.5/b_dom`, n-free, beats Johnson for `b_dom > 21.7` bits: 0.354 on 31-bit fields
(203 vs 298 queries), 0.430 on Goldilocks; quintic needs `τ = 0`, sextic works for `τ ≤ 2`. The prize is not proved.

## 2026-10-24 — Ergodic readings: ergodic decomposition = shells (Burnside); `A` has order `N` and `S` is `A²`-invariant so `|S ∩ A^iS|` alternates `|S|, 𝒩`: the lemma is one odd step, not a limit; hard phase = entropy-deficient (`1/κ = 0.398`), the finite twin of the zero-entropy case of measure rigidity (conditional note §9.35, harness `o026xt`)

**Result `[P]`/`[D]`:** time/space averages = count law, prime average, orbit identities; the value at the point `r` is the lemma. Burnside orbit count
`= Σ_v f_v 2^v/N` (N = 16, all `j`). Torus criterion: all eigenvalues of `A` are roots of unity (period `N`); `S` invariant under `A²`; correlations
`81, 1, 81, 1, …`; mixing/recurrence vacuous. Entropy: `H(ν_N) ≤ d log 3`, ambient `κ d log 3`; easy phase full entropy (`p = 17`), hard phase deficient
(`0.978/0.970` at 97/113 with `κ = 1.04/1.08`; `1/κ = 0.398` at the prize) — the open regime of Furstenberg/Margulis rigidity (positive entropy needed,
Lindenstrauss); two multipliers present but skew (index vs argument); BLMV effective results at log savings. **Do not repeat:** mixing or
recurrence arguments at fixed `p`; rigidity routes without an effective, entropy-free input. The prize is not proved.

## 2026-10-24 — Quantum inspiration: the Bernoulli-convolution state has amplitude `𝒩/3^{d/2}` at 0, norm `pairs/3^d`, QFT amplitudes `F(ξ)/(p^{h/2}3^{d/2})`, sampling probabilities `F²` (Fejér); the lemma is an amplitude, Grover `2^{0.79d}`; structured = abelian HSP, free = dihedral/lattice; Biasse–Song computes the class-group shadow, CDW reaches `2^{Õ(√d)}` against gap 3.82 (conditional note §9.34, harness `o026xq`)

**Result `[P]`/`[D]`:** exact state identities at the horizon; Fourier sampling sees only `F²` (second moment, proved), the signed sum is an amplitude of
size `3^{−d/2}` (quantum counting `Θ(ε^{−1}√(M/k))`: `2^{406}` at `d = 512`). Free accidents have trivial stabiliser (not hidden-subgroup-periodic). Quantum
number theory (Hallgren, EHKS, Biasse–Song) computes `Cl(Q(ζ_{2^s}))`, the class of `𝔭` and principality of `𝔞_W` at every level in quantum polynomial
time: settles the knife edge everywhere, constrains nothing above; ideal-SVP (CDPR, CDW: Stickelberger + log-unit lattice of `Z[ζ_{2^n}]`) reaches factor
`2^{Õ(√d)}` against the needed ~1; search gains only `0.292 → 0.265`; no quantum certificate for constant gap. Gauss-sum estimation / BQP-complete
partition-function approximations are at polynomial precision, the lemma needs `3^{−d/2}`; quantum REM has a first-order transition.
**Do not repeat:** quantum estimation of the direction sum; Fourier sampling for the first moment. The prize is not proved.

## 2026-10-24 — The lemma as NP: TERNARY-KERNEL is NP-complete (reduction from Equal Subset Sum, `h = 1`, `p > 2Σw`); the instance is a constant-gap SVP (gap 3.82) below the coNP certificate threshold `√d` (Aharonov–Regev); any proof must use the progression (conditional note §9.33, harness `o026xp`)

**Result `[P]`/`[D]`:** Theorem 1: ternary kernel of an `h × d` matrix mod `p` is in NP and NP-complete for `h = 1` (certificate `t`; Equal Subset Sum with
`p > 2Σw` makes the modular relation integral; 300 instances brute-force checked). Theorem 2: the accident problem is GapSVP in `𝔞_W` with gap
`GH/√d = p^{1/64}/√(2πe) = 3.82` at every level; coNP certificates exist only from gap `c√d` (22.6 at 1024, `2^{15.5}` at `2^{32}`), constant gap is NP-hard
(Khot), so a structure-blind proof of nonexistence would collapse NP into coNP (randomised): the progression-free no-go in complexity form. Prop 3:
pseudo-polynomial `d p^h = d 2^{3.98d}` beats nothing; succinct family (`< 300` bits per instance), not sparse, hardness open; search is cheap at low levels
(§9.23). **Do not repeat:** complexity-theoretic proofs of B for the general matrix problem; "based on NP-completeness" readings of SR. The prize is not proved.

## 2026-10-24 — Ethereum's STARKs at the proved radius: `HeightsProved` regime in `crystalline`, opt-in heights band in the linter (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md`, harness `o026xo`)

**Result:** `δ_H = 1 − ρ − log₂(n/2)/(2b)` with `b` the bits of the prime holding the domain; it beats Plonky3's Johnson setting only when
`b > log₂(n/2)/(2(√ρ − ρ))` (45.9 bits at `2^{20}`, ρ = ½). BabyBear quintic (the repo's Ethereum spec) and KoalaBear EF4: **no gain** at `n ≥ 2^{20}`
(the code keeps Johnson). Goldilocks cubic: 205 vs 298 queries at `2^{20}`, ρ = ½ (17–31 % fewer over `2^{20}`–`2^{24}`, rates ½–⅛), commit ≥ 133.8 bits.
254-bit fields: 143–147 vs 298. Code: `rust/crystalline/src/security.rs` (5 tests), `linter/stark_lint.py --accept-heights` (selftest extended). Caveats:
not Lean-checked; tube factor τ unpinned (default 2); extension-field tube reduction `[D]`. The prize is not proved.

## 2026-10-24 — The lemma in ternary: window sums = the balanced-ternary integer re-read in base `a^k`; `3 ∈ μ_N` ⟹ count `2⌊(3^d−1)/(2p)⌋ + 1`; Gelfond identity; `κ = (h/d) log₃ p = 2.513` trits per trit; signs = first ternary digits of `u_e/p`; even number of 1-digits per period (conditional note §9.32, harness `o026xn`)

**Result `[P]`/`[C]`:** `t ↔ n = Σ t_e 3^e`; `T_t(a^k) = Σ dig_e(n) a^{ke}` (transliteration); with `a^k = 3` the count is `#{p | n} = 2⌊(3^d−1)/(2p)⌋ + 1`
(385 at 17, 33 at 193, same for every conjugate window: spread-to-base-`3^j` divisibility). Gelfond: `Σ_n e(ξ s_w(n)/p) = Π(1 + 2cos(2πξw_e/p))` exact;
`κ = (h/d) log_3 p = 2.513`. Ternary expansion of `u/p` (period `ord_p(3)`): `D_1 < 0` iff first digit 1; `×3` = shift; theorem: the number of
1-digits in a period of `u/p` is even for all `p ≠ 3`, `u ≠ 0` (and over the `d` fractions `u_e(ξ)/p`, for all `ξ`). Fold = base 9: `n = n_0 + 3n_1`.
**Do not repeat:** transliteration counts at non-Fermat primes as a lever (it is B). The prize is not proved.

## 2026-10-24 — The proof in Dirac-measure and Kronecker-delta language: sifting, fold = convolution of point masses, combs = structured family, knife edge = a lattice point mass, dissociation; the lemma reduces exactly to the twist `S_d ∩ (−A S_d) = {0}` (conditional note §9.31, harness `o026xm`)

**Result `[P]`/`[C]`:** `ν_N = V_*μ = ∗_e(δ_0 + δ_{v_e} + δ_{−v_e})/3`, lemma = `ν_N({0}) = 3^{−d}` (one atom of a singular measure, `3^d ≪ p^h`).
Prop 1 sifting = direction sum; Prop 2 `ν_N = ν_d ∗ A_*ν_d` exactly, so Lemma(N) ⟺ Lemma(d) ∧ Twist(d), `S_d ∩ (−AS_d) = {0}` (twist count = 𝒩 at 17, 97,
113); Prop 3 Kronecker comb transform `Σ_{μ_m} x^k = m Δ_{N/m}[k]` = structured family and shell law; Prop 4 knife edge: `p^h > d^{d/2}` ⟹ the point
masses of `𝔞_W` in the Parseval sphere are `δ_0` alone (horizon: `p > 2401` ⟹ 𝒩 = 1, checked 2417, 2593, 2657); Prop 5 lemma ⟺ the columns are a
dissociated set, `d ≤ h log₂ p`, prize ratio at `h log₂ p/d = 3.98`; smallest accident (weight `h+1`) ⟺ balanced Lagrange weights (generalized
Kronecker delta = minors). The induction conserves the problem: Twist(d) is the level-`N` direction sum by Plancherel. **Do not repeat:** the
fold induction without an independent decorrelation input for `A` on `1_{S_d}`. The prize is not proved.

## 2026-10-24 — The lemma through the Dirac delta: sifting of the ternary cube by the finite delta; the alphabet is the order-1 Dirichlet kernel (nascent delta, exact at `m = (p−1)/2` with count `p^{d−h}`); pairs are the Fejér kernel; structured = combs; window = derivatives of δ (conditional note §9.30, harness `o026xl`)

**Result `[P]`/`[C]`:** `𝒩 = Σ_t δ_0(Vt)` with `δ_0 = p^{−h}Σ_ξ e(⟨ξ,·⟩/p)`; alphabet `{−m..m}` ⇒ factor `D_m` (Dirichlet), `𝒩_m = p^{−h}Σ_ξ Π D_m(u_e)`
exact, `= p^{d−h}` at `m = (p−1)/2`; ratios to `(2m+1)^d/p^h` at 97: `1.43, 0.80, 0.97, 0.999, 1.000` for `m = 1, 2, 3, 5, 10` (ternary is the roughest
member). Pair count = Fejér Riesz product (`D_1² = 3 + 4cos + 2cos2`, positive): Dirichlet does not converge weakly, Fejér does = first moment open,
second moment proved. Sign law = negative lobe `(1/3, 2/3)`. Structured family = frequency combs (antipodal ⇒ odd power sums 0); shell law = Poisson on
`Z/N`; finite delta is scale-invariant (no Jacobian for `×3`, `A`). Window conditions = `⟨Q_t, δ^{(j)}⟩ = 0`, `j < h` = vanishing multipole moments of
the ternary charge comb on the roots of unity; Cauchy transform `Q_t/(1 − z^d)`, Sokhotski–Plemelj in char 0. **Do not repeat:** smoother alphabets
as a route (`m ≥ 5` is already random; the problem is `m = 1`). The prize is not proved.

## 2026-10-24 — SESSION CLOSED (fold/unfold tower, structured half of Conjecture A). Read `notes/FOLD_UNFOLD_TOWER_20261021.md` §3.2.68 (backtrack) and §3.2.72 (intuitions and route) first; the exact closed form is §3.2.65

**Addendum (same day, after the close):** §3.2.73 adds the one-unit calculus and the energy identity: every wall section has `p_1(G) = (1−i)γ_F`, `γ_F = γ_0 − (1+i)p_1(F)` a unit generating the whole record sequence; the Pell relations hold on the whole multiplicity lattice and the only Boolean input is reciprocity; at the middle index `|e_r|² = 2Σ_(a<r)(−1)^a|e_a|²`, so `(K1)` there is `W(G) ≠ 0` for a totally non-negative element of the real subfield built from lower-rung records. Proposed closing technique: energy descent on the rungs. Tasks QT, EG, EG2, EG3 reported (§3.2.74–3.2.77): exact tops `64, 160, 406, 880` at `N = 64..512` (affine top hulls, no cubic digit, last block from `3M` in steps of `4`; fixed-point law retracted at `512`); every identity of §3.2.73 exact; `depth = M/2 + v_(π⁺)(W)`; one-unit laws `σ_m γ_F ≡ γ_F^m` to the ramification order; recursive energy law `v(W_0) = v(W_1) = 2v(e_(M/4−1))` for depth `≥ 2M − 4`; the multiplicity lattice never beats the cube top and has no zeros to `N = 512`, with the derived rule `min(depth, 5M/2 − 4 + v(T_1), 3M − 8 + v(T_2))` (doubled-defect columns, sign-free): the Boolean constraint is not the obstruction. **Update 2026-10-25:** the general mechanism is Λ-adic (§3.2.89: Iwasawa algebra, depth `= μM + a·M/2 − c`, fold = Frobenius, flip set = Haar coefficients × pseudo-measures, Artin–Schreier readout); the session ledger is §3.2.94; the first block is a theorem (§3.2.83, 87), the carry's skeleton is proved at `3M/2 − 8` (§3.2.85) and the canonical law is reduced to two limit cancellations (§3.2.88); task ΛA (parametric test) is with the experiment session. **Backtrack 2026-10-25 (§3.2.96):** `(K1)` at the wall-middle index follows from the **run lemma** (on every piece of the flag, fewer than `4·2^j` free digits between non-free ones, `j` the lowest rung with free bits) by an elementary budget `depth ≤ Σ_j b_j·4·2^j + O(M) = 2M(K−2) + O(M)`; block one is proved (rank equality = a Sierpiński/Artin–Schreier recursion, to write); orders `≥ 2` are explicit fixed elements (§3.2.95) with the non-degeneracy open; the carry is the order-3 residual of a balanced column sum. **User direction 2026-10-25:** no block-by-block or class-by-class work; the general case only. §3.2.98 states it: `(K1)` for all `N, G, r` is "no fold-injective set has a fibre-uniform `r`-product distribution"; the general mechanism is (G1) every record is a polynomial in the odd conjugates of `p_1(G)`, whose valuation is that of the defect sum, (G2) the Frobenius law `σ_m(g_1) = χ(m)g_1 + ϱ_m − 2D_m(F)` with sign-free ruler elements and the flip set's Frobenius defects, (G3) Newton with the law inserted; the closing statement is the injectivity of `F ↦ (D_m(F))_m` modulo the skeleton — a non-degeneracy between the Boolean lattice and the `Γ`-action. **ΓA (§3.2.100):** the parity conductor is a sharp lower bound on the first-block depth (`floor + 2^(t−1)`), not its value; the exact depth is the flag position `4k`, the `k`-th condition at class level `⌈log₂k⌉ + 2`; tops are NOT fine-conductor sets — what is forced is the evenness of every rung but the last and cross-rung equalities; the first-action law is exact for `φ_x` (`2^j − 2`) and `Ψ̄` (`2^j − 4`); the second Witt coordinate must be taken ϖ-adically. **ΓB (§3.2.102):** the ϖ-adic higher coefficients are NOT fixed elements (retracted); every top saturates every rung's first-block flag; the saturated budget `S(N) = 162, 386, 898` is within `5%` of the tops. **The simple prediction (§3.2.101, PR in §3.2.103):** removing one point, `e_r(G) = e_r(H) + g·e_(r−1)(H)` with `e_r(H) = Π(H)·conj e_(r−1)(H)`, so a zero at the centre forces the phase `e/conj e` of the punctured set's lower-middle record to be a root of unity, i.e. (Kronecker) a conjugation-symmetric ideal; **measured: this happens exactly on the rotated mirror images (the two quarter families), exhaustively at `N = 32`, all samples and all symmetric sets at `64`, and their zero target is always the antipode of an occupied point.** Equivalent forms: the ratio of middle records of two one-flip neighbours is never `−(1−ζ^k)/(1+ζ^k)`; `e_(r−1)(H)^(2N)` is never totally positive; the conjugation-asymmetry of the product distribution is never antipodally symmetric (Lam–Leung) — unless symmetric. Fails at low non-central indices (sporadics), so the statement to prove is the central one. **Next:** task PR2 (`N = 128`, other open pairs, the sporadics' structure); then prove phase rigidity at the central index — a 'no involution but the symmetric one' statement like the full-base theorem.

**State `[P]`/`[T]`/`[D]`:** the structured half reduces exactly to `K − Σ_{a∈F} ρ_F(a) V_a ≠ 0` at two defects (carry against cotangent-weighted
columns, all words in the Cayley units `i cot(πl/N)`), with the same architecture at more defects. Proved this session: Frobenius descent and the
one-defect theorem at every prime; the two-defect dichotomy and the exact valuation whenever `u^{r+1} ≠ v^{r+1}`; all two-defect records with
`v_2(r+1) ≤ 2`; the defect-completion calculus (columns `ζ^x [n]_{ζ^{4x}} (1+ζ^x)(i+ζ^x)` mod `π^{M/2}`, quadratic class law, odd-multiplicity law of the
weights); the floor theorem; the plateau theorem (symmetric flip sets have exactly the canonical depth) modulo the canonical law; the norm breakdown
(`Res(T^M+1, Q_r)`, tower factorisation, Pell telescoping, pure `2`-power norm of the canonical section). Measured exactly (experiment agent
`proxigap-d0`, scratch under the experiment agent's scratchpad directory): canonical ladder `M + 2^{v_2(j+1)+1} − 6`
(middle `5M/2 − 6`, to `N = 1024`), the pair-sum ladders and ranks, the tops `64, 160, ≥ 406` at `N = 64, 128, 256` (the last a lower bound, not a
pair-sum object), the mirror as unique pair-sum maximum at `(M/2)(log₂M − 1)` and not the global one. Missing: the escape lemma in the quadratic
regime (D3), i.e. a bound on the maximal `2`-adic valuation of the explicit Boolean quadratic over the cube; the Hankel-rank route is closed
(coefficient matrix unimodular). **Pending:** QT Q1–Q2 (exact tops by digit-wise solver, growth law). **Do not repeat:** mirror/symmetrisation as
extremal, Hankel bounds on coefficients, positivity/norm routes, bounded-layer arguments. B stays a conjecture. The prize is not proved.

## 2026-10-24 — The missing lemma in six languages: `𝒩 = 1` in the odd sector (no structured part), as antipode-free sets / ternary BCH codewords, as `z^h ∤ Q_t` for the geometric-series transform, as the Riesz product summing to `p^h`, as uniqueness of the base-`A` expansion of 0 and the wraps, as the Poisson aliasing sum, with `Σ_{ξ≠0} log|F| = d(p^{h−1}−1) log 3` exactly (conditional note §9.29, harness `o026xk`)

**Result `[P]`/`[C]`:** the free shell at `r` is the statement `#{t pair-free ternary : T(a^k) ≡ 0 ∀k ∈ W} = 1` (every nonzero pair-free ternary `T` has
`T(ζ_N) ≠ 0` over `C`, so no structured term). Equivalent exact forms, all checked at `N = 16`: combinatorial (antipode-free sets with vanishing odd power
sums; ternary kernel of the Vandermonde; ternary BCH codewords), power series (`Π(1 − b^e z) = 1 − z^d`, `Σ_e t_e a^e/(1 − b^e z) = Q_t/(1 − z^d)`,
`z^h ∤ Q_t`), trigonometric (`Σ_ξ Π(1 + 2cos) = p^h`; sine-ratio form; traces of units), digits (base-`A` uniqueness; wraps; `Σ_ξ F` a single base-`p`
digit), integral (Poisson aliasing `Σ_m ĝ(pm) = 1`; `Σ_{ξ≠0} log|F| = d(p^{h−1} − 1) log 3` exactly, so arithmetic mean 1 against positive log-mean: the
lemma is a sign statement). **Do not repeat:** further reformulations without a new mechanism. The prize is not proved.

## 2026-10-24 — Parametric formulas: designer's law `b ≥ log₂(N/2)/(4γ)`; line identity for every alphabet with the Mahler measure as growth rate; r-adic digits = octave coefficients of window-polynomial powers; shells over the divisor lattice for every conductor (conditional note §9.28, harness `o026xj`)

**Result `[P]`/`[T]`/`[D]`:** F1 `b ≥ log₂(N/2)/(4γ)` ⟺ `N ≤ 2^{4γb+1}` (480…992 bits at `γ = 1/128`; 256 at 255 bits). F2 `Π_c F_D(cξ) = D(1)^{(p−1)|Z|}
Res(D,Φ_p)^{d−|Z|}`; `Res = ±1` iff `D` Kronecker, else `|Res|^{1/(p−1)} → M(D)` (`{0,1,3}` at 97: `4.2·10^{15}`, log₂ 51.9 vs 52.9); symmetric `2m+1` digits:
multiplier `2m+1`, second digit `m(m+1)(2m+1)/6·u²`. F3 `P_j(ξ) ≡ d Σ_t [x^{tN}] W_ξ(x)^j` (half orbit, even `j`; full orbit with `N`, all `j`); `j_min` = additive
order of `W`: odd interval `2⌈N/(2(2h−1))⌉`, full interval `⌈N/h⌉`, coset `{1 mod 2^s}`: `2^s`. F4 for every `N`: `C(N,j) = Σ_{m|g} f_m`, `f_m` by Möbius over
divisors, `≡ 0 mod N/m`, necklace orbit count; general shell law for every divisor `m` (N = 12 checked): the theory transfers to smooth conductors.
F5 unproved window `log₂(2m+1) < β < ½log₂(m²d)`, width → `½log₂(d/4)`: no alphabet closes it. F6 3-adic domain: Eisenstein alphabet `{0}∪μ_6`, factor
not a unit (telescoping special to 2-adic); no prime < 24 in `μ_{2^32}` at `r`. **Do not repeat:** alphabet changes as a lever; smooth-conductor variants
for their own sake; Mahler-measure growth as evidence. The prize is not proved.

## 2026-10-24 — SESSION CLOSED (spectral-tower / safety thread). Read `notes/WRITERS_GUIDE_20261024.md` first when writing the papers

**Where things stand.** Proved: exact shell recursion (§9.7), heights + 2-adic bit for every window at `d < 2^{2β}` (§9.2), the `δ`-form `δ ≤ 1 − ρ − log₂(N/2)/(2b)`
(safety note §9), the knife-edge class criterion (§9.11), Theorem C (§9.17), the exact `h⁻` through 1024 (§9.12), Fermat exactness (§9.14). Measured: REM
statistics of the cyclotomic instance (§9.15, §9.17). Derived: per-level exploit costs, the single unprotected level 1024 at BLS, the `β` rules (§9.23, safety
note §7). Published page for designers: `https://claude.ai/artifact/NKrH2hMA6ySBMA7aYiLz6N` (Claude Docs; edit via the connector). **Pending:** lane items 15
(PARI class of the prime above `r` in `Q(ζ_64)`) and 16 (REM at `N = 64, 128`); the challenge instance. **Do not repeat:** the pitfalls list in the writer's
guide §4. Harness letters used through `xg` (peer: `x_`, `xa`, `xe`, `xf`); next free `xh`. The prize is not proved.

## 2026-10-24 — The Pascal triangle equivalent of the problem: shells = Lucas (random model + structured family), arcs = q-Pascal at ζ_N with q-Kummer, the orbit's trinomial triangle is an idempotent mod 2 iff `2 ∈ μ_N` (conditional note §9.27, harness `o026xi`)

**Result `[P]`/`[T]`/`[D]`:** `C(N, j) = Σ_v f_v(j)` with `f_v = C(N/2^v, j/2^v) − C(N/2^{v+1}, j/2^{v+1}) ≡ 0 mod N/2^v`, `v_2 C(N,j) = n − v_2(j)`; the fold is
the involution proof of Lucas and the shell law is this decomposition applied to the count (depth `v ≥ 1` bad iff the fold is bad for `[1, ⌊h/2⌋]`, exact;
free shell `≈ C(N,j)/p^h`): the problem's triangle is Pascal shell by shell with quotient-window weights, B = the free shell's weight at `r`. `q`-Pascal
at `ζ_N`: Gaussian binomials = elementary symmetric functions of arcs, `[n]_{ζ^m}` = window sums of arcs, `v_π[n,k]_ζ = Σ_{top} 2^{v_2} − Σ_{bottom} 2^{v_2}`
(105 checks). Trinomial triangle `Π_e(1 + X^{v_e} + X^{−v_e})` in `Z[F_p^h]`: constant term = count; Rule 150's centre column = frequency 0 over `Z`
(central trinomials, odd by `t ↦ −t`); mod 2 the Frobenius is dilation by 2, so the triangle is an idempotent (Lucas) iff `2 ∈ μ_N` (17, 257 yes; 97, 113 no).
Pascal lives exactly where the problem is proved; the free shell at `r` has none. **Do not repeat:** Lucas/Granville congruences for the free shell;
idempotent structure at non-Fermat primes. The prize is not proved.

## 2026-10-24 — The ×2 → ×3 transport exists and is exact: the r-adic digits of the direction unit are the octave resonances of the window, reach `j_min = 2⌈N/(2(2h−1))⌉ ≈ 66` at every level (conditional note §9.26, harness `o026xh`)

**Result `[P]`/`[T]`/`[D]`:** in `Q(ζ_p)` the prime `p` is totally ramified and `ε(u) = 3 + Σ_{m≥2} c_m(u)π^m`, `c_m` even polynomials; the `π^m` digits of
`F(ξ)/3^d − 1` are polynomials in the even power sums `P_j(ξ) ≡ d Σ_{k_1+…+k_j ≡ 0 (N)} ξ_{k_1}⋯ξ_{k_j}` (octave resonances of the window), so
`v_𝔓(F(ξ) − 3^d) = j_min` = first resonance: `N` for `W = {1}`, `6` for `W = {1,3}` at `N = 16` (polynomial `48 ξ_1ξ_3^5`), exact by division in `Z[ζ_p]` at 97, 113;
interval formula `2⌈N/(2(2h−1))⌉`, brute-force checked; `66` at the prize ratio for all levels. Reach: `Tr F` known mod `p^{⌊(m+p−2)/(p−1)⌋}`, the count needs
mod `p^{h+1}`: `66` digits of `h(r−1)`. Dilating the window (Galois `σ_j`) leaves `F` invariant: the harmonic `×3` is a symmetry, the direction `×3` the cocycle;
alphabet `{0,1}` has multiplier 2 = the domain's. **Do not repeat:** pushing the `𝔓`-adic expansion beyond `j_min` (the next digits are the next resonances,
never the count); rung variants of the transport. The prize is not proved.

## 2026-10-24 — The chain in the prize's variable δ* (STARK safety note §9, harness `o026xg`)

**Result:** with `β = (1 − ρ − δ)b`, at BLS12-381 and `ρ = ½`: Johnson `0.2929`; **proved at every level `δ ≤ 1 − ρ − log₂(N/2)/(2b) = 0.4392` for
`N = 2^{32}`** (0.4706 at `2^{16}`) — beyond Johnson, via the tube reduction + exact shell recursion + heights `[P]`; proved-or-`2^{128}`-protected
`δ ≤ 1 − ρ − 4.5/b = 0.4823` (classical), `1 − ρ − 5/b = 0.4804` (quantum); conjectured `δ* = 1 − ρ − c*/(2(b−λ)) = 0.4844`; attack `δ* ≤ 1 − ρ − H(ρ)/(b−λ) = 0.4921`.
The unprotected sliver is `(0.4823, 0.4844)`, width `0.002` = conductor 1024. Before quoting the proved row externally, re-read the tube reduction's
error term (corpus `M.mca_bounded_by_gapped_set_count`). The prize is not proved.

## 2026-10-24 — Nothing additive follows from the unit identity (blindness, proved); B is uniqueness of a digit expansion in base `diag(a^k)`; what an accident entails (conditional note §9.25, harness `o026xf`)

**Result `[P]`/`[T]`/`[D]`:** the line identity of §9.24 holds for every configuration of columns, and configurations with identical multiplicative data
have different counts (`(1, λ)`: 3 vs 1; `v_3 = v_1 + v_2` vs generic: 3 vs 1), so no additive consequence exists; any technique must use the
progression `v_e = A^e 𝟙`, `A = diag(a^k)` (progression-free no-go, twin of (L1)). Riesz factorisation `F_N(ξ) = F_d(ξ)F_d(Aξ)`, `F = Π_i ε(⟨A^iξ, 𝟙⟩)`:
the ternary points are digit expansions in base `A` with digits `{0, ±𝟙}`, `𝒩 = #{(t_0,t_1): V_d t_0 = −A V_d t_1}`; finite-torus Bernoulli convolution,
archimedean twin Breuillard–Varjú = heights up to constants. An accident: +1 to the mean of `F` (orbit quantum per orbit) with all `≤ h` subproduct
means exactly 1; Galois amplification = `h`-th factorial moment of the contact (B for all `h`-subsets); Pell descent = relative norm, Hasse conditions
only at 2; overflow relation at height 1 (no theory); class/cofactor slack. Occupancy at `p = 97`: first moment exact, pair statistics sub-Poisson
(1920 vs 4574). Contradiction must transport `×2` (exact) to `×3` (additive); the only bridge is the descent, which conserves the problem.
**Do not repeat:** additive consequences of the unit/norm structure; Mahler-measure or entropy routes at one prime; occupancy/pair censuses. The prize is not proved.

## 2026-10-24 — What the technique must do; the interval descent is the Pell pair; the direction function is a cyclotomic unit with unit norm on every line (conditional note §9.24, harness `o026xe`)

**Result `[P]`/`[T]`/`[D]`:** specification of the missing technique, each item forced: an identity not a bound (`r^{h/2} = 2^{1.99d} > 3^d`; at conductor 16
the absolute direction sum overshoots the count `≥ 12×` for `p ≥ 1000`), computes the overflow vector, quadratic in the spectrum (lacunary divisors of
`X^N − 1` over `F_r`), Galois-equivariant with an interval descent, exact on the structured family, horizon first. Findings: the interval descent is
`T = T_0(x²) + xT_1(x²)` with the twisted ratio `T_0 ≡ −a^k T_1` at the window = the Pell pair of the fold-calculus lane (ternary-preserving only for
antipodal windows; iterated it is the norm, i.e. heights), so no new descent exists; the overflow does not descend (two `r²√d` terms cancel to `√d`).
Exact identity: `1 + 2cos(2πu/p) = ζ^{−u}Φ_3(ζ^u)` is a cyclotomic unit, so `F(ξ) = 3^{|Z(ξ)|} ×` unit, `Π_{c∈F_p^×} F(cξ) = 3^{(p−1)|Z|}`,
`p^h𝒩 − 3^d = Σ_{projective ξ} Tr F(ξ)`, `⟨3⟩`-orbit products `3^{o|Z|}`, even number of negatives per line; with `3 ∈ μ_N` (h = 1) `F ≡ −1` and
`𝒩 = (3^d+1)/p − 1` exactly (17: 385, 193: 33), the alphabet's twin of the Fermat instance. **Do not repeat:** searching for a ternary-preserving
interval descent; absolute-value bounds on the direction sum; Mahler-measure heuristics (the line identity is their exact form). The prize is not proved.

## 2026-10-24 — Parametric safety: everything is a function of `β = g·b` (STARK safety note §7–§8, harness `o026xd`)

**Result `[P]`/`[D]`:** heights prove level `d` iff `d < 2^{2β}`; knife edge iff slack `d(½log₂d − β) ≤ ~13` bits (BLS: 4.6 bits at `d = 256`, a coincidence of
`2β ≈ 8`); hard odd phase iff `β > log₂ 3`; full proof iff `β ≥ ½log₂(N/2)`; proved-or-`λ`-protected iff `C(2^{⌊2β⌋+1}, β) ≥ 2^λ` (`β ≥ 4.5` for 128 bits).
`[X]` §9.23's 288/320-bit costs `2^{119}/2^{229}` assumed weight 251; with the floor `2^{2β}` they are `2^{133}/2^{273}`; BLS numbers unchanged. Frontier
designs have `β* → c*/2 = 1.98`: protection is bought with `β`, not `b`; at BLS `g = 1/32` makes every level proved (to `2^{16}`) or protected. Table of
22 framings of B with parameter, what each proves, where each stops. Small base fields (`β < log₂3`) are outside the odd-sector reduction. The prize is
not proved.

## 2026-10-24 — Consolidated: `notes/STARK_SAFETY_20261024.md` — what is proved, the computational residue, why the rest is believed (harness `o026xc`)

**Read first for the STARK-safety thread.** B at the prize ratio ⟸ `P_v = ∅` at every level (exact shell recursion); proved for conductors `≤ 256` (heights +
2-adic bit), 512 for `b ≥ 256` and at BLS iff `[𝔭] ≠ 0` in `Cl(Q(ζ_64))` (item 15); open from 1024, each level a planted-uSVP instance with exploit cost `2^{65}`
(1024), `2^{134}` (2048), `≥ 2^{273}` (4096 on); conductor 1024 is the single level neither proved nor 128-bit-protected; 320-bit rule, 992-bit rule, challenge
instance; evidence list for the open levels (random model `2^{−1180}`, REM measured, averaged theorems, class-group shadow `2^{−208}`, no special structure at
`r`, all structured families accounted for). The prize is not proved.

## 2026-10-24 — Safety as a computational problem: attack cost per level, the 320-bit rule (conditional note §9.23, harness `o026xb`)

**Result `[D]`:** at level `2d` a bad odd part is a planted vector (norm² `s ∈ [251, d]`) in `𝔞_W` with `det^{1/d} = p^{1/32} = 249.7` at every level; by the
2016 uSVP estimate the attack costs at BLS12-381 are `2^{30}` (512), `2^{65}–2^{76}` (1024), `2^{134}–2^{170}` (2048), `≥ 2^{273}` (4096 on); certifying
emptiness at 512 costs `2^{150}`. So every level `≥ 4096` is lattice-protected at 128 bits, 2048 classically, `≤ 256` proved, 512 the knife edge (item 15),
and **conductor 1024 (dimension 512) is the single level neither proved nor protected**, resting on the random model and the class-group shadow.
First open level = conductor `2^{⌊b/32⌋+2}`: a 320-bit field makes every level proved-or-protected (`≥ 2^{229}`); 288 bits gives `2^{119}` at the first
open level; 992 bits gives a full proof (§9.13). Remaining assumption `S`: no structured family of bad odd parts beyond the fold-closed ones at the
unprotected levels. Challenge instance: ternary vector of weight `≥ 251` in `𝔞_{{1,…,15}} ⊂ Z[ζ_{1024}]` at `r`. **Do not repeat:** certification by
enumeration above the knife edge. The prize is not proved.

## 2026-10-24 — Across moduli: the accidents of a ternary vector at all primes are the factorization of its norm; complete table at conductor 16; two dependences, size and class group (conditional note §9.22, harness `o026xa`)

**Result `[P]`/`[T]`/`[D]`:** `v_q N(α) ≥ c_q(t)` at every prime, so B at all moduli is the value distribution of the norm form on ternary vectors and B at `r`
one fibre. Conductor 16 complete: 69 orbits of `Gal × ⟨ζ⟩` (37 free), 41 norms `≤ 2401`, median 128; accident pairs per orbit and prime are multiples of
128; product formula exact for 6432 vectors (one orbit has `𝔭² | α` above 17); every rung at once against the descent rate `6560(8/f)q^{−f}`
(observed/rate 0.875 for `q^f ≤ 300`; `5^4, 41^2, 47^2` within budget, below one orbit, absent). Across primes exactly two dependences: (1) the size law
(archimedean): only `(17, 97)` ever share a norm, no triples, pairs above 2401 excluded, joint counts below independence because norms are small (320
vectors `≥ 1649`, AM–GM defect mean 2.85 bits), i.e. size law first then local independence = heights = §9.2/§9.9.2/§9.14, spent at `r` above 512; (2) the
class group from conductor 64 (§9.11): classes of joint accidents sum to zero. Composite moduli add nothing (budget reads `log M`). **Do not repeat:**
joint-accident censuses above conductor 16; composite-modulus variants; Cramér-vs-Maier framings beyond the fold tower. The prize is not proved.

## 2026-10-24 — Why every technique stops at the same place (conditional note §9.21, harness `o026wz`)

**Result `[P]`/`[D]`:** in constraint bits per spin `β = mb/d` (`3.98` at the prize, level-independent) heights decide iff `β > ½ log₂ d`, Fourier/LLT
methods decide iff `β < log₂ 3`; the unproved window `(log₂ 3, ½ log₂ d)` has width `½ log₂(d/9)` and is empty iff `d ≤ 2^{2β} = 250 = p^{1/32}` (the
knife edge is where the two edges meet); ratios `1.13` at 1024 up to `3.89` at `2^{32}`. Diagnosis: a failure is small in the additive box and divisible in
the multiplicative ideal; each technique uses one structure exactly and the other through one invariant (norm or class) that has slack above the edge;
Fourier reduces to incomplete sums over one coset of a subgroup of size `p^{1/8}`, below Weil's completeness threshold, where sum-product gives power
savings for few-term relations and B needs exponential savings for 251-term relations; moments resolve the spectrum, not the zero level (Cauchy–Schwarz
= half); averages see families, not the instance. Three ways to certify genericity of a named object: size, algebraic completeness, exhaustion; none
applies in the window. A proof would be an exponential sum-product theorem for small subgroups. The prize is not proved.

## 2026-10-24 — The wrap is controlled 2-adically only through the norm budget; the cyclotomic contact is one invariant at every prime (conditional note §9.20, harness `o026wy`)

**Result `[P]`/`[T]`/`[M]`:** contact `c_q(t) = deg gcd(T, Φ_N) mod q`: at `2` it is the depth `= v_2 N(α)` (one root with multiplicity), at split primes
the accident count (distinct simple roots), at rung-`j` primes a multiple of `f_q`. Budget: `depth + Σ c_q log₂ q ≤ (d/2) log₂ s`, so every unit of depth
is one bit less for accidents: the knife-edge theorem §9.2 *is* the 2-adic control of the wrap, exhausted above 512 at `r` (depth of a failure at 1024
`≤ 264`, a `2^{−264}` fraction). Conductor 16: largest accident prime by depth `881, 577, 193, 17, 17, 17` vs `2401/2^m`; depths 5, 6 accident-free. Digits:
`m_k mod 2 = ⟨supp t, LSB(orbit)⟩ = Σ_j c_j μ_j` (ANF of the LSB pattern paired with the binomial moments); depth `≥ m` kills `μ_j, j < m` only, the LSB
pattern has full ANF degree (random-like: `c_7` in 53.1% of 648 windows), so no finite depth controls the parity of the wrap, never below depth 4.
Prime moduli: one budget shared by all primes (coprimality in contact language); the wrap has no structure modulo other primes. **Do not repeat:** 2-adic
or parity control of wraps; LSB/digit statistics of `a^k mod r`; depth filtrations above the knife edge. The prize is not proved.

## 2026-10-24 — Aperiodicity, the LLT, and the Gaussian/extreme dividing line (conditional note §9.19, harness `o026wx`)

**Result `[P]`/`[D]`:** the count law is Tao's LLT integral over `(Z/p)^m` with step characteristic function `(1 + 2cos 2πu)/3`; the periodic part of the
walk is the frequency shell (fold-closed sets, removed exactly by the shell recursion), the odd sector is aperiodic (MDS span, Lam–Leung), and quantitative
aperiodicity is the uniform one-coset gap `Π_e|g| ≤ (1−c)^d` over all `p^m` directions, i.e. §218's `η < 1 − τ`. It proves exactly the easy-phase LLT
(bounded `m`, every prime) and nothing in the hard phase (walk not mixed; `max|φ| ≥ 3^{d/2}`). The direction sum is in the Gaussian domain (Notes 4) iff
`3^d < p^m`, the hard phase (Lyapunov `2^{−769}` at the prize), and potentially extreme-dominated (Notes 5) in the easy phase; stable laws never enter
(cap `3^d`, fourth moment `19^d` = trivial quadruples). Sharp hard-phase form: `|S − (1 − 3^d)| < p^m`. Crystal (Fermat, Lindeberg fails, digit
uniqueness) vs glass (reduced, Lindeberg holds, unmixed). **Do not repeat:** aperiodicity/compactness arguments for the hard phase; stable-law
heuristics for the direction sum. The prize is not proved.

## 2026-10-24 — The carry: `qr` in B is the Boolean constraint plus the wrap; the equation of a diagonal is a pole order at the ramified point (conditional note §9.18, harness `o026ww`)

**Result `[P]`/`[T]`/`[D]`:** Rule 30 in sign form is `P(Q + R + QR − 1)/2` (Walsh `−½, ½, ½, ½`), linear × bent: the carry `qr` is the two-variable bent
function, flat spectrum, the Boolean Gauss sum; randomness is kept overflow (the carry folded back into the digit), not lost information. In B the two
roles split: the Boolean constraint `1_A² = 1_A` (self-convolution of the power sums; makes the structured family over `C`) and the wrap
`Σ_e t_e A_{ke} = m_k r` on the symmetric lifts (`m_k = 0` relation, `m_k ≠ 0` overflow). Fermat = lifts `±2^i` distinct, no carry; heights/knife edge =
overflow impossible in `h` conditions at once iff `b ≥ 32 log₂(N/2)`; B above = wraps at the random rate (typical `|m| ≈ 2^{13.4}` at `d = 2^{31}`).
Conductor 16: 5376 accidents, `58.6%` integer relations (`3^8 ≫ 4p`, the easy phase), `|m| ≤ 2`. Equation of a diagonal over `F_2`: polynomial `+
N(x)/(1+x)^m`, depth `m` = pole order at `x = 1` (all 2-power frequencies collapse there), period `= 2^{⌈log₂ m⌉}`; the integrator divides by `1 + x`
(depth + 1), doubling iff depth = period; `k < 512`: pure integrators exactly `k = 3, 8, 29, 400` = the four doublings, depths mass at 8 and 16. At odd
`ℓ` the pole resolves into `gcd(2^j, ℓ−1)` rational frequencies (rung) and Frobenius orbits; at `r` all are rational, the 2-adic carry is gone, only the
wrap remains. **Do not repeat:** digit/carry statistics of `a^k mod r` as evidence; Walsh analysis of larger CA rules. The prize is not proved.

## 2026-10-24 — The local limit theorem at one coset: proved in the easy phase (bounded conditions, every prime, §218 + BGK), impossible as a one-coset statement in the hard phase (conditional note §9.17, harness `o026wv`)

**Result `[P]`:** Theorem A: for `m = 1` and `N ≥ p^ε` every direction function is `e^{o(N)}` (BGK + Erdős–Turán + Koksma on `log|1 + 2cos|`, Mahler
measure 1), so the one-condition count is `3^d/p(1 + o(1))` in the easy phase at every prime; the amplification lemma of §218 reaches exactly `κ < 1`.
Theorem B: `Σ_θ φ² = p^m Σ_s r(s)1[E(s)=0]`; in the hard phase (under B′) the direction functions have root-mean-square `3^{d/2}` exactly, so no
pointwise bound gives `#bad < 1`; in the easy phase they are small (measured `7.8` vs `81`); whole group: `±1` exactly. Theorem C: with
`S = Σ_{θ≠0}(φ − 1)`, `#bad = (S + 3^d − 1)/p^m`: B ⟺ `S = 1 − 3^d`; B ⟸ `|S| < p^m − 3^d + 1`; Cauchy–Schwarz gives half the margin, square-root
cancellation across directions gives B in the whole hard phase. **The hard-phase LLT is cross-direction cancellation, not a one-coset statement.**
Orbit-level Poisson measured at `N = 32` (counts are multiples of `N`; Fermat prime 65537 exactly zero). **Do not repeat:** pointwise/one-coset bounds in the hard phase (provably insufficient); naive i.i.d. second-moment normalisation near the toy
knife edge (heights remove part of the alphabet). The prize is not proved.

## 2026-10-24 — The Rule 30 prize problems as the dictionary for B at one prime: three exact entries, one exact difference (conditional note §9.16, harness `o026wu`)

**Result `[P]`/`[T]`/`[D]`:** Rule 30 = Rule 150 ⊕ carry(q, r), left-permutive. Three theorems transfer and are the three proved here: (a) the trace of a
uniform configuration is i.i.d. (= the count law over challenges; Wolfram's "all initial conditions weighted equally"; says nothing about one seed/prime);
(b) the left edge is the one-sided recursion `d_k(t) = d_{k−2} ⊕ (d_{k−1} ∨ d_k)` with the doubling lemma (reset vs integrator; the period doubles iff the
parity over a period is odd) ⟹ 2-power periods (= the fold tower; checked `k < 512`: periods `{1,…,16}`, `pre(k) ≈ 1.26 k`, the centre column always ahead
of the front); (c) carry-free rules 90/150 have trivial centre columns (= the Fermat-prime theorem §9.14). Dictionary: Problem 1 = no accidental invariant,
Problem 2 = (U) at one coset, Problem 3 = no certificate shorter than exhaustion (a hardness statement; the prize asks for truth). **The one exact
difference, in our favour:** B has a third, archimedean structure, heights. At conductor 16 every accident at a leaf prime is a degree-one prime dividing
`t(ζ_16)`, norms `≤ 2401 = 7^4` (median 128), no accident at any prime above 2401 (none seen `≥ 929`), random model within 11% at 17, 97, 113, 193, single
primes from 0 to `2.15×`, overall ratio `0.731` = heights; at `r` this reaches 512 and stops. **Do not repeat:** importing Rule 30 techniques (only the two
kinds exist there too); Rule 30 statistics as evidence for B. The prize is not proved.

## 2026-10-24 — Conjecture B is the random-energy-model statement for the cyclotomic number-partitioning problem (conditional note §9.15, harness `o026wt`)

**Result `[P]`/`[M]`/`[C]`:** the odd sector of B at conductor `N = 2d` is modular ternary number partitioning with weights `(a^{ke})_{k∈W}`; control
parameter `κ = b/(64 log₂ 3) = b/101.4`, level-independent, with the Borgs–Chayes–Pittel transition `κ_c = 1` at `b = 101.4` bits (the random-count
threshold) and the prize at `κ = 2.513` (the "factor 2.5"); exact doublets `{E, 2 − E}` from the unit weight `a^0 = 1`, no crystalline zero modes in
the odd sector. Measured at `N = 16, 32` over hundreds of primes: REM level density `1.015 ± 0.027`, gap law exactly twice naive REM (the doublets),
random control `1.0`. **B restated:** the single cyclotomic instance is a random energy model (quenched = annealed): SR = full Poisson level
statistics, gap `≈ r·2^{−102.5}` at every level, B = no perfect partition. The missing input is the local limit theorem for fixed weights = the
one-coset equidistribution of §7; Borgs–Chayes–Pittel is its prime-average (random-weight) version. Lane item 16 (REM at `N = 64, 128`).
**Do not repeat:** REM tests in the low-weight sector (unit-weight artefact); naive REM normalisation without the doublets. The prize is not proved.

## 2026-10-24 — Fermat primes are the characteristic-zero primes of the tower; the dictionary of prime ideals, coprimality, gaps, automata, physics (conditional note §9.14, harness `o026ws`)

**Result `[P]`:** at a Fermat prime `F_k`, `N = 2^{k+1}`, every odd window condition alone forces the odd part to vanish (signed binary sums with distinct
positions below `p`), so `ν ≡ 0`, (U) is exact at every level and B holds exactly for every window; checked at 257 and 65537. The primes with this
structure at conductor `2^k` are the prime divisors of `F_{k−1}`; none is usable at `2^{32}` (`F_{31}`), and `r` has none (`2^{2^{32}} ≢ 1`). Cofactor of a
failure at 1024 is coprime to 3, 5, 7, 11, 13 (residue degrees too large), admissible primes explicit (579 below `10^5`): empty constraint. Gaps
(Maier) = fold-closed sets, removed exactly; automata = irreducible modular multiplier; physics: Lee–Yang direction functions, number partitioning
(Borgs–Chayes–Pittel is the random model for random weights, missing input = one-coset equidistribution), primon gas (class-group shadow as a charge
sector), GUE irrelevant (Poisson here). **Do not repeat:** generalized-Fermat constructions at 255 bits; coprimality sieves on the cofactor.
The prize is not proved.

## 2026-10-24 — B at the prize ratio is a theorem for every prime with `b ≥ 32·log₂(N/2)` (992 bits for `N = 2^32`); what one prime can be known to have (conditional note §9.13, harness `o026wr`)

**Result `[P]`:** corollary of the knife-edge theorem (§9.2) and the exact shell recursion (§9.7): if `log₂ p ≥ 32·log₂(N/2)`, every level is emptied by
heights plus the 2-adic bit and B holds exactly, using nothing about the prime but its size (480/608/736/864/992 bits for `N = 2^16…2^32`; at 255 bits
the domain covered outright is 256, 512 pending item 15). **`[D]`:** the only facts bearing on one prime are size (heights), uniform subgroup bounds (power savings only), Frobenius
data in computable fields (the knife edge, item 15), and special shape (Fermat/Proth/small-lift roots of unity: absent at `r` `[T]`); the pattern B
needs above conductor 512 is genericity, uncheckable, as for every deployed prime. **Do not repeat:** searching `r` for special structure below
conductor 256 (done: none); Weil/Bourgain at one coset. The prize is not proved.

## 2026-10-24 — Exact `h⁻` of the 2-power tower through 1024; what Siegel zeros, prime theorems and divisibility give above the knife edge (conditional note §9.12, harness `o026wq`)

**Result `[T]`/`[P]`/`[D]`:** `h⁻(Q(ζ_{2^n}))` exact for `n ≤ 10` (4.1, 18.5, 63.2, 182.0, 483.6 bits); new primes at 512: `76532353 · 7830753969553468937988617089`;
the 17-, 21121-, `c₃`-components are stable through 1024 (Washington's boundedness) and every new component has generic size (no Siegel zeros for complex
characters; model `2^{s−3}(s/2 − log₂2π) + 1` within one bit). Window sums: the 17-component is blind to the level-1024 interval, all five computable
components blind from level 8192; at conductor 512 the five cover every window except the `8128` real-descending ones (principal for every prime).
Class-group shadow of a failure: `−θ_W[𝔭_r]` must lie in the classes of ideals of norm `≤ X`, a `2^{−208}` subset at level 1024, `2^{−162}` at 2048,
vacuous from 4096 (the archimedean death in class-group form); uncomputable (degree 512). Chebotarev rigorous (GRH) only for the small components.
**Do not repeat:** Siegel-zero or GRH routes to the big components; class-group constraints at levels `≥ 4096`; factoring the 1024 new part (302 bits)
for its own sake. Pending: lane item 15 (class of the prime above `r` in `Q(ζ_64)`). The prize is not proved.

## 2026-10-24 — Level 512 of B at BLS12-381 reduces to one class in `Cl(Q(ζ_64)) ≅ Z/17` (conditional note §9.11, harness `o026wp`)

**Result `[P]`+`[T]`:** the knife-edge residue (§9.2–9.4: `𝔞_W` principal, `W = {1,3,5,7}`) lifts to the subfields: `𝔞_W` principal ⟹
`c_ℓ(W)·[𝔭^{(s)}] = 0` in `Cl(Q(ζ_{2^s}))[ℓ]` for every odd `ℓ`, with `c_ℓ(W) = Σ_{k∈W} ψ_ℓ^{−1}(k)` and `ψ_ℓ` the unique odd character with `B_{1,ψ^{−1}} ≡ 0 mod ℓ`
(Stickelberger / Mazur–Wiles; convention checked on Herbrand–Ribet). For the three computable components `17 | h(Q(ζ_64))`, `21121 | h(Q(ζ_128))`,
`29102880226241 | h⁻(Q(ζ_256))` (prime): `c = 9, 18729, 8619613113108`, all nonzero. **So: if the degree-one prime of `Q(ζ_64)` above `r` is not
principal, the odd prize-ratio window at conductor 512 is empty at BLS12-381 and level 512 of B at `r` is closed.** Degree-32 PARI computation,
lane item 15 (nix shell has PARI/Sage; no PARI on the host). Chebotarev: `1/17` of primes escape the 17-test, `10^{−19}` escape all three.
Squares taken literally: genus theory vacuous (Weber: `h` odd), Pell = fold, Gauss/Jacobi sums = flat generators of Stickelberger windows,
square sieve mismatched. All-window (U) at 512: three components cover all but `32 320` of `174 792 640` windows; `8 128` of those descend to real
subfields (class number 1, principality automatic, class group useless), `24 192` need conductor-512 characters. Levels `≥ 1024` untouched
(cofactor free). **Do not repeat:** Stickelberger-ideal membership of `θ_W` (settled: acts invertibly on `Cl[17]`); class-group routes above the
knife edge. The prize is not proved.

## 2026-10-24 — The powerful-value statement (PV) is not tractable: placement (conditional note §9.10, harness `o026wo`)

**Result `[P]`/`[D]`:** (PV) at conductor `2d` = ternary vector in `𝔞_W` = ternary multiple of the `q`-Pochhammer polynomial `R_W` = Euclidean-short
word of a negacyclic BCH code = gap-SVP with gap `GH/3.82` at every conductor. AM–GM is the free ideal-lattice certificate (gap `√(d/2πe)`), equal
to the ternary gap exactly at `d = p^{1/32} = 249.7`: that is the knife edge, and it is all the structure gives. Above 512 a failure need not be
flat (typical `A = e^γ = 1.78` qualifies once `d ≥ 445`), and flat ternary vectors are abundant (Sanov/Gamma-tilt count: `2^{62}` at weight 251,
conductor 1024), so flatness is not a lever and lane item 11 will find flat sequences meaning nothing. No small model: every instance of the
first open case is a 512-dim lattice of det `2^{2048}` (b-free). First open instance at `r`: BKZ-`β` + enumeration `2^{219}` nodes at `β = 300`,
no `β ≤ 800` reaches `2^{64}`; a full SVP in dimension 512 (`≈ 2^{150}`), for one of 23 open levels. Transcendence extrapolation, theta series
(blind below the level), coding bounds (Hamming only) all fail. `[X]` the MacWilliams inequality of §9.9.4 (signed dual sum; ceiling only).
**Do not repeat:** flatness/ultraflat routes above conductor 512; toy models of (PV) below dimension 512; enumeration certificates at `r`.
The prize is not proved.

## 2026-10-24 — Statistics over primes, orbits, lattices: no average crosses conductor 1024 (conditional note §9.9, harness `o026wn`)

**Result `[D]`/`[M]`:** a prime-averaged B is a soundness theorem only for a field-randomised protocol (the adversary knows the prime; the only
coin is the challenge). Heights charge each (U)-failure at `(N_v, p)` to a ternary `T` of norm `≥ p^{d/64}` and each `T` to at most 3 primes
in the prize range, but at conductor 1024 `99.6 %` of full-weight `±1` polynomials already have norm `≥ r^8` (Dirichlet law for the norm:
mean `(d/2)(ln s − γ) + 1/2`, variance `(π²/6 − 1)d/2` nats, measured to `0.3` bits and `2 %`), so the charge is vacuous and the prime average
is B's own arithmetic (powerful values of the degree-512 norm form on ternary inputs). Equidistribution = Siegel mean value = random model;
B is non-divergence of the packet `{𝔞_W}` (`λ₁ ≥ GH/3.83` suffices) and needs exponential error terms that do not exist; the exceptional set
in `Pic⁰` is finite, exact membership is invisible to measure, Hecke needs `p^{d/2−1}` characters against `2^{238}` primes. Recurrence =
Law 4 = half the margin; Dirichlet recurrence nontrivial only for `N ≤ 127`. **Do not repeat:** prime-averaged (U) above conductor 512;
equidistribution, Hecke or GRH routes to one prime; recurrence or Dirichlet in the dilation orbit; Markov on lower absolute moments
(additive error `1.436^d`). Lane item 14 (spectral note) requested. The prize is not proved.

## 2026-10-22 — Conductor-256 lattice at the prize prime: run, not certified (spectral note §5.9999, harness `o026wm`)

**Read first:** `notes/SPECTRAL_TOWER_20261021.md` §5⅞, §5.999, §5.9999 and `notes/CONDITIONAL_THEOREM_20261022.md`. **Result (experiment lane, package
`notes/o026_scripts/ce256_20261022/`):** `L = (r, ζ_256 − ω)`, dim 128, BKZ-70 best norm² `242` vs GH `124`, no ternary vector, full enumeration `2^{100.7}`
nodes (infeasible), conductor 128 certified empty below norm² `700`. The prize-size ball window (`h_o = N/128`, conductor 128) is settled by heights;
the interval window is the open problem; the smallest instance with the whole difficulty is the one-condition major-arc count at conductor 512
(`≈ 2^{151}` ternary vectors expected). Absolute-value Fourier reaches `h ≤ N ln(π/2)/ln p = N/391` against `h* = N/64`. The prize is not proved.

## 2026-10-21 CHECKPOINT (session f8, end) — Conjectures A and B: what is ≥ 90 % sure, the core problem, and how to continue

**Read first.**
1. This entry.
2. `notes/APOLAR_FORM_20261020.md` §3¾ (the conditional form and its source list, item 5).
3. `notes/CONJECTURES_A_B_STRATEGY_20261020.md` from "The no-go triangle" to the end (B).
4. Round note §§213–225 (the joint A/B work).

The Conjecture A session (proxigap-fb) has closed. Its last banked item is §225 (`o026wi`); next free is §226 / letter `wj`.

**The problem in general form.** Take a line `u + γw` over `F_p` and RS on `μ_N`. A `t`-set `T` is bad iff its locator `σ_T`, a degree-`t`
divisor of `X^N − 1`, is a Padé denominator (a key-equation solution) of the line's syndrome series at some `γ`. `δ*` is where the number
of distinct bad `γ` reaches `2^{b−λ}`.

**≥ 90 % sure, proved and banked `[P]`.**
1. *Erasure descent (§215, §216).* A coset bulk plus a defect `S` is bad iff the bulk, folded one level down, is bad with the same challenge
   for the Forney-modified pencil. Sources (D) and (E) are source (A) at a nearby rate.
2. *Lending theorem (§223; pull-back case §221).* Factor `Q_γσ_S = X^c·h(X²)·F′`, with `h` the antipodally paired roots. A defect lends
   `max(0, ⌊(a − deg F′)/2⌋)` conditions on complete rows. Generic lines lend nothing.
3. *Tie lemma for every pencil (§213).* Window degrees are tropically rank one, and every lost top degree is a tie or a charge.
4. *End windows (§218).* B holds with the exact random count for pencils supported at the window ends (bounded degree), because small
   subgroup sums give exponential savings for `t`-subsets.
5. *Square-root barrier (§219).* Once `p^a > |X|`, which always holds at the threshold, no bound on individual window character sums gets
   below `√|X|`. So at the threshold B means "no accidents".
6. *Sporadics are small-prime coincidences (§224).* Every one of the 2 176 sporadic zeros of the dominant shape at `(32, 14)` is a
   coincidence of anti-real divisors on one small prime (17 or 7) plus a root of unity. Underlying fact: by the mirror law and Kronecker the
   phases lie in the norm-one torus, and equality modulo roots of unity is equality of anti-real divisors.
7. *B on average and at the horizon.* B holds for all but an explicit `2^{−(b−λ)}` fraction of admissible primes (earlier rounds), and at the
   horizon by the norm bound.
8. *The middle-window zero set (§220, proxigap-fb).* At `(32, 14)` it is fully classified: 723 280 zeros, 93 % dihedral or structured, 5.5 %
   coset families, 1.45 % sporadic (10 496, equal to lane L's independent count).

**≥ 90 % sure, robustly measured `[M]`** (strategy note, last sections).
- Accidents and collisions modulo toy primes occur at the random rate for unstructured samples: pairs and triples within 1 % at `N = 32`.
- The structured excess is fold doubling: on antipodal cores the core window matrix is `K ⊕ K`, so ranks drop in pairs.
- Within-set gcd tails are random-like.
- The divisor random walk predicts the sporadic count at `N = 64`: `2^{24.4}` against an independent `2^{24.5}`.
- Charges ride the splitting frontier (primes with `v₂(ℓ − 1) ≥ log₂ N`), and they form a height-budgeted gas: one charged prime per element
  at `N = 32`, several at 64.

**The core (owner's intuition).**
- *Structure = symmetry.* Every exponential family of bad sets is a divisor of `X^N − 1` fixed, up to a character, by a subgroup of the
  affine group of `μ_N`. Such families descend by quotients, and `c*(ρ)` is a variational problem over these subgroups (§189: `c*(½) ≈ 3.96`,
  within a few % of `4H(ρ)`).
- *Everything else is an arithmetic coincidence of phases in the norm-one torus.* In characteristic 0 it needs agreement at every prime, which
  happens only through small-prime (smooth) divisors: the sporadic layer, Conjecture A. Modulo `p` it needs agreement at one large prime: the
  accidents, Conjecture B. Same equation, different primes.
- *A is a delocalization statement.* The charge (divisor) distributions of bulk phases must spread going up the fold tower, so that their
  collisions are exponentially rarer than the symmetric families. The concrete target is the energy mode lemma `E⁻ ≤ poly·N₀²`. It must
  control cross-defect coincidences: 99.97 % of collisions are cross-defect, so a per-defect recursion is the wrong decomposition.
- *B at the threshold is pointwise "no conspiracy at this prime".* The no-go triangle: exponential sums cap at `√|X|`; field-free rigidity
  caps at `≈ log(N/a)` bits per condition; heights reach only the horizon. A proof needs a fourth kind of argument, while the averaged form is
  proved. The realistic deliverable is the conditional theorem (the `δ*` formula under A and AB_θ) together with the proved regimes.

**Rules for continuing.**
- General mechanisms first, no subfamily censuses, parametric statements, status tags, one harness per banked result, no model identifiers.
- Known dead ends:
  - charges as an ideal gas (independence across primes);
  - naive random merging as a null model for structured samples;
  - Jacobi sums as resonance modes (the charges are single-prime excitations);
  - positive-definiteness of the bulk signature distribution;
  - any route to B at the threshold through individual character sums;
  - lattice-reduction searches (stopped by a safety classifier; do not resume).
- Deployed primes and Lean are on hold by the user's instruction.

**Open, in order.**
1. The energy mode lemma at small signature norms (A).
2. Defect shapes with `s ≥ 6` singles (`r ≥ 2` non-torsion roots, `A_r`).
3. Conjecture B at the threshold.

The prize is not proved.

## 2026-10-21 (session f8, later) — fold step for pull-back lines: proved pieces and the remaining input

Banked since the previous entry: §204 polyphase–apolar lemma (`o026vm`), §205 charge bound (`o026vn`), §207 elimination certificate (`o026vq`);
harness letters made unique (§192 → `o026vk`, §198 → `o026vl`); Lean `Proxigap/PolyphaseApolar.lean`, `Proxigap/AccidentDescent.lean`
(sorry-free, full build green). In the strategy note: descent of accidents on factorized families, the generalizations (block-circulant
catalecticant for every line `[P]`, syndrome-gap principle, S-unit descent, elimination with the arithmetic Nullstellensatz, equivariant
codes), the polyphase-support form of S refuted `[X]` and replaced by a per-word form `[C]`. Remaining input of the fold-tower induction: the
genuine conditions modulo `p` on the generic, non-factorizing stratum (AB_θ), and the per-word Statement S for arbitrary lines. Running: the
margin-5 certificate at `r` and the conductor-32 sweep. The prize is not proved.

## 2026-10-21 — Conjecture B at the named prime (round note §210, harness `o026vs`)

**Read first:** §210. **Proved:** every margin-2 window on `126`-subsets of `μ_256` has `v_{1−ζ} ≥ 3`, sharp at `D = e_64 e_61 − e_60 e_65`. **Computed at `r`:** not digital up to height `10^4`; BKZ-20 shortest vector of `𝔭_r` has squared length `885`, weight `86`, valuation `0`, so it is outside the difference lattice. Gaussian heuristic `≈ 11`, against coefficient norms `≥ 2^{19}`. The incapable shell is empty of the minor at `r`. **B at `r` remains the long-difference equidistribution.** The prize is not proved.

## 2026-10-21 — Conjecture B by lattice reduction (round note §208, harness `o026vo`)

**Read first:** §208, then the circle-method form of B in `notes/CONJECTURES_A_B_STRATEGY_20261020.md`. **Proved:** the linear aliasing lemma (the Fourier transform of `e_1` is the cosine generating function, maximum only on the dual of `(1−ζ)`); the incapable-shell bound (a collision is a difference in `𝔭 ∩ (1−ζ)^3`, so mass below `λ_1` is invisible); the content lemma at conductor 32 (`v_{1−ζ}(D_n) ≥ 3` for every window `n = 2..6`, sharp). **Computed:** on twelve primes the visible pair mass over `p` reproduces `Coll_off` with ratio in `[0.817, 1.793]`; the resonant primes `65537` (`y = 2`) and `21523361` (`y = 3`) have shortest vectors exactly `±ζ^k(ζ − y)`, and after imposing the content the shells stay monochromatic of weights `5` and `4` against mixed weights `7+10` and `10+13` at the neighbours. The weight-2 shell itself is not a difference of minors. The odd-window collision excess is not a valuation split and not a short-difference split. **Next:** the `r`-mass of the content shell at conductor 32 (one vector per resonant prime; the shape, not `λ_1`, is the remaining input). The prize is not proved.

## 2026-10-21 (session f8) — Conjecture B frontier after the counterexample round

**Read first:** `notes/APOLAR_FORM_20261020.md` (the prize as divisors of `z^N − 1` on a catalecticant locus; robust Statement S, Conjecture AB, the
power-saving form AB_θ with `θ*(δ) = H(δ)/((1 − ρ − δ)b)` — `θ = 1/4` reaches the frontier, `θ = 0.05` gives `δ ≈ 0.42`), then
`notes/CONJECTURES_A_B_STRATEGY_20261020.md` from "The circle-method form of B" to the end. **Banked this round:** §190 (gcd structure, `o026uz`),
§192 (line decodability and the list decomposition, `o026vk`), §198 (counterexamples in Conjecture A: (M2) false, sporadic zeros `≈ 2^{0.36N}`,
`o026vb`); Lean `Proxigap/ApolarWindow.lean`, `RSParity.lean`, `SubgroupLocator.lean` (key equation, one-point and padding lemmas, subgroup
mechanism; sorry-free). **Counterexample searches, all clean:** conductor-32 sweep (Poisson in orbit units, Porter–Thomas, `K(p) = 1 ± 2·10^{−5}`),
small-field laboratory (`K ≤ 0.0017`, `θ ≥ 0.28` at margins ≥ 3), G4′ at `N = 32` (`10^8` pairs at chance; amended to G4″), far-pair energy (at or below
random). **Running:** margin-5 certificate at `r` (`…/c8845839-…/scratchpad/lanes/G/even512/status82.sh`; if `run82_bkz60/progress.log` ends with
COMPLETE and `findings.log` has no vector, bank `δ* < 0.490234` with `harness_even512.py`); conductor-32 sweep (lane B, resumable); polyphase–apolar
lemma verification (lane K). **Next:** robust S at high margin via fold invariance + the polyphase–apolar lemma; the induction for separated
families (§192); any per-condition saving `θ > 0` at one field. The lattice-reduction counterexample task was stopped by a safety classifier and
is not to be resumed in this session. The prize is not proved.

## 2026-10-20 (late night, session proxigap-05) — CHECKPOINT: Conjecture A assembled as the equivariant count; §§187–196 banked

**Read first:** the direction note's Statement 4 paragraphs "The equivariant count" and "Programme for Statement 4, restated", then round
note §§187–196 in order. **Proved, line-free:** polyphase reduction (§187: invariant sets on a line in one polyphase class are the quotient
problem at codimension = rows in the class); effective margin `a_eff(L)` = joint Hankel image dimension, bad iff `≤ 1` (§188); Schur-lemma
bound for every subgroup of `D_N` `[P]`, attained for generic syndromes `[T]` (§194); existence for monomial lines at every margin: bad sets exist iff
the band minus the frequencies has no `t`-subset balanced at every 2-adic scale, the first `t` van der Corput points then bad (§193, lane G);
structured count (§189, lane A): the translation formula is a proved lower bound with exact small entries, its equality with the count `[C]`; the variational exponents at all four rates `[D]`. **Measured at
`N = 32` (§191, §196):** the equivariant count explains 77 % of minimal supports of margin-2 monomial lines; the residue concentrates on
lines whose condition is one `e_j = 0`; on the dominant line (`e₇` of 14 points) product closure, a new recursive mechanism (exotic core with
`e₆ = 0` plus a mirror pair of fixed product) and 13 affine orbits of candidate isolated zeros, not built from the 16-point zoo.
**Gate (lane R, night; addenda in §§187–196):** the chain step "torsion coset ⟹ `a_eff ≤ 1`" is `[D]` (rank on the coset's variety does not pass to its span in general; `\lemBilinear` covers two factors); census counts are rank-`≤ 1` counts including correlated agreement and `γ = ∞`; the `N = 32` data fit "completeness of selection rules plus rarity of accidents" only after two amendments to the mechanism list (product closure, the recursive mirror-pair entry), so rarity is neither supported nor refuted. **Lane advice (G, S, R, T):** iterate the §196(c) recursion symbolically, via the coproduct of symmetric functions and Littlewood's GL→Sp branching (S), to decide whether it closes into finitely many pattern types or generates exponentially many non-symmetric families (R); make `Z(N′, t′, j) = #{t′-subsets of μ_{N′} with e_j = 0}` the single counting target (G); search for a three-point tie at `N = 64` (G); the cheap `N = 64` slice test of the five-term condition (T); and the field half at `r` remains the prize's weakest link (G). **Dead ends recorded:** the 2-adic leading-term (Lucas) filter (§195); the Galois-stabiliser prediction for unexplained zeros (§191, `[X]`).
**Open:** M1/M2 (completeness of selection rules, now including support-based reductions of special lines); `A_spor′` = growth of the
isolated `e_j` zeros and of the recursive layer with `N`. **Next:** the recursive mechanism as a lemma across degrees; isolated `e₇` zeros vs
`N = 64` sampling; binomial-line existence (only the safe direction holds). Two sessions write sections concurrently: check the last
heading and `ls experiments/o026v*` immediately before writing; letter `va` is used twice. §197 (`o026ve`): the tie lemma reduces `A_spor′` for single-`e_j` windows to counting isolated solutions of linear systems on a core's elementary symmetric functions; for general windows the induced systems are quadratic, and finiteness is not settled (gate, lane R). §199 (`o026vf`): first like-for-like growth of isolated zeros, `1 → 4` and `10 → 43` from `N = 32` to `64`, five-term condition holds. §200 (`o026vg`): small-class lemma; §201 (`o026vh`): the d-factor Flanders lemma closes the coset-to-span step for affine-factored cosets; open (gate): `A_pos` as a classification of tie types, the step from `a_eff ≤ 1` to a listed family, the separable mixed count, and `A_spor′` including the recursive layer. **Unified target:** Conjecture L (direction note): linear subspaces of polynomials rich in divisors of `x^N − 1` come from subgroups of `D_N`, up to `2^{o(N)}`; lane G on its hyperplane case. §202 (`o026vi`): Conjecture L for hyperplanes (existence for `e_j` iff `C(t, j)` even; hard direction = anti-concentration with exponential savings); the peer's §198 does not support the `2^{o(N)}` form of `A_spor′` (sporadic zeros `≈ 2^{0.36N}`), so Conjecture A stands in its inequality form only. Harness letter `vb` is used twice (o026vb_vdc_witness, o026vl_A_counterexamples). §203 (`o026vj`): the structured families at `r` — unit-valued minors have no excess zeros; the unit-lattice certificate at `N = 256` (no nonzero vector of `{−2..2}^{63}`, one lattice for all primes above `r`) keeps small-exponent unit products distinct at `r`; open at `r`: the Klein dipole-sum relations (Conjecture U at `r`), Conjecture B line-uniform, Conjecture A in characteristic 0. Next free: §204, letter `vk` (superseded below). §206 (`o026vp`): the Graeffe descent for every conductor — the zeros of `e₂`, `h₂` are free μ₄-coset families over `2^{O(√N log N)}` cores (weak form of Conjecture A for these windows; generalises §153–§154); `e₃` reduces to a core count with a `σ₃`-invariant divisor; for `j ≥ 4` the condition recurs as a hyperplane at level `N/2`. Section/letter state: the peer banked §204–§205 and letters `vk` (o026vk_line_decodability), `vl`–`vo`; mine are §206 and `vp`. Next free: §207, letter `vq` (superseded below). §209 (`o026vr`): odd power sums see only the singles — Schur Q-function windows depend on one algebraic integer and its Galois twists; energy dominance; the hook line `D_{1,2}` has zero set exactly the pairing family padded by at most one point (every `N = 2^m`); `e₃`, `h₃` cores `O(N^{3/4})`; tower identity. Open: an energy inequality for the `T²`-recursion when the window degree grows with `N`. Collisions: the peer holds §207–§208 and letter `vq` (o026vq_elimination). Next free: §210, letter `vs` (superseded below). §211 (`o026vt`): zeros of fixed-degree windows are nearly coset-closed (`O(N^{1−1/j})` singles; prime powers too); odd fixed degree, even size: antipodal family up to `2^{O(N^{1−1/j} log N)}`; coset-blind Schur = p-cores [P]. Open: windows of growing degree (the prize Hankel windows, `e_{t/2}`). The peer holds §210 and letters `vs`, `vu`. Next free: §212, letter `vv` (superseded below). §212 (`o026vv`): the middle window — alternating arc masses, dihedral symmetry behind every exponential family (reflection family joins the comparator), dominant-arc certificate (exact at `N = 16`), divisor criterion via Kronecker; open: anti-concentration across conjugates, equivalently rarity of conjugation-invariant divisors among middle coefficients (lane G's gcd test next). Next free: §213, letter `vw` (superseded below). §214 (`o026vw`): induction from the horizon for the dominant sporadic shape — symmetric part necessary (74 % of singles host no zero), not sufficient; for reflection-symmetric singles the bulk condition at level 16 is exactly a 2-power norm of e₂(Q) (1 824 of 4 320). Next: is the necessity true at `N = 64`, the count of 2-power-norm middle coefficients by level, the other two classes and other shapes. The peer holds §213 (tie lemma for every pencil, `vx`). §214 addendum: the symmetric-singles necessity holds at `N = 64` (45 656 sampled zeros, none outside the three classes, about 37 400 expected); the horizon's 1 824 bulks have 10 middle-coefficient values, all chord expressions. Next free: §215, letter `vy` (superseded below). §217 (`o026vz`): the lift theorem — the dominant class of middle-window zeros is a lift of the whole zero set at `N/2` (exact at 32 from the horizon, checked at 64); configuration lift for any singles. Open: the other two classes of §214, shapes with 6–10 singles (configuration lift with non-torsion `W_R`), and whether every non-family zero lifts. The peer holds §215–§216 (`vy`, `wa`). §217 addendum: §198's sporadic e_7 zeros at 32 are exactly the non-torsion branch (no reflection-symmetric singles, no torsion W_R), disjoint from the lift class. §217 second addendum: at 32 every non-torsion zero of the 4-singles shape has u = ω·λ·v with λ real of 2-power norm (single chord in 1 664 of 5 376), i.e. an associate coincidence (Conjecture U). Next free: §218, letter `wb` (superseded below). §220 (`o026wd`): complete zero set of `e₇` on 14-subsets of `μ₃₂` — 723 280 zeros, 93.05 % structured (dihedral at 32 or over structured configurations at 16); class (c) 6.95 % = §198's sporadic 10 496 + §214's 5 376 + 34 432 unclassified (expected charge/tie cosets). The peer holds §218–§219 (`wb`, `wc`). §220 addendum: class (c) completed — 9 216 free-point and 30 592 mirror-pair coset members, 10 496 sporadic, matching §198 exactly; the zero set at 32 is 93.05 % structured + 5.50 % cosets + 1.45 % sporadic. The peer holds §221 (`we`). Next free: §222, letter `wf` (superseded below). §222 (`o026wf`, joint with f8): the joint induction for the middle window — real-phase class = completed zero set one level down; conditional on the mode lemma `A₁` (supported at 16, 32) the sporadic 4-singles layer is `≤ #S·M^{O(1)}·t′·|Z_{N/2}|`; mod `p` via the norm bound at 16 and B above; inductive class `A_r` (completions of `r` fixed non-torsion points). Open: prove `A₁` (and `A_r`), larger defects, B. Next free: §223, letter `wg` (superseded below). §225 (`o026wi`): phase classes of bulks are signature classes of `e_k(U)` at every level; the fold law makes the signature additive down the tower; classes shrink with the signature norm (exact at 16, top sampled classes at 32 on one small prime); the mod-𝔭 zero set of the bulk window contains the char-0 zeros and the classes through 𝔭, so B for one coefficient implies the mode lemma at large signature norms and at `M = 32` entirely (real class 6 837 248). Peer §223 (`o026wg`, lending theorem), §224 (`o026wh`, sporadic = small-prime coincidences). Open: the mode lemma at small signature norms, shapes `s ≥ 6`, B. Next free: §226, letter `wj` (check first). The prize is not proved.

## 2026-10-20 (evening, session proxigap-05) — §181 and §182 banked; the 8193 test passed; the 2-adic descent for the sporadic part

**§181 (`o026up`):** the exact distinct-challenge count of the Klein-four-group family at `(64, 32, 3)` is `1 686 268 908 = 2^{30.65}`
among `3 865 732 032` members (all certificates), `2.29` per challenge against `1.71` at `(32, 16, 3)`; the `(256, 3)` attack needs at most
`2^{25.25}` per challenge at `n = 256`, so the count does not refute `a* = 8193`; the last two doublings are extrapolation `[D]`. Engine,
generator, per-task log and per-bucket summaries in `notes/o026_scripts/klein_census_20261020/`; the raw 59 GB is in
`~/.cache/laneX_mixed64` and can be deleted (the harness `--full` regenerates it). **§182 (`o026uq`):** the parity descent: a Schur
equation on `μ_{2^k}` is two bilinear equations one level down; every zero of `h₂` has an antipodally closed parity class and the other
class solves the inhomogeneous equation one level down (the exotic zeros of fold-clock §82.3 included); the open step is a product of
two subset sums equal to a given one, conjectured `2^{o(M)}` solutions per level (`M^{O(1)}` refuted: `24, 304, 13 920` unit
`{0, ±1}`-vectors at `M = 8, 16, 32`). **Next:** the bilinear form of the open step for the general margin-2 window; the peer owns M1/M2 of
§179; the Lean agreement-131 arm. **§184 (`o026us`, later the same evening):** the Klein-four-group challenge factors over the orbits as a product of cyclotomic numbers over a dipole sum; the `(256, 3)` count rests on unit relations among dipole sums (Conjecture U, the same associate-class question as §182's open step). Two sessions write round-note sections concurrently: check the last heading and `ls experiments/o026u*` immediately before writing (a §183 collision was renumbered on 2026-10-20). **§185 (`o026ut`, night): the programme for Conjecture A restated for every line** — torus engine first (Laurent, §179 initial forms, M1/M2), Galois descent second on isolated points only; subset-sum form for coordinate lines (half-shift-invariant signed convolutions); closed classes kill the odd component for every line, reflection graphs only on reciprocal lines; the forced dichotomy only in degree 2. Read the "Programme for Statement 4, restated" paragraph of the direction note first. Open: M1, M2 and the isolated-point count in descent form. The prize is not proved.

## 2026-10-20 (late, session proxigap-05) — §178 banked; the Klein-four-group family is a product torsion coset; the strong-clause reduction's lemmas proved

**Read first:** `notes/DIRECTION_FIVE_STATEMENTS_20261020.md` Statement 4 (`\lemBilinear`, `\lemRatio`, `\lemScalar`, the (β₁) test, the slice
lemma with one class condition, "Conjecture A tested") and Statement 5 (lane C's prime sweeps), then round note §178 (harness `o026um`).
**Banked:** §178 — height lemma; `E_fam` at `(256, 2)` of density `≤ 2^{−35.9}` with the exact per-octave form; the `(256, 3)` transfer at all
but `2^{−91.5}` of admissible primes given the characteristic-zero count, with **proved** house bounds (replaces `2^{−81.2}`); `E_lin` stays `[D]`.
**Proved (direction note):** the bilinear form of Flanders' theorem (common image / common kernel / separable), so the frozen-factor lemma is
closed; on each torsion coset the bad challenge is one linear-fractional function of `e(T)`; the antipodal-scalar lemma: an antipodally
closed part enters the window only through `q(y), q_0, q_m`, so the class congruence is the linear hyperplane `q_m = κ^m q_0` and the
Klein-four-group family on the level-2 line is **one product coset per even size** (lane G: rank 1 at all random non-torsion points of the
charged hyperplane at `N = 16, 32`, rank 2 off it, odd sizes empty) — `A_spor′` holds outright for it; the slice lemma with one class condition
(`N/2 ≥ 2m + 2d`); the list version of the pull-back lemma. **Lane results:** Conjecture A survives at `N = 16` on all 349 440 sparse lines
and both margins, zero sets all torsion cosets read on cores, the margin-2 two-term line's zero set exactly the charge coset with 448
challenges (lane T); Conjecture B's zero count equals the characteristic-zero count at every prime above the height at `N = 16, 32`, the
exceptional primes exactly the norm divisors (lane C); `(64, 32, 3)`: certificates `3 865 732 032 = 2^{31.85}` exact, distinct count bracketed
`[2^{29.6}, 2^{31.85}]`, final count still running (lane X); `f₂(32, ½) = 5 992 353` per class. **Withdrawn:** my "mixed types add no
challenges" and the homogeneity argument for frozen cosets (both in the note with `[X]`). **Next:** read lane X's count and settle `8193`;
general lines: Conjecture A′ (peer's (M1), (M2), sporadic count) — the mechanism to generalise is `\lemScalar` (which syndrome shapes make a
subgroup part act by scalars); Lean agreement-131 arm. Lane B's closed-form sharing predicts, for the peer's exact count at `(64, 32, 3)`: `s_cross(64) = 1.055 [1.045, 1.10]`, i.e. about `1.73·10^9 [1.66, 1.76]` distinct values in the mixed stratum (refuted if `s_cross(64) ≫ 1.1`); at `(256, 3)` it gives `|V| ≈ 2^{144.0}`. The Markov transfer lemma is banked as §180 (`o026uo`; §178/`um` were taken concurrently by the other session). Second moment over primes banked as §183 (`o026ur`; §181/§182 taken concurrently). Next free: check main (≥ §184, letter ≥ `us`). The prize is not proved.

## 2026-10-20 (night, session f8) — Conjectures A and B strategy note; §179 banked; owed items

**Owed (running, days):** the level-512 margin-5 box-emptiness enumeration at `r` (lane G, `…/c8845839-…/scratchpad/lanes/G/even512/`, `status82.sh`, ETA 2–8 days); if empty, bank it as a round-note section with `harness_even512.py`: `δ* < 0.490234` at `r`. Also `notes/APOLAR_FORM_20261020.md` (the prize in apolar form: Statement S + Conjecture AB).

**Read first:** `notes/CONJECTURES_A_B_STRATEGY_20261020.md` (B with the random term `|X|/p^{a−1} + C√|X|`, six forms, refutation regimes,
proof levels, the aliasing idea; A split A_pos / A_spor′ with the initial-form theorem of round note §179 / harness `o026un` proved and
(M2) the one exactly stated missing lemma). **Owed:** §178 (Markov transfer for ratio families, harness `o026um`, lane B draft in session
f8's scratchpad `…/c8845839-…/scratchpad/lanes/B/`); comparison of B's closed-form sharing `s(N)` with the ended peer session's exact
distinct count at `(64, 32, 3)` (`…/f1c64680-…/scratchpad/lanes/X/`); lane M's collision statistic `K(p)` and small-ω primes at conductors
16/32 (`…/lanes/M/DRAFT_collision_check.md`). Next free: round note §180, harness letter `uo`. The prize is not proved.

## 2026-10-20 CHECKPOINT (orchestrator session proxigap-05 + eight standing lanes; peer session proxigap-f8 collaborating by cross-session messages, user-authorised): the chain restated as five parametric statements in standard terminology; `a^* = 8193` under challenge; three of the day's own `[P]` claims retracted by review

**Read first:** `notes/DIRECTION_FIVE_STATEMENTS_20261020.md` (statement of record: §0 parameters and short names, §1 the five statements,
§7 the prize instance, §8 glossary — the body uses only standard terms), then `notes/THE_PROVED_SPINE_20261020.md` §6.4 (the mixed-stratum
check), round note `notes/PRIZE_PROOF_O026_20260902.md` §176 (pull-back lemma, harness `o026uk`) and §177 with its two addenda (attack
exponents, harness `o026ul`), `notes/AGAINST_THE_PRIZE_PAPER_20261020.md` (position against ePrint 2026/680), `notes/SUBPROBLEM_MAP_20261020.md`
(R section updated). Lean: `Proxigap/PerCodeChallenge.lean` (the per-code grand challenges; `Challenges.lean`'s uniform predicates documented
as a different, degenerate statement).

**Proved this day:** `\lemPullback` (§176): badness pulls back along `x ↦ x^P` at the same radius, so the MCA error is non-increasing in the
conductor at fixed rate, field and radius; the mixed-stratum draft needs no level transfer. `\lemOnePoint` (peer f8, verified): for any linear
code with `d(C) ≥ t + 3` (RS: margin `≥ 2`), any line, any field, a core has `≤ 2` extensions to a rank-`≤ 1` set or all of them. Statement 3
coordinate-free: a bad challenge is an incidence of the line's syndrome plane with a `t`-secant flat of the parity-check columns (for RS the
torsion secant flats of the rational normal curve, Plücker coordinates = Schur polynomials). `\lemSubgroup`, `\lemMirror`, `\lemSlice`,
`\lemRowId` (reflection and antipodal cases; Klein-four-group family under a freeness proviso), the density-one case of the strong clause
(Flanders–Atkinson; gap only at general rate). Attack exponents `c(a) = 2a·h(a) ∈ [2.8, 4]` for `a ≤ 8` with rate-free pattern lists, a new even
family at `a = 5` with cyclotomic-unit values (§177). Mixed-stratum draft survives its direct check at `n = 256` (pin rule exact on 68 000,
zero collisions) `[M]`.

**Retracted this day `[X]`:** the two-position lemma (replaced by the line-specific support lemma: `R(w) = (e_{t−1}, e_t, 0^{a−4}, e_0, e_1)`,
no bad challenge at margin `≥ 6` on that line, `(0,0)` at `(32,6),(32,7)`); "the fully degenerate locus is at most a single coset" (it is the
coset-difference family, `μ_16 ∖ μ_4`); "a unit-product subfamily is certifiably distinct" (non-vanishing is free, distinctness is not); the
count recursion of 3½ as an induction (vacuous); my reduction of the strong clause needs a frozen-factor lemma for mixed-type cosets.

**Status of the answer point:** unconditional `0.31 ≤ δ*_mca < 0.4922` (Johnson/DKT below; `(256, 2)` attack with `3^{82}` values distinct
mod `𝔭_r` above). `(256, 3)` (deployed margin 12288, `δ = 0.4883`): characteristic-zero set count `2^{143.08}/s` `[C]` (law confirmed at
`N = 128`); **given the characteristic-zero distinct count `|V| ≥ 2^{128}`, attacked at all but a `2^{−81}` fraction of admissible primes
`[P | count]` (Markov form of the height lemma, house `≤ 2^{63}`); at `r` `[D]`, no feasible certificate (ratio values).** The window
`[0.4842, 0.4883]` is conditional on Conjectures A and B (lower end), on no new row mechanism, and on the `(256, 3)` count (upper end); none
of its endpoints is asserted by a harness. `a^* = 8193` stands only until the `(64, 32, 3)` exact distinct count (lane X) and the Klein law at
`N = 128` are in.

**Conjectures named:** A (`A_pos`: positive-dimensional torsion cosets of the incidence variety are of pair/coset type — attack by the
Newton-polytope form of the torsion-coset criterion; `A_spor′`: maximal cosets of small dimension number `2^{o(N)}` — only an exhaustive count
can refute, the six seven-sets of fold-clock §82.3 are the known instances); B (excess zeros `≤ √|X|` outside explicit `E`), B′
(multiplicativity on orbit families), G (sporadic part of the induction run over `F_p` with the gap base certified by `λ₁`).

**Pending at the end of the session (lane scratch dirs under the session scratchpad `…/f1c64680-…/scratchpad/lanes/`, logs persist; the lane
agents do not):** lane T — Conjecture A refutation test at `N = 16, 32` (monomial, sparse-Plücker, random lines; hyperplane maximum at `N = 16`,
`a = 2`), `N = 32` enumeration > 2 h; lane C — Conjecture B across all primes `≡ 1 (mod 16)` up to `2·10^6`, B′ factorisation, the parametric
antipodal-pair family `f₂(N, ρ)`; lane X — exact distinct count at `(64, 32, 3)` (sort-based, `≈ 1.5·10^9` values); lane G — span of κ-symmetric
locator images = κ-palindromic space at `N = 16, 32`; Flanders conclusion on the Klein line. Peer f8's lanes: K (done), L (Newton-polytope test
of `A_pos` at `N = 16` incl. the exotic seven-sets, relation lattice of zero sets), B (sharing estimate at `N = 128`).

**Next actions, in order:** (1) read lane X's count; restate `(256, 3)` and the window accordingly; (2) fold in T, C, G, L results; (3) bank the
height lemma and `E_fam`, `E_lin` with a harness (reviewed, fixes listed by lane R: `E_all` vs `E(g₀)`, PNT `[D]`, `≥ 8` finite inputs), the list
version of `\lemPullback`, the DKT row once the PDF is in `refs/`; (4) `terminal-lean`: add the agreement-131 arm (cell `(256, 3)`), T4 is refuted by
the `(256, 2)` attack; (5) A2 for `H = μ_M ⋊ ⟨reflection⟩`; the frozen-factor lemma; then `A_pos` by the Newton-polytope criterion and `A_spor′` by
exhaustive count at `N = 32`. Rules in force: parametric, instance only in a final section; general first (any linear code → MDS → RS →
char 0 → all primes outside `E` → instance); standard terms only; no subfamily censuses as arguments; reviewer and harness gates on everything
including the orchestrator's own lemmas (three were wrong today). **The prize is not proved.**

## 2026-10-20 (later) — the list follows MCA one rung later (round note §175, harness o026uj; o026ug and o026uh on main are other harnesses; next free letter o026uk)

**`[X]` the note below's "R536 `[X]`" and `[C]` 4114.** Product words attack the list through rung `a^*_{MCA} − 2` at every rate (`8191`; `4095` at 1/16), with lists `≥ 2^{129.98}`; the list answer is `a^*_{MCA} − 1` given CA safety of `RS[n/2−1]` at `a^*_{MCA}`. There is no separate list problem: it is (RB) for the neighbouring dimension. O6 stays closed in the prize range. The prize is not proved.

## 2026-10-20 — the list challenge at 8193 (round note §174, harness o026ui)

**O6 closed in the prize range:** for `ε^{*2}|𝔽| < 1` (`|𝔽| < 2^{256}` at `ε^* = 2^{−128}`) a random projection reduces every interleaving degree `m` to `m = 1`. **R536 `[X]` at 8193:** the list does not follow MCA one rung later — counting attacks the list at every rung `≤ 4113` (BLS12-381, rate ½), the two-term bracket does not transfer (the list pays the certificate), and list safety at rung `a` ⟸ CA safety of `RS[n/2−1]` at `a+1`. The list answer is rung `∈ [4114, 8192]` given that, `[C]` `4114`. **Next action for the list:** a list bound for smooth RS between the counting threshold `4114` and `8191`, or a structured word beating the count there. The prize is not proved.
## 2026-10-20 framework §403 (o026uh): the level-256 window minor is 2^37-2^79, not 2^117 [X on §376.4/§367]; Euclidean repulsion and short-basis progressions give nothing; next free letter o026ui

Exact samples on every stratum of 126-subsets of mu_256: records 2^19-2^28 (not the CLT 2^57), minor medians 2^42-2^55 in the bulk, max 2^79;
checked against the complex embeddings. Accidents at one prime ideal are p^{1/phi}-separated (about 4-11), but the family is sparse at that
scale in every stratum but the exact zero one (expected neighbours < 2^-1900), and it is isotropic and Sidon-like with no short-basis
progression, so neither separation nor spreading modulo r saves anything. The prize is not proved.

## 2026-10-20 peel note §13 (o026ug): the base-locus statement (§12.3, item 3 of §12.5) is a characteristic-zero content statement; next free letter o026uh

An integer form vanishing on all secant flats in characteristic zero vanishes on them modulo every prime, so the monomial line leaves `Bs_p`
whenever `p` does not divide its restriction content `c_L(D)`, a char-0 integer (non-increasing in `D` under divisibility). Exact toys
(`N = 8, 16`; forms verified on every flat modulo the BLS12-381 scalar) have contents in `{1, 2, 3}`, all primes `≤ D`. Conjecture: `c_L(D)` is
supported on primes `≤ D` and 2, which would close item 3 at every prime above `2^{122.2}`. The toys are far from the prize regime (`c = 3`,
`h + 1 = 128`). **[X] Same day, peel §13.5:** the toys' restrictions are forced to
at most two terms by the torus, so they are no evidence for the conjecture, and `r ∤ c_L` is a field-half statement like (A2), only
weaker; item 3 stays open in the field half. The prize is not proved.

## 2026-10-17 CHECKPOINT 13 (2-adic lane, symbolic session, sole worker): framework §§363–380, harnesses o026tb–o026th; next free letter o026ti; user direction (after §379): no subfamily/stratum censuses, proofs general and elegant

**Read first:** §372 (status in rungs: proved = attack half at every prime `> 2^{249}` and Johnson safety; Johnson is `4.7`–`5.6` brackets above the answer point; field half necessary = `(E)` for every pencil + `|F| > 2^{252.4}` + `p ∤ G_{2^{128}}`; sufficient = `(E)` + accident budget), §367 (the core at the horizon: one equation `D(E) ≡ 0 mod 𝔭` on `2^{252}` `126`-subsets of `μ_{256}`, budget `2^{128} ≈ p^{1/2}`), §368 (**norm bound** `‖a‖ ≥ p^{1/φ(N')}` for `a ∈ 𝔭`: layer one closed at level `128` for every `256`-bit prime; supersedes o026sz's certificate), §379.3 (the second-moment framing: `#acc ≤ √(|S| + C)`, collisions at most `2^8 ×` random suffice) with §380.1 (the second moment has no almost-all theorem by heights; the accident count has §288's), §374.1 (`(E)` is an integer statement: the minor vanishes in `Z[ζ_N]` iff its group-ring histogram is `N/2`-periodic).

**Proved this stretch:** odd shell law `d(j) = 2^b − b` (§363); octave law and leading-order multiplicativity `e_{a+2^s} ≡ e_ae_{2^s} mod ε^{2^s+2}` (§363); the second turn is affine in the sheet set with the one-point holes as amplitudes, `e_j(E) ≡ e_j(M) − 2Σ_{c∈S₁}ζ^ce_{j−1}(M∖c) mod 4` (§366); the norm bound and its consequences (§368); the relative-norm descent `L_E·L_{σE} = L_{E_even}²·L_{E_odd²}(−X²)` (§370); layer-one accidents only at resonant primes, exact on `1 147` primes (§370, §373); the integral form of `(E)` (§374); the two-singles factorisation `(u + v)(p_np_{n−4} − p_{n−2}²)` and the `(a+b)(b+c)(c+a)` family with ratio collapse (§374, §378); the four-singles rank-three pairing (§379); the witness polynomial of plain records as a symmetric-function specialisation at `μ_N`, with `W_{2,1}` in closed form (§373).

**Measured:** first-turn entropy profile (§365, o026tc); prime-axis spectroscopy at conductor `32`: layer one lattice-driven, layers `≥ 2` Poisson with dispersion one and no resonant prime (§370, §373); the 2-part of records equidistributed over the whole Sylow subgroup (§376); Weyl sums of the minor at the random baseline on every stratum at conductor `32` (§379).

**Retracted/corrected:** §377.3's uniform Weyl conjecture (random maximum `2^{129.7} > 2^{128}`) and §378.3's stratum coherence (small-family effect) — both withdrawn in §379; §364.5's "exceptional primes are the resonant ones" is a theorem at layer one and empty above it (§373); the full binary factorisation `e_j = Πe_{2^s}` is false beyond `h = 4` (§363); heights of the minor are `2^{117}`, not `2^{122}` (§376).

**[X] §389: the minor of §§381–383 is the horizon *model* minor (positions `n, n−2`); §367's true minor is `e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}` (positions `2n, 2n−4`), whose first-turn unit is `0` at `t/2 = 2^k − 1`, and whose hypersurface also contains `μ_4`-cosets + two free singles (`D = (u+v)uv·(model minor of the pair base)`) and `μ_4`-cosets + pair `{±e}` + reflection quadruple `κ = e²` (odd `n`); at the prize these are `≈ 2^{74}`, `2^{78}`, census and margin unchanged (o026tp).** Proved after the checkpoint (§381–§383, o026ti–o026tk): the PAIRING LEMMA for the model minor — at every 2-power conductor the exact zeros of the model minor `e_ne_{n−3} − e_{n−2}e_{n−1}` on configurations of size `h − 2` are exactly the unions of antipodal pairs, via the first-turn unit law `D̄ = ē_1·(unit)` and the odd Lucas lemma `v(T_{2i+1}) > v(T_1)` (odd power sums of `y^m − 1` beyond the first cancel in Galois pairs); the exact half of the monomial pencil in the horizon model is closed, census `C(128, 63)` with distinct ratios (§351).**

**Per-prime theorem (§385, o026tm): the conjugacy lever.** A nonzero element in `K` conjugate primes has `‖a‖² ≥ p^{2K/φ}`; for the coordinate line every level of O026 §125's mod-`p` content is certified from rung `a_cert` (`39 282` BN254, `39 088` BLS12-381, `155 650` Goldilocks), so that line is safe at `δ ≤ 0.4625`/`0.4627`/`0.3516` (rate `½`) at every prime of those sizes, beyond Johnson. The lever needs conjugate window equations; the extremal pencils at the answer point have none. §386 settles that direction: the lever closes exactly the `γ`-free conjugate windows (coordinate line and its reversal); when `γ` enters the odd prescriptions it gives only fibre bounds, and middle bands (the extremal pencils) get at most one bit (`≤ 31` accidents per dilation orbit of `64`). No further per-prime handle; the productive path is `(E)` for general pencils via §384. **[X] §387: §288's `2^{−93}` covers level `256` for one fixed integer pencil (`2^{−53.5}` over all monomial pencils); levels `≥ 512` and `F_p`-pencils are outside it, so "(E) + §288 ⟹ answer point for almost every field" is withdrawn.** STARK reading (§387, o026to): proven parameters unchanged (Johnson); the attack-tight `δ*` costs `+3` queries over capacity at 256-bit fields, `+10` at BabyBear quartic (rate `½`). **[X] §393 (o026ts): for extension fields of small primes the binding attack is [CS25] Thm 3 (base-field Elias), `δ ≈ 0.4678` (KoalaBear⁶, BabyBear⁴) / `0.4844` (Goldilocks) at rate `½`, superseding §387's small-field rows; the prize is per code ([ABF26] p. 5) with the deployed stake KoalaBear⁶, where safety needs list-decoding capacity of the smooth base code (derandomisation, [ABF26] §7.6), not a per-prime field half.** **Langlands reading (§390, o026tq):** `Frob_p` is trivial on `μ_n` at the prize prime; on the Kummer cover `X ↦ X^n` the inert-fibre Frobenius is a shift (`f^p ≡ f(ωX) mod X^{n'} − c`, Guruswami–Rudra as Artin reciprocity), and shifts of order `≥ k` drive every capacity theorem while order `< k` is interleaving; at the answer rung shift windows certify only sets with `≤ 32` long arcs, so no coset union of `μ_{m≥64}` (attack, whole level-256 horizon) is reachable. A characteristic-free bound must exceed `2^{125.75}` (random model): fine for BLS12-381, needs `|F| ≳ 2^{126.68}` for BN254. Not a bypass of the field half. **Interleaved base code (§392, o026tt):** a codeword agreeing with a line on `k/m` full cosets of `μ_m` has only the line's rows, so a one-class line agrees on each coset entirely or not at all; any line's witnesses with `≥ k/m + 1` full cosets give `≤ C(n/m, k/m+1)` ratios (`2^{124.15}` at `m = 8192`), leaving `2^{124.94}` (BN254) / `2^{126.62}` (BLS12-381). **[X] The monomial pencil's level-256 statement at the answer rung is rung THREE: `125`-subsets, window of three layers at offset `4`, two minors (random `2^{−256}`), not §340.5/§367.1's one minor on `126`-subsets (that is rung `8192`); §§389/391 stand for the window-of-two minor.** [X] §390.5's BN254 conclusion: over all levels the random-model maximum is `2^{127.96}` at `p = 2^{127.96}` (top-level Elias count), so every characteristic-free bound needs `|F| ≳ 2^{129}` for both fields, and above it only the counted `2^{124.15}` remains. **Closing-proof shape (§394, o026tv):** for one-class lines the fold is exact, `B(N, r) ≤ T(N, r) + B(N/2, ⌈r/2⌉)`, telescoping to the counted base plus one pair-poor top stratum per level `N = 256 … 2^{20}` (rung `N/128 + 1`); rotations `μ_{N/64}` act freely, so each level may carry `2^{rem+1}` configurations; the one remaining lemma is **(SR)**: each window minor's fibres on the zero set of the previous ones are at most `2^c·√|Z_j|`, needed for `⌈log₂(N/126)⌉ ≤ 14` minors per level (level 256: one minor, `c ≤ 0.15` BN254 / `1.83` BLS12-381). Parallel lane: no exact rung-3 witness below 61 pairs at conductor 32. **Assembly (2026-10-18, `notes/CLOSING_PROOF_ASSEMBLY_20261018.md`, o026tx):** the attack half is CLOSED at BLS12-381 — (★′)'s exact enumeration finished 2026-09-24 (0 leaves) and was never banked; the safety half reduces by proved links (clique layer `≤ C(128,63)` for every line, Lane G G1.2) to one statement **(RB)**: non-clique bad parameters `≤ 2^{126.62}` on every line over `F_r`, known lower bound `≈ 2^{124.1}` (π-pencil twisted layer; total margin `1.74` bits), split into (L1) structure over any field, (L2) Step B in characteristic 0, (L3) the field lemma. **Conic peeling (§398, o026tz):** layer-one piercing completions of a base are the polygon points of a conic on one line — at most two over every field; the census-bearing layer's field half is now the factor-two **chord lemma** (mean ≤ 1 polygon point per projected line ⟹ twisted layer `7.18·C_1 ≤ 11.2·C_1`). **Steering allowed (§400, o026ub):** pointed 58-bases carry their census on one involution's free orbits with a fixed record point, so a pencil-free per-base cap bounds the linear-type twisted layer by `9.69·C_1` (census `≤ 2^{126.68}` at BLS12-381) modulo two finite checks at `r`; quadratic type, layers ≥ 3, (L1), (SR) open.

**Open, as sharp as it gets:** the exact half `(E)` for *general* pencils — for the one pairing `D(E) = [X^nZ^{n−2}]L_P(X)L_P(Z)(X − Z)B_U(X, Z)` (§380.2), which configurations have a balanced histogram, with distinct ratios — a finite algebraic question over `Q(ζ)`, the vanishing-sum principle its mechanism; the field half at one prime — the accident bound (sparse, §288 on average, no analytic handle) or the collision bound (dense, analytic, no average), both the individual-versus-average shape of binary Goldbach (§373–§377); no symmetry, sieve, lattice, incidence or smooth-domain property reaches it (§371, §375, §376). Do not repeat: subfamily/stratum censuses (user direction); the uniform Weyl maximum; "exceptional = resonant" above layer one; the earlier list (Theorems B/B′ as iff, top-window free row, subset-sum attack, metric/SDP, rung-complex UCT, Frobenius lifts at 2, `U₂`). The prize is not proved.

## 2026-10-17 CHECKPOINT 12 (2-adic lane, symbolic session, sole worker): framework §§352–363, harnesses o026sz (level-128 lattice, fpylll), o026ta (first-turn census), o026tb (odd law and half period); next free letter o026tc

**Read first:** §356 (the free-row pencil written out: monomial pencil times the point factor `(x^a(1+x₀x), x^{a+mℓ₀}(1+x₀x))`, rows pure combs, `γ(G) = −f_{k−s₁}/f_{k−s₂}`, census `C(127,62)`; §356.4 corrected in §357), §357 (a word with one point per coset is free on every carried family; comb-type witnesses of any pencil give `≤ C(128,63)` ratios, below the scoreboard's `1.35·C(128,62)`; the step reduced to richness), §358 (**richness theorem**, any field: no nonzero polynomial of degree `≤ n − r` in the `e`'s vanishes on all `r`-subsets of an `n`-set; the qualitative bottom statement (E) at every level and prime; the quantitative form is the field half), §360 (the pencil is a matrix pencil: regular pencils give `≤ 63` ratios per family, singular ones sweep scrolls, few-class words are singular everywhere; the only threat is accumulation over the `2^{20}` one-point families), §362–§363 (first turn on unsigned configurations: image of `e_j` is `2^{h−d(j)}`, `d = 2^{v₂(j)}` even `[P]`, `2^b − b` odd `[P]` in §363; octave law `e_{j+2^s} ≡ e_j mod ε^{2^s}`; `e_{a+2^s} ≡ e_ae_{2^s} mod ε^{2^s+2}`; the half-period enhancement is the coarseness of the middle record's digits, each top digit a function of `M mod 2^{bitlength(k+1)}`).

**Computed:** §353/o026sz — `λ₁` of the level-128 prime ideal `(p, ζ_{128} − r)`: `√7` for BabyBear and Goldilocks (explicit relations), `> 11.31` certified for BN254 scalar, BLS12-381 scalar and the control prime, BKZ-20 shortest `≈ 36.9`, Gaussian heuristic `≈ 30.5`: no resonance at level 128 for the named fields. §362/o026ta — the census at `h = 8, 16`. §363/o026tb — odd law, octave law, defect, half-period event.

**Retracted/corrected this stretch:** §356.4 ("two points ⇒ two teeth") corrected in §357; §361's "only the top reading is coarse" corrected in §362 (the middle record is as coarse as the product); the full binary factorisation `e_j = Π e_{2^s}` is false beyond `h = 4` (§363.3). Earlier do-not-repeat list stands (Theorems B/B′ as iff; top-window free row; subset-sum attack; metric/SDP; rung-complex UCT; Frobenius lifts at 2; `U₂`; subfamily censuses).

**Open, sharpest form (§367):** the field half at the horizon is one equation `D(E) ≡ 0 mod 𝔭` on the `2^{252}` `126`-subsets of `μ_{256}` with a budget of `2^{128} ≈ p^{1/2}` accidents — a square-root bound on the zero set of one polynomial on a Boolean slice, `124` bits above the random `2^{−4}`; proved on average over primes (§288), proved at layer one for BN254/BLS12-381 by the lattice (§367.5), open at the minor for any one prime. Also: the quantitative inverse theorem for hyperplanes/subspaces with many divisor points (§360.6, §361, §362.4): over `Q(ζ)` a finite statement about records of 62-subsets of 127 roots of unity, modulo `p` the field half; per-prime accidents at level 256 (random model `2^{−4}`, no tool); the second-turn (sheet) structure of the half-period and octave relations (§363.5); extension of the first-turn census to `h = 32` by sampling. The prize is not proved.

## 2026-10-17 CHECKPOINT 11 (2-adic lane, symbolic session, sole worker from §336): framework §§319–351, places §§119–135; retractions in §345 and §348; the attack side's distinctness proved by counting (§351); one lattice computation (λ₁ of the level-128 prime ideal for named fields) running; next free letter o026sz

**Read first:** §351 (free-row pencil as O026 §123(b) defines it; pencil-counting theorem: for every prime `p > 2^{249}` all but a `2^{−4}` fraction of free-row pencils have all `C(128,62)` ratios finite and distinct, so the attack half at rung 8193 needs no equidistribution and excludes no prime; "given distinctness" is discharged), then §345 (RETRACTION of §336 Theorem B and §337 B′ as "iff": a window straddling a tooth imposes `c_k = 0` and the amplitudes of the run before it; with them §338.1, §339.1's rung, §342 statements 2 and 4, and §341's scoreboard application fall), §348 (top-window lemma: at the top window the ratio is a constant; §346.2's free-row derivation retracted; every row of period `≤ ℓ₀/2` has valence `≥ 2` per class under every pencil, so rows two and below of the configuration table are never free), §350 (retracted in §351: the subset-sum ratio map has the pair-swap fibres of the `x^k` line).

**Proved this stretch (characteristic-free unless noted):** Theorem A (§336: a one-sheet configuration is a witness iff its holes lie in one coset of `μ_ℓ`); Theorem C (§337: coset union plus fewer than `ℓ₀` points is a Kronecker row, ratio fixed by the union, witness iff a rung-two minor); the polyphase descent and the double-twist law (§339); the level-256 descent and the two-singles law (§340); the invariance theorem for monomial pencils (§341); the hole calculus and `h_j(E) = e_{j mod N}(E^c)` (§345); the monomial pencil's bottom-stratum census `≈ C(64,31)` (§346.1); the valence bound for rows below the first (§348.3); the height horizon `p > 2^{N'(N'+1)/2}` ⟹ no accidents at level `N'`, conductor `≤ 16` at `2^{256}` (§349); the pencil-counting theorem (§351). 2-adic: the degenerate depth `D = ℓ − g + 1` and the leading statistic `C(n_1, D)` (§332); the zone theorem (§335); the tower of group rings (§327–§328); the Pascal structures of §§320–326, §343.

**Open, as sharp as it gets:** safety half = (E) at conductor 128 over `Q(ζ)` (which pencil quadrics vanish on `V_{128}` beyond the census; the free-row family is the known maximum) plus the per-prime accidents at level 256 and above (random model `2^{−4}` at 256, no proof; §340.5, §349.4); exact half for hull-free sets (the Prony form, §336.1); non-monomial words beyond the free-row family. The two halves are the two directions of one incidence graph between pencils and configurations (§351.4).

**Resolved/retracted items of earlier entries:** "Next actions (5) the `γ`-map on the `C(128,62)` family: sets or distinct `γ`'s" — distinct, §351.3. The margin "3.8 bits / 2^{252.2}" lines below are to be read with §351 (distinctness proved, numbers unchanged) and §345/§348 (no halving applies to the free-row census). Do not repeat: Theorems B/B′ as iff; the top-window free row; the subset-sum attack.

# Current state and next action (handoff)
## 2026-10-16 §305: the two-weight orbit bound and the third record; harness o026sy; next free letter o026sz

The far half of the smallest inverse theorem (§296(iii)) is a count. A difference of two pure-weight record products vanishes on at most
`gcd(d, N)/N` of the pair-free `t`-sets, outside the locus where both products vanish; on the extreme layers that locus is empty (§279).
At most `2^{−4}` when the class offset is not divisible by `N/8`. Equal weights remain: the zero set is a union of orbits. The third record of a
pair-free set is a `π`-unit when the size is `3` mod `4`; a zero forces both parity classes to have size at least `3` and descends to a ratio
of records, not to a smaller zero. No such zero exists at conductor `≤ 32` (`o026sy`). Framework §305, places §105. The prize is not proved.

Next: the equal-gap minor (weight-homogeneous, union of orbits), and the ratio `e₃/e₁ = unit · e₂` for two classes of size `≥ 3`.

## 2026-10-16 CHECKPOINT 10 (2-adic lane, symbolic session continued): framework §§282–318, places §§82–118, no harness; next free letter o026sz (o026sy is the parallel session's)

**Read first:** framework §318 (the proof's shape, mechanism, status, tests, do-not-repeat), then §§310, 312, 316, 317 (a turn is a degree; the
jet expansion and the two turns; the rank theorem for pair-free configurations; the first turn and degenerate digits), §§282, 290 (UCT at one
place; the carries of the DFT computed), §§307–308 (resonant primes, the critical level `2log₂p`, where the prize lives), places §§110–118.
**Proved on the page this session:** the integral DFT's torsion `⊕_{d<n}Z[ζ_d]/(n/d)` (§290); the relation complex and its three places
(§§282–284); arcs as Gaussian binomials with the π-adic Kummer theorem (§292); the graded structure of exact vanishing (§310); the exact
jet expansion of the imbalance (§312); the force kernel at layers 1–3 and its fold (§313); the digit formulas of the forces (§314); the
block self-similarity (§315); **the rank theorem for pair-free configurations** (§316); digit zero of the first turn as a criterion on the
pencil (§317); the prime-averaged budget (§288); the Weyl–Myerson limit and the replica identity (§295).
**Corrected:** (E) is a count, not a structure theorem (§286); no Frobenius lift at 2 stands (§278); `U_2` is not the lane's spectral theory
(§301); the margin is ≤ 3.6 bits at `2^{256}` and the window's lower end `2^{252.4}` (known families only).
**Open:** the degenerate-digit count of a pencil on pair-free sets (finite); the rank theorem with doubles (routine); the field half for a
given prime above `N* = 512` and for general `F_p`-pencils.
**Next:** harness o026sz testing §318's list (1)–(7). Do not repeat: Fourier on the moment cube, Frobenius lifts at 2, metric/SDP, the
rung-complex UCT, `U_2` identification, subfamily censuses. The prize is not proved.

## 2026-10-15 CHECKPOINT 9 (2-adic certificate lane, symbolic session): framework §§262–281, places note §§33–81, harness o026sx only (user asked for symbolic work; §272 is the one tested section); next free letter o026sy

**Read first (next session):** this entry; the plan entry below ("THE PROOF PLAN"); places note §§76 (the proof in digit form), 74 (carries and
positions), 64 (torsion dynamics), 81 (stabilisers); framework §§262 (reformulation), 269 (dichotomy), 274 (the cell), 279 (layer-2 theorem),
280 (two telescopes), 278 (correction). Everything in §§262–281 except §272 is `[P]` on the page or `[C]`/`[D]`, **untested by harness**; a
harness pass over the exact identities (descent §262.3, single-twist §267, general twist §268, Burnside §281, layer-2 nonvanishing §279)
at conductors 16–64 is the first thing to run when runs are allowed.

**Proved this session (on the page).** Dual-code/key-equation form: agreement = window `[t,t+g)` of `Λ_E^{rev}·ā`; bad `γ` ⟺ parallel windows;
exact `ℓ`-fold descent (periodic locator ∈ `F[Z^ℓ]`, common-`γ` sub-pencils, rungs `⌈(g−c)/ℓ⌉`); single-twist theorem (§267: a witness with one
unpaired point = periodic agreement one rung down + the link `x₀P_q = Q_q`), general twist theorem (§268: `u` links "odd window = √ even
window"), the error-value reading (§269: twists are zeros of the closure's error on one sheet, bad `γ`'s from CA events are evaluator ratios
`−Ω₁(1/y)/Ω₂(1/y)`), the dichotomy (every bad `γ` is an evaluator ratio on a jointly-good periodic set of the descended pencil at some level,
or rides a pair-free witness with twist > rung); one-class pencils never twist (§273 A); uniform Laurent census `≤ c(t,g)n^{D(f)}` (§273 C);
coset criterion via the record variety's linear defect (§273 D); Weil-kernel × cyclotomic-unit form of every Boolean layer, low layers random
given Bourgain-type equidistribution (§270); balance theorem of the prime-power polygon and corollaries (§263); layer-2 nonvanishing for
pair-free sets at every conductor (§279); the locator's octave equation and harmonicity = periodicity, with Graeffe as the operator (§§277,
278); Burnside for symmetric pencils and torsion-coset bad sets (§281); the one-rung telescope: pierced set = `g`-fold coincidence of the
residual-ratio map relative to any `k`-subset, `bad(g) = #{γ : max_{S₀}|level set| ≥ g}` (§280). Exact: Poisson on the polygon lattice with
reciprocal `Z^N + Z v_ω/p` (§266); Möbius expansion of a record with `(−2)^{|J|}` coefficients, digits = Boolean degree (§60); balance theorem.
**Tested** (§272, o026sx): no pair-free set of size ≤ 8 has a vanishing record at any layer at conductor 32; check B (scratch): full-base sheet
cube random at 16 primes `1 mod 64` below 3500, resonant or not.

**Retracted this session.** "MCA = twice a list one fold down" as a `γ` count (§265: the factor `q+1`, the `γ`-map); the SDP/metric route (dead at
the answer point, §268); the rung-complex UCT (§55); the Tor reading of single-prime orphans (§57); Buium's `δ₂` on the ramified ring and the
differential form of the count law (§278: no Frobenius lift on `Z₂[ζ_{2^K}]`); the Goldilocks alarm of §53 reduced to a constant-factor
expectation (§55); the pencil-parity labels of §§264–265 (§269: "even word" there means odd frequencies).

**The final form (§76).** One vector per configuration, the imbalance `Δ` of its window strings. (E) balanced ⟹ periodic up to bounded twists
(Freiman step on subset-sum histograms, §273); (F) unbalanced imbalances equidistribute at the base `ω` (new carries of base `ω` are long,
§74). (E)+(F) ⟹ the answer point. Both are top-level, twist > rung, statements; the fold telescopes everything else (§280).

**Next actions.** (1) Harness o026sy: the identities above at conductors 16–64 (exact, minutes). (2) Census of relation lattices with record
defect `≥ g` at conductors 32–64 (does any non-periodic lattice reach it?). (3) The (EQ) citation (Bourgain, sparse odd polynomials on
`μ_{2^K}`). (4) The perturbation test of the inverse theorem: how fast the pair-free count of a sparse pencil collapses under a dense
perturbation at small `p`. (5) The `γ`-map on the `C(128,62)` family: sets or distinct `γ`'s. [2026-10-17: answered, distinct for all but 1/16 of free-row pencils at every p > 2^249, framework §351.3] (6) Goldilocks: exact structured census at levels 16, 64.

**Do not repeat.** Metric/SDP bounds; rung-complex UCT; Frobenius lifts on the ramified ring; single-configuration inductions between 2 and
`p` (finite modules split, §57); sub-family censuses; mixing the regimes twist ≤ rung (descends) and twist > rung (does not).

## 2026-10-15 THE PROOF PLAN (after framework §§262–273, places §§33–60): six steps, two done, one reduced, one open

**Target.** Attack half: exact over `Z[ζ]` (§116), done. Safety half at the answer point: for every pencil and every prime of the range,
`#bad γ ≤ 2^{−128}|F|` at `δ ≤ δ*`, where `δ*` is where the periodic-plus-single-point census crosses `2^{−128}|F|` (rung 8193 at rate ½ near `2^{256}`).

0. **Reformulation** `[P]` (§262): bad `γ` = pierced set = torsion locator in the window kernel; only the torsion of the locator matters.
1. **Descent and dichotomy** `[P]` (§§262–271): every bad `γ` is (B) an evaluator ratio at a jointly-good periodic set of the descended pencil at
   some level, counted by interleaved lists down the tower times `t`, or (C) carried by a pair-free witness (twist > rung). One-class pencils
   have no twists at all (§273 A).
2. **Exact half (the structured part over `Z[ζ]`)** `[P ⇐ Freiman step]` (§273): census `≤ c(t,g)·n^{D(f)}` by uniform Laurent; a torsion coset
   is pierced iff the window functionals kill the record variety's hull, whose codimension is the number of Lam–Leung cancellations in the
   subset-sum histogram of the exponent vectors. **Missing:** (2a) *large defect ⟹ periodic sublattice* (additive combinatorics over `Z^D` with
   signs, Freiman/BSG), (2b) the product count on periodic cosets in general (KKH for coordinate lines, §116; general periodic cosets open).
   First move: census of relation lattices with defect `≥ g` at conductors 32–64, to see whether any non-periodic lattice reaches the defect.
3. **Field half, sparse pencils and low layers** `[P ⇐ (EQ)]` (§270): Weil kernel times cyclotomic unit; random to `p^{−δ}` given Bourgain-type
   equidistribution of odd sparse polynomials on `μ_n`. **Missing:** the exact citation and hypotheses of (EQ) for exponents `1, 3, …` on `μ_{2^K}`,
   and the passage from single layers to the window functionals of a sparse syndrome (finitely many records per functional: same argument).
4. **Field half, dense pencils, pair-free witnesses** `[C]` — **the open problem.** Random pencils are safe by counting (expected witnesses
   `p^{2m}C(n,t)p^{1−g} ≪ p^{2m}`), sparse pencils by 3; the worst case needs an **inverse theorem**: a pencil with `≥ 2^{127}` pair-free witnesses has
   a large spectral component on one frequency class (is nearly sparse). Shape of a proof: the pair-free count as a uniformity-type functional of
   the syndrome; large value ⟹ correlation with a structured pencil ⟹ descent. Test first: how fast the pair-free count of a sparse pencil
   collapses to random under a dense perturbation at small `p` (if immediately, the dichotomy is sharp and an inverse theorem is plausible).
   Fallback, weaker but valuable: the prize for all pencils outside an explicit sparse family, plus random pencils.
5. **Named primes** `[T]` (§§55, 272): lattice-generic at every 2-power level by the Gaussian heuristic; the field half as a theorem over
   `Z[ζ][1/R]` with a finite census at the resonant primes `R` (§59); checks A and B show no full-base resonance and constant-factor small-support excess.
6. **Certificate.** Attack half and the structured census at the bottom level are finite computations over `Z[ζ]` (Lean-certifiable); steps 3 and
   5 cite Bourgain; step 4 is the part that is a theorem still to be found.

**The cell (§274):** one fold gives `bad(n) ≤ bad₂(h) + Σ_{J(h)} #(evaluator ratios) + pf(n)` at every place; the field half is exactly the accidental members of `J(h)` (A1, dominated) and of `pf(n)` (A2 = (Twist)); the exact half is the Freiman step.

**Correction (§278):** no Frobenius lift on `Z₂[ζ_{2^K}]`, Buium δ₂ withdrawn; Graeffe on configurations is the operator. Do not repeat: treating the fold as a ring endomorphism of the coefficient ring.

**What to do first:** (2a) census at 32–64; the (EQ) citation; the perturbation test of step 4. Do-not-repeat: metric/SDP bounds (dead at the answer
point, §268); the rung-complex UCT (§55); single-configuration inductions between 2 and `p` (§57). Next free letter o026sy.


## 2026-10-15 §262 (symbolic only, no harness): the prize in one chain, the ℓ-fold descent in the key-equation basis, and the one lemma left

§272 (two checks: exact rigidity of small pair-free sets, harness o026sx; full-base sheet cube random at 16 primes) and §§264–271, 273 (fold descent, single-twist and general twist theorems, dichotomy, Weil-kernel low layers, exact half theorems A, C, D) banked later the same day with places note §§33–58; next free letter o026sy. §263 (balance theorem of the prime-power polygon, chords to a sub-polygon, dual weights as chords, places §34; geometric, [P]) added the same day. Framework §262 and places note §33, written without running anything (user's instruction). Proved on the page: agreement on `S` = the
window `[t, t+g)` of `Λ_E^{rev}·ā` (dual-code form, `h_r(S) = (−1)^r e_r(E)`); bad `γ` ⟺ parallel windows, so `ε_mca|F| ≤ B(n,k,g)` = the
max number of pierced `t`-sets (torsion secant planes met by a line); the exact `ℓ`-fold descent for every `ℓ | n` (periodic locator = a
polynomial in `Z^ℓ`; periodic `S` pierces at `n` ⟺ its fold pierces the `ℓ` folded sub-pencils at `n/ℓ` with one common `γ`, rungs
`g_c = ⌈(g−c)/ℓ⌉`); the twist decomposition `E = P ⊔ U` with the twisted syndromes `Λ_U^{rev}ā` and shifted sub-windows; the attack half as
the eigen-pencils of the shift (one live sub-pencil, void common-`γ`), with the Burnside reading (MCA count = orbits, lists = orbit size).
Left: **(Twist)** `[C]`, the quantitative form of (S1-rec) with the single-point twists kept — pair-free parts of size `≥ 2` cost more
conditions than they free, up to the random term `C(n,t)p^{1−g}`. (Twist) at every level ⟹ the answer point is where the periodic-plus-one-
point census crosses `2^{−128}|F|` (rung 8193 at rate ½ for `|F| ∈ [2^{252.2}, 2^{256})`, margin 3.8 bits [distinctness of the census's γ's proved 2026-10-17, framework §351], so no polynomial loss per level is
affordable). Over `C` (Twist) is Manin–Mumford for the explicit rank-one determinantal variety in `G_m^t` (Laurent: torsion cosets of the
shift subtori = the periodic families; no effective form known at this size); at `p` it is equidistribution of `⟨ζ_n⟩` in `g − 1` conditions
below `√p`, open for generic `p`, false at named primes. Not a proof. Next free harness letter still **o026sx**. The prize is not proved.

## 2026-10-15 CHECKPOINT 8 (2-adic certificate lane): framework §§254–261, harnesses o026sp–o026sw, places note §§24–32; next free letter o026sx

**Read first (next session):** `notes/PLACES_AND_TRANSFORMS_20261014.md` §§24–32 (the intuition), framework §§254–261 (the claims with tags), this entry.
Conventions: bank each result as a numbered framework section before the footer marker `*Status: framework. Theorems A, B, C…`, a places-note section
appended at the end, a harness `experiments/o026XX_<name>.py` whose asserts encode the numbers, gated commit (`bash -e -c "git pull … && python3 harness
> /dev/null && git add … && git commit -F msg && git pull … && git push"`), never force-push, no model names, end with "The prize is not proved."
User wants: intuition and signature moves, symbolic derivations, no sub-family censuses, test a theory before proving it, background jobs.

**The signature move.** Square the roots: `E_T(X)E_T(−X) = E_{T²}(X²)` (Graeffe = FRI = Frobenius = the tower identity), and its Galois form
`Σ_i(−1)^i e_i(T)e_i(T^{−1}) = ±ω̄ e_{n/2}(T²)`, read at 2 (count + Gibbs corrections), ∞ (`N(e_j) = 2^{h/2}N⁺(Σ)`), `p` (orphan ⟺ corrections = −count).

**Proved this round.** Rigid fold `V = [0,h)∖{0,h/2}`: one norm for all sections; half-turn lemma `e_m ≡ [m even] mod π^{h/2}` (sharp);
`|e_j|² = 2Σ_{i<j}(−1)^i|e_i|²`; content ≤ 2 at conductor 128 at every layer by exact certificate; jet recursion (half-turn digit = parity of the
pair count `c_n`); forces = Dirichlet kernels; **count law** `v(e_j) = (h + v(K + C))/2`, `K` = alternating count of unit layers of the fold (`h/4`
on the rigid fold), ceiling `(k−1)h/2`, `(k−a)h/2` on the `2^a`-torsion family; fibre averages = fold invariants; orphan count mod `p` = Fermat
moment (Hasse–Witt shape); `e_j(T) = (−1)^j h_j(D∖T)`; middle-layer residue balance `h_j(E) = 2Σ_{one sheet}Res x^{e/2−1}/Λ_E`; free layer at `p`
= cyclotomic unit of the odd field `K_m`, exact orphan count `(2^N + N·Tr u)/p`; layer 2 at `p` = Gauss sum (`p^{−1/2}`); low layers `j ≤ |V|/log p`
equidistributed by the moment-curve walk (orphan locus is a graph, `p^{j−1}` points) given subgroup non-concentration.

**Retracted.** The ceiling conjecture / `(K1⁺⁺)` as `8 ∤ e_j` / "third turn bounded" (content THREE at 256: 32 periodic sections, `v = 3h`);
"max `v = 5h/2` at every conductor" (it is `(k−1)h/2`); degree-2 certificate at 256 (trivial solution); "one-sheet = non-pair-free"; "cusps create lists".

**Open, in order.** (1) The tie: can the corrections `C` cancel the count `K` exactly (`v(C) = v(K)`)? If never, the count law is a theorem.
(2) The pair-free regime `e ≥ h` at `p`: the residue balance with `h` terms per sheet; the Gaussian heuristic for pair-free points of the polygon
lattice `L_ω ⊃ I = (x^{N/2}+1)` at the Weil scale. (3) General MCA at `2^{−128}` for a generic prime contains the equidistribution of `⟨2⟩` mod `p`
below `√p` (open; Bourgain gives `p^{−δ}` only). (4) Named prime: the radix lattice's short Boolean vectors = the defining relation of `p = Φ_n(x)`
(finite, certifiable by enumeration in the relation's window); extend from the radix block to the 16 cosets of `μ_{2^{28}}` in BLS `r`.
(5) The `2^k`-order Gauss-sum phases = the fold tower read inside `Q(ζ_p)` (Gauss: `k = 1`, Matthews: `k = 2`, open beyond).

**Next actions (concrete).** (a) Prove or refute the tie: expand `C` for periodic sections of the rigid fold symbolically (odd spectrum
`δ_u = 2Σ_aζ^{au}/(1−ζ^{8u})`, Basel-weighted self-convolution) and show `v(C) > (k−2)h` for all of them. (b) Write the moment-curve theorem
with Bourgain's subgroup estimate cited precisely. (c) Toy named-prime certificate: `p = Φ₁₂(x)` with small sparse `x`, enumerate the Boolean
vectors of the radix lattice in the relation's window, confirm they are generated by the relation. (d) Conductor 256 middle layer: find a
content-three section outside the mod-8-periodic family (or prove none) — the Brown/Z4 Gauss-sum formula `#content-3 = 4^{−B}Σ_c G(Q̃_c)`.

**Do not repeat.** Sub-family censuses; the degree-2 certificate with the constant as an unknown; "Boolean vectors of the radix lattice are all
structured" (false when `3^d ≫ p`: small support only); cusp values of pencils; claiming `5h/2` beyond conductor 128; mixing the regimes
`e ≪ h` (middle-layer orphans all exact) and `e ≥ h` (pair-free, random counts).

**Harness letters used:** o026sp (square roots of zero), sq (Galois move + layer scan), sr (count ceiling, content three), ss (count law in
general, trace), st (fibre moments, complement, deficit 12), su (sheet-twisted alternant), sv (layer-2 Gauss sum, toy radix lattice), sw (odd-field
unit, exact orphan count, pencil sweep). Commits 27fddf06, 665fa788, 3e1d22f5, fc407cad, 6caf3659, 545d5b74, b040e9ef, 5b7dcb7e.

## The whole thing in six lines

1. **The prize** (`LANDING.md` §1.1): for `RS[𝔽, μ_n, k]` on a smooth domain, rate `ρ ∈ {½, ¼, ⅛, 1/16}`,
   `ε* = 2^{−128}`, determine the largest `δ*` with `ε_mca ≤ ε*` **and** prove `ε_mca > ε*` above it. Two-sided; exact.
2. **Safety(3) is proved over `ℤ`** for every prime power (O026 §§79, 86; `THE_GEOMETRIC_PROOF.md`,
   `THE_BAND_THEOREM.md`): a fold-injective set never has a silent triple record. Three places, five steps. O1 is closed.
3. **The answer point moved one bracket** (O026 §115): the two-term line `x^{k+M} − x^{n−M}`, `x^k` is pierced by every
   `μ_M`-periodic set with one sign condition, census `3^{n/2M}/(n/M)`; at the menu it attacks rung 8192, so
   **`a* = 2^{s*}+1 = 8193`, `δ* = 0.49219`** at rate ½, not THE_PROOF §9's `4097`. Exact over `ℤ[ζ]` (§116 Galois shells).
4. **The periodic side of O2 is closed** (§116): the lines pierced by every `μ_M`-periodic set form a `(2M+1−a)`-dimensional
   space, empty beyond rung `2M`, with the two-term line the only census-bearing direction. No line of any shape moves the bracket
   on periodic sets. Ground truth for **every** line at conductor 16 over `𝔽_97`, `𝔽_113`, rates ½ and ¼ (§118): the periodic
   family is extremal, the residue `≤ 3`.
5. **What remains of the safety half** is one conjecture over `ℤ[ζ]` plus two residues mod `p`: **(O2ℤ)** the gap theorem for
   augmented multisets (§117(d)), reduced for coordinate lines to (L1) classify sets with one silent record and (L2) count them by
   `N^{O(1)}3^{N/4}` (§119); **(O2𝔭)** the per-line residue; **(O3)** cleanness of `(p, ζ_256 − g)`, one computation of cost
   `≈ 2^{84}` (§108). The attack half at the corrected point is `[P mod ★]`, ★ = distinctness at the same prime ideal.
6. **Pencils (§123).** The prize quantifies over pairs; §§109–122 treated second word `x^k` only. Free-row pencils realize every
   pierced set as a distinct bad `γ` (census = family size `C(N, r)`, fibre one). At the menu: rungs `4097…8191` attacked by `≈ 2^{254}`,
   rung `8192` by `2^{195}`, rung `8193` has census `C(128,62) ≈ 2^{124.2}`. **The answer point `8193` stands with 3.8 bits of margin,
   not 33; the safety proof must be exact and fibre-free** [fibre one proved by counting the forms, 2026-10-17, framework §351] (the corpus's own accounting, `keystone_must_be_exact`).
7. **TIV in hand (§125).** The even/odd descent is exact mod `p`: the coordinate line's pierced sets are chains of pair-free defects
   with prescribed odd power sums over a free base, and the prime enters only as "no ternary vector in the intersection of
   `⌊a/2^{k+1}⌋` conjugate primes at conductor `n/2^k`", one statement per level, all of density `0.79` and weight floor `16`. The
   corpus's O3/K3 is the last level (conductor 256), the least clean and the only computable one; the higher levels are unlisted.
   With ★ at the base the attack at 8192 is closed; (S1) is field-independent and remains the whole of O2.
8. **The pencil descent (§126).** A rung-`a` pencil on a set is two twisted rung-`a/2` pencils on its pair-base sharing the
   certificate, the twist being the pair-free part through `A_U(1/Y), B_U(1/Y)`; after `⌈log₂ a⌉` levels, `2^s` base pencils at rung
   `≤ 2` with one certificate. (S1) is the recursion **(S1-rec): a nonempty pair-free twist costs more than it buys, at every level.**
9. **The four tools on (S1-rec) (§127).** Records are the Fourier coefficients of the chord product; the energy tool decides
   three records from each end of a pair-free set and stops at `j = 4`, where additive energy enters; Kummer holds on every row.
   The twist's price in the descent is the additive energy of the pair-free part. The missing inequality: pair-free sets of a
   given additive-energy profile against the base sets that profile admits.
10. **The overlap (§128).** Every line is a coordinate line on the set augmented by the line's transformed roots: one configuration
    in the multiplicative group, folding by squaring; pairs are symmetry, unpaired points are twist, the origin is the free row.
    Aligned defects complete the line's cyclotomic roots into orbits and are at most `2^{#partial orbits}`; the keystone is symmetry
    from lacunarity for one configuration with a fixed part, up to a bounded exception count.
11. **The places of the descent (§129).** Every determinant of the descent is a 2-unit (`\mathrm{Res}_Y(A_U,B_U) = ε·Π_{i<j}(u_i+u_j)`,
    the Vandermonde on the polygon): the prime enters only through values. The odd frequencies of a set are its twist's alone, the even
    ones its fold's; over `ℤ[ζ]` a nonempty pair-free twist has no vanishing odd frequency, so the twist condition of (S1-rec) has no
    archimedean shadow. The norm transfer (§100) cleans a level iff `|U_k|^{φ(n_k)} < p` — true at no level of the prize's tower.
12. **The twist condition, directly (§130).** TIV at level `k` is a negacyclic Reed–Solomon code of length `N_k/2` over `𝔽_p` with
    `⌊h_k/2⌋` consecutive zeros having no ternary codeword; the BCH floor `⌊h_k/2⌋+1` and the Minkowski floor `16` (§125(d); corrects
    §129(c)) are the only unconditional bounds, and the BCH bound is the only uncertainty principle at the finite place. The odd shell of
    a set is a degree drop of its Wronskian with its mirror: `\mathrm{Wr}(V_U(X),V_U(−X)) = −2V_UV_U(−X)Σ_{m\ \mathrm{odd}}p_m(U)X^{−m−1}`;
    on the shadow, `D_S \mid F^2 − YD_S'^2` with `\deg F ≤ u−1−h`.
13. **The fibre theorem (§131).** On a line through `x^k` with word `F` of degree `d` (§109's conventions), pierced ⟺
    `Ẽ_T ≡ L/F^{rev} \pmod{Z^d}` with `\deg L ≤ d−a`; pierced sets with the same low records `e_1..e_{d−a}` differ by whole cosets of the
    subgroup of order `M_d` (least power of two `≥ d`); the certificate is constant on such a class unless `d = 2^j`. Words of degree
    `≤ a` have census `≤ 1` (or `≤ 2^{n/d}` at `d = 2^j`), with any roots. O2 for the star is the count of classes in a Padé subspace.
14. **Alternatives to counting (§132).** Two sets pierced by one word of degree `d` are `a`-separated or within `d−a`; close pairs share
    a core pierced at rung `a+s`, and every `t`-set through the core is pierced at rung `a` with the same certificate, so the census is an
    `a`-separated system of cores. The pierced sets are the torsion points of the gap variety `X_{F,a} ⊂ 𝔾_m^t`; Laurent's theorem gives
    "finitely many torsion cosets of subtori", the periodic classes being the top ones — the keystone as a classification. Sperner, the
    polynomial method (Johnson radius) and code bounds do not reach.
15. **The free points (§133).** On a line through `x^k` with word of degree `d = a+r`, pierced ⟺ `p_m(T) = p_m(G) + p_m(Y)` for
    `m ≤ d−1`, `Y` a configuration of at most `r` free complex points (the roots of `Ẽ_TF^{rev} \bmod Z^d`): the middle gap is a bottom gap of
    the set augmented by the word's fixed part and diminished by `Y`; the certificate is the first discrepancy `p_d(T)+p_d(R̂)−p_d(Y)`.
    Free points on the polygon force periodicity up to the parts; the fold gives `2y_ey_o = −p_2(G)_o` for one free point.
16. **The free points are Galois-equivariant (§134).** For a cyclotomic word of degree `a+r`, `p_m(σ̃_cY) = p_m(Y^c)` for `cm ≤ d−1`;
    if `r(r+1) ≤ d−1` the free points are polygon points, `1_T + 1_{R̂} − 1_Y` is `μ_{M_d}`-periodic, and census `≤ Σ_{j≤r}C(n+1,j)` — the
    first unconditional O2ℤ theorem off the coordinate strata (`r ≤ 7` under budget, structure to `r ≤ 90` at the prize). General `r`:
    PTE rigidity of `σ̃_cY` vs `Y^c` to order `(d−1)/c`. At odd rungs the coordinate word's certificate is `∓e_a(U)`, the twist alone.
17. **Galois–norm compatibility (§135).** The keystone for the star is the subgroup (GN): `σ_c(L)(Z^c) ≡ N_c(L)` mod `Z^{a+r}`; its
    untruncated polynomial members are polygon-type. The free points' power sums are Galois-generated by the 2-power ones; their pair-free
    part is the class multiset of `p_1(T⊎R̂)` when `d ≥ 2r+2w` (recursive, capped at `r ≤ a`); top-supported cyclotomic words are closed
    (census `≤ 3^{64}` at the prize). **The dangerous regime is long words, `r ≈ t`**, where the statement is (BAL`_j`): antipodal
    balancing of `a−1` consecutive middle subset-sum distributions of `T⊎R̂` — one convolution condition per residue class mod `M`.
18. **The block theorem (§136).** For a word on residue class `0` mod `M` at rung `M+1`, with `P` the full-coset part and `U` the rest:
    pierced ⟺ the block matrix of `E_U` kills `(g(1), g(2), …)`, `g(s) = Σ_qf_q\,e_{(q−s)M}(P)`; the certificate is `g(0) + Σ_{j≥1}e_{jM}(U)g(j)`.
    Twists with `δ < M` are free and invisible; block-independent twists are invisible and cost the base one condition per block; only
    self-pierced twists (blocks dependent ⟺ `U` pierced by a decimated word at the same rung) move the certificate. **Census
    `≤ 2^{n/M} + R_{sp}(F)` over every field; the field enters only through `R_{sp}`.** A self-pierced twist with one dependent block pair
    contains a coset, so self-pierced twists have `≥ 2M` points.
19. **Self-pierced sets (§137).** A coset-free `U` is self-pierced iff a polynomial `g̃(X) + X^{|S|−1}Γ(X^M)` (`\deg g̃ ≤ |S|−M−1`,
    `0 ≠ Γ`, `\deg Γ ≤ q`) vanishes on the set `S` of points `U` lacks from the cosets it meets (via `E_U = D(X^M)/E_S` and the explicit
    Vandermonde kernel). Never self-pierced: cosets minus `≤ M` points in total, and any `U` with `q = 1` — over every field. The general
    case (Claim A) has codimension `M−q−1`; self-pierced twists at the prize need `≥ 2M` points and `> M` missing points.
20. **The self-pierced twists are the finer layer (§138).** `[X]` §137(c): a union of `k ≥ 4` half-cosets in distinct `μ_M`-cosets is
    coset-free and self-pierced. `𝐔 = X·\mathrm{diag}(β')ΨVT`; self-pierced ⟺ a label Reed–Solomon codeword lifted to the missing set lies
    in the dual GRS code with `M` checks. Such twists collapse the window to two conditions and move the certificate; `T` is
    `μ_{M/2}`-periodic, so `R_{sp}` contains the finer layers under `2^r` conditions (layer squares per level). The two conditions are
    §126's twisted base pencil with the half-coset labels `c ⊂ μ_{2N}` as the pair-free twist: **(S1-rec) at the base conductor**, explicit
    identities in `ℤ[ζ_{256}]` at the prize. Open: (A1′) self-pierced ⟹ finer-aligned up to `f(q)` points; and the base-conductor count.
21. **The finer layer closes over the ring (§139).** For the class-`0` two-term line through `x^k` at rung `M+1`, a pierced
    `T = \mathrm{lift}_{M/2}(T'')∖\{x\}` descends to `T'' ⊆ μ_{2N}` with `e_{s''−1}(T'') = −εe_1(T'')`, `c_x^2 − e_1(T'')c_x − επ_{T''} = 0`,
    certificate `e_2(T'') + επ_{T''}`; Lam–Leung forces the pair-free part to be reflection-symmetric and then `≤ 2` points: all certificates
    are functions of the pair part, the `≥ 4` half-coset twists contribute nothing, census `≤ 2^{125}` over `ℤ[ζ]`. §123's actual
    free-row pencils (two decimated words) reduce, for sets containing the defect, to one quadratic identity `a_1b_2 = a_2b_1` (open);
    sets not containing the defect are the unaligned tail.
22. **The census-bearing pencil, reduced (§140).** For §123's free-row pencils and sets containing the defect: small twists pierce iff the
    base does and the attacker's first `δ` top coefficients vanish, and are invisible; half-coset twists pierce iff the 2-plane
    `\mathrm{span}\{W̃A_c, W̃B_c\}` (even/odd parts of the twisted base locator) is Plücker-incident to the attacker's plane
    `\mathrm{span}\{φ^{(1)}, φ^{(2)}\}`, certificate `−⟨W̃A_c,φ^{(1)}⟩/⟨W̃A_c,φ^{(2)}⟩`. **Remaining for safety at 8193:** the incidence bound
    at conductor 256 (field-side, K3-type: no attacker plane meets more than `2^{128} − |𝒫_F|` of the family's planes), the sets `T ⊉ D`,
    the deeper levels, (A1′); and ★ for the attack.
23. **The Plücker coordinates of the descended set (§141).** For monomial free-row pencils `(e_{j_1}, e_{j_2})`, half-coset twists pierce
    iff `ω_{j_1j_2}(T'') = e_{2j_1}e_{2j_2+1} − e_{2j_2}e_{2j_1+1}` vanishes on the descended set `T'' ⊆ μ_{256}`, certificate
    `−\bar e_{2j_1}/\bar e_{2j_2}`. `ω_{0j'}(T'') = e_{2j'+1}(T'' ⊎ \{−e_1(T'')\})`; `ω_{01} = −(p_3 − p_1^3)/3`, so its vanishing forces
    `σ_3(e_1) = e_1^3`, `e_1(T'')` a root of unity, and the even size of the pair-free part forbids it: **the `(e_0,e_1)` pencil has no
    twisted certificates in characteristic 0.** Other minors: open (an equivariant relation among power sums is needed).
24. **One free point, two silent records (§142).** Augmentation lemma: `ω_{jj'}(S) = 0` ⟺ two silent even records of `S` or two silent odd
    records of `S ⊎ \{y\}`. For every free-row pencil (any attacker functionals), a half-coset twist pierces iff `E − yO = O_{T''⊎\{y\}}` lies in
    the codimension-2 kernel `K_φ` for some `y ∈ ℙ^1`: §133's free points with one point and a two-position window. The minor identities are
    relations among the tower generators `x_a = p_{2^a}(T'')` and their dilation conjugates, single-generator only for `(0,1)`. Structured
    attacker strategies are bigger defects or correlated lines; pair-free subconfigurations cannot be forced. **(IB)** (no codimension-2
    kernel meets more than `2^{128} − C(128,62)` twisted planes with distinct certificates) is the field-side residue, at conductor 256,
    self-similar under further descent.
25. **The unaligned sets (§143).** A set `T ⊉ D` missing `m` defect points is pierced iff `T ∪ D_0` is pierced at rung `M+1−m` by the same
    `γ` and the part of `V_PF_γ` above the window vanishes at every missing point (Vandermonde evaluation rows). Small non-gapped twists
    force `ℓ_γ(W) = 0` and restricted-block-independent twists force all `g_γ(κ) = 0`: the certificate is an aligned set's, the twist is
    arbitrary (§132's core). **Unaligned sets add no certificate** except through gapped small twists (records silent on `[m+i_0−M, i_0]`,
    `m > M/2`) and restricted self-pierced twists, both overdetermined coincidences of (IB) type.
26. **The deeper levels and the polyphase form of self-piercing (§144).** A level-`k` twist pierces iff the `2^k`-plane of residue parts of
    its descended locator lies in one hyperplane `\ker φ^γ` (codimension `2^k − 1`); the monomial `(0,1)` pencil at level `k` is
    `V^{rev} ≡ (\text{low})(1 + e_{2^k}Z^{2^k})` mod `Z^{2^{k+1}}`: `2^k − 1` free points plus a `μ_{2^k}`-symmetric part (level 2 open: three
    relations among `p_1, p_2` and conjugates). A twist is self-pierced iff its polyphase matrix has rank `≤ q` iff `V_U\tilde G(X^M)` has a
    full-block record gap; `\deg \tilde G = 1` is impossible; unions of `2^kq` sub-cosets are self-pierced whenever `q ≥ 2^k`. (A1′) = the rank
    statement, open.
27. **The field statement, isolated (§145).** (IB): fewer than `2^{128} − C(128,62) ≈ 2^{127.9}` members `H_γ` of the attacker's pencil of
    hyperplanes through `K_φ ⊂ 𝔽_p^{63}` contain the even/odd plane of a twisted 124-subset of `μ_{256}` — equivalently the decimated word is
    pierced at rung 2 at conductor 256 (the descent stops where the twist equals the modulus). `2^{251.5}` twisted sets, `≈ 122` designable
    incidences, `≈ 2^{−3.5}` expected accidents, margin `2^{131}` in the count; no symbolic tool reaches it (no Galois over `𝔽_p`, the incidence is a
    determinant, the family is sparse, the shape is TIV's). Complete list of non-symbolic obligations: (IB) at every level, the §143
    coincidence families, (A1′)'s accidents, ★.
28. **The quadratic pencils force twists (§146).** `[X]` on §142(d): pair-free twists *can* be forced. `|c| = 2`: the even/odd plane is
    `W̃_S⟨1, Y⟩`, one certificate per pair part, `≤ C(128,61)` unconditionally. For `K_φ = q·𝔽[Y]_{≤60}` (`q` quadratic) the incidence form is
    multiplicative in the pair part, `B_φ(W̃A_c, W̃B_c) = N_q(W̃)B_φ(A_c, B_c)`, so a twist is forced for every pair part iff `q ∣ A_c − yB_c`
    (a line `L_c` for `|c| = 4`, a curve for larger `c`); two twist-classes can be designed together, four at `β = 0`; every family forced for
    all pair parts comes from a quadratic pencil. **Extremal census at 8193 `≥ C(128,62) + 4·C(124,60) ≈ 1.25·C(128,62) ≈ 2^{124.4}`** given
    distinctness; margin `≈ 3.6` bits. (IB) refined to (IB′): accidental incidences beyond the designed ones.
29. **The locator-spanning theorem (§147).** The `D`-th symmetric powers of the `m`-subset locators of an `(m+D)`-point set form a basis of
    `\mathrm{Sym}^D(F[Y]_{≤m})` (`D!` invertible); no nonzero degree-`D` form vanishes on all `m`-subset locators of `≥ m+D` points. Corollary: a
    twist forced on the pair parts of any `(m+2)`-label sub-polygon is forced everywhere, by a quadratic pencil — §146(d) is unconditional.
    `D = 1`: no certificate fibre contains a full 63-label sub-family.
30. **The link dichotomy (§148).** For a twist `c` and a core `S_0` of `m−1` pair labels, the incident one-label extensions are the polygon
    points of the line `ℙ(K ∩ U_g)` on the Segre quadric (`U_g = W̃_{S_0}⟨A_c, YA_c, B_c, YB_c⟩`): at most two, or the whole star (ruling: locally
    forced with constant free point, or correlated on one set; plane section: full star, three conditions on the pencil). Full or locally forced
    stars over an `(m+2)`-label sub-polygon force `c` globally (§147). Undesigned pencils have link degree `≤ 2`: `|ℱ_c| ≤ 2C(124,m−1)/m`
    (`≈ 3\%`), sharp for Steiner-like designs; the local method saturates at one label. (IB′) = the incidence hypergraphs are nowhere near designs.
31. **The valuation method (§149).** `ω_{02}(T'') = 0 ⟺ 6p_5(c^+) = 5p_3(c^+)(p_2(c^+) + 2P)` on the augmented twist `c^+ = c ⊎ \{−e_1(c)\}`;
    at the prime above 2 of `ℤ[ζ_{256}]` the sides have valuations `128 + v(x)` and `≥ 129 + v(x)` (`p_2 + 2P` is twice a sum of `62 + 2j^2` roots of
    unity), so the `(e_0,e_2)` pencil has no twisted certificates in characteristic 0 — a two-generator identity closed by 2-adic size, no
    Galois step. General `(0,j')`: a finite digit-law comparison, open.
32. **The block theorem for every census-bearing word (§150).** For the rank-one pattern words with arbitrary direction `Δ` (§124(b), the only
    lines pierced by a positive fraction of a periodic class at 8193), `\mathrm{row}_i(T) = Σ_λ g(λ)(V_U·Δ)_{i+λM}`: the twist enters through the
    polyphase blocks of `V_UΔ`; `Δ`-block-independent twists are invisible; the residue is the `Δ`-self-pierced twists (rank `≤ 2·`plain rank);
    §§136–149 extend with `V_U ↦ V_UΔ`. The safety map at 8193 covers every line pierced by a full class (or a class over an `(r+2)`-label
    sub-polygon); pencils of pattern rank `≥ 2` pierced by a positive fraction of a class have their periodic census as locators on the
    rank-one variety — an (IB)-type count, added to §145(e)'s list.
33. **The two counts as problems and as conditions on the prime (§151).** The answer point needs only (★_{8192}): `N_p := \#\{f ∈ ℤ[X]_{<128} :
    ‖f‖_∞ ≤ 2, f(g) ≡ 0 \pmod p\} < 3^{128}/2^{128} = 2^{74.9}` — a short-vector count in the degree-one prime ideal `𝔭 = (p, ζ_{256} − g)`, the
    density-½ knapsack/SIS lattice; expected `2^{42.2}`; certifiable by the `2^{84}` bounded enumeration, not by Henk-type bounds; its Poisson form
    is subgroup equidistribution at order 256 — and (IB′) ⟺ `d_2(C_𝒱) > |𝒱| − 2^{127.88}` for the evaluation code of the accidental augmented
    locators (second generalized Hamming weight; Max-2-Lin; NP-hard family). The corpus's distinctness ★ is **not** needed for the answer
    point. Both are properties of `𝔭`; the answer point itself is, so no `p`-independent proof exists.
34. **The ring side is a count too (§152).** The `(e_0,e_3)` pencil has `≥ 2^{35}` twisted certificates over `ℤ[ζ]` (pair parts `P^2` with
    `e_2(P^2) = 0`, e.g. 15 `μ_4`-cosets of `μ_{128}` plus a point, with any 2-point twist), so the characteristic-0 theorem is a bound. Pair split:
    `e_k(S) = Σ_i(−1)^ie_i(L)e_{k−2i}(R)` (`L` pair labels, `R` pair-free) — (L1) for `k = 2` closed: `L` = forced ternary representative of `e_2(R)` plus
    any balanced set; every monomial-pencil incidence is a tower of weighted silent records. **Characteristic-0 safety at 8193 = (L2) for
    weighted silent records summed over twists (monomial pencils) and the O2ℤ conjecture (general cyclotomic pencils).** `[X]` on the scope
    stated after §145/§151.
35. **(L2) for the second record is a quadratic Littlewood–Offord problem (§153).** Prescribed first record: exact count (forced ternary
    representative plus balanced set). Prescribed second record: `e_2(L) = σ ⟺ e_1(L_1) = Q_Λ(ε) − σ` with the sign form
    `Q_Λ(ε) = Σ_{λ<λ'}ε_λε_{λ'}s_λs_{λ'}` of the pair-free part; the count is exact in this form and dominated by pair-free parts whose sign form has
    small ternary support; bounding it needs exponential anticoncentration of a quadratic form in `±1` variables in the 64 basis coordinates
    of `ℤ[ζ_{128}]` — a quadratic Littlewood–Offord statement, open in that regime. The local extension bound saves only a factor `N'−m+1`.
    **The characteristic-0 safety theorem at 8193, even for monomial pencils, is this anticoncentration statement.**
36. **The energy bound closes (L2) for the second record (§154).** `‖x^2‖_2^2 = \tfrac1{64}Σ_ψ|ψ(x)|^4 ≥ ‖x‖_2^4`, so a ternary `x ∈ ℤ[ζ_{128}]` of
    weight `ρ` whose square has coordinates bounded by `B` has `ρ ≤ 8B`. An `e_2`-silent subset of `μ_{128}` has a pair-free part of at most 18
    points (`ρ^2 ≤ 256 + 5ρ`); the `e_2`-silent 61-sets number `≤ 2^{99.3}`; **the `(e_0,e_3)` pencil's `|c| = 2` twisted census over `ℤ[ζ]` is
    `< 2^{100}`**, the first unconditional twisted count. The bound controls the pair-free part at every tower level (`‖x^k‖^2 ≥ ‖x‖^{2k}`); the
    characteristic-0 theorem for monomial pencils is now bookkeeping over `(j, j', |c|)` with this tool. Archimedean: nothing for (IB′).
37. **The chain in final form, budget corrected (§155).** The allowance is `ε*·|𝔽| = r/2^{128} = 2^{126.86}` at BLS12-381 (not `2^{128}`; read every
    `2^{128}` of §§123–154 as `ε*|𝔽|`): the known extremal census `2^{124.41}` has `2.45` bits of room (the corpus's `2.2–2.85`), the attack
    condition is `N_p < 2^{76.0}`, the accident room `2^{126.57}`. Ten-step chain: 1–8 theorems (certificates, periodic classes, twists, descent,
    unaligned sets, forcing, local structure, ring count), 9 = (★_{8192}) a short-vector count in `𝔭 = (r, ζ_{256} − g)`, 10 = (IB′) a generalized
    Hamming weight. No field-free chain exists: the answer point is a property of `𝔭`. Corpus reconciled: (IB′) is a rank-drop, not a ternary
    witness; `K.lattice.bls12_381_condition` superseded in form; `M.period_unit` = §151(b)'s Gauss-period form of the attack count.
38. **Which monomial pencils are census-bearing; the `|c| = 4` identity; the attack certificate's price (§156).** The `(e_0,e_{j'})` certificate
    is a function of `e_{2j'}(T'')` alone, invariant under `μ_{M'}`-coset swaps for `M' > j'`: small `j'` are far below budget; the dangerous
    monomial pencils are the middle ones, whose twisted incidences are weighted silent records of order `j'−1` (six tower levels; §154 is
    first-order). At `|c| = 4`: `e_{j'−1}(L)(e_3−e_1e_2)(c) = −e_{j'−2}(L)e_1e_4(c)`. Attack certificate: the `ℓ^1` Fourier bound on fibres is
    `(1/3+2\sqrt3/π)^{128} = 2^{66.8}` under equidistribution of the `μ_{256}`-orbits (`v_0 = π^2/9` of the corpus is `\mathrm{Var}\log|D_1|`);
    moment certificates are killed by the diagonal `19^{128}`; the count must be enumerated.
39. **The attack at 8192 on a generic-absence lattice statement (§157).** The two-term line at rung `2M` (rechecked: sign condition
    `ΠY = −ε_L`, certificate `γ = e_1(Y)` exactly) with witnesses restricted to base sets whose ternary vector is supported on 82 chosen
    antipodal pairs; a parity gadget `\{126,127\}` and a binary gadget `\{0,1,…,64\}` with neutral couples realize every `ε ∈ \{−1,0,1\}^{82}` under
    the sign condition, so census `≥ 3^{82} = 2^{129.96}` against the allowance `2^{126.86}`. Distinctness ⟺ **(★′)**: the rank-84 lattice
    `\{(d,δ') : Σ_{a∈A_0}d_ag^a + δ_1'g^{127} + δ_2'g^{126} ≡ 0 \pmod r\}` has no nonzero vector in `\{−2..2\}^{82}×\{−1,0,1\}^2` — box `2^{193.6}`
    against `r = 2^{254.9}`: generic absence with 61 bits of margin, certified by one exact SVP in dimension 84 (expected `2^{−4}` lattice
    points in the ball of radius 18.17). **The attack half is a theorem modulo one feasible computation**; §151's `N_p < 2^{76}` (a `2^{84}`
    count amid `2^{42}` short vectors) is superseded.
40. **(IB′) at `|c| = 4` as a point–line incidence in `ℙ^2(𝔽_r)` (§158).** `B_φ(W̃A_c, W̃B_c) = ⟨β_S, I(c)⟩`, `I(c) = (e_2e_3 − e_1e_4, e_3, e_1)(c)`,
    `β_S` = three quadratic forms of the pair locator (a net of quadrics); (IB′) at `|c| = 4` ⟺ no line `I(c)^⊥` carries `> 2^{104.6}` of the
    `2^{124}` points `β_S`; designed pencils = all `β_S` coincide. Reformulates, does not bound.
41. **The problem from all its faces (§159).** The safety residue is one coincidence (a polygon-derived vector in an attacker-chosen
    subspace). Archimedean place: rigidity (Kronecker, energy). Prime over 2: the tree and the descent — field-independent, the whole
    structure half. Dilation: equivariance, which has no counterpart at the finite place. `𝔭`: size against `r`, the only tool — enough for
    the attack (§157) and nothing for the safety. Domain: coset offset invisible (lemma), group structure gives the block theorem over every
    field, the tower continues upward to `μ_{2^{32}} ⊂ 𝔽_r` and every attacker functional is a ternary vector of unbounded height, so
    cyclotomic-vs-field is height (lemma). The prime-field absence of additive structure (the deployed system's own conjecture) is why the
    heuristic is excellent and why nothing proves it. A safety proof must be a quantitative structure theorem over `𝔽_r` or a global identity;
    neither exists.
42. **The transfers (§160).** Every transfer of the safety residue (decoding, Fourier, random walk, Laurent, digital, number theory of `𝔭`,
    Galois, binary fields) keeps the prime and the accident or forgets both. Lemmas: every attacker functional lifts to a cyclotomic pencil of
    coefficient height `≤ μ(𝔭) ≈ 11` (it pairs with wedges of height `2^{124}`, so it buys nothing); the smoothness hypothesis `n ∣ r − 1` is
    exactly the condition under which Frobenius acts trivially on the polygon — the FFT condition and the absence of Galois rigidity coincide.
    What transfers: the attack (size against `r`), the structure half, the characteristic-0 count.
43. **The layer theorem and the effectivity form (§161).** For every pencil the census at 8193 is at most `Σ_j C(128−2j,62−j)·N^{(j)}_{max}`,
    `N^{(j)}_{max}` the largest number of twist subspaces `Z_j(c)` met by a line of `ℙ^j(𝔽_r)` — polygon-only; allowance equation
    `Σ_{j≥2} w_j N^{(j)}_{max} ≤ 4.92` (design `0.35`). The smooth domain makes all incidences polynomial conditions on a finite
    prime-independent configuration space: safety at 8193 holds for every sufficiently large prime `r ≡ 1 (mod 256)` given the
    characteristic-0 count; the missing piece is the effective threshold (`r_0` provable `≳ 2^{1400}`, heuristic `≪ 2^{200}`).
    `(★′)`: BKZ-40 `b_1 = 22.3` (evidence); the certificate is full enumeration, `≈ 2^{55}` nodes.
44. **The structural lines at layer 2 (§162).** Five-set identity `A_{F∖x} − xB_{F∖x} = B_F`: the pencil `B_F𝔽[Y]_{≤60}` forces the five
    4-sub-twists of any 5-set; extremal census at 8193 `≥ 1.35·C(128,62) = 2^{124.51}` (margin 2.35 bits; `[X]` §146(e)(i), the `β=0` fibre
    is one `μ_4`-orbit). Reflection identity `e_3 = κe_1`: 8064 twists on one line, realized only on pair parts pierced at layer 1 with
    record ratio `κ` (`[X]` §161(c)'s crude maximum). Layer-2 residue = quadratic accidents + `#{S : (Y+τ)W̃_S ∈ K_P, rank 2} ≤ 2^{112}`,
    a `2^{−12}`-fraction statement — the Littlewood–Offord/Halász regime for two-point functionals (direction).
45. **The layer-1 census is the crux at layer 2 (§163).** `[X]` §146(a): layer-1-pierced rank-2 pair parts carry ≈4032 twist classes at
    layer 2 and one functional makes every record ratio a polygon point; safety needs (β′) `#{S : B_φ(W̃_S,YW̃_S)=0, rank 2} ≤ 2^{114}`.
    Two-point pencils: subset-product pair on a Möbius curve, `≤ √(E_XE_Z)`, reduced to a one-dimensional subset-product concentration
    `2^{−20}` — Halász `k=4` in `𝔽_r^×`; relation counts trivial (random) to 3× (structured). Residue: no point of `𝔽_r^2` carries `2^{37}`
    accidental 8-term relations. Halász in `ℤ/(r−1)` with constants: to be written.
46. **The `π`-pencil and (β″) (§164).** `[X]` §163(b) and (β′): the `π`-pencil `[Y^0]+α[Y^{61}]`, `ev_{y_3}+β ev_{y_4}` pierces
    `C(127,59)/128 = 2^{115.7}` pair parts at layer 1 with polygon record ratio; its layer-2 census is `≈ 308·2^{115.7} = 2^{124.0} = 0.94·C(128,62)`
    (exact at conductor 32). Correct residue (β″): layer-1-pierced rank-2 sets weighted by the compatible twists `m_S(m_S−1) ≤ 1122`.
    Extremal census at 8193 stays `1.35·C(128,62)` (margin 2.35 bits). Explicit moment inequality in any finite cyclic group proved:
    `ρ ≤ 2^{−24.85}·R_4^±/R_4^{triv} + 2^{−33}` at `n = 128`; closes coefficient-type pencils if `R_4^± ≤ 64×` trivial at the attacker's points.
47. **Twist invariants at conductor 256; (β″) as an aligned capture (§165).** Exact over all 170,688,000 pair-free 4-twists: `τ=e_3/e_1`
    has the 256 reflection fibres of 8064 and `≤ 40` elsewhere; the `β=0` invariant has all fibres 4. The polygon-ratio part of (β″) is
    the count of 61-subsets of `μ_{256}` with ≤ 1 odd point whose locator lies in `K_P` with rank 2 — the aligned capture at size 61; the
    `π`-pencil is the weighted defect `{y_3,y_4}` plus the constant-term condition; the constant term is the only non-collapsing linear
    capture with a polynomial fraction (`1/128`). Conjecture (β″ sharp): `≤ 2^{124.5}`, attained by the `π`-pencil up to a constant.
48. **The geometric form (§166).** Pierced ⟺ the line `⟨E_T,O_T⟩` (even/odd parts of the locator) meets the codim-2 kernel `K`; at layer 2
    the twist `c` is the line `δ = τ(c)β − I(c)` in the `(β,δ)`-chart of quadratics, the pair part is its annihilator point `q_S`, the line
    at infinity is layer-1 piercing, the reflection families are the 256 polygon-slope parallel classes. Cauchy–Schwarz (two lines meet
    once): `census_2 ≤ C(128,60) + 2^{88.3} + Σ_q (F(q)−1)N(q)` — all excess is collision of `S ↦ q_S`, and `F(q) = N_60(K/q)` is the aligned
    capture of the derived flat. Layer-2 safety ⟸ `5·Σ_aff(N_60(K/q)−1) + 308·Σ_κ(N_60(K/(Y+κ))−1) + … ≤ 4.1·C(128,62)`. Conjecture: no
    codim-2 flat outside an evaluation hyperplane at a label captures more than `2^{−7}·C(128,60)` (the `π`-pencil is extremal).
49. **Ideal pencils in closed form (§167).** For `K = q𝔽[Y]_{≤60}`, `q(X^2) = (X^2−s^2)(X^2−s'^2)`: a twist `c` of any size is forced iff
    `Π_{x∈c} μ(x) ∈ μ(ℙ^1)`, `μ(x) = ((x+s)/(x−s), (x+s')/(x−s'))`. Hubs (odd `F` with `q | B_F`) have every one-point sub-twist and superset
    forced; the five-set pencil's census is `5·C(124,60) + C(123,59) ≈ 1.35·C(128,62)`, exact up to accidental returns to the curve. The
    bad point of a pierced set is `[O_T mod K] ∈ ℙ^1`; an ideal pencil's census is a product-set size in `𝔽_r^×`. Random-point signed
    relation counts at `n = 128` are exactly trivial. `(★′)` BKZ-50 stopped; BKZ-40 evidence stands; certificate `≈ 2^{55}` nodes.
50. **Non-ideal pencils: the induced small pencil (§168).** `census(P) = Σ_j Σ_{|S|=62−j} N_j(P∘W̃_S)`, `N_j` the pair-free census on
    `Gr(2,j+1)^*` (polygon-only). Ideal pencils: constant induced pencil; `π`-pencil: degenerate induced pencil at `j=2` for `2^{115.7}`
    pair parts. Degeneracy at layer `j` costs `j−1` conditions; no constant-term construction reaches `j ≥ 3`; the layer-3 reflection
    family (`B_c ∈ span{(Y+κ)^2, Y}`) costs four conditions on the pair part. Final form of the safety half: for every admissible `K`,
    `Σ_j Σ_S N_j((K/W̃_S)^⊥) < 2^{126.86}`; heuristic value `1.35·C(128,62)`, 2.35 bits below.
51. **The shift recursion (§169).** `φ(W̃_S) = φ(YW̃_{S''}) − x·φ(W̃_{S''})` gives `P_n(φ) ≤ 1/(N+1−n) + P_{n−1}(φ, φ∘Y)`; a two-point
    functional at non-polygon points has zero-fibre `≤ 1/(N+1−n)` unconditionally (subset-product ratio anti-concentration, `1/69` at the
    prize); at polygon points the joint term is exactly the collapse count. The layer-1 census is exactly `(1/60)Σ_{S''}` of the polygon roots
    of the quadratic `Q_{S''}` (coefficients = minors of the `2×3` shift matrix), so `P(layer 1) ≤ 2/69 + P_59(D_1)`: `2^{−5.1}`, 0.6 bits
    (mean multiplier) to 2.5 bits (max) short of (β″-poly). Missing: `Q_{S''}` rarely has polygon roots beyond the constant-term mechanism.
    Layer-3 hubs complete at conductor 32 (five-hub, seven-hub, random).
52. **Möbius rigidity and the handoff (§170).** The record ratio of `S''∪{x}` is `M_{S''}(x) = (a_2−xa_1)/(a_1−xa_0)`; polygon record
    ratios are polygon incidences of a Möbius map; dihedral maps ⟺ the shift of the functional vanishes on `W̃_{S''}`, and identically on
    `𝔽[Y]_{≤59}` exactly for the constant-term functionals — the `π`-mechanism characterized. Residue: the point `(a_0:a_1:a_2)` on a
    three-incidence Möbius locus (`2^{45}` targets), the accident in final linear form. Session handoff: `notes/HANDOFF_O026_20260906.md`;
    scripts, bases and logs in `notes/o026_scripts/`.
53. **Signed relation counts at `n = 128` (§171).** Random point: exactly trivial. Odd polygon point: `1.49×, 2.44×, 4.18×` at `k = 2,3,4`
    (`ρ ≤ 2^{−22.8}`; the coefficient-type closure of §164(d) holds). Antipodal point: `7.9×, 30.5×, 116×` (all unbalanced counts equal;
    `ρ ≤ 2^{−18}`; harmless by pair-invisibility). Polygon+label: degenerate (`λ = 0` at the label). Data in `notes/o026_scripts/relk128.log`.
    Conductor-64 line classification finished: genuine-quadratic lines carry ≤ 5 points (five-set lines 9 sets), reflection lines 480,
    non-polygon `τ`-fibres 8 and 14 sets (`notes/o026_scripts/collin64.log`) — the hub classification holds at 16, 32, 64.
54. **The prize is not proved.** Every document says so in its last line; a later statement wins.

## The live frontier: O2ℤ, the gap theorem

The mechanism is settled and verified from the horizon (conductors 16–64): a line is a weight on the circle; a set pierces it
when the weighted configuration on the agreement set is silent at frequencies `1..a−1`; silence at a 2-power conductor is a
vanishing sum of roots of unity, hence antipodal pairing (Lam–Leung); for periodic sets the window halves at the base (§111,
§119(b)); the terminal object is a single silent record whose solutions are "periodic part + mirror defects" (§119(c)); the census
of every line is governed by the size of that terminal family, which is the staircase `3^{N/4}` up to a polynomial (§119(d)).

### NEXT ACTION (the sharp checkpoint)
**NS1001 (2026-09-06, `notes/PRIZE_PROOF_NS1001_20260906.md`), read before acting on NEXT:** the safety half quantifies over `𝔽_p`-pencils with no lift to `ℤ[ζ]`, so (O2ℤ)+(IB′) covers cyclotomic pencils only and non-cyclotomic pencils have no ring side at all (§1); distinct certificates are `(a−a_0)`-separated, `a_0` the pencil's joint rung — O026 §126(c) holds with `a−a_0` (§2); the core lemma holds for pencils over every field (§3); the only field-free rung is unique decoding, the safety half is a property of the prime with no feasible certificate, the attack has a `2^{84}` one, and the resolving statement is a subspace-design theorem over `𝔽_p` at exponential family size (§4). The characteristic-0 NEXT below is a sub-problem of that statement (cyclotomic pencils). **NS1001 §§7–10:** five further routes closed (§7), the geometric structure and the Elias transfer (§8, TERMINAL); **§9 the characteristic-zero transfer** — `\#P_a` is upper semicontinuous, "every pencil has `≤ B_a` pierced sets" is one first-order sentence, so a proof over `ℂ` gives the safety half over `𝔽_p` for every prime `p > P_0(n,k,a)` (ineffective); the ideal-dependence of the answer point is a small-prime phenomenon; the residual (B) is O2ℤ counted by sets plus its affine-space extension for interleaved codes over `ℚ(ζ_n)`; **§10** for quadratic pencils the certificate is a Möbius function of `ρ_S = Π(z−s)/(z'−s)` and the designed families' `𝔽_p`-fibres are `≤ 1 + M_p`, a knapsack count in the log-lattice (twin of `N_p`). No route to a named 256-bit prime is known. **§§11–20 and handoff:** the elementary reframing (colouring, null sets, fibre functions, transport, syzygies) and the smooth-domain unification (block-locator pencil, 2-adic profiles, antichain, fold tower); §20 reduces block rigidity in the affine branch under tiling to `s ≠ 1` per level of the fold tower (proved at `M = 2` via Poonen–Rubinstein, open for `M ≥ 4`); full context and endgame directions in `notes/HANDOFF_NS1001_20260906.md`.

**NEXT (after §170): read `notes/HANDOFF_O026_20260906.md`; endgame directions listed there (A: layer-2 certificate computations; B: the linear (IB) via Möbius rigidity; C: the ℂ-rigidity lemma; D: `(★′)` enumeration on a cluster; E: layer-3 geometry). Earlier: NEXT (after §169): polygon roots of `Q_{S''}` — structure vs accident (close the 0.6–2.5 bits); structured relation counts and conductor-64 classification (running). Earlier: NEXT (after §168): the linear (IB) for codimension-2 flats (aligned capture `N_60`); the `ℂ`-completeness of hubs at conductor 64 (running); structured relation counts (running). Earlier: NEXT (after §167): non-ideal pencils in the same closed form (the derived flats `K/W̃_S`); structured-point relation counts (running); conductor-64 classification (running). Earlier: NEXT (after §166): the aligned-capture bound for codimension-2 flats of `𝔽[Y]_{≤60}` (the linear (IB) isolated by Cauchy–Schwarz); classify layer 3 in the same geometric form; relation counts and conductor-64 data pending. Earlier: NEXT (after §165): the linear-capture structure theorem (inverse Littlewood–Offord for locators) behind (β″ sharp); relation counts `R_k^±` (running); (α) as point–line incidence in the `(β,δ)`-plane. Earlier: NEXT (after §164): signed relation counts `R_k^±` at n = 128 (running); the two-point four-term equation; general functionals; (α). Earlier: NEXT (after §163): write Halász's inequality in `ℤ/(r−1)` with explicit constants (k = 4, 5) for the subset-product of a Möbius image of the 128-gon; extend (β′) beyond two-point pencils. Earlier: NEXT (after §162): (β) via Halász in `𝔽_r^×` for two-point functionals (fixed-size version, explicit constant); classify structural lines at conductor 64 (running) and 256; (α) accident certificate at layer 2. Earlier: NEXT (after §161): effective threshold — compute `N^{(2)}_{max}(ℂ)` exactly and shrink the layer-2 certificate by structure; small-height lemma for lines at `j ≥ 3`; the `(★′)` jobs are evidence only (certificate `2^{55}` nodes). Earlier: NEXT (after §160): (★′) computing (to be banked as §161); no transfer trivializes the safety residue (§160). Earlier: NEXT (after §159): (★′) is computing (BKZ then exact enumeration in dimension 84; result to be banked as §160 with the certificate data); the safety half needs a quantitative structure theorem over `𝔽_r` or a global identity (§159(g)). Earlier: NEXT (after §158): the attack half at 8192 is a theorem modulo (★′), one exact SVP in dimension 84 with 61 bits of heuristic margin — run it if computation is authorized (fplll/g6k, hours). The safety half remains (IB′); its `|c| = 4` layer is a point–line incidence in `ℙ^2(𝔽_r)` between `2^{22}` twist points and `2^{124}` pair-part points. Earlier: NEXT (after §156): the ring-side bookkeeping for the middle monomial pencils needs the energy bound at every level of a six-level tower (order `j'−1` weighted records); the attack certificate is an enumeration; (IB′) has no route. Earlier: NEXT (after §155): the chain is ten steps with two conditions on `𝔭`; the budget is `ε*|𝔽| = 2^{126.86}`. Symbolic work left: the bookkeeping of §154's energy bound over all monomial minors (the characteristic-0 theorem), then general cyclotomic pencils (O2ℤ). The two conditions need certificates about `𝔭`: (★_{8192}) a `2^{84}` enumeration; (IB′) none known. Earlier: NEXT (after §154): run the energy bound through the tower for every monomial minor `(j, j')` and twist size `|c|` (coordinate bounds on the weights `ã_l`, power-mean `‖x^k‖^2 ≥ ‖x‖^{2k}` per level), summing the bounded-pair-free-part counts against `2^{128} − 2^{124.4}`: the characteristic-0 theorem for monomial pencils is this bookkeeping; then the general cyclotomic pencils (O2ℤ). Earlier: NEXT (after §153): the characteristic-0 theorem now rests on one named statement — exponential anticoncentration of the sign form `Q_Λ(ε)` (and its weighted analogues for larger twists) in the `ℤ`-basis coordinates of `ℤ[ζ]`: a Halász-type induction conditioning one sign at a time (`Q = ε_{λ_1}A_1 + B`) is the only route seen; the finite-field (IB′) is its reduction mod `𝔭` with free weights. Earlier: NEXT (after §152): the characteristic-0 theorem needs (L2) with weights: bound the number of pair parts `L ⊆ μ_{128}` (size `62 − j`) with a silent weighted record `Σ_i(−1)^ie_i(L)a_i = 0`, `a_i` from the twist, summed over twists `c`, below `2^{127.9}` — attack via the tower of (c): at each level the balanced part is free (`≤ 2^{N/4}` at the top) and the forced part is the ternary representative of a weight; then the same for general cyclotomic pencils (O2ℤ). Earlier: NEXT (after §151): the two remaining obligations are now named problems — (★_{8192}) a `2^{84}` bounded enumeration in the 128-dimensional ideal lattice `𝔭` (a computation, if authorized), (IB′) the second generalized Hamming weight of `C_𝒱`, closable only by classifying its small-support 2-dimensional subcodes (the O2ℤ program over `ℚ(ζ)`; open over `𝔽_p`). Ring side unchanged. Earlier: NEXT (after §150): the safety map at 8193 covers every line pierced by a full class or a sub-polygon class (rank-one words); rank-`≥ 2` words on a positive fraction of a class are locators on the rank-one variety, (IB)-type; what remains is (IB′) (field), ★ (field), and the ring-side closures (§149's digit law for `(0,j')`, level 2, (A1′)). Earlier: NEXT (after §149): ring side — extend the valuation method to `(0,j')` (digit law of the even power sums of `c`) and to level 2 (§144(a)); field side — (IB′) needs a global argument beyond the link dichotomy. Earlier: NEXT (after §148): (IB′) is now "the incidence hypergraphs `ℱ_c` are not design-like": a global argument is needed (the local Segre bounds saturate at one label). Candidates: the joint structure over all twists `c` sharing a core (the planes `Π_{T''}` for fixed `S` and varying `c` — the `c`-side Segre/Plücker geometry), and the second moment over the pencil of hyperplanes. Earlier: NEXT (after §147): §146(d)'s hypothesis is closed by §147; remaining: (i) the attack half's distinctness for the quadratic pencil with designed twists (★′); (ii) (IB′) — the accidental incidences, TIV-shaped; (iii) over the ring: `|c| = 4` designed twists with cyclotomic `q` (Lam–Leung), the multi-generator identities, (A1′). Earlier: NEXT (after §146): (i) the attack half at 8193 is now a quadratic pencil with designed twist curves (§146(e)(iii)) — its distinctness is ★ for products at a field point; (ii) `|c| = 4` over the ring: `q ∣ A_c − yB_c` with cyclotomic `q` is a vanishing-sum condition on 4 points, Lam–Leung; (iii) whether a quadratic form can vanish on all locators `\{W̃_S\}` without vanishing identically (§146(d)'s hypothesis) — the last structural gap before (IB′). Earlier: NEXT (after §145): the ring side is the only symbolic frontier left for the census-bearing pencils — (i) the multi-generator minor identities (§142(c): a two-level tower relation between `p_1(T'')` and `p_1(T''^2)` and their dilation conjugates; the target is a rigidity beyond Kronecker, e.g. via the fold identity `p_2 = p_1(T''^2)` on the difference `σ_3x − x^3`); (ii) level `≥ 2` (§144(a)); (iii) (A1′) as a polyphase-rank statement (§144(c)). The field side is (IB) (§145), TIV-shaped, with no known symbolic route. Earlier: NEXT (after §144): (iii) the field statement (IB) isolated with its equations, heuristics and the coincidence families (§145); then the ring side: the multi-generator identities (§142(c), §144(a)) and (A1′) as a rank statement (§144(c)). Earlier: NEXT (after §143): (ii) deeper levels and (A1′) (§144); (iii) the field statement (IB) isolated with its equations and heuristics, now including the gapped-twist and restricted self-pierced coincidence families of §143 (§145). Earlier: NEXT (after §142): (i) the sets `T ⊉ D` (§143): the missing defect points as free points on the polygon, via the augmentation `T ∪ D` pierced at rung `M+1−m` with `m` extra vanishing coefficients; (ii) deeper levels and (A1′) (§144); (iii) the field statement (IB) isolated with its equations and heuristics (§145). Over the ring, the multi-generator minor identities (§142(c)) need a rigidity beyond Kronecker (a two-level tower statement). Earlier: NEXT (after §140): the incidence bound of §140(d) — over the ring for cyclotomic words by Lam–Leung on the bilinear vanishing sum `⟨Ω(W',c), Φ⟩ = 0`; at the prize (`𝔽_p`-words) it is a hyperplane-section bound for the Plücker image of the 256-gon's subsets, the field-side residue in its final form. Then `T ⊉ D`, deeper levels, (A1′). Earlier: NEXT (after §139): (i) close §123's free-row pencils over the ring: show `a_1b_2 = a_2b_1` (§139(d)) has no solutions with `|c| ≥ 4` by Lam–Leung on the product identity, and that sets not containing the defect `D` carry no census (§128(c) alignment); (ii) push the lift-minus-point descent to deeper levels (`μ_{M/4}`-periodic minus a point, four collapsed rows); (iii) (A1′); (iv) the field: the balancing steps are TIV-type accidents at conductor 256. Earlier text: `[X]` Claim A is false (§138(c)). NEXT: (i) prove (A1′) (§138(f)): a coset-free self-pierced `U` contains a `μ_{M/2}`-coset up to `f(q)` points (isotypic splitting of the two codes of §138(b)); (ii) the smallest object: bound the distinct certificates `g(0) + Σ_je_{2j}(c)g(j)` over `(W' ⊆ μ_{128}, c ⊂ μ_{256}$ pair-free, $|c| ≥ 4)` satisfying the two identities of §138(e) — over `ℤ[ζ_{256}]` by Lam–Leung rigidity of each product of sums, then mod `p`; this is (S1-rec) at the base conductor and the whole residue of the census-bearing lines at 8193. Superseded text:** Prove Claim A (§137(c)): no polynomial `g̃(X) + X^{|S|−1}Γ(X^M)` with `\deg g̃ ≤ |S|−M−1`, `0 ≠ Γ`, `\deg Γ ≤ q < M`, vanishes on a set `S ⊂ μ_n` lying in `k ≥ q+1` cosets of `μ_M` with `1 ≤ |S ∩ \text{coset}| ≤ M−1` each and `|S| > M` — closed for `|S| ≤ M` and `q = 1`; use the rotations `U ↦ ωU` and the coset-by-coset reduction `Ψ(X, z_i)|_{S_i} = 0`. This closes (S1) for words on one residue class mod `M` at rung `M+1` over every field (§136(c)). Then §138 (several residue classes, rungs in `(M, 2M]`) and §139 (general pencils). Then general words: (BAL`_j`) for long words (§135(e)): a middle gap of `a−1` consecutive records of `T ⊎ R̂` forces the power sums off `Mℤ` to vanish below `d` up to bounded defects, `M = 2^{⌊\log_2(a−1)⌋}` — the per-residue-class convolution form for words on one class mod `M`; for short words (`r ≤ a`) the free-point route (§§133–135) is the tool — equivalently the PTE rigidity: a multiset `Y` with `σ̃_cY` and `Y^c` agreeing to order `(d−1)/c` for every odd `c` is `μ_M`-symmetric up to a bounded number of points (proved when `r(r+1) ≤ d−1`, §134(b)) — equivalently (S1-rec) (O026 §126(d)): for every pair-free twist `U ≠ ∅`, the twisted base pair `(ℓ_e^U, ℓ_o^U)` with a shared certificate has census, summed over `U` of a given size, at most a constant times the class size — then (S1) follows by induction on the rung, giving at rung 8193 at most 14 classes (§124(e)).** Everything else on the integral side is now a theorem: pencils pierced by a whole class are
classified (§124(d): census `C(N,r)` below the bracket edge, ternary at it, 1 beyond; the rank-one lemma and the pair-variation
nondegeneracy for `r ≤ (N−3)/2`), so the safety half is exactly the inverse statement that a pencil cannot be pierced by many sets
outside a few classes. Attack it in the recurrence/annihilator form (§121: `V_T ∈ Ann(s)` for a two-generated module; for pencils, the
wedge of the two window maps), with the tools that are proved: the distance bound `|T ∩ T'| ≤ t − a` for distinct certificates (§122(b)),
the energy-defect theorem for rows with a low-index coefficient (§122(c)), the decimation of the recurrence (§121(e)), the shell and
mirror theorems. The margin is 3.8 bits (§123): no polynomial loss is affordable. On the attack side, ★ (distinctness of ternary sums
mod `𝔭` at conductor 256) is unavoidable at 8192 (§124(e)). Symbolic derivations only; no experiments or counts (instruction of
2026-09-06).

Do **not** re-derive: §115(b), §116(a)–(b), §116(e), §117(a), §120(b), §121(a),(e), §122(b),(c), §123(b), §124(a)–(d) — all `[P]`.
On the residue: a BKZ run is a search, not a certificate (§120(a)); do not launch the `2^{68}`–`2^{84}` enumeration.
Do not repeat the norm/product-formula (Liouville) argument at any level of the prize's tower: it cleans a level only when
`|U_k|^{φ(n_k)} < p`; with all of a level's primes it is the floor 16 of §125(d) (§130(a)). Do not repeat any norm- or
uncertainty-based bound on TIV beyond the floors `16` and `⌊h_k/2⌋+1` (§130(b)).
Do not repeat Newton–Galois on a word of degree `d > a`: it yields swap classes indexed by the free low records, not a count (§131(e)).

## What is proved and harnessed (do not redo)

| result | where | harness |
|---|---|---|
| ℤ-safety(3), every prime power | O026 §§79, 86; `THE_GEOMETRIC_PROOF.md` | `experiments/o026ce_geometric_proof.py` |
| unit criterion, rigidity of 12, alignment `[M]` | §§97–98 | `o026cg_alignment.py`, `o026ch_unit_criterion.py` |
| TIV count in the dense regime; sparse-regime audit; ideal-lattice form | §§101–104 | `o026ck`–`o026cn` |
| one bracket up certified by Minkowski; per-prime residues | §§106–107 | `o026cp`, `o026cq` |
| O2 in closed form; fold → conic; integral/modular dichotomy; trace of a unit; Barker | §§109–114 | `o026cs`–`o026cx` |
| two-term lines, answer point `a* = 8193` | §115 | `o026cy_two_term.py` |
| periodic side of O2 closed; Galois shells; ground truth `(16,8,4)/𝔽_17` | §116 | `o026cz_periodic_lines.py`, `o026cz_ground_truth16.py`, `o026cz_ternary32.py` |
| reciprocal lines; silent middle record; gap theorem stated | §117 | `o026da_reciprocal.py` |
| ground truth, every line, `𝔽_97`/`𝔽_113`, rates ½ and ¼ | §118 | `o026db_ground_truth_pairs.py` |
| the descent; terminal family at `N = 16, 32` | §119 | `o026dc_descent.py` |
| lattice cost reconciled; terminal family at `N = 64`; mirror theorem; decimation | §120 | `o026dd_terminal64.py` |
| the annihilator module; (SPLIT); decimation of the recurrence | §121 | none (symbolic, by instruction) |
| apolarity; distance `⟹` bracket; energy-defect theorem; the unit rows | §122 | none (symbolic, by instruction) |
| the pencils: Bezoutian form, free-row pencils, fibre-free census, 3.8-bit margin | §123 | none (symbolic, by instruction) |
| pencils on a class classified; rank-one lemma; (ND₂) by pair variation; ★ unavoidable at 8192 | §124 | none (symbolic, by instruction) |
| TIV in hand: exact even/odd descent; level-wise TIV; the field content located | §125 | none (symbolic, by instruction) |
| the pencil descent: twisted base pencils with a shared certificate; (S1-rec) | §126 | none (symbolic, by instruction) |
| the four tools on (S1-rec): Kummer law of a line, chord product, energy stops at `j = 4`, additive energy | §127 | none (symbolic, by instruction) |
| the overlap: augmentation for every line; set and line as one configuration; aligned defects bounded | §128 | none (symbolic, by instruction) |
| the places of the descent: transfer determinant a 2-unit; spectral split; twist's odd frequencies nonzero over `ℤ[ζ]`; reach of the norm transfer | §129 | none (symbolic, by instruction) |
| the twist condition directly: RS-code form of TIV, BCH floor, Wronskian theorem, shadow form | §130 | none (symbolic, by instruction; one identity check in-text) |
| the fibre theorem: Padé form of the star, swap classes, class-constant certificate, census `≤ 1` for words of degree `≤ a` | §131 | none (symbolic, by instruction) |
| alternatives to counting: distance dichotomy, cores and fibres, torsion-coset framing | §132 | none (symbolic, by instruction) |
| the free points: middle gap = bottom gap with `d−a` free points, certificate = first discrepancy, fold hyperbola | §133 | none (symbolic, by instruction) |
| Galois-equivariant free points: polygon free points and periodic pierced sets for `r(r+1) ≤ d−1`, census bound; odd-rung certificate | §134 | none (symbolic, by instruction) |
| (GN) subgroup; Galois-generated power sums; odd part of `Y`; top-supported words closed; regime map | §135 | none (symbolic, by instruction) |
| the block theorem: decimated words at rung `M+1`, invisible twists, self-pierced residue, field-independent reduction | §136 | none (symbolic, by instruction) |
| self-pierced sets: three forms, `|S| ≤ M` and `q = 1` closed, Claim A stated with codimension `M−q−1` | §137 | none (symbolic, by instruction) |
| the finer layer: `[X]` Claim A, factorization and two-MDS criterion, half-coset counterexample, self-similarity to (S1-rec) at the base conductor | §138 | none (symbolic, by instruction) |
| the finer layer closes over the ring: lift-minus-point descent, (A′),(B), Lam–Leung `|c| ≤ 2`, census `≤ 2^{125}` for the class-0 two-term line; free-row pencil reduction | §139 | none (one identity check in-text) |
| the census-bearing pencil reduced: attacker's free coefficients, small twists, Plücker incidence for half-coset twists, the map | §140 | none (symbolic, by instruction) |
| Plücker coordinates of `T''`: monomial pencils ⟺ one minor of the even/odd record matrix; `(0,1)` closed by Newton–dilation–Kronecker | §141 | none (symbolic, by instruction) |
| one free point, two silent records: augmentation lemma, `E − yO ∈ K_φ`, tower generators, structured attacks, (IB), self-similarity | §142 | none (symbolic, by instruction; two identity checks) |
| the unaligned sets: completion at rung `M+1−m`, evaluation rows, aligned certificates for small/independent twists, gapped and restricted self-pierced residue | §143 | none (symbolic, by instruction; toy identity check) |
| deeper levels (codim `2^k−1`), `(0,1)` at level `k` as free points, polyphase form of self-piercing, level-`k` unions, (A1′) as rank | §144 | none (symbolic, by instruction; exact identity checks) |
| the field statement (IB) isolated: three forms, sizes, heuristics, why no symbolic tool reaches, obligations | §145 | none (map; binomial formulas) |
| quadratic pencils force twists: `|c| = 2` bound, multiplicativity, `q ∣ A_c − yB_c`, designed twist-classes, extremal census `≥ 1.25·C(128,62)`, (IB′) | §146 | none (symbolic, by instruction; exact identity checks) |
| locator-spanning theorem: symmetric powers of subset locators span; forcing on an `(m+2)`-sub-polygon ⟹ forcing everywhere | §147 | none (symbolic, by instruction; exact identity checks) |
| link dichotomy: Segre-quadric model of one-label extensions, `≤ 2` or full star, propagation, `|ℱ_c| ≤ 2C(124,m−1)/m` | §148 | none (symbolic, by instruction; exact identity check) |
| valuation method: `(0,2)` minor impossible over `ℤ[ζ_{256}]` by 2-adic valuations of `6p_5 = 5p_3(p_2+2P)` | §149 | none (symbolic, by instruction; identity checks) |
| block theorem for arbitrary directions `Δ`: `\mathrm{row}_i = Σ_λ g(λ)(V_UΔ)_{i+λM}`, `Δ`-self-pierced residue | §150 | none (symbolic, by instruction; exact identity check) |
| the two counts as problems: `N_p < 2^{74.9}` (ideal-lattice enumeration), `d_2(C_𝒱) > |𝒱| − 2^{127.88}` (GHW / Max-2-Lin); ★ not needed | §151 | none (reformulations; constants) |
| ring side is a count: explicit twisted family for `(e_0,e_3)`, pair split, (L1) for `k=2`, towers, corrected map | §152 | none (symbolic, by instruction; identity check) |
| (L2) for the second record: exact first-record count, sign form `Q_Λ(ε)`, quadratic Littlewood–Offord bottleneck, local bound | §153 | none (symbolic, by instruction; identity checks) |
| energy bound: `‖x^2‖^2 = ` fourth moment of embeddings `≥ ‖x‖^4`; `e_2`-silent pair-free part `≤ 18`; count `≤ 2^{99.3}`; tower | §154 | none (symbolic, by instruction; exact identity checks) |
| chain in final form; budget `ε*|𝔽| = 2^{126.86}`; ten steps; two conditions on `𝔭`; corpus reconciled | §155 | none (map; constants) |
| monomial fibres, `|c|=4` identity, attack certificate price (`ℓ^1` bound, `π^2/9`, moments fail) | §156 | none (symbolic; identity checks; numerical constants) |
| attack at 8192 on 82 pairs: gadgets, census `3^{82}`, (★′) rank-84 lattice, generic absence, one SVP certificate | §157 | none (symbolic; toy identity check; constants) |
| (IB′) at `|c|=4` as point–line incidence in `ℙ^2(𝔽_r)`; net of quadrics | §158 | none (symbolic; identity check) |
| the problem from all its faces: four places, three structures, prime, rank, margins; coset and height lemmas | §159 | none (map) |
| the transfers: catalogue; bounded-height lifting; smoothness kills Frobenius | §160 | none (map; two lemmas) |
| the layer theorem; allowance equation; ineffective universality; (★′) cost | §161 | identity check (conductor 16, 𝔽_97); BKZ evidence only |
| structural lines at layer 2: five-set and reflection identities; residue split | §162 | collinearity classification at conductors 16/32/64 mod 61-bit primes (C); symbolic 5-set check |
| layer-1 census is the crux; (β′); Littlewood–Offord reduction | §163 | fibres at conductors 16/24 (exhaustive), `R_2` at 32/128 |
| the `π`-pencil; (β″); explicit moment inequality | §164 | `π`-pencil exhaustive at conductor 32; numeric constants |
| twist invariants at 256; (β″) as aligned capture | §165 | exact fibres over all pair-free 4-twists of `μ_{256}` (C, 61-bit prime) |
| the geometric form: even/odd lines, `(τ,I)`-arrangement, Cauchy–Schwarz collision reduction | §166 | none (symbolic) |
| ideal pencils: `μ`-curve, hubs, certificate mod `K`, product sets | §167 | identity checks at conductor 32; relation counts (random point) |
| non-ideal pencils: induced small pencil, self-similar census, degenerate loci | §168 | none (symbolic) |
| the shift recursion; two-point anti-concentration; layer-1 = polygon roots of `Q_{S''}` | §169 | exact identity checks at conductor 32; layer-3 hub census |
| Möbius rigidity; constant-term characterization; handoff | §170 | none (symbolic) |
| signed relation counts at `n=128` (four points) | §171 | `relk.c`, 61-bit prime, ~50 min per point |

Lean (`Proxigap/`): the reduction MCA ⇒ list kernel, interior/Newton majorization, the `R_2 = 2s²−s` energy — std axioms,
0 sorry. Root `Proxigap.lean` is shared; do not commit it without sync.

## Corrected / do-not-repeat

- **(2026-10-13, lane §§204–238)** The suggestion to prove the depth ceiling by Stickelberger with several Gauss sums (session chat) is struck: that family gives floors only (above). The staircase is a floor and may be proved that way; the ceiling may not. Also struck: the two-sided half-turn law (§235 `[X]`), the midpoint-shadow lemma, the Puiseux-splitting mechanism, the naive dyadic stack extension (see CHECKPOINT 6).
- THE_PROOF §9 / CHAIN_PAPER Theorem B / PRIZE_GRAPH §1 answer point `a* = 2^{s*−1}+1` — **one bracket too optimistic** (§115).
- "Two-term lines do not beat the coordinate line" (§109/§112) — true only at conductor 16, `[X]` as a statement (§115(c)).
- "The coordinate line is not extremal at ρ = ½" (§110(b)) — a modular accident at `p = 97`, retracted (§112).
- "No pair-free set is flat" (§97) — false at `n = 2, 3, 7` (Barker), retracted; the sporadics are Barker sequences (§114).
- The naive 2-gap lemma "`e_u = e_{u+1} = 0 ⟹ μ_2`-periodic" — false with defects (§119(a)); the gap theorem is about census.
- §119's (L2) bound `N^{O(1)}3^{N/4}` on the terminal family — **false** at `N = 64` (§120(b)); the family is binomial, `2^{0.52N}`.
- "One BKZ run decides the residue" (corpus) — a search guarantee, not a certificate; BKZ-40 does not even reach the Gaussian heuristic in dimension 128 (§120(a)).
- Every margin computed on `x^k` lines (§§119–122: "33 bits", "`2^{67}` vs `2^{128}`") — **`[X]`**: pencils leave 3.8 bits (§123). The ground truths of §116(c), §118 tested `x^k` lines only.
- The certified enumeration for O3 at BLS12-381 `r` costs `≈ 2^{84}` nodes on a BKZ-40 basis — do not launch it (§108 addendum).
- **Read `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md` before working on the growth law.** It names the open step
  as `(T2)` (the `Q`-law) and the needed shape as `(T4)` (an *upper* bound on `v₂(e_j)`, which proves `(K1)` outright), and
  its review lists the one upper-bound-shaped tool found (KMM 2013 Lemma 5). NS1004 §§1–10 re-walked that wall in three
  coordinate systems without citing it (NS1004 §11, `THE_SYNTHESIS.md` §9 third pass).
- **`(T4)` is already proved at `j = 1`** — `notes/ORCH_the_submask_inversion.md` Cor 35.1, `v(e₁) ≤ h−1` or `e₁ = 0`
  (2026-08-11), with Thm 34 identifying the zero locus as the antipodally closed sets. **And its own §0(b) names why it
  stops: only `j = 1` is wraparound-free.** Read that note, and `ORCH_the_valuation_ladder.md` (Thm 41) and
  `HANDOFF_ONE_VALUATION_20260828.md`, before any further work on `(T4)` — none is cited by NS1003/NS1004/O026.
- `[X]` **§58's `5h/2 − 6` is not an Iwasawa `μp^a + λa + ν`**, and **`q`-Lucas is vacuous on `binom(h,l)_ζ`** — the two
  tools most obviously suggested by `(T2)`'s shape are both already closed by the 2026-09-08 review.
- **The Stickelberger / Ax–Katz / McEliece / Moreno–Moreno / Adolphson–Sperber family gives LOWER bounds only** — floors,
  not ceilings. It provably cannot supply `(T4)`. Documented dead end, do not re-search it.
- **Read `THE_BOOLEAN_CHART.md` and `corpus/views/ATLAS.md` before naming a tool as a lane's own.** NS1004's "π-basis
  valuation trick" is `M.escape_digit_law` (O026 §38), banked `PROVED` a week earlier; only its generalization to every
  `j` and every prime power is new (NS1004 §10, `THE_SYNTHESIS.md` §1b). Third such re-derivation in the campaign.
- No sup-norm Fourier bound certifies TIV-freeness in the prize's sparse regime (§103); the 3-adic unit laws were retracted
  at larger conductors (§§71–74).

## Scope discipline

The Johnson bound is proved, so deployed FRI/STIR soundness is not at stake; the open core is the above-Johnson-to-capacity
frontier at the exact answer point. Work symbolically first; measure only what has no closed form; run every census from the
horizon (the smallest conductor where the phenomenon is visible) before stating a closed form. Every new result: a numbered
section before `## AUDIT` in the round note, an audit row, a chart bullet, a passing harness in `experiments/`, then commit and
push (`AGENTS.md`). Retractions stay in the text with `[X]`; nothing is deleted.

## Reading order

`LANDING.md` → `PRIZE_GRAPH.md` (§1 answer point, §1½ the safety proof, §2 the graph) → `THE_GEOMETRIC_PROOF.md` →
`THE_BAND_THEOREM.md` → `notes/PRIZE_PROOF_O026_20260902.md` §§109, 115–119 → `THE_GENERAL_CHAIN.md` (the ledger) →
`THE_BOOLEAN_CHART.md` §16. Older tracks (`cover_note.md`, the monodromy execution, `SAFETY_2ADIC.md`) are superseded where
they conflict; a later statement wins.
