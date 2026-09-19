# HANDOFF — second and third sessions of 2026-09-19 (orthocentre note §51–§153)

*Supersedes the addenda §6–§7 of `notes/HANDOFF_20260919.md` (that file still indexes §0–§50). Everything below is in the repository, committed (last commit
`e85a88e4` + this file), nothing pushed. Status tags as in `AGENTS.md`.*

**The prize is not proved. `(K1)` is not proved. (R), (K), Step B, `(★′)`, (O3)–(O6) are open.**

## 0. Read first

1. `notes/THE_PARAMETRIC_FRAME_20260919.md` — one page: the parametric statement, nine mechanisms M1–M9 as lemmas, the two missing theorems **(R)** rigidity over
   `\barℚ` and **(K)** independence at the prime, how the answer falls out, and the fundamental question.
2. `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` §78 (audit against O026), §91 (**(BF) is false**), §105 (what has to be pinned down), §106–§107 (the fold-closed
   invariant: found below `w = 1`, not above).
3. `PRIZE_GRAPH.md` and `notes/HANDOFF_O026_20260906.md` for the campaign's scoreboard (the authoritative list of open items).

## 1. The fundamental question (§105)

*When roots of unity of `2`-power order cancel additively, is the fold the only reason — and does reduction modulo the prime add nothing in the worst case?*
To pin down, in order: **(R)** an inductive invariant closed under the fold *and* the colour split (see §3 below for what is known); **Step B**, the exact count of top
classes on one line against `6.84` (the generic bound misses by `0.04` bits; the budget is a Hamming ball of radius `≈ 62.8` in `\{0,1\}^{128}`, §86);
**(K)** the worst-case lattice statement at the specific prime (not uniform in the prime: Goldilocks `p = N(1 − 4ζ^{10} + 2ζ^{21})`, §72) and the one enumeration for `(★′)`.

## 2. Proved this day `[P]` (believed new unless marked; none of it proves the prize)

| § | statement |
|---|---|
| 51 | `e_2(T), h_2(T) ≢ 0 \pmod 4` for every pair-free `T`, every `m`: the cross chords between the two colour classes sum to the product of their centres of gravity. With O026 §79 (`e_3 ≠ 0`) and the mirror law: no record vanishes for `|T| ≤ 7`. |
| 54, 58 | spin ladder: an accident is a path of forced spins from `p \mid N(α)`; free node costs `p^2`; accident primes per record `≈ (h/f)p^{−f}`, the split prime is the worst case. |
| 59, 85, 104 | normal forms: `L_T = ∏_B(Y^{|B|} − c_B)` over maximal `2`-adic balls; `p_j(T) = Σ_{|B| \mid j}|B|c_B^{j/|B|}`; Lucas = the fold. |
| 62, 89 | exact alias law: `P(T\text{ pierces}) = (1+p)/(1+p^a)` projectively (`= [a]_p[2]_p/[2a]_p`, points of the Segre surface), `(p^a−1)/p^{2a−1}` for finite `γ` (`[X]` corrects §10 by `1−1/p`); compound Poisson. |
| 64, 103 | certificates are eigenvectors of the Hankel pencil `H_u + γH_w`; three spectral regimes (the prize rung is in the continuous one); for `t ≤ N/2` a fold carries at most two bad `γ`. |
| 67–68 | on two-term / mirror lines the bad `γ` are ratios of consecutive records of the folded set `=` ratios of residues; `B(\hat n, s)`; the window path `γ_{s+1−l} = J(γ_l)`, `∏γ_l = e_s`. **Special cases of O026 §§115–116, 136, 169–170 (§78).** |
| 69 | duality `\dim\mathrm{Lines}(F) = h^1(Z_F)` (special point sets on (γ-line) × (polygon)); fold doubling `\mathrm{Lines}(F) ≅ \mathrm{Lines}(F')^2`, `(n,N,a) ↦ (n/2,N/2,a/2)`. |
| 70, 81 | a `(3,2)` line **is** three chords; certificates = members of the net `⟨Q_2Q_3,Q_3Q_1,Q_1Q_2⟩` with three polygon roots = collinear triples on a `3`-nodal quartic; concurrent case `≤ 3` bad `γ` by Theorem O. Pole lemma: a positive-dimensional family forces `p_{r,r+1} = 0` or `P_r(η) = 0` at a root of unity or a chord on the polygon (`0` exceptions on `4 580` integer lines). |
| 75 | large-field theorem: every rung `a ≥ 2` is safe once `\log_2p ≥ 128 + \log_2\binom n{N−a}` (`≈ 10^6` bits at the prize); why the circle method cannot close the gap. |
| 79, 100, 107 | parity/sign: `ι` (sign) acts on the index parity of records, `τ` (Galois half-turn) on their value parity, both through the fold character `χ`; four pure Klein components; residues free on full fibres, locked on half fibres (`Λ^- = xΛ^+`); all sign dependence is the multiplicative character `B_N = ∏(1−yz)/(1+yz)`; mod `4` it is additive, and "some section has `e_j ≡ 0 \bmod 4`" `⟺ κ_j(A) ∈ V_j(A)` (`𝔽_2`-linear). |
| 99 | Ramanujan sums `c_{2^k}` are the Haar wavelets of the tree (ternary word = top-octave details); explicit formula `\frac1nΣ_{d\mid\gcd(n,t)}(−1)^{t+t/d}c_d(s)\binom{n/d}{t/d}` for a root-of-unity row. |
| 106 | **saturation identity** `\min(w(e_j(T^2)),1) = 2\min(w(e_j(T)),½)`; `(TD_{2^{−K}})(T) ⟺ (TD_1)(T^{(K)})`: the fold-closed invariant for all depth below `w = 1` is the first-digit law on multisets. |
| 109 | arcs in closed form (Gaussian binomials): exact depths, (TD) for arcs `= (n−1)G(n) ≤ 3Σ_{m<n}G(m)` (checked to `2^{16}`). |
| 111–113 | the polygon is the orthoplex in `ℤ^h`, pair-free sets its faces, chords the root system `C_h`, `ζ` the Coxeter element of `B_h` (exponents = sheets); orbits of a prime (rotate, reflect, conjugate, squeeze); both "squeeze to a line" limits. |

