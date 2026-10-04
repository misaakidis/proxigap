# Current state and next action (handoff)

**2026-10-05 (theorems lane, session proxigap-0b) — the content law and the shadow of the certificate.** Note `notes/lanes/drafts/DRAFT_refl4_theorems_20261004.md` (Θ0–Θ40, handoff block at its top). Proved for every `n_1`: the content law `v(G''(P_k)) = (n/2)s_ε + m^*` with `s_ε` the `(1+i)`-adic content of the quarter-fold along the 4-torsion small lattice (Θ26); `G'' ≡ i·S (mod 2)` with the shadow `S = Σ_i σ_i ∂_{y_i}(A·Q_T)`, `A, Q_T` the top Pell blocks (Θ33, Θ36), so the content is never one; the third digit `−iG'' ≡ S + 2R (mod 2ε)` with `R` explicit (Θ37); rank-one two-point lattices (root relations, couples, deeper collisions) have content zero (Θ34); the collapse law: `v ≥ n` forces all but at most three points into even collision blocks or a root-blocked collapsed configuration (Θ39); deep families are the blocks' chord contents times a bounded-degree polynomial in at most three free points (Θ40); the base case `n_1 = 5` is the main draft's §4, so the slicing induction is unconditional at seven (Θ29). Pattern (Θ38): `Φ = (1+τ)(FQ_1) − (τ−1)F·(τ−1)Q_1`, `τ − 1` is the uniformiser on τ-weights, the ε-digits are rotation derivatives of Pell block products, and the target law is the Łojasiewicz form (Θ10). Remaining: the root-blocked collapsed configurations (≥ 2 root relations or odd-cyclotomic curves, Θ35) and the deep families with at most three free representatives not covered by Θ14.7. No computation was run in this lane. The prize is not proved.


*Snapshot of the Proximity Prize campaign at its live frontier, written after O026 §§77–171.
Read `LANDING.md` for the problem as the field states it, `PRIZE_GRAPH.md` for the scoreboard,
`notes/PRIZE_PROOF_O026_20260902.md` for the round's numbered results (every claim tagged
`[P]`/`[T]`/`[M]`/`[C]`/`[X]`, every section ending with a status line), and
`THE_BOOLEAN_CHART.md` §16 for one bullet per result. 2026-09-06.*

**NS1003 §126 (2026-09-11) — the `mod 4` law: one closed form for three quarters of every wall.** Asked to prove safety in the most elegant generalised parametric way — no censuses, counts or subcases — from the fundamental mechanisms of smooth domains, and then whether the residue is `safety(3)`. The answer is one formula: for every `h = 2^k ≥ 4`, every wall `V_d = [0,h)∖{0,d}`, every section `T` and every layer `j`, with `a = v_2 d`, `v(e_j(T)) = 0` for `j` even, `= 2^a` for `j ≡ 1 (mod 4)`, and `> 2^a` for `j ≡ 3 (mod 4)`. Three residues mod 4, no branch on the corner, none on `d`, none on the flip pattern, and no census over the `2^{h−2}` sections — three quarters of every wall's layers carry an explicit finite valuation with the uniform ceiling `2^a ≤ h/2`, hence are nonzero. The engine is **ORCH's Theorem 41** (`notes/ORCH_the_valuation_ladder.md`, 2026-08-30), banked there and cited by no NS or O026 section until now; the corpus sweep that closed gap backfill 3 is what surfaced it. Its entire content is the **parity of a count of Galois conjugates**: `2h` is a 2-power, so every odd `m` is invertible and `p_m = τ_m(e_1)` is a Galois conjugate — all odd power sums sit at one depth `s = v(e_1)`; every even `m` puts `p_m` in the index-2 subring `ℤ[ζ_{h/2^{c−1}}]`, whose valuations are even, and `p_m ≡ |T| = h−2 ≡ 0` mod `𝔭` — so the even half of Newton's identity is strictly deeper. Newton's `(j+1)/2` surviving odd terms then decide by parity, and `(j+1)/2` is odd exactly when `j ≡ 1 (mod 4)`. The count mentions neither `d` nor `T` nor the corner. Theorem 41's three hypotheses are the wall-pair shape verbatim: the size `u/2 − 2 = h − 2 = |T|` (ORCH's prize shape *is* the full circle minus two points), `h−2` even, and non-lift — a section is pair-free, hence not antipodally closed, hence `e_1 ≠ 0` (Thm 34/Cor 35.1, and independently §38(c)'s span criterion, which also gives the ceiling `v(e_1) ≤ h−1`). **New here:** `v(e_1) = 2^{v_2 d}` in three lines, *including at the corner* — `e_1(T) = 2/(1−ζ) − (1+ζ^d) − 2Σ_{c∈F}ζ^c` with valuations `h−1`, `2^{v_2(d+h)} = 2^a` and `≥ h`, and `2^a ≤ h/2 < h−1`, so the middle term is the unique minimum and the ultrametric reads it off. That matters because both existing routes stop short of the corner: §120(c)(ii) assumes `h ∤ d(j+1)` by hypothesis, and §125(d)'s isosceles law needs a point of `Λ_b∖{0}` outside the wall, which at `b = 1`, `d = h/2` is empty. Consequently the whole corner column `d = h/2`, `j ≡ 1 (mod 4)` is closed — the first corner closure in the campaign from a parametric statement rather than a scan (exhaustive at `h = 16`: all `2^{14}` sections, `212 992` interior records, none vanishing). §125's measured `2^a(2^b−1)` is read as `2^a + 2^{a+1} + ⋯ + 2^{a+b−1}`: **one term per level of descent**, the layer requesting `b` levels of the tower starting at the wall's own level `a`, and the corner `a+b ≥ k` being the tower running out of levels — which is also why the row `j ≡ 1 (mod 4)` (`b = 1`, one level, always available) is the one that closes. Accounting over interior `(d,j)` pairs: `j` even closed by Lucas; `j ≡ 1 (mod 4)` closed here, corner column included; `j ≡ 3 (mod 4)` off-corner closed by §120(c)(ii); `j = 3` closed by O026 §79(c); **open: corner triples with `j ≡ 3 (mod 4)` and `j ≥ 7`** — `9 175 038` of `1 099 507 433 475` interior pairs at `h = 2^{20}` (`0.000834%`), and **empty at `h = 8`**, where the wall-pair problem is now closed outright. So `safety(3)` is *not* an instance of anything proved here: `3 ≡ 3 (mod 4)` puts it in the open row, and it was closed separately by the endgame kill (pair equations plus duality force a symmetric function of a half to have all conjugates of modulus 1; Kronecker makes it a root of unity; pair-freeness puts its coordinate norm above 1). Theorem 41 gives `v(e_j) > 2^a` on the open row but no ceiling; supplying one is the same second-digit wall as §74, §77(g), §80. **The prize is not proved.**

**NS1003 §125 (2026-09-10) — the tower factorisation of a wall record; the corner is a containment, and self-similar.** Asked for the universal general mechanism covering everything including the middle layer, and for what safety *is*. Sorting the circle by `v_2(c)` factors the record polynomial into one transversal per level, `P_T(X) = ∏_{i<k}G_i(ζ^{2^i}X)`, because a class `c` of level `i` gives `1 + s_cX = 1 + s_cζ^{−2^i}(ζ^{2^i}X)` with `2^{i+1} | c − 2^i`. The level sizes sum to `h−1`, so **the tower of a one-deletion transversal is exactly full, one transversal per level**; removing `d` shortens exactly the level `i = v_2 d` by one point, and the removed class `0` never appears at any level — it is the bottom of the tower, which is why the tower has `k` levels and not `k+1`. Second, **every** full transversal is rigid: `v(e_r) = h − 2^{v_2 r}` for all `2^h` lift patterns (proved — §115's half circle is the base, a flip is §123's Blaschke factor and costs an octave, the record sits below that, ultrametric; exhaustive at `h = 8`, where all `256` transversals share the one profile `(0,7,6,7,4,7,6,7,0)`). Hence each tower factor is a binomial to depth `h/2` and **a one-deletion record polynomial is a Thue–Morse polynomial there**, `𝔱_i ≡ ∏_{p∈bits(i)}τ_{k−1−p} mod 𝔭^{h/2}`, sharply. Third, the corner is not a divisibility hypothesis but a **containment**: `h | d(j+1) ⟺ {0,d} ⊆ Λ_{v_2(j+1)}`, the layer naming a ball of the 2-adic tree. Off the containment the ultrametric isosceles law — a point outside a ball is equidistant from every point of it — makes §120(c)(ii)'s proved value a single product, `#ball × distance = (2^b−1)·2^a`, re-verified on `3 439 200` triples with sections exhaustive at `h = 8, 16`. Inside it the record factors self-similarly, `P_T = P_sub·∏_{p≥b}H_p` with `P_sub` the same wall problem on the subgroup `μ_{2^{b+1}}`; since `deg P_sub = 2^b−2` while the rigid grid has spacing `2^b`, the layer `j+1 = 2^b m` falls in the gap, which is why the corner is deep — and the deepest containment `b = k−1` is the self-dual middle layer, so **the middle layer is not a special case but the extreme of one mechanism**. Safety in primitive form: `V_d` is the circle minus the tower's bottom minus one more point, so `e_j(T) = Σ_{i≤j}(−σ)^{j−i}𝔱_i` with all `𝔱_i` units and `𝒯(z) = 0`; **`(K1)` is that a vanishing sum of `h` units has no vanishing proper prefix**. Four quantitative models of the corner are retracted `[X]` with explicit witnesses: it is not a sum of tree distances (the deficit goes negative), not a function of the ball's lifts (`h = 16, d = 8, j = 7`: 24 vs 22), not a function of the ball's lifts plus one flip-parity per outer shell (`h = 32, d = 8, j = 15`: 50 vs 56), and the self-similar recursion `V = (a+b−k+2)2^{k−1} − 2^a` is not an upper bound (a depth-`49` section at `h = 32, d = 16, j = 7` where `V = 48`; four exceptions in `3 728 976`, all `V+1`, all odd). Why the corner keeps producing censuses: inside the ball the valuations tie, and over the residue field `𝔽_2` a tie can only be broken by a parity — the face where `2` is invertible is the unramified one, where zeros are rare and place-dependent (`0/294`, `6/774`, `3/1926`, `0/4614` at `h = 32…256`, none failing at all three places), but §120(e)'s vanishing record over `𝔽_257` shows it is one-directional: `(E4)` is unchanged. Open: `(K1)` in the corner, i.e. §120(c)(iii)'s `Q_j(T) ≠ 0`. **The prize is not proved.**

**NS1003 §124 (2026-09-10) — `(K1)` is a vanishing sum of roots of unity.** Naming §123's Walsh coefficients finishes the reduction, and they are the roots of unity themselves: the point `s` contributes `ζ^s` unflipped and `−ζ^s` flipped, so with `x_s = ±1`, `e_j(T_x) = Σ_{|S|=j} ζ^{σ(S)} ∏_{s∈S} x_s`. **Every record is therefore a sum of `C(n,j)` roots of unity of `2`-power order `2h`**, one per `j`-subset. That puts `(K1)` inside a classical theory: by Lam–Leung (and Conway–Jones) a vanishing sum of `p^a`-th roots of unity decomposes into full `p`-subgroup cosets, and for `p = 2` those cosets are just the pairs `{w, −w}`. Hence a **complete criterion**: with `N_a = #{S : |S| = j, σ(S) ≡ a mod 2h}`, `e_j(T) = 0` iff `N_a = N_{a+h}` for every `a`, iff `(1+q^h)` divides `Σ_a N_a q^a` in `ℤ[q]/(q^{2h}−1)`. Verified exhaustively at `h = 8` over all `2 240` (wall, section, layer) triples and sampled at `h = 16`. The significance is that `ℤ[ζ]`, the `𝔭`-adic valuation, the ladder and the rungs all **drop out of the statement**: `(K1)` is a balance condition on a distribution of integers. §28's Lucas criterion is now a corollary, since balance forces `C(n,j)` even, and §123's `C(j,t)` is the level-`t` part of the same fact. What remains is sharp: the **full** circle is balanced — `∏_{w∈μ_{2h}}(1+wX) = 1 − X^{2h}` — and a wall pair is that circle minus two points, so `(K1)` says exactly that deleting two points destroys the balance, for every choice of signs. Two attacks are named: the deficiency generating function (the wall pair is the full product divided by two linear factors, so the deficiency propagates by a two-term recursion), and the involution (balance means an involution on `j`-subsets shifting `σ` by `h`; on a wall pair the two deleted points are `h` apart only when `d = h/2`, which would explain structurally why the antipodal wall is the hard case throughout). Amended the same day: the criterion needs only the minimal polynomial `Φ_{2h}(q) = q^h+1`, whose relation module is spanned by `w + (−w) = 0`, not the general Lam–Leung theorem; the flip/position split `σ(S) = σ_0(S) + h|S∩F|` is proved but the parity condition it yields only recovers Lucas, recorded as a dead end `[X]`; and exhaustively **no** full transversal and **no** wall-pair section has a vanishing record at `h = 8, 16`. Following the reformulation to its end returns to §120's `Q_r ≠ 0`, so it sharpens the statement without moving the obstruction. **The prize is not proved.**

**NS1003 §123 (2026-09-10) — the flip cube: the record is a Walsh eigenfunction.** Asked for the general structural mechanism for safety, with no subcases and no counting. It is Euler's identity. A flip is a **unimodular Blaschke factor**: flipping `s` multiplies the record polynomial by `(1−ζ^sX)/(1+ζ^sX)`, giving exactly `e_j(T') = e_j(T) − 2ζ^s e_{j−1}(T∖{s})`, so one flip costs one factor of `2` — one octave — which is the source of the rung stratification. Summing over all flips returns the record itself, because each `j`-subset is counted once per element: `Σ_{s∈T} ζ^s e_{j−1}(T∖{s}) = j·e_j(T)`, and `t`-fold `Σ_{|G|=t} ζ^{ΣG} e_{j−t}(T∖G) = C(j,t)·e_j(T)`. This is the **same self-reference** that closes §122 — perturb at one level, sum over the Boolean lattice, recover the object, and a binomial decides — and here the binomial is `C(j,t)`, so **Lucas decides which rungs are silent**; every case split the campaign has met is that one coefficient. Combining, with `n = h−2`, **`Σ_s e_j(T^{(s)}) = (n−2j)·e_j(T)` for every section**: the record, as a function on the flip cube, is an eigenfunction of the cube's adjacency operator with the Krawtchouk eigenvalue of level `j`, hence its **Walsh support is level exactly `j`** (verified by the full transform over all sections at `h = 8`, every layer, three walls; eigen-equation at `h = 16, 32`). Consequently the `2^{h−2}` sections are **not independent data**: they are one level-`j` homogeneous function pinned by its `C(n,j)` Walsh coefficients, which are exactly the ladder's `c_G` (the coefficient at `H` being `(−1)^{|H|}Σ_{G⊇H}(−1)^{|G|}c_G`, whose vanishing off level `j` is the same statement). So `(K1)` stops being a census: level = rung = octave, the archimedean profile is flip-invariant so `(E4)` sees only the ground, and `(K1)` becomes the non-vanishing of one homogeneous function, where the tools are degree-versus-support bounds and the ultrametric on the coefficients. A level-`j` function can vanish, so this is not yet `(K1)`. **The prize is not proved.**

**NS1003 §122 (2026-09-10) — the profile, derived.** The universal profile behind §114's corner law is no longer measured. Freeing the base point is what makes it work: for odd `a` and a bit set `B` with `M = Σ b_i`, `Ψ(a,B) := Σ_{s⊆M} 1/[a+s] = u^{M−2}·[M+2a]·(unit)`, where `[j] = (1+y^j)/u` is the Pascal row, `y = 1+u`, and `M+2a` is the sum of a complementary pair of exponents — the mirror is in the statement. The bases `τ = 1` and `τ = 2` are exact in closed form from three identities (`[x+c] = [x]+y^x[c]`, `[2^i] = u^{2^i−1}` Frobenius, `[2a] = u[a]²`), and `τ = 2` covers every set containing bit `1`, so the induction never starts at the one exception. **The induction step is self-referential:** shifting the base by `b` perturbs every quantum integer at one level, `[x+b] = [x](1+ε_x)` with `ε_x = u^b + u^{b−1}/[x]`, and because the number of submasks is even the `2^τ` copies of `u^b` cancel, leaving `Σ_S ε_S = u^{b−1}·Ψ(a,B)` — the perturbation of the product is the object itself. That forces `ord(U(a,B) + U(a+b,B)) = b` exactly, and the assembly is Frobenius; the carry case `lowbit(M+2a) = b` closes by Lucas, `κ = [M+2a]/u^{b−1} ≡ 1 mod u^b`. Hence **`f(m) = m + lowbit(m+1) − 5` for odd `m ≥ 5` is proved**, `m = 3` being the excluded one-bit base case and `m = 1` the index where the submask count is odd; the trailing-ones law is literally a carry. With §121 every constant of §114's corner valuation law is now a theorem off the antipodal diagonal. The even step is the **same** identity read before reduction: `c_s² = c_{2s} − 2c_s`, i.e. `[2s] = 2[s] − π[s]²`, whose mod-2 shadow is `[2a] = u[a]²` and whose discarded term `2[s]` is the second branch of the min; the fold's unperturbed part is the full circle, `∏_{w∈μ_h}(1+(w−1)Y) = (1−Y)^h − Y^h`, whose displaced records are `±C(h,i)`, so `f(2i) = min(2f(i), f(2i−1))` with both branches named. One link is left underived: the first-order perturbation `D_i` has the valuation of `ẽ_{2i−1}` (measured at `h = 16, 32`). **The prize is not proved.**

**NS1003 §121 (2026-09-10) — the constants broken down.** The corner valuation law of §114 is now a sum of three named pieces, and the mystery constant is located. Writing the ground as a polynomial `S_{d,j}(q)` in the root of unity, `Φ_{2^e}(q)` divides it exactly once for `a < e ≤ \min(k, a+b)` and never otherwise — because `S_{d,j}(η)` at a primitive `2^e`-th root is the record of a **coset union minus two points**, and §113's `D0` law says exactly when that vanishes. Summing `v(Φ_{2^e}(ζ)) = 2^{e−1}` **proves** `v(e_j(V_d)) ≥ 2^{\min(k,a+b)} − 2^a`, which off the corner is §120(c)'s exact value (the cofactor is a unit) and in the corner is the atom `h − 2^a`. What remains is `2^a + \min_n(n·2^a + f(2^b−1−n))`: the wall enters only through its step `2^a` (the exact power series `ẽ_m(V_d) = Σ_n (1−ζ^d)^n ẽ_{m−n}([1,h))`), the ladder picks the single rung `i = 2^b−1`, and `f(i) = v(ẽ_i([1,h))) − h` is **one `h`-independent integer sequence**: `f(2^c) = −2^c` (proved — the odd binomials are the submasks of `i−1`, and only `t = 0` reaches level `c`), `f(3·2^c) = 0`, `f(2^c+2^e) = 2^c − 2^{e+1}`, `f(i) ≤ 2i − 4` with equality exactly at `i = 2^b − 1`. All four constants of §114 fall out of one formula, and **the `−6` is `f(2^b−1) − 2^{b+1}`, a constant of the half-circle profile, not of the wall problem.** The antipodal diagonal is a collision of two rungs, with `e_{h/2−1}(V_{h/2}) = ζ^{ΣV/2}\sqrt2·Z`, `Z` real and built from the next conductor. **The prize is not proved.**

**NS1003 §120 (2026-09-10) — rungs, folds, and the Merkle tree.** Rungs are levels of the value tree (octaves, refined by the `u`-digits) and folds are levels of the position tree (cosets of `2^aℤ/2h`); both are ultrametric antichains, dual under the Kummer pairing, not one tree. On records the fold is the norm of the Kummer step `X ↦ −X` and it forgets the section in one step: `E_T(X)E_T(−X) = (1−X^{2h})/((1−X²)(1−ζ^{2d}X²))` for every section `T` of `V_d` (proved), so sections are the Pell solutions `A² − YB² = P_d` of a fixed polynomial. Coefficientwise `e_j(T)² = (−1)^j([j+1]_{ζ^{2d}} − 2Q_j(T))` with `Q_j = Σ_{a<j}(−1)^a e_a e_{2j−a}` (proved): Frobenius meshes one fold with one octave, and **`(K1)` holds by domination for every `(d, j)` with `h ∤ d(j+1)`** — the D0 layer of §113 in one line — while for `h | d(j+1)` `v(e_j) = h/2 + v(Q_j)/2`, rung `t` of the record being rung `2t` of the fold's quadratic form, and `(K1)` is `Q_j(T) ≠ 0`. The Galois tree is the Merkle tree: leaves the dilated sections' records, nodes the relative norms (depth preserved at every level, checked at the `ℚ(ζ_8)` node and the root for the grounds at `h = 16, 32, 64` and a depth-3 witness at `h = 128`), root `N_ℚ(e_j(T)) ∈ ℤ` whose `2`-part is `2^{v(e_j)}` — the rung ladder is its `2`-adic expansion — and whose odd part is `(E4)`: `r ∤ N_ℚ(e_j(T))` for all sections is `(K1)` over `𝔽_r`. That part is not empty: in `𝔽_257` the dilate `55·V` of the antipodal ground at conductor `128` has `e_31 = 0` (§99's factor `257²`, named). **The prize is not proved.**

**NS1003 §119 (2026-09-10) — the disk.** In the Poincaré-disk picture there are two trees: the position tree (boundary = the smooth domain; balls = cosets = the coset tilings of NS1002 §21, whose boundary tilings are the combs, the only vanishing configurations; sections = transversals of the fibres) and the value tree (balls = residue classes, depth = valuation), joined by the atom as horofunction, `v(𝔮_m) = h − 2^{v_2 m}`, with the fold a translation along a geodesic and the Galois group the rotations. The horoball rule (proved, checked): the triangle `(0, c_∅, e_j(T))` is isosceles, so a section is deeper than the ground iff its flip sum enters the ground's horoball, and the flip sum's floor `3h/2 − 2` means a deep section needs `h − 4` digits of internal cancellation. Transversality is a tiling of the section cube with, on each tile, a dominating term or a certificate functional (`λ∘F_t ≡ 1` on the survivors) — the shape of every closed case. New evidence at conductor 256: `3 500` depth-3 sections of the antipodal pair enumerated; their fourth digits span only `59` of `128` dimensions and **one linear functional equals 1 on all of them**, fitted on `2 500` and holding on `1 000` fresh witnesses; no Galois-invariant or band functional does it. The ball rung 3 avoids is, on this evidence, an affine hyperplane in the fourth digit; a closed form for it from the atoms would close the antipodal pair at rung 3 parametrically. **The prize is not proved.**

**NS1003 §118 (2026-09-10) — the ultrametric reading of transversality.** Asked about ultrametricity and the "strong antichain". The strong triangle inequality is not a candidate mechanism; it is the mechanism, in the only form that has ever worked here: a record is nonzero when its decomposition has a unique minimal term (the crystal outside the corner, §113; the ground against the flips for `v_2 d = 2`, §114). In the antichain of residue classes at one radius, transversality says that at some rung the survivors' flip sums all lie in balls other than the ground's: rung 0 by domination, rung 1 for `16 ∤ d` by `γ' ∉` span, and — named now — rung 2 for the antipodal pair at `h = 32` by four inconsistent affine coordinates on the D1 space, so no section there reaches three octaves (the mechanism of §106's closure at conductor 64). The fight is spread against rank: `2^h` classes per octave against `2^{h−2}` sections, but symmetry collapses the conditions (`r = 16, 29` independent rung-2 conditions at `h = 32, 64` on the `7h/8−4`-dimensional D1 space), and at `h = 64, 128` the rung-2 system is consistent. Chevalley–Warning and Ax–Katz give nothing (`2r > n`). The proof for the `16 | d` walls will be the identification of the radius and the class that the flip sums avoid, from the atoms. **The prize is not proved.**