**Added after the first version of this handoff (§114–§115).** `[C]`, measured: **(RH), the Routh–Hurwitz criterion of the polygon** — for pair-free `T` every Hurwitz minor `Δ_k(T) = s_{δ_k}(T)`, `k ≤ |T|`, is non-zero
(exhaustive at `μ_{16}`, `|T| ≤ 5` at `μ_{32}`, random to `μ_{128}`); given (RH), Routh's array of any `T` has `|T^{pf}|` regular rows, then a zero row whose auxiliary polynomial is `L_{sat}(Y^2)` (the fold `=` Routh's second singular case).
Dictionary: `(K1)` = Stodola, (TD) = Hadamard at `2`, (R) = Kharitonov/edge, (K) = robustness of the vertex result, `δ^*` = a Wald maximin value; a line is a root locus with gain `γ`, structure = synchronised branches.
`[T]` Exhaustive toy game `(8,4)`, `a = 2`: `V = 7, 6, 6` at `p = 17, 41, 73`; the `280` maximisers are exactly the double triangles `W_S ∩ W_{S'}` (the sparse component of `THE_SECTION_FREE_FRAME` §2, twice); two-term lines give `4`.
`[C]` up to `⌊(N−2)/(a−1)⌋` simplices per line, `≈ N^2/a ≈ 2^{25}` at the prize (negligible, but `64×` the single-component figure).

§116: the horizon ring is ANF with a carry (`w_i^2 = w_{i+1}`; Boolean `w_i^2 = w_i`, Reed–Muller `w_i^2 = 0`); without the carry records vanish (every affine subspace), with it never: the first-digit law is a statement about the carry.
NAND-universality cannot prove anything here (complete clones have no invariants; the full adder with constants is complete; without constants its only invariant is the mirror law).

§132, the toy game at `(16,8)` (large prime, projective count): `V(a) = t+1` for `a ≥ 5` (one simplex `W_S`, `|S| = t+1`); `a = 4`: every one of the `1 009 008` double-simplex lines has exactly `10` over `\barℚ` (exhaustive at `p = 97`, the `40` elevens are aliases), bracket `[10, 16]`;
`a = 3`: **a line in four simplices, `24` bad points, prime-independent, no affine symmetry** (`\{0,1,8,10,12,15\}, \{0,3,6,10,11,13\}, \{1,4,6,9,13,14\}, \{2,6,7,8,13,15\}`) — an exact family that none of period / mirror / sign row explains; `a = 2`: `≥ 206`. Two-term lines: `0,0,0,4,4,40`. At this size sparse lines win every rung; the periodic regime needs `n/M ≳ 12` (`(32,16)`, `a = 4`).