**NS1003 §117 (2026-09-10) — what transversality is.** Transversality (T) is the emptiness of the common zero set of the rungs on the section cube: each rung's digit-conditions must actually cut the previous survivors until none remain. It is an absence, not a symmetry. What symmetry gives is already in the ledger: kernels (the mirror makes `c_s + c_{h−s} = c_∅`, so a rung is blind to what is even on Klein quadruples), orbits (every zero set is Galois-stable), grading (the fold). Its one forcing consequence found here: at the antipodal wall the `2^{k−1}` Galois-fixed sections (flip whole 2-adic levels) all have record valuation exactly the ground's `5h/2 − 6` (measured `h ≤ 128`), so no fixed section survives rung 2, and by orbit counting for the 2-group the number of sections surviving rung 2 or deeper is even; at `h = 16` no section at all passes the ground's depth. Every proved case of `(K1)` closes by domination — a nonzero constant term the flips cannot reach — and a symmetry proof would have to manufacture such an invariant (Turyn's self-conjugacy is the classical model; here the mirror fixes `𝔭` for free, and the norm, whose 2-adic valuation is `v(e_j(T))`, is the candidate). **The prize is not proved.**

**NS1003 §116 (2026-09-10) — the Hopf reading.** Asked whether to try Hopf algebras and their representation theory. Three are already in the chain: the Hopf algebra `Λ` of symmetric functions, whose antipode `S(e_n) = (−1)^nh_n` applied to the complement (the full circle being a zero alphabet up to degree `2h−1`) is §109's identity; the group algebra `𝔽_2[ℤ/h]`, whose radical filtration is the digit ladder and whose Hopf duality with the function algebra fails over `𝔽_2` — which is why digits replace frequencies; and the Galois group's algebra `𝔽_2[G]`, in which §110(g) was a Stickelberger-type annihilator computation. What it buys: the first rung's image at the antipodal wall is `𝔽_2[G]/(a, b^{h/8+1})`, a **uniserial cyclic module of length `h/8+1`** (one Jordan block of `5`, `−1` acting trivially; proved), and the same shape appears over the stabiliser at `d = h/4` (measured); equivariance `σ_t c_x^{(d)} = c_{tx}^{(td)}` mod 2 makes the walls of one depth one orbit, so the Klein-quadruple law of §112(c) needs proof at `d = 2^a` only (proved reduction). What it does not: the second rung is quadratic, its radical a messy module (Loewy `5,2` / `7,4,1,1`), and `𝔽_2[ℤ/2×ℤ/2^{k−2}]` is wild; transversality is not a module statement. One speculative lead: the `q`-binomials at the even root of unity `ζ_{2h}` are the objects of `U_q(sl_2)` at a root of unity, where the corner's `−6` might have a conceptual source. Recommendation: use the group-algebra side (already the working language), one bounded try at the quantum-group side, no more. **The prize is not proved.**

**NS1003 §115 (2026-09-10) — the atom and the involution: the minimal general case.** The atom is `𝔮_m = 2/(1−ζ^m) = ∏_{a<k−v_2 m}(1+ζ^{2^am})`, an integer of `ℤ[ζ]`, archimedeanly `1 + i·cot(πm/2h)`, the Cayley transform of the root (`ζ^m = 1 − 2/𝔮_m`). Its laws, exact: reflection `𝔮_m + 𝔮_{−m} = 2`; fold `𝔮_m + 𝔮_{m+h} = 𝔮_m𝔮_{m+h} = 2𝔮_{2m}` (the fibre's two atoms are the roots of `Z² − 2𝔮_{2m}Z + 2𝔮_{2m}`, and the even atoms of level `h` are the atoms of level `h/2`); the ruler `v(𝔮_m) = h − 2^{v_2 m}` follows from the fold by induction; mod 2 the atom is the subgroup indicator. Everything is atoms: `p_r = 𝔮_r∏_{m<r}(1+ζ^m𝔮_m)`, `[n]_{ζ^d} = 𝔮_d/𝔮_{dn}` (so the depth-0 rung is silent iff `𝔮_{d(j+1)} = ∞`), and every ground of every wall set is a Laurent polynomial in the atoms of the wall differences and of the half-circle. At the middle layer the involution `ι(X) = V_{h−d}∖(h−X)` (mirror, then complement) preserves the exponent sum up to one phase, hence **`c_G^{(d)} = iζ^{−d}·e_j(V_{h−d}∖(h−G))`: every `k`-flip record of a wall pair is the ground of a `(k+2)`-wall set of the mirror pair** (proved, checked exactly), and the whole ladder is `e_j(T_F) = iζ^{−d}Σ_{G⊆F}(−2)^{|G|}·ground({0,h−d}∪(h−G))` — inclusion–exclusion over multi-wall grounds. At `d = h/2`: `c_s + c_{h−s} = c_∅` exactly (why the first rung saw only `ε_s + ε_{h−s}`), and the Klein-quadruple sum of singles has valuation `7h/2 − 6`. Every subcase of §§110–114 is a reading of the atom convolution; the most elementary open instance is the three-wall ground mod 2 and its Klein-quadruple parity. **The prize is not proved.**

**NS1003 §114 (2026-09-10) — the ground in the corner, in characteristic zero.** Grouping the half-circle by residues mod `2^a`, a wall of depth `a = v_2 d` factors exactly: `E_{V_d} = E^{(q)}_{V'_{d'}}·∏_{c=1}^{2^a−1}P^{(q)}_{h/2^a}(ζ^cX)` — the odd wall `d/2^a` at the level `h/2^a`, where D0 is never silent, folded up, times `2^a − 1` spectator half-circles (proved). Where the depth-0 rung is silent (§113's corner) the ground's exact valuation was guessed and tested on every class to conductor `512`: **`v(e_j(V_d)) = h + 2^b + 2^{min(a,b)} − 6`** for `a ≠ b` with `min ≥ 3` (`b = v_2(j+1)`), `h + 2^b − 4` for `a = 2`, `h` for `b = 2`, `h + 3·2^a − 8` on the diagonal, `5h/2 − 6` at the antipodal middle layer. Reading: silence costs one octave, the layer's depth adds `2^b`, the wall's depth adds `2^a` only while shallower than the layer, and `−6` is the deficit of the first two even spectator coefficients — the `−6` of §98. Consequences: for `v_2 d = 2` the ground dominates every flip term and **every section has `v(e_{h/2−1}(T)) = 3h/2 − 4` exactly** (proved from the law); at the middle layer the first rung is solvable **iff `16 | d`** (checked to conductor 512), so `(K1)` there is confined to one sixteenth of the wall pairs, the prize family's class. The derivation of the `−6` from the fold factorization (a cotangent sum's 2-adic valuation) is owed. **The prize is not proved.**

**NS1003 §113 (2026-09-10) — the depth theorem for wall pairs.** With §112(a), `e_j(V_d) ≡ Σ_{r≤j} 1_{⟨r⟩}·[j+1−r]_{ζ^d}` mod `2`, and the term `r` has valuation `[r>0](h − 2^{v_2 r}) + 2^{v_2 d}(2^{v_2(j+1−r)} − 1)`. The crystal (`r = 0`) has valuation `2^{v_2 d + v_2(j+1)} − 2^{v_2 d}`, below `h/2 ≤` every defect as soon as `v_2(d) + v_2(j+1) ≤ log2 h − 1`; so **every section of every wall pair has a nonvanishing record at every layer with `v_2(d) + v_2(j+1) < log2 h`**, for every `h` — "two depths against one octave" is now a theorem, and `(K1)` holds at all layers for the three quarters of wall pairs with `4 ∤ d` (the one remaining layer, `j = h/2−1` at `d ≡ 2 (4)`, by §112(b)). Inside the corner the tie is counted exactly: **the depth-`0` rung of a wall pair is silent if and only if `ζ^{d(j+1)} = 1`, i.e. `v_2 d + v_2(j+1) ≥ log2 h + 1`** — proved for every `h`, `d`, `j` (the crystal `[j+1]_{ζ^d}` is then literally zero and the defects cancel in pairs); checked at every `(d, j)` to `h = 128`, corner sizes `17, 49, 129`. At the antipodal wall D0 fails exactly at the layers `j ≡ 3 (mod 4)` (proved from the explicit product). The parametric content of `(K1)` is thereby confined to the corner `v_2(d) + v_2(j+1) ≥ log2 h` with an even tie, where the prize family lives, and to the rungs `≥ 1` there. **The prize is not proved.**

**NS1003 §112 (2026-09-10) — the ground of every wall set mod 2, exactly; (K1) at the middle layer for all wall pairs with `4 ∤ d`.** Since `E_V = P_h/Q_{W_0}` and `P_h ≡ Σ_r 1_{⟨r⟩}X^r` (§110), the ground of any wall set is `e_j(V) ≡ Σ_{r≤j} 1_{⟨r⟩}·h_{j−r}(ζ^{W_0})` mod `2` — §108's crystal identity made exact, checked on two-, three- and four-wall sets. For a wall pair at the middle layer the defect terms are `u^{h−1}` each, `j` of them for `d` odd (odd count) and `h/4` for `d` even (even count), so `e_j(V_d) ≡ [h/2]_{ζ^d} + [d odd]u^{h−1}`, of valuation `h/2−1`, `h−2`, `∞` as `d` is odd, `≡ 2`, `≡ 0 (mod 4)`; hence **every section of every wall pair with `4 ∤ d` has a nonvanishing middle-layer record, for every `h`** — proved, parametric, checked to `h = 512`. For every wall with `4 | d` the first rung is blind to the Klein quadruples `{±s, ±s+h/2}` (the mechanism of §111(a) is universal where D0 fails; tested at conductors `64`–`256`, all such `d`). The second rung at the antipodal wall is a full correlation system (bilinear radical of dimension `7`, `13` at `h = 32, 64`), and §111(c)'s naive `K`-filtration conjecture is retracted in place. What remains parametric-open is the quarter of wall pairs with `4 | d` beyond rung 1, the prize family among them. **The prize is not proved.**

**NS1003 §111 (2026-09-10) — the open mechanisms, thought through.** At the antipodal wall the first rung of the ladder is now a theorem in closed form: writing the odd flips in Galois coordinates `s = ±5^t`, the singles' condition `Σ ε_s c_s = γ'` reduces (via §110(g)) to the vanishing of the first `h/8+1` `b`-adic digits of `λ(b) = Σ_t (ε_{5^t}+ε_{−5^t})(1+b)^t`, and by Lucas and `5^{h/8} = 1 + h/2` that says: **every Klein quadruple `{±s, ±s+h/2}` of odd positions carries an even number of flips**, plus two global parities. The ground `e_j(V_{h/2})` has valuation `2h`, `5h/2−6`, `5h/2−6` at `h = 32, 64, 128`, so D1 is homogeneous and its solutions are exactly those patterns (`2^{108}` at conductor `256`); verified to conductor `512`. The pair records are Galois translates `c_{ss'} = σ_s(c_{1,s'/s})`, so the second rung is a sum over lags of autocorrelations of the flip pattern in the group ring against explicit constants, and every rung is a correlation: `(K1)` at the antipodal wall is a statement of perfect-sequence (Turyn–Storer) type with explicit, `2`-adically graded constants. Ranks: odd–odd pairs `h/4+2`, odd–even pairs already span `3h/8+3`. For odd walls `(K1)` at the middle layer is proved from §108(b). Named for testing: the `K`-filtration conjecture (rung `m` governed by `⟨−1, 5^{h/2^{m+2}}⟩`). The prime remains on the archimedean side. **The prize is not proved.**

**Newcomer document (2026-09-10).** `notes/THE_STORY_FOR_A_NEWCOMER.md` explains the digital mechanics of records on smooth domains (weights, digits, carries, fold, crystal and defect, the antipodal-wall example at `h = 16`, the dictionary of framings), with every claim's status; it draws on NS1003 §§98–110 and changes nothing in the ledgers.

**NS1003 §110 (2026-09-10) — the displacement calculus; the singles' rank law proved at the antipodal wall.** Writing the roots as `ζ^s = 1 + w_s`, `h_m(ζ^S) = Σ_l C(m+n−1, l+n−1) h_l(w_S)` exactly, so the record of a section is a complete homogeneous polynomial in the displacements with binomial weights, the flip is the substitution `w_v ↦ w_v − 2ζ^v`, and §106's ladder is the `2`-adic Taylor expansion in these variables; by Kummer, `v_2 C(3h/2, b) = log2(h/2) − v_2(b)`, so the `t`-th digit reads exactly the layers `j − b` with `b ∈ (h/2^{t+1})ℤ` — the fold in the layer index. Mod `2`: the half-circle's records are the subgroup indicators `e_r(ζ^{[0,h)}) ≡ 1_{⟨r⟩}` (proved from the `q`-binomial product), so every `k`-flip record is a crystal `h_{j−k}(w_d, w_G)` in the `k+1` displacements of the wall and the flips plus a nilpotent defect, and the rank law of §107 is a property of the crystal (ranks equal at `h = 32, 64, 128`). At the antipodal wall `d = h/2` the two-wall product is explicit, the singles are `1_{sH} + 1_{≡s(4)} + 1_{2(4)} + 1_{odd}` exactly (`s` odd; `1_{2(4)}` for `s ≡ 2 (4)`; `0` for `4 | s`), one Galois orbit `σ_s(c_1)`, and their span is computed in `𝔽_2[G] = 𝔽_2[a,b]/(a^2, b^{h/4})`: `θ = a(ψ + b^{h/4−1})`, `v_b(ψ) = h/8 − 1` because `5^{h/8} ≡ 1 + h/2` pairs `t ↔ t + h/8` with opposite top bits, `dim 𝔽_2[G]θ = h/8+1`, plus one for the even-supported vector: **the singles' rank `h/8+2` is a theorem for all `h`**, and the span is known exactly (D1's criterion in closed form for the antipodal pair). Over other walls the rank is `h/8+2` for `4 | d` and `h/8+3` otherwise (§107 amended). Pairs and (T) remain. **The prize is not proved.**

**NS1003 §109 (2026-09-10) — the whole story in one identity and three parameters.** Asked for the relationship of ranks, rungs, walls, families, singles, roots, digits, carries, depth, sections, records, coefficients, `h`, `j`, `±i`, `√2`, and for the fundamental parameters. Since `∏_{s<2h}(1+ζ^sX) = 1 − X^{2h}`, the record of any set is the complete homogeneous polynomial of its complement in `ℤ/2h`: `e_j(T) = (−1)^j h_j(ζ^{T^c})`, exact (checked on random sections of two-, three- and four-wall sets). For a section the complement is the defect (walls and flipped points) plus the crystal (the antipodal half minus the flips' antipodes), invisible to `3h/4` (§108). The mechanism is one rule: every root has weight `2^{v_2 s}`, the residue field is `𝔽_2`, so a sum's valuation is the minimal weight unless the count of minimal terms is even, and then the next digit decides — iterated digit by digit, the carries being elementary symmetric functions of the flip bits, dual to the complete homogeneous functions of the roots. In this language: `h` is the height of the `2`-adic tree (one octave `= h` digits, a fold halves every weight); walls are the defect's roots and a family's depth `v_2(d)` its distance to a weight-`1` horizon; `j` enters through Kummer carries (`2^{v_2(j+1)}`); singles and pairs are `h_{j−1}`, `h_{j−2}` with one or two roots added; rungs are octaves; ranks are Lucas-type dimensions of `h_m(ζ^S) \bmod 2`; `i`, `√2`, `ζ_8` are the weights `h/2`, half-octave, quarter-octave at the top of the tree. Parameters: the level, the binary expansions of the defect positions and the layer, and the flip bits — nothing else; the prime enters only through the archimedean side (the odd part of the norm). Transversality — that these digits never all vanish for a pair-free set — is `(K1)` said plainly, the theorem the language still lacks. **The prize is not proved.**

**NS1003 §108 (2026-09-10) — the crystal and its defects.** Asked to continue symbolically, find the mechanisms and drop the baggage. The domain's generating function `P_h = 1 + Σp_tX^t` has every non-constant coefficient at valuation `h − 2^{v_2 t} ≥ 3h/4`, so to three quarters of an octave the domain is invisible and the record of a wall set is the record of its negative: `e_r([0,h)∖W_0) ≡ (−1)^r h_r(ζ^{W_0}) (mod 𝔭^{3h/4})`, a complete homogeneous symmetric polynomial at the wall roots, proved with the precision exact at `r = h/4`. The depth-`0` rung of §106 is its parity: for a wall pair the `q`-integer `[j+1]_{ζ^d}`, even exactly when `2^{v_2 d}(2^{v_2(j+1)} − 1) ≥ h` — the pair's depth times the layer's depth against one octave — which reproduces the `12, 32, 80` pair cases at `h = 32, 64, 128` and the `54, 318, 1\,566` three-wall cases set for set. The singles are the same polynomial with one more root, exact to `h − 2`, with the same `𝔽_2`-rank `h/8 + 2`, so §107's rank law lives in the crystal (Lucas territory). The general law: the smooth domain is a crystal whose only content is `q`-binomials in shells `h − 2^{v_2 t}`; a section is a defect (walls, and flipped points moved to their antipodes); its record is the defect's complete homogeneous polynomial plus the crystal's digits shell by shell; the keystone's rungs are the digits of that expansion. Λ, the divided differences and the wall function were this expansion before crystal and defect were separated. (T) remains. **The prize is not proved.**

**NS1003 §107 (2026-09-10) — the rank law of the digit ladder.** Asked for the general structural condition that would generalise and simplify the safety proof without censuses. What §106's censuses have in common: the `k`-flip records mod `2` span `𝔽_2`-subspaces of dimension `h/8+2` (`k=1`), `3h/8+3` (`k=2`), then saturate near `2h/3` — independent of the wall pair at `h = 32, 64, 128` — and on the depth-`2` space the quadratic parts of the coordinate maps span exactly `h/4`, equal to the pairs' parities, the carries adding nothing. So each rung of the ladder is *crystalline shape* (its non-linear part is mod-`2` data, Frobenius/Lucas territory, with a rank that is a fixed fraction of `h`) plus *affine content* (the ground's and singles' deeper digits, the only family-dependent input, which decided every case of §106: inconsistent for the prize family, consistent for the antipodal pair whose depth-`3` set has the expected dimension `≈ 7h/16 − 4`). The rungs accumulate a fixed fraction of `h` each and exhaust the `h−2` section bits in a bounded number of octaves: that is the shape of `(K1)` for all cases. Its proof needs (R) the rank law, provable in the crystalline layer, and (T) transversality at the exhausting rung, which is generic but not yet structural — the same kind of statement as the non-existence of perfect sequences beyond the sporadics. **The prize is not proved.**

**NS1003 §106 (2026-09-09) — `(K1)` by the full-vector ladder.** Asked to continue the valuation. The band was a four-coordinate projection; on the full coefficient vector §93's Theorem 1 gives a three-rung ladder, each rung a statement about all sections at once: D0 (parity of the ground), D1 (`c_∅/2 \bmod 2` outside the `𝔽_2`-span of the singles mod `2`), D2 (on the affine space of sections `≡ 0 \bmod 4`, `e_j(T)/4 ≡ Q(ε)` with `Q` an explicit quadratic map, validated; its quadratic parts span only `h/4` dimensions, so `3h/4` combinations are affine; the rest goes to CryptoMiniSat in the `t`-form). Results: every wall pair and every three-wall set, every interior layer, every section, at conductors `64` and `128` — no record `≡ 0 \pmod 8` (`464 + 1\,952` pair cases, `13\,020 + 117\,180` three-wall cases). Conductor `256`: pairs `7\,920` D0, `76` D1, four D2 at the middle layer — `(16,63)` and `(48,63)` UNSAT by affine combinations alone, `(32,63)` undecided (SAT running, > 40 min), `(64,63)` — the antipodal pair, the rigid fold with ground at `5h/2−6` — SAT: `≥ 20\,000` depth-`3` sections, differences of rank `73`, sampled valuations `384…406`, none zero, first witness = half an odd-flip; three-wall sets: all `992\,124` cases at depth `≤ 1` (`990\,558` D0, `1\,566` D1), no D2. Next for the antipodal pair: the `(1+i)`-rung on its fold to conductor `128`. **The prize is not proved.**

**NS1003 §105 (2026-09-09) — uncertified is not a collision.** Asked which direction the tree and FRI/AIR are built and verified in, and whether past the fourth fold the residual opens an opportunity for collisions. The fold of the tree is FRI's fold: `x ↦ x^2` on the domain, the trace summing over the fibre `\{x, −x\}`; depth is the number of FRI folds a configuration survives before becoming crystalline, and the horizon is the bottom of the tree, not the top. At conductor `256` the depth-`4` family never fails the band test (`40/40` sections at `9`), the depth-`5` families (`d = 32, 96`) fail it for `15`–`21` of `40` sections and the antipodal depth-`6` family for `21/40` — §86's "no" list — while every record, safe or deep, keeps a finite valuation in the same range `190…206 ≈ 3h/2`. So what stops past depth `4` is the three-digit test, not the keystone: a collision is a vanishing record, which would need every one of `≈ 3h/2` further digits to cancel; none has ever been found for a pair-free set; an attacker can target the *test* (a quadratic system over `𝔽_2`, §93) but the record's further digits are the residual ladder, with no known steerable structure. The keystone for the deep families at conductor `≤ 256` is the pending census by exact valuation. **The prize is not proved.**

**NS1003 §104 (2026-09-09) — the depth of the tree.** Asked why the fifth fold, whether it repeats per half-octave, whether the horizon cancels residuals recursively, whether there is an exact parametric count for the prize, and how to build a safe crystalline Merkle tree over a smooth domain. The band of a wall pair depends only on its depth `v_2(d)` above the odd horizon: `1 + 2v_2(d)` for depth `≤ 4`, for every odd multiplier and every level tested (`v = 7, 30, 92, 194, 394` on the chains `(odd·2^k, 16·2^k)`); the prize family `16·odd` is "four folds above an odd horizon". Two speeds: the trunk (the central `q`-binomial `i√2`) advances two digits per fold, exactly periodic in the half-octave; the residual rises one digit per fold from the different floor `6` (`4, 6, 9, 10, 11, 12` at depths `1…6`); they cross at depth `5` — the fifth fold is a crossing, not a period — and from depth `6` the residual decides and reaches `12` (`(64,1024)`), while depth `5` is marginal (`14` at `(32,512)`, `10` at `(32,1024)`). The recursive horizon gives an exact Merkle sum over paths of `q`-binomials, parametric in form but not a shortcut: the residual's leading digit stays a parity ladder over all branches. The safe design: leaves at the odd horizon (single `q`-binomials, digit `1`), each fold `×i√2`, walls at `2`-adic distance with `v_2(d) ≤ 4`, residual verified per level by the ladder — which is the prize family and nothing deeper. **The prize is not proved.**

**NS1003 §103 (2026-09-09) — where the residual lands, and the prime.** Asked to identify where the residual lands in the tree built from the horizon, and to give the certificate for primes where residuals structurally do not appear. The branches leaving the trunk (the non-middle layers at a fold) cancel only collectively: the pairing `(m, m+h/2)`, whose phases differ by `ζ_8`, does not cancel at leading order, the minimum pair-sum digit lies below the residual's landing, and the residual lands one to two digits above the different bound by a parity ladder over all branches — computable per level (`10, 10, 8, 10` halved at `h = 256…2048` for the prize family) and not fixed by structure; the certificate fails only if the residual equals the trunk to three digits, which nothing forbids and nothing forces. The band certificate is prime-blind: a prime enters only through the odd part of the norm, and the one structural exclusion is size, `|N(e_j(T))| ≤ \binom{h}{h/2}^h` (proved), which removes the named prime exactly at conductors `≤ 32` and not at the conductors the chain needs. **The prize is not proved.**

**NS1003 §102 (2026-09-09) — the horizon and the centre of gravity, in the tower form.** The campaign's method (sum the residuals about the centre of gravity, see them caused by the dimension below, identify inductively from the horizon) applied to the master equation. The centre of gravity is the trace: `band_{2h}(x) = ½·band_h(x + σx)` with `σ` the Galois conjugation `ζ_{4h} ↦ −ζ_{4h}` (proved), and for the two-wall family `x + σx = 2Σ_{m even}ζ^{m/2}p_m e_{h−1−m}(V_{d/2})` — a convolution of the folded family's layers with the `q`-binomials of the dimension below (proved). The central `q`-binomial is `i√2` to three digits, `[h;h/2]_ζ = i√2·(1 + O(𝔭^{3h/4}))` (`h ≤ 128`), so one fold multiplies the band by `i√2`: one half-octave, the reason for §94's `(1+i)`-radix. The horizon is `d = 1`, the interval record, a single `q`-binomial with band digit `1`; the chain of bands `(1,16), (2,32), (4,64), (8,128), (16,256)` is `1, 3, 5, 7, 9`, so the prize family's `9` is the horizon's `1` plus one half-octave per fold, and the certificate `< 12` allows four folds. At each of the four folds the central term carries the leading digit and the residual — the non-central terms, whose phases lie outside `ℚ(ζ_8)` — cancels about the centre of gravity above it; at the fifth fold (`V_{32}` at `h = 512`) the residual reaches the leading digit and the band is `14`, and for `d = 16` the same interference appears at level `1024` (§90). The method proves divisibility; the certificate is sharpness; the residual's leading digit per level is what remains. **The prize is not proved.**

**NS1003 §101 (2026-09-09) — the tower form.** Asked to eliminate `h` in favour of `±i`, `√2`, and to identify the complete mechanism and prove safety parametrically. `h` is eliminated: the tower is generated from `Q_1 = x − 1` by `Q_{2h}(x) = i·Q_h(x)·Q_h(x/ζ_{4h})`, `Λ` is the upper half, the record is the Newton series of `Λ` at the walls, the certificate is the trace down the tower modulo `8 = (√2)^6` (all proved); the tower lemma `[2h;2t]_q = [h;t]_{q²}·q^{−t²}∏_{m odd<2t}(1+q^m)/(1−q^m)` makes every `q`-binomial tower-invariant to within one octave (proved); the twist `1 − ζ^{16(h/2−t)}` kills the shells `t ≡ 0 (mod h/8)` of `Λ` and puts `2`, `√2·ζ_8^{∓1}`, one digit on the next three shells (proved). For the prize family the valuation `3h/2−6+16` comes from the odd shell alone and the band digit `(9,(0,4))` from the eight-term `√2`-shell `t = (h/32)·odd` alone, every other shell at `v_8 ≥ 10` (`h = 64…256`) — the ground's certificate is an eight-term, tower-invariant object, the mechanism behind §86's conductor-`8` alphabet and §88's stable coarse state; at `h = 1024` the sixteen-term one-digit shell `t ∈ (h/64)(2ℤ+1)` drops to `(8,(4,4))` and decides the total, which is §90's `G(1024) = 2h`. But the singles are spread over shells with cancellations among them, so §93's half-bit criterion does not localise: the residual is real, and safety for all `h` is not proved. The sharp remaining statement: the band of the eight-term `√2`-shell and the half-bits of the three-node divided differences, modulo `8`, for all levels. **The prize is not proved.**

**NS1003 §100 (2026-09-09) — the master equation.** Asked to derive the one equation that describes the whole mechanism. With `Λ_j(x) = Σ_{t≤j}(−1)^tζ^{C(t,2)}[h;t]_ζ x^{j+1−t}` — the truncated `q`-binomial theorem, reversed, i.e. the upper half of `∏_{s<h}(x−ζ^s)` — every record of every section `T = (W_0, F_0)` (walls `W_0`, flipped signs `F_0`) at every layer `j` is `e_j(T) = (−1)^j Σ_{F⊂F_0} 2^{|F|}ζ^{ΣF}·Δ_{W_0∪F}[x^{|W_0|−2}Λ_j]`: Newton divided differences of one polynomial at the wall nodes `ζ^w`, the flipped points entering as further nodes with weight `2^{|F|}`. Proved in three steps (a flip is a wall of weight `−2` that lowers the layer; walls are divided differences, by Lagrange; the layer shift is a polynomial of degree below the number of nodes and is annihilated), exact at `h = 32, 64` for wall sets of size `1`–`4` and three layers. Modulo `8` the series stops at third order — §93's Theorem 1 with its coefficients named as the divided differences of orders `|W_0|−1, |W_0|, |W_0|+1` — checked at `h = 64, 128`; the certificate of §85 is the relative trace to `ℚ(ζ_8)` of that three-term Newton series modulo `8`, and the keystone `(K1)` for a family is the statement that this trace is nonzero for every flip set. §98(a), §96's Lagrange formula, §93's ladder, §98(d)'s polygon and §99's closed forms are all specialisations. The equation names the parametric unknown exactly and proves nothing about its residue: **the prize is not proved.**

**NS1003 §99 (2026-09-09) — `√2`, `±i` and `π`.** Asked for the role of the three numbers together. They are one number, `ζ_8 = e^{iπ/4} = (1+i)/√2`, whose arithmetic is the band's: digit `π_8 = 1−ζ_8`, half-octave `√2 = π_8^2·unit ∼ 1+i`, octave `2`; the tower radix `1+i` scales by `√2` and rotates by `π/4` per level. The half Gauss product `Π_h = ∏_{a odd<h}(1−ζ^a)` is `±ζ^c√2` (proved). The small-wall records are closed forms in which the three numbers are literally factors: `e_j(V_2) = ±ζ^c√2/(1−iζ)·e_j(V_1)`, `e_j(V_3)` a four-factor ratio with `±i`, `e_j(V_4)` with `1−ζ_8ζ`, `1−ζ_8^3ζ^{−1}` and `Π_h^2 = ±2` — exact at `h = 16…256`, and they give §96(b)'s laws `h−2`, `h/2−1`, `3h/2−4` by counting. The product formula `Σ_a\log_2|σ_a(x)| = v(x) + \log_2 m` (`m` odd) makes the `2`-adic content the total archimedean size of the wave over its Galois orbit minus an odd part: `m = 1` exactly for `d ≤ 4` (the valuation is the sum of the log-amplitudes over all dilations, `2√2` per embedding), `m > 1` for the prize family and for every section tested, supported on primes `≡ ±1 \pmod{2h}` — the primes at which a record vanishes modulo a prime of `ℤ[ζ]`, which is where the named prime `(E4)` lives. `|u_h| ∼ e^{2hG/π}/(2√h)`, the constant `−\log\sqrt{2π}` to five digits. The band `= (4/h)\mathrm{Tr}` identity is machine-checked. **The prize is not proved.**

**NS1003 §98 (2026-09-09) — the incomplete `q`-binomial sum: the equation, the polygon, the trace, the framework.** Asked for the underlying mechanism and one equation instead of a census, and for the best framework. The two-wall record is the divided difference of the lower half of the `q`-binomial theorem at `q = ζ_{2h}`: `(1−ζ^d)e_j([0,h)∖{0,d}) = i^dL(−ζ^{−d}) − L(−1)`, `L(y) = Σ_{t<h/2}ζ^{C(t,2)}[h;t]_ζy^t` (proved). `L` is `2`-adically stationary at the root `y = −1` of the full product — `v(c_1) = 2h−6` against the generic `3h/2−6` — and its Newton polygon there is universal: `v(c_n) = 3h/2−6−δ_n` with `δ_n` a closed form in the binary digits of `n` below `5h/16`, plus the vertex `v(c_{h/8}) = h` (measured at `h = 64…512`). Every two-wall law of §96(b) is one feature of that polygon read at the step `s = v(1−ζ^d)`: the twist `i^d` gives `s = 1, 2` (now proved for all `h`), the `c_2` term the simple zero for `8 ≤ s ≤ h/4`, the vertex `c_{h/8}` the anomalous `s = 4`, the `c_1/c_2` tie the rigid fold. The full product is flat at `−1` to precision `(k−a)h/2`, so the expansion at `−1` is the reflected binomial moment at `ζ` (proved). The band of §85 is exactly `(4/h)·Tr_{ℚ(ζ_{2h})/ℚ(ζ_8)}` of the record: the different bound puts it in `𝔭_8^6`, it sits at `𝔭_8^9`, and the certificate needs `< 𝔭_8^{12}` — the certificate is a sharpness statement for the relative trace, three digits above the different bound. §96(f)'s universal `δ_7 = 26` corrected in place (`h/2−6` at `h = 64`, `18` above). Framework recommended: basic hypergeometric series at roots of unity and `q`-congruences for the valuations; the cyclotomic `ℤ_2`-tower and the relative trace for the digits. Open: the polygon for all `h`, the three digits. **The prize is not proved.**

**NS1003 §97 (2026-09-09) — the three regimes in the wave picture (a reading).** Asked what is going on at Johnson, at Elias and in between in the present framing. The record is an interference sum of section waves and its coefficient vector is the antipodal imbalance of the subset-sum distribution; a section moves only the odd harmonics (the energy identity). Johnson is the largest radius that the section-independent energy — even harmonics, second moments, (CT)'s cosine — can certify, and being blind to sections it can never reach `(K1)`: that is the Johnson wall's mechanism. Elias is the archimedean bulk of the wave (one cosine of amplitude `e^{2hG/π}` against `2^h` configurations), where the prize's lower half is proved at the named prime by lattice counts. The open window between them is the `2`-adic fine structure of the odd harmonics: `(K1)` is Chebotarev's minor theorem, Tao's uncertainty principle, at prime-power order, and it is open for the smooth domain because the residue field is `𝔽_2` and the leading count is a parity; the depth ladder supplies the missing digits — the section waves cancel by at most two octaves and one digit, `8 ∤ e_j(T)`, proved at the prize conductor for the two-point family and at conductor `1024`, parametrically reduced to one divided difference of the wall polynomial modulo `8`. Neither an energy argument nor an entropy argument can close the window; only the digits can. **The prize is not proved** — its lower half is.

**NS1003 §96 (2026-09-09) — the wall function.** Asked whether the general mechanism is visible from the smooth domain. Yes, `2`-adically: one polynomial in the wall position, `G_m(x) = [X^m]P_h(X)/(1+xX) = Σ_k(−x)^kp_{m−k}` with Gaussian-binomial coefficients, and by partial fractions **every record of every fold, deletion set and flip is its Newton divided difference `[x_W](x^{r−1}G_m)` at the wall positions** (proved, machine-checked for `2, 3, 4` walls). The measured laws then read as smoothness: the two-wall record has a simple `2`-adic zero along the coincidence diagonal, `v(Q(ζ^d)) = 3h/2 − 6 + v(1−ζ^d)` for `8 ≤ v(1−ζ^d) ≤ h/4`; the coincident value `Q(1) = [X^j]P_h/(1+X)^2` sits at `2h − 6`; the antipodal wall (the rigid fold) at `5h/2 − 6` is a tie between `Q(1)` and `(i−1)Q_1(i)`; the singles obey the two-wall law minus the distance `v(1−ζ^v)`. The band: `Q(1)`'s band is invisible (`v_8 = 11, 12, 15, 16` at `h = 64 … 512`) and the digit `9` with its pair `(0,4)` is carried entirely by `(ζ^{16}−1)Q_1(ζ^{16})`, the first divided difference times the wall separation. Archimedeanly the coefficient wave is one cosine of amplitude `e^{2hG/π}` (Catalan's `G`); the digits are invisible there. The parametric problem is now one residue: the band of the `2`-adic Newton table of `G_j` at the walls `1, ζ^{16}`, modulo `8`, for all `h`. Harness `ns1003bk_wall.py`. **The prize is not proved** — its lower half is.

**NS1003 §95 (2026-09-09) — (T1) analysed, (T2) delimited.** Asked to prove (T1) analytically and target (T2). Proved: parity selection (only even-sum tower subsets touch the band), invisibility of orders `k ≥ 5`, the exact first-order form of the tower step `e_j(V) = i·\text{term}_0 − 2i\,e_{j'}(L)/(1−ζ) + (1−i)\mathrm{Var} + (1+i)^2B_2 + ⋯` with `\mathrm{Var} = Σ_sζ^s(iζ^{16} − ζ^{2s})e_{j'−1}(L∖s)`, and the invariance of `(r_0,r_1) \bmod 8` under the unit `i`. Hence (T1) is exactly three bounds on lower-level objects — the lower record over its uniformiser (`≥ 6`), the weighted singles' sum `\mathrm{Var}` (`≥ 8`), the `k ≥ 2` tail (`≥ 10`) — which hold with margin exactly one (`7, 9, ≥ 11`); the proof must capture the mechanism. Measured: (T1) at rotation `0` holds at every level `128 → 2048`, the drop to `8` at conductor `2048` being predicted by `\text{term}_0 = (1+ζ^{16})e_{j'}(L)` alone; it holds at rotations `8ℤ` and **fails at rotations `4, 12` and all odd rotations**. So (T2)'s linear chain is exactly two radix-`2` steps deep — §86(d)'s four slices are its full range — and the tower remainder enters through the rotation-`4` slice, the quantity that drove §90. Every route (the section certificate (C1), the affine criterion's `W(h)`, `(T1b)`, the rotation-`4` slice) ends at one object: the rotated bands of the one-point deletion records of the ground fold modulo `8`. Harness `ns1003bj_t1.py`. **The prize is not proved** — its lower half is.

**NS1003 §94 (2026-09-09) — the one equation.** Asked for one general equation covering all the mechanisms and a parametric route instead of the census. The equation is `∏_s(A_s + cB_s) = Σ_Sc^{|S|}∏_{s∈S}B_s∏_{s∉S}A_s` with a cost `c` and the truncation principle (modulo `π^N` only `|S| < N/v_8(c)`): with `c = 2` on the signs it is the section-flip expansion (§93's ladder is its truncation, one octave per flip); with `c = 1+i` on the antipodal pairs it is the radix-`2` tower step (half an octave per pair, new and exact: `E_V(X) = (1+iX)(1+iζ^dX)∏[(1+iζ^{2s}X^2) + (1+i)ζ^sX]`); run backwards through the wall factors it is the bounce series. The tower reading's `k = 0` term is `i^{(j+1)/2}(1+ζ^{16})e_{j'}(V')`, the lower fold's middle record times `1+ζ^{16}`, exactly; it carries the ground band digit `9` alone (the remainder's band has `v_8 = 13, 11` at `h = 64, 128`), so the ground's third bits at conductor `2h` are the `(0,8)`-rotation pair of the lower ground record — the radix-`2` form of §86(d). The naive finite state fails: the singles' `(r_0,r_1) \bmod 8` are not constant on any class `v \bmod 16`. So "parametric instead of census" means two named statements about one operator on residues modulo `8`: (T1) the tower remainder is invisible in `(r_0,r_1)` (the cost-`(1+i)` analogue of Lemmas S, P) and (T2) the iterates of `1+ζ^{16}` on the `4ℤ`-coefficients. Harness `ns1003bi_equation.py`. **The prize is not proved** — its lower half is.