## 3. Refuted or retracted this day `[X]` — do not retry

- **(BF), the butterfly inequality, is FALSE** (§91): `T = \{4,7,8,12,18,26,28,34,47,54\} ⊂ ℤ/64`, `D(T) = 74 > 48 + 8 + 16`; first failure at conductor `64`; (TD) itself unviolated.
  Exact structure at two odd points: `v(e_j) = \min(δ_j, β+α_{j−1}) + [\text{tie}]`, `δ_j = v(e_j(S ∪ \{±ρ\}))`. Violations occur only when a child has `≥ 2` quarter-turn pairs (§96): the fold *creates* antipodal pairs.
  Recorded also in `THE_TOTAL_DEPTH_LAW` §3½ and the parametric frame.
- Generalised non-lacunarity ("support of `L_T` = subset sums of ball sizes") false: `612/32767` at `n = 16` (§85). Balls of different sizes interfere.
- Termwise half-octave law false (§106) — the campaign's refuted per-octave law again. Section-maximised depth is not an invariant either.
- "No record `≡ 0 \bmod 4`" holds through `h = 16` (358 cases, linear algebra) and **fails at `h = 32`** (wall family, `j = 15`, §107): the second-digit statement must be a bound.
- "Troubling line ⟺ degenerate folded conic" is exact on the `364` sparse lines at `(16,8)` and **false at `(3,2)`** (`593` exceptions, §94); "troubling ⟺ meets the poles" does not discriminate (§95).
- **Routh's algorithm as an induction on degree for (TD₂)** (§114, added after this handoff was first written): termwise Fischer false (4-arc); the law along the Routh orbit false
  (`516/6435` at `n = 8`); the tail law `Σ_{j≥k}v(e_j) ≤ v(Δ_{n−1}/Δ_{k−1})` holds for `n ≤ 7` and fails exactly twice at `n = 8` (`\{0,1,4,6,9,10,11,15\}` and its mirror: `D = Ω = 52`, `v(e_4) = 28`).
  Kept from it `[P]`/`[T]`: (TD) is Hadamard's inequality for the Hurwitz matrix read at the place `2`; `Δ_k = Σ_{|S|=k}e(S)\mathrm{Vand}(S)`; Routh `=` `c^2`-weighted deletion, pivot ratio `=` mean centre of gravity of the complements; `n` even: every second pivot a unit.
- RH / Bost–Connes / circle method / "cosmological prime" readings give totals, averages and laws, never the accidents of one prime (§60, §61, §63, §75). Refined symmetric-record prediction of §58 overshoots (twist unresolved).
- Single graded products do not reach `(K1)` beyond degree `2` (§52).

## 4. Next actions

1. **The invariant above `w = 1`** (§107): run the `κ_j ∈ V_j` criterion at `h = 32` over structured folds to map which `(A, j)` admit a mod-`4` zero; look for the bound (not non-vanishing) that is inherited through `E_{T_0} = E_{S_0}E_{ζU_0}` and carries `q` (quarter-turn pairs) alongside `D` (§96).
2. **`(TD_1)`/(TD₂)** in the horizon (§106, §109): the first-digit law on multisets — elementary, unproved, and by the saturation identity it carries every truncated law.
3. **Step B** in the language of §70 and O026 §169: three chords / nodal quartic at `t = 3`; then the quadratic-per-`59`-set at the rung.
4. `(3,2)` non-concurrent chords: `O(1)` collinear polygon triples on a `3`-nodal quartic outside diameter pencils, parallel classes, mirrors — (I) with a usable constant.
5. Carry-overs from `HANDOFF_20260919.md` §5 (audit of the `14·\mathrm{Area}` bound; pencil statement for all petal sizes).

## 5. Index of the day's sections (orthocentre note)