**NS1003 §93 (2026-09-09) — the depth ladder after crystalline.** Asked to continue the elegant chain, generalized and simplified. Theorem 1: for any fold, layer and band, the band record of a section is modulo `8` the quadratic Walsh polynomial `c_∅ − 2Σ_vε_vc_v + 4Σ_{v<v'}ε_vε_{v'}c_{vv'}` in the flips — exact, since order-three flips carry `8`; depth `0` is the crystalline layer (all sections coincide, a divided difference of `x^{h/2}`), depth `1` the affine layer (singles, Lemma S), depth `2` the quadratic layer (pairs, Lemma P), depth `3` unreachable. Theorem 2: in the tie-free coordinates `(r_0, r_1)` the pairs and triples are invisible modulo `8` and the singles enter only through half-bits `β_v ∈ 𝔽_2^2`, so **"depth `≤ 2` for every section" is the single affine condition `γ ∉ W = \mathrm{span}\{β_v\}`** (`γ` the ground's third bits); §85's certificate is the case `W = 0`, §83's quadratic certificates the case `γ ∈ W`. Theorem 3: at conductor `1024`, where §85's gap fails, `γ = (0,1)` and the `128` bad singles all have `β = (1,1)`, so `W = \{0,(1,1)\} ∌ γ` and depth `≤ 2` holds for all `2^{510}` sections — the digit moves from `r_1` to `r_0` and never vanishes. The parametric problem is now `γ(h) ∉ W(h)`: two finite objects per conductor and one inclusion; the tower, the domination and the pairs have dropped out of it. Harness `ns1003bh_ladder.py`. **The prize is not proved** — its lower half is.

**NS1003 §92 (2026-09-09) — the analytic reduction of (C0).** Asked to continue the parametric proof analytically. The certificate `G(h) < 3h` is exactly "the four antipodal subset-sum differences `Δ_0, Δ_{h/4}, Δ_{h/2}, Δ_{3h/4}` of `[0,h)∖\{0,16\}` are not all `≡ 0 \bmod 8`" (computed: all `≡ 0 \bmod 4` at every conductor to `1024`; `r_1 ≡ 4` through `512`, `r_0 ≡ 4` at `1024`). Proved: the one-wall record `e_j([1,h))` is the explicit unit product `ζ^{j+\binom j2}∏_{i≤j}(1−ζ^{h/2+i})/(1−ζ^i)`, anti-self-conjugate (`Δ_0 = 0`), with a component stable modulo `64` along the tower; the smearing identity `(1−ζ^{16})^{−1} = ½Σ_{i<h/16}ζ^{16i}`, so the two-wall component is half the alternating sum of the one-wall components over the wall's orbit; and the plain coset counts `N_c + N_{c+h}` are explicit by `q`-Lucas (central binomials times Ramanujan sums). What remains is one parity, `N_c \bmod 4`, carried by the primitive part of the trace — the trace to `ℚ` of the unit product, a Gauss-sum object (`e_j(V_0)^2 = ζ^e h/(2ιD^4)`). The lemma is now stated in its final explicit form; it is not proved. Harness `ns1003bg_analytic.py`. **The prize is not proved** — its lower half is.

**NS1003 §91 (2026-09-09) — waves in a box.** Asked for inspiration from global hyperbolicity and one-dimensional waves. The ground record is a particle in the box `[0,h)` with walls at `0` and `d`; the antipodal difference is the Dirichlet image, the Galois conjugates the modes, the `ℤ[ζ_8]`-component the zero-momentum band of the `4`-periodic superlattice, the weight layers the occupations of a `4`-site ring with spectrum `(0,3,2,3,0)`. Proved: the free modes are Gaussian binomials with `q`-Legendre energies `v(p_t) = S(h)−S(t)−S(h−t)`; the **energy identity `E_T(X)E_T(−X) = (1−X^{2h})/((1−X^2)(1−ζ^{2d}X^2))` for every section** — the signs drop out of the energy, `Σ_k(−1)^ke_k(T)e_{h−2−k}(T) = 0`, the conductor-`8` Pell lemma at every conductor; the bounce expansion over reflections between the walls is exact but totally overlapping in `ℤ[ζ_8]` (terms at `3`, sum at `9`); resummed, `(1−ζ^d)e_j(V) = e_j(V_0) − ζ^de_j(V_d)` with both one-wall records units — the standing wave is the interference of two unit waves in contact to `3h/2+26` digits, and (C0) is a contact-order statement. Global hyperbolicity holds in the section direction (a sign flip propagates two orders, which is why finite certificates exist) and fails in the conductor direction (every level sees the whole lower record). Also landed: §89(g5)'s exhaustive `7\,875` pairs (minimum `2`); and **§85's certificate hypothesis (C1) fails at `h = 512`** (`128` component singles at `4 ≤ G−4`), so the direct certificate's all-section reach is conductors `64`–`512`, the prize conductor inside. Harness `ns1003bf_waves.py`. **The prize is not proved** — its lower half is.

**NS1003 §90 (2026-09-09) — the ground tower.** With §89's bit-packed exact counts the ground record was computed to `h = 1024`: the ground component is `v_8 = 8, 9, 9, 9, 9, 8` at `h = 32, 64, 128, 256, 512, 1024` — **`G(1024) = 2h`, the law `G = 9h/4` of §85(d) breaks at conductor `2048`** and is retracted as an identity (`[X]`, in place in §85(f) and §87(b)). The ground feeding slices are `(9, 9−k, 10, 9−k)` with the odd slices descending `9, 8, 7, 6` from `h = 64` to `512` and `(8,7,8,7)` at `1024`; §89's cancellation rule applied to them reproduces `9, 9, 9` at `h = 128`–`512`, predicts `8` at `1024` (two minimal odd terms, second-digit parity fires; confirmed by the direct computation, tail `10`) and gives `≥ 8` at `2048` where the exact recursion yields `9` — the first second-order cancellation in the tower. So there is no invariant carried up the tower; the component is produced level by level from a drifting ground spectrum. For the certificate this is favourable (`G < 3h` with growing margin, singles `> G − h`), and (C0), (C1) are restated as those inequalities on the ground record and its one-point deletions — explicit `q`-binomial objects. The involution `c ↦ 16−c` of the fold gives `r_h(a) = r_h(16−a)` for the ground rotation spectrum (proved), so the two odd feeding slices always tie and the ground tower is decided by their seam digit; the parametric unknown is the rotation spectrum of the `q`-binomial ground record. The prize conductor is untouched. Harness `ns1003be_ground_tower.py`. **The prize is not proved** — its lower half is.

**NS1003 §89 (2026-09-09) — the cancellation rule and the domination.** Asked to prove the cancellation rule on the coarse states and the domination of the lowest layer. The rule is proved: it is the digit calculus of `ℤ[ζ_8]` — `v(Σa_t) = v_{\min}` iff the number of minimal terms is odd, `v_{\min}+1` iff it is even and the parity of the second digits (plus the terms one digit up) is odd, carry-free through four digits. At conductor `128` the four feeding terms pair (`s_{t+q/16} = ζ_8^{d/16}s_t`), the two unit sums have valuation exactly `1` for all `256` letter patterns of the special classes, and the two conductor-`64` slice facts (`v_8s_0 = 8`, `v_8s_1 ≥ 9`) are finite perturbative theorems over all `2^{30}` lower sections (ground, `30` singles, `435` pairs, exact); hence **`v_8(L_0) = 9` for every section of every fold `ℤ/128∖\{0,d\}`, `d ∈ \{16,48,80,112\}`** — the transition `64 → 128` of §88's coarse automaton is a theorem. From conductor `256` on the rule needs the slice spectrum (four coarse states with second digits) as input; it predicts every computed case. The domination at the prize conductor is a theorem as well: the tail `π_qe_j − L_0` is multilinear in the `126` signs, and its perturbative certificate closes (ground `10`, all `126` singles `≥ 6`, pairs `≥ 2` by Lemma P and the chain rule through the class products) — `v_8 ≥ 10` for all `2^{126}` sections, so the tower now derives `v_8(π_qe_j) = 9` at conductor `128` on its own. Parametrically the domination is *not* termwise: eight weight-`2` configurations at valuation `8` cancel to `10`, a global cancellation over the even classes of the same parity kind; its first digit is the collapse identity `Σ_ρ\mathrm{sl}_{2ρ+φ}(β) = (1+ζ_8)[⌈β⌉_φ − \mathrm{sl}_φ(β)]` (proved), the second digit is open. Harness `ns1003bd_cancellation.py`. **The prize is not proved** — its lower half is.

**NS1003 §88 (2026-09-09) — the transducer on the tower.** Built as asked: state = the four feeding slices of the middle record modulo `8`, output = the `ℤ[ζ_8]`-component modulo `8`. The output alphabet is four phases — the component is `4ζ_8^a(1+ζ_8) \bmod 8` in every section computed, valuation exactly `9h/4`, so only a phase varies. The fine state count is `16, 64, ≥ 172` at conductors `64, 128, 256`: finite at every level (`≤ 2^{16}` by construction), saturating cleanly at `64` and `128`, but quadrupling per level and so not bounded in `h`; the coarse state (valuation and leading digit per slice) is `10`–`12`, stable. The fine part of a section (in-class signs away from the two special classes) changes the phase and never `v(e_j)`. Verdict: a coarse finite automaton for the *certificate* is plausible with a small transition table, owing two unproved inputs — the cancellation rule of §87(b) and the domination of the lowest layer; the phase is not finite-state. Harness `ns1003bc_transducer.py`. **The prize is not proved** — its lower half is.

**NS1003 §87 (2026-09-09) — depth tiles within depth.** A valuation `kh + r` is a depth and a position; positions are tiled by the dyadic flag (Lucas). §85's invariant `9h/4` is `(2;1)` in radix `4`: depth `2` at conductor `2h` plus exactly one full layer of the sub-tile at conductor `h/2`, and `G(h) = 4G(h/4)` from `h = 256` on. Per section the recursion gives `v(L_0) = \min_t v(\text{term}_t) + q·c`, `c ∈ \{0,1\}`, with both summands varying and the sum always `9h/4` (`h = 128`: `256 + 32` always; `h = 256`: `576 + 0` or `512 + 64`) — the overlap regime of a self-similar tiling. The section cube is tiled by the class-product fibres (`2^{q−2}` tiles of size `2^{3q−2}`); the certifying component is constant on tiles, the record's valuation is constant on most tiles but not the deep ones, and the depth-`2` locus cuts every tile exactly in half along in-class flips. The integer-tiling literature (de Bruijn–Rédei–Schoenberg, Coven–Meyerowitz) matches the mechanisms — coset tiling, the signed Pell tile, Lucas — but treats exact divisibility only and cannot give the proof. Harness `ns1003bb_depth_tiling.py`. **The prize is not proved** — its lower half is.

**NS1003 §86 (2026-09-08) — the radix-`h/4` decimation.** Splitting `[0,h)` into the `h/4` classes `\{ρ + (h/4)m\}` writes `E_T(X) = ∏_ρE_ρ(ζ^ρX)` with `E_ρ` the record polynomial of a signed `4`-set of `8`-th roots of unity, so the `ℤ[ζ_8]`-component of §85 is an exact composition sum `Σ_{q \mid Σρt_ρ}ζ_8^{Σρt_ρ/q}∏_ρe_{t_ρ}(σ^{(ρ)})` over a `16`-letter alphabet. Pell at conductor `8` gives every signed `4`-set the valuation profile `(0,3,2,3,0)` and every `3`-set unit records, so each composition has a section-independent weight. Measured: the lowest-weight layer alone has valuation `9h/4` for every section at `h = 64, 128, 256`, all other layers strictly above. Proved and checked: that layer is an exact unit-combination of the four `(h/16)`-slices of the middle record of the **same family one step down** (`ℤ/(h/4)∖\{0,d\}` at conductor `h/2`, section = class products) — §85's open (C0)/(C1) are self-similar across conductors. The component certificate also covers three-point and `μ_4`-coset folds but not the rigid fold (from conductor `128`) nor the `c < h/4` four-point folds. Harness `ns1003ba_decimation.py` (`≈ 1` min). **The prize is not proved** — its lower half is.

**NS1003 §71, the certificate landed (2026-09-08) — the lower half of the prize is proved at the named prime.** Exact enumeration on `I = [0,83)` returned `NONE` at radius `14` (`18\,899` s, `enum83.log`): `λ_1(L_{[0,83)}) > 14`, so by Plotkin's clique bound every collision class has `≤ 6` members, and the admissible family on `83` coordinates — exactly `(3^{83}−1)/4 ∓ 2^{64}` signatures (odd complement: an odd number of zeros inside `I`) — yields `≥ 2^{126.967} > 2^{126.857} = ε^*|𝔽|` distinct certificates, `0.11` bits to spare (coverage exhaustive at `z = 46, 48`). **`ε_{\rm mca}(𝒞, δ) > 2^{−128}` for every `δ > δ^* = 1 − ρ − 8193/2^{20}` at `r_{\rm BLS12-381}` is now `[P]`+`[C]`**: `(E0)`, the closed-form census, the sign condition, (PL), one exact enumeration. The dimension-`84` run landed at radius `13.5` as well (`24\,918` s): `N ≤ 12`, `≥ 2^{127.55}`, `0.7` bits to spare; its radius-`14` pass continues. The upper half (safety) is untouched: `(K1)`/`(TOE)` open. Harness `ns1003ao_plotkin_closure.py` (`--certify 14 83` reproduces the run). **The prize is not proved** — its lower half is.

**NS1003 §85 (2026-09-08) — the drop-out in component form; its mod-`2` half proved.** The complete `h = 128` runs refute §84(b)'s trace form (`192` single-flip violations at `c = 8, 40`; `[X]` in place); the section-independent invariant is the **`ℤ[ζ_8]`-component** `π_{h/4}e_j(T) = Δ(0)+Δ(h/4)ζ_8+Δ(h/2)ζ_8^2+Δ(3h/4)ζ_8^3`. Certificate theorem (proved): if `G = v(π_qe_j(V)) < 3h` and the deletion layers satisfy `v(π_qD_1^v) > G−h`, `v(π_qD_2^{vv'}) > G−2h`, then `v(π_qe_j(T)) = G` for every section and `8 ∤ e_j(T)`. **The mod-`2` half is a theorem at every conductor**: modulo `(1−i)` the layers are complete homogeneous polynomials of the removed points, which are divided differences of `x^{h/2}` at the nodes `ζ^w` (`A_v = (i^v−1)/((ζ^v−1)(ζ^v−ζ^d))`), and reduce to `\bar D_1^v = [v\ \rm odd]\,yz^{h'−2}`, `\bar D_2^{vv'} ∈ \{0, yz^{h'−2}, yz^{h'−3}, y^2z^{h'−3}\}` — never supported on `4ℤ` — so the pairs' hypothesis holds always. Measured: `G = 9h/4` (`h = 64, 128, 256`), every single `≥ 3h/2` ⟹ **depth `≤ 2` for all sections of `ℤ/h∖\{0,16·\rm odd\}` at conductors `64, 128, 256, 512`** (`2^{126}` sections per fold at the prize conductor), certificate `Δ(h/4)+2Δ(h/2)+3Δ(3h/4) ≡ 4 \bmod 8`; depth `≤ 1` for `v_2(d) = 3`; `v_2(d) = 5` uncovered. Ground state: `v(e_{h/2−1}([0,h)∖\{0,d\})) = 3h/2 + 2^{v_2d} − 6`. Open: (C0) `G = 9h/4` and (C1) `r_1(D_1^v) ≡ 0 \bmod 4` — sieved Gaussian-binomial congruences. Harness `ns1003az_component.py` (`≈ 2` min). **The prize is not proved.**

**NS1003 §84 (2026-09-08) — the section drops out.** The linear and quadratic layers of `Δ_j` in the section are, mod `2`, the shifted group-ring records of the one- and two-point deletions of the fold (`D_1^v ≡ u^v\bar e^{\rm grp}_{j−1}(V∖v)`, `D_2^{vv'} ≡ u^{v+v'}\bar e^{\rm grp}_{j−2}(V∖vv')`; proved). On the two-point folds `ℤ/h∖\{0,d\}`, `v_2(d) ≥ 4`, at the middle layer and for `c ≡ 0 \bmod 8`, both section-dependent parts of the `ℚ(i)`-trace coordinate `Δ(c)+Δ(c+h/2)` vanish — `F_1^v ≡ 0 \bmod 4` for every `v`, `F_2^{vv'} ≡ 0 \bmod 2` for every pair, verified completely at `h = 32, 64` — so `Δ(ε)(c)+Δ(ε)(c+h/2) ≡ F_0(c) \bmod 8` for **every** section, and the ground-state value `F_0(0) ≡ 4` gives **depth `≤ 2` for all `2^{30}` sections of the rigid fold at conductor `64` and all `2^{62}` sections of `ℤ/64∖\{0,16\}` at conductor `128`**. `(K1^{++})` on these families is now two ground-state congruences (a parity statement about double-fold records and a sieved `(T2)`-type count) with no section variable. Harness `ns1003ay_dropout.py` (`14` s). **The prize is not proved.**

**NS1003 §83 (2026-09-08) — the third bit is quadratic; certificates prove `(K1^{++})` on families.** In §82's coordinates the depth-`2` locus of a fold is an affine subspace of the section cube (codimension `h/8 + 2` at `h = 32, 64, 128`) and on it the third bit `b_2 = (Δ_j/4) \bmod 2` is an exact quadratic map over `𝔽_2`; depth `3` is therefore a system of `h` quadrics and `(K1^{++})` on a family is its inconsistency. Degree-`0` Nullstellensatz certificates exist and prove **no depth `3` for every section** of the rigid fold at conductor `64` (`λ = 1_{\{0,h/2\}}`, i.e. `Δ_j(0)+Δ_j(h/2) ≡ 4 \bmod 8`), of the two-point folds `ℤ/h∖\{0,d\}`, `v_2(d) = 4`, at conductor `128` (`b_2(c) ≠ b_2(c+h/2)` on `⟨d⟩`, all `2^{52}` sections) and of the rigid fold at `128`; a degree-`1` certificate does it for the four-point folds at `64`. The certificate is the trace to `ℚ(i)` over `2h` being a unit. Sampled loci at conductor `256`: no depth `3`. Harness `ns1003ax_third_bit.py` (`49` s). **The prize is not proved.**

**NS1003 §82 (2026-09-08) — the tie-free coordinates.** With `N_j(c)` the number of `j`-subsets of `T` with sum `≡ c \pmod n` and `Δ_j(c) = N_j(c) − N_j(c+h)`: `e_j(T) = Σ_{i<h} r_i(ζ−1)^i` with **integers** `r_i = Σ_c Δ_j(c)\binom{c}{i}`, and since the valuations `i + h v_2(r_i)` are pairwise distinct, **`v(e_j(T)) = \min_i(i + h v_2(r_i))` exactly, with no tie ever** — every earlier decomposition (§§29, 74, 77, 79, 80) summed ring elements of coinciding valuation; these coordinates cannot. Consequently **depth `= \max\{a : N_j(c) ≡ N_j(c+h) \pmod{2^a}\ ∀c\}`**, `(K1) ⟺ Δ_j ≠ 0`, **`(K1^{++}) ⟺ 8 ∤ Δ_j`**: the keystone is "the antipodal subset-sum counts of a pair-free set are never all congruent modulo `8`", a statement in the finite ring `(ℤ/8)[x]/(x^h+1)`. ORCH's submask functional is the depth-`0` digit for every `j`. Verified on `23\,937` records (`ns1003aw_tie_free.py`, `2` s); rigid family `5h/2 − 6 = 2h + (h/2−6)`. **The prize is not proved.**

**NS1003 §81 (2026-09-08) — the digits of every DFT minor.** Lascoux on the row side plus Lucas: for every `r ≤ h`, every `S` and every column set `M`, `s_{λ_S}(ζ^M) ≡ Σ_{\|μ\|<r} Z_μ(S)\,s_μ(c_M) \pmod{𝔭^r}` with `Z_μ(S) = \det_{𝔽_2}([e ⊆ s])_{s∈S, e∈μ+δ}` (the submask-matrix minors = Plücker coordinates of the down-set span of `S`) and `c_μ = ζ^μ − 1`; `\det F_n[S,M] = a_δ(ζ^M)s_{λ_S}(ζ^M)`. Mod `2` the depth-`1` structure of every minor is `𝔽_2`-linear in `Z(S)` with window-only coefficients; balanced folds' unit digit strings are explicit (first digit `Z_{(1)}(S)(Σ_M μ \bmod 2)(ζ−1)`). Checked on `3\,974` congruences by exact Bareiss. The one-move ties (§79(d)) resolve inside these strings; measured `Δ` up to `22` with no law in `(a, t)` alone. **The keystone `(TOE^{++})` is now a bounded-depth statement on explicit digit strings** — the object to prove on. Harness `ns1003av_digits.py` (`4` s). **The prize is not proved.**

**NS1003 §80 (2026-09-08) — the decimation merge.** Splitting `S` by its lowest bit, `E_S(X) = E_{S_0'}(X)E_{S_1'}(ζ_nX)` with both sub-folds pair-free at conductor `h`, so `e_t(S) = \mathrm{Ev} + ζ_n\mathrm{Od}` vanishes iff both convolution parts vanish. With balanced sub-folds (§79) every term has a carry valuation and an odd number of minimal terms decides `v(e_t(S))` exactly — verified on `1\,358` windows with no mismatch — but the criterion decides only `62.5 → 33.6\%` of the windows from `h = 8` to `128`, and the undecided pairs are structural (`(1,1)`, `(1,2^a−1)`, `(2,2)`, …). Third exact identity whose minimal terms cancel in pairs (§74, §77(g)). The next `2`-adic step is the second `𝔭`-adic digit of balanced folds (a finite Lascoux computation), not another decomposition; Laurent's theorem is the natural home of the all-conductor statement and says nothing at `256`. Harness `ns1003au_decimation.py` (`1` s). **The prize is not proved.**

**NS1003 §79 (2026-09-08) — the row rung in occupancy form.** `\mathrm{pr}(X) = Σ_tΣ_c\binom{n_c^{(t)}}{2}`: §78's interval-profile condition is exactly "the fold is `2`-adically balanced at every level", `v_2(\dim λ_S)` is the total imbalance, and a fold is balanced iff its complement in `ℤ/h` is (so `\|U\| ≥ h−1` is always closed, `\|U\| = h−2` iff the missing pair has odd difference). Every record of a balanced fold has the carry valuation `v_𝔭([m\,\text{choose}\,t]_ζ) = Σ_{\text{carries}}2^{a−1} ≤ h−1`: **balanced folds have depth `0` on every record**; all depth-`≥1` phenomena live on unbalanced folds. The one-move recursion `e_t(S) = e_t(S') − (ζ^{s''}−ζ^s)e_{t−1}(S∖s)` decides every window of a set one move from balanced when two balanced completions sit at distinct `2`-adic distances (`640` of the `2\,640` unbalanced pair-free sets at `n = 16`). Doubly-even excess measured (constant `6` at imbalance `3`), no law. Sign-free Pell form: the difficulty is the `2^m` sign vectors of an unbalanced fold. Harness `ns1003at_balance.py` (`4` s). **The prize is not proved.**

**NS1004 §§7–9 (2026-09-08, branch `claude/prize-alternative-routes-mahler`) — §57 and §54 hold at EVERY prime, and the `p = 2` accident is named three times over.** `[P]` **(G-all)** `v(e_l([0,q))) = q − p^{v_p(l)}`, `q = p^{m−1}`, `v(p) = d = φ(p^m)`: the `q`-binomial theorem plus `v(1−ζ^a) = p^{v_p(a)}` and `v_p(q−j) = v_p(j)`, telescoping to `q + F(l−1) − F(l)`. At `p = 2` this **is** §57's `h − 2^{v₂l}`, which §57 states only for `p = 2`; exact at 11 conductors over `p = 2,3,5,7,11,13`, and `[M]` for every full section (strengthening §67's `v ≥ h/2` to equality). `[P]` **(TEL)** `∏_{i<p}E_S(ω^iX) = 1 − (−1)^{p^m}X^{p^m}` — §67's identity at every prime. `[P]` **(FT-all)** `e_k(T)^p ≡ (−1)^k h_k(W^p) (mod p)` by a shift-orbit argument (the summand is invariant since `ω^{pk} = 1`, so fixed points give `e_k^p` and every other orbit has size `p`) — **§54's Frobenius tower at every prime**; `[P]` **(FT-h)** the same for the `h`'s, so it iterates to conductor `p`; `[P]` **(REC)** `v(e_k(T)) = v'(h_k(W^p))` whenever `v'(h) < d/p`, exact on 1752 records. **(GAP)** depth `≥ 1` needs `v(Z) ≥ (p−1)d` — one layer at `p = 2`, a factor `p−1` at odd `p`, the same obstruction §7 reaches from the ground-state law. `[P]` **(EXT)** the rigid family is extremal **because `−1` has order 2**: `W² = {1,−1}` makes `h_k(W²) = [k even]`, zero at every odd `k`, and the middle layer `h/2 − 1` is always odd — so the `h`-term vanishes, `e_k² = −2Z`, and `v(e_k) = (h+v(Z))/2` (`8, 24, 64, 154 = 5h/2−6`). This answers §§58/68's empirical "the antipodal coset is the unique worst pair". `[M]` **(EQV)** `v(Z) = 2M(h) − h`, so `v(Z)` is §58's growth law in other coordinates — **not** a new handle, and that law is measured. `[T]` `ns1004e`, `ns1004f`, `ns1004g`. **The prize is not proved.**

**NS1003 §78 (2026-09-08) — the row rung.** The DFT-minor form of §77 is row/column symmetric, and the row side is Chebotarev's mechanism: `\det F_n[S,M] = a_δ(ζ^M)s_{λ_S}(ζ^M)` with `s_{λ_S}(ζ^M) ≡ ∏_{s<s'}(s'−s)/∏_{k<k'}(k'−k) \bmod 𝔭`. A set whose `2`-adic difference profile equals an interval's is **full-spark in `F_{2^k}`**, with `v(\det F_n[S,M]) = Σ_{μ<μ'}2^{v_2(μ'−μ)}` exactly (proved; checked on `87\,648` minors by Bareiss over `ℤ[ζ]` and `17\,596` Toeplitz windows). Every full section and every odd-step-AP fold (any top bits) has the profile ⟹ **`(K1)` and `(TOE)` close at `\|U\| = 128` at conductor `256`** (where §77's column rung was empty) and on the AP-fold family at every size, with closed-form valuations (`v(e_j) = h − 2^{v_2 j}` on full sections; §77(b)'s "every interior record is even" corrected `[X]`). TW470 read: Mitchell + Chebotarev = rung `0`, Theorem 10's extremal rank-deficient submatrices are cosets, the rank-one grid is §77(d)'s decimation — nothing deeper. Remaining keystone: the doubly-even pairs (`22\%` of windows at `n = 16`, `38\%` at `32`), where both Lascoux ladders tie. Harness `ns1003as_row_rung.py` (`6` s). **The prize is not proved.**

**NS1003 §77 (2026-09-08) — the elegant object.** `(TOE)`'s Toeplitz minors are the rectangular Schur functions `s_{((q+1)^j)}(ζ^S)`, i.e. (bialternant) the minors of the `2^k`-point DFT with pair-free rows and columns `[0,m+q]∖[m−j,m−j+q]`; `(K1)` is one removed column. So the keystone at conductor `256` is one sentence: no singular `m×m` submatrix of `F_{256}` with pair-free rows and two-interval columns, `m ≤ 128`. The `2`-adic face works on it verbatim: rung `0` is the Weyl dimension mod `2` (`S`-free, conductor-free, **empty at `m = 128`**); Lascoux's expansion `s_λ(1+c) = Σ_μ D_{λμ}s_μ(c)` is the whole ladder (`98.9\%` of `113\,280` minors decided at `n = 16`, ties on full sections and middle layers); the minor is multilinear in the top-bit signs and the depth program is its `2`-adic Taylor expansion (depth `1` fold-invariant, depth `2` = §69's linear layer). No zero minor at `n = 16, 32, 64`, depth `≤ 2` — `(TOE^{++})`, measured. The conductor (Laplace) ladder over the fold ties in `99.5\%` of windows and every tie cancels (§77(g)) — like §74, no leading term. Next: the transversality `\ker A ∩ (ΣD_0)^{−1}\ker B = 0` as a kernel statement, or Delvaux–Van Barel's characterisation of rank-deficient submatrices of `F_{p^k}` (unread). Harness `ns1003ar_rectangular_schur.py` (`≈ 3.5` min). **The prize is not proved.**

**NS1004 §6 (2026-09-08, branch `claude/prize-alternative-routes-mahler`) — the even half of the parity step **is** `(K1)`; two dead ends recorded.** `[P]` Depth `≥ 1` ⟹ the minimiser count of the complement expansion is **even** (by §4's (P1) an odd count gives `v = v₀`, and the `i = j` term forces `v₀ < h`); `[M]` every one of the `924` even-count records measured has depth `≥ 1` (exhaustive, `h = 8,16,32`, `|W| ≤ 3`). Since `(K1)` asserts `v < ∞` and every odd-count record already has `v = v₀ < h`, **`(K1)` ⟺ the digit stream terminates in the even cases** — so the even half is not a residue the parity route leaves behind, it is the keystone. `[X]` **(P1) does not iterate**: with `c_i = π^{v₀}u_i`, `u_i ≡ 1 mod π`, the count re-enters as `v(N) = h·v₂(N)` because `v(2) = h`, so the second order mixes level `1` with level `h` and beyond the first digit the sum carries — that is §§55–56's carry law, whose tower §57 showed does not stop at rung 1. `[X]` **The bound `v ≤ v₀ + h·v₂(N)` is true but useless**: loose by `16.0×`/`4.9×`/`2.9×` at `v₂(N) = 1,2,3`, and `v₂(N)` is unbounded, so even a tight form would cap depth at `v₂(N)`, not at `2`. `[D]` §75's conductor-`256` terminal is finite only in name — `3^{128} = 2^{203}` fold-injective sets. Four confirmations that this is the wall: §74 (the Frobenius convolution's minimal terms always tie), §29(e), §47(f), §75; and externally, the Fourier principal-minor conjecture is proved only for square-free order. `[T]` `ns1004d_even_half.py`. **The prize is not proved.**

**NS1004 §4 (2026-09-08, branch `claude/prize-alternative-routes-mahler`) — the parity criterion: the odd half of the parity step, proved.** Residue field `𝔽₂` ⟹ every unit is `≡ 1 mod π`, so for any decomposition `x = Σ_i c_i` with `v₀ = min_i v(c_i)`: **`v(x) = v₀` iff the number of minimal terms is odd** `[P]`. Through NS1004 §1's complement expansion `e_j(T) = Σ_{i≤j}(−1)^{j−i}e_i(S)h_{j−i}(W)` this decides `v(e_j(T))` at **every depth** for an **arbitrary full section** — extending §67(FS), which decides only modulo `z^{h/2}`. Corollaries `[P]`: `v(e_i(S)) ≥ h/2` for every full section (from `E_S(X)E_S(−X) = 1−X^{2h}`) makes the `i=0` term the unique minimiser whenever `v(h_j(W)) < h/2`, giving `v(e_j(T)) = v(h_j(W))` there (recovering §67(FS) untruncated), hence **depth `≥ 1` requires `v(h_j(W)) ≥ h/2`** — necessary, and about the fold alone; at `|W| = 2` it reproduces §68 a third way. `[X]` **The strong form of the parity step is false**: the `i=0` term has `v(e_0) = 0`, so an always-odd count would force depth `0` everywhere, against the measured depths `1` and `2`. The even cases are exactly where depth lives — and §74 reaches the same conclusion from the Frobenius side (its convolution's minimal terms always tie). `[M]` On the ground state, even counts occur only at `j ≡ 3,6,7 (mod 8)` (exhaustive, `h = 8,16,32`, `|W| ≤ 3`); `[X]` that congruence is false once the fold is sectioned (`h = 16`, `W = {0,6,24,10}`, `j = 2, 10`). The even half is `THE_COMPLETE_CHAIN` §5's second-order Frenkel and stays open. `[T]` `ns1004c_parity_criterion.py`. **The prize is not proved.**

**NS1003 §76 (2026-09-08) — `[X]` scope correction of §§72–73.** THE_PROOF's reduction of the free strata to base `e_1`-TIVs is coordinate-section only (§75), so §72's `2^{75.2}` bound closes the named-prime residue of the safety half **on the structured family** (every line the attack uses), not on general lines; a general line `E_T·H` descends by `(TOE)`'s recursion to a rung-`j` silence at conductor `256` against the line's data — open over `ℤ` and modulo `𝔭` alike, bounded today only by O026 §100's vacuous `5/64`. Net: both halves closed at the named prime on the structured family; the general line open in char `0` and at `p` with the same base object — `(TOE)` at conductor `256`. **The prize is not proved.**

**NS1003 §75 (2026-09-08) — the decisive audit.** THE_PROOF's descent covers only the coordinate-section (monomial/cyclotomic) lines — its normal form `e_1 = ⋯ = e_{a−1} = 0` is the monomial specialization; a general line needs B129(b)'s extremality (retracted on measurement) or a section-free bound (open); its terminals are **`(K1)` at conductor `≤ 256` for every interior `j`** (B151(iii)), proved for `j ∈ \{1,2,m−2,m−1\}`. Both chains rest on the same keystone; `[X]` proposal §7's conditional withdrawn. The characteristic-zero core: `(K1)` at conductor `256`, `\|U\| ≤ 128`, interior `j`; `(TOE)`/section-free bound; `s' ≠ 1`; propagation. `[D]`. **The prize is not proved.**

**NS1003 §74 (2026-09-08) — the two-lemma proof shape is dead.** The Frobenius identity `(−1)^je_j(T)^2 + 2Φ_j(T) = (−1)^je_j^{(h)}(V)` is exact (checked on every divisible layer of `260` random sets), but on every divisible record the minimal terms of `Φ_j` tie and `v(Φ_j)` exceeds the minimum: the second layer is cancellation, not a leading term. `[X]` the chain proposal's §2 route withdrawn in place. The char-`0` terminal is `(K1)` at conductor `256`; its two-point part at `h = 128` is one explicit MQ system (`128` quadratics, `108` unknowns, three folds, `j = 63`), sampled empty. **The prize is not proved.**

**NS1003 §73 (2026-09-08) — the two chains reconciled on the safety side.** (GR) THE_PROOF's descent has good reduction at every odd prime: its only determinant `\mathrm{Res}(A_e,A_o) = ±∏(t_i+t_j)` has `2`-power norm (only `2` ramifies in `ℚ(ζ_{2^m})`), so the tower is characteristic-free and the prime enters only at the base. (FS′) the free strata are the base `e_1`-TIVs, counted by B140's formula and bounded by §72 (`2^{75.2}`). (CT) the characteristic-zero terminal is **`(K1)` at conductor `256`, mass `≤ 128` — finite** (B151(iii)). NS1003's chain lacked exactly (GR) (§65(c) read accidental sets at the top level); with it both chains share one base and one residue. Residual bookkeeping: rung-`j ≥ 2` silence at the base. `[D]`. **The prize is not proved** — open: `(K1)` at conductor `256`, `s' ≠ 1`, propagation, the marked links.

**NS1003 §72 (2026-09-08) — the safety half's named-prime residue is bounded by the same certificate.** The residue at the base is the ternary count `\#(𝔭 ∩ \{0,±1\}^{128})` (B140, orthogonality; B150 good reduction makes it the entire prime-dependence). (SB) sub-box clique bound: fix the coordinates outside a certified sub-box `I`; the completions inside are a Plotkin clique; so `\#(𝔭 ∩ \{0,±1\}^L) ≤ 3^{L−\|I\|}·⌊(R^2+1)/(R^2+1−2\|I\|)⌋`. With the certified `λ_1(L_{[0,82)}) > 14`: **`≤ 5·3^{46} = 2^{75.2}`**, against `2^{126.857} − 2^{101.4}` — `51` bits to spare, today. Both halves are one certificate; the named prime drops out of the safety half; what remains is `(K1)`, `s' ≠ 1`, propagation over `ℚ̄`. Inherits the residue identification `[P as marked]`; the `\{−2..2\}` count is not bounded this way. `[P]`+`[T]` `ns1003ap_safety_residue.py`. **The prize is not proved** — its open content is now characteristic zero.

**NS1003 §71 (2026-09-08) — the attack half closes from a partial certificate.** Plotkin's clique bound: `λ_1(L_I) > R` ⟹ every collision class of the ternary family has `≤ ⌊(R^2+1)/(R^2+1−2\|I\|)⌋` members, so the distinct certificates number `≥ \|F\|/N(R)`. With `\|I\| = 84`, `R = 13.5`: `≥ 2^{127.55} > 2^{126.857}` — the full injectivity radius `18.11` (months) is not needed; radius `13.5` in dimension `84` is hours and is **running** (`enum84.py`). With it, `ε_{\rm mca}(δ) > 2^{−128}` for every `δ > δ^*` at `r_{\rm BLS12-381}` is unconditional: `(E0)`, the closed-form census, the sign condition, (PL), one enumeration. `(K2)` certified outright at rank `64` (`λ_1 > 16`, `68` s) and `72`. `[P]`+`[T]` `ns1003ao_plotkin_closure.py`, `[R]`. Safety untouched. **The prize is not proved** — its lower half is one running computation from proved. *(Landed 2026-09-08 on `\|I\| = 83` at radius `14`: see the paragraph at the top.)*

**Proof chain proposal (2026-09-08) — `notes/PROOF_CHAIN_PROPOSAL_20260908.md`.** One organizing principle (the three places of `ℤ[ζ_n]`: Galois = shell closure, the ramified prime over `2` = depth, the split primes over `p` = certificates, no symmetry), seven links with status, and the minimal open set: **`(Θ1)` bounded depth** (`8 ∤ e_j(T)`, the `2`-power Chebotarev; proof shape through the Frobenius identity — no ties off the middle layer, norm parity on it, since the middle layer is the real layer), **`(Θ2)` the dimension-`82` certificate** (radius **`14`** of `18.11` certified today, `8571` s; remaining factor `2^{8.2}`), **`(Θ4)` the named-prime safety count** `\#(𝔭 ∩ [−2,2]^{128}) ≤ 2^{67}` (heuristic `2^{42}`; symmetry, Poisson with absolute values and packing all fail — a new idea is needed), plus `s' ≠ 1` and propagation. Depth-`2` locus scans stopped: depth `2` sits on the exact middle layer `j = |T|/2` for every fold with `\|W\| ≤ 7` at `h = 32` and `\|W\| ≤ 5` at `h = 64`; that is a lemma for `(Θ1)`, not the theorem. **The prize is not proved.**

**NS1003 §70 (2026-09-08) — divided differences, the Taylor form, and `[X]` a second correction.** `e_j(T) = Σ_wc_we_j(S∖γ_w)` (partial fractions), `e_j(S∖γ) = p_j(γ)` a polynomial in the removed root, one-point records units; two points: `e_j(T) = Σ_{k≥1}D^kq(α)(απ)^{k−1}`, `π = ζ^{−d} − 1`, terms = multiple-removal records, `v(e_j(T)) = v(q(α)−q(β)) − 2^{v_2d}`. `[X]` §69's `(DR_2)` is false: four-point folds `\{0,c,2c,c+h/2\}` carry depth-`2` sections on layer `h/2−2` (`v = 64` at `h = 32`; `128,144,136,128` at `64`). All depth-`2` values seen in `[2h, 5h/2−6]`; sectioned maxima at `h = 64`: `144, 150 < 154`. `(K1^{++})` (depth `≤ 2`) stands; the depth-`2` locus is an exact finite test per conductor. `[P]`+`[T]` `ns1003an_divided_difference.py` (`4` s). **The prize is not proved.**

**`THE_SYNTHESIS.md` (2026-09-08) — the campaign in one document; the dictionary across three arcs.** A synthesis pass banking no new mathematics: every claim transcribed from a banked section with its tag and citation. Written because the framing reset three times in nine days (S-series → O026 → NS1001–1003), each reset leaving results **retired, not refuted** under a vocabulary the next arc stopped citing — which is how the findings got scattered. §1 reconciles the three vocabularies fact by fact; §§2–7 assemble the safety half top-down on §65's spectral-gap theorem, then the attack half; §8 is the residue as standalone propositions (`(K1)`, `(KS)`, `(CT)`, `(TOE)`, `(DR_2)`, `(K2)`/`(C𝔭)`, `s' ≠ 1`, `(E2)`/`(E4)`, propagation); §9 the do-not-repeat ledger; §10 the loose threads. `[X]` Corrected in place after §70: the shortest path named at first writing was "derive §69's threshold `16 \mid (a−b)`", but §70 refutes `(DR_2)`, so the classification route is closed. The live target is the **inequality** `(K1^{++})` — depth `≤ 2`, every value in `[2h, 5h/2−6]` — which survived both refutations and with §58's `5h/2−6 < 3h` gives `(K1)` at every conductor at once; the concrete next step is to generalize §70's two-point valuation formula `v(e_j(T)) = v(q(α)−q(β)) − 2^{v_2d}` to `w` removed points, i.e. bound the divided difference's valuation, which is uniform in the family in the way the classification route was not. `[T]` `ns1003ag`–`ns1003am` all re-run green. **Recovery pass (same day):** eight retired bricks audited against the open links; six independent. `[X]` **Two corrections to banked claims.** (1) The `(C𝔭)`/TIV conflation: TIV is record-silence at rung `3`, `(C𝔭)` is the certificate-collision census at rung `8193` — different objects, and S028's bridge is about TIV. (2) **NS1003 §59's energy floor is a rediscovery**: O026 §104 (`e8c16857`) proved `λ_1(Λ)^2 ≥ p^{2/L}` on the same prime ideal `𝔭 = (p, ζ−g)` with the same value `p^{2/L} = 16` three days earlier (and `THE_PROOF.md` credits it further back as R404's weight floor), so §59's "first effective, unconditional statement at the named prime" is superseded as a priority claim; §59's genuine additions are the Galois-transitivity argument and the two priced-out routes. **Two live, already-proved, unexploited results:** O026 §100's bound of `5/64` on the `𝔭`-silent fraction of pair-free configurations, now unconditional since §39; and O026 §106's Minkowski bracket, which certifies correlated agreement one rank-bracket below `δ^*` (`a' = 8193/32769/65537`, beyond Johnson in every menu row) **for every deployed field** — its relation to §62's dimension-`82` certificate on the same ideal is unchecked and is the named next step. **The prize is not proved.**

**NS1003 §69 (2026-09-08) — the depth-`2` locus for two and three removed points, exactly; `[X]` `(DR′)` refuted.** "Some section over `V` has depth `2` on layer `j`" `⟺ τ_{V,j} = e_j(V)/2 \bmod 2 ∈ \mathrm{im}\,L_V`, decided by linear algebra for every section at once. Two points at `h = 16..128`: exactly the middle layer over the folds with **`16 \mid (a−b)`** — the antipodal coset and, from `h = 64` on, `\{0,16\}`, `\{0,32\}`, … (sections with `v = 138, 266, 282` verified exactly, all `≤ 5h/2 − 6 < 3h`). Three points at `h ≤ 64`: never. So §63's `(DR′)` is false (its `n = 64` test was one conductor too low); corrected `(DR_2)`: `4 \mid e_j(T)` ⟹ two removed points with `16 \mid (a−b)`, middle layer. Rank `L_V = h/8+2` at the middle layer for every `e`; `\mathrm{ord}\,τ = h/2 + 2^e − 6` (`e = 3, 4, 5`), `e = 2` excluded by order, `e = 3` by structure. `[T]` `ns1003am_two_point_rigidity.py` (`30` s). `(K1^{++})` now needs the sectioned maximum over the new families `< 3h`. **The prize is not proved.**

**NS1003 §68 (2026-09-08) — the two-point depth-`1` law.** Depth `≥ 1` is a fold property; for `V = ℤ/h∖\{a,b\}` the complement expansion of §67 has every term of known order, and a leading-term argument gives the exact order of `\bar e_j(V)`: `2^e(2^b−1)` (`e+b < \log_2h`), `h − 2^e` (`e+b = \log_2h`), zero iff **`v_2(j+1) + v_2(a−b) ≥ \log_2h + 1`** (`e = v_2(a−b)`, `b = v_2(j+1)`, `h ≥ 8`). The only ties (odd `i`) cancel by parity. The antipodal coset is the unique pair with threshold `v_2(j+1) ≥ 2` — the rigid family is worst by the law. `[P]`, `[T]` `ns1003al_two_point_law.py` (exhaustive to `h = 64`, `10` s). `(DR′)` for two points = the second digit on the divisible layers, open. **The prize is not proved.**

**NS1003 §67 (2026-09-08) — the two remaining kernel laws are theorems; the full-section identity.** Shift invariance of `H` gives the ground-state law `\bar e_l(H) ∈ z^{h−2^{v_2 l}}A` (exact order via the unit `[h−1,l−1]_ζ`); the consecutive-layer identity `(1+u^vX)E_{V∖v} = E_V` gives `\bar e_j(V∖v) + u^v\bar e_{j−1}(V∖v) = R_H = (h/4)z^{h−1} = 0`, i.e. reflection; translation by `h/2` and the low part `z^{h/2−2}(1+z)` give pairing with constant `z^{h−2}(1+z)`; rank `L_V ≤ h/8+2` (equality measured to `128`). For every fold-injective `T`, completing to a full section gives `\bar e_j(T) ≡ h_j(W) \bmod z^{h/2}`, `W` the fold's complement: depth `≥ 1` needs an antipodally symmetric multiset-sum distribution of `W` — a fold-only obstruction, `v_2(j+1)+v_2(a−b) ≥ \log_2h` for two points. `[P]`, `[T]` `ns1003ak_kernel_laws.py` (`50` s). `(DR′)` is the deep half. **The prize is not proved.**

**NS1003 §66 (2026-09-08) — Frobenius closure over `𝔽_{p^f}`: §65 in the finite field, exact on the fold tower.** For prime-field-valued `f_0` with `μ_n ⊂ 𝔽_{p^f}`, `\hat f_0(i) = 0 ⟹ \hat f_0(pi) = 0`; a gap of `a` frequencies closes every shell with `2^{s+e(p)} ≤ a`, `e(p) = \min\{e : 1 + 2^eℤ/n ⊆ ⟨p⟩\}` (`= v_2(p−1)` or `v_2(p+1)+1`, capped at `m`), and this is sharp: the field loses exactly `e(p) − 1` levels of the tower. `e(p) = m ⟺ p ≡ 1, −1, n/2 − 1 \pmod n` — the NTT-friendly and circle-friendly primes lose every level; at the prize's field the symmetry mechanism is identically trivial, and a symmetry proof of one level at rung `2^{13}` would need `𝔽_{p^{128}}`. T3 of the flagship ledger on the tower; `[P]` two lines each, `[T]` `ns1003aj_frobenius_shells.py` (`5` s). The `n = 64` depth scans are final (`(DR′)` stands; `58 = 1+6+15+28+8` kernel sections of size `≤ 2`). Delineation only. **The prize is not proved.**

**NS1003 §65 (2026-09-08) — the spectral gap theorem on a cyclic `2`-group (shell closure): the generalized structural fact behind the char-`0` safety half, proved in five lines.**
For `f : ℤ/2^m → ℚ`: `\hat f(i) = 0 ⟹ \hat f(bi) = 0` (`b` odd) — the zero set of `\hat f` is a union of `2`-adic shells — and
a gap of `a` consecutive nonzero frequencies *anywhere* forces period `n/2^{⌊\log_2a⌋}` (`n/2^{⌊\log_2a⌋+1}` for the top
window). Proof: `σ_b(\hat f(i)) = \hat f(bi)`; a window of length `a` hits every shell `s` with `2^{s+1} ≤ a`. Theorem A is
the case `f = 1_A`, top window; this holds for every rational weight and every window, and it is the entire char-`0`
structure theorem of the moment-map line at every rung (pierced at `a` ⟹ cosets of `μ_{2^{⌊\log_2a⌋+1}}`). Checked on all
`65\,536` `0/1` functions at `n = 16` (every window) and samples at `32`. **General lines** need (TOE): at `n = 16` no
Toeplitz minor of a pair-free set vanishes; the leading-term mechanism decides every unique-minimum case and none of
the tie cases (`5, 33, 56\%` at sizes `2, 3, 4`). **At `p`:** shell closure moves the zero to a *different* prime above `p`;
the accidental solutions are its failures modulo one prime, the family `𝓛(n,a)` of §§59–62. Harness
`ns1003ai_gap_theorem.py`. **The prize is not proved.**