§51–52 degree-`2` theorem, graded products · §53, 57 figures · §54–55, 58 spins, the two ends of the tower · §56, 59 sweep to capacity, octave types · §60–63, 65, 71–77 places, Proth form,
Goldbach/Helfgott, prime/coprime · §64, 66–70 Hankel pencil, Proth-shape lines, residues, duality, `(3,2)` · §78 audit · §79–81 Klein group, inductions, pole lemma · §82–90 cube, packings,
tiling, spheres, surface tension · §91 (BF) false · §92–93 short vectors, energy ledger · §94–96 folded conic, poles, which axis is folded · §97–104 waves, Haar, baseband, carrier, frequency
domain, residual frequencies · §105 the fundamental question · §106–107 the invariant · §108–110 lacunary series, the horizon, centres of gravity · §111–113 orthoplex, prime orbits, squeezing · §114 Routh's algorithm · §115 stability theory, root locus, Wald's maximin · §116 Boolean ring / ANF / NAND · §117 carry = generate/propagate/kill · §118 chirality, positivity = resonance · §119 bits, mod 8, fold paths · §120 phases at infinity and at the singularity · §121 Theorem O as an iff (true for every even `n` with `3 ∤ n`, `n ≤ 36`; fails at every multiple of `6`) · §122 words as qudits (line `=` Pauli error, `γ =` mutually unbiased basis) · §123 the ternary torsion `1+ω+ω^2 = 0` (the gate for every failure of Theorem O; every `3` here is `1+2`) · §124 Pythagoras on roots of unity (`ℤ[ζ_n]` cubic iff `n = 2^m`; at `ω`: `a^2−ab+b^2`) · §125–126 the cube one and two dimensions below (cancellation becomes reinforcement; the dyadic spectrum is injective) · §127 Platonic solids `= \{3,N\}`, `N = 3,4,5`; the polygon is one vertex, its symmetry group a cusp stabiliser · §128 Petrie polygons (the domain `=` Petrie polygon of the orthoplex; the horizon's Petrie polygon `=` the Fibonacci element, `φ ≡ ω \bmod 2`) · §129 the fold creates the symmetries (kernel of each fold on the problem's group `= ⟨ι,τ⟩`; special numbers `=` residue counts `× 2^{\dim}`; the fold kills all units iff `N \mid 24`) · §130 Fermat/Thabit/Mersenne `=` (hyperbola or circle) × (`κ = 1` or `3`); the prize prime is on the hyperbola with a generic `223`-bit `κ` · §131 `p = κ2^v` forces `p = 2`: the flat case is characteristic `2` (many folds, ternary relation `x+y+(x+y)=0`, `(K1)` false there) · §132 the toy game at `(16,8)` · §133 lines over the prize prime, polarity centre `↔` infinity, the three conics as `ℙ^1` with `2, 1, 0` punctures · §134 least action: depth `=` min of an order ideal, fold `=` adjunction, carries `=` chip firing with state lattice `J(P_T)` (Birkhoff) · §135 unbalanced signs (`e_j = 0 ⟺ N_r^+ = N_r^-` in every direction; `e_2`: carry signing `+` cut on the sum-coloured complete graph) · §136 `[P]` projection lemma and the incidence bound `\#\text{bad} ≤ a\binom ns/\binom ts`, `s = N+1−2a` (every evaluation set; `= n` at `N = 2t`; improves M8; useless at the prize), next to (BITS × WINDOW) · §137 depth `=` integration along the Petrie polygon; support bound `w ≤ 1 − 2^{−⌊\log_2 s⌋}` with regular polygons as extremals (min distance from `LITREV_20260830`); deepest pair-free sets `=` halves of balls; one fold kills them · §138 the pattern behind all torsions: `Φ_n(1) = ℓ` or `1` (depth at its own prime, phase elsewhere; one polygon per prime `=` the fibre of its fold; mixed order has no singularity; pentagon `−` triangle) · §139 coincidences `↔` primes `↔` bits × window: an alias is a coincidence at the primes dividing `N(\gcd m_i)`; two laws `(a−1)\log_2p > nH` (aliases, `a_0 = 4116`) and `(a−1)A ≳ cn` (census, `a^* = 8193`): the prize is structure-limited · §140 (K) read geometrically: no *false orthocentres*; for the `16`-gon the only split primes with one are `17, 97, 113, 193` — Theorem O holds verbatim over `𝔽_p` for every split `p ≥ 241` · §141 all the trees are one (the `2`-adic tree `=` two branches of the trivalent Bruhat–Tits/Farey tree; DFT `=` Walsh–Hadamard `+` carries; seeds in `\mathrm{GL}_2`, `S_3` mod `2`) · §142 the archimedean cutoff: finitely many accident primes per configuration type; `[P]` `12^{64} < r`, so Theorem O holds verbatim over the prize field for every polygon up to the `128`-gon; at `n = 2^{20}` `r` is deep inside the window · §143 octaves: the ruler `g(2^k+j) = g(j)`, `v(2α) = v(α)+h`, `w` scale-invariant; an odd prime takes part in `v_2(p−1)` octaves and its accidents persist upward (`97`: `384 → 125 984`) · §144 odd primes in the prize field: residue degrees (`3, 5`: `2^{18}`; first split prime `7·2^{20}+1`), `s ≥ q^{2f/h}`, coset invariance (the odd torsion of `𝔽_r` is a spectator) · §145 the parametric equation `e·f·g = 2^{m−1}`: per octave exactly one of depth (`p = 2`), sheets (`p` odd, `m ≤ v_2(p−1)`), field degree (beyond) doubles; `w(1−x) = 2/\mathrm{ord}(x)`; ledger `\log_2|N| = v + Σf\,n_p\log_2p`; rate `g\,p^{−f}` · §146 `[P]` accident budget: `v(α) + \log_2(n+1)·\#\text{accidents} ≤ \tfrac h2\log_2s`; with PNT in progressions a fixed integral configuration is an accident at `≤ 2^{−187}` of the admissible prize primes (an average over primes, not (K) at `r`) · §147 the prize prime studied directly: exhaustive search over `𝔽_r` finds no false orthocentre and no fourth chord in the `64`-, `128`-, `256`-, `512`-, `1024`-gon (census matches exactly); accidents become possible by size only from `n = 512`; the sheet of `r` has no unusually short vector (`n = 16, 32`, exact LLL) · §148 symmetry: exact coincidence `⟺` invariant under every twist; aliases are invariant under `⟨−1, \mathrm{Frob}_p⟩` only (split primes: mirror only, even number of sheets; `𝔽_{49}`: `\{1,7,9,15\}`); (R) `=` winding-invariant coincidences, (K) `=` winding-breaking ones; exactness is testable inside `𝔽_r` by twisting with `⟨3⟩` · §149 incidences `=` correlated agreements of the rungs below seen from above (level sets of size `≥ j` of the ratio map `ρ = −a_x/b_x`); a symmetry of the drawing makes level sets orbit-sized for free (mirror: two rungs below) · §150 two geometric series: all line–`W_T` incidences exactly `[t]_p\,p^{t−1}[a]_p` per set (ratio `1/p` per rung; brute force over all lines of `ℙ^3(𝔽_{17})`), and symmetric incidences `1 + t/M` for `M < a` (ratio `½` per octave), ending at `M = a` where the periodic line takes over · §151 periods of the symmetric incidences at rung `a`: the powers of two `M < a` with `M \mid t` (the ruler `2^{v_2(a)}`); `a^* = 8193` is odd, so none survives there (only simplices and the mirror), while at `8192` all of `1,…,4096` occur · §152 every symmetry makes a box (rotations: ring; mirror: interval with walls at `±1` `=` Chebyshev nodes, walls are half sites; levels `= |1−ζ^k|^2`, their `2`-adic spectrum is the ruler; bad `γ` symmetric about `0` on (even, odd) mirror lines; a window narrower than the level spacing `M` is blind) · §153 the sparse family's box is the coordinate simplex of `W_S` with the field's torus as symmetry: a sparse line modulo it `=` `t+1` points on `ℙ^1(𝔽_p)`; `(p−1)^t(p−2)⋯(p−t+1)` generic lines per box.

Scripts `experiments/ns1006ar … ns1006dp` (one per section with a `[T]`; each file's docstring states what it checks). Figures: `notes/fig_rung_curves.svg`, `fig_root_tiling.svg`,
`fig_fold_zoom.svg` (animated), `fig_prime_orbits.svg`.

## Fence

Every `[P]` has its proof or derivation in the note; every count is exact in its stated range and no further; papers (Helfgott ×2, Aliev–Smyth) were read through machine summaries
or from memory where marked. The day's main negative result is that the node step of the total-depth induction is false; its main positive ones are the degree-`2` theorem, the
fold-closed first-digit invariant, and the normal forms (three chords, Klein components, the character `B_N`). **The prize is not proved.**