**NS1003 §64 (2026-09-08) — the kernel laws are carried by the shallow term; two proved, the exact value `z^{h−4}(1+z^2)`.**
In `A = 𝔽_2[z]/(z^h)`, `u = 1+z`, the ground-state twist splits the section map exactly: `e_{j−1}(V∖v) ≡ g_N(v) + D(v)`,
`g_N(v) = Σ_{c≤N}(N−c+1)u^{vc} + z^{h/2}Σ_{c≤N}\binom{N−c+1}{2}u^{vc}` (**no ground-state records**), `D(v)` deep
(`\bar e_l(H) ∈ z^{h/2}A`). **The shallow term alone has every law of §63(b)** (`h = 32..512`; orders `h/2−2`, `h−4`, `∞`
by `v \bmod 4`); **`D(v) = 0` on all even `v`**. Proved: `4 \mid v ⟹ \bar w_v = 0` (both sums cover an even number of
full periods of an element of order `≤ h/8`); `v ≡ 2 \pmod 4 ⟹ g_N(v) = Σ_{i<h/4}u^{4i} = ∏_k(1+u^{4·2^k}) = z^{h−4}` and
**`\bar w_v = z^{h−4}(1+z^2)`** exactly. Odd `v`: half-period Dirichlet sums; reflection and pairing verified on the
shallow term to `h = 512`, derivation pending. Harness `ns1003ah_shallow_term.py`. **The prize is not proved.**

**NS1003 §63 (2026-09-08) — the depth-`2` sections are a linear subspace of codimension `h/8 + 2`; depth `2` at `n = 64` only over antipodal-coset folds; `(DR)` restated on the fold.**
§53 modulo `4`: `e_j(T_s) = e_j(V) − 2Σ_{v∈s}ζ^ve_{j−1}(V∖v)`, so for `4 \mid e_j(V)`, **`4 \mid e_j(T_s) ⟺ Σ_{v∈s}\bar w_v = 0`**
in `𝔽_2[z]/(z^h)` — the depth-`2` sections are the kernel of a linear map. For `V = H∖\{0,h/2\}`, `j = h/2−1` (`h = 32, 64,
128`): `\bar w_v = 0` iff `4 \mid v`; `\bar w_v = \bar w_{−v}`; one class on `2 \bmod 4`; pairing law `\bar w_a + \bar w_{h/2−a}
= ` const; **rank `h/8 + 2` (`6, 10, 18`)**; confirmed on all `466` small sections and `675/40\,000` random ones. Kernel
sections at `n = 128` have `v ∈ \{130, 132, 138\} < 154`; non-kernel `≤ 98`. **All `496` two-point folds at `n = 64`
with sections: depth `2` exactly over the `16` antipodal cosets `\{c, c+16\}`, no other; `0` hits in `100\,000` random
fold-injective sets.** `[X]` §62's `(DR)` → **`(DR′)`: `4 \mid e_j(T)` ⟹ fold `= H∖\{c,c+h/2\}`, `j = h/2−1`, `s ∈ \ker L_V`.**
Route to `(K1^{++})`/`(K1)` unchanged. Harness `ns1003ag_section_map.py`. **The prize is not proved.**

**NS1003 §62 (2026-09-08) — the first certified radii at the named prime, the three-point defects, and the depth-rigidity route.**
Exact unpruned enumeration on BKZ-`40` bases **certifies `λ_1(L_I) > 12`** at `p = r_{\rm BLS12-381}` for `I = [0,82)` and two
random `82`-subsets (`114`–`335` s; reproducible harness `ns1003af_certificate_radius.py`, `141` s, long-double GSO): **no two
admissible certificates on `I` differing in `≤ 36` of `82` coordinates collide mod `p`** — effective, unconditional, `9×`
beyond §59's energy floor. Cost `∝ R^{22}` on these bases: radius `14` ≈ `1` h, `16` ≈ `1` d, the full `18.11` ≈ `2` weeks of
one core (a BKZ-`60`+ basis cuts it by orders of magnitude); expected to hold with probability `≈ 1 − 2^{−9}`. `𝔭_1𝔭_3`
(dim `128`, det `p^2`): BKZ-`40` shortest `78.5` vs GH `43.3`, radius `8` certified; `22.63` running. **All `1\,953`
three-point defects at `n = 128`, all layers:** no zero record, histogram `\{0: 116\,862, 1: 318\}`, max `v = 90 < 2h` —
enlarging the defect *lowers* the depth; every known depth-`2` record is `H∖\{c, c+h/2\}` at the middle layer. **Route:**
`(K1)` at conductor `n` is `v < ∞`, the data say the ceiling is `3h`, so the target is **`(K1^{++})`: `8 ∤ e_j(T)`**, via
**`(DR)`**: the fold-injective solutions of the mod-`4` half-arc identity in `𝔽_2[ℤ/h]` are exactly the rigid family, plus
§58's exact `5h/2 − 6 < 3h`. Counting-free, floor-free, parametric if fold-hereditary. Next: exhaustive mod-`4` scan at
`n = 64` with sections; fold-heredity of the identity. **The prize is not proved.**

**NS1003 §61 (2026-09-08) — the sign condition costs `2`, not `2^8`; the dimension-`82` certificate under reduction; no depth `3` at `n = 128`.**
O026 §115's piercing condition is `ΣY ≡ s_0 \pmod{256}` on the coset set `Y`; a ternary signature with `z` zeros has
`\binom{z}{(z−2)/2}` realisations whose "both" pairs contribute the **even** `2a_i+128`, so the condition is a support
parity (**factor `2`**) plus an even residue reached in full by the `b`-subset sums (all `128`, `80` random cases). `[X]`
§60(b)'s `|I| = 86` reading is superseded: the admissible subfamily on **`82`** coordinates has `2^{127.97} ≥ 2^{126.857}`
members and **the certificate is `λ_1(L_I) > 18.11`, Gaussian `18.89`, ratio `1.043`.** With `fpylll` installed in-session,
`L_I` for `I = [0,82)` at `r_{\rm BLS12-381}` was reduced: shortest basis vector `35.06 → 29.38 → 24.66 → 23.69 → 22.14`
through BKZ-`40`, no vector in the box — evidence, not a certificate (that needs exact enumeration to `0.96 × \text{GH}`).
O026's "`≤ n/M`" tax is the worst case; for the bulk it is `2`, raising §46(c)'s census by `7` bits, `a^*, δ^*` unchanged.
**Depth `3`:** all `T = [0,64)∖\{0,w\}`, all `j`, `n = 128`: `3 843` nonzero records, histogram `\{0: 3794, 1: 48, 2: 1\}`,
unique depth-`2` at §58's `(32,31)`, `v = 154`. Harnesses `ns1003ad_depth3_scan128.py`, `ns1003ae_sign_condition.py`.
**The prize is not proved.**

**NS1003 §60 (2026-09-08) — the effective routes to the named prime, mapped; `[X]` the Coleman reading corrected.** The
certificate coordinates are forced (§46(b)–(d): subset sums of the half-system of `μ_{256}`), so the only finite
certificate is an **injective subfamily**: all ternary vectors on an index set `I` are injective mod `p` **iff**
`L_I ∩ [−2,2]^I = \{0\}`, `L_I = 𝔭 ∩ ℤ^I` (`\det = p`), certified by `λ_1(L_I) > 2\sqrt{|I|}` (verified on every `I` at
six small parameters). At the prize `|I| = 81` (`2^{127.38} ≥ 2^{126.857}`): GH `λ_1 = 19.28` vs radius `18.00`, ratio
`1.071`, `2^{−12}` expected bad points — **a finite SVP-type certificate in dimension `81`, marginal, not run**; with
§46(c)'s `2^8` sign tax `|I| = 86` and `17.50 < 18.55`, expected to fail. **The `\sqrt p` threshold:** the budget is
`p^{0.498}` and a family of that size has difference radius `= λ_1^{\rm GH}(𝔭)` to three decimals (`10.95` vs `10.88`),
so emptiness is structurally marginal and the counting form `(C𝔭)` is the only one with slack. **`B`-term** cheap
(`λ_1^{\rm GH} = 43.3` vs `22.6`; `B = 0` makes `A = T/128`). **`[X]`** the review's gloss "§54's identity is the relative
norm `N_{ℚ(ζ_{2n})/ℚ(ζ_n)}`" is wrong: `E_{T̃}(−Y)` is the Galois conjugate of `E_{T̃}(Y)` only when every element is
odd; the norm is in the *evaluation* variable `Y`, Coleman's operator matches in form only, and the "norm-coherent
family" lead is withdrawn. Harness `ns1003ac_effective_routes.py`. **The prize is not proved.**

**NS1003 §59 (2026-09-08) — the named prime: `(C𝔭)` is an ideal-lattice count.** The one place `|𝔽|` enters the chain
(§46(d)) asks `\#(L∩[−2,2]^{128}) ≤ 2^{67}` for the covolume-`p` lattice `L = \{v : Σv_iy_i ≡ 0 \bmod p\}`. `\det L = p`
forces the `y_i` to be a **half-system** of `μ_{2h}`, so `\{ζ^{a_i}\}` is the power basis up to signs and `v ↦ Σv_iζ^{a_i}`
carries the box onto itself and **`L` onto the prime ideal `𝔭 = (p, ζ−g)` of `ℤ[ζ_{2h}]`**, `N(𝔭) = p`. Since `2h \mid p−1`
(`r_{\rm BLS12-381}` has `2`-adicity `32`) `p` **splits completely**, `\mathrm{Gal}` permutes the `h` primes simply
transitively and acts by signed permutations of the power basis, so **the box is Galois-stable and all box-counts are
equal**. Effective consequences: **(i)** `p = N(𝔭) \mid N(α) ≠ 0` against `|N(α)| = |\mathrm{Res}(V,X^h+1)| ≤ M(V)^h ≤
‖v‖_2^h` gives the **energy floor `Σv_i^2 ≥ p^{2/h}`, at the prize `≥ 16`, attained at `(2,5),(4,41),(4,73),(8,17),(8,97)`
— the first effective, unconditional statement at the named prime**, certifying `2^{78.6}` box vectors as non-relations
(above the `2^{67}` budget, so not vacuous). **(ii)** `k` primes need energy `p^{2k/h}`, so `k = 3` is impossible
(`3947 > 4h = 512`) and `T = hA − B` exactly, `B` on energies `≥ 250`. **(iii)** Two mechanisms priced out with exact
deficits: **packing** needs `λ_1 ≥ 103.5` while Minkowski caps `λ_1 ≤ \sqrt h p^{1/h} = 44.98` (fails by `2^{61.6}`, for
every prime of this size), and **absolute values** on the exact identity `\#(L∩\text{box}) = p^{−1}Σ_k∏_iD(ky_i)` give
`1.6422^{128} = 2^{91.6}` against the budget `2^{67}` (overshoot `2^{24.6}`) while the main term `5^h/p = 2^{42.35}` sits
`2^{24.65}` below it. **So `(C𝔭)` is a phase-cancellation statement in an ideal lattice of a `2`-power cyclotomic ring —
the Ring-LWE object — and §46(d)'s `25` bits of slack are exactly consumed by the `L^1` loss of the kernel.**
Harness `ns1003ab_ideal_lattice_descent.py`. `(E2)`/`(E4)` remain open. **The prize is not proved.**

**Literature review of the smooth domain (2026-09-08) — the Frobenius tower is Coleman's norm operator; the keystone is not published.**
Six scanners ran `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md`, plus one in-session broad sweep; report
`notes/LITREVIEW_20260908_smooth_domain.md`, detail in `notes/litreview_20260908/`. **(a)** §54's identity
`E_T(−Y^2) = E_{T̃}(Y)E_{T̃}(−Y)` is, letter-for-letter, **Coleman's norm operator** at `p = 2` (Coates–Sujatha
Def. 2.2.1 / Prop. 2.2.3, after Coleman 1979) with the twist resolved to `𝒩f = f`; Coleman's interpolation theorem
is about **units**, and our records are not units, so "is any family norm-coherent up the tower?" is the new top lead.
**(b)** `(K1)`/`(K1_p)` are **not** in the literature — it studies Fourier **minors** `\det F(I,J)` (two index sets),
never `e_j(T)` (one). Delvaux–Van Barel was **obtained in full** (KU Leuven TW470): its Lemma 9 *is* our mod-`p`
shadow, used at every `m`; its Thm 10 + Lemma 8 give the exact extremal **coset-built** configuration; digest in
`refs/lit/`. **(c)** §58's `5h/2 − 6` is **not** an Iwasawa `μp^a + λa + ν`. **(d)** Every divisibility theorem in
range (Ax–Katz, McEliece, Stickelberger, Gross–Koblitz at `p=2`) is a **floor**; `(T4)` needs a ceiling, and the only
upper-bound-shaped technique found is Kliuchnikov–Maslov–Mosca 2013 Lemma 5. **(e)** `q`-Lucas is **vacuous** on
`\binom hl_ζ`. **(f)** Broad sweep (`..._broad.md`): our vanishing condition *is* cyclotomic divisibility of a
subset-sum mask — the object of the integer-tiling literature — and Coven–Meyerowitz's `(T1)` bookkeeping yields a
**new rung**: vanishing at `r` levels of the fold tower forces `2^r \mid \binom{|T|}{j}`
(`experiments/ns1003aa_tiling_corollary.py`, PASS, `r = 4` observed), with §28(b) the case `r = 1`. Twelve citation
corrections; five documented dead ends. **The prize is not proved.**

**NS1003 §58 (2026-09-07) — the exact growth law of the worst family.** Split `e_j = P + ζQ` (even/odd coefficient
indices), `v(e_j) = \min(vP, vζQ)`; self-similarity `T_h = 2T_{h/2} ⊔ (2[0,h/2)+1)` gives `e_j(T_h) = Σ_lζ^{l^2}[h/2,l]_ξ e_{j−l}(T_{h/2})`.
Measured: `v(ζQ_j) = h + 2^{v_2(j+1)+1} − 6 (+h/2 \text{ at the middle})` for every odd layer, `v(P_{\rm mid}) = h/2 + 2M(h/2)`;
hence **`M(h) = \min(h/2 + 2M(h/2), 5h/2 − 6)`: `M = 2, 8, 24, 64, 154, 314, 634, 1274` at `h = 4..512`, `M(h) = 5h/2 − 6`
for `h ≥ 64` — the depth saturates at `2`** (`[X]` §57's "unbounded" corrected). Exact `O(h^3)` evaluation via
Gaussian-binomial units. Remaining symbolic step: the `Q`-law's `2^{b+1}−4`-digit finite-difference cancellation.
Whether any fold-injective set reaches depth `3` is open. Harness `ns1003z`. The prize is not proved.

**NS1003 §57 (2026-09-07) — the ground state, the twisted product, and the refutation of `(K1^+)`.** `e_l([0,h)) =
ζ^{l(l−1)/2}\binom hl_ζ` with **`v = h − 2^{v_2 l}`** (Kummer-type identity), `E_H(X)E_H(−X) = 1 − X^n`; every fold-injective
`T` is `E_H·E_s(−X)/(E_WE_s)`, the deep regime a tie among ground-state terms (`n = 16` by hand). **`(K1^+)` is false at
`n = 64`**: `[0,32)∖\{0,16\}`, `j = 15`, `e_{15} ≠ 0`, all coefficients `≡ 0 \bmod 4`; the family `[0,h)∖\{0,h/2\}`,
`j = h/2−1`, has `v/h = 0.5, 1, 1.5, 2, 2.4` at `n = 8..128` — `[X]` §58: the depth saturates at `2` (`M(h) = 5h/2 − 6`,
`h ≥ 64`), not unbounded. Retractions in place; identities and `n ≤ 32` theorems stand. Harness `ns1003y`.
The prize is not proved.

**`[X]` (NS1003 §57, 2026-09-07):** the conjecture `(K1^+)` — `4 ∤ e_j(T)` for every fold-injective `T` — asserted as "holds everywhere tested" in §§53–56 below, **is false at `n = 64`**: `T = [0,32)∖\{0,16\}`, `j = 15`, has `e_{15}(T) ≠ 0` with every coefficient `≡ 0 \bmod 4`; the family `[0,h)∖\{0,h/2\}`, `j = h/2−1`, has `v/h = 0.5, 1, 1.5, 2, 2.4` at `n = 8..128`. The identities of §§53–56 stand; the `n ≤ 32` theorems stand; the claim that rung `1` is the last rung does not.

**NS1003 §56 (2026-09-07) — the integer form of `(K1^+)`.** Eisenstein in `ℤ[ζ_n]/4`: `z^h ≡ 2(1+z^{h/2})`. With the
integer Hasse digits `D_m = Σ_{|S|=j}\binom{ΣS}{m}`, `e_j(T) ≡ Σ_{m<h}(D_m + 2D_{h+m} + 2[m≥h/2]D_{m+h/2})z^m \pmod 4`:
**`4 \mid e_j(T)` iff the `D_m` are even below `h` and `D_m/2 + D_{m+h} + [m≥h/2]D_{m+h/2}` are even below `h`** — never,
for fold-injective `T`, in any test (`0` disagreements on `37 000` pairs). The half-arc identity fails at the
augmentation for every deep pair at `n = 16` but needs full resolution for `≈ 6\%` at `n = 32`: no coarse-level
argument can prove `(K1^+)`. `v(e_1(T)) = \min\{m : \#\{t : m ⊆ t\} \text{ odd}\}` always. The session ends with `(K1)`
in its most elementary integer form, unproved. Harness `ns1003x`. The prize is not proved.

**NS1003 §55 (2026-09-07) — the carry law, decomposed.** Split pairs collapse by Lucas to a doubled core and one
block of `2^{a+1}` singles: `R = Σ_{2^a ≤ j}Σ_{|I|=j−2^a}u^{2ΣI}ē_{2^{a+1}}(T̃∖I)`. Divided by `ν` the law is a **half-arc
identity in `𝔽_2[ℤ/h]`**: `4 \mid e_j(T) ⟺` deep and `Σ_{ΣS \bmod n < h}u^{ΣS} ≡ u^{h/2}Σ_{ΣS_1+ΣS_2\ \rm even}u^{(ΣS_1+ΣS_2)/2}`
(`0` disagreements). **Antipodally closed sets satisfy it** (`512/512`, odd `j`, `n = 16`); **fold-injective sets never**
(`0/259` deep pairs): `(K1^+)` is exactly "no antipodal pair breaks a parity identity the antipode establishes", and the
`a = 0` block exhibits the matching `S ↦ (S∖d, \{d,d+h\})` that fold-injectivity removes. The separating identity is
not proved. Harness `ns1003w`. The prize is not proved.

**NS1003 §54 (2026-09-07) — the Frobenius tower.** For the integer lift `T̃ ⊂ [0,n)` of a fold-injective `T`, exactly
`e_j^{(n)}(T) = e_j^{(2n)}(T̃)^2 + 2(−1)^jΣ_{i<j}(−1)^ie_i^{(2n)}(T̃)e_{2j−i}^{(2n)}(T̃)`: **the second `2`-adic layer at
conductor `n` is the first layer at conductor `2n`** of the same integer set, and the `r`-th layer is the wrapping
data at `2^{r−1}n`. **Digit formula** `ē_j(T̃) = Σ d_mz^m`, `d_m = \#\{S : m ⊆_{\rm bits} ΣS\} \bmod 2`, and the
**shallow valuation law** `v(e_j(T)) = \min\{m : d_m = 1\}` whenever `< h` (proved; §29's ladder in closed form;
`0` failures on `40 000` pairs). With `ε = (1−ζ_{2n})^n/2 ≡ u^h`, **`4 \mid e_j(T) ⟺ ē_j(T̃) = νw` and
`(1+ν)w^2 = Σ_{i<j}ē_iē_{2j−i}` in `𝔽_2[ℤ/n]`** — `(K1^+)` is a finite statement in Lucas digits (the carry law), no
cyclotomic arithmetic, `0` disagreements. `ν`-ladder `Ē_{T̃} = Ē_V + νĒ_{V∖s}Ē_s^{\rm odd}` and **Newton form**
`G_i(s) = Σ_l ē_{i−l}(V)p_l(s)`: the section enters only through `p_1(s) = ē_1(s)` under Frobenius and Galois.
**Lemma:** `D(R) = F_j^{\rm os}F_j^{\rm es}` (`D = u\,d/du`), so `R` is a Frobenius image throughout the deep regime and
the carry law is one equation — **in counts, `4 \mid e_j(T) ⟺ N_j(m) ≡ N_j(m+h) ≡ R_{2m−h} \pmod 2` for all `m`**,
`R_l` the split `2j`-subset-sum parities of the integer lift. `(R1)` = this never happens: open. Harness `ns1003v`.
The prize is not proved.

**NS1003 §53 (2026-09-07) — the section ladder.** §52's identity expands exactly in the section,
`e_j(T_s) = Σ_{R⊂s}(−2)^{|R|}ζ^{ΣR}e_{j−|R|}(V∖R)`: the `2`-adic blocks of `h` digits are graded by the order in `s`.
**Rung `1` (mod `4`) is `𝔽_2`-linear**: some section has `4 \mid e_j(T_s)` iff `E' = e_j(V)/2 \bmod 2` lies in
`W = \mathrm{span}\{ζ^ve_{j−1}(V∖v) \bmod 2\} ⊂ 𝔽_2[ℤ/h]`, with `w_v = Ψ(u^v)` for one polynomial
`Ψ(Y) = Σ_{i<j}ē_i(V)Y^{j−i}`. **Measured: never** — `0/4` at `n = 16`, `0/564` at `n = 32` (exhaustive), `0/38` at
`n = 64` — so **`(K1)` at `n ≤ 32` is proved by two section-free rungs** (`ē_j(V) ≠ 0` or `E' ∉ W`), and
`(K1^+)`: `4 ∤ e_j(T)` for every fold-injective `T` holds everywhere tested (extremal `v = 2h−2` at `(10,5)`,
`n = 32`; `2h−4` at `n = 64`). Valuation alone gives `156/564`. Odd `p`: depth `≤ 1` at `9, 25, 27, 49, 81`.
**`(R1)`: `E' ∉ W`** is THE_COMPLETE_CHAIN §5's "layer-`2` leading coefficient", now identified, computable and
section-free — and not proved. Harness `ns1003u`. The prize is not proved.

**NS1003 §52 (2026-09-07) — the smooth-domain properties applied to the minimal core problem.** Minimal form:
for a fold `V ⊂ [0,h)` and a section `s ∈ \{0,1\}^V`, `e_j(T_s) = Σ_{|S|=j}(−1)^{⟨s,1_S⟩}ζ^{ΣS}` is the Walsh
coefficient of the layer wave `ζ^{ΣS}` on the cube, and `(K1)` = full Walsh support of every layer wave. The
ultrametric is Pascal + §29's ladder; the **strong antichain** makes the problem a count statement and kills *runs*
of holes (an even polynomial has antipodal roots) but not one hole; the **fold forgets the section** (`2T_s = 2V`);
the split is the cube's two-block recursion; **"signs cost `h` digits" is exact: `e_j(T_s) = e_j(V) − 2e_j^{\mathrm{odd}}(V,s)`**,
so the shadow is the sign-free part and the core problem is the integral equation `e_j(V) ≠ 2e_j^{\mathrm{odd}}`;
duality is complementation; the carry dichotomy is the problem at run length `1`. **Filter** (§51(d)): `⟨−1⟩×⟨3⟩`,
`ℚ(\sqrt2)`, Pell, the orthogonal power basis and parity of energy have no `p`-analogue (cyclic group, non-orthogonal
trace form at odd `p`) and cannot be essential — O026 §79(c)'s Pell proof of safety(`3`) and §45's `k = 9` are
`2`-specific; ultrametric, antichain, fold, split, digit cost, Lucas, duality, carry, periodicity, uncertainty
survive. Section-free rungs certify every pair at `n = 16`; survivors at `n = 27` and beyond are dense folds at
middle layers. Harness `ns1003t`. The prize is not proved.

**NS1003 §51 (2026-09-07) — the parametric generalisations of the core problem.** Which extensions of `(K1)`
are true decides what a structural proof may use. **Real weights: false** — with positive real `a_t`, `e_1(a_tζ^t) = 0`
iff the rays positively span the plane (`\{0,2,5\} ⊂ ℤ/8`, `a = (1,1,\sqrt2)`, exact) and zeros exist at every `j ≥ 2`
(`71/217` classes at `N = 16`): `(K1)` is a statement about `ℤ`-coefficients in the basis `\{ζ^u\}`, and **no
convexity, Jensen, interlacing or potential-theory argument can prove it**. **Integer weights/multiplicities: true**
everywhere tested; the parametric object is the monoid `⟨1 + aζ^tX⟩`. **Prime powers: true** — one-per-coset
`T ⊂ ℤ/p^m ⟹ e_j(T) ≠ 0` exhaustively at `n = 9, 27, 25, 49`; the essential structure is the chain of subgroups of
a cyclic `p`-group, not the antipode. **The shadow** is the group-algebra statement `Σ(p,M)`; `Σ(p,p)` is proved for
every `p` (so `(K1_p)` at `m = 2`); above it `Σ` fails at every `p`, seeded by the complement of a partial coset of the
order-`p` subgroup (all `4` at `(2,8)`, all `90` at `(3,27)`, `|W| ≤ 3`) — the nilpotent norm element of the full
group — and proliferating at `p = 2` (`564` at `(2,16)`, only `24` of the seed shape). **Carry formulation:** `e_j(T_s) = 0` iff carry `+ ⟨s,1_{S̄}⟩`
is equidistributed mod `p` on every residue fibre. `[S]` Delvaux–Van Barel 2008, Loukaki 2024, Malavolta–Rosen 2026
(NTT hyperinvertibility at prime order for all but finitely many `𝔽_p` — the `(E2)` shape). Harness `ns1003s`.
The prize is not proved.

**NS1003 §50 (2026-09-07) — the comb, the uncertainty principle, and the interference reading of `(CT)`.** The comb
picture is the campaign's own (S051 §3½, R219–R222; combs saturate Donoho–Stark, Uncertainty.lean #91) and its one
formula is §32(a); it adds nothing and the corpus fence stands. The physics phenomenon with a *theorem* is the
**uncertainty principle**: `(K1)` is Chebotarev at prime-power order, and Chebotarev **is** Tao's sharp additive form
`|\mathrm{supp}f|+|\mathrm{supp}\hat f| ≥ p+1` on `ℤ/p` [Tao 2005, `[S]`]. At `2`-power order the additive form is
**false** (a comb has `d + n/d`), only Donoho–Stark survives, but **on the fold-injective locus the additive form holds
for every set** (exhaustive `n = 8,16`): fold-injectivity is the hypothesis that replaces primality. **Why it does not
transfer:** Frenkel's `p`-adic proof is §29's ramified ladder verbatim — it closes at prime order because the residue
field is `𝔽_p`, and fails at `2`-power order because the residue field is `𝔽_2` and the leading coefficient is a parity
(§29(e)). *The obstruction is the residue field, not the group.* Measured: `(CT)`'s interference cosine
`⟨e_r,ξ^ae_{r−1}⟩/(‖e_r‖‖e_{r−1}‖)` has minima `−0.69…−0.76, −0.91…−0.93, −0.98, −0.99` for `r = 2..5` at `N = 32` — bounded for
`r = 2` (§48), **nearly saturated for `r ≥ 4`**, and `= −1` iff an exact two-term relation between consecutive records;
and §46's constant-modulus obstruction is exactly "the difference function is antipodally balanced", a finite
Singer-like list (`[0],[0,4],[0,2,6],[0,1,2,4,5,7,11]` at `N = 16`, the same four shapes doubled at `N = 32`). Harness `ns1003r`. The prize is not proved.

**NS1003 §49 (2026-09-07) — the geometric dictionary.** "Is the centre of gravity balanced?" has three objects and
three answers: the **log-landscape** `\log|P(e^{iφ})|` is balanced *exactly, for every `T`* (Jensen; Mahler measure `1`)
and is the wrong quantity; the **point cloud** `e_1/k` is *never* balanced (Lam–Leung); the **signed wave**
`\int Φ ∝ e_{k/2}` is balanced iff the core problem fails. The landscape is **hilly** (coset humps equal, half-system
humps unequal by `≈ 4`); the spectrum is a **bell** (`\mathrm{mean}|e_j|^2 ≈ \binom kj`), so a lacuna is a hole in its
middle. Moments `p_r = \widehat{μ_T}(r)`: odd `r` Galois, even `r` folds — **the fold is the second moment**; `‖p_r‖^2` is
the antipodal imbalance of `rT`. **Total wave energy** `W = Σ_j‖e_j‖^2 = 2^k + Σ_{l≥2}2^{k−2l}(D_l−D'_l)` (the `l = 1`
term vanishes by fold-injectivity); the coset has `W = 2`; `[M]` half-systems have `W_{\min}(k) = 4,8,14,20,32,64,128`
for `k = 2..8` — **`W ≥ 2^{k−1}`**, tight at `k = 6,7,8`. **Lattice:** `ℤ[ζ_{2^m}]` is **cubic** under the trace form, so
over `\barℚ` there is no culprit lattice; over `𝔽_p` it is `(C𝔭)`'s covolume-`p` relation lattice. **Ground state:**
every Fekete minimiser contains an antipodal pair — forbidden to half-systems — but excess energy does not correlate
with the middle coefficient. Harness `ns1003q`. The prize is not proved.

**NS1003 §48 (2026-09-07) — the core problem geometrically, and the third value identity.**
A fold-injective `T` is a **half-system** of `μ_n`: the `n/2` antipodal pairs are diameters and `T` takes at most one
endpoint of each. On `|z| = 1`, `P(z) = ∏(z−ζ^t)` becomes `c\,e^{ikφ/2}Φ(φ)` with `Φ(φ) = ∏_t\sin\frac{φ−θ_t}2`
**real** — a trigonometric polynomial of degree `k/2` whose `k` zeros are all real and simple, i.e. **extremal for the
zero count** — and `e_{k−j}(T) = (−1)^{k−j}c\,\widehatΦ(j−k/2)`. So
> **the core problem is: an extremal sine product whose zeros are `2`-power roots of unity, no two antipodal, has FULL
> FOURIER SUPPORT**,
and fold-injectivity is *exactly* the hypothesis that excludes the sparse extremal `\sin(dφ)` — extremal with only two
nonzero coefficients, zero set a full coset, saturated with antipodal pairs. The middle coefficient is an **alternating
sum of hump areas**, `|e_{k/2}| = 2^k|Σ_i(−1)^iA_i|`, and for the coset `\{0,4,8,12\} ⊂ ℤ/16` every hump is equal to
within `10^{−17}`, the alternating sum is `0`, and `e_2 = 0`: **the enemy is equal humps.** Since by §47 the `L^2` norm
`‖x‖^2 = \mathrm{mean}_c|σ_c(x)|^2 = Σ_ix_i^2` **is** the Euclidean norm of the coefficient vector, Newton's
`2e_2 = e_1^2 − p_2` with `‖e_1(V)‖^2 = |V|`, `‖e_1^2‖ ≥ ‖e_1‖^2` (equality **iff** constant modulus — §46(b)'s
`⟨3⟩`-invariance) and `‖p_2‖ ≤ \sqrt{|V|}` gives
> **`\mathrm{mean}_c|σ_c(e_2(V))|^2 ≥ \tfrac14(|V| − \sqrt{|V|})^2`** — §32(c)'s safety(`2`) made quantitative, and
> **the third *value* identity §47(f) asked for**: linear `\mathrm{mean}|e_1|^2` against at least quadratic
> `\mathrm{mean}|e_2|^2`. `0` violations over `12 615` sets, worst ratio `1.93`, generic value `\binom{|V|}2`.
And the `L^2` recursion is **Pascal on average** (`Σ_aξ^a = 0` kills the cross term), so the generic energy is
`\binom{|V|}r` and **the whole difficulty is the cross term `⟨e_r(V),ξ^ae_{r−1}(V)⟩`** — stated as `(CT)`, whose
worst-case lower bound would give safety(`r`) by induction on `|V|`. **Measured yield: adding the value tests to §47's
engine changes nothing at `j = 4`, depths 1–2 — 25 of 26 masses either way.** Harness `ns1003p`. The prize is not
proved.

**NS1003 §47 (2026-09-07) — the parity lemma in general form, and its yield, measured.**
§45's lemma is not about records. For **every** `x = Σ_{i<h}x_iz^i ∈ ℤ[ζ_N]`, `x\bar x` reaches `z^0` only on the
diagonal, so `\mathrm{mean}_c|σ_c(x)|^2 = Σ_ix_i^2`, and mod `2` that is `Σ_ix_i = x \bmod 𝔭`:
> **`\mathrm{mean}_c|σ_c(x)|^2 ≡ x \bmod (1−ζ)` — the Galois energy is odd exactly when `x` is a unit at the
> ramified prime.**
So **this is where §42(g)/§43(f)'s "the two faces must meet" actually happens**: §32's archimedean average and §29's
ramified valuation are one object mod `2` — *and that is a warning*, because §29(e) already proved the mod-`2` shadow
strictly weaker than the truth. The energy also **splits at every depth** (`R_j − R'_j = Σ_{i<D}\mathrm{mean}|C_i|^2`;
§37 is `d = 1`), so every energy the chain names carries a parity. **Audited, all of them are automatically
consistent** — `\mathrm{mean}|e_1|^2 = |V|`, `\mathrm{mean}|p_r|^2 = |T|` for odd `r`, the butterfly splitting, §40's
fourth moment `E−E' ≡ |T|`, §42(d)'s symbols, and a gap's vanishing energies (which just recover §28(b)/§30). The
lemma bites in exactly one place: **where two *different* energies are pinned equal**, i.e. §45's mechanism — now an
engine (union-find on `\log|σ_c(e_r(V_c))|` with duality and the two-element fibres, plus the parity and unit tests),
cross-checked against exact null-space linear algebra over `ℚ` on `1 206` profiles with **0 disagreements**. Unaided it
rediscovers `(3,6)`, `(6,3)`, `(3,4)`, `(4,5)`, `(5,4)`, `(4,9)`, `(4,13)` — the `q ≡ 1 \bmod 4` rule *found* rather
than assumed — and leaves the true survivors alone. **Yield, measured: at `j = 4`, over all splits, all depth-`2`
profiles and depth `3` for `k ≤ 19`, exactly one mass dies — `k = 9`. 25 of 26 remain.** (`j = 3` kills `8`; `j = 5`
kills `8, 9`; `j = 6, 7` kill nothing.) **So the parity lever is now fully exploited and exhausted**: any further
interaction of the two faces must use the energy's *value*, not its residue, and the chain has only two value
identities (`\mathrm{mean}|e_1|^2 = |V|` and §40's fourth moment). **A third — most naturally one pinning
`\mathrm{mean}|e_2(V)|^2` — is the next thing to look for**, and §46(b) says it cannot come from a new Galois
mechanism. Harness `ns1003o`. The prize is not proved.

**NS1003 §46 (2026-09-07) — the soundness currency, and what the `2`-power Galois group allows.**
Can the prize rest on SWIFFT-style safety? **No.** `(E0)` is an equality,
`ε_{\mathrm{mca}}(𝒞,1−ρ−a/n) = \max_ℓ|\mathrm{Cert}_a(ℓ)|/|𝔽|` — a **count**, with no adversary and no running time
in it; the IOP soundness it feeds is proved against an *unbounded* prover (computational assumptions enter only later,
at Fiat–Shamir); the SIS regime is inverted; and **hardness of search never implies non-existence** (the temptation at
`(C𝔭)` is a non-sequitur). **But the requirement is a threshold, not zero:** `\max_ℓ|\mathrm{Cert}_a(ℓ)|` must clear
`ε^*|𝔽| = 2^{126.857}`, and safety(`j`) is an ingredient of `(S)` — "only the classified configurations pierce", so
that the count *is* the census — never the bound itself. A conditional proof does not win the prize; "no collisions at
all" is strictly more than is needed. **Algebra:** `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩` (verified to `m = 16`) — exactly the
campaign's two operations, `σ_{−1}` = duality and `σ_3` = Newton — and since `|σ_c(x)| = |σ_{−c}(x)|` the **modulus
profile is a function on the cyclic `⟨3⟩ ≅ ℤ/2^{m−2}`**. So §45's horizontal/vertical split is a *decomposition of the
group*: there is no third mechanism, field descent's hypothesis is `⟨3⟩`-invariance of the profile, and **the missing
datum at `j = 4` is `p_4`, which is not a `⟨3⟩`-translate of `p_1` because `4` is not a unit**. Corollary: `ℚ(\sqrt2)`
is the **unique real quadratic subfield** of every `ℚ(ζ_{2^m})`, so O026 §79's Pell equation `m^2 − 2v^2 = 1` is forced
by the field, uniformly in the conductor. **Fermat audit:** the little theorem is load-bearing and already in
(`μ_n ⊆ 𝔽_p^×` iff `n \mid p−1` — the smooth domain, and SWIFFT's condition; `v_2(r−1) = 32` at the menu); the
two-square theorem is the `m = 2` case of the field-descent norm condition, i.e. **a second arithmetic test on the
energy value `R_j − R'_j`**, of exactly the kind §45's parity lemma is; Kummer/Lucas carries are already load-bearing;
Fermat primes/Gauss–Wantzel is framing; FLT/regular primes is out of scope at `p = 2`. Harness `ns1003n`. The prize is
not proved.

**NS1003 §45 (2026-09-07) — the field descent applied: its hypothesis is absent, but the parity of the Galois
energy kills the mass `k = 9`.** Schmidt's theorem consumes `α\barα = n ∈ ℤ`, and that hypothesis *is*, intrinsically,
"`|σ_c(α)|` is constant over the embeddings". Recording the simplification it forces — `σ_{−c}` is the
complex-conjugate embedding of `σ_c`, so **`|σ_c(\bar x)| = |σ_c(x)| = |σ_{−c}(x)|` always** — duality reads
`f_V(r) = f_V(|V|−r)` and §43's two-term relation reads `f_S(3)f_U(1) = f_S(1)f_U(3)`, **both at a fixed embedding**.
Every modulus relation the depth-`1` system yields is **horizontal in `c`**; field descent needs a **vertical** one, and
the campaign's only vertical mechanism is Newton's `p_r = σ_r(p_1)` — §41(d)'s missing equation. **So field descent does
not apply at `\min(p,q) ≥ 4`; §44(c)(ii) is retracted `[X]`.** What works instead is new and cheap: **the parity of the
Galois energy**, `\mathrm{mean}_c|σ_c(e_j(V))|^2 = R_j − R'_j ≡ \binom{|V|}{j} \pmod 2`, of which NS1002 §28(b) is the
`e_j = 0` case — strictly stronger, since it constrains the energy's *value*; verified on all `417 027` pairs at
`N = 8,16`. Three kills follow, all one template — a duality coincidence collapses the two-term relation onto **one**
part, the mean identity evaluates its energy, the parity lemma refuses the value: **`p = 4` forces
`\mathrm{mean}|e_3(U)|^2 = q`, impossible for `q ≡ 1 \bmod 4`**; `(3,6)` becomes §41(c) in one line; `(3,4)` makes
`e_2(S)e_2(U)` a unit against `v(e_2(U)) ≥ 1`. **At `k = 9` all four admissible splits `(3,6),(4,5),(5,4),(6,3)` die, so
the mass `k = 9` is dead and §40's 26 masses become 25.** By-product: the mod-`2` shadow **per butterfly component**,
`Σ_{r∈R_i}∏_c\binom{n_c}{r_c} ≡ 0 \pmod 2` at every depth — strictly stronger than §28(b), leaving only `(4,4)` at
`k = 8`. Harness `ns1003m`. The prize is not proved.

**NS1003 §44 (2026-09-07) — the hash literature: what exists, and what actually transfers.**
A hash on **literally our ring** exists and is well studied — **SWIFFT**, the radix-2 FFT over
`ℤ_p[x]/(x^n+1)` with `p ≡ 1 \bmod 2n`, the *same* smooth-domain condition FRI imposes as `n \mid p−1`
— but its safety theorem is a worst-case-to-average-case **hardness** reduction (collisions as hard as
`SVP`/`SIVP`/`GDD` on ideal lattices) and the map compresses, so collisions exist by counting. Direction
wrong; `K.lattice.the_sis_regime_is_inverted` and `HINTS_FOR_THE_PROVER.md`'s "Ring-SIS hardness — wrong
tool" now confirmed against the primary abstracts. Same for VSH (also a reduction; its "smooth" means
smooth *integers*). The one crypto line whose theorems are **unconditional non-vanishing** is
Lyubashevsky–Seiler EUROCRYPT 2018 (+ Attema–Cramer–Xing): every nonzero small-coefficient polynomial in
`ℤ_p[x]/(Φ_m)` is invertible. Two things transfer — its **part criterion** ("if any part is invertible in
the smaller fully-splitting ring the element is invertible in the larger") is *verbatim* §42(b)'s
`e_j(T) = 0 ⟺` every `C_i = 0`, derived independently here; and its **method** is a `λ_1` lower bound on
an explicit lattice, the register `(C𝔭)` already sits in. Its size hypothesis does not transfer. **The
literature that proves our conclusion is not cryptography** but the difference-set / **field-descent**
school (Turyn 1965; Schmidt JAMS 1999, LNM 1797; Leung–Schmidt 2012), already stubbed with its gap named:
*field descent needs a norm hypothesis `A\bar A = n`; we have a support hypothesis.* **§43 manufactures
it**: a two-element fibre gives `A = −ξ^δB`, hence `A\bar A = B\bar B` at every embedding. That reading
explains the campaign's own stopping point — when `B` is a unit (a `p`-point half has `e_p = ∏ζ^t`, a root
of unity) Kronecker plus the mean identity close it, which is exactly O026 §79 (`j = 3`) and §41(c)
(`(3,6)`); when `\min(p,q) ≥ 4` no factor is a unit, and **that is precisely field descent's own regime**.
Reach of the bridge (§43(e)): `100% / 96.8% / 54.8%` at `n = 16/32/64` — the right tool where it fires, not
a route to the general theorem. Digest only, primaries not read: `refs/lit/hash_safety_on_the_smooth_domain.txt`
and the updated Turyn/Schmidt stub. Nothing new is proved. The prize is not proved.

**NS1003 §43 (2026-09-07) — the sparsity criterion, and why sparsity cannot close the keystone.**
Given full safety at conductor `n/2^d`, every part of the depth-`d` butterfly is fold-injective there, so in §42(b)'s
`C_i = Σ_{r∈R_i}ξ^{⌊⟨r⟩/D⌋}∏_ce_{r_c}(V_c)` **every product indexed by the fibre `R_i` is a nonzero element of the
domain `ℤ[ξ]`**. Hence **(SP)**: `e_j(T) = 0 ⟹ |R_i| ≠ 1` at every depth — *a singleton fibre is an outright
contradiction, a two-element fibre is verbatim O026 §79's two-term relation*, i.e. §42(g)'s modulus rigidity handed
over. Depth `1` has the closed form `|R| = ν + 1`, `ν = \min(j,|S|,|U|,|T|−j)`, so **`ν ≥ 3`** — which proves
**safety(`1`), safety(`2`) and their duals with no analysis and no citation**, gives `\min(|S|,|U|) ≥ 3` for **every**
`j` (§40(d) had it only at `j = 4`, via additive energy), and settles §41(a) as arithmetic on compositions (`ν = 3`
splits `R` as `2+2`, both equations two-term; `ν = 4` splits `5 = 3+2`, exactly one). Maximal depth gives
`|R_i| = 2N_j(i)` — every fibre even, the mod-`2` shadow of §36, recovering §28(b) — so the ladder inherits §29(e)'s
ceiling. The fibre-size multiset is an **exact affine invariant**, closing the dilation-orbit direction. `[X]` And the
criterion does **not** close the keystone: `T = \{0,…,5\} ⊂ ℤ/16`, `j = 3` has no singleton fibre at any depth or
affine position yet `e_3 ≠ 0`, and the reach of (SP) + the two-term lever decays `100% → 96.8% → 54.8%` at
`n = 16, 32, 64`. **§42(g)'s "(KS) is really a sparsity statement" is retracted.** What survives is the target §43(f)
names: §42(e)'s inversion `x = −H^{−1}(R + Δe_0)` read as an *identity* in `e_1(T)` and its `D−1` character twists —
objects the archimedean (§32(a)) and ramified (§29) faces both control. Harness `ns1003l`. The prize is not proved.

**NS1003 §42 (2026-09-07) — the double butterfly: a record is a twisted-Hankel system whose symbol is the record.**
Split `T` by residue mod `D = 2^d` at once: `E_T(X) = ∏_{c<D}E_{V_c}(ζ^cX)`, `V_c = \{(t−c)/D : t ≡ c\ (D)\}`, mass
conserved **exactly** and every part fold-injective. Then `e_j(T) = Σ_{i<D}ζ^iC_i` over `ℤ[ξ]` and `e_j(T) = 0 ⟺` all
`C_i = 0`. **Index lemma:** the pure term `e_j(V_c)` lands in `C_{jc\bmod D}`, so `D \mid j` puts every index-`j` record
in `C_0` alone — *the exact blocker §41(d) named, removed at depth `\log_2 j`.* At `j = D` the equations are a
`ξ^{−1}`-twisted **Hankel** system `C = Hx + R + Δe_0` (`x_c = ξ^ce_{j−1}(V_c)`, `A_m = ξ^{−⌊m/D⌋}e_1(V_{m\bmod D})`),
and its **symbol is the record itself**: `Hv^{(η)} = S(η)u^{(η)}` with `S(ζθ) = Σ_tθ^{t\bmod D}ζ^t` and `S(ζ) = e_1(T)`.
All `D` symbols are nonzero for fold-injective `T` (`n ≥ D^2`), so `H` is **invertible** and `x = −H^{−1}(R+Δe_0)`:
**the vanishing is transported, never destroyed.** That is a negative verdict on a whole class of arguments — safety(`j`)
cannot come from an inconsistency at one level, only from a **descent with a monovariant**, and the mass is the only
quantity the butterfly conserves. New unconditional kill: a primitive fold-injective zero of `e_4` of mass `≥ 4` **meets
at least three of the four classes mod `4`** (two classes give three single products, killed by safety(1),(2),(3)). The
**keystone `(KS)`**: Newton makes the system `σ_3`-semilinear with coefficients conjugate to their own unknowns, and both
closed instances degenerate to a pinning of `N_V = e_1(V)\overline{e_1(V)}`, collapsed by `\mathrm{mean}_cσ_c(N_V) = |V|`;
`(KS)` says that always happens. `[X]` the constant-modulus form of the lever is false (`\{0,1\} ⊂ ℤ/4`). Harness
`ns1003k`. The 26 masses are still not killed. The prize is not proved.

**NS1003 §41 (2026-09-07) — the §79 template at `j = 4`: `(3,6)` killed, and the exact stopping point.**
§78(e)'s manoeuvre needs **two** two-term pair equations. At `j = 4`, `(Q_4)` always is; `(P_4) = e_4(A) +
y e_2(A)e_2(B) + y²e_4(B)` is two-term **iff** a half has exactly 3 points (since `e_2 ≠ 0` and `e_4(X) = 0 ⟺ |X| ≤ 3`,
with `min(p,q) ≥ 3` from §40(d)). For the split `(3,q)` the two equations give `|e_4(B)_c| = |a_{−c}||e_2(B)_c|` and
`|e_1(B)_c| = |a_c||e_3(B)_c|`, hence `|N(e_3e_4)| = |N(e_1e_2)|`. **At `q = 6` duality closes it**: `e_4(B) =
y^{s_B}\overline{e_2(B)}` makes the first identity self-cancelling, forcing `|a_c||a_{−c}| = 1`, so `N = a\bar a` has all
conjugates `1`, so `e_1(A)` is a root of unity — against `mean|a|² = |A| = 3`. **So `(3,6)` and `(6,3)` are impossible**,
removing two of the four splits at mass `k = 9`. For `min(p,q) ≥ 4` the template is **one equation short**: at `j = 3`
the pair equations put both `e_3`'s through the shared `Ẽ`, giving eigenvector equations `σ_3(a) = a u_A`; at `j = 4`
`(Q_4)` only ties the two `e_3`'s to each other and `(P_4)` constrains the `e_4`'s, which never appear in `σ_3(e_1)`.
The missing datum is `p_4` — not a Galois conjugate of `p_1` but the second-level Fourier datum `p_2(2X)` — so the
constructive route is the **double butterfly**. The 26 masses are not killed. The prize is not proved.

**NS1003 §40 (2026-09-07) — safety(4): mass at most 57.**
The `j = 3` engine runs at `j = 4` once the `L²` Parseval input is replaced by the **fourth moment**, which is exactly
the antipodally signed additive energy: `Σ_{c odd}|σ_c(p_1)|⁴ = H(E − E') = (H/2)Σ_v(r(v)−r(v+n/2))² ≥ Hk²`. With
`24e_4 = p_1⁴ − 6p_1²p_2 + 3p_2² + 8p_1p_3 − 6p_4` and the Parseval inputs (`Σ|p_2|² ≤ Hk`, `Σ|p_4|² ≤ 2Hk`,
`ΣF(c)F(3c) ≤ Hk`), summing gives `W ≤ 6√(Wk) + 11k + 6√(2k)`, hence **`e_4(T) = 0 ⟹ |T| ≤ 57`**. `binom(k,4)` even
leaves **26 masses**. The butterfly forces `min(|S|,|U|) ≥ 3` and gives `Q = e_3(S)e_1(U) + ξ e_1(S)e_3(U)` — a
**two-term** relation, so `(e_3/e_1)(S) = −ξ(e_3/e_1)(U)` and `|σ_c e_3(S)||σ_c e_1(U)| = |σ_c e_1(S)||σ_c e_3(U)|` at
every embedding: exactly the shape O026 §79(a) kills by Newton + fixed field + Pell. §39's constant is corrected to
`binom(j,2)^{j/2}`, non-vacuous at the prize to `j ≤ 7`. Harness `ns1003j`. safety(4) is reduced, not closed. The prize
is not proved.

**NS1003 §39 (2026-09-07) — the `j = 3` step is closed, and the mass bound generalises.**
O026 §60(b)'s pair equations `e_3(A) = −y a e_2(B)`, `e_2(A) b = −y e_3(B)` **are** the butterfly's `P = Q = 0` at
`j = 3` (with `A = S`, `B = U`, `y = ξ`), so O026 §79(c)'s safety(3) closes that step of the induction
unconditionally: **(K1′) is open only from `j = 4`.** And the engine is not special to 3 — Newton–Waring plus the
mean identity, Parseval and Hölder give **`e_j(T) = 0 ⟹ |T| ≤ j(2j!)^{j/2}`** for every `j`, so safety(`j`) is a finite
verification at each fixed `j`. The threshold `C_j < k` holds while `j ≲ √(2 log k/log log k)`, which at the prize is
exactly `j ≤ 3` — that is why the literature stops there. The concrete lever forward: replace the `L²` Parseval input by
the fourth moment, `Σ_c|σ_c(p_1)|⁴ = H·E(T)`, the additive energy. The prize is not proved.

**NS1003 §37 (2026-09-07) — the butterfly split: the recursion the smooth domain provides.**
Split `T` by **parity**, not by folding: `S := T_e/2`, `U := (T_o−1)/2 ⊂ Z/(n/2)`. Then
**`E_T(X) = E_S(X)E_U(ζX)`** (Cooley–Tukey, at the level of records) and — exactly — **`T` is fold-injective at `n` iff
`S` and `U` are fold-injective at `n/2`**. The campaign's descent `T ↦ 2T` does NOT preserve fold-injectivity, which is
why O026 §99's induction never closed; the parity split does. One conductor down: `e_j(T) = P + ζQ` with `P,Q ∈ Z[ξ]`
and `e_j(T) = 0 ⟺ P = Q = 0` (relative norm the anisotropic `P² − ξQ²`), and the **Galois energy splits additively**,
`R_j − R'_j = M(P) + M(Q)`, every cross term carrying `c_n(odd) = 0`. **So §99 is one convolution lemma — `(K1′)`, the
butterfly non-cancellation — from an induction on the conductor.** Base cases `m ≤ 2` and `S` or `U` empty are
immediate. Harness `ns1003i`. The prize is not proved.

**NS1003 §35 + `THE_COMPLETE_CHAIN.md` (2026-09-07) — the chain written as one theorem with two hypotheses.**
A gap has four equivalent count-free forms: Wronskian (`A'B−AB' = X^{g+L}[⋯]`, Riemann–Hurwitz closing exactly),
Prony (`p_r = Σ_{i≤g}α_i^r`: the Fourier data is `g`-sparse), Hankel (`rank ≤ g`), and the **two-block squeeze** —
`E_T` self-inversive drags the mirror gap along, and once they meet `E_T = G + ωX^{k−g}G^*`, so **`T` is one full fibre
of `ρ = X^{k−g}G^*/G`: the safety keystone and block rigidity are the same equation.** Extremal case `L = k−g−1`,
`2g < k`: `T` is a full `μ_k`-coset, in two lines. And the elementary Prony rigidity closes at `L ≥ k−2g` while the
mirror forces `L ≤ k−2g−1` — **the subgroups saturate it by exactly one.** `THE_COMPLETE_CHAIN.md` now states the whole
prize as one parametric theorem with exactly two open hypotheses, `(K1)` = O026 §99 (prime-power Chebotarev) and
`(K2)` = dissociativity of `μ_{n/M}` in `F_p`, and gives `δ*` in closed form for all four rates. Harness `ns1003g`.
The prize is not proved.

**NS1003 §34 (2026-09-07) — a gap puts the power sums on a rank-`g` recurrence.**
If `e_{g+1} = ⋯ = e_{g+L} = 0` then Newton looks back only `g` steps, so `p_j(T) = Σ_{i≤g}α_i^j` for every `j ≤ L' = g+L`
(the `α_i` from the truncation `Σ_{j≤g}e_jX^j = ∏(1+α_iX)`). But `p_j = e_1(jT)` has `|p_j| ≤ k` at every place while
§32(a) pins its Galois mean at exactly `k`. So **`g ≤ 1` is impossible for pair-free `T` with `k ≥ 2`** —
unconditional, containing `e_2 ≠ 0` and extending it to runs — and by Turán's power-sum method
`k^{1−2/L'} ≤ g²(2eL'/g)^{2g/L'}`, i.e. `k ≲ g²`: a long gap sits only at positions `≳ √|T|`. At the prize a silent run
cannot begin before index `544` nor end after `515 551`, so the gap is confined to the middle — exactly where §29 and
§32 both lose their grip. In multiset form the same argument bounds the **antipodal imbalance**
`E(T) = (1/2)Σ_v(m_v−m_{v+n/2})² ≲ g²`: a long silent run makes all but `≈g²` of `T` pair up antipodally — the first
step of periodic-plus-defect. At the prize the window where this says anything is `544 ≤ g ≲ √|T| = 718`, and **that
narrow window is the whole of what is left of the structural half at this rung.** Harness `ns1003f`. The prize is not
proved.

**NS1003 §33 (2026-09-07) — the 2-adic potential, and (FB3) reduced to `s' = 1`.**
Collinear locators give `P_3(ζ^t) = θP_2(ζ^t)` for `t ∈ B_1`, so at the ramified prime the differences of
`D(B,t) = Σ_{s∈B}2^{v_2(s−t)}` are constant on each block: **the blocks are equipotential sets of an ultrametric
potential** (selective: `12216/120120` triples at `(16,2)`, all `1328` collinear ones kept). And the **first branch
folds**: `s' ≥ 2` makes all block sums equal, hence `0` under (TIL), hence every block antipodally closed (Lam–Leung),
hence `F`, `E` even and the family folds with `M`, `s'`, `deg Ẽ` all halving. So `s'` is a power of two, `deg Ẽ = 2`
forces `M = 4`, and **(FB3) under (TIL) is exactly `s' ≠ 1` for `M ≥ 4`** — the mirror of NS1001 §20(d)'s affine
reduction, so both branches are the one statement `ord_0 ρ̃ ≠ 1`. Harness `ns1003e`. The prize is not proved.

**NS1003 §32 (2026-09-07) — the archimedean face; safety(2) unconditionally; §99 as one inequality.**
Ramanujan sums give `Σ_{u∈(Z/n)^*}|σ_u(e_j(T))|² = (n/4)Σ_v(N_j(v)−N_j(v+n/2))² = (n/2)(R_j−R'_j)`, so the Galois
mean of `|e_j|²` is the integer `R_j − R'_j` (equal-sum minus antipodal-sum pairs of `j`-subsets) and **O026 §99 is
exactly `R_j > R'_j`**. Vanishing is dilation-stable. **safety(2) in five lines at every conductor**:
`e_2 = 0 ⟺ e_1(T)² = e_1(2T)`, and for pair-free `T` the right side has modulus `< k` at every place while the left has
Galois mean exactly `k`. That settles precisely the `(k,j) = (4,2)` ties §29's ramified ladder leaves — the two faces
are complementary and together decide every pair-free coefficient at `n = 16`. Also the quadratic fold identity
`Σ_i(−1)^i e_i e_{2j−i} = (−1)^j e_j(2T)`: the fold's records are the autocorrelation of `T`'s, and a gap descends to
the fold at **constant** `|T|`. Harness `ns1003d`. **Next: §99 at the middle coefficients `j ≈ k/2` (the only residue
left by ramified + archimedean + reversal + `j ≤ 3`), then (TOE), then (FB3).** The prize is not proved.

**NS1003 §31 (2026-09-07) — both halves of the prize are one count, and the answer point for all four rates.**
For a union of `μ_M`-cosets, `E_T(X) = ∏_{y∈Y}(1−(−1)^My^MX^M)`, so O026 §115(b)'s certificate
`γ = −(−1)^Me_M(T)` equals `∓e_1(Ŷ)`, `Ŷ = Y^M ⊆ μ_{n/M}`: **the certificate is a subset sum of roots of unity and
every census is a distinct-subset-sums count**. Lam–Leung evaluates it — the sum depends only on the ternary state of
each antipodal pair — giving `3^{N/2}` (and `Σ_{u≥d,u≡d(2)}C(h,u)2^{h−u}` under the rate's size constraint), which is
where the `3` in every census of the campaign comes from. Consequences: the attack at rung `8192` is closed-form
algebra, so **(E1)'s `2^{55}`-node enumeration is unnecessary**; and the answer point is closed form —
`δ* = 0.4921865` at `ρ = 1/2` (reproducing the corpus) and, new, `0.7421865`, `0.8671865`, `0.9335928` at `ρ = 1/4,
1/8, 1/16`, all far above Johnson and within `≈2^-7` of capacity. Structurally the chain is `(S)` (which sets pierce)
`+ (C)` (how many distinct certificates), each over `Q̄` and over `F_p`; attack and safety are the same theorem at
different quantifiers, and **the named prime enters only through `(C𝔭)`**: `#(L ∩ [−2,2]^128) ≤ 2^67` for the relation
lattice `L = {v : Σ v_i y_i ≡ 0 mod p}`, `det L = p`. Harness `ns1003c`. The prize is not proved.

**NS1003 §§29–30 (2026-09-07) — the record calculus at the ramified prime, and the defect count closed.**
Expanding `E_T(X) = ∏_{s∈T}(1+ζ^sX)` at any polygon point `−ζ^{−t}` gives the exact identity
`e_j(T) = Σ_{i≤j}binom(k−i,j−i)ζ^{t(j−i)}·ẽ_i` with `ẽ_i = e_i({ζ^s−ζ^t})`. At the ramified prime `𝔭 = (1−ζ)`
(`v(1−ζ) = 1`, `v(2) = n/2`, residue field `𝔽_2`) one has `v(ζ^s−ζ^t) = 2^{v_2(s−t)}`, so **the Newton polygon of a
record is the 2-adic distance profile of `T`**, and every leading coefficient is a parity count: `v(ẽ_i) ≥ W_i` with
equality iff the minimal-weight `i`-subsets are odd in number, and `v(e_j) = min_i μ_i`,
`μ_i = (n/2)v_2(binom(k−i,j−i)) + v(ẽ_i)`, when the minimum is attained oddly — a unique minimiser certifies
`e_j ≠ 0`. NS1002 §28(b) is the `i = 0` rung; the ladder decides 296/296 pair-free records at `n = 8` and
41296/41552 at `n = 16`, and the mod-2 shadow `ℤ[ζ_n]/2 = 𝔽_2[ℤ/(n/2)]` is *strictly weaker* (4 counterexamples at
`n = 16`, 564 at `n = 32`), so **no argument factoring through reduction mod 2 can prove O026 §99**. **§30 closes the
third piece of (O2ℤ)**: a gap of length `L` is `L` consecutive non-submasks of `|T|`, hence `L ≤ maxrun(|T|)`;
`maxrun(Mc+q) = max(maxrun(q), M(maxrun(c)+1)−q−1)` and `q + maxrun(q) ≤ M−1` give **`q + L ≤ M − 1` — defect + gap
≤ period − 1** for `c = 2^t−1`, sharp with exactly NS1002 §27(c)'s extremal families (140, 112, 56, 16 at `n = 16`).
At the prize (`a = 8193`, `L = 8192`) the period is forced up to `2^{14}` and the defect down to `≤ 8191`. This is the
upper bound O026 §126(d)'s (S1-rec) was missing. Harnesses `ns1003a`, `ns1003b`. **Next: O026 §99 and (TOE) — the two
remaining pieces of (O2ℤ) — and (FB3).** The prize is not proved.

**NS1002 §§27–28 (2026-09-07) — the safety half's central conjecture, in exact form, plus a proved piece of its base.**
(O2ℤ) (O026 §117(d)) is a statement about *gaps* of `E_S(X) = ∏(1+ζ^sX)`. **§27**: the fold lemma
`[X^{2j}]F = [X^j](GH_e)`, `[X^{2j+1}]F = [X^j](GH_o)` turns one gap at conductor `n` into two at `n/2` with
`L ↦ ⌊L/2⌋`, `q ↦ ⌊(q+|Q|)/2⌋`; telescoping `2^jq_j ≤ q + (|S| − 2^j|S_j|)` **is** the periodic-plus-defect
bookkeeping, the depth `⌈log₂a⌉` reproves the staircase from the product structure, and `2^jL_j = L` is conserved.
The conjecture's sharp shape `|D| + q = M − 1 − L` is exhaustive over all subsets at `n = 8, 16`; the base is O026
§99 and the quantitative base is (TOE) (verified; its unrestricted form refuted). **§28 proves part of §99**:
`e_j(T) = 0 ⟺ N_j(v) = N_j(v+n/2)`, so every residue class of `j`-subset sums mod any `d | n/2` is hit an even number
of times; `d = 1` gives **`binom(|T|,j)` even**, so `e_j(T) ≠ 0` whenever `binom(k,j)` is odd — every multiset, no
fold-injectivity, uniform in the conductor, sharp at `T = μ_n`, first infinite family `k = 2^a−1`. Harnesses
`ns1002g`, `ns1002h`. The prize is not proved.

**NS1002 §24 (2026-09-06) — BLOCK RIGIDITY IN THE AFFINE BRANCH IS PROVED AT THE PRIZE.** The Galois dilation `σ_a`
carries the block pencil to the pencil of the dilated blocks, and because the fibre values `ω_j = e_M(B_j)` are roots of
unity it intertwines with the `a`-th power map: `ρ_a(x^a) = ρ(x)^a` on the blocks. Clearing denominators gives a
polynomial of degree `≤ 2a·deg G` vanishing at `rM` points, so for every odd `a ≤ r/2` it vanishes identically:
**`G(X)^a = σ_a(G)(X^a)`**, hence `a | deg G` and `G ∈ ℂ[X^a]`. With `lcm{3,5,7,11,13} = 15015 > M−1` and `r ≥ 26`,
`deg G = 0`: **every block is a coset of `μ_M`.** At the prize (`n = 2^20`, `M = 2^13`; the family uses `r = 63` of the `N = 128` fibres, and `r ≥ 26` suffices) this holds with room,
so NS1001 §20(d)'s open step (`s ≠ 1` at every level of the fold tower) and §20(e)'s Poonen–Rubinstein citation are both
superseded — no tower, no 2-adic input, no external citation. Remaining in block rigidity: the **first branch**
(conjecture (FB3), NS1002 §25 — exhaustively true at four conductors), then **propagation** (NS1001 §14(e)), then
`(E2)` effectivity and `(E4)`. Harnesses `ns1002a`–`ns1002f`. The prize is not proved.

**NS1002 (2026-09-06, `notes/PRIZE_PROOF_NS1002_20260906.md` §21).** The tiling pencil has a *master congruence*:
reducing `X^n − 1 = ∏_j(F̂ + (−1)^Mω_jG^*)` modulo `F̂ = X^sG` and using `∏_jω_j = −1` gives
`X^n − 1 ≡ −(G^*)^N (mod X^sG)`. Its `X`-adic part gives `p_k(G) = 0` for `k < s`, hence by Newton
**`s ≥ (M+1)/2` ⟹ the blocks are the cosets of `μ_M`** — the upper half of NS1001 §20's `s`-range closed
unconditionally. Its `G`-adic part is `r^n − 1 = −G^*(r)^N` at every root of `G`; with
`Res(G,G^*) = exp(−Σ_k|p_k|²/k)` this kills `d = M − s = 1`, in particular `M = 2`, `s = 1`, so the fold tower
no longer cites Poonen–Rubinstein. Exhaustive search (`experiments/ns1002b_tiling_search.py`) finds only the
coset tiling at `(n,M) = (8,2), (16,2), (16,4)`. Still open: `s = 1` with `d = M−1 ≥ 3`. **NS1002 §22** does the same for the *first* branch (equal block products): the `λ_j` are
collinear on a real line and, normalized, `F` and `E` are both `α`-self-inversive, so `σ = −F/E` maps the circle to
`ℝ∪∞`; `E = X^{s'}Ẽ` with `deg Ẽ = M−2s'` even and `Ẽ` self-inversive, `p_k(F) = 0` for `k < s'` makes `F` lacunary
(support `{0}∪[s',M−s']∪{M}`), and **`deg Ẽ = 0 ⟺ dihedral tilings** (blocks = two `μ_{M/2}`-cosets swapped by a
reflection), so first-branch rigidity is `deg Ẽ = 0`. The Cayley transform unifies the two branches into one
unimodular map `ρ = c∏(z−a_i)/(1−\bar a_iz)` of degree `M` with `n/M` full fibres tiling `μ_n`, block rigidity being a
Ritt-type "power or Chebyshev" statement. Exhaustive over all pencils at `(n,M) = (8,2),(16,2),(16,4),(32,2),(64,2)`
(`experiments/ns1002c_all_pencils_tiling.c`): only cosets (affine) and dihedral (first), with the predicted counts. Harness
`experiments/ns1002a_master_congruence.py` PASS. The prize is not proved.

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
   not 33; the safety proof must be exact and fibre-free** (the corpus's own accounting, `keystone_must_be_exact`).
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
