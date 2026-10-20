# The fold as the clock: a mechanical framing of the answer point, the primes as screens, and the shape of a closing proof

> **Read first (2026-10-20):** *[correction, later the same day: the "yes" below is a `[D]`, not a `[P]` — the §85.2 induction on patterns needs the rest `R` classified at each step, and at dimension 2 the rest is a single scaled pattern, i.e. a sporadic exact zero, the open item of §85.3; the criterion of §83 also quantifies only over unit-vector characters, and the reflection family (characters ±1) lies outside that class yet appears among the outcomes; so the exact half is open in both dimensions, and the positive-dimensional part is reduced to the sporadic one, not proved independently of it. The prize is not proved.]* §85 do I see the proof: the positive-dimensional rigidity (subtori of dimension ≥ 2) yes, by induction on patterns with the s^σ expansion Δ_σ = Σ e_i(P)e_j(P)M^R_ij, the mixed conditions included (84.1 corrected [X]); the sporadic exact zeros (dimension-one cosets) no — that is the 2-adic second turn (framework §366.2), the campaign's own open item; §84 the shift lemma (a μ_s-coset shifts the window by s: subtori must sit in all reachable windows), test vectors (no single with a pair; at most two singles), and the coset-assembly table at the model: exactly the pairing family and the two-singles family, uniformly in the window, derived from the criterion without enumerating configurations; prize-size table running; §83 THE SUBTORUS CRITERION [P]: an assembly of scaled patterns lies in {D = 0} iff for every exponent vector m the palindromic product F_m = Π_j Q_{j,m_j}(y) of the patterns' self-convolution polynomials has [y^a]F_m = [y^{a−δ}]F_m; for coset assemblies the coefficients are subset sums of 2-power sizes (the extended Pascal triangle) and the criterion is a binomial identity (C(2k−1,k) = C(2k−1,k−1) is the framework's first-turn unit); the assembly lemma is a difference-operator statement (singles act as (1+y) and y), §82 the base lemma: complement duality e_a(G) = (−1)^a h_a(G^c) [P] (the clump condition is the base equation at a = 2), three involution mechanisms (antipodal, coset, reflection) [P], and an exotic zoo at conductor 16 (six seven-point sets with balanced pairwise sums, no symmetry) [T]; the closing characteristic-zero lemma is the assembly lemma (a single-vanishing pattern enters a subtorus only with coset companions, dimension ≤ t/4 + O(1)); §81 THE EXACT HALF AS SUBTORI: the open piece is the exact zeros of the true minor D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1} (the pairing lemma covers the model minor); Laurent's theorem frames exact zeros as polygon points on special subtori; the leading-term lemma [P]: a subtorus in the hypersurface forces either the same minor identity on a tied pattern or a vanishing elementary function e_a(G) = 0 of a torsion pattern; the base case is the vanishing-sum principle (antipodal, coset, reflection patterns explain all known families); one base lemma plus counting closes the exact half for every pencil, §80 Pascal triangle and fold calculus: the pair step D(T ∪ {x,−x}) = D(T) − x²e3 + x⁴e1 [P] has the antipodal unions as its degenerate locus (exact half = degenerate locus of the pair descent, 4 bits of room), the arc closed form D(arc) = ω^{5a+4}[h]²[h−1][h−2][h+1]/([2][3][4]) [P] with norm a power of 2 (arcs never accidental at odd primes), the fold of the minor D(T²) is weight 10 and independent of D(T), §79 the levels above the horizon reduce to the same statement: two windows at once are a common root of two quadratics in the added point, x_c(T0) = (D1B2 − D2B1)/(B1A2 − B2A1) [P, verified], exact locus = antipodal-minus-one cores; the mass method handles the resultant condition and not the polygon condition on x_c, so every level is "an algebraic function of a core's moments lands in μ_N only by chance", averaged over primes above the horizon, §78 intuition: (H) is "sums of elements of a small multiplicative subgroup, pushed through an algebraic map, return to the subgroup only by chance" (the discrete log of the quadratic-formula root divisible by (p−1)/N); exact up to additive length 15 at r by the norm bound, random beyond, the minor at length 2^30; the descent lemma Z ≤ (2/h)#{Φ ∈ 𝔭} + degenerate buys 6.2 bits in the count and 15.7 in the energy (Φ rotation-invariant), §77 the polygon condition on a root is a Lucas doubling: Φ(T0) = D^N + B^N − W_N with W_{2k} = W_k² − 2(BD)^k from W_1 = −A, n squarings (verified), the fold clock acting on the root (Dickson/Chebyshev form); clock–odd split of the index 2^247 = 2^223 · 2^24, energy 8 bits short in the dense odd part, third moment would close; the dynamical reading (Bourgain–Gamburd type), §76 directly on (H): the one-point extension quadratic D(T0 ∪ x) = D(T0) + xA + x²B (A = e2² − e4, B = e1e2 − e3) [P, verified]: at most two accidental extensions per core, accident graph of degree ≤ h, degenerate cores = antipodal with h2 = 0; the field-free bound Z ≤ 2|X|/(N−h+1) (2^245.6 at the prize, the best unconditional configuration bound); (H) ⟺ the quadratic-formula roots in the moments of a core land in the polygon at the random rate: equidistribution of an algebraic function of the moments in F_p^×/μ_N, §75 two small line theorems: bad γ ⟺ a level set of size ≥ a of the divided-difference ratio u[P∪x]/v[P∪x] (one reference set gives ≤ n/(2a) parameters, so a rich line uses ≥ 2^121 reference sets); the affine-line lemma for a ≥ n/3 and the κ_i ∈ C obstruction below it, §74 following the elegant proofs: the exact rank-one locus of the window equals the antipodal unions (the pair statement has its exact half for free), the small-element criterion (a near-unit in (D1,D2) excludes all large primes, so the pair statement is a Bézout statement), and (L1)₀ as sparse recovery on the half-spectrum (bad γ ⟺ μ + γν is the half-DFT of a ρ-sparse signal; rich lines ⟹ periodic preimages, a Kneser-type theorem on Z/2^k with the Donoho–Stark extremals as the carriers), §73 the open part besides the conjecture: (L1)₀ formulated through witness relations ((γ_i − γ_j)v ≡ w_i − w_j mod C, the cyclic codewords Ω_ijk, the overlap lemma [P], overdetermination at t > n/a), a coding-theory attack plan; the pair statement above the horizon = coprimality of consecutive window minors at large primes (Hankel rank-one / Prony mod 𝔭), averaged over primes with ~100 bits of room, the most provable arithmetic piece left, §72 THE PARAMETRIC MAP: L = 2n/a, answer point L* ≈ b (δ* = 1/2 − 2/b − 1/n), two bits per antipodal pair and logarithmic margin at every answer point (2-power field sizes worst; 384 bits would have 66 bits to spare at the same radius), horizon trivial one fold down (L ≤ b/2), crystal needs 7.5–16× the bits, averaged theorem needs b > 2d, decidable only L ≤ 32, size-only proofs refuted below n/log2 q_min(n), §71 what keeps us from all lines: (L1) = a characteristic-zero structure theorem (overdetermined witnesses ⟹ carrier) plus one-prime genericity; the rungs are the fold tower (L = 2n/a: Johnson ≈ conductor 10, answer point 256; conductor 32 = rung 65537 = δ 0.4375 is the computable frontier at r); every induction (fold, rung, base) transports pair-rich/exact/structured witnesses and drops pair-poor/accidental ones, §69 (C12) through the decomposition: S(ξ) = Σ_U e(ξD(U)) P̂_U(ξ v_U) with the core transform a Gauss integral of moment-curve products at conductor N/2 (identity verified; at the model the singles phases supply 2^14.5 of 2^21 cancellation, complete; the core side its square root), so (C12) = pair-free minors of the singles cancelling against the cores; §70 how far δ* is proved without the conjecture (Johnson for all lines; coordinate line to 0.4627 at r; carrier lines of linear type closed at r; random prime at the horizon; the 110 size queries and 15 primality queries open), §68 THE PAPER FRAMING: thesis, section plan, the final conjecture (genericity of a degree-one prime on a small subgroup: accidental zeros of any symmetric family on the 2-power polygon are Poisson at rate 1/p over rotation orbits, hence ≤ |X|/p + √|X|), the theorems proved (averaged, strong linear, crystal, energy reduction, exclusions), and the pending list, §67 CORRECTION of 52.1: the energy route is not dead — with the diagonal subtracted, acc ≤ κ(√Coll + 1) = 2^124.2 at the random off-diagonal collision count (1.8 bits of room), and (H) follows from (C12): collisions of the minor at r within 12× of random, equivalently the mean square of the 2^247 multiplicative character sums trivial on the polygon ≤ 4.45|X̄|, §66 investigating (H): the core–singles decomposition D(T) = D(U) + e1(U)h2(B) − e1(B)e3(U) [P, verified], strata by number of antipodal pairs (random rate stratum by stratum at the model; bulk a ≈ 31 at the prize), the clump family |U| = 2 is dead at the model by the norm wall (norms ≤ 18433, 0 of 35 expected) and has 51 bits of room at the prize, and (H) as an incidence count between the core moment image at conductor N/2 and lines indexed by the singles (Szemerédi–Trotter 2^184 vs needed 2^126 vs random 2^-3), §65 THE ONE PROPERTY (H): the window minors of non-antipodal hole sets of the horizon polygon lie in 𝔭_r at most √|X| times (no resonance at the horizon); believed in the strong form zero accidents (Poisson probability 1 − 2^-11.3), with the four reasons and what a refutation would look like, §64 the missing property stated once ((A1) square-root discrepancy of every explicit census family against 𝔭_r, (A2) no named census integer divisible by r) and the conditional chain: horizon (0.2 bits to spare), levels above (iterated random rate), quadratic type, base locus, (L1) via the rank-drop formulation, SR and layers ≥ 3 via the end-state reading; what stays open under (A): the characteristic-zero pieces ((E) for general pencils, field-free content of (L1), layers ≥ 3 global argument); parametric shape: N ≈ log2 p, δ* = 1/2 − 2/N − 1/D is the extremal point, §63 the prize is a count, not configuration-specific: accident(T,p) ⟺ c(T) ∈ 𝔭_p for the integer coordinate vector c(T) (prime-free, from the exact half) and the index-p lattice 𝔭_p = ker λ_ω (one linear form); the predicate written in divisibility, polynomial, norm/resultant, Chebyshev-trigonometric, Fermat-power, character and crystal forms, and what each language adds, §62 the generic member of a prime family is the cyclotomic ring of its conductor (BLS: Z[ζ12], polygon not generic); CRYSTAL THEOREM [P]: at a generalised Fermat prime p = y^{N/2}+1 with y above the coefficient height of the minors, the accident set is exactly the exact zeros (digit uniqueness, Kummer at base y); checked at conductors 16, 32; at the prize conductor the height is 2^14.9 sampled, 2^31.8 proved, so the field half is a theorem for such primes of 1903 (heuristic) to 4096 (proved) bits, while r has 2 bits per antipodal pair; the prize is 13–30 bits per pair below the crystal, §61 parametric dictionary (the answer point is the polygon ratio δ* = 1/2 − 2/N − 1/D exactly; r is the modulus), forbidden move 10 = anneal over the ratio x of the progression, a theorem at the prize prime (Σ_x acc(x) ≤ 5N|X|, the polygon is the one ratio whose progression closes), moves 11–12, and the mass criterion for which families can carry the forbidden step (≫ 2^130: primes and ratios pass, conjugates, cosets, 2-Sylow and the BLS family fail), §60 the approach of r (BLS form r = Φ12(x0) with sparse x0, Gaussian prime x0²−1−i x0, 2^32 ∥ r−1, ord_r(2) has 2-adic valuation 28: polygon not digital; base-x0 casting-out exact only for small folded digits; the alternative is a prime approached from 2 with a digital polygon, which proves the linear half by binary uniqueness and leaves the quadric as digits of products; Φ6(2^m) composite for m = 64..128), §59 the smooth-domain search (theta duality, Hecke/class group, Stickelberger/Gross–Koblitz, Dwork, Siegel–Rogers: every bridge exact, every one returns the same residue system; NEW: the prime ideal above r is generated by 21 Jacobi sums of order 256, valuations = carries, certified on the table), §58 intuition and signature ideas (the threshold is the geometric mean of the trivial bound and the truth; a count below its modulus is its own residue, one Fermat congruence; r as a non-atom of the factor measure and atoms forced by symmetry; orbit quantisation of the ideal lattice, GH ball empty at 97%; Jensen: the moment transform has median 2^21 and RMS 2^128, the proof lives in between as an L1 statement; the rank-one window as a pencil of 2^247 plane-orbits), §57 the BGK machinery read against the field half (the Fourier property is a theorem with a useless constant; the method bounds max Weyl sums on a small large-spectrum, and at the prize level the spectrum is the bulk of the field, measured; BGK's Lemma 3 is the averaged theorem and the quantifier flips at the same step; the zero fibre is the fixed point of the clock; the linear warm-up at r is decidable heuristically for 25 GB-hours, not certifiably), §13 the explicit Jacobi sums of order 256 of F_r (computed), §14 elliptic surfaces placed, §15 spirals, Green–Tao and the BGK reduction, §16 the observed patterns and the inverse-theorem framing, §20 the Mauduit–Rivat framework (carry = pairing lemma, Fourier property = BGK, measured; 20.4 corrected), §21 primality tests, GRH, transference; §22 the AKS ring (the prize prime is AKS's excluded case, introspection = symmetry); §23 tweaks and extensions ranked by what becomes provable; §42 finite-field decoupling attempted (42.4: the base case is the short-vector structure of the prime ideal; one resonant prime in 100 found, principal with an l1-norm-8 generator, no propagation to the top; at r the base is rigorously trivial below 16 terms) (base case = the 2-adic shadow: small-s Vinogradov counts of the polygon are structured, 0 or 8! accidental against random), §56 intuition after everything: it holds because the minors are generic algebraic integers and r a generic split prime with all five correlation mechanisms excluded; not proved because genericity at one prime is an absence; closing ranked (protocol theorem today; the prize needs square-root sum–product; or a different code); §55 configuration-specific counterexamples: the resonance spectrum of a configuration is the set of prime ideals dividing its minor, finite and explicit (mean 2.03 split primes per configuration at the model, Mertens 1.9, sub-Poisson variance); §54 above the horizon: the rung-3 minors generate the unit ideal except at the codimension-two rate 16/p² (measured exactly at conductors 16 and 32; syzygy; non-split exceptions structured), so (F) is the random model with one 1/p factor per rung and no identity; corrections to 39.2 and 23.2; §53 the sign balance is the count itself (orthogonality identity), the sign function of the Weyl sums has no additive, multiplicative, sequential or magnitude structure at the model: end of the attempt; §52 the L² attempt: correction (the energy bound is sqrt(kappa|X|) = 2^128.9, 2.9 bits short; 43.2 and 51.4 withdrawn) and the sign-balance form of the weak form (the 2^247 real class-Weyl sums carry at most 58.5% of their absolute mass on one sign); §51 the most elegant elementary writings (character of U(h); moment curve against a hypersurface; casting out) and the elementary implication chain for the prize, ending in one L² inequality with a constant; §50 counterexamples: (G0) is false for hyperplanes at the Fermat primes (zero accidents at 65537, a 15σ deficit), the Hankel excess is exact structure, and the prize's conjecture has no constructible counterexample; §49 the parametric form (averaged theorem, strong linear theorem with its critical conductor N = 256 for odd moments, single-prime bounds, protocol parameters); §48 the attempt: the linear warm-up reduces to ternary vectors of the prime ideal and is proved in strong form (zero accidents) at all but 2^-24.7 of the admissible primes; at r it is a modular knapsack, decidable in principle only; BKZ on the prime ideal; §47 spectral theory, mechanics, plasma (Birman–Schwinger n=2 = the energy bound; the weak form is a CLR-type semiclassical bound whose proof ingredients, diamagnetism and potential-theoretic decay, are the max-Fourier bound and the coarse scales; levels, hidden symmetries = Frobenius, Berry–Tabor for the weight-5 surface in action space; the field half as Landau damping with Dirichlet frequencies as echoes); §46 what I would try: the linear warm-up (all subsets, first moment) is a positive sum, the exact zeros are the mean of a product of 128 dilated cos² along cosets of the polygon, and the weak form is that mean within 25% of independence; measured 1.79× at the model from a short resonance absent at r; then the slice, the second moment, L1 at a random prime; §45 ultrametricity (engine of the exact half: Kummer, Newton polygon, Hensel, the fold tree as Parisi's tree; empty at the split prime: trivial valuations, flat Newton polygon, depth bound = mass; r-adic analysis evades Heisenberg but meets the degree r-1 wall); §44 signs, carries, bases (Kummer at base 2 = exact half, Stickelberger = Kummer for Gauss sums at base r, product formula = mass theorem, reciprocity = signs across bases; the accident is a casting-out-r divisibility rule in base 2^231 with the polygon as weight pattern; two numeration systems and sum–product); §43 gas formulas (Parseval sum rules; the energy bound acc ≤ sqrt(collisions) gives the weak form from the second-moment form with 1.9 bits of room, an L² target immune to the uncertainty principle; only the second moment has room; virial = clumps); §41 no general proof; what induction (level, points = local limit theorem, density increment, Hensel), deduction, trigonometry (Chebyshev = exact half, Gauss periods = field half) and series (geometric, logarithmic, Dirichlet, r-adic, telescoping) each do; the untried technique is finite-field decoupling for the moment curve; §40 orbits = gauge volume of the clock symmetry, harmonics = Fourier coefficients of the configuration (the minor is a resonant five-wave coupling of the first four, by the Frobenius formula), resonance = alignment of the prime with the polygon (Frobenius, digital, norm), periodicities = commensurability N | r-1 and the 32 octaves; §39 statistics (soundness is a statistic over the challenge, the field half its worst case; randomising the prime at setup makes the structured census provably sound at the answer point with a 2^-63 loss; coarse-scale distribution of the minor at r measured); §38 meta-insight (order by construction, disorder by counting: normality, Chaitin, spin glasses, derandomisation; crystal vs gas; the uncertainty principle and interference); §37 three corrections (local rule confirmed in the generic stratum, refined elsewhere: 2-smooth never-accidental family, decomposition types of the minor's primes; Hankel profile has a large unclassified exact half; all diagonals of the Jacobi table pinned); §36 creating counterexamples (shared factors from the skew expansion; clumps; compound Poisson; why none exists at a split prime beyond two singles); §35 the minor is the Schur function s_(2,2,1) (character of U(126); pairing lemma = odd weight; field half = non-vanishing of the character mod r at torsion elements), four clear restatements, exploration list; §34 forbidden moves (catalogue; archimedean surrogate run: the small-value tail is the near-exact family, minors of norm 2 exist; the fold past the prime's own splitting horizon, r becomes degree two at conductor 2^33); §33 FLT: mirror image (global easy here, local hard), descent = fold, Kummer = Stickelberger, Wieferich-type certificate absent, Wiles architecture = inverse theorem + non-existence; §32 no reduction to RH (GRH controls sums over primes, Weil–Deligne needs positive dimension, the elementary equivalents need all denominators; shared shape only); §31 the spectral-gap route attempted (value of the minor has bond dimension 28, its zero indicator has bond dimension equal to the number of zeros: no transfer matrix for the count); §30 signs (Jacobi-sum normalisation law J(chi,psi) = chi(4) J(chi,chi) is the 2-adically pinned associate; Weyl sums at the model are real sums of Gauss periods with random signs, full multiplicative spectrum flat); §29 intuition stated plainly; §28 the three regimes of the radius (Johnson proved; 146–256 queries size-only not refuted; 131–146 needs primality) and the fold as an isothermal process; §27 geometric series = Fourier property at Fermat primes (exact), the Fermat toy theorem (first-moment hyperplane has zero accidents, quadric random), Theodorus, GRH placed; §26 the generalised conjecture (G0–G4: moment-map transversality, local rule, independence, Fourier property) and the Dirichlet-frequency lemma (max-type bounds are 2 bits short at the horizon); §25 the transfer-matrix form abelianised (accidents = first B+1 moments of the hole set on a weight-(A+B+1) hypersurface; PTE/Vinogradov reading; Parseval deficit r^{(B+1)/2}); §24 "four-term" corrected (rank-four quadric in the e-vector; the Weyl-product claims of 20.3/21.4 withdrawn) and (L1) stated; 16.4(b) the near-exact mechanism at degree-two primes; §12 is the proof attempt on the conjecture (averaged form proved, single prime not); §11 is the handoff; §10.7 the conjecture (orbit level per §10.37); §10.11 the field-uniformity lemma that every proposed proof must pass; §10.37 the exact Poisson measurement.

*2026-10-18. Discussion note. No new theorem. Tags as in `AGENTS.md`; `[D]` derived reading, `[C]` conjecture, `[P]`/`[T]` cite the
place where the repository proves or computes the fact. Sources: `STATE.md` CHECKPOINT 13, `notes/CLOSING_PROOF_ASSEMBLY_20261018.md`
(the reduction to (RB) = (L1)+(L2)+(L3)), `notes/PEEL_TO_PENCIL_FREE_20261018.md`, framework §§262–402. **The prize is not proved,
and this note does not prove it.** What it does is put the open items in one mechanical picture, say which parts of the field half can
never fail, and isolate the one per-prime statement that has room.*

## 0. Verdict in four lines

1. The attack half is closed at BLS12-381 (assembly §2). The safety half is (RB): non-clique bad parameters `≤ 2^{126.62}` on every line.
2. In the fold-clock picture (RB) is an incidence count. Over every field it is at most *one parameter per base* plus a negligible term,
   **provided the base-to-variety map has small fibres**. The fibres are the whole field content, and they have tens of bits of room.
3. Small fibres hold in characteristic zero by Laurent's theorem (torsion cosets) and can be certified *locally* at the named prime by
   lattice enumeration of move lattices, the method of (★′). The step from local to global injectivity is **open**, and so is (L1) for
   twisted certificates. These two are the gaps; there is no closing proof in this note.
4. If the proof holds, it holds because few polygon points pin a variety, and because the only way a prime can see many
   configurations at once is through a shared atom of the obstruction, whose degeneracy is a combinatorial number.

## 1. The machine and its clock `[D]`

| prize object | mechanical reading |
|---|---|
| the `2^{20}`-gon `μ_n` | the ring of joints |
| a line `u + γw` | the machine; `γ` is the one dial the verifier turns |
| an agreement set `S`, `|S| = N + a` | a pinning of `N + a` joints; `a` is the rung |
| bad `γ` | a dial position at which some pinning locks: the `a × 2` syndrome matrix on `S` has rank one |
| census of a line | number of distinct locking dial positions; the prize is the worst machine |
| the fold `X ↦ X²` | one tick of the clock: Graeffe on the locator, decimation on the moments |
| even power sums | survive the tick |
| odd power sums | discarded by the tick; they vanish iff the set is a union of antipodal pairs, so they *are* the twist content |
| a twist (unpaired point) | a rod between the even and odd polyphase halves: one linear equation in the shared `γ` |
| peeling (remove a point at fixed level) | the second control; monotonicity says peeling never unlocks |

**One tick does three things** `[P]` (§262.3, §267, §394). With `t` twists at rung `a`, the paired part descends to rung `(a − t)/2`; the
line splits into the two polyphase lines `(u_e, w_e)`, `(u_o, w_o)` one level down, and a paired certificate is a dial position *common
to both*, witnessed by the same folded set; each twist couples the two halves by one equation. After `k` ticks a clean certificate is a
position common to `2^k` descendant lines. The telescoping `B(N, r) ≤ T(N, r) + B(N/2, ⌈r/2⌉)` is the statement that the census on the
level–rung plane is generated by tick and peel.

## 2. The states `[D]`

| state | under the clock | what it exposes |
|---|---|---|
| crystal: full cosets of `μ_{8192}` plus a hole | folds cleanly 13 times to the 128-gon at rung one | the clique layer, counted for every line (G1.2) |
| one forced defect | rung `8193` is odd, so the first tick makes an unpaired point | the twisted layer: which tick, which position, which descendants it couples |
| pair-poor gas, twists `≥` rung | never descends | the field-only stratum; random model gives hundreds of bits of room there |
| carrier line | its descendants are one horizon pencil relabelled | the only lines rich at the clique layer (G3_Ω); (L1) asks the same from twists |
| resonant prime | the fold ideal has a short vector | coherent aliasing; absent at level 128 for BN254/BLS12-381 (§353) |
| exact zero | destructive interference in `Z[ζ]`; antipodal pairs | pairing lemma §§381–383, Lam–Leung at a 2-power conductor |
| accident | a nonzero amplitude below the field's floor | heights `2^{117}` against `2^{255}`; alias-free only to conductor 16 (§349) |

A random set of the right density dies at the first tick, so everything above the gas is highly structured; the gas is where structure
ends and the count is tiny because a set with more defects than rung must satisfy more independent equations than it has freedom.

## 3. What `δ*` says, and the sampling formula `[D]`

- *Protocol words.* The largest corruption fraction at which, for the worst pair of words anyone can craft, fewer than one dial position
  in `2^{128}` makes the mixture look close to the code.
- *Mechanical words.* The breaking of the last symmetry quantum. At rung `8192` a certificate can be a perfect crystal on the 128-gon and
  there are more crystals than the budget; one more agreement point forces a defect at the first tick. Safety at `8193` says defects
  are never cheap enough to make up the difference.
- *Scaling words.* In the level–rung plane the critical rung is the straight line `r_c(L) = L/128 + 1` from the horizon to the top; the
  prize says no level bends it.

**Shannon–Nyquist.** The code is a band of width `N` sampled at `n = 2N` points; a certificate is a sampling set with margin `a`; the fold
is decimation by two and a twist is an aliasing event between the polyphase channels. A clean certificate survives `⌊log₂ a⌋`
decimations before the margin drops below one sample, and at margin one every sampling set of the folded polygon is consistent with some
mixture (one syndrome equation, one unknown). Hence

`δ* = 1 − ρ − 1/n' − 1/n`, `n'` = the finest polygon on which the worst line's Nyquist-plus-one sampling sets outnumber the budget,

which is `M.capacity_minus_symmetry` with `H* = μ_{n/n'}`. At rate ½ and budget `2^{126.86}` that is `n' = 128` (two-term line: `3^{82}`
on the 128-gon, about `3^{41}` on the 64-gon). The guard sample `8193 = 2^{13} + 1` cannot be split evenly thirteen times, so an aliasing
event is forced at some tick; the adversary's freedom is which tick and where, which is §394's one stratum per level.
What sampling reasoning proves: the Nyquist-plus-one count (the clique layer) and Johnson. The uncertainty-principle reading says why
nothing more is free: the Donoho–Stark extremals on `Z/2^k` are cosets (Meshulam) = crystals; the exact accidents are the vanishing
minors of the `2^k`-point DFT, which the pairing lemma classifies; over `F_r` the same minors of the number-theoretic transform may
vanish in addition, and no sampling theorem over a finite field classifies those.

## 4. Primes are screens, not parts of the machine `[D]`

The machine is exact over `Z[ζ_n]`. A prime `p ≡ 1 mod n` is a ring map `Z[ζ_n] → F_p`, i.e. an ideal `𝔭 = (p, ζ − ω)`; the field reading of
the machine is the exact machine seen through a quotient of resolution `p`. The `φ(n)` ideals above `p` are permuted by the dilations,
so for a dilation-stable pencil every frame shows the same census (this is why the conjugacy lever §385 gains nothing on the extremal
pencils). The clock is the prime 2: totally ramified, valuation at `1 − ζ` = depth of the fold. A prize prime is completely split with
trivial Frobenius on the polygon (§390): it sees the whole polygon and has no symmetry left; it is at rest.

**Why randomness is possible.** (i) Independence of places: the 2-adic digits and the residue modulo `𝔭` are independent coordinates
(`Z[ζ]/(2^a𝔭)` splits), so the structure that decides exact locking carries no information about the residue; this is §57's "finite
modules split". (ii) Sum–product: `μ_n` is a perfectly multiplicative, very sparse subgroup of `F_p^×`; its additive relations beyond
those forced in characteristic zero (Laurent, pairing) are as few as random. The exact half is the list of forced relations; the field
half claims nothing is added at one prime.

**Why it cannot be proved for one prime by averaging.** Over the ensemble of primes the random model is a theorem (§288). The prime is a
sample; atypicality can come only through a lattice coincidence (resonance); "atypical ⇒ resonant" is a theorem at layer one and empty
above it (§373: layers `≥ 2` Poisson, dispersion one, no resonant prime at conductor 32). Above layer one there is no mechanism for
atypicality, which supports the heuristic and removes the handle.

## 5. Resonance: two kinds, and the deafness table `[D]`

**Structural resonance** is between a line and the tower: a carrier line's `2^{13}` descendants are one pencil relabelled, so every
decimation stage aliases coherently. Prime-independent. (L1) asks that twisted richness force it too.

**Arithmetic resonance** is between a prime and one *atom* of the obstruction. Factor the obstruction in `Z[ζ]`: a power of `π`, a unit,
and the factors depending on part of the configuration (recursive along the fold: §389's `D = (u+v)uv · minor(pair base)`). A prime
resonates with an atom when the atom lies in `𝔭`; the damage is the atom's **degeneracy**, the number of configurations containing it,
a field-free combinatorial number. The window minors are Schur-type determinants in the elementary symmetric functions; a generalised
Vandermonde is Vandermonde × Schur; the Vandermonde part is a product of polygon differences and is deaf at every odd prime; only the
Schur part hears the prime. The resonant primes of an integer line are the prime factors of the norms of its Schur values, weighted by
degeneracy.

**Deafness** `[P]` (norm bound §368 at each conductor). A nonzero atom of conductor `N'` with height below `r^{1/φ(N')}` is not in `𝔭`:

| conductor | `φ` | deaf below height (BLS12-381 `r`) |
|---|---|---|
| 16 | 8 | `2^{32}` |
| 32 | 16 | `2^{16}` |
| 64 | 32 | `2^{8}` |
| 128 | 64 | `2^{4}` |
| 256 | 128 | `2^{2}` |

So the exposure of a line at the prime is `Σ deg(α)·1[α ∈ 𝔭]` over atoms above the threshold of their own conductor: exact zeros,
polygon differences and atoms of conductor `≤ 16` are out; at conductor `≥ 64` the field has no resolution of its own and the only lever
is degeneracy. The field half is about how many configurations share an atom, not about whether an atom vanishes.

## 6. The hardest state and the coincidence accounting `[D]`/`[C]`

The hardest states are configurations with two or more defects at the horizon, counted over the one prime, where the margin is under two
bits. Rephrase the zero count as a coincidence count. A configuration with `t` defects on a base `B` is a polygon point of `μ_{256}^t`
on a variety `V_B` that the base draws (a line in the pair plane for one linear defect, a conic for the quadratic type, a bounded-degree
hypersurface in general). Then

`census ≤ #{distinct varieties drawn} + Σ_{rich V} m_V · #(V ∩ P) `, with `P = μ_{256}^t`, `m_V = #{B : V_B = V}`,

and a variety with more polygon points than pin it is *rich*; rich varieties number at most `|P|^m` (`2^{32}` lines, `2^{80}` conics in
the pair plane) against about `2^{124}` bases. The first term is at most the number of bases and is field-free; this is the chord-lemma
level (`7.18·C_1`, §398), and the joint peel note already does this for layer two (rich points of the twist-line arrangement, fibres of
the twist involution). The field enters only through the fibres `m_V`. For lines, a rich fibre would have to reach about `2^{86}` before
it mattered; for the exact fibres Laurent's theorem predicts dilation/reflection orbits.

**The certifiable part: move lattices** `[C]`. Two configurations differing by one move `x → x'` have obstructions whose difference is
`(x − x')` times a cofactor; cofactors of a fixed move type span a lattice `Λ_move` of low rank with an explicit box. Enumerating
`𝔭 ∩ Λ_move` against the box, once per move type up to the dihedral symmetry, certifies that *adjacent* configurations never collide
modulo `𝔭` — local injectivity of the drawing map at the named prime, by the method of (★′).

**The gap, stated honestly.** Local injectivity does not imply a global fibre bound: a fibre of size `2^{86}` in the slice of 58-subsets
can avoid adjacency entirely (independent sets of the Johnson graph are far larger). Schwartz–Zippel on the slice caps the density of
a polynomial's zero set at `d/71`, not at `2^{−38}`. So the global statement "no rich variety is drawn by more than `2^{86}` bases
modulo `𝔭`" is, for the accidental part of the fibre, again a zero-density statement on a Boolean slice at one prime, with far more room
than the original (`38` bits against `3`) but the same unprovable shape. This is the residue of the field half in the framing.

## 7. Do I see a closing proof? `[D]`

**No.** I see a proof *shape* with three gaps:

1. **(L1) for twisted certificates.** Coherence of descendants explains the clique case and names the mechanism (unrelated descendant
   lines share a negligible dial set; twists are bounded couplings), but the theorem is not written.
2. **Local → global fibres of the drawing map at the prime** (§6). Certifiable locally, open globally; the accidental part is a
   zero-density statement on a slice.
3. **Layers three and up, and the accounting of §6 for them** (which point set, which degree, which pinning number), plus the exact
   classification that every rich variety is a torsion coset.

**Why it would hold.** Every bad parameter of a rich line is a polygon point on a variety drawn by a base; few polygon points pin a
variety, so almost every base contributes at most one parameter; the only way to exceed that is for many bases to draw the same variety,
and in characteristic zero that is a torsion-coset statement with small fibres, while at the prime it would be a conspiracy of many
independent `1/r` events. The random model says the conspiracy has probability zero for all practical purposes; the measured Poisson
statistics at layers `≥ 2` say there is no mechanism for it. I believe safety at `8193` is true for these reasons. Belief is not proof,
and nothing in this note changes the status in `PRIZE_GRAPH.md`.

## 8. Tests that decide whether the framing has teeth (minutes each, conductor 32/64 model)

1. **Decoherence probe.** π-pencil carrier line; replace one horizon descendant by an independent line, or add one coupling rod; measure
   the collapse of the common dial set. Immediate collapse supports the inverse theorem of the plan's step 4.
2. **Drawing map over `Z[ζ]`.** Per base, the coefficient vector of its defect variety; exact fibres. Expected: dihedral orbits only.
3. **Rich varieties.** All curves of the family with more polygon points than pin them; expected: torsion cosets only (at `L = 128` the
   reflections `s ↦ c/s` and the half-turn, as the peel note found for lines).
4. **Fibres modulo primes.** A few hundred primes `p ≡ 1 mod 64`; fibre sizes against the exact ones; expected Poisson, mean `≪ 1`.
5. **Move-lattice enumeration** at `r` for the layer-two move types: the (★′)-style local-injectivity certificate.

## 9. What this note does not change

Do-not-repeat lists in `STATE.md` stand. No per-prime analytic handle appears here (sparse-subgroup equidistribution, Weil over
subgroups of size `p^{0.08}`, polynomial method on slices are all below the needed saving). The pair-poor gas is not where the margin
is at risk. The prize is not proved.

## 10. Dynamics for the maximum: trajectories, the critical level, the symmetry-breaking branch, and the mass over all primes `[D]`/`[P]`/`[M]`

*Added 2026-10-18 evening, after the per-prime and ratio notes. Question: do dynamics, density, attractors, curvature, bifurcation or
convexity, with the fold as time, help identify the maximum of the census over pencils? Four answers, one of them measured.*

**10.1 Trajectories and the critical level `[P]` (elementary accounting).** A certificate at rung `8193` is a trajectory of twist counts
`(t_0, t_1, …)` with `a_{k+1} = (a_k − t_k)/2`, dying at the first level where the paired part no longer carries a condition. Since
`8193` is odd, `t_0 ≥ 1`; the cheapest trajectory is `t_0 = 1` (the guard sample) and then twelve clean ticks to level 256 with rung 2,
where every certificate dies: with no twist it descends once more to the 128-gon at rung 1 and is a crystal (clique layer); with
`2, 4, 6, …` singles it is pair-poor at 256 and is the twisted layer. A death at a middle level `L` costs `255·(L/128 − 1)` bits against
about `L` bits of configurations, overpaid by two at every `L ≥ 512`; at `L = 256` it costs 255 against 252. So **the fold-flow has one
critical level, the horizon, where cost and entropy balance**, and in the random model all accidents of the whole tower live there. This is
the bifurcation the question asks for: below the horizon every sampling set is consistent (cost zero), above it accidents are
exponentially suppressed, and the prize sits exactly on the critical line `r_c(L) = L/128 + 1`. It identifies *where* the maximum is
decided, not *which* pencil attains it.

**10.2 The landscape: pencils and configurations in one Grassmannian, and the symmetry-broken maximum `[D]`.** With `P_E = 1_E·span(x^t,
x^{t+1})`, the census of a pencil `P` is `#{E : P ∩ P_E^⊥ ≠ 0}`: the number of Schubert divisors `σ_1(Π_E)`, `Π_E = P(P_E^⊥)` a
codimension-two flat, that contain the point `[P] ∈ Gr(2, N')`. Pencils and configurations are both decomposable bivectors in the same
`Gr(2, N')` (dimension `2(N' − 2) = 252` at `N' = 128`, numerically the log of the number of configurations), paired by the Plücker form.
The maximum is the deepest point of an arrangement of `2^{252}` hyperplane sections of the Grassmannian. Over `C` the exact census is
upper semicontinuous, so maxima sit on closed strata, and symmetric criticality says the strata through the most symmetric points are
critical. The most symmetric pencils are the monomial ones, invariant under rotations; **but the repository's extremal pencils are not
monomial**: the free-row pencil is a monomial pencil times a point factor `(1 + x_0x)` (§356), the π-pencil and the bare-evaluation pencil
likewise carry one distinguished point. A common zero of `U` and `W` at a polygon point makes that point's row of the syndrome matrix
vanish, so it is free on every carried family and the census gains a label: `C(127, 62)` against the monomial `C(128, 63)/2`-type counts,
at the price of degree. This is a pitchfork: the monomial pencil is a saddle of the census, the unstable directions are the common zeros,
the number of free points is the bifurcation parameter, and the maximum lies one step along the branch (`λ_2` in the π-pencil's
`C_0(1 + λ_2 + …)`). The characteristic-zero maximum is therefore identified by symmetry breaking, not by symmetry, and the question "which
pencil is extremal" reduces over `C` to the one-parameter branch problem, which the repository has already walked. Over `F_r` the same
landscape has no topology, and an `F_r`-point can lie on more divisors than any algebraic stratum through it; that excess is the accident
count and nothing in the landscape measures it.

**10.3 Curvature and convexity `[D]`, negative.** The determinantal cone `ad = bc` in `F_r^4` is a quadric, the subset-sum walk on it has a
lift to `C^4` through the embeddings, and over `C` one can ask how close the walk comes to the complex cone. By independence of places that
distance says nothing about membership in `𝔭`. There is no convexity on `F_r` and no curvature that the prime sees. The one curvature-like
object that acts is the sign of the Gauss sum of the cone, which fixes the signs in the Fourier identity of the ratio note's §7.

**10.4 Density: the mass over all primes bounds the maximum over primes `[P]`, and the ideal of several minors `[M]`.** For a configuration
`E` that dies at a level with `k ≥ 2` independent window minors `m_1, …, m_k ∈ Z[ζ]`, an accident at `𝔭` means `𝔭 ⊇ I_E := (m_1, …, m_k)`,
so

`max_{N𝔭 ≥ r} #acc(𝔭) ≤ Σ_{N𝔭 ≥ r} #acc(𝔭) ≤ Σ_E log_r N(I_E)`,

the total mass of the stratum over all large primes, a characteristic-zero quantity, with no per-prime input. At the horizon `k = 1`, the
ideal is principal and its norm is the norm of the minor, about `2^{15 000}` at level 256, so the bound is void there, as it must be. At every
other death level `k ≥ 2` and the question is whether the minors of a pair-poor configuration are coprime.

*Measured* (`notes/o026_scripts/fold_clock_20261018/ideal_mass_c32.py`, exact arithmetic in `Z[ζ_32]`, norms as integer determinants,
seed 1; one-class lines, holes `T` with `|T| = 16 − a`, pair-poor meaning at least `a` antipodal singles; the `gcd` is of the norms of all
`2×2` minors, which the ideal norm divides):

| rung `a` | line | samples | `gcd = 1` | `gcd` 2-smooth | `gcd` with a factor `> 97` (bits) |
|---|---|---|---|---|---|
| 3 | `(x^{20}, x^{18})` | 300 | 298 | 1 | 1 (8) |
| 4 | `(x^{20}, x^{18})` | 300 | 299 | 1 | 0 |
| 5 | `(x^{20}, x^{18})` | 340 | 340 | 0 | 0 |
| 3 | `(x^{21}, x^{17})` | 300 | 0 | 297 (`4` or `8`) | 3 (8–10) |

For comparison the single minor at `a = 2` has norm `2^{1…5} ×` an odd part of 22–57 bits in 40 samples. So in 1 240 pair-poor
configurations with two or more minors, **no prime above `2^{10}` divides the minor ideal**: at the conductor-32 model, the strata with
two or more minors have no accidents at any prime of more than ten bits, simultaneously for all such primes, and the whole per-prime
content of the tower sits in the principal ideals of the single minor at the horizon. The 2-part of the `(x^{21}, x^{17})` line is the
clock, not the prime.

*What this is and is not.* It is a different kind of evidence from the Poisson statistics of §373: per configuration and at all primes at
once, and it points at a statement that is characteristic-zero in form, "the window minors of a pair-poor configuration generate an ideal
with no prime factor above a fixed small bound". It is not a proof: by the Chinese remainder structure of the finite étale slice, the
elimination constant of the stratum is exactly `Π_E N(I_E)`, so there is no shortcut to it by elimination, and I know no identity producing
a small element of `I_E` uniformly in `E` (the Plücker relations among the minors have no constant term). If such a statement could be
proved, it would close (SR) for every one-class pair-poor stratum at levels `≥ 512` for every prime at once, by the displayed inequality,
and leave the horizon, with its single minor, as the only per-prime place, which is where the entropy accounting of 10.1 put it.

**10.5 Status.** The maximum is identified over `C` by the symmetry-breaking branch (10.2) and the place where it is decided is identified
by the critical level (10.1). The per-prime content is confined by 10.4, measured at conductor 32, to the single-minor horizon. Nothing here
bounds that horizon. **The prize is not proved.**

**10.6 Addendum: is the ideal structure a property of the smooth domain and the ramified prime? `[M]`** (scripts
`odd_factors_c32.py`, `resonance_rate_c32.py` in the same folder; seeds 7 and 11; conductor-32 model, pair-poor hole sets.)

*The 2-part is forced by Pascal modulo 2.* For the line `(x^{21}, x^{17})` at rung 3 the ideal is `(e_3, e_4e_1 − e_5)` and both
generators are even because `C(13,3)`, `C(13,5)` and `C(13,4)·13` have the parities they have; for `(x^{20}, x^{18})` the minor
`e_2² − e_4` is odd by the same binomial parities, so the ideal contains a `π`-adic unit. The `π`-part of every minor ideal is decided by
the first-turn law, that is by the ramified prime through Lucas. `[P]` by inspection of the parities.

*The odd part follows the split-prime random law.* Among the odd primes dividing the ideals only primes with small order modulo 32
appear (`17`, order 2; otherwise `p ≡ 1 mod 32`), as they must: an odd prime ideal of `Z[ζ_{32}]` has norm `p^{ord_p(32)}`. Rates per
split prime `p ≡ 1 mod 32` (`97 ≤ p < 6000`), 1500 samples each, with `w_min(p)` the weight of the shortest ternary relation among
32nd roots of unity modulo `p` (the resonance proxy; `3` for `p ≤ 449`, `4` or `5` above):

| | observed | random model |
|---|---|---|
| single minor (`a = 2`), `p = 97, 193, 257, 353, 449` | 249, 132, 86, 65, 58 | `16n/p` = 247, 124, 93, 68, 53 |
| single minor, `p` from 577 to 5953 | tracks `16n/p` throughout | |
| two minors (`a = 3`), `p = 97, 193, 257, 673`, others | 4, 1, 1, 1, 0 | `16n/p²` = 2.6, 0.6, 0.4, 0.05 |

So at this model the single minor hits every split prime at exactly the rate one accident per prime ideal per `N𝔭` configurations,
the most resonant primes (`w_min = 3`) included, and the several-minor ideals at the coprimality rate `16/p²` with at most a mild
excess at the two smallest primes (an earlier seed on the `(x^{21}, x^{17})` line gave `97` eleven times against one expected; that
line's ideal has the lone symmetric function `e_3` as a generator and is the more structured case). No prime above `673` divides any
two-minor ideal in 1500 samples.

*Reading.* The suspicion is right about the *structure* and wrong about the *rates*. Which primes can divide a minor ideal, and with
what 2-part, is a property of the smooth domain with the ramified prime: only split primes of the conductor, each through its
`φ(N)` ideals, and the `π`-adic part fixed by binomial parities. How often they divide is the random model, uniformly across resonant
and non-resonant small primes, with no enhancement at the shortest-relation primes beyond noise. That is the strongest form of the
heuristic the repository has measured: at the smooth domain, accidents at split primes are Poisson with mean `|family|/N𝔭` per prime
ideal, resonance notwithstanding, and several independent minors multiply the rates. The prize needs that law at one prime of 255 bits.
Nothing here proves it there. **The prize is not proved.**

**10.7 Why the law holds, what is proved of it, and the conjecture in the form a proof would have to take.**

*Mechanism in three lines.* (i) The ramified prime sees every polygon point as `1`: modulo `π = 1 − ζ` every root of unity is `1`, so
`e_j(T) ≡ C(|T|, j)` and the whole minor collapses to a fixed binomial expression, Pascal modulo 2; the higher `π`-digits depend on the
configuration through its digits (the content bound), never through a residue class of a large prime. That is why the 2-part of every
minor ideal is deterministic. (ii) A split prime sees the polygon as `N` distinct residues `ω^j` with no additive relation among them beyond
the ones that already hold in `Z[ζ]`, and at a 2-power conductor those are classified: a ternary vector `h` has vanishing window sums
`Σ_y h(y)y^m = 0` for the window's odd exponent iff `h` is antipodal, and for its even exponent `m = 2m'` iff `h(y) + h(−y)` is antipodal on
`μ_{N/2}`; for the model window the two together say **`h` is constant on cosets of `μ_4`**, and these `3^{N/4}` vectors are exactly the
ternary kernel of the window kernel `K`. (iii) Modulo a split prime the minor is therefore a quadratic function on the slice whose only
structure is that kernel, and a quadratic function with a kernel that small takes each value about `|slice|/p` times. Parts (i) and (ii)
are theorems (Lucas; the pairing lemma and Lam–Leung for `2`-power conductor). Part (iii) is the conjecture.

*What (ii) gives exactly `[P]`.* `D(T) = D(T')` whenever `1_T − 1_{T'}` is in the ternary kernel, since then `Q(h) = 0` and `hᵀK = 0`. So the
minor is constant on the classes of "swap a full `μ_4`-coset of `T` for an empty one": these are the exact collisions (the virtual pairing
of §391 in this language), the exact zeros are the antipodal unions (pairing lemma), and both are determined by the smooth domain alone.

**Conjecture (uniform Poisson law at split primes).** Let `N = 2^k`, `h < N`, `D` a window minor not identically zero on the slice
`X = {T ⊂ μ_N : |T| = h}`, `Z_0` its exact zero set and `K_D` the equivalence "`1_T − 1_{T'}` in the ternary kernel of its window kernel".
Then for every prime ideal `𝔭` of `Z[ζ_N]` of norm `p`, `p` odd:

`#{T ∈ X : D(T) ∈ 𝔭} = |Z_0| + (|X| − |Z_0|)/p + E(𝔭)`, with `|E(𝔭)| ≤ C · (√(|X|/p) + 1) · κ_D · log p`,

where `κ_D` is the maximal size of a `K_D`-class and `C` is absolute. Equivalently, in second-moment form: the number of pairs `(T, T')`
with `D(T) ≡ D(T') mod 𝔭` is `|X| + (number of exact `K_D`-collisions) + |X|²/p · (1 + o(1))`. **Weak form sufficient for the prize:** at
`N = 256`, `h = 126`, for the BLS12-381 scalar `r`, `#{T : D(T) ∈ 𝔭} ≤ |Z_0| + 2^{126}`; the conjecture gives `|Z_0| + O(κ_D log r)`, with
`κ_D` about `C(8,4) = 70` at the horizon, and `1.74` bits to spare.

*Evidence.* §373: layer one lattice-driven and exact on 1 147 primes, layers `≥ 2` Poisson with dispersion one and no resonant prime
(conductor 32, primes of 20–31 bits); §396: (SR) measured with every fibre of the first minor below `0.06·√|Z|` off the exact family;
§10.6: the single minor at the rate `16n/p` at every split prime `97 ≤ p < 6000`, the most resonant ones (`w_min = 3`) included, and the
several-minor ideals at the coprimality rate `16/p²`.

*What a proof must supply, and where the known route stops.* By orthogonality the error is `(1/p)Σ_{t≠0} S(t)`, `S(t) = Σ_{T∈X} e(tD(T)/p)`.
Weyl differencing on the cube gives `|S(t)|² = Σ_h e(tQ(h)/p) Π_{i: h_i = 0}(1 + e(2t(Kh)_i/p))` over ternary `h`. The kernel vectors
contribute `Σ 2^{z(h)} = 18^{N/4}` with phase one; the rest contribute products of cosines of the values at the polygon of the four-term
polynomial `(Kh)(x) = Σ_m s_m(h) x^{e_m}`, `s_m(h)` the window sums of `h`. Taking absolute values gives `|S(t)| ≤ 1.81^N`, useless;
the conjecture is equivalent to square-root cancellation among the non-kernel terms, that is, to the statement that the four-term
sparse polynomials `Σ_m c_m x^{e_m}`, `c ∈ F_p^4`, do not map the polygon into short intervals of `F_p` for a set of `c` large enough to
bias the sum. That is the same archimedean-concentration statement as the ratio note's §7, and it is where the proof stops: it is a
statement about the values of sparse polynomials on a multiplicative subgroup of size `p^{0.03}` modulo one prime, the regime where
Bourgain-type bounds give savings of `p^{−ε}` and the conjecture needs `p^{−1/2}`. The subfield field `F_{q²}` violates exactly this
step: for `c` in the subfield the values are concentrated, and the law fails there as §0.2 of the per-prime note computes.

*How I would write it up.* As a proposition for (i) and (ii), with the ternary-kernel classification as a lemma (parity of the window
exponents decides whether the kernel is "constant on `μ_4`-cosets" or on `μ_8`-cosets), the conjecture as above with both the Poisson and
the second-moment forms, the weak form as the field half of (RB) at the horizon, and the Weyl identity as the statement of what remains.
**The prize is not proved.**

**10.8 `[X]` Correction of 10.7(ii), 10.7(iii) and the Weyl paragraph.** *2026-10-19.* The ternary-kernel lemma of 10.7(ii) ("constant on
`μ_4`-cosets", "exact collisions are full-coset swaps") was derived for the plain power-sum syndromes `Σ_{x∈S} f(x)x^m`, which are not the
syndromes of the code on `S`; the correct syndromes carry the Lagrange weights `x·Λ_T(x)/n` and the minor is the Schur-type form in the
`e`'s of the holes (ratio note §8). Checked directly: swapping a full `μ_4`-coset of `T` for an empty one changed the `e`-minor in 300 of
300 trials. So: the exact zeros of the model minor are the antipodal unions by the **pairing lemma** (§§381–383, a `π`-adic proof via the
first-turn unit law and the odd Lucas lemma, not Lam–Leung on power sums); the exact collisions are the **virtual pairing** family of
§391; the kernel lemma, the `18^{N/4}` term, and the "where the proof stops" paragraph built on Weyl differencing over the cube are
withdrawn. What stands of 10.7: mechanism (i) (the ramified prime collapses the minor to Pascal, `e_j(T) ≡ C(|T|, j) mod π`), the
**conjecture** as stated (it does not use the kernel), its weak form, the evidence, and the measurements of 10.4–10.6, which were computed
with the correct `e`-minors throughout. The honest "where the proof stops" is the joint note's §12.4: the correct object is the zero count
of a rank-four quadratic form in the `e`-vector on the slice, the `e`-vector is a product `Π_{y∈T}(I + yS)e_0`, and no averaging structure
on the slice is known. **The prize is not proved.**

**10.9 The conjecture in four languages, and the core property `[P]` for the identities, `[C]` for the statement.** *2026-10-19.*
Notation: `N' = 256`, window `W` of `N'/2` frequencies, `k' = N'/2`, rung `a = 2`, holes `T` with `|T| = N'/2 − 2`, `X` the slice, `Z_0`
the exact zeros, `û, ŵ ∈ Z[ζ]^{W}` the window DFT vectors of the pencil, `V_W` the window Vandermonde (rows `W`, columns `μ_{N'}`).

**(1) Linear algebra: a square determinant, Plücker against Schur.** `T` is a witness iff the `2`-plane `P = span(û, ŵ)` meets the column
span `L_T = V_W F^T` iff the square matrix `[V_T | û | ŵ]` (`N'/2` rows, `|T| + 2 = N'/2` columns) is singular. Laplace along the last two
columns and the bialternant formula give

`det[V_T | û | ŵ] = Vand(T) · Σ_{i<j∈W} (û_iŵ_j − û_jŵ_i) · (±) s_{λ(i,j)}(T) = Vand(T) · ⟨ û∧ŵ , s(T) ⟩`,

with `Vand(T) = Π_{x<y∈T}(y − x)` a product of polygon differences (deaf at every odd prime), `λ(i,j)` the partition whose staircase has
holes at the window rows `i, j`, and `s(T) = (s_{λ(i,j)}(T))_{i<j}` the **Schur bivector** of the configuration. So the obstruction is the
Plücker pairing of the pencil's frequency bivector with the configuration's Schur bivector: linear in each. For a monomial line
`û = δ_α`, `ŵ = δ_β` the sum has one term and **the minor is a single Schur function `s_{λ(α,β)}(T)`**, which is the hole-calculus form
`e_Ae_{B+1} − e_{A+1}e_B` by dual Jacobi–Trudi. The exact zeros are where the Schur function vanishes on an alphabet closed under negation
(the pairing lemma: `T = −T` makes `Λ_T` even and kills the shapes of the window's parity). *Conjecture, linear form:* the Schur vectors
`s(T) mod 𝔭` of the `h`-subsets of the polygon are in general position with respect to every decomposable functional `û∧ŵ ∈ Gr(2, W)(F_p)`:
no decomposable hyperplane contains more than `|Z_0| + |X|/p + O(√(|X|/p))` of them. For monomial lines: **`s_λ(T) mod 𝔭` is equidistributed
over `h`-subsets `T` of `μ_{N'}`, for every split prime.** In representation-theoretic words, `s_λ(T)` is the character of `GL_h` at the
diagonal element `diag(T)` of order `N'`, and the statement is that these character values, reduced modulo `p > h`, are uniform.

**(2) Lattice: a sparse cloud and the cyclotomic prime lattices.** Identify `Z[ζ_{N'}] = Z^{128}`. A prime above `p` is the index-`p`
lattice `𝔭_ω = ker(c ↦ Σ_k c_k ω^k mod p)`, one for each `ω` of order `N'` in `F_p`; its quotient is cyclic, `Z^{128}/𝔭_ω ≅ Z/p`. The cloud is
`C = {D(T) : T ∈ X ∖ Z_0} ⊂ Z^{128}`, about `2^{252}` points in a box of side `2^{117}`, density `2^{−14 700}`. The conjecture says **the cloud
is equidistributed modulo every `𝔭_ω`**. By Poisson summation this is the smallness of the cloud's Fourier transform
`Ĉ(θ) = Σ_T e(⟨D(T), θ⟩)` on average along the dual lines `{t·(1, ω, …, ω^{127})/p : t ∈ F_p^×} ⊂ (R/Z)^{128}`, which are exactly the dual
lattices of the cyclotomic primes. A *smooth* cloud of that box would equidistribute with exponentially small error, because the dual
points have most coordinates far from zero; the whole content is that the cloud is sparse and structured, and that its only structure is
the characteristic-zero one. In one phrase: **spectral flatness of the configuration cloud at the cyclotomic frequencies.**

**(3) Prime number theory: one integer and its valuations.** For a `Q`-rational pencil the family is Galois-stable and `D` equivariant, so
`𝒟 := Π_{T∈X∖Z_0} D(T)` is a **rational integer**, and for every split `p` and any `𝔭 | p`, `v_p(𝒟) = Σ_T v_𝔭(D(T)) ≥ #acc(𝔭)`, with equality
when accidents are simple. The conjecture is a statement about the factorisation of this one integer: `v_p(𝒟) ≈ |X|/p` for every split
`p`, i.e. `𝒟` has the prime-factor profile of a random integer of its size with respect to every prime in the progression `1 mod N'`; the
weak form is `v_r(𝒟) ≤ |Z_0| + 2^{126}` at the BLS12-381 scalar. Equivalently, for the finite ring `A = Π_T Z[ζ]/(D(T))`, whose zeta function
is `ζ_A(s) = Π_𝔭 (1 − N𝔭^{−s})^{−m(𝔭)}` with `m(𝔭) = #{T : 𝔭 | D(T)}`, the conjecture reads `ζ_A(s) ≈ ζ_K(s + 1)^{|X|}`, `K = Q(ζ_{N'})`: the
accident scheme has the zeta function of `|X|` random ideals. `𝒟` is the resolvent product of the Schur function over the slice; no
resultant-type formula computes it or its residue modulo `r`, because `X` is a slice and not a variety, and the mass identity
`log 𝒟 = Σ_𝔭 m(𝔭) log N𝔭` constrains only the total, not the exponent at one prime.

**(4) The core property.** All three say the same thing: **the cyclotomic Vandermonde is as generic modulo every split prime as it is
over `Z[ζ]`.** Over `Z[ζ]` the linear relations among `T`-column spans of `V_W` and a 2-plane are classified (Laurent, pairing lemma, the
repository's census). The conjecture says that modulo `𝔭` no new relations appear beyond Poisson noise. Three remarks fix its nature.
(a) It is a statement about a *specific* 2-plane, the structured pencil; for a random 2-plane it is trivial, and the maximum over
2-planes is the prize. (b) It is false over `F_{q²}` for subfield 2-planes, so it is a property of the prime field: no subfield, no
approximate subfield with respect to the polygon's bilinear conditions. (c) The ramified prime is the one place where the opposite
holds exactly: modulo `π` all relations collapse to Pascal and the structure is total. Between total structure at `2` and no structure at
`r` there is no interpolation, by independence of places. The property we are after is therefore the quantitative form of "`F_r` has no
subfield", measured by the Schur bivectors of the polygon's subsets against one decomposable functional. **The prize is not proved.**

**10.10 Eight analogies, placed `[D]`.** *2026-10-19, prompted by: Dynkin diagrams, quadrics, the crystallographic restriction, translation
of axes, elliptic curves, arithmetic dynamics, modularity, Wiles.*

- *Quadric, translation of axes.* The obstruction is the split rank-four quadric `ad = bc` in the window coordinates, the Segre image of
  `P^1 × P^1`; a point lies on it iff the window 4-vector factors as `λ ⊗ μ`, and the factorisation *is* the parameter `γ`. Completing the
  square (`±` four squares) or translating the vertex changes nothing in the count: the cone is fixed, the question is which points of
  the sparse configuration cloud fall on it. Over `F_p` the cone has `p³ + p² − p` points, density `1/p`, and the random model is just that.
- *Crystallographic restriction.* A rotation of order `N` preserves a lattice only from dimension `φ(N)`; the cyclotomic lattice
  `Z[ζ_N] ≅ Z^{φ(N)}` is the crystal of the polygon, and `φ(N)` is exactly the exponent in the deafness threshold `r^{1/φ(N)}` and the
  dimension in which the excess of 10.1 is measured. The dihedral group `I_2(2^k)` of the polygon is non-crystallographic in the plane for
  `k ≥ 3` and crystallographic in dimension `2^{k−1}`: the plane picture (chords, reflections `s ↦ c/s`, the pair plane) is the
  non-crystallographic shadow of the lattice picture, which is where heights live. Resonant primes are those whose quotient `Z/p` admits
  the rotation `ω` with a short integer relation, the lattice's failure to be "generic" modulo `p`.
- *Dynkin, McKay.* The cyclic group `μ_N` is the `Ã_{N−1}` node cycle; a configuration `T` is the representation `ρ_T = ⊕_{y∈T} χ_y`;
  `e_j(T)` is the character of `Λ^j ρ_T` at the generator and the Schur minor `s_λ(T)` the character of the Schur functor `S_λ ρ_T` there;
  the group-ring histogram of §374 is the decomposition of `S_λ ρ_T` into characters. The exact half is representation theory of a cyclic
  group over `Z[ζ]`; the fold is the restriction to the index-two subgroup. Modulo `𝔭` with `p ∤ N` the representation theory is semisimple
  and identical, so this language sees no prime.
- *Elliptic curves.* They are already present: the two-singles layer's obstruction is a biquadratic in `P^1 × P^1`, a curve of genus one
  per base, and its characteristic-zero polygon points are bounded by Beukers–Smyth and Lang (torsion points on a curve in `G_m²`), its
  modulo-`r` polygon points by Schwartz–Zippel at `4·256` per curve and by nothing better. "Points of an elliptic curve over `F_r` with both
  coordinates in a subgroup of size 256" is the per-prime question for that layer, a known hard problem (subgroup points on curves,
  Stepanov-type bounds `≪ |H|^{2/3}` only), and the group law does not help because polygon coordinates are not preserved by addition.
- *Arithmetic dynamics.* The fold is the map `x ↦ x²` on `P^1`; its preperiodic points are `0, ∞` and the roots of unity; configurations
  are finite sets of preperiodic points and the clock is the dynamics. Dynamical Manin–Mumford for this map is Lang's theorem on torsion
  points, which is the characteristic-zero half. At a prime `p ≡ 1 mod 2^{32}` the reduction of the dynamics on the 2-power torsion is
  identical to characteristic zero, so the dynamics sees no prime either.
- *Modularity, Wiles.* This names the only mechanism that gives square-root cancellation at every prime without averaging: the point count
  of a flat variety of bounded degree, controlled by Deligne, or the Fourier coefficients of a modular form, controlled by Deligne through
  modularity. Two obstructions keep it from applying. (i) The accident scheme `{(ω, T) : D_ω(T) = 0}` is a torsion, non-flat zero-dimensional
  scheme over `Z`: it has no characteristic-zero points, so its point counts over `F_p` are not Frobenius traces of any Galois representation,
  and no motive carries them. (ii) The natural flat model, pulling the slice back along the Kummer cover `z ↦ z^{(p−1)/N}` to make `μ_N` the
  image of `F_p^×`, has degree `(p − 1)/N ≈ 2^{247}`, and Deligne's error term `(d−1)^h p^{(h−1)/2}` dwarfs the main term. The only modularity in
  the problem is Kronecker–Weber: `p` splits iff `p ≡ 1 mod N`. The Frey-curve step, an object that a rich `F_r`-line would force and that a
  finiteness theorem forbids, is exactly the missing (L1), and the `F_{q²}` example shows that object would have to see primality.

Verdict: five of the eight are already inside the problem and describe its characteristic-zero half (quadric, crystal, Dynkin, elliptic
curves, dynamics); the crystallographic dimension explains the deafness exponent; modularity is the right *kind* of theorem and fails
here for a precise reason, non-flatness and degree. **The prize is not proved.**

**10.11 Do the smooth domain and the ramified prime supply the missing obstruction? `[D]`, with one lemma `[P]`.** *2026-10-19.*

**No, and the reason is a field-uniformity lemma.** Every statement derived from the polygon's combinatorics, the 2-adic arithmetic of
`Z[ζ_{2^k}]` and reduction modulo a prime ideal is the same statement at every completely split prime: the exact census, the fold
telescoping, the 2-part of every minor ideal, the deafness of arcs and cosets, the coherence of descendants (G3_Ω), the critical-level
accounting. The only place such an argument sees the particular prime is through heights, via the norm bound: an obstruction of height
below `p^{1/φ(N')}` cannot vanish modulo `𝔭`. That is a genuine `p`-dependence, and it does close the prize for large primes: at conductor
`N'` the obstructions have height below `2^{N'(N'+1)/2}`, so no accidents exist at any level once `p` exceeds the height horizon of the top
level, `p > 2^{2^{40}}` roughly (§349 applied at `N' = 2^{20}`). Between that and `2^{255}` there is nothing: at conductor 256 the threshold is
`p^{1/128} ≈ 4` against heights `2^{117}`, and the excess is conserved along the fold (10.1), so no level does better. The subfield field
`F_{q²}` is the test that the gap is real and not an artefact of technique: the polygon, its 2-adic arithmetic and the reduction map are
identical for `F_q ⊂ F_{q²}` and for `F_r`, the exact census is identical, and the true census differs by thirty rungs. Whatever
distinguishes `F_r` is invisible to the smooth domain and to the ramified prime, because both are data of `Z[ζ]`, not of the residue field,
and the two places `2` and `r` are independent (§57's splitting of finite modules; independence of places).

**What they do supply, exactly.** (i) The whole characteristic-zero half: exact zeros (pairing lemma), exact collisions (virtual pairing),
the census of every structured layer, Laurent's classification as the general statement. (ii) The reduction of the field half to the
horizon: every death level above 256 is overpaid by two and the several-minor ideals there are, at the conductor-32 model, coprime away
from 2 and from split primes at the random rate (10.4–10.6). (iii) Deafness: the atoms of conductor `≤ 16`, every polygon difference, the
Vandermonde factor of the determinant form (10.9); the `π`-part of every ideal by binomial parities. (iv) Field-free structure for the
*paired* strata: many clique certificates force a carrier line. (v) The prize for all primes above the height horizon, effectively.

**What they cannot supply.** (L1) on the pair-poor strata, and the per-prime count at the horizon, which is the same statement. Pair-poor
configurations are generic subsets of the polygon; the fold does nothing to them and the ramified prime sees them only through Pascal.
A rich `F_q`-line of `F_{q²}` is rich through exactly such configurations, and no argument that is the same over `F_q` and `F_r` can rule
them out over `F_r`. So the missing obstruction is a property of the residue field beyond its size, the no-subfield property, and it has
to enter through the one object that carries it: the reduction map `Z[ζ] → F_r` itself, that is, the lattice `𝔭_r` beyond its minimum, or
equivalently the Schur cloud's distribution modulo `𝔭_r` (10.9). Neither the clock nor the crystal contains it. **The prize is not proved.**

**10.12 Equalizers, prime fields, local rings, and the index of irregularity `[D]`.** *2026-10-19, prompted by: connected limit,
equalizer, multilimit, prime field, prime-power local ring, homotopy groups of spheres.*

*The accident as a non-liftable point.* Let `V` be the configuration scheme (the slice; finite étale over `Z[ζ, 1/2]`), and `φ, ψ: V ⇢ P^1`
the two linear-fractional maps of 10.9/§3 whose coincidence is the witness condition. The witness locus is the **equalizer** `E = Eq(φ, ψ)`,
a connected limit, and base change along `Z[ζ] → F_p` commutes with it as a scheme: `E ×_{Z[ζ]} F_p = Eq(φ̄, ψ̄)`. What does not commute is
the passage to points. Because `V` is finite étale, every `F_p`-point `T̄` of `V` lifts uniquely to a `Z_p`-point `T` (Hensel; the
Teichmüller configuration). An exact zero is a point of `E(Z_p)`. An **accident is an `F_p`-point of `E` whose unique lift to `V(Z_p)` is not
in `E(Z_p)`**: the obstruction to lifting it from `F_p` to the prime-power local ring `Z/p²` is the class of `φ(T) − ψ(T)` in `𝔭/𝔭² ≅ F_p`,
the second `𝔭`-adic digit of the minor, and it is nonzero exactly when the accident is simple. So "arithmetic transversality at `r`" (§12.4′)
has a literal meaning: the equalizer scheme meets the special fibre at `𝔭_r` only in points that are obstructed at first order, and the
prize asks that there be at most `2^{126}` of them. The census as a function on `Spec Z[ζ]` is the exact census at the generic point and
jumps up at the finitely many closed points that divide some non-exact minor; the prize asks whether `𝔭_r` is one of the jump points and
by how much. The **prime field** enters as in 10.11: `F_r` is the residue field of a closed point and admits no base change from a smaller
field, so no line over it is inherited; `F_{q²}` is not a prime field, and the lines inherited from `F_q` are the rich ones.
Categorical language fixes these definitions; it does not count points, because cardinalities of point sets are not computed by
universal properties, and multilimits (the family of equalizers indexed by pencils) add indexing, not counting.

*The calibration: the index of irregularity.* The last link leads, through the image of `J`, to Bernoulli numbers, and there the analogy is
exact in shape. The denominators of `B_{2k}/4k` are structured by von Staudt–Clausen: a prime divides them iff `(p − 1) | 2k`, a Lucas-type,
resonance-type law, which is our deterministic `2`-part and our resonant small primes. The numerators are the accidents: `p | B_{2k}` for
some `2k < p − 1` makes `p` irregular, each of the `(p − 3)/2` numbers is divisible by `p` with heuristic probability `1/p`, the expected
count per prime is `1/2`, the primes with at least one accident have density `1 − e^{−1/2} ≈ 39 %`, and the **index of irregularity**
`i(p) = #{k : p | B_{2k}}` is conjecturally Poisson(1/2). No nontrivial upper bound on `i(p)` is known; the known bounds come through
`p^{i(p)} | h^−_p` and are of order `p/4`. In our problem the family is the slice, of size about `p/8` rather than `p/2`; each member vanishes
modulo `𝔭` with heuristic probability `1/p`; the expected count is `1/8`; about `12 %` of 255-bit split primes carry an accident; and the
prize's budget `2^{126.86}` is `p^{0.497}`. **The field half of the prize is the statement that the index of irregularity of the horizon
minor at the BLS12-381 prime is at most `√p`.** For Bernoulli numbers the corresponding statement, `i(p) ≤ √p`, is open, and nothing in
Iwasawa theory, which has the strongest structure available for that family (Kummer congruences, `p`-adic `L`-functions, Ferrero–Washington),
gives it. Our family has less structure across its index than the Bernoulli family has across `k`. This is the honest calibration of the
conjecture of 10.7: it is of the same kind and the same strength as a square-root bound on the index of irregularity.

*Homotopy of spheres, the inversion.* There, the prime `2` is the hardest and the odd primes are the structured, periodic ones. Here the
ramified prime `2` is where all the structure lives and is fully computable, and the odd split primes are where the torsion is random.
The chromatic filtration by height has its counterpart in the fold tower by conductor, with the critical level playing the role of the
height at which periodic families stop and the unstructured part begins. **The prize is not proved.**

**10.13 Inductions, standing waves, and how irregularity enters `[D]`.** *2026-10-19.*

*Inductions that exist, and what each loses.* (a) On the conductor, by the fold: `B(N, r) ≤ T(N, r) + B(N/2, ⌈r/2⌉)`, exact, reduces everything
to the horizon; loses nothing but moves the whole per-prime content to the top stratum. (b) On the rung, along an exact family of
dimension `k`: one more window equation restricted to a torsion coset is a Laurent polynomial, with at most `deg` polygon zeros when
`k = 1` (field-free and sharp) and at most `deg·N^{k−1}` when `k ≥ 2` (Schwartz–Zippel); the loss `N` per dimension is the per-prime content.
(c) On the configuration size: `e(T ∪ y) = (I + yS)e(T)`, so `D(T ∪ y)` is a quadratic in the new point `y` with coefficients `D, D_1, D_2`
bilinear in `e(T)`; hence `(h+1)·#acc_{h+1} ≤ 2·#{T ∈ X_h : R(T) ≡ 0}` with `R(T) = Π_{y∈μ_N} D(T ∪ y)` the resultant against the polygon,
a form of degree `2N`. One step is the Lagrange/SZ density `2/(N − h)`; iterating multiplies the degree by `N` at each step and ends at the
resolvent product `𝒟`, i.e. at the trivial mass bound. (d) On the `𝔭`-adic digits of the minor: nothing, because the first digit is the
question and no structure orders it; at the ramified prime the first `π`-digit is Pascal and the digit expansion carries the exact half,
which is why induction on `π`-digits works there (content bound, newborn/seed induction) and is orthogonal to `𝔭`. (e) On heights: the
only induction with `p` in it, size-uniform, void below the height horizon. There is no induction whose step sees the residue field.

*Standing waves.* The characters `x ↦ x^m` are the modes of the ring; a configuration is a set of frequencies, pairing is evenness, the
fold is the octave; the key equation says the window of the mixed signal `û + γŵ` is an `h`-tone whose tones are the positions of `T`
(Prony). At the ramified prime every mode collapses to the fundamental (`ζ ≡ 1 mod π`): one standing wave, Pascal. At a split prime the
polygon is `N` distinct modes inside a medium with `p − 1` modes, and the exact zeros are the symmetry-forced degeneracies (node patterns
of the half-turn) while the accidents are **accidental degeneracies**: coincidences with no symmetry reason, the physicist's
von Neumann–Wigner crossings, generically avoided and here allowed at codimension one by the free parameter `γ`. The picture names the
two kinds of degeneracy correctly; it offers no conserved quantity over `F_p` (no Parseval, no energy), so no mechanism.

*How irregularity enters.* With `s(ũ), s(ŵ) ∈ Z[ζ]^a` the Lagrange-weighted window syndromes of the lifted pencil on a configuration,
the **cokernel module** `Coker_T = Z[ζ]^a / ⟨s(ũ), s(ŵ)⟩` has order `N(I_T)` (at `a = 2`, `Z[ζ]/(D(T))`), and an accident at `𝔭` is
`𝔭`-torsion in `Coker_T`. The census at `𝔭` is the exact census (the configurations where the module has rank) plus the number of `T`
with `Coker_T[𝔭] ≠ 0`: **irregularity enters as first-order, non-liftable torsion of an explicit family of rank-`a` cokernels indexed by
configurations.** The Kummer dictionary: `Coker_T` is the `χ`-eigenspace of the class group, `D(T)` the Bernoulli number, the identity
"order = determinant" the main conjecture, which here is a tautology. What Kummer's family has and ours lacks is `p`-adic continuity across
the index: the Kummer congruences tie `B_{2k}` for `2k ≡ 2k' mod (p − 1)` and make the irregular indices the zeros of `p`-adic analytic
functions. Our configurations have `2`-adic continuity (the fold: configurations agreeing to depth `ℓ` have minors close in `π`) and none in
`𝔭`. Two consequences. First, the class-number route is trivial in both worlds: `p^{i(p)} | h^−_p` gives `i(p) ≤ p/4`, and
`𝔭^{#acc} | |⊕_T Coker_T|` gives `#acc ≤ Σ_T log_r N(I_T)`, the mass bound. Second, Kummer's shortcut is closed to us: regularity of `p`
is checkable in time polynomial in `p` because the Bernoulli family has `p/2` members, and a regular prime has its own proof of Fermat;
"regularity of `r` for the π-pencil" would give the prize from the exact census alone, but the family has `2^{252}` members and
regularity cannot be checked. About `88 %` of 255-bit split primes are regular for the horizon minor in the random model; the prize
needs the index of irregularity at one of them to be below `√r`. **The prize is not proved.**

**10.14 Square roots `[D]`, with two exact items `[P]`.** *2026-10-19, prompted by `√1, √2, √−1, √π, √p, √r` and the geometric definition.*

*Two towers of square roots.* The polygon is the tower of square roots of `1`: `±1 = √1`, `i = √−1`, `ζ_8 = √i` with `√2 = ζ_8 + ζ_8^{−1}`,
and so on; the fold `x ↦ x²` descends it and angle bisection, the compass construction of the `2^k`-gon, ascends it. The prime `r` climbs
the same tower by square roots of *length*: at level 4 Fermat's two squares `r = a² + b²` make the Gaussian prime `a + bi` a lattice vector
of length `√r`; at level `2^k` the primes above `r` are lattice vectors of length about `r^{1/2^{k−1}}`, each level taking a square root of
the previous length (Minkowski from above, the norm from below). The polygon's points stay units at every level, the prime's factors
shrink from `√r` at level 4 to length about 4 at level 256 and to unit length by level 1024, where the prime has dissolved. The
conservation law of 10.1 is the statement that the obstructions' heights square at exactly the rate at which the prime's factors shrink,
so the two towers never cross except where heights are tiny (conductor `≤ 16`). Symmetric configurations are the exception: a union of
cosets of `μ_{2^j}` has its obstruction defined `j` levels down, where the prime is still long, which is why crystals are deaf and only
the symmetry-free, pair-poor configurations see the prime as length 4.

*The budget is the diagonal of the configuration square.* The security choice `ε = 2^{−128}` with a 255-bit field is `λ = ½ log₂|F|`, so
the budget `ε|F|` is `|F|^{1/2}` to within a bit. The horizon polygon has `n' ≈ log₂(budget) = ½ log₂|F|` points, so the horizon slice has
about `2^{2n'} ≈ |F|` configurations: **at the design point the slice has as many configurations as the field has elements**, the
budget is the square root of the slice, i.e. its diagonal, and the expected number of accidents `|X|/|F|` is of order one. A smaller `λ`
would make `|X| > |F|` with accidents growing like `|F|/2^{2λ}` but still far below the budget `|F|/2^{λ}`; a larger `λ` would make
accidents vanish faster. The prize sits exactly where the random model first predicts `O(1)` accidents, which is why neither "there are
none" nor "there are many" is available and the question is a tail bound at one sample.

*`√p` is the fold's Fourier dual, and why it does not transfer.* The Gauss sum `Σ_{x∈F_p} e(tx²/p)` has modulus exactly `√p` at every
prime: it is the exponential sum of the fold itself, and the one case of exact square-root cancellation at a specific prime. Its proof
squares the sum, polarises `x² − y² = (x − y)(x + y)`, and changes variables to the product, which is a bijection of `F_p²`. Our minor
polarises the same way, `Q(a) − Q(b) = B(a − b, a + b)` with `B` the rank-four bilinear form, but the summation domain is the slice, not
a vector space, and the map `(T, T') ↦ (Λ_T − Λ_{T'}, Λ_T + Λ_{T'})` is not a bijection onto a product. The square root transcends dimension
exactly when the domain is a product; the slice is not one. `√π` is the same mechanism over `R` (polar coordinates on the square of the
integral) and fails here for the same reason.

*The other square root of the polygon: the parity sieve `[P]`.* Besides the fold, `μ_{256}` splits as the two cosets of `μ_{128}`, and every
hole set is `T = T_0 ⊔ ζT_1` with `T_0, T_1 ⊂ μ_{128}`. Since `Λ_T(z) = Λ_{T_0}(z)·Λ_{T_1}(ζz)`, the window minor of `T` for the pencil `P = (Û, Ŵ)`
equals the window minor of the configuration `ζT_1 ⊂ ζμ_{128}` for the twisted pencil `P_{T_0} = (Λ_{T_0}Û, Λ_{T_0}Ŵ)`, whose words are the
original words multiplied by a function vanishing on a subset of the even coset. Hence the exact recursion

`census-count_{256}(P) = Σ_{T_0 ⊂ μ_{128}} census-count_{128}^{odd}(P · Λ_{T_0})`:

the horizon problem at 256 is a sum over the previous level's configurations of previous-level problems with pencils twisted by
polygon-rooted words, rank four preserved. This is the configuration-side counterpart of the polyphase descent of words, and it is the
"square root" of the problem in the literal sense that it writes a `2^{252}`-set as a `2^{124} × 2^{124}` array whose rows are level-128
problems; the budget `2^{126}` is then "at most one accident per row on average", and the π-pencil's exact census is half an accident
per row. What it does not do: the twisted pencils carry the heights of `e(T_0)`, about `2^{60}`, so the level-128 deafness threshold
`r^{1/64} ≈ 16` is as useless for them as the level-256 threshold is for the original. It may organise the exact census; it does not
produce a prime-dependent bound. **The prize is not proved.**

**10.15 One algebra, many bases: add/mult, exp/log, power/root, FFT `[D]`.** *2026-10-19.* The operations are the rungs of one ladder and
the links are group isomorphisms and basis changes: `exp/log` between the additive and multiplicative groups; power and root inside the
multiplicative group, `x ↦ x^k` being multiplication by `k` in log coordinates with kernel `μ_k` (the polygon); the DFT the change of basis
from positions to characters, whose matrix is the Vandermonde of the polygon, `exp` of a multiplication table, diagonalising the shift and
realising the CRT `C[x]/(x^n − 1) ≅ Π C[x]/(x − ζ^k)`. In the problem the web is the ring of symmetric functions: indicator (positions) →
power sums (DFT, additive over elements) → locator coefficients (Newton = `exp/log`, multiplicative over elements) → Schur functions
(Jacobi–Trudi; the `p`-to-`s` change of basis is the character table of `S_n`). The fold is one operator in every basis: `x ↦ x²`,
decimation `p_m ↦ p_{2m}`, Graeffe on `e`, the Adams operation `ψ²`, plethysm with `p_2` on Schur functions (Littlewood's 2-quotient
formula: `s_λ` vanishes on an alphabet closed under negation unless the 2-core is empty, the easy half of the pairing lemma); on
embeddings it pairs conjugates, on primes it restricts, on the Dirichlet log-vector it adds paired coordinates with the total conserved,
which is 10.1. Only one step of the web is not universal algebra: the specialisation `ζ ↦ ω`, "`exp` at `p`". Over `C` exp is compatible
with addition and the additive relations of roots of unity are the geometry of balanced polygons (exact half). Over `F_p` the additive and
multiplicative Fourier bases are mutually unbiased, the matrix between them being the Gauss sum of modulus `√p`; that is sum–product and the
core property of 10.9. In Witt coordinates an accident is a carry: the zeroth coordinate of a sum of Teichmüller lifts vanishes and the
first does not; at `2` the carries are binary (Lucas, Kummer, the lane's digit calculus), at a split prime the first carry of `[a] + [b]` is
`−Σ_{k<p}(−1)^{k−1}a^k b^{p−k}/k`, a truncated logarithm of degree `p` (Artin–Hasse), which is the Fermat form of 10.4 once more: no basis in
the web lowers the degree at which the prime lives. **The prize is not proved.**

**10.16 Symplectic form, Weil representation, and the elementary core `[D]`, with one corrected identity `[P]`.** *2026-10-19.*
The window minor is the symplectic form `ω(a, b) = a_1b_2 − a_2b_1` on `F_p²` applied to the syndrome pairs `a(T) = (L_1, L_2)(e(T))` of `u`
and `b(T) = (L_3, L_4)(e(T))` of `w`: a configuration is a witness iff the two Pauli operators `X^{a_1}Z^{a_2}`, `X^{b_1}Z^{b_2}` of one
`p`-dimensional qudit commute, iff they lie on a common Lagrangian line, and the lines are the points of `P¹(F_p)`, which index the `p + 1`
mutually unbiased bases: `γ` is an MUB label. The flow across bases is the Weil representation of `SL_2(F_p)`; its matrix coefficients are
Gauss sums; the stabiliser (Clifford, Gottesman–Knill) world is exactly the field-uniform world where everything is symplectic linear
algebra, and the polygon, a sparse multiplicative subgroup, is the non-Clifford resource.
*Corrected Fourier identity.* Because `v(T) = (L_1, …, L_4)(e(T))` is linear in `e(T)` (not in `1_T`, which was the error of ratio note §7),
Fourier on `F_p^4` is valid: with `1̂_cone = |cone|` at 0, `p(p − 1)` on the rank-one dual vectors `λ ⊗ μ ≠ 0`, `−p` elsewhere (split rank
four, Gauss sign `+1`),
`census = |X|/p + (1/p²)Σ_{λ⊗μ≠0} S(λ⊗μ) − p·Z_0' + O(|X|/p²)`, `S(λ⊗μ) = Σ_T ψ(μ_1 s_t(f_γ; T) + μ_2 s_{t+1}(f_γ; T))`, `γ = λ_2/λ_1`,
where `s_t(f; T) = [z^t](Λ_T·F̂)` is a single window syndrome of the pencil member `f_γ = u + γw` and `Z_0'` counts configurations with all
four syndromes zero. Summing over the scalar multiple of each dual vector gives back `census = Σ_γ #{T : witness at γ}`, a tautology; the
content is the localisation: the quadratic count is an average over `(γ, μ) ∈ P¹ × P¹` of **linear** zero counts, the value distribution
over the slice of one coefficient of `Λ_T·F̂`. For the simplest functional this is `#{T : e_j(T) ≡ 0 mod 𝔭}`, and for `j = 1` the subset
sums of the polygon, whose Weyl sums are products of cosines `[z^h]Π_{y∈μ_N}(1 + z·e(cω^y/p))`, large only when the dilate `c·μ_N` is
concentrated in a short arc of `Z/p`.
*The elementary core.* Over `C` roots of unity are equally spaced because `exp` makes the additive and multiplicative structures
commensurable; in `Z/p` the subgroup `μ_N` is an arithmetic progression multiplicatively and a scattered set additively. The statement under
the whole field half, in its most elementary form, is **non-concentration of every dilate of the polygon**: for all `c ≠ 0`, `c·μ_N` is not
mostly inside a short arc of `Z/p`, uniformly enough to control the cosine products at the `√p` scale. A subfield breaks it; Bourgain's
theorem gives `p^{−ε}`; the additive-energy bound of Heath-Brown–Konyagin still allows about `p/N^{3/2}` concentrating dilations. This is the
same statement as 10.9's core property and §12.4′'s transversality, now with no algebra left in front of it. **The prize is not proved.**

**10.17 The field with one element and the modular polynomial `[D]`.** *2026-10-19.* In the Kapranov–Smirnov / Connes–Consani sense
`F_{1^N} = μ_N ∪ {0}`, so the smooth domain is `F_{1^{2^k}}`, the power maps are the Frobenii of `F_1`, the fold is the absolute Frobenius
`Fr_2`, `Z[ζ_N] = F_{1^N} ⊗_{F_1} Z` is the cyclotomic cover of the curve `Spec Z` over `F_1`, totally split at `r`; `F_1`-vector spaces are
pointed finite sets, `GL_n(F_1) = S_n`, `Gr(k, n)(F_1)` is the set of `k`-subsets, so the slice is the `F_1`-Grassmannian `Gr(126, 256)(F_1)`
and the arcs' Gaussian binomials are the same Grassmannians at a root of unity. The exact half is `F_1`-geometry; the field half is a
Weil-type cancellation for the Frobenius flow at one closed point of `Spec Z`, the Deninger / Connes–Consani structure whose existence
would give the Riemann hypothesis. *Modular polynomial.* `G_m` is the Tate curve at the cusp: its `N`-torsion is the polygon, its 2-isogeny
the fold, the cyclotomic polynomial its modular polynomial; Kronecker's congruence `Φ_p ≡ (X^p − Y)(X − Y^p)` is Eichler–Shimura, and the
degeneration's price is that Frobenius at `r` is multiplication by `r ≡ 1`, trivial on the torsion, so no Galois representation and nothing
for Deligne. Gross–Zagier on singular moduli is the one per-prime factorisation theorem for a structured family: `p | N(j_1 − j_2)` iff
the two CM curves coincide modulo `p`, counted by class numbers of quaternion orders; the Arakelov shape (local intersections summed over
places equal a global height) is our mass identity, but a slice is not a moduli space and the accidents have no coincidence
interpretation that a class number counts; differences of roots of unity, the cyclotomic singular moduli, are deaf. Suggestion recorded,
not pursued: evaluation on the `N`-torsion of an elliptic curve instead of `G_m` would restore a nontrivial Frobenius; a different code.
QEC: Knill–Laflamme is the quantum form of transversality; accidents are its failures at one prime. **The prize is not proved.**

**10.18 The constant of integration `[D]`.** *2026-10-19.* The fold telescoping integrates the census from the top down to the horizon;
what it determines is the field-uniform part, and what it cannot determine is the boundary value, the single-minor count at the horizon,
which is the accident count at the prime: the constant of integration, invisible to every "derivative" (fold, 2-adic digits, Pascal
functional, identities of degree `< p − 1`), which is the field-uniformity lemma in this metaphor. The mass identity
`Σ_𝔭 #acc(𝔭) log N𝔭 = Σ_T log N(D(T))` is the definite integral over all primes (§288's average) and fixes no value at one point. The constant
is fixed only by an initial condition, an evaluation at the point: that is what (★′) was for the attack half. The safety half needs the
same kind of evaluation at `r`, and the only obstruction is that the known evaluation has `2^{252}` terms rather than a thin lattice with a
box. The search question in this form: can the horizon's constant be written as an evaluation of something thin enough to compute at `r`?
**The prize is not proved.**

**10.19 Can the horizon constant be a thin-lattice evaluation? `[D]`, no.** *2026-10-19.* A (★′)-type certificate needs the family's
values in a lattice box with `|Λ ∩ B| ≤ r` (pigeonhole) and the obstruction `Z`-linear in that encoding. The attack side had both: subset
sums are linear in the indicator with `±1` coefficients, a rank-84 ternary box of `2^{133}` points. The horizon has about `2^{246}` distinct
minor values, so counting leaves nine bits of room, but the minor is quadratic in the locator and of degree up to 126 in the indicator, not
additive over elements (`D(T ∪ y) − D(T) = y D_1 + y² D_2`); its linearisations (Schur bivector, SSYT histogram, binary expansions) have
coordinates of thousands of bits. Thinness is linearity; the constant is quadratic; this is the degree-`(p−1)` statement in lattice form.
The one thin object at the horizon: the window power sums, linear in the indicator; "no nonzero ternary vector beyond the exact ones has
all four window power sums in `𝔭_r`" is a feasible rank-256 enumeration (index `r^4` against `3^{256}`), a genuine top-level non-resonance
certificate, but the minor depends on all 126 power sums through Newton, so it bounds no accident. In discrete-log coordinates the locator
values at the polygon's nodes are subset sums of `log_g(1 + ω^m)`, thin, but the window coefficient is a 130-term sum of exponentials of
them. Per base, the two-singles obstruction is linear in fifteen monomial atoms of height one, an explicit evaluation on `65 536` points,
thin per base and void over `2^{124}` bases. A hidden additive structure of the minor over some decomposition of configurations is the
only thing that would change this answer, and the fold, the parity sieve and the log coordinates do not provide one. **The prize is not
proved.**

**10.20 Decompositions of the minor over the configuration, and the irrationality reading `[D]`.** *2026-10-19.* Subset/Möbius
(`D = Σ_{U⊆T} f(U)`, `f` supported up to size ≈126: non-additivity made precise); monomial/Kostka; one element at a time
(`D(T∪y) = D + yD_1 + y²D_2`); pairs and singles (the fold, `D = Q_B(σ)`); even and odd cosets (parity sieve); weight (histogram);
Galois; and the **node/unit expansion** `D(T) = Σ_{k,k'} c_{kk'} U_k(T)U_{k'}(T)`, `U_k(T) = Π_{j∈T}(1 + ζ^{j+k})`, a fixed linear functional
of the subset product `Π_{j∈T}Ψ(j)` in a torus of dimension `256²`, thin and linear in log coordinates, with the functional applied after
exponentiation. The last is the irrationality-native form: exact zeros are degenerate unit-equation solutions (pairwise cancellation
forced by the antipodal symmetry: the pairing lemma as the Schanuel principle), the subspace theorem, Baker (archimedean), Yu (`p`-adic)
and Leopoldt–Brumer govern exact and deep relations among the terms. An accident is a depth-one congruence, a single Witt carry, below
the floor of every irrationality theorem (which start at depth `C·log H`) and a residue count, reachable only by equidistribution, which
needs a complete family; the configurations are a sparse multiplicative subset of the torus, and the Weil/Jacobi-sum template for
"additive condition on multiplicative data" runs here over `(p−1)^{65536}` character tuples instead of a bounded number. Too shallow for
Diophantine approximation, too sparse for equidistribution: that is the precise shape of the hardness. **The prize is not proved.**

**10.21 Chromatic homotopy theory: the problem is height one at the prime 2, and étale at `r` `[D]`.** *2026-10-19, prompted by the
nLab page on chromatic homotopy theory (filtration of `p`-local stable homotopy by the height of formal groups; height 0 rational,
height 1 complex `K`-theory `KU`, `K(1)`, `E(1)`; height 2 elliptic cohomology, `tmf`; chromatic tower `L_n`, Morava stabilizer group,
Lubin–Tate theory).* The height-one formal group is the multiplicative group `Ĝ_m`, `F(x, y) = x + y + xy`; its `2`-power torsion is the
polygon tower `μ_{2^∞}`; its endomorphism `[2](x) = (1 + x)² − 1` is the fold; its automorphism group, the height-one Morava stabilizer
group `Z_2^×`, acts by `[a](x) = (1 + x)^a − 1`, the Adams operations `ψ^a`, which on the torsion are the dilations `ζ ↦ ζ^a`, i.e. the
Galois group of the cyclotomic tower and the frames of 10.11. The Lubin–Tate tower at height one is the cyclotomic tower itself:
`Z_2[ζ_{2^k}]` is the ring of the level-`2^k` Drinfeld structure on `Ĝ_m`. So the 2-adic lane, with its digits, carries, Adams-type octave laws
and Galois frames, is `K(1)`-local homotopy theory at `p = 2` written in coordinates, and the chromatic philosophy's statement that height
one is abelian and fully computable (the stabilizer is `Z_p^×`, the `K(1)`-local sphere is the fixed points of the Adams operations, its
homotopy is governed by `p`-adic `L`-functions and the image of `J`) is the statement that the exact half is complete. The denominators of
`B_{2k}/4k`, the von Staudt–Clausen structure, are the orders of the image of `J`; the numerators, the irregular primes, are the first thing
that height-one computations do not see. That is the chromatic form of 10.12's calibration: our accidents are the numerators.
At the prime `r` the chromatic picture is different in kind. The polygon is prime-to-`r` torsion, hence étale over `F_r`, with no
deformation theory and the rigid Teichmüller lift; the 2-adic `K`-theory of the field, `K_{2i−1}(F_r; Z_2) = Z_2/(r^i − 1)` by Quillen's
fibre of `ψ^r − 1`, sees `r` only through `v_2(r − 1) = 32` and `r mod 2^k`, the splitting data, which is exactly what field-uniform
methods see. The accident count lives at `r` outside every chromatic datum of the 2-adic tower. Height two would change this: with the
`N`-torsion of an elliptic curve as evaluation domain the Lubin–Tate tower becomes the modular tower, Frobenius acts nontrivially on the
torsion (Eichler–Shimura, 10.17), and Deligne's machinery applies to counts; that is a different code. For the code as posed, the
chromatic reading says: the structure is height one, the obstruction is étale, and the two do not communicate. **The prize is not proved.**

**10.22 The height-two code `[D]`.** *2026-10-19.* It exists: the ECFFT code of Ben-Sasson–Carmon–Kopparty–Levit, evaluation of
`L(k'·O)` on a cyclic 2-power subgroup `C ⊂ E(F)` (or a coset), with FRI folding along a 2-isogeny chain. Dictionary: polygon ↦ `C` or
`E[N] ≅ (Z/N)²`; fold ↦ 2-isogeny `E → E'` (not self-similar: the curve changes); Lubin–Tate tower ↦ `X_0(2^k)`; cyclotomic units ↦ Siegel /
modular units with moduli-theoretic factorisations (Kubert–Lang, Gross–Zagier); Laurent ↦ Raynaud (Manin–Mumford for abelian varieties);
crystals ↦ cosets of subgroups of `E[N]`, richer (`N + 1` cyclic subgroups of order `N`), so the attack side is stronger and the answer
point moves; cyclotomic character ↦ `GL_2(Z/N)` Frobenius with trace the Hecke eigenvalue; frames ↦ a non-abelian orbit. Gains: layer-one
atoms acquire a moduli meaning (coincidence of level structures mod `p`, counted by class numbers) and the conjugacy lever has a
non-abelian group to act with. Not gained: the field half keeps its shape (additive condition on coordinates of a sparse subgroup of
`E(F)`; Deligne controls complete sums over `E(F_p)`, not a subgroup of size `2^{20}`; Bourgain-type bounds for elliptic subgroups),
and Frobenius is trivial on the rational evaluation points as before; the non-trivial representation acts only for folded/subfield-type
codes on non-rational torsion, the elliptic analogue of folded RS, where the problem changes character (§390). Chromatic height changes
which structure is complete; it does not change where the prime hides. **The prize is not proved.**

**10.23 Wieferich primes: the prototype of a per-prime carry, and two facts about `r` `[T]`/`[D]`.** *2026-10-19.* A Wieferich prime
satisfies `2^{p−1} ≡ 1 mod p²`: the Fermat quotient `q_p(2) = (2^{p−1} − 1)/p mod p`, which is the first nontrivial Witt coordinate of the
element `2` at `p`, vanishes. It is the simplest congruence between the ramified prime `2` as an element and a split prime `p`, a depth-two
carry, heuristically of probability `1/p`, with expected count `Σ 1/p ≈ log log X`; only `1093` and `3511` are known; and the statement that
infinitely many primes are *not* Wieferich is open unconditionally (Silverman: it follows from abc). Properties on the page that are our
themes: the binary period of `1/p²` equals that of `1/p` exactly for Wieferich primes (periodicity in base 2 of an `r`-adic quantity); the
first case of Fermat (Wieferich 1909) and the double Wieferich pairs in Mihăilescu's Catalan proof. *Computed for the BLS12-381 scalar
`r`:* `r` is not Wieferich and the Fermat quotients of `2, 3, 5, 7, 11, 13` are all nonzero (full-size residues); `v_2(r − 1) = 32` and `2` is a
`2^j`-th power residue exactly for `j ≤ 4`, so `v_2(ord_r 2) = 28` and the subgroup `⟨2⟩` contains `μ_{2^{28}}`: **every point of the code's
polygon, and of every horizon polygon, is a power of `2` modulo `r`**, a sub-orbit of the binary expansion of `1/r`. Korobov's
equidistribution of the full orbit `⟨2⟩` (a complete sum, Weil-type) does not descend to a sub-orbit of index about `2^{235}`.
*Reading.* Wieferich is a depth-two carry of one element; our accidents are depth-one carries of `2^{252}` sums; both are Witt-carry events
at the prime with the random model as the only theory. Wieferich-ness of a given prime is decided by one modular exponentiation, which is
why the per-prime statement is trivial there and the asymptotic one is open; ours is the reverse, the asymptotic (average over primes)
statement is a theorem and the per-prime one is uncheckable by size. **The prize is not proved.**

**10.24 The radical, abc, Mason–Stothers, and depth `[D]`.** *2026-10-19.* The radical `rad(n)` is the product of the distinct primes
dividing `n`; `rad(N(D(T)))` is the accident spectrum of a configuration, and the prize asks whether `𝔭_r` lies in the radicals of more
than `2^{126}` of the `2^{252}` norms. The abc conjecture (`c ≤ rad(abc)^{1+ε}` for coprime `a + b = c`) and its proven function-field form,
Mason–Stothers (`deg c < deg rad(abc)` for coprime polynomials, proved with the Wronskian), both say that a sum of coprime numbers is not
*powerful*: they control primes dividing to depth `≥ 2`, and they do so because derivatives detect multiplicity. Our minor is a
Wronskian-type determinant and our accidents are depth-one, so the Wronskian mechanism is blind to them by construction; Silverman's
deduction "abc ⟹ infinitely many non-Wieferich primes" shows the direction abc can prove: that carries are *nonzero*, i.e. accidents are
simple, the opposite of what the prize needs. Buium's `p`-derivation `δ_p(x) = (x − x^p)/p` is the Fermat quotient, the first Witt carry,
the arithmetic derivative at one prime (the repository's retracted `δ_2` route was its 2-adic version); at `r` it measures whether an
accident is simple, never whether it occurs. Counting distinct prime factors gives only the mass bound (at most about `59` factors of
norm `≥ r` per norm of `2^{15 000}` bits). The radical is the right object; every known theorem about it lives at depth two. **The prize is
not proved.**

**10.25 Without the fixed prime; roots and dilation; the Jacobi-sum generators `[D]`.** *2026-10-19.* (i) *Changing the quantifier.* The
provable nearby theorem: the answer point holds for all 255-bit primes `p ≡ 1 mod 2^{20}` outside a set of relative density `≤ 2^{−129}`
(Markov on the §288-type average, expected count `1/8` against budget `2^{126}`) and outside the prime divisors of one explicit integer
(flatness of the rich-line scheme: for `p` not dividing its elimination constant, `F_p`-points of the rich locus lift to characteristic
zero and are carrier lines by Theorem R, which is (L1) over `F_p`). This is a closing proof of the almost-all-primes statement, in reach
with the flatness argument written; the prize fixed `r` to forbid the quantifier. **`[X]` 2026-10-19 (§12.4): the Markov half is §288 and stands; the
flatness half does not, so the almost-all-primes theorem covers fixed pencils only, not (L1).** (ii) *Roots and dilation.* Every prime is a dilation
`x ↦ x^p` on the roots of unity (the `F_1`-Frobenius flow); `r` fixes every root in play, so it enters only through the additive structure
of `F_r`; the roots that see `r` are the `r`-power roots (Iwasawa theory sees `r`'s own irregularity there); the bridge is the Gauss sum:
Jacobi sums of order-256 characters of `F_r^×` lie in `Z[ζ_{256}]`, factor by Stickelberger with base-`r` digit-sum exponents (Pascal at
`r`), have `r`-adic expansions by Gross–Koblitz, and **generate the primes above `r`**: `𝔭_r = (J_i : i)` for Jacobi sums whose patterns
meet in `𝔭_r`, explicit elements of height `≈ 2^{128}` computable in polynomial time. An accident is then "`D(T)` is a `Z[ζ]`-combination
of Jacobi sums of `F_r`", the only per-prime-explicit structure in the problem's own ring; how it would count is not seen. (iii) *The
dual subgroup.* `μ_N = F_r^×/H`, `H = (F_r^×)^N` of index `N`; sums over `H` have Weil cancellation (`N` Gauss sums); sums over `μ_N`
are averages of `(r−1)/N ≈ 2^{247}` Gauss sums, and the needed statement is equidistribution of Gauss-sum angles along an index-`N`
subgroup of the character group, which Katz gives for the whole group and nobody for the subgroup. Trace-formula reading: seeing one
prime is a test function at one orbit, whose spectral side needs RH-type control; Deligne for varieties, RH for `Spec Z` over `F_1`, and
nothing for a torsion scheme with no spectral side. **The prize is not proved.**

**10.26 Dirichlet series, Bohr's flow, and the regularised determinant `[D]`, with one identity `[P]`.** *2026-10-19.* Accident series
`Z(s) = Σ_T σ_{−s}(D(T)) = Σ_𝔞 m(𝔞)N𝔞^{−s}`, `m(𝔞) = #{T : 𝔞 | D(T)}`: the coefficient at a prime ideal is the per-prime accident count; two
poles, `|Z_0|·ζ_K(s)` at `s = 1` (exact zeros divide `0`) and `≈ (|X| − |Z_0|)·ζ_K(s+1)` at `s = 0` (random accidents); the census is the
residue at `1`, the accident mass the residue at `0`. Bohr mean value on a vertical line:
`lim_T (1/T)∫_0^T Z(σ + it) e^{it log p} dt = (Σ_{𝔭|p} m(𝔭)) p^{−σ}`, so the prize's quantity is the Fourier coefficient of `Z` at the single
frequency `log r`. Bohr/Kronecker: the `Q`-independence of the `log p` (unique factorisation) is the irrationality that makes the vertical
flow equidistributed and `ζ` universal; inside the family the conjugate primes share a frequency and shared factors are rational
relations. Positivity gives only `|Z(σ+it)| ≤ Z(σ)`, the mass bound; a per-prime bound needs RH-type cancellation on vertical lines for a
series that is a sum of `2^{252}` Euler products, not an Euler product. Möbius inversion on the chain of divisors of `2^{20}` is the fold
telescoping `T = B − B∘fold`; Ramanujan sums (power sums of cosets) are `μ * id`. Regularisation: `𝒟 = Π_T D(T) = exp(−Z_h'(0))` for the
height series `Z_h(s) = Σ_T N(D(T))^{−s}` is the zeta-regularised determinant of the family and `v_r(𝒟)` the accident count; the 2-adic
`Σ 2^k = −1` is the user's geometric-series thesis; the `p`-adic interpolation of the moments `M_k = Σ_T D(T)^k` (exact for small `k` by
the Pascal functional, `(p−1)`-periodic mod `p`) reads the count at `k = p − 1` and needs Mahler coefficients to order `p`: Kubota–Leopoldt's
shape with Kummer's `p/2` data replaced by `2^{252}`. **The prize is not proved.**

**10.27 The accident spectrum, measured, and its decomposition over the subfield lattice `[M]`/`[D]`.** *2026-10-19. Scripts
`accident_spectrum_c16.py` (exact, all `C(16,6) = 8008` hole sets, line `(x^{12}, x^{10})`, minor `e_3e_2 − e_4e_1`),
`accident_spectrum_c32.py` and `…_refined.py` (20 000 samples, line `(x^{20}, x^{18})`, `|T| = 14`, seed 5), primes `≤ 2·10^5`.*
The coefficient `m(𝔭)` of the accident series at every prime ideal of small norm, i.e. `#{T : p | N(D(T))}` against the random model
`(φ/f)·|X'|/p^f` for a rational prime of order `f` modulo the conductor (`φ/f` prime ideals of norm `p^f`).
*Conductor 16.* Norms average `2^{8.6}`, exact zeros 56, counts quantised in symmetry orbits of 128; the mass identity checks to 100 %
with primes `≤ 2·10^5`. The family is below the resolution of most primes: ideals of norm `p^f ≥ 625` (orders `f ≥ 4`) never divide, and
split primes above about 600 never divide either, because the odd part of a typical norm is about `2^{6.7}`. This is the deaf regime of the
deafness table seen from the spectrum: not accidents forbidden by structure, but norms too small to contain the prime.
*Conductor 32, odd norm parts 42.7 bits on average.* Split primes (`f = 1`, 1 109 primes in five dyadic bands): seen/random `0.93, 0.99,
1.02, 1.01, 1.04`. **The uniform law of 10.7 holds in every band across all split primes up to `2·10^5`.** The individual primes with
ratio `≥ 2` are the upper tail of Poisson variables of mean 2–3 over 500 primes, not resonance. Non-split primes show a systematic excess
growing with `p`: order 2, bands `1.12, 1.83, 4.85, 44.8`; order 4, `1.75`; order 8, `2.1`. *Explanation, tested.* A configuration whose
minor lies in a proper subfield `K' ⊂ K` sees a prime of `K` through the prime of `K'` below it, of norm `p^{f'}` with `f' ≤ f`, so its
accident probability is `p^{−f'}` rather than `p^{−f}`. The configurations with minor in `Q(ζ_{16})` are those invariant under
`σ_{17}` (odd part antipodally closed), `70` of `20 000` (`0.35 %`), and crediting them with the `Q(ζ_{16})` rates brings the order-2 bands
to `1.08, 1.43, 1.35, 1.52` and the order-4, order-8 bands to `1.47, 1.60`; the residual is the two other quadratic subfields (the real
subfield, for `p ≡ 31 mod 32`, and the field fixed by `σ_{−17}`, for `p ≡ 15`) and the deeper ones, not credited here. So the
"resonance" of non-split primes is Galois symmetry of configurations, and the accident series decomposes over the subfield lattice,
which is the fold tower:
`Z(s) ≈ |Z_0|·ζ_K(s) + Σ_{K'⊆K} |X_{K'}|·ζ_{K'}(s + 1)`, `X_{K'}` = configurations whose minor generates `K'`.
At a completely split prime every `ζ_{K'}` has the same local factor and the symmetric strata behave like all others: this is why the
prize prime sees the pure `1/p` law and why Galois symmetry neither helps nor hurts there. **The prize is not proved.**

**10.28 Inverse transforms of the spectra `[D]`.** *2026-10-19.* No transform carries spectra at small primes to the prize prime: the
`m(𝔭)` at different primes are independent degrees of freedom (CRT), and only a flat family with a zeta function ties its local factors
together (Lefschetz); Perron/Bohr inversion needs the series on a line of length `≈ r`, i.e. all coefficients. Two inversions that work:
(a) over the Galois group, the splitting-type dependence of `m(𝔭)` inverted against the Artin characters of `(Z/32)^×` recovers the
symmetry-type strata `|X_{K'}|` (Chebotarev direction; 10.27 by hand); at the prize prime, trivial Frobenius, it returns the total mass only;
(b) the circle method, with the small-prime densities as the singular series, predicts zero non-structured exact zeros, consistent with the
pairing lemma. The transform the question means is the multiplicative-to-additive change of basis with the Gauss-sum kernel: applied to
the four window functionals, each linear in the 256 subset-product node values `U_k(T)`, it gives the exact identity
`#acc = Σ_{(χ_k)} Π_k G(χ̄_k)·(coefficients) · [z^h]Π_j(1 + z·Π_k χ_k(1 + ω^{j+k}))` (product formula for subset products), trivial tuple = the
random model, Gauss sums fully known (modulus `√r`, Stickelberger), and the error = interference among `(r−1)^{256}` tuples: Weil's method
for diagonal equations with a bounded number of characters replaced by `r^{256}` of them, because the node values are constrained to subset
products. The sum–product wall in its final form. **The prize is not proved.**

**10.29 Investigation of the Gauss-sum transform, and the measured spectral flatness `[D]`/`[M]`.** *2026-10-19.*
*The transform written out.* Expanding the additive character of a window functional `L(T) = Σ_k a_k U_k(T)` in multiplicative characters
and using the product formula for the subset products `U_k(T)` gives `S(c) = (p−1)^{−N} Σ_{(χ_k)} Π_k G(χ_k)χ̄_k(ca_k)·e_h(Φ_χ)`, where
`Φ_χ(j) = Π_k χ̄_k(g_{j+k})` and `e_h` is the elementary symmetric function of the `N` values `Φ_χ(j)`; in discrete logs the map
`χ ↦ Φ_χ` is a circulant over `Z/(p−1)` (entries `log g_m`), and `e_h(g^x) = Σ_{|U|=h} χ_U(x)` is a sum of `|X|` characters of
`(Z/(p−1))^N`. So `S(c)` is the sum over `h`-subsets `U` of the Fourier coefficients of the Gauss-phase product at the frequencies `1_U`,
which factor as `Π_k θ̂_k(log U_k(U))`, and Fourier inversion returns `S(c) = Σ_U ψ(cL(U))`: **the transform is exact and tautological**,
a change of basis to the character group that converts the slice sum into a complete sum over `(Z/(p−1))^N` and back; Cauchy–Schwarz on
the complete sum gives `p^{N/2}√|X|`, worse than trivial. It exhibits the interference pattern; it does not bound it.
*What it encodes, measured.* The Fourier form of the conjecture (10.9) is the flatness of `S(t) = Σ_T ψ(tD(T)/p)` over `t`. Conductor 32,
40 000 sampled configurations, twelve split primes from `97` to `131 009` (`weyl_flatness_c32.py`, seed 9): mean of `|S(t)|²/n` over
`t ≠ 0` between `0.88` and `1.07`; fraction of `t` with `|S(t)|² > 3n` between `0.035` and `0.083` against `e^{−3} = 0.050`; `max_t |S(t)|²/n`
between `5.3` and `11.6` against `ln p` between `4.6` and `11.8` (the extreme-value prediction for `p` independent exponential
variables); the mass at zero `436, 212, 157, 113, 38, 22, 12, 8, 1, 0, 0, 0` against `n/p = 412, 207, 156, 89, 35, 20, 10, 4.9, 2.5,
1.2, 0.6, 0.3`. **The value distribution of the minor modulo every split prime tested is spectrally flat at the sample level: not only is
the mass at zero at the random rate, every Fourier mode of the histogram is at the noise level.** Caveat: a sample of `4·10^4` cannot
see structure below `2^{−15}` of the family; the exact family at conductor 32 has `4.7·10^8` members and the exact zeros and virtual
pairings are at `10^{−5}`, invisible here, but they are known and small. *Reading.* The strongest form of the random model now measured:
the cloud `{D(T)}` is equidistributed modulo `𝔭` in the full Fourier sense, which is exactly what the conjecture asserts at `r`, and the
Gauss-sum transform is the identity that would have to be estimated to prove it. **The prize is not proved.**

**10.30 The coprime side, and the dependence on the prime's size `[D]`.** *2026-10-19.* `r − 1 = 2^{32}·m'`, `F_r^× = μ_{2^{32}} × H'`
with `H'` of odd order `m' ≈ 2^{223}`: the polygon is the 2-part, `H'` its coprime. Complete sums over `H'` are averages of `2^{32}` Gauss
sums and cancel to `√r` (Weil); sums over the polygon are averages of `2^{223}` and cancel only conjecturally: the odd side is tame, the
2-side sparse. Symmetry: odd dilations act on the 2-part as its Galois group; the 2-dilation acts on the odd part as an automorphism, so on
an odd-order evaluation set the fold is a shift (the capacity regime of §390) while on the polygon it is 2-to-1 (pairing, twists, structured
attacks). Exact form: Jacobi sums of 2-power order, Stickelberger exponents = carries of 2-adic addition of character indices, Gauss's
congruence `J(χ^a,χ^b) ≡ −C(a'+b', a') mod 𝔭`, `a' = a(r−1)/N`: Pascal mod `r` at rows `≈ r` equals Pascal mod `N`. (The 381-bit base prime
`q` of BLS12-381 plays no role in the code beyond `r | q⁴ − q² + 1`.) *Size dependence.* Per-prime statistics are universal (Poisson, mean
`|X|/p`, flat spectrum) from ten-bit primes up to the height horizon; the structured census is prime-independent; the answer point is not:
budget `|F|·2^{−128}` against the π-pencil's `2^{125.09}` and the proven `2^{126.64}` gives margins `−`, `0.9`, `1.74`, `2.9` bits at `253, 254,
254.86, 256` bits (a 253-bit prime is attacked at `8193`), and at 300 bits the horizon moves to the 256-gon, rung `4096`, a new instance.
`8193` and `128` are what 255 bits and 128-bit security produce, not universal constants. **The prize is not proved.**

**10.31 Intuition for the proof `[D]`.** *2026-10-19.* Cannot be: field-uniform (`F_{q²}`), size-only, a depth tool (Baker, abc,
Wronskian, `p`-derivation: carries of depth `≥ 2`), Weil over the polygon (`p^{0.03}`, Kummer degree `2^{247}`), a change of basis (the
Gauss transform is tautological), or the prime–coprime split: summing the Gauss expansion over the odd characters collapses by
orthogonality to the sum over the 2-Sylow `μ_{2^{32}}`, so the tame odd side and the sparse 2-side are Pontryagin duals and the symmetry
swaps the wall with itself. Must contain: either an exact per-prime identity through an object computable at `r` (closes like (★′); needs
the minor linear in a sub-255-bit encoding, which it is not) or a square-root equidistribution principle for sparse multiplicative
subgroups of a prime field (closes like Deligne; needs an exponent-two sum–product theorem against the current `6/5`). Belief: true,
because every measurable prime shows pure noise (flat spectrum, `1/N𝔭` per ideal, coprime several-minor ideals, non-split deviations
explained by Galois symmetry), and failure at `r` would mean `2^{126}` configurations aligning on one quadric at one prime for no algebraic
reason. Where to look: the Jacobi sums of 2-power order (Stickelberger: `r`-adic valuations are 2-adic carries) and the power residue
symbols of the polygon sums `1 + ω^m`, the 2-adic shadow of `r`, a `2^{20}`-entry table computable in polynomial time; a dependence of
the accidents on `r` only through that table would make the field half a checkable condition. No derivation; the Pontryagin collapse is
the warning. One line: the exact half is the arithmetic of the clock and is finished; the field half is the first digit of a sum of units
at one prime; the proof will be a theorem about prime fields with the prize as its first application. **The prize is not proved.**

**10.32 How `π` appears in the Gaussian integral, transported `[D]`.** *2026-10-19.* (i) *Square and rotate:* `|Σψ(x²)|² = p` by
polarisation and product coordinates on `F_p²`; the minor polarises (`D(A∪B) − D(A∪C) = (e(B)−e(C))ᵀM_A(e(B)+e(C))` with `A = T∩T'`) but
`(B, C) ↦ (e(B) ∓ e(C))` is not onto a product: no Fubini on the slice. (ii) *`√π = Γ(½)` and duplication:* by Gross–Koblitz the Gauss sums
of 2-power order are the `r`-adic Gamma function at dyadic rationals, `G(χ_{b/2^k}) ≐ −π_r^{(r−1)b/2^k} Γ_r(b/2^k)`, `π_r^{r−1} = −r`
Dwork's `2πi`; the fold on characters `χ ↦ χ²` is Hasse–Davenport for `m = 2`, `G(χ²) = χ(4)G(χ)G(χρ)/G(ρ)`, i.e. Legendre's duplication
formula with the quadratic Gauss sum `G(ρ) = √(±r)` in place of `√π`. The Jacobi-sum generators of `𝔭_r` (10.25) are this Gamma tower.
All explicit, per prime, on the tame side. (iii) *Self-duality:* the Gaussian is the vacuum of the oscillator representation and the Gauss
sum its matrix coefficient; the polygon's `π` is its Gauss period `η_a = Σ_{x∈μ_N}ψ(ax)`, of degree `m' ≈ 2^{223}`, minimal polynomial with
the cyclotomic numbers of order `m'` (the additive table of the polygon's cosets) as coefficients; `r`-adically an exact near-unit (the
odd-order Gauss sums averaging to it have valuations `i·2^{32}/(r−1)`, minimum attained once; the period's norm is divisible by `r` exactly
once); archimedean size = the sparse-subgroup conjecture; the product formula constrains only the product over all `m'` conjugate periods.
`π` needs the whole field's product structure and self-duality; the fold's `√π` is the quadratic Gauss sum on the character side.
**The prize is not proved.**

**10.33 Representations and corollaries of the conjecture `[D]`.** *2026-10-19.* Equivalent forms at a prime: Poisson / second moment;
Fourier flatness of `S(t)` (= equidistribution of the cloud mod `𝔭_ω`); `v_p(𝒟) ≈ |X|/p`, Euler factor `(1 − p^{−s})^{−128(|Z_0|+O(1))}`,
Bohr coefficient at `log p`; Schur/Brauer uniformity; Schubert depth; equalizer non-liftable points `O(1)`; unit equation in `𝔭` for `O(1)`
configurations; subset products on the cone at the random rate; **new:** linear-recurrence form (minimal recurrences of pencil members
splitting over the polygon mod `r` as often as over `C`), matrix-pencil form (Kronecker kernel polynomial `Λ(γ, z)` polygon-split for
`|Z_0| + O(1)` values of `γ`), interpolant form (leading coefficients of Lagrange interpolants at polygon nodes vanish mod `𝔭` at the
random rate), **MacWilliams form** (`Σ_γ L(γ) = (r/|C^⊥|)Σ_{c'∈C^⊥∩w^⊥} ψ(⟨u, c'⟩)K_{≤n−k−a}(wt c')`, a Krawtchouk-weighted character sum
over the dual subcode: structured part + square-root noise), quantitative richness form (§358 made quantitative mod `𝔭` for one
polynomial), hash form (collision- and zero-flat), decidable form (a finite `Prop` over `2^{252}` configurations: proof vs evaluation).
Corollaries: the answer point at BLS12-381; the same answer point at every 255-bit split prime with `≥ 0.3` bits of margin (function of
the bit length alone); FRI saves three queries over capacity at 256-bit fields (§387); BN254's answer point at 8194 given the realised
attack at 8193; index of irregularity `≤ ≈ 5` at every 255-bit prime, 88 % regular; (L1) at `r` for lines with integer lifts; the exceptional
set at `r` is algebraic; list sizes of the augmented codes `C_w` at `δ*` are the characteristic-zero list + `O(1)`; `𝒟` has a random prime
profile across split primes. Worth developing: the MacWilliams form (dual side, linear space, Krawtchouk control), the linear-recurrence
form (linear-complexity literature), the irregularity corollary (sharpest falsifiable statement). **The prize is not proved.**

**10.34 Geometric versions of the conjecture, in words `[D]`.** *2026-10-19.* (1) *Galaxy and shadow:* the `2^{252}` minors are points of
`Z^{128}` in a box of side `2^{117}`, with a pile of `2^{124}` exact zeros at the origin; a prime above `r` is a direction `v_ω` with a ruler of
period `r`; reduction mod `𝔭` is the shadow on a circle of circumference `r`; the accident count is the shadow mass at the marked point;
the conjecture is flatness of the shadow of a sparse algebraic point set along that direction (a smooth cloud is flat by Poisson
summation; sparseness is the whole difficulty); the 128 primes above `r` are Galois-related directions with equal marked-point mass.
(2) *Scrambled necklace:* on `Z/r` multiplication by `ω` is a scrambling permutation and the polygon is one periodic orbit of length 256;
only the half-turn `x ↦ −x` survives as geometry, hence the exact zeros are the reflection-symmetric configurations and the ramified prime
is the only visible structure; the fold is the parabola map. (3) *Two dials:* each configuration has a `u`-reading and a `w`-reading on
`P¹(F_r)`; witnesses lie on the diagonal of the dial-by-dial torus; structured configurations lie along it in torsion-coset curves, the
rest is a uniform mist crossing the diagonal at density `1/r`; the diagonal is the Segre cone `ad = bc`. One sentence: the configuration
galaxy casts a flat shadow on the circle of circumference `r` along every Vandermonde direction, pile plus a handful of strays.

**10.35 The three query counts `[D]`.** *2026-10-19.* Rate `½`, 128-bit soundness, `q ≈ 128/(−log₂(1 − δ))`: capacity `½` → 128 queries
(the practitioners' conjecture, refuted at BLS12-381 by the closed attack half: error `2^{−124.9}` at rung 8192); answer point
`½ − 8193/2^{20}` → 131 (sufficiency needs the safety conjecture); Johnson `1 − √½` → 256 (proven). Unconditional: the capacity-based
counts are 3 queries short (a theorem, certificate (★′)); the proven sufficiency is Johnson, 125 queries above the answer point. The
conjecture is worth about 125 queries of proof; "+3" is the price of the true answer point over the ideal, from the attack side, not a
proven sufficiency. A deployment keeping rung 8192 can honestly claim about 125 bits. (Poisson enumerations pending for §10.36.)

**10.36 `π`, `e`, `i`: the shadow as a function on Hecke's torus `[D]`.** *2026-10-19.* `F_r = Z[i]/(a+bi)` is the tilted square torus of side
`√r` with `i_r` its 90° rotation; `F_r = Z[ζ_{256}]/𝔭` is the 128-torus on which the 256-gon acts by lattice rotations (10.10). Poisson
summation on `Z[ζ_{2^k}]` is self-dual up to the different, a power of `π = 1 − ζ`: the Gaussian's self-duality survives up to the ramified
prime; `𝔭^* = (𝔭̄·𝔇)^{−1}`; the theta series has level a power of 2. For `α` of norm `r` in `K ⊗ R`, `L_α = αZ[ζ]`, the smoothed shadow
`N_f(α) = Σ_T Σ_{v∈L_α} f(D(T) − v) = (1/r)Σ_{w∈L_α^*} f̂(w)Ĉ(w)` is a smooth function on the torus of shapes (norm-`r` elements modulo
units), equal to the accident count at generators of primes. Hecke (1920): primes equidistribute on this torus (non-vanishing of Hecke
`L`-functions on `Re s = 1`). Hence the prime-average of the accident count is `∫N_f` = the random model (§288 via Hecke), and the per-prime
statement is `N_f` at one point; expanding in Hecke characters, the Fourier coefficients are the **Hecke moments of the cloud**
`Σ_T λ(D(T))`, products of powers of arguments and magnitudes of the minors across embeddings; the conjecture is their vanishing up to
`|λ| ≈ r`. Low Hecke moments are archimedean, computable (Pascal functional) and small by the CLT; resolution `2^{−247}` on the torus needs
`|λ| ≈ r`, beyond any CLT: the Bohr-coefficient wall of 10.26 with the primes placed by Hecke instead of Chebotarev. **The prize is not
proved.** (Poisson enumerations pending for §10.37.)

**10.38 Duality on the cyclotomic torus around 2 `[P]` (elementary facts), `[D]` (reading).** *2026-10-19.* At a 2-power conductor the
Hermitian trace form is diagonal on `{ζ^j : j < N/2}` with norms `N/2`: `Z[ζ_{2^k}] ≅ √(2^{k−1})·Z^{2^{k−1}}`, a cube; the polygon acts as the
signed cyclic shift of the axes. Different `𝔇 = (2^{k−1}) = (π)^{(k−1)N/2}`, discriminant `2^{(k−1)2^{k−1}}`, dual lattice the cube shrunk by
`2^{k−1}`: unimodular at every prime but 2; theta series `θ_3(2^{k−1}τ)^{2^{k−1}}` of level `2^{k+1}`, Fricke involution = the duality, the
level tower = the fold. Complex conjugation is the reflection `ζ ↦ ζ^{−1}`; `𝔭^∨ = (𝔭̄𝔇)^{−1} = 2^{−(k−1)}r^{−1}Π_{𝔮≠𝔭̄}𝔮`: at `r` the duality
swaps conjugate frames (`𝔭 ≠ 𝔭̄` since `r ≡ 1 mod 4`); at 2, `(π̄) = (π)` and the duality is a fixed point reducing to the scaling by
`2^{k−1}`. The shadow direction of a frame is its CRT idempotent `g_𝔭 = Σ_{j<N/2}(ω̃ζ^{−1})^j`, `red_𝔭(x) ≡ (2/N)Tr(x g_𝔭)`, vanishing at every
other prime above `r` and equal to `N/2` at its own; mod `π` it is `−2/(ω̃ − 1)` and its `π`-adic digits are the binary digits of the integer
lift `ω̃`, the 2-adic shadow of `r` (10.31) in simplest form. Reading: the exact half is the degenerate duality at 2, the field half the
non-degenerate swap of frames at `r`. **The prize is not proved.** (§10.37 reserved for the Poisson enumerations.)

**10.39 The glued object: the coset theta function of the prime `[D]`, with exact identities `[P]`.** *2026-10-19.*
`Θ_{C,𝔭}(τ) = Σ_T θ_{𝔭+D(T)}(τ) = Σ_{c∈F_r} n(c)θ_{𝔭+c}(τ)`, a vector-valued modular form of weight 64 for the Weil representation on the
discriminant form `𝔭^∨/𝔭`, level `2^{k+1}r`: the shadow histogram is its coefficient vector. Constant term at `∞` = `n(0)` = the accident
count (only the zero coset has the zero vector). The `r`-part of the discriminant form is the hyperbolic plane `(Z/r)²`, histogram on an
isotropic line, Weyl sums on the dual line; the Weil matrices reaching the zero coset from the cusps `a/r` are Gauss-sum-weighted
quadratic phases, so the constant term at `a/r` is `W(a) = Σ_T e(aD̄(T)²/r)` up to a Gauss sum; at the cusps `a/2^j` the matrices are
2-adic Gauss sums with digit structure. **The non-degenerate duality is the finite Fourier transform on the hyperbolic `r`-plane, located at
the cusps `a/r`; the degenerate one at the cusps `a/2^j`.** Cusp forms have no constant term, so `n(0)` is the Eisenstein constant term,
reconstructed from all cusps: `n(0) = (1/r)Σ_a W(a) = |X|/r + (1/r)Σ_{a≠0}W(a)`, i.e. `#{c : c² = 0} = [c = 0]`: the gluing is exact and is
orthogonality with quadratic phases. Deligne's Ramanujan–Petersson bound controls the cuspidal coefficients at `q^n`, `n ≥ 1` (near-accidents:
minors congruent mod `𝔭` to short lattice vectors of norm `2n`) by `n^{31.5+ε}‖Θ_cusp‖`, per prime, but `‖Θ_cusp‖ ≈ √(Σ n(c)²) ≈ √|X|` by
sparseness and the constant term is not a cusp coefficient. Tate's thesis is the adelic gluing (ε-factor at 2 with digit structure, Euler
factors at the split primes, Gamma and `π` at ∞) and needs a complete sum over `K`; the cloud is finite, so the coset theta is the right
object. **The prize is not proved.** (§10.37 reserved for the Poisson enumerations.)

**10.40 The gas in statistical mechanics `[D]`.** *2026-10-19.* Microstates = configurations; energy `H(T)` = number of window conditions
not identically satisfied in characteristic zero (accidents needed); Boltzmann weight `r^{−H} = e^{−βH}` with `β = ln r`: the field size is
the inverse temperature. Partition function = random model: `Z(β) = Σ_E g(E)r^{−E} = |Z_0| + |X|/r + …`; ground states = exact witnesses
(torsion cosets), degeneracy = structured census; first excitation = the horizon slice; the gas = pair-poor states, frozen out 2:1. Free
energy of the first excitation `F_1 = log₂|X| − log₂ r ≈ −3` bits: the prize sits at the freezing point; small fields (`log q < n/a`) are the
high-temperature covering phase, the height horizon the fully frozen phase. Liouville: the fold preserves obstruction phase-space volume
(10.1), so `|X|/r` is fold-invariant. Disorder = the prime (couplings `ω^j mod r`); annealed average over primes = §288 / Hecke on the
torus of frames, a theorem; quenched value at `r` = the prize; **the conjecture is self-averaging at one disorder sample**, which statistical
mechanics proves only as concentration over the ensemble in the thermodynamic limit; resonant primes = Griffiths regions (seen only at
small primes, via Galois symmetry), `F_{q²}` = a glassy sample excluded from prime fields. Ideal gas: residues in `r` boxes, `⟨n_0⟩ = |X|/r`,
`Var = mean` (Poisson, being measured in §10.37); interactions = collisions beyond the exact ones; maximal entropy of the shadow histogram
= flat Weyl spectrum (10.29, equipartition). Large deviations: layers are Sanov classes in the pair-density order parameter, each with its
zero-energy manifold (Laurent) and its energy-one remainder; the census is the fold telescoping as a sum over classes. **The prize is not
proved.**

**10.37 The index of irregularity, measured exactly in the Poisson regime `[M]`.** *2026-10-19. Rust enumerator
`notes/o026_scripts/fold_clock_20261018/irreg/acc_count_c32.rs` (all `471 435 600` hole sets of size 14 of `μ_{32}`, line `(x^{20}, x^{18})`,
minor `e_3e_2 − e_4e_1`, one prime ideal per prime, rotation-canonical masks); results `poisson_mean10.txt` (100 split primes in
`[4.70·10^7, 4.703·10^7]`), `poisson_mean1.txt` (200 primes in `[4.7·10^8, 6·10^8]`, still running at the time of writing; analyse it with
the same two Python snippets as the first file).* Sanity: at `p ≈ 10^5` the exact counts minus the `11 440` antipodal unions are `0.90` and
`0.97` of `|X'|/p`. **At the 100 primes near `4.7·10^7`:** the accidental counts are exactly `0` (74 primes), `32` (22 primes) and `64`
(4 primes); mean `9.60` against the random `10.03`, variance `297 ≈ 32 × mean`. The quantisation is the rotation group: `D(cT) = c^{deg}D(T)`,
so accidents come in rotation orbits of 32 configurations, and **at the level of orbits the law is Poisson to the last digit**: mean
`0.300` against `0.313`, variance `0.290` against `0.313`, histogram `74 / 22 / 4 / 0` against `73.1 / 22.9 / 3.6 / 0.4`. Consequences:
(i) the index of irregularity is `|rotation group| × Poisson(|X'|/(|rot|·p))`; at the prize the group has order 256 and the mean is
`2^{252}/(256·2^{255}) = 2^{−11}`, so the horizon minor has no accident at all at a fraction `1 − 2^{−11}` of 255-bit primes and exactly
`256` at most of the rest; (ii) the dispersion index `≈ |rot|` is the signature to look for in any future per-prime data; (iii) the exact
zeros have orbits of size 16 (invariant under the half-turn), `11 440 = 715 × 16`. The conjecture of 10.7 should be read at the orbit level.

*Addendum (mean one, run finished 2026-10-19).* `poisson_mean1.txt`: 200 split primes in `[4.7·10^8, 6·10^8]`, `|X'|/p ≈ 1.00` per
configuration, i.e. `λ = 0.0313` per rotation orbit. Every excess count is again a multiple of 32: histogram of orbit counts `191 / 9 / 0`
against Poisson `193.8 / 6.1 / 0.1` (nine singletons against an expected `6.3 ± 2.5`), observed orbit mean `0.045`, variance `0.043`.
Same law, one decade further down. `[M]`

## 11. Handoff: insights, intuitions, ideas, advice (written 2026-10-19 on the user's request, before context runs out)

**What this note set is.** Three discussion notes written over 2026-10-18/19 (`FOLD_CLOCK_FRAMING`, `PER_PRIME_PASCAL_FOLD`,
`RATIO_FUNCTION`), nine scratch scripts under `notes/o026_scripts/fold_clock_20261018/` (Python: ideal mass, odd factors, resonance
rate, accident spectra at 16 and 32, Weyl flatness; Rust: exact orbit-level accident counts), none committed, no banked result. Every
section ends with "the prize is not proved" because it is not. The retractions are inside the text with `[X]` as the conventions require
(10.8 and ratio note §8 are the important ones: the syndromes carry Lagrange weights, the minor is quadratic in the locator, not in the
indicator).

**The shape of the problem, in one paragraph.** The exact half is the arithmetic of the ramified prime 2 and is finished in the
repository: pairing lemma, Laurent, fold telescoping, structured census at `2^{125.09}` against the budget `2^{126.86}`, attack half closed by
(★′). The field half is one statement, the accident count of the horizon minor at the BLS12-381 prime, equivalently the first `𝔭`-adic
digit of `2^{252}` sums of cyclotomic units, equivalently the shadow of the configuration galaxy on the circle of circumference `r`
(10.34), equivalently the Eisenstein constant term of a coset theta function (10.39), equivalently the quenched value of a partition
function at one disorder sample (10.40). The conjecture (10.7, orbit-level per 10.37) says it is Poisson with mean `|X|/p` at every split
prime; it is measured to be exactly that at every prime where it can be measured, including the Poisson regime itself (10.37), with flat
Weyl spectra (10.29) and the non-split deviations explained by Galois symmetry (10.27).

**No-gos established here (each with its reason, so nobody repeats them).** Field-uniformity (10.11): anything proved from the
polygon, `Z[ζ]` and reduction holds over `F_{q²}` where the statement is false, so the proof must use primality. Size-only methods (per-prime
note §0.2): same example. Depth tools (10.24): abc, Baker, Wronskians, `p`-derivations see powers, accidents are depth one. Weil over the
polygon (10.10): degree `2^{247}`. Change of basis (10.29): the Gauss-sum transform is exact and tautological. Prime–coprime split (10.31):
Pontryagin duality swaps the sparse 2-Sylow with the tame odd characters. Thin lattices (10.19): the minor is not linear in any encoding
below 255 bits. MacWilliams (10.33 → continue): reduces by inclusion–exclusion to the primal witness count and is worse conditioned.
Moment interpolation: trivial Kummer congruences for a finite family. Theta modularity and Ramanujan (10.39): the accident count is a
constant term, cusp forms have none, and the Petersson norm of the cusp part is `√|X|`. Conservation of excess (10.1): heights fail at
every level equally.

**What I believe and why.** Safety at 8193 holds at BLS12-381. Failure would need `2^{126}` configurations to align on one rank-four
quadric at one prime for no algebraic reason, while every measurable prime shows pure noise down to the orbit-level Poisson law. The
correct theorem is about prime fields, not codes: square-root non-concentration of a sparse multiplicative subgroup under every dilation,
or equivalently vanishing of the Hecke moments of the configuration cloud up to `|λ| ≈ r` (10.36). It is the same statement as the index of
irregularity being below `√p` for Bernoulli numbers (10.12), which is open, and the family here has less structure across its index.

**The three directions worth real effort, in order.**
1. *The almost-all-primes theorem* (10.25(i)): Markov on the §288 average plus flatness of the rich-line scheme outside the prime
   divisors of one integer. Everything needed exists; it closes the nearby statement with explicit exceptional density `2^{−129}` and is the
   first thing to write if the fixed prime is negotiable. **`[X]` 2026-10-19: written as §12; the flatness part fails (§12.4), so it is
   not a closing proof even at a random prime.**
2. *The Jacobi-sum generators of `𝔭_r`* (10.25(ii), 10.32): compute a few Gauss sums of 2-power order of `F_r` by Gross–Koblitz, confirm their
   Stickelberger patterns meet in one prime, and have the explicit generators in hand; the 2-adic shadow of `r`, the `2^{20}`-entry table of
   power residue symbols of `1 + ω^m`, is the only polynomial-time per-prime object in the problem's own ring (10.31). No counting use is
   known; it is where a certificate would have to come from.
3. *The height-two code* (10.22): ECFFT-style evaluation on elliptic torsion restores a nontrivial Frobenius and moduli-theoretic atoms;
   a different code, but the one place where Deligne-type counting could enter at all.

**Advice to the next session.** Do not look for a per-prime bound at the horizon with ensemble methods; every one of them returns the
mean. Test any proposed proof against `F_{q²}` first: if it goes through there it is wrong. Read the conjecture at the orbit level and
expect the dispersion index to equal the rotation order. If a computation is wanted, the Rust enumerator gives exact orbit counts at
conductor 32 in seconds per prime and extends to conductor 64 with `u64` masks and canonical forms; the Poisson regime at conductor 64
needs primes near `C(64,30)/64 ≈ 2^{55}`, feasible with `u128` arithmetic. Keep the three notes as discussion, not as banked results: they
contain exact small facts (conservation of excess, the determinant form `Vand(T)·⟨û∧ŵ, s(T)⟩`, the parity sieve, the idempotent `g_𝔭`, the
Gamma-tower identification, the orbit-level Poisson law) and a large number of correctly placed negative results, and nothing that moves
the scoreboard. **The prize is not proved.**

## 12. Proof attempt on the conjecture, 2026-10-19 (on the request "prove the conjecture")

**12.0 Verdict.** The conjecture of 10.7 at one prime, and in particular at the BLS12-381 scalar `r`, is not proved here, and I see no
method, in this repository or in the literature I know, that reaches it; the reasons are the no-gos of §11 and the two new ones below
(12.4, 12.5). What is proved is the conjecture **averaged over the admissible primes**, with explicit constants (12.2, a restatement of
framework §288 at the orbit level); what is identified is the exact arithmetic content of the sharp conjecture on average (12.3, a
Mertens law for the prime factors of the minors, measured to hold), and the exact reason the averaged theorem does not close the prize
even if the prime is negotiable (12.4). **The prize is not proved.**

**12.1 The objects.** `N = 256`, `X = {T ⊂ μ_N : |T| = 126}`, `log₂|X| = 251.63`; `D(T) ∈ Z[ζ_N]` the horizon window minor of a fixed
pencil defined over `Z[ζ_N]` (the monomial and torus pencils of the structured census are such); `Z_0 = {D = 0}` the antipodal unions
(pairing lemma, `[P]`); for `T ∉ Z_0`, `D(T) ≠ 0`. Galois acts by rotation, `σ_u D(T) = D(uT)`, so for a prime `p ≡ 1 mod N` all `h = 128`
degree-one ideals above `p` have the same accident count `acc(p) := #{T : D(T) ∈ 𝔭}`, and `acc_exc(p) := acc(p) − |Z_0|`. The code needs
`p ≡ 1 mod 2^{20}`; the admissible window `W = [2^{252}, 2^{256})` holds `2^{229.43}` such primes (Dirichlet). Height: each conjugate of
`D(T)` is at most `2·C(126,63)²`, so `log₂ N(D(T)) ≤ 128·(1 + 2 log₂ C(126,63)) = 31 407 < 2^{14.94}` bits for every `T`.

**12.2 Theorem (the conjecture on average over the admissible primes) `[P]`.** For every fixed pencil over `Z[ζ_N]`,

`Σ_{p ∈ W} acc_exc(p) = (1/128) Σ_{T ∉ Z_0} #{𝔭 : N𝔭 ∈ W, 𝔭 | D(T)} ≤ (1/128) Σ_{T ∉ Z_0} log₂ N(D(T)) / 252 ≤ 2^{251.59}`,

so the **average** of `acc_exc(p)` over the admissible primes is at most `2^{22.2}`, and by Markov the fraction of admissible primes with
`acc_exc(p) ≥ 2^{126}` (the weak form of 10.7, the room the chain has at the horizon) is at most `2^{−103.8}`. Over all monomial pencils
(`< 2^{40}` of them) at once the exceptional fraction is below `2^{−63}`. *Proof.* A nonzero algebraic integer is divisible by at most
`log₂ N / log₂ N𝔭_{min}` prime ideals of norm in `W`; sum over `T`, divide by the Galois multiplicity `128`, divide by `|W|`. ∎
This is framework §288 with the hole-set count `C(256,126)` in place of `2^{256}` and the orbit reading of 10.37 (accidents come in
rotation orbits of 256; the bound is on orbits times 256, which changes nothing). Its content is the Euclidean budget of the minors, useless
at one prime (10.1, conservation of excess), made useful by the quantifier: the budget is a density statement about primes.

**12.3 The sharp conjecture on average is a Mertens law for the minors `[D]`, measured `[M]`.** Summing 10.7 over `𝔭 ∈ W` gives the
statement `Σ_{T} #{𝔭 ∈ W : 𝔭 | D(T)} = |X| · Σ_{𝔭 ∈ W} 1/N𝔭 · (1 + o(1))`: *the prime-ideal divisors of the family `{D(T)}` in a window
are distributed as those of random algebraic integers*, `Σ_{N𝔭 ≤ x} 1/N𝔭 ≈ ln ln x` per `T` (Mertens over degree-one primes). The
theorem of 12.2 bounds the left side by the total mass `Σ_T log₂ N(D(T))`, i.e. by *all* prime factors of the minors, where the sharp
statement needs only the window's share, `|W|`-th of a `ln ln`. The loss at the prize is `2^{14.9}` bits of mass against about `4` bits
in the window, a factor `2^{12}`, on top of the Markov factor `2^{126−(−3)}`; neither matters for the weak form, both forbid the sharp one.
*Measured at conductor 32* (`notes/o026_scripts/fold_clock_20261018/mass_window_c32.py`, 300 random non-exact hole sets, exact norms,
full factorisation): mean `log₂ N(D(T)) = 45.2` bits (min 13.7, max 67.6) against the trivial bound `256`; mean `v_2 = 2.1`, so the 2-part is
negligible and the mass is odd; `1.99` distinct split prime factors per `T` against `0.04` non-split (degree-two ideals cost `1/p²`);
and the window counts of split prime-ideal divisors per `T` follow Mertens `ln(ln B / ln A)` in every window:

| window | observed per `T` | Mertens |
|---|---|---|
| `[97, 2^{12})` | 0.660 | 0.598 |
| `[2^{12}, 2^{16})` | 0.260 | 0.288 |
| `[2^{16}, 2^{20})` | 0.203 | 0.223 |
| `[2^{20}, 2^{24})` | 0.163 | 0.182 |
| `[2^{24}, 2^{30})` | 0.203 | 0.223 |

So the averaged sharp conjecture is true at the model for every window up to `2^{30}`, as the per-prime Poisson data (10.37) already
implied; the mass bound of 12.2 exceeds the truth by `45/(log₂ P · ln(ln B/ln A))`, between `8` and `65` at these windows. **Why this
cannot be proved:** the window share of the mass is the statement that `D(T)` has no bias toward or away from the window's primes, which is
the per-prime statement again, averaged; the large sieve, the one tool that bounds `Σ_{𝔭 ≤ Q} Σ_t |Σ_T e(t D(T)/𝔭)|²` without knowing
the factorisations, needs the integers in a box of volume below `Q²` and the minors live in a box of `2^{15 000}`: it is the thin-lattice
no-go of 10.19 in analytic form (no encoding of `D(T)` linear in fewer than 255 bits), and the exceptional-prime density it would give is
`2^{15 000 − 512}`, i.e. none.

**12.4 Why the averaged theorem does not close the prize even if the prime is negotiable `[D]`, with one retraction `[X]`.** The
theorem is a statement about a *fixed* minor family, i.e. about the bad parameters on a fixed structured line. The field half also needs
(L1): a line over `F_p` with more than `2^{126}` bad parameters is a carrier. 10.25(i) proposed to get (L1) at almost all primes by flatness
of the rich-line scheme `Rich` (`F_p`-points lift for `p` outside the divisors of one integer `M`). That is not in reach, for a reason
the field-uniformity lemma (10.11, per-prime note §0.2) makes exact: for every admissible prime `q` below `2^{127.96}`, the subfield lines
over `F_{q²}` are rich non-carrier `F̄_q`-points of `Rich`, so every such `q` divides `M`; `M` therefore has at least `2^{101}` prime factors
and more than `2^{108}` bits, and nothing bounds it from above below the elimination constant of a scheme with `2^{2^{20}}` defining
conditions. The count of exceptional 255-bit primes, `log₂ M / 252`, is uncontrolled; the generic flatness that holds "for all but finitely
many primes" holds with a finite set that provably contains every admissible prime below `2^{128}`. So: `[X]` the sentence "in reach with
the flatness argument written" of 10.25(i), and direction 1 of §11 insofar as it promised a closing proof at a random prime. What the
random-prime quantifier buys is exactly §288(ii): the structured census, with its horizon accidents, is safe at all but a `2^{−63}` fraction
of admissible primes; (L1), the higher one-class levels (two-minor gcd, framework §288(i) and 10.4), and layers three and up are untouched,
because none of them is a statement about a fixed integer. A random prime removes one of the four open pieces; it does not remove the one
that cannot be field-free.

**12.5 The single prime: the exact wall, restated once `[D]`.** At `r` the conjecture says the set `A = {T : D(T) ∈ 𝔭_r}` has at most
`|Z_0| + 256` elements (orbit-level Poisson with mean `2^{−11}`). `A` is the zero set in the cube `X` of one quadratic function of the
locator coefficients reduced mod `𝔭_r`. Every provable statement about `A` is Galois- and fold-equivariant and therefore holds verbatim
for the ideal `𝔭_q ⊂ Z[ζ]` of a 127-bit prime `q`, where `|A|` is about `|X|/q = 2^{124}` and the statement must say so; a proof must
therefore use that `r` is prime, and the only per-prime objects in the problem's own ring are the Jacobi-sum generators of `𝔭_r`
(10.25(ii)). The second moment over primes, `Σ_p acc_exc(p)²`, is `Σ_{T,T'} #{𝔭 | gcd(D(T), D(T'))}`, the ideal gcd of two values of the
minor, which is the (F)-wall of §288(i) in another place: the conservation of excess holds for moments over primes as it does for levels.
The degree-`(p−1)` identity `acc = |X| − Σ_T D(T)^{p−1} mod p` is exact and blind below degree `p − 1` (per-prime note §3). I leave the
conjecture as stated, `[C]`, with the averaged form `[P]` and the Mertens form `[M]`.

**12.6 What I would do with more time, in order.** (1) Write 12.2 as a short banked result with a harness that recomputes the
conductor-32 mass table and the Markov constants (minutes), since it is the only field-half statement of the campaign that is a theorem
with the prize's numbers in it, and it is the robustness statement of the attack half for free. (2) Compute the Jacobi sums of order 256 of
`F_r` by Gross–Koblitz and check whether the horizon minors of the structured pencils reduce to short combinations of them; it is the one
computation that sees `r` and has not been done. (3) Stop looking for the sharp law at one prime; it is the index of irregularity of a
family with no Kummer structure, and the Bernoulli case is open with far more structure. **The prize is not proved.**

## 13. The Jacobi sums of order 256 of `F_r`, by Gross–Koblitz and by Stickelberger, 2026-10-19 (on the request "compute the order-256 Jacobi sums of `F_r` by Gross–Koblitz")

*Scripts `notes/o026_scripts/fold_clock_20261018/jacobi/jacobi_tower.py` (calibration at `p = 7681`, `12289`; the diagonal sum at `r`)
and `jacobi_table.py` (the complete table at every level `4, 8, …, 256`; validated at `7681`; results for `r` in `jacobi_table_r.json`,
`jacobi_r_N256.txt`, log `jacobi_table_r.log`). Conventions: `w` a primitive 256th root of unity in `F_r`, `χ(x) = ζ^e` where
`x^{(r−1)/256} = w^e`, `𝔭 = 𝔭_1 = (r, ζ − w)`, `𝔭_t = (r, ζ − w^t)`; `J(a, b) = Σ_{x ≠ 0,1} χ^a(x) χ^b(1 − x) ∈ Z[ζ_256]`, in the basis
`ζ^0, …, ζ^{127}`, `ζ^{128} = −1`. Every computed sum is certified in the ring by `J·J̄ = r` and lies in the correct Stickelberger ideal,
which determines it up to a root of unity; the root of unity is not pinned (see 13.4).*

**13.1 What Gross–Koblitz says here `[P]`, and what it computes `[D]`.** With the Teichmüller character `ω_T` of `F_r`, `χ = ω_T^{(r−1)/256}`;
for `0 ≤ a' < r − 1` the Gauss sum is `g(ω_T^{−a'}) = −π^{a'} Γ_r(a'/(r−1))`, `π^{r−1} = −r`, `Γ_r` Morita's `r`-adic Gamma function, and the
Jacobi sum of two such characters with `a' + b' < r − 1` is

`J = −Γ_r(a'/(r−1)) Γ_r(b'/(r−1)) / Γ_r((a'+b')/(r−1))` in `Z_r`, embedded by `ζ ↦ ω_T(w)`;

for `a' + b' ≥ r − 1` the same with a factor `−π^{r−1} = r`, i.e. `J ∈ 𝔭`. The first `r`-adic digit is elementary: `J mod 𝔭_t =
Σ_x x^{A}(1−x)^{B}` with `A = ⟨ta/256⟩(r−1)`, `B = ⟨tb/256⟩(r−1)`, which is `0` when `A + B < r − 1` (Stickelberger: `J ∈ 𝔭_t` exactly for
`⟨ta/256⟩ + ⟨tb/256⟩ < 1` in this convention) and `−(−1)^A C(B, r−1−A)` otherwise. *Checked at `p = 7681`, `N = 256`, `J(χ,χ)`:* the direct
sum agrees with the Stickelberger support, with the binomial digit, and with `−Γ_p(a/(p−1))²/Γ_p(2a/(p−1)) mod p` at all 64 conjugates
where the digit is nonzero. **What this computes at `r`: nothing.** `Γ_r(j/256) mod r` is `(n−1)!` for `n ≡ j/256 mod r`, an integer of
size `r·j/256`; a factorial of `2^{255}` terms modulo `r` costs `2^{128}` operations by the fastest known method (Bostan–Gaudry–Schost /
Costa–Gerbicz–Harvey, `O(√r)`), and the second digit costs the same again. Gross–Koblitz is an identity between two objects that are both
uncomputable at this size; it gives the Jacobi sums as *`r`-adic numbers*, which is the wrong representation for a 255-bit prime. The
object that is computable is the Jacobi sum as an *element of `Z[ζ_256]`*, 128 integers of 128 bits, from which the `r`-adic expansion
follows by evaluation (`ζ ↦ ω_T(w)` mod `r^k`), so the Gamma values at the dyadic rationals `j/256` mod `r^k` come out as a corollary
(13.3), not as an input.

**13.2 How they were computed `[T]`.** Stickelberger gives the ideal `(J(a,b)) = Π_{t ∈ S} 𝔭_t`, `S` half of `(Z/256)^×`, and `J J̄ = r`
forces `|σ_t(J)|² = r` at every embedding. In the coefficient coordinates the ideal `I = (J) = J·Z[ζ]` is a rotated copy of `√r·Z^{128}`
(the power basis of a 2-power cyclotomic ring is orthogonal in the canonical embedding, 10.38), so `J` and its `256` associates `±ζ^m J` are
the shortest vectors of `I`, of coefficient norm `√r`, with the next layer `√2` longer, and *any* vector of `I` of coefficient norm exactly
`√r` is an associate of `J` (AM–GM over the embeddings). The computation is therefore the recovery of the hidden orthogonal basis of a
rotated cube, `Z^n`-LIP in dimension `n = 128`. LLL finds it through order `128` (`n ≤ 64`) and fails at order `256` even at `p = 7681`;
the failure is the dimension, not the prime. Two reductions make it feasible:

(i) *The duplication fold.* The Hasse–Davenport product formula at `m = 2`, `g(χ) g(χψ) = χ̄(4) g(χ²) g(ψ)` (`ψ` quadratic), gives for
`σ: ζ ↦ −ζ`, which is `χ ↦ χψ` on characters, the exact identities

`σ(J(χ,χ))·J(χ,χ) = χ̄(16)·r`, and in general `σ(J(χ,χ^i))·J(χ,χ^i) = K_i` with
`K_i = χ̄(4)^{i+1} r J(χ², χ^{2i}) / J(χ^{i+1}, χ^{i+1})` (`i` odd), `K_i = χ(4)^i J(χ², χ^{2i}) J(χ^i, χ^i)` (`i` even),

all of order `128` (checked against direct sums at `7681`; the `i = 1` case was checked at `7681` and `12289`). Hence `J` is fixed by the
`Q`-linear involution `τ(x) = (K_i/r)·σ(x̄)`, whose fixed lattice in `Z[ζ_256]` has rank `64`, and inside it the Stickelberger congruences
cut out exactly `J·O_{K'}`, `K'` the fixed field of `σ∘conj` (`ζ ↦ −ζ^{−1}`), a rotated copy of `√r·(Z ⊕ √2 Z^{63})` whose unique shortest
vectors are `±J`. For `i = 1`, `K_1` is a root of unity times `r`, `τ` is a signed permutation of the monomials, the fixed lattice has an
explicit orthogonal basis, and LLL finds `J(χ,χ)` at `r` in 41 s (`jacobi_r_N256.txt`). For general `i` the basis is dense and LLL returns
vectors `60` times too long; reducing in coefficient coordinates with BKZ (fplll, block 10–30) and peeling the norm-`2r` vectors (they are
exactly the `±J(ζ^m ± ζ^{−m})`) recovers `J` at every entry.
(ii) *Galois and the row.* `J(χ^a, χ^b) = σ_a J(χ, χ^{b/a})` for `a` odd, and lives one level down for `a, b` even; so the table at order
`N` is the row `J(χ, χ^i)`, `i = 1..N−2`, with `J(χ,χ^i) = χ(−1) J(χ, χ^{−1−i})` halving it (`χ(−1) = 1` at `r`, since `2^{32} | r − 1`).
The recursion over the tower `2 → 4 → … → 256` was validated at `p = 7681` on 128 random entries of the order-256 table against direct
sums (128/128 agree up to a root of unity, 447 s), and is complete at `r` (`jacobi_table_r.json`, `jacobi_table_r.log`): every row entry `J(χ_N, χ_N^i)`, `1 ≤ i ≤ N − 2`, at every level
`N = 4, 8, …, 256` (`2 + 6 + 14 + 30 + 62 + 126 + 254 = 494` entries), each certified `J·J̄ = r` in `Z[ζ_N]`, total 14 100 s. **The complete
table of Jacobi sums of 2-power order up to 256 of the BLS12-381 scalar field is on disk**, each entry up to a root of unity, with the
diagonal at order 256 pinned exactly (30.1).

**13.3 Exact facts at `r` `[T]`.** `ind(2) ≡ 80 mod 256` (so `2` is a 16th but not a 32nd power, as 10.23 found, and `χ(16) = ζ^{64} = i`
in the convention above); `χ(−1) = 1`; the duplication constant `χ̄(16)` has square `−1`, so `J(χ,χ)` and `σ(J(χ,χ)) = J(χψ,χψ)` satisfy
`J(χψ,χψ) = −i·J̄(χ,χ)` up to the convention's sign: at `r` the fold maps the diagonal Jacobi sum to its own conjugate. Consequences:
`g(χ)^{256} = −Π_{j=0}^{7} J(χ^{2^j}, χ^{2^j})^{2^{7−j}}` is a product of the diagonal sums of the tower, so the 256th power of the Gauss sum
of order 256 of `F_r` is explicit in `Z[ζ_256]`; the Stickelberger element is realised by explicit generators `J(χ,χ^i)` of the ideals
`Π_{t∈S_i} 𝔭_t`, products of 64 of the 128 primes above `r`, and `𝔭_r` itself is the gcd of the ideals of any two sums whose supports meet
in `{1}`; and the `r`-adic Gamma values `Γ_r(j/256) mod r^k`, for every `j`, follow from the table by evaluation (Gross–Koblitz read
backwards), with the first digits the binomials of 13.1. The 2-adic shadow of `r` of 10.25(ii) is now a finite object on disk.

**13.4 What is not pinned, and what they are good for `[D]`.** The root of unity: `J·J̄ = r` and the ideal determine `J` up to `μ_{512}`;
the identities of 13.2 pin each entry to `±` given the lower level, and the sign needs `J mod (1 − ζ)^{129}`, i.e. the exact 2-adic
normalisation of 2-power Jacobi sums, which I have not written down; the table is consistent up to one root of unity per entry, and the
`r`-adic digits of 13.3 inherit that ambiguity. *Use.* An accident `D(T) ∈ 𝔭_r` is now `D(T) ∈ (J_S) + (J_{S'})` for any two supports with
`S ∩ S' = {1}`, a membership statement in an explicit lattice of rank 128 with a known short basis; whether the horizon minors of the
structured pencils are *short* combinations of the Jacobi sums is a closest-vector question that can be asked and was not before. I see no
counting use: the Jacobi sums describe `𝔭_r` perfectly and say nothing about which of the `2^{252}` configurations land in it, which is
the whole conjecture. **The prize is not proved.**

## 14. Elliptic surfaces, Shioda–Tate, Artin–Tate: the analogy placed `[D]`, 2026-10-19 (on the question "translate elliptic curves into elliptic surfaces, Shioda–Tate, BSD/Artin–Tate over function fields")

**14.1 The dictionary, as far as it goes.** A line `ℓ = {u + t w}` is a `P^1`-family over the parameter `t`; the bad parameters are the
`F_r`-points of a fibration over `P^1_{F_r}`, and the natural function field is `F_r(t)`. Over `F_q(t)` an elliptic surface `E → P^1` has
Shioda–Tate, `ρ(E) = 2 + Σ_v (m_v − 1) + rank E(F_q(t))`: the Néron–Severi rank is the geometric part (`2` plus the reducible fibres) plus
the Mordell–Weil rank; and Artin–Tate: the Tate conjecture for `E` is BSD for `E/F_q(t)`, with `|Br(E)| = |Ш|` entering the leading term of
the zeta function. In the prize's language the structured census is the Néron–Severi part: sections that exist geometrically, in
characteristic zero, by Laurent (10.11), counted by the fold telescoping; the accidents are the arithmetic part, sections that exist only
over the one finite field, which is where `Br`/`Ш` sits; and "the accident count is a constant term of a theta function" (10.39) is the
same shape as "`|Ш|` is a factor of `L^*(E,1)`". The analogy is faithful at the level of *where* the two halves live.

**14.2 Why it does not transfer `[D]`, three reasons, each a fence.** (i) *No group law.* The witness conditions are determinantal, the
rank-four quadric `L_1L_4 − L_2L_3` in the Plücker coordinates of the line (10.16), not an abelian fibration; Shioda–Tate needs the Néron
model and the height pairing, Artin–Tate needs `H²` of a surface with the Tate conjecture, and a zero-dimensional condition over `P^1` of
degree `2^{252}` has neither. (ii) *Field-uniformity.* Artin–Tate, BSD over function fields, Tate's conjecture, Lang–Weil, and every
cohomological count hold for every finite field, in particular for `F_{q²}` with `q ≈ 2^{127.5}`, where the prize statement is false (per-prime
note §0.2). A proof routed through them would prove the false statement unless the surface itself were built from `r` (a Frobenius of
degree `r`, an Artin–Schreier cover `y^r − y`), in which case its degree is `r` and the counts are void. This is the test of 10.11 and it
fails here as it fails for Weil over the polygon (10.10). (iii) *No spectral side.* The accident set is a 0-dimensional scheme of degree
`2^{252}` (10.25(iii)); surfaces have a spectral side (eigenvalues of Frobenius on `H²`) because their points are organised by a
two-dimensional geometry of small degree; the configurations are organised by a cube, whose "cohomology" is the Walsh spectrum, and that
spectrum is flat (10.29). Entropy forbids a small-degree surface through the configurations: one parameter per base.

**14.3 What does transfer `[D]`.** Two things, neither of them the field half. (a) *A second derivation of the exact half.* The Tate
conjecture for the surfaces that *do* appear (the torus-structured carriers are rational curves on a surface of small degree over `Z[ζ]`)
computes the Néron–Severi rank as a Lefschetz number, `ρ = ` multiplicity of the eigenvalue `q` of Frobenius on `H²`; this would re-derive
the structured census as a geometric invariant, uniform in the field, which is exactly the half that is already done. (b) *The height-two
code* (10.22). On the ECFFT code the evaluation domain is `E[2^k](F_r)` and the fold is a 2-isogeny; the lines become sections of line
bundles on `E`, the witness configurations effective divisors in a linear system, and the ambient object is genuinely an elliptic surface
(the isogeny tower over the modular curve, or `E × P^1`). There, and only there, Shioda–Tate counts the structured sections and Artin–Tate
is the shape of the arithmetic part; but the arithmetic part is still a 0-dimensional count at one prime and 14.2(ii) applies verbatim.

**14.4 What will close the prize, in my judgement `[D]`.** Not this, and not any theorem that is uniform in the finite field. The one
statement that separates `F_r` from `F_{q²}` is that the polygon `μ_{2^{20}}` is not contained in a proper subfield, which is the
sum–product phenomenon of Bourgain–Katz–Tao: the prize's field half is a square-root-cancellation statement for the values of a
four-term sparse polynomial on a multiplicative subgroup of size `2^{20} ≈ r^{0.08}` of `F_r^×` (10.7), and the known technology gives
savings `r^{−ε}` where `r^{−1/2}` is needed. So the honest answer is: a breakthrough on exponential sums over small multiplicative subgroups
of prime fields at the square-root level, which is a different problem from the one the prize names and is open in that community; or a
structural miracle at `r` (the accident set at `𝔭_r` empty for an algebraic reason, which 13.4 now allows one to test on the structured
pencils with the explicit generators); or a change of the quantifier (§12.2, which the prize forbids) or of the code (height two, which is a
different prize). I would spend effort in that order: the membership test of 13.4 is cheap and decisive one way; the exponential-sum
problem is where the mathematics is; the rest is reformulation. **The prize is not proved.**

## 15. The Archimedean spiral and Green–Tao, placed `[D]`, 2026-10-19 (on the question "what about Archimedean spiral? Green–Tao theorem?")

**15.1 Spirals.** The fold trajectory of a configuration is a spiral in the plane (angle, log height): the angle of each polygon point
doubles and, by conservation of excess (10.1), the log height of the minor doubles too, so angle and log radius grow together, a
*logarithmic* spiral `r = e^{θ/c}`. An *Archimedean* spiral `r = aθ` has radius linear in angle: it is the picture of the additive clock,
rungs `a = 1, 2, 3, …` in which the budget grows by a constant `255` bits per step while the entropy grows by `252` (10.1), and its
intersections with a fixed ray are arithmetic progressions, the levels at which the same angle class returns. The two spirals are the two
halves of the problem: the logarithmic one is the exact half (multiplicative, conserved, field-free), the Archimedean one is the
accounting of cost against entropy that fixes the critical level. The prime-rich curves of the Ulam and Sacks spirals (quadratic
polynomials with many prime values) have an exact analogue here, and it is already measured: the Galois-symmetric subfamilies of
configurations are the "diagonals" with excess accidents at the non-split primes (10.27), structure producing an algebraic reason for
divisibility, while at the split primes there is no diagonal: the conjecture of 10.7 is the statement that the split-prime spiral has
no Ulam lines beyond the exact zeros. The sunflower (Vogel) spiral `n ↦ (√n, 2π n φ)` is Weyl equidistribution of an irrational rotation,
and its finite-field shadow is the object of 10.34: the points `ω^j / r mod 1` of the polygon on the circle of circumference `r`. Their
equidistribution with square-root discrepancy is Gauss (Weil) for the whole group `F_r^×` and is the content of the next paragraph for the
subgroup.

**15.2 Green–Tao, three readings.** (i) *Transference and Gowers norms.* Green–Tao prove that a dense subset of a pseudorandom set
inherits the linear patterns of a dense set, with errors `o(1)` relative to the pattern count, through the generalized von Neumann
theorem and the inverse theorems for the `U^k` norms. The prize's field half is the count of one quadratic pattern, `D(T) ≡ 0`, inside a
set that is dense in the cube (every hole set) but sparse and zero-dimensional in the ambient space of locators, and the required error is
`2^{−126}` relative, square-root in the prime, not `o(1)`: the wrong regime by an exponential margin. The Weyl differencing of 10.7 is the
`U^2` step of this theory and it stops exactly where the theory stops, at absolute values. (ii) *The finite-field polynomial theory.* In
"The distribution of polynomials over finite fields" (Green–Tao 2009; Kaufman–Lovett) a polynomial phase of degree `d` on `F_p^n` has bias
`p^{−c·rank}`; a quadratic form of rank `k` has bias exactly `p^{−k/2}`. The horizon minor is the rank-four quadric `L_1L_4 − L_2L_3`
(10.16), so with *free* variables its bias is `p^{−2}` and its zero count is `|space|/p` to square-root accuracy: this is where the random
model's prediction comes from, and it is a theorem for free variables. The whole difficulty is that the variables are not free: they
are the locator coefficients of a hole set, a zero-dimensional image of the cube, and the bias theory has no version for a polynomial
restricted to a finite set of large degree. (iii) *The W-trick.* Green–Tao make the primes pseudorandom by removing the biases at small
primes. The problem's own W-trick is the exact half: the ramified prime 2 produces all the algebraic biases (antipodal unions, coset
collisions, Lucas/Pascal structure), the pairing lemma removes them exactly, and the measured residue is pseudorandom at every split prime
down to the orbit-level Poisson law (10.37). The analogy is faithful and it says what the campaign found: after the W-trick there is
nothing left to remove, and the remaining statement is pseudorandomness itself, which Green–Tao assume (through the majorant) rather than
prove.

**15.3 The theorem that uses primality, named `[D]`.** The one result in this circle that sees the difference between `F_r` and `F_{q²}` is
Bourgain–Glibichuk–Konyagin (2006): for a multiplicative subgroup `H ⊂ F_p^×` with `|H| > p^{ε}`, `max_{a ≠ 0} |Σ_{x ∈ H} e(ax/p)| <
|H| p^{−δ(ε)}`, proved by sum–product, and false in `F_{q²}` for a subgroup inside the subfield (the sum is `|H|` for `a` orthogonal to
`F_q`). This is the field-uniformity test of 10.11 passed by a theorem. The polygon is `H = μ_{2^{20}}`, `|H| = r^{0.078}`, so BGK applies and
gives a nontrivial but tiny saving `r^{−δ}`, `δ` of the order of `ε²`. The field half, in its Weyl form (10.7), is the same kind of
statement one level up: square-root cancellation, saving `|H|^{−1/2}`-type rather than `r^{−δ}`, for the values of a four-term polynomial
`Σ c_m x^{e_m}` on `H`, uniformly enough in `c` to control a sum over `2^{252}` configurations. So the prize's field half is a quantitative
sharpening of Bourgain–Glibichuk–Konyagin from `p^{−δ}` to the square root for a subgroup of size `p^{0.08}`, and that is the precise name
of the open problem it reduces to; the exponential-sum community has that question open for `|H| < p^{1/2}` in general (for `|H| > p^{1/2}`
Weil-type bounds give the square root). This refines 14.4: the "breakthrough on exponential sums over small multiplicative subgroups" is
BGK at square-root strength, and the Archimedean spiral of 15.1 is its picture, the shadow `ω^j/r` winding around the circle `2^{20}`
times with no short interval overloaded. **The prize is not proved.**

## 16. The patterns observed, and the framing they suggest `[D]`, 2026-10-19 (on the question "what patterns did you observe that can help frame and prove the conjecture?")

**16.1 Patterns, sorted by what they are.** *Exact (usable in a proof).* (a) Rotation quantisation: `D(cT) = c^{deg} D(T)`, so accidents
come in full rotation orbits and exact zeros in half-orbits; the unit of counting is the orbit and the Poisson parameter is
`|X|/(|rot|·p)` (10.37). (b) Only symmetry forces divisibility: every measured excess over the random count sits at non-split primes and
is carried by configurations fixed by the decomposition group (10.27); at split primes, where the decomposition group is trivial, there is
no excess at any prime measured, resonant ones included (10.6: rate `16n/p` at `w_min = 3`). (c) The per-prime content is concentrated in
one principal ideal per configuration: ideals of two or more minors are coprime away from 2 in 1 240 samples (10.4), so above the horizon
the question is coprimality, not divisibility. (d) The ramified prime is deterministic and small: `v_2` of the norm averages `2.1` bits
(12.3), and all 2-adic structure is removed exactly by the pairing lemma. (e) The fold acts on the per-prime objects by conjugation: the
duplication identity `σ(J)·J = χ̄(16) r` makes `J(χψ,χψ) = −i·J̄(χ,χ)` at `r` (13.3), and the ideal lattices are rotated cubes (13.2).
(f) The degree-`(p−1)` identity and the Pascal functional are blind below degree `p − 1` (per-prime note §3).
*Random-model signatures (true, but they say that, not why).* (g) Poisson with dispersion one at the orbit level at means `10, 1, 0.3,
0.03`: no correlation between orbits at a fixed prime. (h) Mertens law across windows of primes (12.3): no correlation between primes for
a fixed configuration. (i) Flat Weyl spectra, mean `|S|²/n ≈ 1`, maximum `≈ ln p` (10.29). (j) Archimedean size: the norm is `45` bits
against the height bound `256`, each conjugate the size of a random sum of unit vectors (12.3): the minors look random at the infinite
places as well as the finite ones. (k) The accident array `A(T, 𝔭) = [D(T) ∈ 𝔭]` is, in every moment measured, an independent
`Bernoulli(1/N𝔭)` array modulo the exact symmetries of (a), (b).

**16.2 The framing the patterns suggest.** The random-model signatures all say one thing: *the symmetry group of the problem (rotation,
Galois decomposition groups, the antipodal involution) is the complete source of correlation in the accident array.* The exact facts say
the symmetries are classified: the pairing lemma for antipodal unions, the coset swaps for collisions, the decomposition group for
non-split excess. So the conjecture is an **inverse theorem**: *if the accident count at `𝔭` exceeds the exact count by more than the
random fluctuation, the accident set contains a large structured family, and the only structures are the symmetries listed, or a subfield.*
The subfield clause is forced by the one place where the random model is known to fail: the subfield lines over `F_{q²}` (per-prime note
§0.2), which are rich "for counting reasons" with no geometric structure. In the conductor-32 model this failure is visible and already
explained: the degree-two primes are the model's `F_{q²}`, and their excess is exactly the Frobenius-fixed configurations (10.27). This is
the same shape as the sum–product inverse theorems (Bourgain–Katz–Tao: a set with small sum set and product set is close to a subfield),
and it is the shape of the only theorem that passes the field-uniformity test (BGK, 15.3), whose structured conclusion is a subfield and
whose hypothesis is primality. In this framing the field half reads: **`F_r` has no proper subfield containing the polygon, and the
geometric symmetries are exhausted by the exact half, so there is nothing for an excess to be made of.**

**16.3 The proof shape this gives, and where it stops.** (1) Classify the structured accident families: done for the symmetry types, and
the subfield type is the content of 10.11. (2) Prove the inverse theorem: many accidents at `𝔭` ⇒ a structured family of comparable
size inside the accident set. (3) Show no structured family lives at a split prime of a prime field: symmetric families give accidents only
at primes with nontrivial decomposition group, and there is no subfield. Steps (1) and (3) are available. Step (2) is the whole problem: an
inverse theorem for one quadratic pattern on the cube image at relative density `2^{−126}`, i.e. at square-root strength in `p`. The
inverse theorems that exist (Gowers–Green–Tao for linear patterns in the dense regime; Bourgain–Katz–Tao and BGK at `p^{−δ}`) are of the
right shape and the wrong strength. The patterns therefore frame the conjecture correctly and do not shorten the proof: they locate it as
the square-root form of the sum–product inverse theorem for the subgroup `μ_{2^{20}}` of `F_r^×`. Two cheap tests remain that could change
this: the closest-vector test of 13.4 (are the structured pencils' minors short combinations of the Jacobi sums, which would be a hidden
symmetry at `r`), and an exhaustive decomposition, at the degree-two primes of conductor 32, of the excess into Frobenius-fixed
configurations with nothing left over, which would confirm that the subfield clause is the only non-geometric structure. **The prize is
not proved.**

**16.4 The two tests, run `[T]`/`[X]`.** *(a) The closest-vector test of 13.4 is withdrawn `[X]`.* The prime `𝔭_r = (r, ζ − w)` has index `r`
in `Z^{128}`, so its first minimum is tiny: LLL finds a vector of coefficient norm² `1226` (norm `2^{5.1}`, against the Gaussian heuristic
`2^{3.4}`), with the next five at `1278 … 1476`. The horizon minors have conjugates of about `2^{120}` and the Jacobi sums have coefficient
norm `√r = 2^{127.4}`: the Jacobi sums are not short vectors of `𝔭_r` at all (they are the shortest vectors of the 64-fold product ideals,
where LLL stops at `166·r` against the true `r`, the LIP wall of 13.2), and every element of `𝔭_r` is a `Z[ζ]`-combination of them with
coefficients of size `|D|/√r < 1`. "Short combination of Jacobi sums" has no content; the accident condition is membership of a vector
of length `2^{120}` in a lattice whose short vectors have length `2^{5}`, which is the random model's `1/r` and nothing more. The explicit
generators describe the prime perfectly and are blind to which minors it contains, as 13.4 feared.

## 17. Divisibility, primality, quadratic and quasi-criteria: what each could give `[D]`, 2026-10-19 (on the question "any ideas on divisibility / primality / quadratic (mod 4) / quasi / other criterion that could help the proof?")

**17.1 Power-residue refinement of the accident (quadratic, quartic, …, 16th) `[D]`, measured below.** The accident is the event
`D(T) ∈ 𝔭`; the natural refinement is the class of `D(T)` in `F_r^×/(F_r^×)^{2^k}`, i.e. the power-residue symbol `(D(T)/𝔭)_{2^k}`. Rotation
`T ↦ T + c` multiplies the minor by `ω^{5c}`, so within an orbit the class shifts by `5c(p−1)/2^{k+1}`; at primes `p ≡ 1 mod 2^{k+5}` the shift
vanishes and the class is an orbit invariant, which makes the tally an honest test. Random model: the `2^k` classes are equally
populated to `√` accuracy. A bias would be a structure of a new kind (a quadratic character of the configuration), and the quadratic
case has a classical shape: the character sum `Σ_T (D(T)/𝔭)` is the "squares minus non-squares" of the minor, the Weil-type sum of
which the accident count is the zero part; both are `2^{126}` in the random model. *Conductor-32 enumeration `acc_count_c32_pr.rs`, 17
classes (16 cosets of 16th powers and zero), primes `≡ 1 mod 512` so the class is rotation-invariant: results appended in 17.6.*

**17.2 Reciprocity and the exchange of prime and configuration `[D]`.** Artin reciprocity in `Q(ζ_{256})` relates `(α/𝔭)_{256}` to a symbol
modulo `α`; for a principal prime it would read the residue of a generator of `𝔭_r` modulo the minor `D(T)`, exchanging the roles of the
prime and the configuration: "does `D(T)` lie in `𝔭_r`" becomes "what is `π_r mod D(T)`", a question about a 255-bit element modulo a
`2^{120}`-sized one. The exchange is real and is the same move as `p | N(D(T))` ⇔ `p` has a prime above it dividing `(D(T))`, a
Chebotarev-type statement about `p` relative to the fixed ideal `(D(T))`; but vanishing is the degenerate value of every symbol, so
reciprocity sees the accident only through its absence, and a generator of `𝔭_r` is not in hand (the Jacobi sums generate the 64-fold
products, 13.3; `𝔭_r` itself is principal iff its class in a group of order about `2^{?}` is trivial, unknown).

**17.3 Primality as a criterion: Fermat in the ring, Pocklington through the 2-part, APR `[D]`.** Primality of `r` enters the ring as
`α^r ≡ α mod r` for every `α ∈ Z[ζ_{256}]` (since `r ≡ 1 mod 256`, Frobenius is the identity), which is the degree-`(p−1)` identity
`acc = |X| − Σ_T D(T)^{p−1} mod p` and is blind below degree `p − 1` (per-prime note §3). The Adleman–Pomerance–Rumely primality test uses
exactly the Jacobi-sum congruences `σ_r(J) ≡ J^r mod r`, so the table of §13 is, formally, a primality certificate for `r` in the problem's
own ring; and `r = 2^{32} m' + 1` has a Pocklington certificate through its 2-part. Neither gives a counting handle: the certificates
*use* primality through one congruence per element, and the conjecture needs `2^{252}` of them to be independent. The Wieferich/Buium
reading (10.23–10.24) is the same point: `(α^r − α)/r` is a `p`-derivation, depth two, and accidents are depth one.

**17.4 The quadratic Gauss-sum sign and its 2-power ascent: where elliptic curves pin a per-prime root of unity `[D]`.** The archetypal
"mod 4 criterion" is Gauss's sign of the quadratic Gauss sum, decided by `p mod 4`. One level up, the argument of the quartic Gauss sum
is *not* decided by a congruence: Cassels's conjecture, proved by Matthews (1979), gives it through the lemniscatic elliptic curve
`y² = x³ − x` (CM by `Z[i]`) evaluated at a division point, and the same mechanism (CM elliptic curves, Gross–Koblitz for the Teichmüller
digits) governs the normalisation of the 2-power Gauss and Jacobi sums. This is the one honest place where an elliptic curve carries
per-prime information about `r` into the problem's ring: it would pin the roots of unity left open in 13.4, making the table of §13 exact
rather than up-to-associates. It is a normalisation, not a count; but it is the kind of object (a root of unity of order 512 depending on `r`
through elliptic functions) that a certificate at `r` would have to be built from.

**17.5 Quasi-randomness is the coprimality statement `[D]`.** Chung–Graham–Wilson quasi-randomness of the accident graph
(configurations × primes, edge iff `𝔭 | D(T)`) is the 4-cycle count, `Σ_{T ≠ T'} C(#{𝔭 | gcd(D(T), D(T'))}, 2)`: pairs of configurations
sharing two primes, the ideal gcd of two minors again (12.5, §288(i)). So every pseudorandomness criterion of the Chung–Graham–Wilson
family reduces to the same characteristic-zero object, the gcd of two values of the minor; and that object is accessible by a *resultant*:
`D(T) = F_T(ζ)` with `F_T ∈ Z[x]`, so `(D(T), D(T')) ∋ Res_x(F_T, F_{T'})`, an integer of about `2^{16}` bits, and every prime dividing both
minors divides it. The mass bound this gives on the second moment over primes is void (`|X|²` pairs against `2^{229}` primes), but the
*structure* is new: common prime factors of two minors are roots of a resultant, and the question "when do two configurations share a
large prime" is "when does `Res(F_T, F_{T'})` have a large prime factor", a statement about the resultant of two sparse integer
polynomials of degree `< 256`, i.e. about the intersection of the two curves `F_T = 0`, `F_{T'} = 0` modulo `p` at the point `ω`. I would
try the resultant form on the two-minor coprimality of 10.4 first: there the two polynomials come from the same configuration and the
resultant may have a closed form.

**17.6 Measured `[M]`.** *(a) Power-residue classes, flat.* `acc_count_c32_pr.rs`, all `471 435 600` hole sets, class of
`D(T)^{(p−1)/16}` in the 16 cosets of 16th powers plus zero, at the six primes `p ≡ 1 mod 512` in `[10^5, 1.2·10^5]` (`101377, 102913,
112129, 113153, 114689, 115201`), where the class is a rotation invariant and the counts are orbit counts (`÷ 32`): per class about
`920 740` orbits, chi-square on 15 degrees of freedom `21.1, 22.1, 18.3, 15.7, 9.6, 15.6` (expected `15 ± 5.5`), largest deviation of any
class `1.4`–`2.2` standard deviations. The zero class is `15 344`–`16 304` against `11 440 + |X'|/p ≈ 16 000`. At the six primes `≡ 1 mod 32`
near `10^5` that are not `≡ 1 mod 512` (`pr_1e5.txt`) the tally is partly forced by the rotation shift and is likewise flat at orbit level.
**The quadratic, quartic, octic and 16th-power characters of the minor carry no structure: the power-residue refinement of 17.1 is as blind
as the accident count, and a proof cannot start from a character of the configuration.** *(b) Degree-two primes: see 16.4(b).*

## 18. Regularity lemmas, placed `[D]`, 2026-10-19 (on the question "Szemerédi regularity lemma?")

Szemerédi's lemma partitions any dense graph into `ε`-regular pairs with a number of parts depending only on `ε`, and the counting
lemma then says pattern counts are what a random graph with those densities would have, up to `ε`. Applied to the accident graph
(configurations × primes, or lines × configurations) it is the dense-graph form of the Green–Tao transference of 15.2: it describes
structure plus pseudorandomness, which is the framing of 16.2, with an error that is a constant `ε`, where the prize needs `2^{−126}`;
sparse regularity (Kohayakawa–Rödl) needs a pseudorandom host, the majorant again. The version with the right strength exists and is
instructive: **Tao's algebraic regularity lemma** (2012) partitions a graph *definable over `F_p` with bounded complexity* into definable
pieces that are regular with error `O(p^{−1/2})`, square-root cancellation, proved from Lang–Weil/Deligne. This is exactly the saving the
field half needs, and it says exactly why the field half does not get it: the configuration set is a zero-dimensional scheme of degree
`2^{252}`, its complexity is not bounded, and the error term of the lemma is `O_{complexity}(p^{−1/2})` with a constant that exceeds `p^{1/2}`
by the same `2^{124}` that appears in every other count (the "no spectral side" of 10.25(iii) and the entropy of one parameter per base).
Reading the three regularity lemmas together: dense regularity gives `ε`, algebraic regularity gives `p^{−1/2}` for bounded complexity,
and the prize sits at `p^{−1/2}` for unbounded complexity, where the only known input is sum–product (15.3), at `p^{−δ}`. **The prize is
not proved.**

## 19. Ergodic theory and almost primes, placed `[D]`, with one exact fact `[T]`, 2026-10-19 (on the question "ergodic theory? almost primes?")

**19.1 Ergodic theory.** The fold is the doubling map `θ ↦ 2θ` on the circle, the textbook Bernoulli system: ergodic, mixing, Lebesgue
measure invariant. The polygon `μ_{2^{20}}` is the backward orbit of the fixed point `1`: exactly the *non-generic* points of the doubling
map, those whose forward orbit collapses to `1` instead of equidistributing. The inverse limit of the polygon tower under squaring is the
2-adic solenoid, dual to `Z[1/2]`, and its base is the odometer on `Z_2`; the fold-as-time dynamics of §1 lives on the solenoid, Haar
measure on it is the random model, and a prime `r` picks one finite quotient, a single periodic orbit. This fixes what ergodic theory can
give: its theorems are almost-everywhere statements (Birkhoff, unique ergodicity, Furstenberg's correspondence turning Szemerédi into
multiple recurrence), and the almost-everywhere statement here is the averaged theorem of 12.2 over primes; the single prime is a single
orbit, about which an ergodic theorem says nothing, as Lebesgue-almost-every point of the circle is normal while every point of the
polygon is not. The flat Weyl spectra of 10.29 are mixing, the Poisson law is Bernoulli; the rotation orbits are the finite factor of the
odometer. Furstenberg's correspondence and the Host–Kra structure theory are the qualitative source of the inverse theorems of 16.3,
and they are qualitative: existence of recurrence, no rate, let alone `p^{−1/2}`. The one ergodic phenomenon with a rate is unique
ergodicity of an irrational rotation (Weyl, the sunflower of 15.1), and its finite-field shadow is the equidistribution of `ω^j/r`, which is
BGK (15.3). Ergodic theory names the random model exactly and proves it for almost every point; the prime is not almost every point.

**19.2 Almost primes.** Sieve theory proves theorems about numbers with few prime factors where the corresponding theorems about
primes are out of reach (Brun, Selberg, Chen), and it is stopped by the parity problem: a sieve cannot tell an odd number of prime
factors from an even one, so it cannot see a single prime. This is the exact analogue of the wall here: the averaged theorem of 12.2 is a
sieve statement (how many minors have a prime factor in a window, by the mass `Σ log N(D(T))`), the Mertens law of 12.3 is the sieve's
main term, and "at the one prime `r`" is the parity problem. Green–Tao's pseudorandom majorant is built from almost primes
(Goldston–Yıldırım weights), which is the technical form of the W-trick of 15.2; the configurations' majorant would be a weight on the
cube with checkable linear-forms conditions, and the only candidate, the locator measure, has conditions as hard as the conjecture. A
cheap signature in this language: the minors should satisfy Erdős–Kac, `ω(N(D(T)))` normal with mean and variance `ln ln N`; the Mertens
table of 12.3 is its first moment, and the second would be the pair-coprimality statistic again. **One exact fact `[T]`**, since the
question also asks about the arithmetic of `r` itself: `r − 1 = 2^{32} · 3 · 11 · 19 · 10177 · 125527 · 859267 · 906349² · 2508409 · 2529403 ·
52437899 · 254760293²` (verified by Pollard rho and primality tests; every odd factor is below `2^{28}`, `Ω(r−1) = 46`). So `r − 1` is
28-bit-smooth: `F_r^×` is a product of small cyclic groups, discrete logarithms in `F_r` are easy by Pohlig–Hellman, and the character
group of `F_r^×` splits into pieces of at most 28 bits. None of this is a subfield (subgroups of `F_r^×` are cyclic and carry no additive
structure), so BGK is untouched; but it means every multiplicative character of `F_r` is cheaply computable, the polygon's dual
`Z/2^{32}` is one of 12 small factors, and the "almost-prime" reading of `r` is the opposite of almost prime: `r` is a prime whose
multiplicative group is as reducible as a 255-bit group can be, which is why the problem sees `r` only through addition. **The prize
is not proved.**

## 20. The Mauduit–Rivat framework, applied `[D]`, with the Fourier property measured `[M]`, 2026-10-19 (on the request "use the Mauduit–Rivat framework")

**20.1 The dictionary.** Mauduit–Rivat prove Gelfond's conjecture (the sum of binary digits of primes is equidistributed) by showing
`Σ_{n ≤ x} Λ(n) f(n) = o(x)` for a digital function `f` from two properties: the **carry property** (`f(n + k)` differs from `f(n) f(k)` only
when a carry propagates far, which is rare) and the **Fourier property** (over a block of `λ` digits, `|Σ_{u < 2^λ} e(α s(u) − βu)| ≤
2^{λ(1−c)}` uniformly in `β`), fed through Vaughan's identity into type I and bilinear type II sums. The problem has every ingredient
in a precise form. A configuration is a binary string of length `n = 2^{20}`, the indicator of the hole set on the polygon `Z/2^{20}`; the
fold `t ↦ 2t` is the digit shift; the locator `Λ_T(z) = Π_{t∈T}(1 + zω^t)` is a strongly 2-multiplicative function of the string (each digit
contributes a factor depending on the digit and its position), and disjoint unions multiply locators, which is the type II (bilinear)
structure `n = mℓ`: split the polygon into digit blocks (cosets of `μ_{2^k}`), `T = ⊔ T_B`, `Λ_T = Π_B Λ_{T_B}`. The syndromes are linear in
the string and the minor is a quadratic form in them (10.8): `D(T) = Q(s(T))`. The carry property is the exact half: the interactions
between blocks are the fold and the antipodal involution (the top digit), and the pairing lemma says exactly when they produce a
"carry", an exact zero or a coset collision. The Fourier property is the per-prime half: for the linear object (the syndrome map), the
Fourier transform of the uniform measure on configurations at frequency `ξ` is a product over the polygon,

`F(ξ) = Σ_{S ⊂ H} e(ξ·s(S)/p) = Π_{y ∈ H}(1 + e(ξ w(y)/p))`, `|F(ξ)| = 2^{|H|} Π_{y∈H} |cos(π ξ w(y)/p)|`,

exactly the product of cosines by which Mauduit–Rivat prove their Fourier property, where their values `β 2^j mod 1` (the orbit of `β`
under the doubling map, with independent binary digits) are replaced by `ξ w(y)/p mod 1` for `y` in the polygon, a *dilated
multiplicative subgroup* of `F_p` placed on the circle `R/Z` through `1/p`. The Fourier property, `max_{ξ≠0} |F(ξ)| ≤ 2^{|H|(1−c)}`, is
therefore the statement that no dilate of the polygon concentrates near `{0, ½}` on the circle of circumference `p`, which is
Bourgain–Glibichuk–Konyagin (15.3) in digital clothing, and it fails for a subfield block for the same reason the sum–product theorem
fails there: the character is trivial on it.

**20.2 Measured `[M]`** (`notes/o026_scripts/fold_clock_20261018/fourier_property_c32.py`, the linear Fourier property of `H = μ_{32}`, maximum
over all `ξ`): at the five split primes `100129, 100193, 100417, 100609, 100673` the worst frequency gives `|F(ξ)|/2^{32} = 2^{−6.2}, 2^{−6.3},
2^{−7.6}, 2^{−7.2}, 2^{−6.3}`, a uniform saving of `c = 0.19`–`0.24` per polygon point (against `c = 0.65` for a random frequency); at the
degree-two primes `1009, 1201, 1297` (`H ⊂ F_{p²}`, character `e(Tr(ξy)/p)`) the saving over the whole polygon is `c = 0.11`–`0.13`, and on the
subfield block `μ_{16} ⊂ F_p` the maximum is exactly `1`: the Fourier property holds at split primes with a positive uniform constant and
fails on the subfield block at degree-two primes. This is the field-uniformity lemma (10.11) and the degree-two excess (16.4) seen in the
Mauduit–Rivat variable, and it is the first measurement in the campaign of a quantity that is *provably* positive at prime fields by a
theorem that uses primality (BGK gives `c > 0` for `|H| > p^{ε}`).

**20.3 What the framework reduces the conjecture to.** The accident count is the zero-frequency part of the quadratic Weyl sum
`Σ_T e(t Q(s(T))/p)`; one Weyl differencing (10.7) turns the quadratic phase of a linear function of the string into a sum over ternary
differences `h` of exactly the Mauduit–Rivat products, `Π_{y∈H} |cos(π (Kh)(y)/p)|`, where `(Kh)(x) = Σ_m s_m(h) x^{e_m}` is the four-term
sparse polynomial with the window sums of `h` as coefficients. So in Mauduit–Rivat terms: **carry property = the pairing lemma (proved);
Fourier property = for every ternary `h` outside the exact kernel, the four-term sparse polynomial `(Kh)` does not concentrate the polygon
near `{0, ½}` on the circle `R/Z` of circumference `p`, with a saving uniform in `h` strong enough to beat the `3^{N}` differences.** The
linear case (`Kh` of one term) is 20.2, positive by BGK; the four-term case is Bourgain's sparse-polynomial version of the same
sum–product estimate (Bourgain 2005, "Mordell's exponential sum estimate revisited", and its subgroup form), known with a saving
`p^{−δ}`, needed at the square root. Mauduit–Rivat prove their Fourier property with a strong constant because the binary digits of
`β` are independent and the doubling orbit of a non-dyadic `β` cannot sit near a bad set for long (an elementary Diophantine fact);
the polygon's values `ξ ω^j/p` have no digital independence unless `ω = 2`. **At primes `p | 2^{2^{19}} + 1`, factors of the Fermat number
`F_{19}`, `ω = 2` and the framework applies verbatim: the polygon is the doubling orbit of `ξ/p`, the Fourier property is Mauduit–Rivat's own
lemma on the binary expansion of `ξ/p`, and the conjecture becomes a statement about binary digits of rationals with Fermat-factor
denominators.** At `r`, `ω = 2^{k}` with `k ≈ 2^{231}` (every polygon point is a power of two, 10.23), so the polygon samples the binary
expansion of `ξ/r` at an arithmetic progression of positions with that common difference: the Fourier property at `r` is a statement about
the binary digits of `ξ/r` along a sparse progression in a short window of its period `(r−1)/16`, where nothing is known (Korobov-type
discrepancy bounds need `√r` terms). This is the cleanest statement yet of the per-prime content: *the carries are exact; the only
per-prime input is the non-concentration of the polygon's dilates on the circle, provably positive by sum–product and needed at the square
root; and at `r` it reads as the pseudorandomness of the binary expansion of `1/r` sampled at step `2^{231}`.* **The prize is not proved.**

**16.4(b) The degree-two primes, decomposed exhaustively `[T]`, and the near-exact mechanism `[P]`.** `acc_count_c32_deg2.rs`: all
`471 435 600` hole sets at primes `p ≡ 17 mod 32` (residue field `F_{p²}`, decomposition group `⟨17⟩`, Frobenius `t ↦ 17t` on exponents),
every accident classified as exact zero (`11 440`), in a rotation orbit with a Frobenius-fixed member (`3 228 064` such configurations), or
other. *Fixed orbits hit at the random degree-one rate `1/p`:* ten primes in `[2000, 3300]`, `359` accidental orbits against `377` expected;
six primes near `2·10^4`, `18` against `29`; six near `10^5`, `2` against `6`; six near `10^6`, `0` against `0.6`. *Other orbits:* at the six primes
near `2·10^4` and the twelve near `10^5` and `10^6`, none (expected `6.7`, `0.3`, `0.003`); at the ten small primes `120` against `21`, of which
`100` at two primes, `2161` (`52`) and `3121` (`48`), and `20` at the other eight against `18`. The dump of the `52` orbits at `2161`
(`other_2161.txt`) explains them completely: `48` are an antipodal union of six pairs plus two singles at odd distance, four are
other near-antipodal shapes, none has an affine symmetry, and every one has `N(D(T)) = 2·2161²` or `2·17²·2161²·…`, with
`v_{2161} = 2` exactly. The mechanism is exact: for `T = U ∪ {a, b}` with `U` antipodal, `Λ_U` is even in `z`, and the minor factors,

`D(T) = (ζ^a + ζ^b)·(E_2(U)² − E_4(U)) = (ζ^a + ζ^b)·(Σ_i ζ^{4t_i} + Σ_{i<j} ζ^{2t_i + 2t_j})`,

a unit-norm-2 factor times an element of the subring `Z[ζ_{16}]`, where the degree-two prime of `Z[ζ_{32}]` restricts to a degree-one prime.
So near-exact configurations have accident probability `1/p` at degree-two primes, not `1/p²`, and they hit exactly the primes that are
norms of the `Z[ζ_{16}]`-factor: `2161` and `3121` are norms of sums of 21 sixteenth roots of unity of this shape, and at the other primes
the shape contributes nothing. At `3121` the dump (`other_3121.txt`, complete) has `48` orbits, every one of the six-pairs-plus-two-singles type with the singles at odd distance. **Reading
for the inverse theorem of 16.2:** the structured families are not only the configurations fixed by a symmetry but those whose minor
*factors through the fixed subring* of a decomposition group, the near-exact ones; at a split prime every subring prime is degree one and
the mechanism is invisible, which is the subfield clause once more, now with the exact list of what "subfield structure" means at the
model: antipodal unions plus few singles, the minor splitting as (singles) × (subring element). The classification of 16.3 step (1) gains
this family and nothing in the data is left over.

**20.4 Correction and sharpening of 20.3 `[X]`/`[D]`, after the Fermat-factor measurement.** Two things in 20.3 were too generous.
(i) *The maximum-type Fourier property is not the obstacle.* At the Fermat prime `65537`, where the polygon `μ_{32} = {±2^i}` is the doubling
orbit itself, the worst frequency gives `Π|cos| = 2^{−32}` exactly, `c = 1` per point (the coset `ξ ≈ p/3`, all cosines `½`), and at `641`
(`N = 64`) likewise `c = 1`: a geometric progression through every dyadic scale cannot concentrate, so Mauduit–Rivat's own setting has the
*best possible* Fourier constant, better than the `0.2` of ordinary split primes (20.2), while the accident count at `65537`, measured
exactly, is what the random model says (27.2: `18 480 = 11 440 + 7 040` against `7 193`). *Rerun without clipping (`fourier_fermat.out`):* the
product is exactly `2^{−N}` at every nonzero frequency for `65537` (`N = 32`), `641` and `6 700 417` (`N = 64`) and `274 177` (`N = 128`), as 27.1
proves; the two factors of `F_7` (`N = 256`, 56 and 73 bits) show `c = 0.99` and `0.86` only because double precision cannot place `ξ·2^j/p` to
better than `2^{−53}` near `½`, where the identity's cancelling factors live; the identity holds there too. So the per-prime content is not the size of the worst block product.
(ii) *What the framework outputs is a power saving, not the square root.* Weyl differencing along a set `Λ` of shifts saves at most `√|Λ|`
(van der Corput), and the products of cosines control the differenced sums uniformly only for shifts inside a block; to reach the square
root one needs `|Λ| = |X|`, all differences, and then the sum over `3^{N}` ternary `h` of block products must *cancel* (the exact kernel alone
contributes more than `|X|`), not merely be small. Mauduit–Rivat's theorems are of the form `x^{1−c}` with small `c`, which is exactly the
BGK regime `p^{−δ}`; the prize needs `c = ½`. So the framework places the problem (carry = exact, Fourier = sum–product) and reproduces the
wall rather than removing it. What survives of 20.3 unchanged: the identification of the per-prime half with non-concentration of the
polygon's dilates, the verbatim applicability at Fermat-factor primes, and the digital reading at `r` (binary expansion of `1/r` sampled
at step `2^{231}`). **The prize is not proved.**

## 21. Primality tests, GRH, and the transference principle, placed `[D]`, 2026-10-19 (on the question "Miller–Rabin, Solovay–Strassen, Adleman–Pomerance–Rumely? generalized Riemann hypothesis? the Green–Tao transference?")

**21.1 The probabilistic tests.** Miller–Rabin and Solovay–Strassen certify compositeness by a random base: a random `a` is a witness with
probability at least `¾` (resp. `½`), and primality is the absence of witnesses. The exact analogue here is the averaged theorem of 12.2
read as a Monte-Carlo statement: *a random admissible 255-bit prime is a "witness" that the structured census is safe, with failure
probability below `2^{−104}`*, the prime playing the role of the base and the horizon minor family the role of the number under test.
Miller–Rabin becomes deterministic under GRH (Miller: the least witness is below `2(ln n)²`, by the GRH bound on the least non-residue),
and that is the honest shape of the question "why `r`": derandomising the averaged theorem to one named prime is the analogue of
replacing random bases by the first `O((log n)²)` bases, which required GRH there; here no hypothesis of GRH type does it, see 21.3.
The certificate side is different: `r − 1` is 28-bit-smooth (19.2), so `r` has a tiny Pratt–Pocklington certificate, and the Jacobi
sums of §13 are, formally, the APR certificate of `r` in the problem's own ring (17.3). Primality of `r` is cheap to *certify* and
expensive to *use*: every certificate is one congruence per element, and the conjecture needs `2^{252}` independent ones.

**21.2 Adleman–Pomerance–Rumely.** APR tests `n` by Jacobi sums of *small* auxiliary fields `F_q` and checks the Frobenius congruence
`σ_n(J) ≡ J^{n}` (suitably) in `Z[ζ]/(n)`; a prime passes for every character, a composite fails for some. The problem is the mirror
image: the Jacobi sums are those of the big field `F_r` itself (13), the modulus is a prime of `Z[ζ_{256}]` above `r`, and what is tested
is not `r` but `2^{252}` configurations against one prime. APR's power comes from using many small `q` with `q − 1` smooth to cover the
residues of `n`; the mirror would be to test the configurations against many small primes and infer `r`, which is the averaging that the
fixed prime forbids (12.4). APR is therefore the cleanest statement of why the Jacobi sums describe `𝔭_r` and cannot count in it.

**21.3 GRH.** The generalized Riemann hypothesis gives effective Chebotarev (Lagarias–Odlyzko): the primes with a given Frobenius in a
fixed number field are equidistributed with error `O(√x·log(x·disc))`, and the least such prime is `O((log disc)²)`. Divisibility of a fixed
`D(T)` by a prime is not a Chebotarev condition (it is a finite set of primes), and the accident count is a sum over `2^{252}` different
`T` of such conditions at one prime: there is no `L`-function whose zeros govern "how many of these integers does `r` divide", and the
GRH error term per field, `√r`, already exceeds the main term `1` of each summand. GRH would sharpen the *effectivity* of the averaged
theorem (which primes are exceptional, through the splitting of the resonance integer's field) and does nothing at a single prime. The
one place where a Riemann hypothesis gives square-root cancellation at a single prime is Weil's (for varieties over `F_r`), and that is
blocked by the zero-dimensionality of the configuration scheme (10.25(iii), 18). So: GRH is the wrong hypothesis for the field half, by
type, not by strength.

**21.4 The Green–Tao transference, with the numbers.** Transference needs a majorant `ν ≥ 1_X` with the linear-forms conditions, and then
transfers Szemerédi/von Neumann counts to `X` with `o(1)` errors. The candidate majorant is the syndrome measure: push the uniform measure
on configurations to `F_p^4` through the four window syndromes; its Fourier coefficients are exactly the four-term products of 20.3,
`μ̂(ξ) = Π_{y∈H} cos(π(Σ_m ξ_m w_m(y))/p)` (phase aside), so "linear-forms condition" and "Fourier property" are the same words. If
`|μ̂(ξ)| ≤ ε` for all `ξ ≠ 0` then the accident count is `|X|·(|{Q = 0}|/p^4 + O(ε·p^{3/2}))`, the `p^{3/2}` being the `ℓ^1` Fourier mass of the
rank-four quadric. For this to beat the Poisson fluctuation `√(|X|/p)` one needs `ε ≤ |X|^{−1/2} p^{−2}`, while Parseval forces
`ε ≥ |X|^{−1/2}` for a measure on `|X|` points: the transference argument misses by exactly `p^{2}`, the complexity of the quadric. The
linear case (`ξ` one-dimensional) has no such floor and is BGK-positive (20.2), and the quadratic case is the Weyl differencing, where the
`3^{N}` differences must cancel (20.4). So the transference principle is the right philosophy (15.2, 16.2) and its quantitative form
fails here by the square of the prime: the pattern is quadratic, and transference is a linear-patterns theory. **The prize is not proved.**

## 22. The AKS ring, placed `[D]`, 2026-10-19 (on the question "`(x+a)^n ≡ x^n + a mod n`, the reduction mod `x^r − 1` of PRIMES is in P, the quotient ring?")

**22.1 The ring is the problem's ring.** Agrawal–Kayal–Saxena test `n` by the identity `(x + a)^n ≡ x^n + a` in `Z_n[x]/(x^r − 1)` for a small
auxiliary `r` with `ord_r(n) > log² n` and for `a` up to `√φ(r)·log n`. The quotient ring `F_p[x]/(x^r − 1)` is, for `p ≡ 1 mod r`, the CRT
ring `F_p^r` (evaluation at the `r`-th roots of unity, the DFT); for `p ≢ 1` it is a product of fields `F_{p^d}`, `d = ord_r(p)`. Rename: their
auxiliary `r` is the polygon's conductor `N = 2^{20}`, their `n` is the prize prime `r`, and the ring `F_r[x]/(x^N − 1) = F_r^N` is exactly the
ring in which the syndromes, locators and minors are computed (the DFT of the code). **The prize prime is AKS's excluded case:** AKS
needs the order of `n` modulo the auxiliary conductor to be large (`d ≥ log² n`) so that the field `F_p[x]/(h)`, `h | Φ_r`, is big; the code
needs `r ≡ 1 mod N`, order one, so that `x^N − 1` splits completely and the FFT exists. Every structural statement below follows from this
one inversion.

**22.2 The dictionary.** (i) *Injectivity of products.* AKS's lower bound on `|G|`, `G = ⟨x + a⟩`, is that distinct products of distinct
linear factors are distinct elements of the field; the locator `Λ_T(z) = Π_{t∈T}(1 + ω^t z)` is the same object, a product of linear
factors indexed by a configuration, and its injectivity is the (trivial) statement that distinct hole sets give distinct locators.
(ii) *Introspection.* `m` is introspective for `f` when `f(x)^m = f(x^m)`; primes are introspective for everything (Frobenius), and
introspective numbers form a multiplicative semigroup acting by `x ↦ x^m`, the Galois action on the polygon. For the Gauss sum, the
defect of `2` being introspective is the Jacobi sum: `g(χ)² = J(χ,χ)·g(χ²)` (so `J(χ,χ)`, computed in §13, is "how far the fold fails to
be introspective for `g(χ)`"), and the Hasse–Davenport duplication of 13.2 is the next-order statement. For configurations, `−1 = x ↦
x^{1+N/2}` (the half-turn) is introspective for `Λ_T` exactly when `Λ_T(−z) = Λ_T(z)`, i.e. `T` is an antipodal union: **the exact zeros are
the half-turn-introspective configurations**, and the closure of introspection under products is the closure of exact zeros under union
(the pairing lemma). More generally `u` is introspective for `Λ_T` when `uT = T + c`, the affine symmetries of 16.4(b), and the
near-exact family of 16.4(b) is "introspective up to the two singles". So AKS's introspective semigroup is the problem's symmetry
classification, verbatim. (iii) *The pigeonhole.* AKS's upper bound on `|G|` takes two introspective numbers `m_1 ≡ m_2 mod r` (pigeonhole
among `i^a j^b`), so that every `f ∈ G` is a root of `X^{m_1} − X^{m_2}`, and a polynomial has few roots. This needs the action `x ↦ x^m` to be
nontrivial on the field, i.e. `d = ord_r(p) ≥ 2`. At a split prime, `d = 1`: the Frobenius is the identity, every element of `F_r^N` is its own
`r`-th power (17.3), and the pigeonhole has no room. At a non-split prime (`d = 2` at the degree-two primes of the model), the action is
nontrivial, and that is exactly where the accident rate is `1/p^d` and the exceptions are the introspective (symmetric, or subring-
factoring) configurations, 16.4(b): the model's non-split primes are the AKS regime, where counting arguments of AKS type *do* control
the accidents, and the prize prime is the degenerate regime where they vanish.

**22.3 What the ring gives at the split prime, and what it does not.** The accident condition is linear algebra in `F_r^N`: the minor
`D_T` is a vector of the `N`-dimensional space `F_r[x]/(x^N − 1)` and `D_T ∈ 𝔭` is membership in the hyperplane `ker(ev_ω)`; the conjecture
is that `2^{252}` vectors from a structured family meet one coordinate hyperplane as if the hyperplane were random. AKS's proof pattern,
"the set is closed under an action and all its elements satisfy one polynomial of controlled degree, so the set is small", would need
the accident set to be closed under something; it is closed under rotation (orbits) and under nothing else, because the minor is
quadratic in the locator and the locator's closure (union of configurations, product of locators) does not preserve the hyperplane. For
the *linear* syndrome condition the closure holds (disjoint unions add syndromes), and the resulting count is the Fourier property of §20,
BGK-positive: the AKS-type closure argument reaches exactly the linear object and stops at the quadratic one, as transference does
(21.4). **Summary:** the AKS ring is the right ring, introspection is the right name for the exact half, and the counting half of AKS
lives in the field extension that the prize prime, by design, does not have. **The prize is not proved.**

## 23. Tweaks and extensions of the problem, and what each makes provable `[D]`, 2026-10-19 (on the question "how can we tweak/extend the problem to prove the conjecture?")

**23.1 The constraint every tweak must respect.** The field half needs a saving of `2^{126}` out of `2^{252}` configurations at one prime, which
is the square root; the random model delivers exactly the square root and no more (the Weyl sum is `√|X| = |X|·r^{−0.49}`, 10.7); and
cost equals entropy at every level (10.1), so moving the radius does not create slack until the Johnson regime, where the configuration
family is already below the budget. There is no room between what is true and what is needed, and every known theorem that uses primality
saves `r^{−δ}` with small `δ`. A tweak therefore either changes the quantifier, changes the field (and the truth value), or changes the
code; it cannot change the strength required.

**23.2 Tweaks ranked by what becomes a theorem.**

| tweak | what becomes provable | what it costs |
|---|---|---|
| random admissible prime (`p ≡ 1 mod 2^{20}`, 255 bits) | the conjecture for every fixed pencil at all but a `2^{−104}` fraction of primes, `2^{−63}` over all monomial pencils (12.2); the structured census safe at a random prime | the prize names `r`; (L1), two-minor coprimality and layers ≥ 3 remain (12.4) |
| random line over `F_r` | expected accidents `2^{−3}` per line, Markov: all but a `2^{−100}` fraction of lines safe | the prize quantifies over all lines; the bad lines are the structured ones, which this never sees |
| random prime **and** adversarial structured line | the horizon-level census safe (`[X]` not the whole census: levels ≥ 512 need (F), 54) | same as row one; this is the strongest honest theorem in hand |
| extension field `F_{p^d}`, `d ≥ 2`, polygon in the subfield or not | the degree-`d` Frobenius makes AKS-type and Chebotarev-type counting available (22.2); exceptions classified (16.4(b)) | the statement becomes **false**: subfield (descended) words give a census about `p` (per-prime note §0.2); the prime field is forced |
| binary or tower fields of size `2^{128}`–`2^{256}` | nothing; the same counting predicts failure at the answer point whenever the code has a large subfield subcode | a prediction, not a tweak: the proximity-gap conjecture at capacity-type radii is field-specific, and fields with subfields are the bad case |
| Fermat-factor prime (`p | 2^{2^{19}} + 1`, `ω = 2`) | the block Fourier property with the best constant (20.4), Mauduit–Rivat verbatim | no 255-bit factor of `F_{19}` is known; and the square root is cancellation among differences, not the block constant |
| a prime with `𝔭_r` principal with known generator | reciprocity exchange (17.2) becomes explicit | vanishing is the degenerate symbol; nothing counts |
| lower the radius by `k` rungs | the exact census falls, the accident family shrinks (`C(256, 128 − a)`) | the needed saving stays the square root of the family until the family is `2^{128}`, i.e. Johnson (10.35) |
| restrict the adversary to carrier lines with a certified structure (the "exact half" as the statement) | proved at `r` with every finite check done (framework §400–402) | not the prize: the accidents are exactly the lines this excludes |
| replace the single prime by the pair `(r, r')` and demand safety at both | nothing new: the events are independent across primes (12.3), the conjunction is harder | — |

**23.3 Extensions that add structure rather than change the quantifier.** (i) *Codes whose minors have Stickelberger-type
factorisations.* The Jacobi sums are the one family of cyclotomic sums with an explicit prime factorisation, and Gauss periods (sums over
cosets of a subgroup of the polygon) inherit it; a code whose witness configurations are forced to be unions of cosets of a fixed subgroup
would have minors with explicit factorisations, and the field half would be a theorem (Stickelberger decides which primes divide). Such a
code is a subcode (symmetric words), and its proximity gap is a different statement; but it is the only extension in which "which primes
divide the minor" has a closed form. (ii) *The height-two code* (10.22, 14.3(b)): witness conditions become sections of line bundles on an
elliptic curve, minors become theta values, and Gross–Zagier-type formulas (the prime factorisation of differences of singular moduli)
are the model of what a per-prime formula would look like; this is a research programme, the one place where the arithmetic of the
single prime is known to be describable, and it is a different code. (iii) *Symmetrise the code by the Galois group.* Averaging over
the 128 conjugate primes gains nothing (`acc(σ𝔭) = acc(𝔭)`); averaging over twists of the line by `Z[ζ]`-units gains nothing (units do
not change membership); the only averaging with content is over primes, row one.

**23.4 What I would actually do.** Publish the theorem of row three as the deliverable the campaign can stand behind (safety of the
structured census at the answer point for a random admissible prime, exceptional density `2^{−63}`, with the exact half at `r` complete),
state the field half at `r` as the conjecture in the orbit-level form with the measured evidence (10.37, 16.4, 17.6, 20.2), and name the
open problem it is equivalent to: square-root non-concentration of a four-term sparse polynomial on the subgroup `μ_{2^{20}}` of `F_r^×`
(15.3, 20.3). If the prize's authors would accept a random prime, the field half is done for the structured lines and the remaining work is
(L1) at a random prime, which is the same inverse statement for unstructured lines and is the honest frontier. **The prize is not
proved.**

## 24. "Four-term" corrected `[X]`, the object restated `[P]`, and what (L1) is `[D]`, 2026-10-19 (on the question "why four-term? what is the remaining L1?")

**24.1 Where "four-term" came from, and the correction `[X]`.** The phrase "four-term sparse polynomial on the subgroup" (14.4, 15.3, 20.3,
21.4, 23.4) was carried over from the Weyl paragraph of 10.7, which 10.8 and the ratio note §8 withdrew: it was derived for the *plain*
power-sum syndromes `Σ_{x∈S} g(x)x^m`, which are not the code's syndromes. The correct object: the annihilator of the code on the agreement
set `S` is spanned by the Lagrange-weighted functionals, the window conditions are linear in the **e-vector of the holes** `e(T) =
(e_j(T))_j`, the coefficients of the locator `Λ_T(z) = Π_{y∈T}(1 + yz)`, and the rung-2 minor of a monomial pencil is the Schur-type form

`D(T) = e_A(T) e_{B+1}(T) − e_{A+1}(T) e_B(T)`,

the rank-four quadric `L_1L_4 − L_2L_3` in the four locator coefficients `e_A, e_{A+1}, e_B, e_{B+1}`. **"Four" is the rank of the quadric in
the e-vector, not a number of monomials in a polynomial on the polygon.** The `e_j(T)` are not linear in the indicator of `T`; they are
elementary symmetric functions, `e(T) = Π_{y∈T}(I + yS)·e_0` with `S` the coefficient shift (ratio note §8), so `D(T)` is a quadratic
functional of a product of `126` commuting matrices, a transfer-matrix object, and there is no cube to Weyl-difference over.
Consequences for the later sections: (i) the Weyl-differencing-to-products claims in 20.3 and 21.4 are withdrawn with 10.7's paragraph;
(ii) what is linear in the indicator is the **power-sum vector** `p_k(T) = Σ_{y∈T} y^k`, `k = 1..126`, which determines `e(T)` by Newton's
identities; so the Mauduit–Rivat Fourier property of §20 applies to the linear functionals of the power sums, `Σ_T e(⟨ξ, p(T)⟩/r) =
Π_{y∈H}(1 + e(f_ξ(y)/r))` with `f_ξ` a polynomial of degree up to `126 ≈ N/2` on the polygon, not a four-term one; the measured property of
20.2 is the case `f_ξ = ξ·y` (the first power sum), which is the correct first coordinate of the linear data and not the code's
syndrome; (iii) the accident count is the zero count of `Q∘Newton`, a polynomial of degree about `126` in the power sums, on the image of
the hole sets, so the transference miss of 21.4 is not `p²` but the `ℓ¹` Fourier mass of a degree-126 hypersurface in `F_r^{126}`, far larger.
The *reduction* statements of 15.3, 20.3 and 23.4 survive in weakened form: the per-prime content is still the non-concentration of
polynomial images of the polygon on the circle of circumference `r` (now polynomials of degree up to `N/2`, for which no uniform
non-concentration can hold, since such a polynomial can vanish on half the polygon), and the field-uniformity reasons and the `F_{q²}`
failure are untouched. What this changes in the verdict: nothing about what is proved; it removes the suggestion that the field half is
"only" a four-term sum–product estimate; the honest form is the one of 10.8 and the joint note §12.4, **a rank-four quadratic form in a
product of commuting matrices on the slice, with no averaging structure known.** The Jacobi-sum, orbit, Poisson, Mertens, degree-two,
power-residue and lattice results (§§12, 13, 16, 17) were all computed with the correct `e`-minor and stand.

**24.2 The remaining (L1), stated `[D]`** (closing-proof assembly §4.1). *(L1):* there is a threshold `T_1 ≤ 2^{126.6}` such that every line
over `F_r` with more than `T_1` non-clique bad parameters at rung `8193` is a **carrier line**, `u = c(X)·U(X^{M_h})`, `w = c(X)·W(X^{M_h})`,
a pull-back of a horizon pencil through the fold tower. *Proved:* the clique version, many clique certificates force rank one, over any
field (Lane G, the threshold `0.744` of all label subsets); rich pencils are folds in characteristic zero (`theorem_R`); the forced-twist
results; Theorem C and the spread inequality. *Missing:* the same conclusion from many **twisted** (non-clique) certificates. *Why it
cannot be field-free* (joint note §12.4′): over a field of size below `2^{n/a} ≈ 2^{128}` a random line has essentially every parameter bad
(the ball volume argument), so "rich" does not imply "carrier" there; any proof of (L1) must use `|F_r| > 2^{128}` and, by 10.11, primality.
*What it is in this note's language:* (L1) is the inverse theorem of 16.2 for **unstructured** lines: the horizon conjecture (10.7) says a
*structured* line (a carrier) has only the random number of accidental parameters; (L1) says an unstructured line has no rich parameter set
at all, which in the random model holds because `2^{126}` conditions on a line of `2^{21}` free coordinates are overdetermined by `2^{105}`
parameters (joint note §12.4′), and in a proof needs the same thing as 10.7 at a larger scale: that the `2^{252}` witness conditions, now
evaluated on a general line rather than on a carrier, have no accidental common solutions beyond the carriers. So the field half is two
instances of one statement: (L1) for general lines, the conjecture for carriers; (L2)–(L3) are the exact census on carriers, closed at
`r` for the linear type with finite checks and reduced for the rest. The random-prime theorem of 12.2 covers the carriers (fixed integer
pencils) and not (L1), because a general line over `F_p` varies with `p` and has no fixed integer object to average (§288(ii), 12.4).
**The prize is not proved.**

## 25. The transfer-matrix form of the quadric, and its abelianisation `[P]`/`[D]`, 2026-10-19 (on the question "transfer-matrix form of the quadric?")

**25.1 The form.** `e(T) = Π_{y∈T}(I + yS)·e_0`, with `S` the coefficient shift (`S e_j = e_{j+1}`) and `e_0 = (1, 0, …)`; the minor is
`D(T) = e(T)^T M e(T)` for the symmetric rank-four matrix `M` of `Q = e_A e_{B+1} − e_{A+1} e_B`. Hence

`D(T) = ⟨m, Π_{y∈T} (I + yS)^{⊗2} (e_0 ⊗ e_0)⟩`, `m` the vectorised `M`,

a linear functional of a product of commuting matrices `A_y = (I + yS)^{⊗2}`, one per hole, order irrelevant: a transfer matrix with the
polygon as the "lattice" and the holes as the sites. Only coefficients `e_j` with `j ≤ B + 1` enter, so `S` can be truncated to the
nilpotent shift on `e_0, …, e_{B+1}`, and the matrices `I + yS` are unipotent of size `B + 2`; at the model (`A, B = 1, 3`: `e_3e_2 −
e_4e_1`) they are `5 × 5` and `A_y` is `25 × 25`.

**25.2 The abelianisation `[P]`.** The unipotent group `{1 + a_1 z + … + a_{B+1} z^{B+1}}` under multiplication mod `z^{B+2}` is abelian and
its logarithm is additive: `log Λ_T(z) = Σ_{y∈T} log(1 + yz) = Σ_k (−1)^{k+1} p_k(T) z^k / k`, with the **power sums** `p_k(T) = Σ_{y∈T} y^k`.
So the product of transfer matrices is `exp` of a sum, the coefficients `e_1, …, e_{B+1}` are Newton polynomials in `p_1, …, p_{B+1}`, and
`D(T) = F(p_1(T), …, p_{B+1}(T))` for a fixed polynomial `F`, weighted-homogeneous of weight `A + B + 1` (`p_k` of weight `k`), since
rotation `T ↦ cT` scales `p_k` by `c^k` and `D` by `c^{A+B+1}`. *At the model* (`B + 1 = 4`, weight 5): verified on 2000 random hole sets at
`p = 100129` (`D(T) = F(p_1..p_4)` exactly, `F(c·p) = c^5 F(p)`). **So the accident count is**

`#{T ∈ X : F(p_1(T), …, p_{B+1}(T)) ≡ 0 mod 𝔭}`, with `p(T) = (p_k(T))_k ∈ F_r^{B+1}` **linear in the indicator of `T`**,

the number of hole sets whose first `B + 1` moments, as a measure on the polygon, lie on the fixed hypersurface `V_F = {F = 0}`. This is the
correct version of the withdrawn "four-term" picture: the linear data are the first few power sums `Σ_{y∈T} y^k`, polynomials of
*low* degree `k ≤ B + 1` on the polygon (four of them at the model, where "four" is simultaneously the rank of the quadric and the number
of moments), not sparse polynomials with large exponents; and the condition is not the quadric itself but its Newton transform `F`,
of weight `A + B + 1`. For the monomial pencils of the campaign the indices are small (exponents near `n/2` put the window at the
low-degree end of the locator, and the reciprocal symmetry `e_j ↔ e_{h−j}` maps the high end to it), so at the horizon the relevant
moments are the first few as well.

**25.3 Three readings of the abelian form.** (i) *Moment problem.* The accident condition is one polynomial relation among the first
`B + 1` moments of a 126-point subset of the 256-gon, modulo `𝔭_r`. (ii) *Prouhet–Tarry–Escott and Vinogradov.* The exact collisions
(`D(T) = D(T')` in characteristic zero, the virtual pairing family of §391) include the pairs with equal first `B + 1` power sums, which are
Prouhet–Tarry–Escott pairs of degree `B + 1` on the polygon; the second-moment form of the conjecture (10.7) says that modulo `𝔭_r`
there are no PTE pairs beyond the exact ones, i.e. hole sets whose first four moments agree mod `r` agree in `Z[ζ]`: a Vinogradov
mean-value statement (`J = #{(T, T') : p_k(T) ≡ p_k(T'), k ≤ 4}`) for `126` variables on the multiplicative subgroup `μ_{256}` of `F_r^×`,
where the random count `|X|²/r^4 < 1` says the solutions are exactly the exact ones. The additive-energy results for multiplicative
subgroups (Konyagin, Shkredov) are the known theorems of this type, and they are far from this strength. (iii) *Fourier.* The representation
numbers `N(a) = #{T : p(T) = a}` have Fourier transform `N̂(ξ) = Σ_T e(⟨ξ, p(T)⟩/r)`, which for the unrestricted subsets is the product
`Π_{y∈H}(1 + e(f_ξ(y)/r))`, `f_ξ(y) = Σ_{k ≤ B+1} ξ_k y^k` a polynomial of degree `B + 1` on the polygon: the Mauduit–Rivat product of §20
with the correct polynomial (degree four at the model), and BGK-positive. The accident count is `Σ_a 1_{V_F}(a) N(a) = r^{−(B+1)} Σ_ξ
\hat{1}_{V_F}(ξ) \overline{N̂(ξ)}`; the main term `|V_F||X|/r^{B+1} ≈ |X|/r`; the error is bounded by `max_{ξ≠0}|\hat{1}_{V_F}(ξ)| · max_{ξ≠0}|N̂(ξ)|`,
with `|\hat{1}_{V_F}| ≤ C r^{(B+1)/2}`-type by Deligne for a hypersurface of dimension `B` (trivially `≤ r^{B}`), so the weak form
`acc ≤ |Z_0| + 2^{126}` would follow from `max_{ξ≠0}|N̂(ξ)| ≤ 2^{126}·r^{−(B+1)/2}`; **Parseval forbids this:** `max|N̂| ≥ √|X| = 2^{126}` for
any family of `|X|` points, so the Fourier route misses by exactly the Deligne factor `r^{(B+1)/2}` (`r^{2}` at the model, `r^{3/2}` if `B = 2`),
the quantitative content of 21.4 in the correct variables. The subgroup products give at most one bit per polygon point, `|H| = 256`
points, and the deficit is `(B+1)/2 · 255` bits: the Fourier property of the moment map is positive (BGK) and insufficient by a factor
that no constant per point can recover.

**25.4 What the form is good for.** It is the right object for a *transfer-matrix / statistical-mechanics* computation of the accident count
modulo `p`: `acc ≡ |X| − Σ_T F(p(T))^{p−1} mod p` with `p(T)` linear in the indicator, so `Σ_T F(p(T))^{p−1}` is a coefficient extraction
from `Π_{y∈H}(1 + w·e^{⟨λ, y^{·}⟩})`-type generating functions, a partition function of a one-dimensional system with `p − 1`-fold
interactions, and no polynomial-size transfer matrix (the Pascal functional is blind below degree `p − 1`, per-prime note §3). It is also
the right object for the *inverse theorem* of 16.2: "many `T` with `F(p(T)) = 0`" is a statement about the moment map's image meeting
a hypersurface, and the structured families are the fibres of the moment map (exact PTE pairs, rotation orbits). **The prize is not
proved.**

## 26. The generalised conjecture: arithmetic transversality of the moment map of a small multiplicative subgroup `[C]`, with one elementary lemma `[P]`, 2026-10-19 (on the request "generalize the conjecture, keeping the heart of the problem, with intuition from all patterns and mechanisms")

**26.1 Setting.** `p` a prime, `H ⊂ F_p^×` a multiplicative subgroup of order `N` (the polygon; `H = μ_N` is the reduction of `μ_N ⊂ Z[ζ_N]`
at a degree-one prime `𝔭`), `X_h = {T ⊂ H : |T| = h}`, the **moment map** `P_m : X_h → F_p^m`, `T ↦ (p_1(T), …, p_m(T))`, `p_k(T) = Σ_{y∈T} y^k`,
linear in the indicator of `T` (25.2), and `V ⊂ A^m` a subvariety of codimension `c` defined over `Z[ζ_N]`, weighted-homogeneous for the
weights `(1, …, m)` so that the dilation group `H` acts on it (the rotation symmetry). The **exact part** `Z_0 = {T : P_m(T) ∈ V}` with the
moments taken in `Z[ζ_N]`; it is field-free and, for the prize's `V = {F = 0}`, is the antipodal-union family by the pairing lemma. The
prize is the case `N = 256`, `h = 126`, `m = 4`, `V` the weight-5 hypersurface `F = e_3e_2 − e_4e_1` in Newton coordinates, `p = r`.

**26.2 The conjecture (G), in four parts.**
*(G0) Transversality at a split prime.* **`[X]` 2026-10-19 (50.1): false for linear `V` at the Fermat primes `2^{N/2} + 1`; state it for `V` of degree `≥ 2`, or for primes at which `2` does not generate the polygon with `p > 2^{N/2}`.** `#{T ∈ X_h : P_m(T) ∈ V(F_p)} = |Z_0| + (|X_h| − |Z_0|)·|V(F_p)|/p^m + E`, where at the level of
`H`-orbits the excess count is Poisson with mean `(|X_h| − |Z_0|)·|V(F_p)|/(N p^m)` and `E` is its fluctuation; uniformly in `(N, h, m, V)`
of bounded complexity, for every prime `p ≡ 1 mod N`. Heart: *the image of the moment map of a subset family of a small multiplicative
subgroup meets a fixed variety as a random set of the same size would, at every prime, modulo the exact solutions.*
*(G1) The local rule at a general prime (any residue degree, any finite field).* Let `𝔓` be a prime of `Z[ζ_N]` of residue degree `f`, `D`
its decomposition group. For each `T` let `R_T` be the smallest `D`-stable subring such that the vector `P_m(T)`, or the value `F(P_m(T))`
for a hypersurface, lies in `u·R_T` for a unit `u`, and `k_T` the residue field of `𝔓 ∩ R_T`. Then `T` is accidental independently with
probability `|V(k_T)|/|k_T|^m`, the accidents being counted on orbits of the group generated by `H` and `D`. At a split prime every `k_T =
F_p` and (G1) is (G0); at the model's degree-two primes `k_T ∈ {F_p, F_{p²}}` and (G1) is the measured decomposition of 16.4(b): the
Frobenius-fixed and the near-exact configurations (minor `= (ζ^a + ζ^b)·(subring element)`) at rate `1/p`, the rest at `1/p²`, nothing
left over. The subfield failure of 10.11 is (G1) with `R_T` the subfield for *every* `T` of a descended family: (G1) says the subfield
words are rich *because the rule says so*, not in spite of it.
*(G2) Independence across primes.* For fixed `T ∉ Z_0`, the prime ideals dividing `F(P_m(T))` (or the "distance to `V`") are distributed
as those of a random algebraic integer of the same height: Mertens in every window (measured, 12.3), Erdős–Kac in the limit; and the
accident array `A(T, 𝔓)` has no correlation beyond the exact symmetries `A(cT, 𝔓) = A(T, 𝔓)`, `A(uT, σ_u 𝔓) = A(T, 𝔓)`, and the exact PTE
collisions `P_m(T) = P_m(T')`. (Equivalently: the accident graph is quasirandom, 17.5, and the two-minor gcds are trivial away from the
ramified prime, 10.4.)
*(G3) The Fourier property of the moment map.* For every nonzero polynomial `f` of degree `≤ m` that is not a function of a proper
quotient of `H` (not of the form `g(y^d)`, `d | N`, `d > 1`, which is the subgroup/coset degeneracy), `max_{t ≠ 0} Π_{y∈H}|cos(π t f(y)/p)| ≤
2^{−c|H|}` with `c > 0` depending only on `|H|/log p`; positive by Bourgain–Glibichuk–Konyagin for `|H| > p^ε`, best possible (`c = 1`,
20.4) when `H = ⟨2⟩` and `f = y`; and **no `c > ½` is possible when `|H| ≤ log₂p + 1`** (26.3).
*(G4) What is proved and what is not.* (G2) on average over primes is the mass theorem (12.2) and the Mertens law is measured; (G1)'s
structured part is exact (pairing lemma, near-exact factorisation); (G3) is a theorem at `p^{−δ}` strength; (G0) for `V` a *hyperplane* in a
fixed direction would follow from (G3) at strength `c > ½ + 2/|H|`, which 26.3 forbids at the horizon; (G0) for a *hypersurface* needs in
addition the Deligne factor `p^{(m−c)/2}` (25.3) and is the inverse theorem of 16.2. The prize's field half is (G0) at one point of this
space; (L1) is (G0) for the moment maps of general lines (24.2).

**26.3 Lemma (the Dirichlet frequency) `[P]`, elementary.** Let `f : H → F_p` be any function and `|H| ≤ log₂p + 1`. Then there is `t ≠ 0`
with `‖t f(y)/p‖ ≤ ¼` for every `y ∈ H`, hence `Π_{y∈H}|cos(π t f(y)/p)| ≥ 2^{−|H|/2}` and `|Σ_{T⊂H} e(t Σ_{y∈T} f(y)/p)| ≥ 2^{|H|/2}`.
*Proof.* The `p` points `(t f(y)/p)_{y∈H}`, `0 ≤ t < p`, lie in the torus `(R/Z)^{|H|}`; cut it into `2^{|H|}` boxes of side `½`; since
`p > 2^{|H|−1}` (that is `|H| ≤ log₂p + 1`), two points share a box, their difference `t ≠ 0` has every coordinate within `½` of `0` in
absolute value, i.e. `‖·‖ ≤ ¼`; `|cos(πθ)| ≥ cos(π/4) = 2^{−1/2}` for `‖θ‖ ≤ ¼`. ∎ *Consequence at the horizon.* `|H| = 256`, `log₂ r = 255`:
every direction `ξ` has a frequency `t` with `|N̂(tξ)| ≥ 2^{128}`, while the weak form needs the error `≤ 2^{126}`: **any method that bounds
the accident count by the largest Fourier coefficient (Weyl sums, Mauduit–Rivat products, transference) is at least 2 bits short at
the horizon, for purely Diophantine reasons, independent of the arithmetic of `r`.** This is the per-prime note's §0.1 (the Weyl
maximum exceeds `√|X|`) made exact, and it is the reason the horizon is the hard level: above it (`|H| ≫ log p`) the Dirichlet frequencies
disappear but the families grow (cost = entropy, 10.1); below it the families are small and the exact census suffices (Johnson). The
horizon is where `|H| = log₂ p`, where Dirichlet's theorem just reaches and where a proof must use the *signs* of `2^{255}` Weyl sums
rather than their sizes, which is the cancellation of 20.4(ii).

**26.4 Intuition, pattern by pattern, for why (G) is the right generalisation.** Rotation quantisation (16.1a) is the `H`-action on the
weighted variety; symmetry-only excess (16.1b) and the near-exact mechanism (16.4b) are (G1)'s local rule; one principal ideal per
configuration (16.1c) and quasirandomness (17.5) are (G2); flat power-residue classes (17.6) are (G0) for the varieties `{F = λ·square}`,
i.e. (G0) is stable under replacing `V` by its multiplicative twists; the Mertens law is (G2); the Jacobi sums (13) are the one family
of moment-type sums with an explicit factorisation and they do not meet the moment map of the polygon (16.4a), so (G) has no
"explicit prime" input; the fold acts on moments by `p_k(T²) = p_{2k}(T)`, projecting to the even moments, so the tower is a system of
(G0)'s at different `(N, V)` with no implication between levels (conservation of excess, 10.1); the AKS/introspection reading (22) is
(G1) for `f ≥ 2`; and the `F_{q²}` failure is the statement that (G1), not (G0), is the true conjecture, with (G0) its prime-field
specialisation. **The heart, in one sentence: the first few moments of a subset of a small multiplicative subgroup of a prime field
are arithmetically generic against every fixed variety, at every prime, modulo the symmetries of the subgroup and the subrings of the
decomposition group; and the proof must use the signs of the Weyl sums, because at the horizon their sizes are two bits too large.**
**The prize is not proved.**

## 27. The geometric series, the Fermat-prime toy theorem, Theodorus, and GRH, placed `[P]`/`[M]`/`[D]`, 2026-10-19 (on the intuitions "1/(r−x) or 1/(1−x); a geometric/infinite power series with e, i, π; GRH on powers of 2 in the cyclotomic field and their residues; the spiral of Theodorus")

**27.1 The geometric series is the Fourier property at Fermat-factor primes `[P]`.** `Π_{j=0}^{N−1}(1 + x^{2^j}) = (1 − x^{2^N})/(1 − x)`, the
binary expansion (every `n < 2^N` is a unique sum of distinct powers of two) read as a geometric series. At a prime `p | 2^{N/2} + 1` the
polygon is `μ_N = ⟨2⟩ = {2^j}`, `2^N ≡ 1 mod p`, and at `x = e(ξ/p)`, `ξ ≠ 0`, the right side is `1`: **`|Π_{y∈μ_N}(1 + e(ξy/p))| = 1` for every
nonzero frequency.** Verified at `65537` (`N = 32`) and `641` (`N = 64`) to floating precision at every `ξ`. This is why 20.4 measured `c = 1`
at these primes, and it is exact, not a maximum: the subset sums of the polygon represent every residue class mod `p` equally, to within
one, because they are the binary integers below `2^N`. So the user's `1/(1 − x)` is precisely the Mauduit–Rivat Fourier property in the
case where the polygon is the doubling orbit; and `1/(x^n − 1) = (1/n) Σ_{y∈μ_n} y/(x − y)` is the partial-fraction form of the Lagrange
weights that the correct syndromes carry (ratio note §8).

**27.2 A toy theorem: at a Fermat prime the first-moment hyperplane has no accidents `[P]`, measured `[T]`.** Let `p = 2^{N/2} + 1` be
prime (`65537`, `N = 32`), `T ⊂ μ_N = {2^j}` of size `h`, and `p_1(T) = Σ_{j∈T} 2^j = A + 2^{N/2} B ≡ A − B mod p` with `A, B < 2^{N/2}` the
low and high halves of the binary integer `n_T`. Then `p_1(T) ≡ 0 mod p` iff `A = B` (as `|A − B| < p`), iff `T` is an antipodal union.
So `#{T : p_1(T) ≡ 0} = #{antipodal unions}` exactly: `11 440` at `h = 14`, **zero accidents**, against the random `|X|/p ≈ 7 193`. Measured:
the residue classes of `p_1` over all `471 435 600` hole sets of size 14 (`gelfond_65537.rs`) have mean `7 193`, minimum `4 081`, maximum
`11 440` (the class `0`, exactly the antipodal unions), chi-square per degree of freedom `13.7`: the first moment at the Fermat prime is
*highly structured*, not random, because the carry structure of `A − B` is digital. **And the quadric at the same prime is random:** the
exact count of the minor's accidents at `65537` (`fermat_65537.txt`, `acc_count_c32`) is `18 480 = 11 440 + 7 040` against `11 440 + 7 193`
(ratio `0.98`). So the digital structure resolves the *linear* statistic completely (a theorem, with zero accidents) and leaves the
*nonlinear* one exactly random. This is the cleanest demonstration in the campaign that the heart of the problem is the nonlinearity
of the condition, not the arithmetic of the prime: at the one kind of prime where the linear data are a solved digital problem
(Gelfond's digit sums in residue classes), the weight-5 hypersurface in the four moments is as random as anywhere.

**27.3 The digital form of the moment map at Fermat-factor primes `[D]`.** `p_k(T) = Σ_{j∈T} 2^{kj}` is the binary integer `n_T` with its
digits dilated by `k` (digit `j` moved to position `kj`), reduced mod `2^{N/2} + 1`, i.e. the alternating sum of its `N/2`-bit blocks: the
moment map is a *digital* map, each coordinate computable by a finite automaton over the digits with carries, which is the
transfer-matrix form of §25 made literal (a digit DP, polynomial size, for every hyperplane count of every single moment). The
conjecture at a Fermat-factor prime is then: *integers `n < 2^N` of binary weight `h` whose digit dilations `(n^{(1)}, …, n^{(4)}) mod p` satisfy
one polynomial relation of weight 5 are as many as for random `n`, modulo the antipodal unions.* This is the setting of
Mauduit–Rivat, Drmota–Mauduit–Rivat (digits of polynomial values), Bourgain and Maynard (primes with prescribed or restricted digits):
digitally defined sets with product-form Fourier transforms meeting an arithmetic condition, with power savings. The arithmetic
condition there is primality, here a hypersurface mod `p`; the technology is the same and its strength is the same, a power saving
against the required square root. At `r` the digit positions are the sparse progression `kj`, `k ≈ 2^{231}` (20.3), and the digital
structure is lost: only Fermat-factor primes have it, and no 255-bit one is known.

**27.4 Theodorus `[D]`.** The spiral of Theodorus has `r_n² = n`: each step is a unit segment *perpendicular* to the current radius, so the
squared radius grows by exactly one per step (Pythagoras), the radius is `√n`, and the angle is `≈ 2√n`, asymptotically Archimedean. It is
the exact picture of square-root cancellation: a sum of `n` unit vectors has modulus `√n` precisely when each new term is orthogonal, on
average, to the running sum, i.e. when the pair correlations vanish; the random walk achieves it statistically, Theodorus deterministically,
and the Cornu (Euler) spiral of the partial sums of a quadratic Gauss sum achieves it by the curlicue structure of quadratic phases. The
conjecture's Weyl sums (`2^{252}` unit steps) are conjectured to trace a Theodorus-type spiral of radius `2^{126}`; the structured
families are the segments where consecutive steps align (the exact zeros add `|Z_0|` collinearly). The campaign's exact-half certificate
was a Pythagorean identity of Pell coordinates with the fold-plane inner product (fold-calculus checkpoint), which is Theodorus one rung
at a time: `r² = n` is the additive clock of 15.1 in the squared radius, and conservation of excess (log height doubles) is the
logarithmic spiral of the other clock. The three spirals (Theodorus, Archimedean, logarithmic) are the three clocks: squared radius,
radius, log radius.

**27.5 GRH and "powers of 2 in the cyclotomic field" `[D]`.** Three honest places. (i) *Artin's conjecture* (Hooley, under GRH): the density
of primes for which `2` is a primitive root is Artin's constant; at `r`, `2` has index 16 (13.3, 19.2), a fact, not a density; GRH says
nothing at one prime. (ii) *Weber's class number problem*: `h^+(Q(ζ_{2^n})^+) = 1` is known for small `n` and for `n = 8` (conductor 256)
only under GRH or with heavy computation (Miller 2014 and later work); it decides whether every unit of `Z[ζ_{256}]` is a cyclotomic unit
times a root of unity, hence whether the associates of the Jacobi sums are controlled by the cyclotomic units `(1 − ζ^a)/(1 − ζ)`, the
"powers of 2" in the field (`2 = unit·(1 − ζ)^{128}`); the certificate `J J̄ = r` already pins each Jacobi sum to a root of unity (13.4), so
this enters only the question of whether `𝔭_r` itself is principal (17.2), through the relative class number `h^−`, which is large and
not a GRH matter. (iii) *Effective Chebotarev* (Lagarias–Odlyzko under GRH): the exceptional primes of the averaged theorem are
located effectively; nothing at `r`. The residues of `2^j mod r` themselves are governed by Gauss sums over `F_r` (Weil), not by GRH; their
equidistribution along the full period is Korobov's, and along the sparse polygon progression it is BGK (15.3). **GRH is the wrong
hypothesis by type (21.3), and "the generalised Riemann hypothesis for powers of 2 in the cyclotomic field" has, as far as I can see, exactly
two concrete meanings here, Artin–Hooley and Weber–Miller, neither of which touches the residues of the minors at the single prime.**

**27.6 e, i, π `[D]`.** They enter through the additive character `e^{2πi x/r}` and the Gauss sum `√r`, i.e. through the shadow of the
polygon on the circle of circumference `r` (10.32, 10.36); the infinite product `Π_{j≥0}(1 + x^{2^j}) = 1/(1 − x)` is the archetype of the
"fold as a geometric series" (the user's thesis of 2026-10-04: a geometric series over rungs, `0` 2-adically when summed to infinity,
exact when truncated at the prize prime), and 27.1 is its finite-field truncation, equal to `1` at every nonzero frequency at Fermat-factor
primes and to the unknown product of §20 at `r`. **The prize is not proved.**

## 28. Beyond Johnson unconditionally? The three regimes of the radius, and the thermodynamics of the fold `[D]`/`[T]`, 2026-10-19 (on the questions "can we unconditionally prove a better than Johnson bound, with the conjecture taking it to 8193? is the process adiabatic or isothermal?")

**28.1 What is proved for all lines, and what per line.** For *all* lines over `F_r` the proven radius is Johnson, `1 − √½ = 0.2929`, rung
`217 167`, 256 queries; its proof is field-free (pairwise agreements). Beyond Johnson the repository has per-line results (the coordinate
line is safe beyond Johnson at every 256-bit prime from rung about `2^{15.25} ≈ 39 000`, framework §385; the reach is `γ`-free windows only,
§386) and, at the answer point, the structured census for carrier lines (closed for the linear type with all finite checks at `r`). For all
lines beyond Johnson one needs (L1), rich ⇒ carrier, at the rung in question, and (L1) cannot be field-free at rung 8193 (10.11, 24.2).

**28.2 Where the field-free obstruction lives `[T]`.** The subfield construction refutes any field-uniform proof: over a field of size
`2^{255}` containing a subfield `F_q ∋ μ_{2^{20}}`, the `F_q`-rational lines are rich at rung `a` iff `log₂ q < log₂ C(n, n/2 + a)/a`. The
smallest prime `q ≡ 1 mod 2^{20}` is `7 340 033 = 7·2^{20} + 1`, `log₂ q = 22.81`, so size-only arguments are refuted exactly up to rung
`a = 45 722` (`δ = 0.4564`, `145.6` queries); the quadratic extension with `q ≈ 2^{127.5}` refutes them only up to `a = 8 222`, and the
threshold moves with the degree of the extension. Three regimes of the radius follow:

| rung `a` | `δ` | queries | status for all lines |
|---|---|---|---|
| `≥ 217 167` | `≤ 0.293` | `≥ 256` | **proved** (Johnson, field-free) |
| `45 722 < a < 217 167` | `0.293 < δ < 0.456` | `146`–`256` | not proved; **a size-only proof is not refuted** (no subfield counterexample); (L1) needed in a form that may use `|F| ≥ 2^{255}` and nothing about primality |
| `8 193 ≤ a ≤ 45 722` | `0.456 < δ ≤ 0.492` | `131`–`146` | not proved; **every proof must use primality** (subfield lines refute size-only arguments); the conjecture (carriers) plus (L1) (general lines) at `r` |

So: an unconditional improvement over Johnson is conceivable without the conjecture in the middle regime, where no counterexample
blocks a size-only argument, and it would be worth up to `110` queries (`256 → 146`); the conjecture and its (L1) companion are needed
only in the last `37 500` rungs, worth `15` queries (`146 → 131`). **The primality content of the prize is 15 queries; the size content is
110; the campaign has proved neither for all lines.** The conjecture alone does not take the bound to 8193: it controls the carriers at
8193; (L1) at `r` controls the rest; both are instances of (G0) (26.2, 24.2). Whether the middle regime is actually easier is not known:
the random-line counting (joint note §12.4′) says a line over a field of size `2^{255}` has no accidental rich parameter set at any rung
above `4 114`, so the middle regime's (L1) is the statement that *structured* obstructions beyond carriers do not exist there, with no
subfield to supply them, which is the generic-flatness question with its uncontrolled constant (12.4) but without the subfield primes in
the constant.

**28.3 Adiabatic or isothermal `[D]`.** In the statistical-mechanics reading (10.40) the temperature is the prime, `β = ln r`, and it is
the same at every level of the fold, so **the fold is an isothermal process**: the tower is traversed at fixed `r`. Along it, energy
(`255` bits per condition, `k` conditions at level `L`) and entropy (`≈ L` bits of configurations) both grow and cancel to leading order
at every level, cost = entropy (10.1): the free energy `F = E − TS` is conserved at zero, the system is on its critical line throughout,
and conservation of excess is the isothermal statement that the work done by the fold equals the free-energy change, none. What is
*adiabatic* is the exact half: exact zeros and exact collisions lift through the tower (antipodal unions fold to antipodal unions, the
virtual pairing of §391, the Hensel dichotomy), so the exact states follow the fold continuously, as in the adiabatic theorem; the
accidents do not lift (independent level to level, 12.3 and (G2)), they are the non-adiabatic transitions, and they are *quenched*: one
disorder sample, the prime `r`, with the annealed average over primes being the theorem of 12.2 and the conjecture being self-averaging
(10.40). So: isothermal in the prime, adiabatic in the exact half, quenched in the accidents; the three regimes of 28.2 are the three
phases of this one system, Johnson where the entropy is below the budget at every temperature, the middle where only the size of the
field (the temperature scale) matters, and the last 37 500 rungs where the sample itself, the primality of `r`, is what keeps the
accidents at their Poisson number. **The prize is not proved.**

## 29. My intuition, stated plainly `[D]`, 2026-10-19 (on the question "what is your intuition?")

1. *The statement is true at `r`.* Safety at `½ − 8193/2^{20}` holds over BLS12-381. Every measurable instance of the mechanism is Poisson
   to the last digit, every deviation ever found has an algebraic cause that is absent at a split prime of a prime field, and failure
   would need `2^{126}` configurations to agree on one weight-5 relation among their first four moments for no reason.
2. *The proof is not about codes.* The field half is a theorem about prime fields: the first few moments of subsets of a small
   multiplicative subgroup are arithmetically generic against a fixed variety (26.2). Codes, lines, folds and polygons are the way the
   prize happens to encode it. Anyone who proves it will prove (G0), and (G0) will be cited for other reasons.
3. *The proof must be about signs, not sizes.* At the horizon Dirichlet's theorem gives frequencies whose Weyl sums are `2^{128}`, two
   bits above what the weak form allows (26.3). So no bound on individual exponential sums, however clever, closes it; the proof must
   show cancellation among `2^{255}` sums, which is an inverse theorem at square-root strength, and that is a kind of statement the
   subject does not yet know how to prove for anything of this complexity. My estimate: not within the present toolbox, and not
   soon.
4. *The hardness is that the field half is the absence of a mechanism.* The exact half is all mechanism (2-adic, digital, adiabatic, the
   carry property), and it is done. The accidents have no mechanism, and a proof that something has no mechanism is the hardest kind
   there is: it is the content of pseudorandomness, which every theory in this area assumes (through a majorant) rather than proves.
   The user's instinct that "the true cause of irrationality, frequencies, octaves" is at the bottom was right about the exact half and,
   I think, misleading about the field half: the field half is noise, and the only thing one can say about `r` is negative, that it has
   no subfield, which sum–product turns into estimates at power strength and no further.
5. *Where I would bet on unconditional progress.* The middle regime of 28.2: rungs `45 722` to `217 167`, where no subfield counterexample
   exists and a size-only structure theorem may be provable; a result like "safe at 160 queries for every field of size `≥ 2^{255}`"
   would be new, honest and useful, and it is the only unconditional improvement over Johnson that the no-gos permit. The last 15 queries
   are the primality content and I do not expect them to be proved by anyone with present methods.
6. *What I would publish now.* The random-prime theorem for the structured census (12.2), the exact half at `r`, the orbit-level
   conjecture with its evidence, the (G) formulation, the Dirichlet-frequency lemma, and the three-regime table. For deployment: rung
   8192 or below with a claim of about 125 bits (10.35); the question "is 8193 safe" is, in my judgement, true and not provable today.
7. *The one speculative route I would still try.* The abelianisation (25.2) killed the transfer matrix by turning it into a sum; a
   non-commutative deformation of the locator product (a `q`-deformed or quantum-group version in which the site matrices no longer
   commute) might keep a transfer matrix of polynomial size whose spectral gap controls the count; I have no evidence for it, and it is
   the only idea on the list that is neither a reformulation nor a change of quantifier.
**The prize is not proved.**

## 30. Signs `[T]`/`[P]`/`[M]`, 2026-10-19 (on the request "explore signs")

**30.1 The signs of the Jacobi sums: the normalisation law `[P]` (classical) `[T]` (checked).** The lattice method of §13 gives each
Jacobi sum up to an associate `±ζ^e`. Measure the `(1 − ζ)`-adic distance to `−1` of every associate, `v(x) := v_{(1−ζ)}(x) = v_2(N(x))`
(`(2) = (1 − ζ)^{φ}`): for the diagonal sum `J(χ,χ)` exactly one associate is far closer to `−1` than the others, and it is the classical
object `χ(4)·J(χ,χ) = J(χ,ψ)`, `ψ` the quadratic character (the identity `J(χ,χ) = χ̄(4) J(χ,ψ)`). Checked by direct sums
(`jacobi_signs.py`): at order 32, `v(J(χ,ψ) + 1) = 18`–`26` against `v(J(χ,χ) + 1) = 4`–`8` at `p = 97, 193, 353, 449, 577` (equal only at the
Fermat prime `257`, where `χ(4) = 1`), and the normalising exponent is `2·ind(2) mod N` at every prime; at order 256 (`p = 257, 769, 3329`)
`v(J(χ,ψ) + 1) = 130`–`134` against `4`–`32`: **`J(χ,ψ) ≡ −1 mod 2(1 − ζ)²` and the diagonal sum is pinned exactly by this congruence.**
Off-diagonal sums are pinned less (the maximum is attained by 4 or 8 associates at order 32), but the identities `σ(J_i) J_i = K_i` and
the three-term relations `J(χ^a,χ^b) J(χ^{a+b},χ^c) = J(χ^a,χ^{b+c}) J(χ^b,χ^c)` propagate the diagonal's normalisation; the ambiguity
of the table as a system is the coboundaries `η_aη_b/η_{a+b}` modulo homomorphisms, which the congruences and the identities together
reduce to a finite check. *At `r`:* `ind(2) ≡ 80`, `χ(4) = ζ^{160}`, and `jacobi_signs_r.py` computes `v(uJ_0 + 1)` over the 512 associates of
the order-256 vector; the unique maximiser is `J(χ,ψ)`, and `ζ^{−160}` times it is `J(χ,χ)` **exactly** (result appended below when the
run completes). *Result at `r` (`jacobi_signs_r.out`):* over the 512 associates the valuation `v(uJ_0 + 1)` is maximal, `150`, at exactly one
element (`u = ζ^{96}`, listed twice as `(1, 96)` and `(−1, 224)`), the next largest being `128`; so `J(χ,ψ) = ζ^{96}·J_0 ≡ −1 mod 2(1 − ζ)^{22}`
and **`J(χ,χ) = ζ^{−160}·J(χ,ψ) = ζ^{192}·J_0` exactly**, with `J_0` the vector in `jacobi_r_N256.txt` and the convention of §13. The first
Jacobi sum of order 256 of `F_r` is now known as an element of `Z[ζ_{256}]`, root of unity included `[T]`. *All levels
(`jacobi_signs_table.py`):* at `N = 4, 8, 16, 32, 64, 128, 256` the maximal valuation `v(uJ_0 + 1)` over the `2N` associates is `32, 14, 22, 46, 54,
86, 150`, attained at exactly one element each time, with runners-up `2, 4, 8, 16, 32, 64, 128`; `χ_N(4) = ζ_N^{2·ind(2) mod N}` is trivial for
`N ≤ 32` and `ζ_N^{N/2}`, `ζ_N^{N/4}`, `ζ_N^{160}` at `64, 128, 256`. **Every diagonal `J(χ_N, χ_N)` of the `r`-table is pinned exactly.** (At `N = 4`
the normalised quartic sum is `≡ −1 mod 2^{16}`, which is the statement that `r = a² + b²` with `2^{16} | b` and `a ≡ −1 mod 2^{16}`, a
consequence of `2^{32} | r − 1`.)

**30.2 The signs of the Weyl sums at the model `[T]`.** The full value histogram `h(v) = #{T : D(T) ≡ v mod p}` over all `471 435 600`
hole sets at `p = 100129` (`acc_count_c32_hist.rs`, symmetrised over the rotation orbits). Facts: (i) `h(v) = h(cv)` for `c ∈ μ_{32}`
(rotation, `D(cT) = c^5 D(T)`), and `−1 ∈ μ_{32}`, so `h(v) = h(−v)` and **every Weyl sum `S'(t) = Σ_{T∉Z_0} e(tD(T)/p)` is real**: the signs
are literally signs; `S'(ct) = S'(t)`, so there are `(p−1)/32 = 3129` independent real numbers. (ii) Each is a sum of Gauss periods of the
polygon: `S'(t) = Σ_{orbits O} η(t d_O)`, `η(x) = Σ_{c∈μ_{32}} e(cx/p)`, the polygon's shadow (10.34) evaluated at the dilated minor
values; at the horizon the same with `η_{256}` and `2^{247}` independent real sums. (iii) Flat: `mean |S'|²/|X'| = 1.06`, maximum `16.6|X'|`
(`ln p = 11.5`), fraction above `3|X'|` `0.092`; at orbit level the 3129 values are Gaussian (standardised skew `0.000`, kurtosis `3.0`,
largest `3.96` against `4.01` expected for 3129 Gaussians), half positive (`0.489`), with no correlation between `t` and `t + 1` (`0.004`)
or `t` and `2t` (`0.012`). (iv) The exact identity `(1/p) Σ_{t≠0} S'(t) = acc_exc − |X'|/p` holds to the digit (`−452.17` configurations,
`−14.1` orbits against `√(|X'|/32p) = 12.1`), and `Σ_t S'(t)/√(Σ_t S'(t)²) = −1.13`: **the signs cancel exactly as random signs do, and the
Poisson fluctuation of the accident count is that random-sign sum.** (v) The multiplicative spectrum, the character sums `Σ_T χ(D(T))`
for all `p − 2` nontrivial characters: nonzero only for the `3128` characters trivial on `μ_{32}` (forced by rotation) and flat there
(`mean |·|²` = `1.06 × 32|X'|` at orbit level, maximum `9.2×`), extending the 16-class flatness of 17.6 to every multiplicative character
at once. These character sums are the Mellin coefficients of the Weyl sums (`Σ_t S'(t)χ(t) = g(χ)·Σ_T χ̄(D(T))`): the additive and
multiplicative sign structures are the same data, and both are random.

**30.3 What the signs say for the proof `[D]`.** The accident excess is the mean of `(p−1)/32` real Gaussian-looking numbers of variance
`32|X'|`, and a proof of the weak form is a proof that this mean is below `2^{126}/|X|`-relative, i.e. that the `2^{247}` real sums at the
horizon do not conspire; the Dirichlet lemma (26.3) says some of them are individually `2^{128}`, so the proof is about their *signs*
(real, by the half-turn) and nothing else. The one structural fact is that each sum is a sum of Gauss periods of the polygon at the
dilated minor values, `S'(t) = Σ_O η(t d_O)`: the sign of `S'(t)` is the sign of a sum over orbits of the shadow `η` at points `t d_O`, and
the conjecture is that the points `{t d_O}` sample the shadow's sign as a random set would. The shadow `η` is the Fourier transform of
the polygon, the object of the Fourier property (20) and of the geometric series (27.1); at a Fermat-factor prime it is the Dirichlet
kernel `sin(πNx/p)/sin(πx/p)`-type expression whose signs are explicit; at `r` its signs along the sparse progression are the unknown of
20.3. So "signs" reduces to: *the distribution of the dilated minor values `t·D(T)` relative to the sign pattern of the polygon's shadow.*
No structure found; the exploration confirms the random model at the level of signs, phases, correlations and the full multiplicative
spectrum. **The prize is not proved.**

## 31. The spectral-gap route, attempted `[T]`/`[D]`, 2026-10-19 (on the request "attempt the route you suggested for spectral gap controlling the count")

**31.1 What the route has to be.** A transfer-matrix proof writes the accident count as a matrix element `⟨f| Π_{y∈H} T_y |i⟩` of a product
of site matrices and controls it by the spectrum of the product. Three versions exist, and each is tested below. (a) *Abelian:* state =
the running moment vector `p(T) ∈ F_p^{B+1}`; `T_y` = translation by `(y, y², …)`; the count is `Σ_{a ∈ V} N(a)`. This is exact and its
spectral decomposition is the Fourier transform: the eigenvalues of the translations are the characters `e(⟨ξ, y^{·}⟩/p)`, the eigenvalue
of the product is the subset-sum product `Π_y(1 + e(f_ξ(y)/p))`, the "gap" is the Fourier constant `c` of (G3), and the count's error is
`Σ_{ξ≠0} \hat{1}_V(ξ) N̂(ξ)`, a signed sum over `p^{B+1}` eigenmodes, which the gap alone does not control (25.3): the Deligne factor and the
Parseval floor. (b) *Linearised:* write `e(tF(p)/p)` by Hubbard–Stratonovich / additive characters as a sum over auxiliary variables of
phases linear in `p(T)`; every monomial of weight `≤ 5` needs auxiliary pairs, and the result is the Fourier expansion of `e(tF/p)` in the
moments, i.e. (a) again with the coefficients `c_t(ξ) = p^{−(B+1)} Σ_a e(tF(a)/p) e(−⟨ξ,a⟩/p)` written out. No gain. (c) *Non-commutative, the
one I proposed (29.7):* keep a product of *small* site matrices whose matrix element is the indicator `[D(T) ≡ 0]` itself (a matrix-product
state over the cube), so that the count is a contraction of polynomial size and a spectral gap of the transfer operator controls it.
Its necessary condition is that the indicator have small **bond dimension**: for any cut of the polygon `H = A ⊔ B`, the matrix
`M[T_A, T_B] = [D(T_A ∪ T_B) ≡ 0]` must have rank polynomial in `log p`.

**31.2 The bond dimensions, measured `[T]`** (`cut_rank_c16.py`, conductor-16 model: `H = μ_{16} ⊂ F_p`, hole sets of size 6, minor
`e_3e_2 − e_4e_1`, cut into two 8-point blocks, all `8 008` admissible pairs `(T_A, T_B)`, exact ranks):

| `p` | rank of `[D = 0]`, arc cut | even/odd cut | random 0/1 matrix, same density | rank of the value matrix `D(T_A ∪ T_B)` over `F_p` | zeros |
|---|---|---|---|---|---|
| 17 | 127 | 123 | 121 | 28 | 408 |
| 97 | 91 | 52 | 77 | 28 | 120 |
| 113 | 87 | 68 | 79 | 28 | 120 |
| 193 | 72 | 52 | 65 | 28 | 104 |
| 241 | 69 | 20 | 59 | 28 | 72 |
| 257 | 56 | 4 | 41 | 28 | 56 |
| 337 | 56 | 4 | 38 | 28 | 56 |

Two facts. **The value of the minor has bond dimension 28 at every prime:** `D(T_A ∪ T_B) = Σ_{k=1}^{28} u_k(T_A) v_k(T_B)`, a matrix-product
function of constant bond dimension, which is the transfer-matrix form of §25 (`Q(e_A ∗ e_B)` is bilinear in the pair products of the two
halves' locator coefficients). **The indicator of its zeros has bond dimension equal to the number of its zeros**, up to the exact part: at
`257` and `337` there are no accidents, the 56 zeros are the antipodal unions, and their indicator has rank `4` for the cut aligned with the
antipodal pairing (even/odd: `T_A` and `T_B` are antipodal unions of `a` and `3 − a` pairs, four values of `a`) and rank `56` for the cut that
breaks every pair; at the other primes the accidents add rank at the rate of one per accident, as a random 0/1 matrix of the same density
would (the random column), and the arc-cut rank exceeds the random rank slightly because the exact part is a permutation matrix. So the
indicator is **a low-rank exact part plus rank-one noise, one rank per accident**: no cut compresses it, and any exact matrix-product
representation of the count has bond dimension at least the accident count itself, which at `r` is the unknown.

**31.3 Verdict `[D]`.** The route fails for a structural reason sharper than the Fourier obstruction: the quantity to be counted, the
indicator of the zero set, has no low-rank structure beyond the exact half, while the quantity that *has* low-rank structure, the value
of the minor (bond dimension 28), does not determine the count efficiently (zero-counting of a bond-dimension-2 function over the cube is
already subset-sum counting). The abelian spectral gap is the Fourier property and is not what controls the count; the non-commutative
deformation would need to compress an object whose Schmidt ranks are, in the data, those of random noise over the exact part. What the
attempt adds to the picture: the dichotomy *value = constant bond dimension, zeros = bond dimension equal to their number* is the
matrix-product form of "the exact half is all mechanism and the field half is noise" (29.4), and the aligned cut (even/odd, rank 4 for the
exact part) is the fold: the exact zeros are low-rank exactly across the cut that respects the antipodal involution, which is the carry
structure of §20. I withdraw 29.7 as a route; it stands as a measurement. **The prize is not proved.**

## 32. Can the conjecture be reduced to the Riemann hypothesis? `[D]`, 2026-10-19 (on the question "can we deduce the conjecture to the Riemann hypothesis?")

**32.1 No reduction is visible, and the reasons are structural.** There are three Riemann hypotheses that could be meant, and each
controls the wrong sum. (i) *GRH for number fields* (Dedekind zeta and Hecke/Artin `L`-functions of `Q(ζ_{256})` and its extensions)
controls sums **over primes** for a fixed object: effective Chebotarev, the least prime with a given Frobenius, the least non-residue,
Artin's conjecture, Miller's deterministic primality test. The conjecture is a sum **over `2^{252}` objects at one fixed prime**. Divisibility
`𝔭_r | D(T)` for fixed `T` is not a Chebotarev condition (it is a finite set of primes), and the symbol sums `Σ_{N𝔭 ≤ x} (D(T)/𝔭)` that GRH
does control are the dual direction of the character sums `Σ_T (D(T)/𝔭)` of 30.2, with no duality relating them (21.3). (ii) *Weil–Deligne*
(the Riemann hypothesis over finite fields) is the one that controls sums over objects at a fixed prime, with square-root strength, and it
is a theorem; it needs the objects to be the points of a variety of positive dimension and bounded complexity, and the configuration
scheme is zero-dimensional of degree `2^{252}` (10.25(iii), 18, 25.3). The full-group shadow `{ξ x/p : x ∈ F_p^×}` is Weil-controlled
(Gauss sums); the subgroup shadow is not, and that is BGK (15.3). (iii) *The elementary equivalents of RH* (Franel–Landau: square-root
equidistribution of the Farey fractions; Nyman–Beurling and Báez-Duarte: approximation by dilations of the fractional part; Robin,
Lagarias) are archimedean statements over **all denominators or all integers**; the conjecture's circle is the circle of circumference `r`,
one denominator, where the analogous equidistribution is finite-field and proven for the full group (Weil) and open for the subgroup.
The only Riemann-type statement whose *form* matches the data is **Katz–Sarnak**: the family of real Weyl sums `S'(t)`, `t` over the
`(p−1)/32` rotation cosets, is Gaussian with the right variance (30.2(iii)), which is the shape of a Katz–Sarnak equidistribution theorem
for a family of exponential sums; but those theorems need a sheaf of rank bounded relative to `p`, and the sheaf here has rank `|X| = 2^{252}`
against `p = 2^{255}`: the "family" is a single sum repeated `(p−1)/32` times with no monodromy structure of bounded rank.

**32.2 Where a Riemann hypothesis could enter conditionally, and what it would buy.** (a) In the averaged theorem (12.2): GRH-type
effective Chebotarev would locate the exceptional primes only if "`p` is exceptional" were a splitting condition in a fixed field; it is
"`p | R_N`" for the resonance integer (§288), not a splitting condition, so GRH does not sharpen even the average. (b) Weber's class number
problem (27.5(ii)): under GRH, `h^+(Q(ζ_{256})^+) = 1`, which pins the unit group and hence the associates of the Jacobi sums (now pinned
anyway by 30.1) and whether `𝔭_r` is principal in the plus part; no counting consequence. (c) Artin–Hooley: densities of primes by the
order of `2`; at `r` the order is a fact. So a "conditional on RH" field half would use RH only through densities over primes, the
quantifier the prize forbids, or through class numbers, which do not count configurations.

**32.3 The converse, and the honest placement.** The conjecture does not imply RH either: it is a statement at one prime about one
polynomial, and RH-equivalent statements require all primes or all integers. The two problems share a *shape*, square-root cancellation
of a signed sum whose terms are individually too large (26.3: the Dirichlet frequencies are `2^{128}` where `2^{126}` is needed; for `ζ(s)` the
partial sums of `n^{−s}` are individually of order `x^{1−σ}`), and the shape is the entire content of both: RH is the statement that the
signs of `Λ(n)` (Möbius) cancel to the square root in every window, the conjecture is the statement that the signs of the `2^{247}` real
Weyl sums cancel to the square root at one prime. Neither is known to reduce to the other, and the only theorem that proves a
square-root sign cancellation of this kind at a single prime is Weil's, on varieties, which the problem is not. **The prize is not proved,
and it is not conditional on the Riemann hypothesis in any form I can state.**

## 33. What transfers from Fermat's Last Theorem `[D]`, 2026-10-19 (on the question "what can we transfer from Fermat's last theorem?")

**33.1 The two problems are mirror images.** FLT's hypothesis, `x^p + y^p = z^p` in `Z`, is *global*: unique factorisation propagates it to
every prime at once, which is what every method from Kummer to Wiles exploits (`x + ζ^i y` are coprime ideals, hence `p`-th powers; the
Frey discriminant is a `p`-th power, hence the `p`-torsion representation is unramified outside `2p`; Sophie Germain reduces modulo an
auxiliary `2p + 1` where `p`-th powers are few; Wieferich and Kummer–Mirimanoff turn a solution into congruences `2^{p−1} ≡ 1 mod p²`).
FLT's *local* problem, solutions mod `q`, is easy: the Fermat curve has genus `(p−1)(p−2)/2` and Weil gives points for `q` large. The prize
is the other way round: its global problem, the exact zeros in characteristic zero, is done (Laurent's theorem on torsion points, the
multiplicative Manin–Mumford, playing the role Faltings plays for Fermat: the solutions are unions of torsion cosets, the antipodal
unions, 10.11), and its local problem, the accidents at the single prime `r`, is the whole difficulty, with no variety for Weil to act on.
An accident is one congruence at one prime and propagates nowhere; nothing global follows from it, so nothing of the global machinery
applies. That is the first and main transfer: a negative one, with the reason.

**33.2 What does transfer, item by item.** (i) *Fermat's descent* (exponent 4, halving) is the fold: the exact half is proved by induction
on the conductor, the Hensel dichotomy and the pairing lemma (§§381–391), which is infinite descent on the polygon tower. Used. (ii)
*Kummer's ideals and the class group* of `Q(ζ)`: the Stickelberger factorisation of the Jacobi sums and their computation (§13), the role
of the class number of `Q(ζ_{256})` (Weber, 27.5) in whether `𝔭_r` is principal, and the regular/irregular dichotomy (10.12: the field half
as "index of irregularity ≤ √r") are Kummer's theory applied to the problem's ring. Used, and it describes the prime, not the count.
(iii) *Wieferich, Mirimanoff, Sophie Germain:* the shape of a **computable necessary condition** for a counterexample, a single congruence
at the prime implied by any solution, verified false by computation. This is exactly the certificate the prize lacks (10.23, 17.3), and
it exists for FLT because the hypothesis is global; for the accidents the only global reformulation is the average over primes, whose
"certificate" is the mass bound (12.2), which does not see one prime. (iv) *Faltings* transfers as Laurent, the torsion-coset version:
finiteness and classification of the exact solutions. Done. (v) *Mason–Stothers* (FLT over function fields by Wronskians) is a depth
tool, and accidents are depth one (10.24). Nothing. (vi) *Modularity* (10.39, 14): the accident count is the constant term of an Eisenstein
object, not a cusp form; Ramanujan–Deligne says nothing about constant terms. Nothing.

**33.3 The transfer that matters: the shape of Wiles's proof.** Wiles did not attack `x^p + y^p = z^p`; he proved a general structure
theorem (semistable elliptic curves are modular) and FLT fell out through Frey–Ribet–Mazur: *a counterexample would force an object (a
weight-2 newform of level 2) that does not exist.* The prize's proof, if it exists, has the same two-step shape, and the campaign has
located both steps: **step one is the inverse theorem of 16.2** (an excess of accidents at `𝔭_r` forces a structured family inside the
accident set, the analogue of "the Frey curve is modular, so the representation comes from a form"), and **step two is the
non-existence of structured families at a split prime of a prime field** (symmetric families give accidents only at primes with nontrivial
decomposition group, 16.4(b), and there is no subfield, the analogue of "level 2 carries no form"). Step two is in hand. Step one is the
field half, and it is an inverse theorem at square-root strength (26, 29.3), where the known inverse theorems (Gowers–Green–Tao,
Bourgain–Katz–Tao) are of the right shape and the wrong strength. Wiles's further lesson is also the campaign's: the general statement
(G0, the transversality of the moment map of a small multiplicative subgroup) is not harder than the special case, because the special
case has no additional structure to use (conservation of excess, 10.1; the flat spectra of 10.29, 17.6, 30.2). So what FLT transfers is
the **architecture** (structure theorem + non-existence) and the **warning** (prove the general theorem; the special case is not
easier), and what it does not transfer is any technique, because every technique of FLT lives on the global side, and the prize's
difficulty is entirely local. **The prize is not proved.**

## 34. Forbidden moves for an intuitive study of the core conjecture `[D]`, with the archimedean surrogate run `[M]`, 2026-10-19 (on the question "what 'forbidden move' can we do for an intuitive study of the core conjecture?")

A forbidden move breaks the quantifier (one prime), the field (prime, no subfield), or the place (finite, not archimedean) that a proof
must respect, and shows what the legal move would have to overcome. The catalogue, with what each exposes:

1. *Anneal over the prime* (12.2, 12.3): the forbidden quantifier. Exposes that the per-prime content is the window share of the
   minors' mass, Mertens-distributed, and that the single prime is the parity problem of sieve theory (19.2).
2. *Replace reduction mod `𝔭_r` by a random projection* (the Cramér move, 10.40): `ω` as a random point, `D(T) mod 𝔭` i.i.d. uniform.
   Exposes the Poisson law and its orbit quantisation, and nothing else, because it assumes the conclusion; its refinements (independence
   only across orbits, only across primes) are (G0) and (G2).
3. *Go to the solvable prime* (Fermat factors, 27.1–27.3): the polygon becomes the doubling orbit, the subset sums become binary
   integers, the first moment becomes Gelfond's digit sum and is exactly solved with **zero** accidents, while the quadric stays random.
   Exposes that the heart is the nonlinearity of the condition, not the arithmetic of the prime.
4. *Go to the counterexample field* (`F_{q²}`, 10.11; the model's degree-two primes, 16.4(b)): the forbidden field. Exposes the local rule
   (G1): accidents are forced exactly by the subrings of the decomposition group, through symmetric and near-exact configurations, and
   nowhere else.
5. *The replica trick* (10.40, 17.5): `E_p[acc^n]` for integer `n` is the `n`-fold coprimality statistic of the minors, the replica-symmetric
   solution is Poisson, and replica symmetry breaking is the appearance of structured families (the glassy states) at non-split primes.
   Exposes why moments over primes reduce to gcds (12.5) and why the quenched prime is one sample.
6. *Differentiate with respect to the prime* (Buium's `δ_r`, Wieferich, 10.23–10.24, 17.3): exposes that primality is used up in one
   congruence per element and that accidents are depth one.
7. *Interchange the quantifiers over lines and primes* (random line, 23.2): exposes that the bad lines are the structured ones and that
   (L1) is the inverse statement for unstructured lines (24.2).
8. *The archimedean surrogate* (new, below): replace `D(T) ≡ 0 mod 𝔭` by `|σ(D(T))|` small, or `N(D(T))` small.
9. *Fold the same prime past its own splitting horizon* (new): a prime `p` with `v_2(p − 1) = k` is split at every conductor `≤ 2^k` and has
   residue degree 2 at `2^{k+1}`, 4 at `2^{k+2}`, …; the model prime `100129` (`k = 5`) is the split model at conductor 32 and *is itself* a
   degree-two prime at conductor 64; `r` (`k = 32`) is split 12 levels above the code's conductor and becomes degree two at `2^{33}`. So the
   non-split mechanism of (G1) is not a different prime's behaviour but the same prime's behaviour further up the fold: **every prime has
   a splitting horizon in the fold clock, above which its accidents acquire the mechanism of 16.4(b).** The code sits 12 levels below `r`'s
   horizon. This is the forbidden move I would take next for intuition: run the conductor-64 model at `100129` and watch (G1) switch on.

**The archimedean surrogate, run `[M]`** (conductor-32 model, `60 000` random hole sets, exact norms and the modulus at `ζ ↦ e(1/32)`).
`log₂ N(D(T))`: mean `44.6`, median `45.1`, but a heavy lower tail: `1%` below `20.5` bits, `0.1%` below `9.2`, minimum **`1.0`**, i.e. minors
of norm `2`, a unit times `(1 − ζ)`. The 30 smallest norms are 28 configurations with six antipodal pairs plus two singles, one with five,
one with four; among the `1 890` samples of norm below `2^{26}`, the pairs distribution is `5: 1168, 4: 472, 6: 185, 3: 54, 2: 11` against `3`
pairs as the mode of all samples. So **the small-value tail of the minor is exactly the near-exact family of 16.4(b)**, graded by the number
of antipodal pairs: the archimedean picture of the accidents at non-split primes is "the minor is small because the configuration is
nearly exact". Two consequences a proof *can* use: a minor of norm `2` is divisible by no odd prime, so those configurations are never
accidental anywhere; and no configuration with `N(D(T)) < r` can be accidental at `r` (a rigorous, negligible, exact-half-type statement).
At a single embedding the values are concentrated near zero relative to a uniform disc, `P(|σ_1 D| < ε·median) = 0.188, 0.039, 0.0043`
for `ε = 0.3, 0.1, 0.03` against `ε² = 0.09, 0.01, 0.0009`, the ratio growing like `log(1/ε)`: the density of a difference of products of
Gaussian-like sums, with a logarithmic cusp at zero. *What the move exposes:* at the archimedean place the accidents have a mechanism
(nearness to exactness) and a universal density (the cusp); at a split finite place they have neither, and the only bridge between
the two places is the height, which is the averaged theorem. The forbidden move shows, once more, that the field half is the statement
that the finite place at `r` sees nothing of the archimedean structure except through the symmetries. **The prize is not proved.**

**34.1 Move 9 run: the model prime past its own splitting horizon `[M]`** (`horizon_fold_c64.py`; `p = 97`, `v_2(p−1) = 5`, so split
at conductor 32 and of residue degree two at conductor 64, Frobenius `t ↦ 33t` on `Z/64`; hole sets of size 30 in `μ_{64} ⊂ F_{97²}`,
minor `e_3e_2 − e_4e_1`, `200 000` samples per stratum). *Control at conductor 32 (split):* generic hole sets, `2 070` accidents against
`200 000/97 = 2 062`. *Conductor 64 (degree two):* generic hole sets (at most 10 antipodal pairs), `20` accidents against `200 000/97² = 21.3`,
the rate `1/p²`; near-exact hole sets (14 antipodal pairs plus two singles at odd distance), `1 980` against `2 062`, the rate `1/p`;
Frobenius-fixed hole sets (`a` antipodal pairs on the odd positions plus a subset of `μ_{32}` on the even ones), broken down by `a` with
the exact zeros `a = 15` removed: rate `× p` = `0.92, 0.98, 1.06, 0.90, 0.93, 0.87, 0.93, 0.98, 0.95, 1.11, 1.17` for `a = 2, …, 12`, the
rate `1/p` of the local rule, rising to `1.31, 2.91` at `a = 13, 14` (even part of 4 and 2 points, the near-exact end) and `1.77, 3.13` at
`a = 1, 0` (even part of 28 and 30 points, i.e. the conductor-32 polygon minus 4 or 2 points, the other near-exact end, where the
subring factor has small norm and `97` is a frequent norm). **So for one and the same prime, folding one level past its splitting
horizon switches the accidents from the split law (`1/p` for everything) to the local rule of (G1) (`1/p²` generic, `1/p` on the
Frobenius-fixed and near-exact strata), with the two near-exact ends showing the small-norm enhancement of 16.4(b).** The fold clock
and the prime's arithmetic meet at `v_2(p − 1)`; for `r` that level is `2^{32}`, twelve folds above the code.

## 35. Restatements where the problem is clear, and what to explore `[P]`/`[D]`, 2026-10-19 (on the question "any intuition on what to explore? any re-statements of the conjecture where the problem is clear?")

**35.1 The minor is a Schur function `[P]`.** By the dual Jacobi–Trudi formula, `e_3e_2 − e_4e_1 = det[[e_3, e_4],[e_1, e_2]] = s_{λ}` with
`λ' = (3, 2)`, i.e. **`D(T) = s_{(2,2,1)}(T)`**, the Schur polynomial of the partition `(2,2,1)` evaluated at the hole set; in general the
rung-2 minor `e_A e_{B+1} − e_{A+1} e_B` is `± s_λ(T)` for the two-column partition with `λ' = (B, A+1)`, of weight `A + B + 1`, and the
rung-`a` rank conditions are `a × a` Jacobi–Trudi minors, Schur functions with `a` columns. Checked numerically (bialternant formula and
the Frobenius formula `s_λ = Σ_μ χ^λ(μ) p_μ/z_μ` with the `S_5` character of `(2,2,1)`, whose value `0` at the 5-cycle is why `p_5` is absent
and `F` of §25 depends on `p_1, …, p_4` only). By the involution `ω` (`e_j(T) = ± h_j(S)` for the agreement set `S`, since `Λ_T Λ_S = 1 − (−z)^N`),
`D = ± s_{(3,2)}(S)`. Consequences, all classical: (i) *the exact half in one line:* a hole set with `T = −T` is the eigenvalue set of a
unitary matrix `g` conjugate to `−g`; `s_λ(T) = χ_λ(g)` is a character of `U(126)` and `χ_λ(−g) = (−1)^{|λ|} χ_λ(g)`, so odd-weight
characters vanish on such `g`: the pairing lemma is "`|λ| = 5` is odd" (equivalently, Littlewood: `s_λ` on an alphabet closed under
negation vanishes unless the 2-core of `λ` is empty, and `(2,2,1)` has 2-core `(1)`). (ii) *The near-exact family:* `s_λ(U ∪ {a,b}) = Σ_μ
s_{λ/μ}(U) s_μ(a, b)` and for `U = −U` only the terms with `λ/μ` of empty 2-core survive, which is the factorisation of 16.4(b).
(iii) *The field half:* **the character `χ_{(2,2,1)}` of `U(126)` does not vanish modulo `𝔭_r` at any torsion element of order 256 (eigenvalue
set a 126-subset of `μ_{256}`) other than those conjugate to their negatives, up to `O(1)` exceptions.** Equivalently, in the Schur–Weyl
form: the `S_5`-character combination `Σ_μ χ^{(2,2,1)}(μ) p_μ(T)/z_μ` of the first four power sums of `T` is a unit at `𝔭_r`.

**35.2 Four restatements, each with the problem visible.**
- *Subset sums on the rational normal curve.* `P(T) = Σ_{y∈T} (y, y², y³, y⁴)`: the 126-fold subset sums of the 256 points of the
  moment curve at the 256th roots of unity in `F_r^4`. The conjecture: this `2^{252}`-point set meets the weight-5 hypersurface `s_{(2,2,1)} = 0`
  (in Newton coordinates) only at the antipodal-union sums, up to `O(1)`. "A specific exponentially large subset-sum set is in general
  position with respect to a specific hypersurface." Vinogradov's mean value theorem is the archetype of statements about subset sums
  of the moment curve, over `Z`; here the ambient is `F_r^4` and the points are torsion.
- *Berlekamp–Massey is not fooled.* The power sums `p_k(T)` are the syndromes; the minor is a `2 × 2` Hankel-type block whose vanishing
  is a spurious short linear recurrence at the window, a jump in the linear-complexity profile of the syndrome sequence, equivalently a
  degenerate partial quotient in the continued fraction of `Σ_{y∈T} 1/(z − y)` over `F_r`. The conjecture: the continued fraction of this
  rational function with poles at a 126-subset of `μ_{256}` has non-degenerate first partial quotients modulo `𝔭_r` except for the antipodal
  unions (where the function is odd and the expansion degenerates) and `O(1)` accidents. Niederreiter's exact count of sequences by
  linear-complexity profile is the random model here, and the full profile (all window positions = all rungs at once) is measurable.
- *No accidental Prouhet–Tarry–Escott pairs* (25.3): no two 126-subsets of `μ_{256}` with the same first four power sums modulo `𝔭_r`
  beyond those with the same power sums in `Z[ζ]`.
- *Signs* (30.3): the `2^{247}` real numbers `S'(t) = Σ_O η_{256}(t·d_O)` (Gauss periods of the polygon at the dilated minor values) have
  average below `2^{126}·256/r`.

**35.3 What to explore, in order of expected yield.**
1. *The full linear-complexity profile* of the syndrome sequences of hole sets at the model against Niederreiter's distribution: every
   rung's accident statistics at once, in a classical exactly-solved random model; any deviation would be a structure the single minor
   cannot see.
2. *The Schur-function calculus of the census.* Identify the partitions of all window minors (rungs `≥ 3`, several minors), use the
   2-core/2-quotient theory (Littlewood) to re-derive the exact zeros and collisions at every rung in one stroke, and the Cauchy identity
   `Σ_λ s_λ(T) s_λ(T') = Π 1/(1 − yy')` to express pair statistics of minors across configurations; this may give the two-minor
   coprimality statement of 10.4 a symmetric-function proof (the ideal `(s_λ(T), s_μ(T))` for two partitions), which is the open item
   above the horizon.
3. *Characters at torsion elements modulo `r`.* `χ_λ(g) mod 𝔭_r` for `g` of order 256 is, by Brauer, the Brauer character of the reduction
   mod `r` of the Weyl module at the `r`-regular element `g`; for `r > |λ|` the module stays irreducible and this is a tautology, but it
   places the field half inside modular representation theory of `GL_{126}(F_r)` at a semisimple element, where the vanishing of a Brauer
   character at a specific element is a question with its own literature (e.g. vanishing of character values of finite groups of Lie type).
4. *Cyclic sieving.* Reiner–Stanton–White evaluate `s_λ` at full sets of roots of unity as orbit counts; the subset versions
   (`T` a union of cosets, or a coset minus a few points) are the structured families, and a sieving formula for them would be the exact
   half of the near-exact family (16.4(b)) in closed form.
**The prize is not proved.**

## 36. Creating counterexamples, and the insight they give `[D]`/`[T]`, 2026-10-19 (on the question "intuition and insight? can you create counterexamples?")

**36.1 The recipe: a shared factor.** The skew expansion `s_λ(V ∪ W) = Σ_μ s_{λ/μ}(V) s_μ(W)` (35.1) shows exactly when a family of
configurations shares a factor in its minors: when all but one term vanish. For `V = U` antipodal and `W = {a, b}`, only `μ = (1)` and
`(2,1)` survive and both carry the factor `(ζ^a + ζ^b)`, so `D(U ∪ {a,b}) = (ζ^a + ζ^b)·x_U` with one `x_U ∈ Z[ζ_{N/2}]` for all pairs
`(a, b)`. Hence **any prime dividing `x_U` makes every `U ∪ {a,b}` accidental at once**: a clump of `C(N − |U|, 2)`-ish configurations
(`180 = 5.6` orbits at the model, about `8 600 = 34` orbits at the horizon) in place of independent events. For `|W| ≥ 3` several terms
survive with different `s_μ(W)` and there is no common factor; for `V` not antipodal all terms survive. So the near-exact family is the
*only* family with a shared factor of this kind, and the counterexamples one can build are: (a) *non-split primes* (16.4(b), 34.1):
the subring factor `x_U` is in a smaller ring where the prime has lower residue degree, so the whole near-exact family runs at `1/p`
instead of `1/p^f`; (b) *resonant split primes*: choose `p ≡ 1 mod N` dividing `N(x_U)` for one `U`, and that `U`'s clump appears at a
prime above `p`; (c) *the solvable prime* (27.2): at a Fermat prime the first-moment hyperplane has fewer accidents than random, zero,
by the carry structure; (d) *the counterexample field* `F_{q²}` (10.11): every descended word is accidental, by counting. These are
counterexamples to the **random model**, with the mechanism named in each case, and none of them is a counterexample to the
**conjecture**: (a), (c), (d) are outside its hypotheses (split prime, prime field, the quadric rather than a hyperplane), and (b) is inside
them and only changes the *dispersion*, not the mean, as 36.2 computes.

**36.2 Why (b) cannot be made dramatic at a split prime: dilution.** At a split prime the near-exact family hits at the random rate on
average (`Σ_U [𝔮 | x_U]·#pairs ≈ (#U/p)·#pairs`, the same as independent events), so it changes only the correlation structure: the
accident count is compound Poisson, with the clumps as the compounding. At the model, clumps of `5.6` orbits with `8 008/p` expected
clumps per prime raise the orbit-level variance from `147` to `150` at `p ≈ 10^5`, a `2%` overdispersion, within the measured `0.290/0.313`
(10.37). At the horizon the near-exact family is `2^{−114}` of all configurations and the expected number of clumps at `r` is
`2^{124}/r = 2^{−131}`: no clump. To make a visible counterexample at a split prime one would need a structured family that is a
*large fraction* of `X` and shares a factor, and the skew expansion says no such family exists beyond `|W| ≤ 2`. **That is the inverse
theorem of 16.2 in its constructive form: the only way to force accidents is a shared factor, shared factors come only from antipodal
cores with at most two singles, and that family is a vanishing fraction at a split prime.** A counterexample to the conjecture at `r`
would therefore have to come from a mechanism that is not a shared factor and not a subring, and I know of none; which is also the
honest statement of why the conjecture is not proved: "no mechanism" is what cannot be proved.

**36.3 The refinement the counterexamples force.** The error term of (G0) is not Poisson but compound Poisson: `acc_exc(𝔭) = Σ_{generic}
(independent) + Σ_{clumps} (size × indicator)`, with clump sizes given by the skew expansion (`C(N − |U|, 2)` for the two-singles family,
and the analogous counts for the symmetric families at non-split primes). The mean is unchanged; the variance gains the clump second
moment; at the horizon both corrections are below `2^{−100}` relative. The orbit-level Poisson law of 10.37 is exact in the limit where the
near-exact fraction vanishes, and the model's `2%` is its finite-size correction. *Construction run at the model (36.4).*

**36.4 The constructed counterexample, exhaustively counted `[T]`.** `U = {3,4,6,7,8,13} ∪ (+16)`, `x_U = E_2(U)² − E_4(U) ∈ Z[ζ_{16}]` has
`N_{16}(x_U) = 18 433`, a prime `≡ 1 mod 32`, so `x_U` generates a degree-one prime `𝔮` of `Z[ζ_{16}]` below two of the sixteen primes of
`Z[ζ_{32}]` above `18 433`. Exhaustive count of the minor's zeros at one fixed prime `𝔭` above `18 433` (`acc_count_c32_dump`): `40 208 =
11 440 + 28 768` against the random `25 575 ± 905`, an excess of `3 193` configurations, `99.8` orbits, **`3.5σ`**. The dump explains it: `2 880`
accidental configurations contain an affine image `13·U + c` of the designed union (the Galois conjugate `13` is the one whose prime
is the counted `𝔭`; conjugate primes carry conjugate clumps), i.e. the clump is rotation-closed and has `180 × 32/2 = 2 880` configurations
(the half-turn fixes `U`), `90` orbits, not the `5.6` of the naive count; by shape, the accidental configurations with six antipodal pairs
and two singles number `2 880` against `78` expected at random, and every other shape is at its random level (`160/107, 1472/1618,
6816/6673, 9952/10010, 6208/5839, 1280/1251`). So a split prime chosen as the norm of one shared factor shows a `3.5σ` excess made
entirely of the designed clump: **the recipe of 36.1 produces counterexamples to the random model at split primes on demand, and they
are exactly the near-exact clumps, nothing else.** Scaled to the horizon: a clump is `8 600 × 128 ≈ 2^{20}` configurations, `4 300` orbits, a
gigantic deviation from the Poisson mean `2^{−11}` if it occurred, and still `2^{106}` times too small to threaten the weak form; the
expected number of clumps at `r` is `2^{−130}`. The counterexamples refine the conjecture's error term (compound Poisson, 36.3) and leave
its weak form, and the prize, untouched.

## 37. Three measurements that correct the picture `[T]`/`[X]`, 2026-10-19

**37.1 The local rule (G1), tested exactly at conductor 16 `[T]`, and refined `[X]`.** `local_rule_c16.py`: all `8 008` hole sets of size 6
in `μ_{16}`, each classified by the stabiliser `G_T ≤ (Z/16)^×` of the ideal `(D(T))` (`σ_u(D)/D` a unit), then exact accident counts at
every prime below 3000 by residue degree (`49` of degree 1, `161` of degree 2, `219` of degree 4), against the rule's rate `p^{−f'}`,
`f' = |Dec|/|Dec ∩ G_T|`. Stabiliser classes: trivial `5 120`; full Galois group `2 032`; `⟨7⟩ 320`; `⟨15⟩ 256`; `⟨3⟩ = {1,3,9,11}` `192`;
`{1,7,9,15}` `32`; exact zeros `56`. Results (observed / predicted): degree 1: trivial `704/675`, `⟨15⟩` `32/34`, `⟨7⟩` `16/42`, full `0/268`,
`⟨3⟩` `0/25`; degree 2: `⟨7⟩` `80/89`, `⟨15⟩` `32/40`, `{1,7,9,15}` `16/16`, trivial `224/131`, full `0/1036`, `⟨3⟩` `0/25`; degree 4 (dominated by
`p = 3, 5`, outside the regime): `⟨3⟩` `96/140`, trivial `0/72`, full `0/2443`. So: **(i)** the generic class at split primes and the
classes `⟨7⟩, ⟨15⟩, {1,7,9,15}` at degree 2 follow the rule; **(ii)** the fully Galois-stable class never hits any odd prime: its `2 032`
minors are units times powers of `1 − ζ` (a quarter of all configurations at this tiny model; `0.063%` at conductor 32, `25` of `40 000`
sampled, twenty of them six-pair near-exact; negligible at the horizon), **a provable never-accidental family** that the rule must list
separately; **(iii)** the class `⟨3⟩` hits only at primes whose decomposition group *equals* its stabiliser (degree 4 with `Dec = ⟨3⟩`),
never at split or degree-2 primes: the stabiliser of the ideal is not the right invariant, the right one is the set of decomposition
types of the primes that can divide the minor at all, which is finer; **(iv)** the generic class at degree-2 primes is `1.7×` the rate
`1/p²`, concentrated in the pair-free shape (`160` against `36`), each hole set hit once (no clumps): at this model the minors have
norms comparable to `p²`, so the divisibility of a 20-bit integer by a 20-bit prime square is not a `1/p²` event; the conductor-32
degree-2 test (16.4(b), `20` against `18` at `p ≈ 2 000`–`3 300` with norms `45` bits) is the valid one. **So (G1) is confirmed where the
minors are large relative to the prime and the stabiliser determines the residue degree, and must be restated with the allowed
decomposition types of the minor's prime factors, with the 2-smooth family excluded, and with the small-norm regime excluded.**

**37.2 The Hankel profile of the power sums has a large exact half of its own `[T]`.** `hankel_profile_c32.rs`, all hole sets at
`p = 100129`, `H_k = det(p_{i+j+1})_{i,j<k}`: zeros `21 040, 5 024, 17 008, 5 360, 33 968, 22 928, 470 864` for `k = 1..7`, of which the antipodal
unions (`11 440`, forced for odd `k` by the checkerboard rank bound) account for `11 440, 0, 11 440, 48, 11 440, 16, 11 440`, leaving excesses of
`2.0, 1.1, 1.2, 1.1, 4.8, 4.9, 97.6` times the random `|X'|/p = 4 708`. The `k = 7` zeros are concentrated in configurations with many
antipodal pairs (rate `0.34%, 0.82%, 3.9%` at `m = 4, 5, 6` pairs, Python sample, against `0.001%` random): the pair part of the Hankel
matrix lives in the checkerboard subspace of rank at most 6, and few singles leave an exact or near-exact rank deficiency that my count
did not classify. So the Berlekamp–Massey / linear-complexity restatement of 35.2 has an exact half far larger than the antipodal
unions, growing with the order, and the window minor (a Schur function with the pairing lemma as its entire exact half) is the right
object precisely because its exact half is the smallest. The random model applies to the Hankel statistics only after that exact half is
removed, which has not been done.

**37.3 What the three corrections say together.** Every structured deviation found today has the same two shapes as before: a
subring or a symmetry (the decomposition types of the minor's prime factors, the Hankel checkerboard rank), or a small norm (2-smooth
minors, the small-norm regime). None is a mechanism at a large split prime, and the generic class at split primes is at the random
rate in every test (`704/675` here, `2 070/2 062` at 34.1, the orbit-level Poisson of 10.37). The honest state of (G1): correct in its
generic stratum and in the strata where the stabiliser fixes the residue degree, needing a finer invariant for the rest, and never
contradicted at a split prime of a prime field by anything but small-norm configurations, which cannot be accidental at `r` at all.
**The prize is not proved.**

## 38. Meta-insight: what is going on, in the language of mathematics and physics `[D]`, 2026-10-19 (on the request "meta-insight on the deeper nature of math and physics that intuitively explain what is going on")

**38.1 Order is proved by construction, disorder by counting.** Everything proved in this campaign is a mechanism: a symmetry
(rotation, Galois, the half-turn), a conserved quantity (the exact zeros, which are Noether's theorem for the fold: the half-turn is a
symmetry of the clock and the antipodal unions are its conserved charge), a carry (the 2-adic digits), a subring. Everything
conjectured is an absence of mechanism. Mathematics has one way to prove an absence: count. Borel proved that almost every real
number is normal; nobody has proved that `π`, `e` or `√2` is normal, and the only numbers proved normal are built to be. The conjecture is
exactly "`r` is normal with respect to the polygon's moment map": the averaged theorem (12.2) is Borel, the prize is "prove `π` is normal",
and the known non-normal numbers (rationals, Liouville numbers) are the structured ones, the subfields and symmetric families of this
problem. The same shape appears in Kolmogorov complexity (most strings are incompressible; no specific long string can be proved so,
Chaitin), in spin glasses (the free energy self-averages, but every theorem is "for almost every sample"; the prize asks about one
sample of the disorder, 10.40), and in complexity theory, where it has a name: **derandomisation.** The conjecture says that one explicit
function, the minor modulo `r`, fools one explicit test, the hypersurface count, as a random function would; proving that an explicit
function fools a test is the content of pseudorandom generators, and the general form of that statement is equivalent to circuit
lower bounds (Nisan–Wigderson, Impagliazzo–Wigderson). The field half is a derandomisation of the averaged theorem, and
derandomisation is where "explicit" meets "random", the hardest frontier the subject has.

**38.2 Crystal and gas, and the two primes.** The ramified prime 2 is the crystal: digital, carries, exactly solvable, zero temperature
(every polygon point is `1` modulo `1 − ζ`, Pascal's triangle is the whole minor), and the fold is the crystal's own clock, a Bernoulli
shift whose non-generic points are the polygon. A split prime is the gas: a structureless heat bath at temperature `ln r`, with no
subfield to serve as a reservoir with structure, so that the only thing one can say about it is the negative "it has no subfield", which
sum–product turns into estimates and no further. The problem sits at the critical line between them (cost equals entropy, 10.1), and
it is isothermal along the fold (28.3): the exact half is the adiabatic motion of the crystal's states, the accidents are the gas's
fluctuations, quenched in one sample. Physics has a complete theory of crystals and a statistical theory of gases; it has no theory of
one gas sample, because it never needs one. The prize needs one.

**38.3 The uncertainty principle, and why the proof must be about interference.** The Dirichlet-frequency lemma (26.3) is Heisenberg:
`2^{252}` configurations in a space of `2^{255}` frequencies cannot be concentrated in both, so some Weyl sums are necessarily large
(`2^{128}` against the `2^{126}` allowed), and any argument using only the *amplitudes* of the sums, which is every classical bound, Weyl,
Mauduit–Rivat, transference, the max-type Fourier property, is two bits short at exactly the horizon, where `|H| = log₂ p`. A proof has to
use the *phases*: the signs of `2^{247}` real sums (30.2) must interfere destructively to the square root, which is the Theodorus spiral
(27.4), each step orthogonal to the running sum, Pythagoras accumulating. The Riemann hypothesis has the same shape (the signs of the
Möbius function cancel to the square root in every window), and the only place the subject has ever proved such an interference
statement at a single prime is Weil's, where a variety supplies the phases through cohomology: a mechanism for the interference. The
configuration scheme is zero-dimensional and supplies none. So the conjecture is a quantum statement (interference) about a classical
object (a set of points), with no Hilbert space in sight; the symmetry group that does exist, `U(126)` × rotation × Galois, through the
Schur function (35.1), governs the exact half completely and the field half not at all, because the environment, the prime, breaks the
symmetry without replacing it by another.

**38.4 What this says about the prize, and about how to think.** The prize asks for the first of its kind: a proof that a specific
large explicit object is typical, without averaging, without a variety, without a subfield to exclude it from. That is not a gap in the
campaign's cleverness, it is the current boundary of what mathematics can certify: normality of a specific constant, incompressibility
of a specific string, pseudorandomness of a specific generator, typicality of a specific disorder sample are all open for the same
reason. The intuitions that drove the exploration, frequencies, octaves, roots, dilation, the geometric series, the carry, were right
about the crystal and found everything there is to find in it, including its clock and its conserved charges; the gas has nothing to
find, and that is its nature, not a failure of the search. If the prize is ever proved as posed, it will be because someone finds a
mechanism for interference in a prime field at the square-root scale, a sum–product theorem at full strength, and that would be a
larger event than the prize. Until then the honest statement is the one this note makes: true, measured, explained in every instance
where it can be measured, and provable only on average. **The prize is not proved.**

## 39. Seeing it statistically, as STARK soundness is statistical `[D]`/`[M]`, 2026-10-19 (on the question "can we see statistically, e.g. as STARKs are statistical?")

**39.1 The soundness is already a statistic, and the field half is its worst case.** FRI/STARK soundness is a probability over the
verifier's randomness: the folding challenge `γ ∈ F_r` and the query positions. The proximity gap says that for a line `(u, w)` committed
by the prover *before* `γ` is drawn, the probability over `γ` that `u + γw` is within `δ` of the code is at most `ε` unless the line is a
witness of closeness. So the census of bad parameters *is* the statistic, `ε = #bad γ / r`, and the field half is `max over lines` of that
statistic `≤ 2^{−128}`: a uniform bound on a type-I error over all adversarial hypotheses. Statistics proves "most": for a random line the
expected number of bad `γ` is `2^{−3}` and concentration makes almost every line safe (23.2); the adversary chooses the line, so the
union bound over `r^{2n}` lines fails and must be replaced by the exact census of the structured lines, and the field half is the
statement that no line beyond the structured ones is adversarial, which is a worst-case (adversarial-robustness) statement, not a
statistical one. This is the same split as everywhere in the note: the statistic over `γ` is the gas, the adversary's line is the one
sample.

**39.2 Where statistics can legitimately enter: randomise the public parameters.** The protocol's only randomness is the verifier's;
the prime, the polygon and the code are fixed public parameters, and the adversary knows them. If instead the prime is drawn at setup
from the admissible family (`p = k·2^{32} + 1` prime, 255 bits; there are about `2^{216}` of them, sampling one is a Pocklington
certificate away), the averaged theorem of 12.2 applies: for all but a `2^{−63}` fraction of such primes every monomial pencil has at most
`|Z_0| + 2^{126}` horizon accidents, so **a random-prime STARK is provably sound at the answer point for the structured census, with a
`2^{−63}` loss, by a theorem that exists today.** The adversary cannot steer the prime if it comes from public randomness, which a
transparent protocol has anyway. **`[X]` 2026-10-19: "the structured census" overstates 12.2, which covers the horizon level (256) only; the
levels 512 and up need the two-minor coprimality (F), measured at the model (10.4) and unproved, and layers three and up are open; the
random-prime theorem is for the horizon census, see 54.** What this does not buy is (L1) for general lines (24.2, 28.2), the same gap as at `r`, and it costs the
FFT-friendly fixed field that implementations rely on. It is the one place where "statistical" removes the quantifier the prize forbids
without changing the statement's meaning for a deployed system, and it is, in my judgement, the honest engineering reading of the whole
campaign: the fixed prime is a convenience that the proof cannot afford, and a random admissible prime is as good for the protocol and
far better for the proof.

**39.3 What can be seen statistically at `r` itself `[M]`** (`stat_at_r.py`, random 126-subsets of `μ_{256} ⊂ F_r`, the minor `s_{(2,2,1)}(T)`
modulo the prime above `r`). The zero count is invisible to sampling (`2^{−3}` expected among `2^{252}`), but the distributional content of
(G0) at coarse scales is testable: uniformity of the residue in `1 024` bins, the low-frequency Fourier coefficients `Σ e(tD/r)`, the
16th-power residue classes, the small-value tail `P(D < r/2^k)`. *Results* (`stat_at_r.out`, `300 000` samples, `8 · 10^7` field multiplications at 255 bits): uniformity
`χ²/dof = 0.972` over `1 024` bins (largest bin deviation `3.5σ`, as expected for 1 024 bins); low-frequency Fourier coefficients
`|Σ e(tD/r)|/√n` for `t = 1..63`: mean `0.849` against the random `0.886`, largest `2.39`; 16th-power residue classes `χ²/dof = 1.42` on 15 degrees
of freedom (largest deviation `2.2σ`); small-value tail `P(D < r/2^k) = 0.5016, 0.2509, 0.1249, 0.0621, 0.0309, 0.0155, 0.0078, 0.0039` for
`k = 1..8` against `2^{−k}`. **At the real prime, the minor's residue is uniform on every scale a sample of this size can see: in bins
of width `r/1024`, at every frequency below 64, in every power-residue class, and in the tail down to `r/256`.** This is the first
measurement of the conjecture's object at `r` rather than at a model; it cannot see the zero count, and it sees no resonance anywhere
above it. The accident conjecture is the statement that this uniformity continues down to width `1`, i.e. to scale `2^{−255}`, where the
sample can never look and where the Dirichlet frequencies of 26.3 live.

## 40. Why orbits, harmonics, resonance and periodicities appeared, in one picture `[D]`, 2026-10-19 (on the question "do you understand why orbits showed up here? what about harmonics, resonance, periodicities?")

**40.1 The configuration is a signal and the moments are its harmonics.** A hole set `T ⊂ μ_N` is a measure on the circle, and its
power sums `p_k(T) = Σ_{y∈T} y^k` are its Fourier coefficients: `p_k(T) = \hat{1_T}(k)`, the `k`-th harmonic. The moment map of §25 is the
Fourier transform of the configuration, and the minor is a polynomial in its **first four harmonics**, weighted-homogeneous of weight
5: `F = Σ_{a+2b+3c+4d=5} c_{abcd} p_1^a p_2^b p_3^c p_4^d`, a sum over the ways the modes `1, 2, 3, 4` can combine to total frequency 5, which
is the resonant manifold of a five-wave interaction, and the coefficients are the `S_5` character of `(2,2,1)` at the cycle type
`1^a 2^b 3^c 4^d` divided by `z_μ` (the Frobenius formula, 35.1; the 5-cycle is absent because its character vanishes). So the window
minor is literally a resonant five-wave coupling of the four lowest harmonics of the configuration, and the accident condition is that
this coupling vanishes modulo `r`.

**40.2 Why orbits.** Rotation `T ↦ cT` multiplies the `k`-th harmonic by `c^k` (a phase shift of the signal), hence the weight-5 coupling by
`c^5`, a unit; so the accident condition is invariant under the clock's own symmetry group, accidents come in full rotation orbits, and
the Poisson law lives on the quotient, the configurations modulo the symmetry (10.37). The Galois dilations `T ↦ uT` permute the
harmonics (`k ↦ uk`) and carry the accident set at `𝔭` to the accident set at `σ_u^{−1}𝔭`: orbits across the conjugate primes. Symmetric
configurations have smaller orbits (the antipodal unions are fixed by the half-turn) and sit on the locus where the character vanishes:
a half-turn-symmetric signal has no odd harmonics, so `p_1 = p_3 = 0` and every monomial of odd weight dies, which is the pairing lemma
once more, now as the elementary fact that a period-2 signal has only even Fourier modes. Orbits, then, are the gauge volume of the
problem: counting configurations instead of orbits overcounts each state by the order of its symmetry, exactly Gibbs's `N!`, and the
dispersion index equal to the rotation order was the first sign of it.

**40.3 Why resonance.** A prime resonates with the polygon when its additive structure aligns with the polygon's multiplicative one.
Three alignments exist and all three were found: (i) *Frobenius resonance*, at non-split primes, where `t ↦ pt` is an extra symmetry of
the harmonics (at degree two it flips the sign of the odd modes) and accidents acquire the local rule (16.4(b), 34.1, 37.1); (ii)
*digital resonance*, at Fermat-factor primes, where `2` generates the polygon and the harmonics are binary digits, the linear statistics
become exactly solvable and the Fourier property is a geometric series (27), while the nonlinear coupling stays random; (iii) *norm
resonance*, at a prime dividing a shared factor `x_U`, where one near-exact family's coupling vanishes in a clump (36). At `r` none is
present: `r` is split, `2` has index 16 with a sparse polygon progression (20.3), and `r` divides no shared factor with probability `1 −
2^{−130}`; the sampled spectrum of the minor at `r` is flat at every visible frequency (39.3). The Dirichlet frequencies (26.3) are the
accidental resonances of individual Weyl sums that pigeonhole forces at every prime; they are not an alignment of structures, and their
cancellation in aggregate is the conjecture.

**40.4 Why periodicities.** Three periods govern the problem and their commensurability is the whole setting: the polygon's `N = 2^{20}`
(the frequency grid), the field's `r − 1` (the period of `F_r^×`), and the condition `N | r − 1` that makes the code exist, which says the
polygon's harmonics are harmonics of the field: *the code is a resonant mode of the field.* The 2-adic depth `v_2(r − 1) = 32` is the number
of octaves the field supports; the code uses 20 of them, the twelve unused ones are the overtones above the code where `r` is still
split, and at the 33rd the Frobenius resonance switches on (34.1). The period of the binary expansion of `1/r` is `(r−1)/16`, and the
polygon samples it at step `2^{231}`, a quasi-periodic sampling with no digital structure. The Weyl spectrum is periodic under the polygon's
multiplicative action (`S'(ct) = S'(t)`) and the Mellin spectrum lives on `F_r^×/μ_N` (30.2): the fundamental domain of the periodicity is
the space of frequencies modulo the polygon, `2^{247}` real numbers at the horizon, which is the object the proof must control. So:
orbits are the symmetry, harmonics are the coordinates, resonance is alignment with the prime, periodicity is the commensurability
that defines the code; the exact half is the part of the signal fixed by the symmetry, and the field half is the claim that the lowest
four harmonics of a random subset of the grid, coupled resonantly, do not vanish modulo a prime that resonates with nothing. **The
prize is not proved.**

## 41. Is there a general proof, and what induction, deduction, trigonometry or series can do `[D]`, 2026-10-19 (on the question "do we have the general proof that covers all cases? otherwise can we use induction/deduction or some other technique, like trigonometry or series?")

**41.1 No.** The general statement is (G0)/(G1) of §26; it is proved on average over primes (12.2), in every structured stratum where the
stabiliser fixes the residue degree (37.1), for the exact half everywhere (pairing lemma, Schur/2-core, 35.1), and nowhere at a single
split prime beyond the trivial `2^{126}`-free families (2-smooth minors, norms below `r`). What follows is what each named technique does
and where it stops, so that none is tried twice.

**41.2 Induction.** (i) *On the level (conductor):* the fold `T ↦ T²` maps the `2k`-th harmonic of `T` to the `k`-th harmonic of `T²`, so the
minor at level `2N` (harmonics `1..4` of `T`) and the minor of the folded configuration (harmonics `2, 4, 6, 8` of `T`) share no data; the
exact half lifts through the tower (antipodal unions fold to antipodal unions, the Hensel dichotomy, §391) and the accidents are
independent across levels (12.3, conservation of excess 10.1). Induction on the level proves the exact half and cannot touch the field
half. (ii) *On the number of points:* `p(T ∪ {y}) = p(T) + (y, y², y³, y⁴)`, so the moment vector performs a random walk on `F_r^4` with
steps on the moment curve, and the accident count is the probability that a 126-step walk ends on the hypersurface `V_F`: a **local limit
theorem** for a walk with 256 possible steps. Local limit theorems are proved through characteristic functions, which here are the
products of cosines of §20, and the error term is the Fourier mass of the target set, `r^{(B+1)/2}` for a hypersurface (25.3): the
induction on points is the abelian transfer matrix (31.1a) and fails by the Deligne factor. (iii) *Density increment (the induction of
additive combinatorics):* if the accident set is denser than random in a sub-cube (a partial configuration fixed), find a smaller
sub-cube where it is denser still, and stop at a structured family; this is the right *form* of the inverse theorem of 16.2, and it
needs `126` bits of increments from relative density `2^{−126}` to `1` without losing more than a constant per step, where every known
increment lemma loses far more (15.2, 18). (iv) *On the prime (Hensel):* lifting from `𝔭` to `𝔭²` is the Gross–Koblitz digit expansion;
the first digit is the accident and is the unknown; higher digits are harder (13.1).

**41.3 Deduction.** From a stronger principle: (G0) deduced from a square-root sum–product theorem for the subgroup `μ_{2^{20}}` (15.3), or
from a Katz–Sarnak-type equidistribution for the family of real Weyl sums with a sheaf of rank `2^{252}` (32.1), or from a Wiles-shaped
pair (inverse theorem + non-existence, 33.3). Each is a deduction from an unproved statement of the same strength; the one that is
weakest as a hypothesis is the sum–product one, which is why 14.4 named it. Deduction from the Riemann hypothesis: not possible (32).

**41.4 Trigonometry.** The fold is the Chebyshev map on the real subfield, `2cos θ ↦ 2cos 2θ = T_2(2cos θ)`, and the campaign's exact-half
certificates are Chebyshev–Pell identities (the Pythagorean fold-plane relation, fold-calculus checkpoint): trigonometry *is* the exact
half. The field half in trigonometric form is the real Weyl sum `S'(t) = Σ_O η(t d_O)`, a sum of Gauss periods `η(x) = Σ_{c∈μ_N} cos(2πcx/p)`
(30.2), and the Fourier property is a product of cosines over the polygon (20.1); the available bounds for trigonometric sums over a
multiplicative subgroup are Bourgain–Glibichuk–Konyagin, at power strength, and the Dirichlet frequencies show that no bound on the
individual cosines or periods can reach the square root (26.3). Trigonometry names the object exactly and supplies the exact half; for
the field half it supplies the same estimates as everything else.

**41.5 Series.** (i) The geometric series `Π(1 + x^{2^j}) = (1 − x^{2^N})/(1 − x)` is the complete solution at Fermat-factor primes for the
linear statistics (27.1–27.2) and says nothing at `r`, where the polygon samples the binary expansion sparsely. (ii) The locator's
logarithmic series `log Λ_T = Σ (−1)^{k+1} p_k z^k/k` is the harmonic expansion (40.1), the reason the minor is a function of four
harmonics. (iii) The Dirichlet series of the accident counts over primes (10.26) has the Mertens law as its main term, proved on
average; it has no Euler product and no functional equation, and its single coefficient at `r` is the question. (iv) The `r`-adic series
of Gross–Koblitz gives the Jacobi sums as `Γ_r` at dyadic rationals, exact and uncomputable at 255 bits (13.1), and the explicit Jacobi
sums (§13) are now known as ring elements instead. (v) The fold-telescoping series over rungs (the user's geometric-series thesis of
2026-10-04) sums the exact census exactly; the accidents do not telescope because they do not lift. So: series solve the crystal
(exact, digital, telescoping) and describe the gas only through averages.

**41.6 The one technique not yet tried, and why.** A **large-deviation / entropy argument on the walk** of 41.2(ii): instead of the
characteristic function, bound the probability that the 126-step walk on the moment curve ends on `V_F` by the entropy of the set of
paths with a given endpoint. Over `Z` or `C` this is the Vinogradov mean-value method (Bourgain–Demeter–Guth), which proves the
sharp count of PTE-type solutions by decoupling, a *non-Fourier* method that reaches the square root for the moment curve over the
integers. Its finite-field version at a single prime does not exist, and the reason is the same as everywhere: decoupling uses the
archimedean geometry of the curve (curvature, scales), and modulo `r` there is no geometry below scale `1`. But decoupling is the only
known technique that proves square-root-type counts for the moment curve by a mechanism other than Fourier amplitudes, which is the
exact profile of what 26.3 says the proof must be; if there is a general proof of (G0) within reach of present ideas, it is a
finite-field decoupling theorem for the moment curve at the roots of unity, and nobody has one. **The prize is not proved.**

## 42. Finite-field decoupling for the moment curve, attempted `[D]`/`[T]`, 2026-10-19 (on the request "attempt finite-field decoupling for the moment curve")

**42.1 What it would be.** Over `R`, Bourgain–Demeter–Guth decouple the exponential sum over the moment curve `γ(t) = (t, …, t^k)` into
its restrictions to small arcs, with `ε`-losses per scale, and Vinogradov's mean value `J_{s,k}(N) = #{Σ_{i≤s} γ(x_i) = Σ γ(y_i), x, y ≤ N}
≈ N^s + N^{2s − k(k+1)/2}` follows. The polygon's version: `H = μ_N ⊂ F_p`, `J_{s,k}(H) = Σ_v r_s(v)²` with `r_s(v) = #{(x_1..x_s) ∈ H^s :
Σ γ(x_i) = v}`; the conjecture's second-moment form is `J_{126,4}` on *sets* (distinct points, 25.3). The scales are the fold tower:
`H = μ_{N/2} ⊔ c·μ_{N/2}`, and on the coset `γ(cy) = D_c γ(y)` with `D_c = diag(c, c², c³, c⁴)`, so the curve on each coset is a diagonal-linear
image of the curve on the subgroup, a self-similarity under the fold. A decoupling inequality along the tower would bound `J(μ_N)` by
`J(μ_{N/2})` with a constant per level, and `20` levels give `C^{20}`: a *power* loss unless `C = 1 + o(1)`, which in BDG comes from
flatness at small scales. Here the base of the induction is `J_{s,k}(μ_{2^j})` for small `j`, and that is where the attempt stops.

**42.2 The base case is the 2-adic shadow `[T]`.** Measured (`vinogradov_c32.py`, `N = 32`, `p = 100129`, all ordered tuples, exact
decomposition into diagonal, exact-in-`Z[ζ]` (PTE) and accidental-mod-`p`):

| `s` | `k` | `J_{s,k}` | diagonal | exact | accidental | random accidental `N^{2s}/p^k` |
|---|---|---|---|---|---|---|
| 2 | 1 | 2 976 | 2 016 | 960 | **0** | 10.5 |
| 2 | 2–4 | 2 016 | 2 016 | 0 | 0 | ≤ 0.0001 |
| 3 | 1 | 487 040 | 187 520 | 259 200 | **40 320** | 10 724 |
| 3 | 2 | 187 520 | 187 520 | 0 | 0 | 0.1 |
| 4 | 1 | 124 972 960 | 22 889 440 | 67 999 680 | **34 083 840** | 10 980 951 |
| 4 | 2, 3 | 22 921 696 | 22 889 440 | 32 256 | **0** | 110, 0.001 |
| 4 | 4 | 22 889 440 | 22 889 440 | 0 | 0 | 0 |

The accidental part is *not* at its random value for small `s`: at `k = 1` it is `0` against `10.5` (`s = 2`), `3.8×` the random value
(`s = 3`, and exactly `8! = 40 320`, a structured family), `3.1×` (`s = 4`); at `k = 2`, `0` against `110`. The reason is that `J_{s,1}` counts the
additive relations `x_1 + … + x_s ≡ y_1 + … + y_s mod p` among roots of unity, i.e. which short cyclotomic sums vanish modulo `p`, which
is the **2-adic shadow** of 10.25(ii) (the table of residues of `1 + ω^m` and their ratios): a handful of accidental relations at a given
prime, each generating a large orbit under rotation and permutation (`8!`), and no relation at all for the shortest sums at this prime.
So the small-`s` inputs of any decoupling induction are structured and prime-specific, the random model applies only once the number
of free points is large (the `126`-subsets, 10.37), and the per-level constants of a fold-tower decoupling would be the resonance
content of the prime, not a universal `1 + o(1)`. (For comparison the known bound at `s = 2`, `k = 1`, Heath-Brown–Konyagin's
`|H|^{5/2} = 5 792`, is twice the truth `2 976` here; the conjectured `|H|^{2+ε}` for the additive energy of a multiplicative subgroup is the
`k = 1, s = 2` case of finite-field decoupling and is itself open.)

**42.3 Verdict.** Finite-field decoupling for the polygon's moment curve has a natural formulation along the fold tower with exact
self-similarity between levels, and it fails at its base: the lowest level is the additive energy of the polygon modulo `p`, whose
accidental part is the arithmetic of the prime (resonant relations among few roots of unity), not a flat-arc triviality. BDG's induction
starts from nothing and ends at the square root; the finite-field version would start from the prime's shadow and could at best
propagate it. The one true statement it leaves is structural: the accidents of the conjecture (many free points) and the resonances of
the shadow (few points) are the two ends of one hierarchy `J_{s,k}`, with the random model valid at the top and the arithmetic
visible at the bottom, and no inequality is known that connects them. **The prize is not proved.**

## 43. Properties and formulas of the gas, and which of them bound `[D]`/`[P]`, 2026-10-19 (on the question "what properties/formulas on the gas can we use, that would help understand the conjecture and even provide a bound?")

**43.1 Sum rules (exact identities).** With `h(v) = #{T : D(T) ≡ v mod 𝔭}` and `S(t) = Σ_T e(tD(T)/p)`: Parseval `Σ_t |S(t)|² = p Σ_v h(v)²`;
the accident count `h(0) = (1/p) Σ_t S(t)`; the collision count `C_𝔭 := #{(T, T') : D(T) ≡ D(T')} = Σ_v h(v)² = (1/p) Σ_t |S(t)|²`; and the
**energy bound** `h(0)² ≤ Σ_v h(v)² = C_𝔭` (Cauchy–Schwarz: the occupancy of the zero cell is at most the square root of the pair energy).
Measured at the model (30.2): all exact.

**43.2 The one gas formula that bounds, with its room `[P]` — `[X]` 2026-10-19: the room claimed here is wrong, the diagonal of the collision count was omitted; see 52.1 (the bound is `√(κ|X|) = 2^{128.9}`, 2.9 bits short).** By 43.1, `acc(𝔭) ≤ √C_𝔭`. The exact collisions (classes of `κ ≈ 70`
configurations with equal minors in `Z[ζ]`, the virtual pairing) must be quotiented first: on the classes `X̄ = X/∼`, `|X̄| = |X|/κ`, with
`h̄` the class histogram, `acc = κ·h̄(0) ≤ κ √(Σ_v h̄(v)²)`. If the class collision count is at its random value, `Σ_v h̄(v)² ≈ |X̄|²/r + |X̄|`,
then `acc ≤ κ·|X̄|/√r·(1 + o(1)) = |X|/√r = 2^{251.6 − 127.5} = 2^{124.1}`, **inside the weak form's `2^{126}` with `1.9` bits of room.** So
the weak form follows from the **second-moment form of the conjecture at `r` alone** (collisions between exact-collision classes at most
`2^{3.8}` times random), which is 10.7's second-moment form, and the Cauchy–Schwarz step costs nothing that the room cannot pay. Two
features make this the right formula: it is an `L²` statement, so the uncertainty principle (26.3) does not obstruct it (individual Weyl
sums of size `2^{128}` are allowed; only their *energy* `Σ_t |S(t)|²` must be at most `1.3·p|X|`, and the random model has `2^{225}` such
large sums with total energy well inside), and `L²` is the regime of the large sieve, of Vinogradov's method and of decoupling. What it
does not change: the collision count is the count of pairs on a common fibre of the degree-5 map `F∘P`, and bounding it through the
four-moment Vinogradov count loses the fibre size (`C_𝔭 ≤ r³·J_{126,4}`, Cauchy–Schwarz over fibres), while bounding it through the
Fourier transform meets the Deligne factor of the hypersurface (25.3). The energy is the right target and it is as open as the count.

**43.3 The moment hierarchy, and why only the second moment has room.** The `k`-th collision statistic (`k`-tuples with
`D(T_1) ∓ … ≡ 0`) has random size `|X|^k/r` and bounds `acc` by its `k`-th root; the weak form needs the root `≤ 2^{126}`, i.e. the statistic
`≤ 2^{126k}`; the ratio random/needed is `2^{125.6k − 255}`: below one only for `k = 2` (`2^{−3.8}`). Higher Gowers-type moments have no
room; the first moment is the count itself; the second is the unique usable formula. Over *primes* the hierarchy is different: the `k`-th
moment `Σ_p acc(p)^k` is the `k`-fold gcd mass of the minors (12.5), the first is the mass theorem (12.2, exceptional density `2^{−104}`),
and the second would need the pair-gcd mass, which the resultant bound (17.5) overestimates by `2^{40}`; the random model says the
pair-gcd mass in the window is `2^{240}` pairs sharing a prime, negligible per prime, i.e. the gas is ideal to second order over primes,
unproved.

**43.4 Virial corrections `[D]`.** The gas is not ideal in the configuration variable: it is compound Poisson, with clumps given exactly by
the skew Schur expansion (36.1), `C(N − |U|, 2)`-fold for an antipodal core with two singles, rotation-closed (36.4); the second virial
coefficient of the accident count is the clump second moment, `2%` at the model and `2^{−100}` relative at the horizon. The equation of
state is cost = entropy at every level (10.1): the free energy is zero along the isothermal fold (28.3). The equipartition statement, the
minor's residue uniform at every scale, holds at `r` down to `r/1024` and frequency `63` (39.3); the conjecture is equipartition at scale `1`.

**43.5 Bounds from below (what the gas cannot do).** The Dirichlet-frequency lemma (26.3): some Weyl sums are at least `2^{128}`, so no
`L^∞` bound closes; Parseval then forces `Σ_t |S|² ≥ 2^{256}·#{Dirichlet frequencies}`, consistent with the energy budget only because
those frequencies are few. The never-accidental families (2-smooth minors, norms below `r`, 37.1) are rigorous lower bounds on safety
of measure zero. **The prize is not proved.**

**42.4 The base case is the short-vector structure of the prime ideal, and it does not propagate `[T]`/`[D]`.** For the 100 split primes
near `4.7·10^7` with exact orbit-level accident counts (10.37), the base-case energies `J_{s,1}(μ_{32} mod p)` were computed exactly
(`base_vs_top.py`): the accidental part is `0` at all 100 primes for `s = 2` (random `0.02`) and for `s = 3` (random `22.8` per prime, a
deficit: the naive `N^{2s}/p` counts ordered tuples, while an accidental relation is one short vector of `𝔭` with a large symmetry orbit,
and the expected number of *relations* is far below one), and nonzero at exactly one prime for `s = 4`: `p = 47 027 329`, where `322 560 =
8!·8` accidental solutions come from one relation class, `ζ + 2ζ² + ζ^{24} ≡ 2 + ζ^4 + ζ^6`, whose difference `ρ` has norm `2·p`: **the
resonant prime is one whose prime ideal is principal with a generator `ρ/(1 − ζ)` of `ℓ¹`-norm 8**. That is what "resonance" is at the
base: a short vector of the lattice `𝔭` with few nonzero `±1, ±2` coefficients; at the model (`dim 16`, `p ≈ 2^{25}`) the first minimum is
`λ_1 ≈ p^{1/16} ≈ 3`, so every model prime has short generators and one in a hundred has one of the special `4 + 4` form. *Propagation:*
that prime has `2` accidental orbits of the minor against the mean `0.30` (`P ≈ 0.04`), but the dump (`clump_47027329.txt`) shows two
generic configurations (one antipodal pair with twelve singles; four pairs with six singles) unrelated to the relation's support; and
since `𝔭` is principal with generator `ρ'`, "`ρ' | D(T)`" holds for every accident tautologically, so no causal link from the base to the top
can even be formulated beyond "`𝔭` divides both". **The base resonance does not propagate; the correlation over 100 primes is one
coincidence.** *At `r`:* the coefficient-norm first minimum of `𝔭_r` satisfies rigorously `λ_1² ≥ r^{1/64} = 15.8` (AM–GM over the 128
embeddings: every nonzero element has norm `≥ r`), so **no `±1`-relation among fewer than 16 of the 256th roots of unity holds modulo
`r`**, the base of the hierarchy is exactly trivial for `s < 8`; LLL finds `λ_1² ≤ 1 226` (16.4a) against the Gaussian heuristic `118`, so
the true threshold for `±1`-relations is between 16 and about 1 200 terms. The moment differences `p_1(T) − p_1(T')` of 126-subsets have
norm² up to `504`, so accidental first-moment collisions at `r` are not excluded by the first minimum (they are expected: `|X|²/r = 2^{248}`
degree-one PTE pairs in the random model, consistent with `2^{−255}` of the `2^{400}`-odd admissible difference vectors landing in `𝔭_r`).
So the decoupling picture at `r` is: a base that is trivial for short relations (unlike the model, where it is resonant), a top that the
lattice structure cannot reach (the minor's values are `2^{120}`-sized, `2^{115}` above the first minimum), and no propagation in
either direction. The attempt ends here: finite-field decoupling has the right target (`L²`, 43.2), a natural tower, a trivial base at `r`,
and no per-level inequality, because the self-similarity `γ(cy) = D_c γ(y)` is an isometry of the problem and not a gain. **The prize is
not proved.**

## 44. Signs, carries, and working across numerical bases `[D]`/`[P]`, 2026-10-19 (on the question "what about signs and carries, and working across numerical bases")

**44.1 Carries decide divisibility: Kummer, and where the problem obeys him.** Kummer's theorem, `v_p(C(n,k)) =` the number of carries
when `k` and `n − k` are added in base `p`, is the archetype of "carries decide divisibility", and the problem obeys it in exactly two
places. (i) *The exact half is Kummer at base 2.* The `(1 − ζ)`-adic digits of the minor are determined by the binary digits of the
configuration (Lucas, the content bound, the odd Lucas lemma, §§381–383), the pairing lemma is a carry statement, and the whole 2-adic
valuation structure of the minors is "the carries of the configuration" (10.7(i)). (ii) *Stickelberger is Kummer for Gauss sums at base
`r`:* `v_𝔭(g(ω^{−a})) = s_r(a)/(r − 1)`, the base-`r` digit sum of the exponent, and Gross–Koblitz is its refinement to all digits; the Jacobi
sums' divisibility by the primes above `r` is a digit-sum theorem. The 2-adic expansion of the Jacobi sums is likewise carry-free to
great depth: `J(χ,ψ) ≡ −1 mod 2(1 − ζ)^{22}` at `r` (30.1), i.e. in base `1 − ζ` the Jacobi sum is `−1` followed by 150 zero digits. What
is *not* Kummer: the `𝔭_r`-adic digits of the minor of a configuration. The configuration has binary digits and the Gauss sums have
base-`r` digit sums; the minor's first `r`-adic digit is `D_T(ω) mod r`, and `T` has no base-`r` digits for a carry count to read. That is
the dividing line of 13.4 once more, in the language of carries.

**44.2 One element, three expansions, and what links them.** An element `x ∈ Z[ζ_{256}]` has a `(1 − ζ)`-adic expansion (base 2, the
exact half), a `𝔭_r`-adic expansion (base `r`, the field half: the accident is "first digit zero"), and archimedean sizes at the 128
embeddings. The only identity across the three is the **product formula**, `Π_v |x|_v = 1`: the `r`-adic valuation cannot be large for
many `T` because the archimedean sizes bound the total mass, which is the averaged theorem (12.2), the one rigorous "carry across
bases" and it carries only absolute values, hence only averages. **Signs across bases** are the reciprocity laws: Hilbert's product
formula for the norm residue symbols, `Π_v (a, b)_v = 1`, relates the quadratic (or `2^k`-th power) character of `D(T)` at `𝔭_r` to the
character of `r` modulo `D(T)` and the symbols at `2` and at infinity; this is the exchange of 17.2, and vanishing is its degenerate value.
So absolute values across bases give the mass theorem, signs across bases give the symbol exchange, and neither sees a single accident.

**44.3 The accident is a casting-out-`r` test in base `2^k` `[P]`.** Since `⟨2⟩ ⊇ μ_{2^{28}}` in `F_r` (10.23), `ω = 2^{k}` for `k = u·ord_r(2)/2^{20}`,
`ord_r(2) = (r − 1)/16` of 251 bits, `k` of 231 bits. Write the minor as `D(T) = Σ_{m<128} c_m(T) ζ^m` with integer coefficients (signed
combinatorial counts); then `D(T) mod 𝔭_r = Σ_m c_m 2^{km} mod r`, which is the integer `n_T := Σ_m c_m (2^k)^m`, **a base-`2^k` number
whose digits are the cyclotomic coefficients of the minor**, reduced modulo `r`. For the low-index minors (`s_{(2,2,1)}`, coefficients of
about `2^{22}`) the digits are far below the width `2^{231}` and the representation is carry-free; for middle-index windows the
coefficients reach about `2^{236}` and a few carries appear, but nothing else. Reducing a base-`b` integer modulo `r` is the classical
divisibility rule with weights `b^m mod r`: casting out nines (`b ≡ 1`, all weights `1`), casting out elevens (`b ≡ −1`, alternating signs),
and in general the orbit of `b` modulo `r`. Here the weights are `(2^k)^m mod r = ω^m`, the polygon, of period 256: **the accident
condition is the divisibility-by-`r` rule in base `2^k`, whose weight pattern is the polygon.** At a Fermat-factor prime (`2^{N/2} ≡ −1`)
the weights alternate and the rule is casting out elevens, which is why the linear statistics are solved there (27.2: `A − B`); at `r`
the weights are the stroboscopic samples of the doubling orbit, `2^{km} mod r`, the binary expansion of `1/r` read at equally spaced
positions `2^{231}` apart (20.3), and the rule has no digital shortcut. This is the cleanest elementary statement of the field half I
know: *a base-`2^{231}` integer with combinatorial digits is divisible by a 255-bit prime exactly as often as a random one, for all
`2^{252}` digit strings that configurations produce.*

**44.4 Two numeration systems on one field, and sum–product.** `F_r` carries an additive numeration (residues, binary digits of the
representative) and a multiplicative one (the index `ind_g(x)`, in the mixed radix `2^{32}·3·11·19·10177·…` of `r − 1`, 19.2); the polygon is
the block of indices divisible by `(r − 1)/2^{20}`, i.e. a single digit block of the multiplicative system, and the moments are additive
combinations of it. A subfield is precisely a set closed under both numerations; sum–product (Bourgain–Katz–Tao) says that in a prime
field no large set is nearly closed under both, and BGK (15.3) is the quantitative form for a multiplicative digit block. Carries are the
interaction of the two systems: multiplication is digit shifts in the index system and carry propagation in the additive one; the
conjecture is that a block of the multiplicative system, pushed through a weight-5 additive coupling, sees the additive carries as noise.
The Pohlig–Hellman mixed radix makes the multiplicative digits of any element cheap to compute and contributes nothing, because the
accident is a statement in the additive system about a multiplicative block. **The prize is not proved.**

## 45. Ultrametricity `[D]`/`[P]`, 2026-10-19 (on the question "can we use the ultrametricity inequality (all p-adic have it)?")

**45.1 It is the engine of the exact half.** The strong triangle inequality, `v(x + y) ≥ min(v(x), v(y))` with equality when the
minimum is attained once, is what makes valuations computable term by term, and every exact result of the campaign is an ultrametric
computation at the prime `2`: Kummer and Lucas (44.1), the content bound, the first-turn unit law and the odd Lucas lemma (§§381–383),
the Newton polygon of the locator at `1 − ζ` (core horizon as Newton polygon, 2026-10-08), the Hensel dichotomy and the lifting of
exact zeros through the fold tower. The polygon's exponent space `Z/2^{20}` is itself ultrametric (the 2-adic distance), the fold tower
is its tree, and the structured families are the tree-closed configurations: antipodal pairs are sibling leaves, coset structures are
subtrees, the near-exact family is "a subtree-closed set plus two leaves" (16.4(b)), and the exact collisions (virtual pairing) are the
configurations that merge at the first fold. So the exact half is ultrametric geometry on the fold tree, and the hierarchy of structured
families is the ultrametric tree of pure states that replica symmetry breaking predicts (34.5): the crystal has Parisi's tree, the
gas is replica-symmetric and has no tree.

**45.2 At `r` the ultrametric inequality is empty, and the Newton polygon is flat `[P]`.** Every polygon point is a unit at `𝔭_r`, so every
term of the minor (a product of roots of unity) has valuation `0`; the inequality gives `v_𝔭(D(T)) ≥ 0` and nothing more, because the
minimum is attained by every term and the equality case never applies. The `𝔭_r`-adic Newton polygon of the locator `Λ_T(z) = Π(1 + yz)`
is the flat segment from `(0, 0)` to `(h, 0)` (all roots are units), and the coefficients `e_j(T)` with positive valuation, the accidents of
the linear statistics, are interior points strictly above it, invisible to the polygon by construction. That is "the prime is split" in
ultrametric language: a split prime sees the polygon with trivial valuations, so there is no slope to read. The one ultrametric statement
with content at `r` is the depth bound from the product formula (Liouville): a nonzero minor has `v_𝔭(D(T)) ≤ log N(D(T))/log r ≤ 123`,
so an accident is at most 123 `r`-adic digits deep; summed over `T` this is the mass theorem (12.2) once more, a bound on total depth
that says nothing about how many configurations have depth at least one.

**45.3 What ultrametric analysis offers against the uncertainty principle, and why it does not close.** The Dirichlet-frequency
obstruction (26.3) is archimedean: it is pigeonhole on the real circle `R/Z` where the additive characters of `F_r` take their values.
Ultrametric Fourier analysis has no uncertainty principle (the indicator of `Z_r` is its own transform; Mahler and Amice expansions are
local), so a proof carried out in `r`-adic analysis would not meet 26.3. But the `r`-adic form of the accident count is already known and
exact: since `acc < |X| < r`, it is determined by its residue, `acc ≡ |X| − Σ_T D(T)^{r−1} mod r` (the Fermat-quotient identity, per-prime note
§3), each term being `0` or `1` by Fermat, and every `r`-adic expansion of this sum (multinomial in the `e_j`, Mahler in the moments,
Dwork-type exponential) reproduces the abelian transfer matrix of 31.1 at degree `r − 1`, where the Pascal functional is exact and
exponentially large. Ultrametric analysis removes the archimedean obstruction and replaces it with the degree-`(r−1)` obstruction;
they are the same wall seen from the two places.

**45.4 Verdict.** Ultrametricity proves everything that is proved here and is structurally blind to the field half: at a split prime
the valuations are trivial, the Newton polygon is flat, the tree of structured states is the exact half, and the accidents are the
replica-symmetric remainder with no tree. The inequality to use at `r` would be one with an *equality case for cancellations between
units*, which is not an ultrametric statement but a counting one, and that is the conjecture. **The prize is not proved.**

## 46. What I would try, and what I think holds `[D]`/`[T]`, 2026-10-19 (on the question "continue with intuition, what do you want to try for proving the conjecture, what do you think holds?")

**46.1 What holds, in my judgement.** (G0) at every split prime of every prime field, with the compound-Poisson correction of 36.3;
(G1) with the refinement of 37.1 (allowed decomposition types, the 2-smooth family, the large-norm regime); (G2); (G3) at power strength
(theorem) and not at square-root strength in the maximum (26.3), while the *average* form holds. The weak form at `r`, the second-moment
form at `r` (43.2), (L1) at `r`, and safety at `½ − 8193/2^{20}` over BLS12-381: all true. The clumps and resonances found at the model
(36.4, 42.4) are absent at `r` below 16 terms rigorously and below about a thousand by LLL (42.4).

**46.2 The first thing I would try to prove: the linear warm-up, which is a positive sum `[P]`.** Take all subsets `T ⊂ μ_{256}` (not the
slice) and the first moment only: `R(0) := #{T : Σ_{y∈T} y ≡ 0 mod 𝔭_r}`. Writing `T` as (antipodal pairs fully in or out) ⊔ (one point from
each pair in a set `S` of pairs, with signs `ε`), `Σ_T y = Σ_{i∈S} ε_i ω^i`, so `R(0) = 2^{128} + Σ_{S≠∅} 2^{128−|S|} Z(S)`, `Z(S) = #{ε : Σ_S ε_i ω^i
≡ 0}`: the `2^{128}` antipodal unions are the exact zeros (the `ω^i`, `i < 128`, are a `Z`-basis, so no nonempty signed sum vanishes in
`Z[ζ]`), and the random value of the rest is `2^{256}/r = 2`. On the Fourier side `R(0) = (2^{256}/r) Σ_t F(t)` with **`F(t) = Π_{i<128}
cos²(π t ω^i/r) ≥ 0`**: the antipodal pairing makes every term positive (each pair contributes `cos(πx/r)·cos(π(r−x)/r) = −cos²`, and
there are 128 pairs), so there are no signs to cancel; `F(0) = 1`, and the exact zeros are carried by the bulk, `Σ_{t≠0} F(t) = 2^{127}`,
i.e. **the arithmetic mean of `F` over `t ≠ 0` equals the product of the means, `E_t[Π cos²] = (½)^{128}`, to relative accuracy `2^{−127}`.**
The weak form of the linear warm-up is `E_t[Π_{i<128} cos²(πtω^i/r)] ≤ (1 + ¼)·2^{−128}`: *the 128 dilated functions `t ↦ cos²(πtω^i/r)` have
a product-expectation within 25% of independence.* Equivalently, averaging over the `2^{247}` cosets `C` of the polygon in `F_r^×`:
`mean_C Π_{x∈C} cos²(πx/r) ≈ 2^{−128}` to within a factor `1.25`. This is the Fourier property of the moment map as a *correlation*
statement along the multiplicative structure, positive-term, with no uncertainty obstruction (26.3 bounds individual `F(t)`, and here
the sum is dominated by the upper tail of a log-normal product, where the Dirichlet frequencies live and are counted correctly by the
mean). *Measured at the model* (`p = 100129`, `H = μ_{32}`, all `2^{32}` subsets, exact cyclic convolution): `R(0) = 117 504 = 2^{16} + 51 968`
against the random `42 894`, i.e. `E_t[Π_{i<16} cos²] = 1.79 × 2^{−16}`; the `21%` excess of the accidental part is the clump of an accidental
short signed relation at this prime (42.2, the `8!`-family), of a kind that cannot exist at `r` below 16 terms (42.4). So the linear
warm-up holds at the model with a prime-specific resonance and is predicted to hold at `r` with relative error `2^{−127}`. I would try to
prove `mean_C Π_{x∈C} cos²(πx/r) ≤ 1.25 · 2^{−128}` for the cosets of `μ_{256}` in `F_r^×`: it is the simplest statement in the whole family
that is at square-root strength, elementary to state, positive, and open.

**46.3 Then, in order.** (i) The slice version (`|T| = 126`), where the positivity is lost (the `w^h` extraction introduces phases) but the
room grows (43.2: 1.9 bits for the quadric, more for the linear statistic). (ii) The second moment of the quadric, `C_𝔭 ≤ 2^{3.8}·|X|²/r`
on the exact-collision classes (43.2), the `L²` target. (iii) (L1) at a random admissible prime, the honest frontier (39.2). What I would
not try again: anything listed in §§11, 12.4, 20.4, 31, 32, 42.3.

**46.4 Why I think the linear warm-up is the right door.** Every obstruction found in this note has a linear shadow where it is exact
and a nonlinear body where it is open: the carries (Kummer, 44.1), the casting-out rule (44.3), the Fermat solvability (27.2), the
Dirichlet frequencies (26.3), the Parseval floor (43.2). The linear statistic at `r` is the one place where the object is a positive sum of
explicit products along the multiplicative structure of a prime field, which is the form in which Bourgain–Glibichuk–Konyagin
proved what is proved, and the gap to the needed strength is a *mean* of a product being within a constant of independence, not a
maximum being small. If that mean can be controlled by any argument that uses the absence of subfields, the same argument applied to
the four moments is the second-moment form, and the Cauchy–Schwarz step of 43.2 finishes. If it cannot, the field half is out of reach
for a precise, elementary reason that I would then be able to state. **The prize is not proved.**

## 47. Spectral theory, mechanics and plasma physics, placed `[D]`, 2026-10-19 (prompted by: Birman–Schwinger, potential theory, Lieb–Thirring, the diamagnetic inequality, degenerate levels, angular frequency, mean motion, orbital elements, resonant interaction, dispersion relations, waves in plasmas)

**47.1 Birman–Schwinger and Lieb–Thirring: the weak form is a semiclassical bound, and the energy bound is its `n = 2` case.** The
Birman–Schwinger principle counts the bound states of `−Δ + V` below `−E` as the eigenvalues `≥ 1` of a compact operator `K_E`, hence
`N(E) ≤ Tr K_E^n`; Cwikel–Lieb–Rozenblum and Lieb–Thirring then bound the count and the eigenvalue sums by the *semiclassical
phase-space volume* `∫ V^{d/2}`. The dictionary is exact: the "levels" are the values `D(T) mod 𝔭`, the count at level `0` is the accident
number, the semiclassical volume is `|X|/r`, and the weak form `acc ≤ |Z_0| + 2^{126}` is a CLR-type inequality "count at most a
constant times the phase-space volume plus the symmetry-forced part". The `n = 2` Birman–Schwinger bound is the energy bound of 43.2,
`acc² ≤ Σ_v h(v)²`, with the collision matrix `K_{T,T'} = [D(T) ≡ D(T')]` (`Tr K = |X|`, `‖K‖²_{HS} = C_𝔭`). What makes CLR provable and
the weak form not: the Schrödinger proof needs (i) the **diamagnetic inequality** `|e^{−tH_A} f| ≤ e^{tΔ}|f|`, "removing the phases
can only increase the kernel", whose analogue here is the max-type Fourier bound, replacing `Σ_t S(t)` by `Σ_t |S(t)|`, which the
Dirichlet frequencies make two bits too weak (26.3); and (ii) **potential theory**, the decay of the Green's function `(−Δ + E)^{−1}(x, y)`
in `|x − y|`, which makes `Tr K^n` summable. A prime field has no metric and no decay: all terms of the Weyl kernel have modulus one.
The circle `Z/r` on which the values live does have a discrete potential theory (Green's function of the cyclic Laplacian, equilibrium
measure uniform), but its energies weight the frequencies by `1/t²` and so control only the *coarse* scales, the low-frequency Weyl sums,
which are measured flat at `r` (39.3) and are the part of the problem one might hope to prove; the accident count weights every frequency
equally and is the finest scale. Potential theory stops where the uncertainty principle starts.

**47.2 Degenerate levels, hidden symmetries, and level statistics.** `h(v)` is the degeneracy of the level `v`. Physics separates
symmetry degeneracy from accidental degeneracy, and its rule of thumb is that a persistent accidental degeneracy hides a symmetry
(hydrogen's `n²` levels and the Runge–Lenz vector). Here the symmetry degeneracies are the rotation orbits (`256`), the virtual pairing
(`κ ≈ 70`) and the Galois conjugations, all classified; at non-split primes the excess degeneracy is explained by a hidden symmetry
exactly as the rule predicts, the Frobenius (16.4(b), 34.1), which is the problem's Runge–Lenz vector; and the conjecture is that at a
split prime of a prime field there is no hidden symmetry left, so the remaining degeneracy is accidental in the strict sense. The level
statistics are Poissonian (orbit-level Poisson counts, flat collision energy, no level repulsion, 10.37, 30.2): in Berry–Tabor's
classification this is the signature of an *integrable* system, where levels are uncorrelated because they come from quantised tori
in action space, and the Poisson law for such counts is itself a famous conjecture (Berry–Tabor), proved only in special cases and
requiring non-degenerate curvature of the energy surface in action space. The correspondence is precise: the **actions** are the
moments `(p_1, …, p_4)` (25.2), the **angles** are the positions on the polygon (the mean anomaly, advanced by the mean motion), the
**fold** doubles the mean motion (an octave, 15.1), the **Hamiltonian** is the minor as a function on action space, `H = F(p_1, …, p_4)`, the
**orbital elements** are the exact-half invariants (the conserved charges of 40.2), the accident is "a quantised torus lies on the
energy shell `H ≡ 0 mod r`", and the structured families are the **resonant tori**. The field half is a Berry–Tabor statement for the
weight-5 energy surface over `F_r`.

**47.3 Dispersion relations and resonant interactions.** The harmonics `p_k` have the trivial dispersion relation `ω(k) = k`, and the
minor is the resonant five-wave interaction `Σ k_i = 5` among the modes `1..4` (40.1), with the `S_5` character of `(2,2,1)` as the coupling
coefficients; in wave-turbulence language the accident condition is that the interaction amplitude vanishes modulo `r` on the resonant
manifold. Resonance in the mechanical sense (commensurable frequencies) is the Frobenius and digital resonance of 40.3; the
non-resonant, split prime is the generic KAM-like case where no commensurability survives, and the conjecture is the statement that
nothing else creates coherence.

**47.4 Plasma waves: the field half is a Landau-damping statement, and the Dirichlet frequencies are plasma echoes.** Take the values
`v = D(T) mod r` as *velocities* of `|X|` particles on the circle `Z/r`, with distribution `h(v)`. The Weyl sum `S(t) = Σ_T e(tD(T)/r) =
Σ_v h(v) e(tv/r)` is the density fluctuation after free streaming for time `t`: particles of different velocities dephase, and in a
collisionless plasma the fluctuation decays (Landau damping, phase mixing) at a rate set by the *regularity* of `h`. The accident count
is the time average of the fluctuation, `h(0) = (1/r) Σ_t S(t)`, the number of particles at velocity zero. Here `h` is a sum of point masses,
so there is no linear damping at all (`|S(t)|²` is flat in `t`, 30.2), and the sum over `t` is governed entirely by **echoes**: times at
which the phases `t·D(T)` re-align for many particles. The Dirichlet frequencies of 26.3 are exactly the plasma echoes, forced by
pigeonhole at `|H| = log₂ r`; Mouhot–Villani's nonlinear Landau damping controls echoes through Gevrey regularity of the distribution,
and the finite-field distribution has none, so the only mechanism left is the incoherence of the echoes themselves. The conjecture in
this language: *the echoes of a point-mass velocity distribution of `2^{252}` particles on the circle of circumference `r` are mutually
incoherent to the square root.* That is, I think, the most physical statement of the field half: no damping, only incoherence, and
incoherence is what cannot be proved for one sample.

**47.5 What these frames add.** One rigorous identification (Birman–Schwinger `n = 2` is the energy bound), two sharp placements of
the obstruction (diamagnetism = amplitudes, potential theory = coarse scales), one classical conjecture of the same type (Berry–Tabor
for the weight-5 surface), and one mechanism-level reading (echoes) that says why the signs are the whole problem. **The prize is not
proved.**

## 48. The attempt: the linear warm-up, proved on average in its strong form, and what is left at `r` `[P]`/`[D]`, 2026-10-19 (on the request "try what you consider can prove the conjecture")

**48.1 Reduction of the linear warm-up to ternary vectors of the prime ideal `[P]`.** Let `ρ_i = ω^i`, `i < 128`, be one representative of
each antipodal pair of `μ_{256} ⊂ F_p` (`p` admissible, `𝔭 = (p, ζ − ω)`). Every subset `T ⊂ μ_{256}` is a union of whole antipodal pairs and
a choice of one point from each pair in a set `S` of pairs, with signs `ε ∈ {±1}^S`; its first moment is `Σ_{i∈S} ε_i ρ_i`. Hence
`#{T : Σ_T y ≡ 0 mod 𝔭} = Σ_S 2^{128−|S|} Z(S)`, `Z(S) = #{ε : Σ_{i∈S} ε_i ρ_i ≡ 0}`, and `Z(∅) = 1` gives the `2^{128}` antipodal unions, the
exact zeros (the `ζ^i`, `i < 128`, form a `Z`-basis of `Z[ζ_{256}]`, so no nonempty signed sum vanishes in the ring). Every other term is an
accident, and each accident is a **ternary vector** `c = Σ_{i∈S} ε_i ζ^i ∈ 𝔭` with entries in `{−1, 0, 1}` on the half-system `i < 128`. So:
*the first moment of every subset of the polygon vanishes modulo `𝔭` only at the antipodal unions iff `𝔭` contains no nonzero ternary
vector supported on a half-system.* The same holds on every slice `|T| = h` (its accidental zeros are a subfamily), and the weak form
`accidental ≤ 2^{126}` fails only if `Σ_{c ternary ≠ 0 in 𝔭} 2^{128 − |supp c|} > 2^{126}`, which needs on the order of `2^{s−2}` ternary vectors of
support `s` for some `s`: a `2^{160}`-fold excess over the random count `C(128, s) 2^s / p`.

**48.2 Theorem (the linear warm-up, strong form, for all but `2^{−24.7}` of the admissible primes) `[P]`.** *For all but at most a
`2^{−24.7}` fraction of the primes `p ≡ 1 mod 2^{20}` in `[2^{252}, 2^{256})`, no nonzero ternary vector supported on a half-system lies in `𝔭_p`;
consequently, at such a prime, the first moment of a subset of `μ_{256}`, of any size, vanishes modulo `𝔭_p` exactly for the antipodal unions,
and the first-moment hyperplane has zero accidents on every slice.* Proof. A nonzero ternary `c` with support `s` has `|σ(c)| ≤ s ≤ 128` at
every embedding, so `N(c) ≤ 128^{128}` and `c` is divisible by at most `128·log₂128/252 < 3.56` prime ideals of norm `≥ 2^{252}`. If `p` is bad,
some ternary `c` lies in `𝔭_p`, and the pair `(c, 𝔭_p)` is one of at most `3^{128}·3.56 = 2^{204.7}` pairs (ternary vectors times the ideals of
large norm dividing each). Distinct bad primes give distinct ideals, so the number of bad primes is at most `2^{204.7}`, against `2^{229.4}`
admissible primes in the window. ∎ This is the mass theorem (12.2) applied to vectors of norm at most `128` instead of to minors of
norm `2^{31 407}`, and the gain is the whole difference: the conclusion is *zero* accidents, not `≤ 2^{126}`, and the exceptional fraction is
`2^{−24.7}` with room to spare (the true expected number of ternary vectors in `𝔭_p` is `3^{128}/p ≈ 2^{−52}`). It does **not** extend to
the second moment: the differences `p_2(T) − p_2(T')` have entries in `[−2, 2]`, `5^{128} = 2^{297}` candidates exceed the `2^{229}` primes, and the
union bound fails; nor, a fortiori, to the quadric, whose values are `2^{120}`-sized elements with `2^{252}` candidates and expected count `2^{−3}`
per prime (12.2 is the best the mass method gives there).

**48.3 What is left at `r`, exactly.** The linear warm-up at `r` is the single statement *"`𝔭_r` contains no nonzero ternary vector on a
half-system"* (strong form: zero accidents), or its weak form (no `2^{160}`-fold excess). Deciding it is a modular knapsack: `3^{128} =
2^{203}` candidates, `2^{101}` by meet-in-the-middle, infeasible; its truth has probability `1 − 2^{−52}` under the random-prime measure and is
otherwise a fact about one integer. What can be done is lattice reduction on `𝔭_r`: a ternary vector has coefficient norm² at most 128, the
Gaussian heuristic for the first minimum is `118`, LLL found `1 226`; BKZ with increasing block size (`bkz_prime_r.py`, result in 48.4)
tightens the upper bound and would exhibit a ternary vector if one were among the short vectors, but cannot certify its absence
(that is SVP certification in dimension 128). So the strong linear warm-up at `r` is *decidable in principle, unprovable in practice, and
true with overwhelming heuristic confidence*, which is the sharpest form of "the prize's quantifier" I can state: the same statement
over a random admissible prime is Theorem 48.2.

**48.4 BKZ on `𝔭_r` `[T]`** (`jacobi/bkz_prime_r.py`, rank-128 basis of `𝔭_r = (r, ζ − ω)` in the power basis, fpylll). Shortest basis vector after LLL: norm² `1226` (max entry `11`, support `78`); BKZ-10: `948`; BKZ-20: `532`; BKZ-30: `465`; BKZ-40 (`93 s`): `366` (max entry `6`, support `103`). No ternary vector among the basis vectors at any stage. The Gaussian heuristic for the first minimum is norm² `124` (57.6; the `118` above is the `√(n/2πe)` approximation), so BKZ-40 sits at ratio `1.7`, the normal Hermite factor for block 40 at dimension 128: nothing anomalous, nothing decided. Block 50 is running (over an hour at the time of writing; its line is appended here when it ends). By 57.6 no block size certifies absence; the run can only exhibit a ternary vector, and the heuristic expectation of one is `2^{−52}`.

**48.5 What this attempt proves about the attempt.** The reason the linear warm-up yields to the mass method is that its accidents are
*small vectors* of the prime ideal, where the height is tiny (`≤ 128`) and the union bound over candidates (`3^{128}`) beats the number of
primes (`2^{229}`); the quadric's accidents are elements of height `2^{15 000}` with `2^{252}` candidates, where the same bound gives only the
averaged weak form. The gap between the two is not the method but the height of the object: the field half is hard exactly to the
extent that the minor is a *large* element of the ring, and the Schur-function form (35.1) says how large, `|σ(s_λ(T))| ≈ 2^{120}`. The one
way to bring the quadric into the regime of 48.2 would be a representation of the accident condition by a *small* element, a
"certificate of smallness" for `s_λ(T) ∈ 𝔭_r`; the near-exact family has one (its minor factors with a small cofactor, 36.1) and is
exactly the family that misbehaves at non-split primes; for the bulk there is none, by the archimedean measurement of 34 (norms
`2^{45}` at the model with a thin small-norm tail). **The prize is not proved; the linear warm-up is proved at all but `2^{−24.7}` of the
admissible primes, in its strong form.**

## 49. The parametric form `[P]`/`[D]`, 2026-10-19 (on the request "can you write parametrically?")

**49.1 Parameters.** Polygon `μ_N ⊂ F_p`, `N = 2^n`, degree `φ(N) = N/2 =: m`; admissible primes `p ≡ 1 mod M` (`M` the code's conductor,
`M ≥ N`) in a window `[P_0, P_1)`, of number `Π ≈ (P_1 − P_0)/(φ(M) ln P_1)`; configurations `X` (hole sets of size `h`, `|X| = C(N, h)`); a
statistic `D : X → Z[ζ_N]` of height `H` (`log₂ N(D(T)) ≤ H` for all `T ∉ Z_0`), with exact zero set `Z_0`, Galois-covariant (`D(uT) =
σ_u D(T)`), so the `m` conjugate ideals above `p` have equal counts; `acc(p) = #{T : D(T) ∈ 𝔭_p}`, `acc_exc = acc − |Z_0|`; a target
threshold `2^w` (the weak form); `κ` the size of the exact-collision classes; `r` the fixed prime, `L = log₂ p`.

**49.2 The averaged theorem, parametric `[P]`** (12.2, §288). `Σ_{p ∈ window} acc_exc(p) ≤ |X|·H/(m·log₂ P_0)`, so the average over the window is
`≤ |X|·H/(m·log₂P_0·Π)` and, by Markov, the fraction of admissible primes with `acc_exc ≥ 2^w` is at most
`2^{log₂|X| + log₂H − log₂m − log₂log₂P_0 − w − log₂Π}`. At the prize: `|X| = 2^{251.6}`, `H = 2^{14.9}`, `m = 2^7`, `log₂P_0 = 252`, `Π = 2^{229.4}`, `w = 126`:
exponent `251.6 + 14.9 − 7 − 8 − 126 − 229.4 = −103.9`. The theorem is nontrivial iff `log₂|X| + log₂H < w + log₂Π + 15`, i.e. the family's
total mass is below the primes-times-threshold budget.

**49.3 The strong linear theorem, parametric `[P]`** (48.2). For a statistic whose accidents are vectors of `𝔭_p` with entries in `[−c, c]` on a
half-system of size `m` (`c = 1` for every *odd* moment `p_k`, `k` odd, since `y ↦ y^k` permutes `μ_N`; `c = 2` for `p_2`; `c = 2^{v_2(k)}` in
general), the candidates number `(2c+1)^m`, each has `|σ| ≤ cm` so at most `m·log₂(cm)/log₂P_0` large prime-ideal divisors, and the
fraction of bad admissible primes is at most `2^{m·log₂(2c+1) + log₂(m·log₂(cm)/log₂P_0) − log₂Π}`. **Critical conductor:** the theorem is
nontrivial iff `m·log₂(2c+1) < log₂Π − log₂(m log₂(cm)/log₂P_0)`; in the prize window (`log₂Π = 229.4`): `c = 1` needs `m < 144`, i.e.
`N ≤ 256`; `c = 2` needs `m < 99`, `N ≤ 128`; `c = 3, 4` need `m < 82, 72`, both `N ≤ 128`. So **the horizon `N = 256` is exactly the largest 2-power conductor at
which the odd moments have provably zero accidents at almost every admissible prime** (`2^{−24.7}`), the even moments one level lower, and
the quadric (`c ≈ 2^{114}` effective, `H = 2^{14.9}`) only the averaged weak form of 49.2. The horizon of the cost–entropy accounting
(10.1: `log₂|X| ≈ L`) and the horizon of the strong linear theorem (`m log₂3 ≈ log₂Π`) are the same level for the same reason: candidates
against primes.

**49.4 The single-prime statements, parametric.** (i) *Energy bound* (43.2): `acc ≤ κ·√(C̄)` and, if the class collisions are random,
`acc ≤ |X|/√p`; the room is `w − log₂|X| + L/2` bits (`126 − 251.6 + 127.5 = 1.9`). (ii) *Dirichlet frequencies* (26.3): for `|H| ≤ L + 1` some
frequency has `|S(t)| ≥ 2^{|H|/2}`, so every amplitude-based method is short by `|H|/2 − w` bits when positive (`128 − 126 = 2`); the
horizon is where `|H| = L`. (iii) *Moment hierarchy* (43.3): the `k`-th collision statistic has random size `|X|^k/p` and gives
`acc ≤ (|X|^k/p)^{1/k}`, with room `w − log₂|X| + L/k`, positive only for `k ≤ L/(log₂|X| − w)` (`= 2` at the prize). (iv) *Clumps* (36): a
shared factor on an antipodal core `U` with two singles gives a clump of `C(N − |U|, 2)·N/2` configurations, with expected number
`#U/p = C(m, |U|/2)/p` of clumps per prime (`2^{−130}` at the prize). (v) *Depth* (45.2): `v_𝔭(D(T)) ≤ H/L` (`123`). (vi) *Ternary threshold*
(42.4): no accident of an odd moment with support below `λ_1(𝔭_p)²`, rigorously `≥ p^{1/m}` (`15.8`), heuristically `≈ (p^{2/m})·m/(2πe)`
(`118`), and a ternary vector needs support `≤ m`.

**49.5 The protocol-level parameters.** Rung `a` (radius `½ − a/n`, `n = M`): random lines are safe when `L > n/a`; subfield-rational lines
over a field with subfield `F_q ∋ μ_n` are rich when `log₂q < log₂C(n, n/2 + a)/a`; the three regimes (28.2) are `a ≥ a_J = (½ − (1 − √½))n`
(Johnson, field-free), `a_q < a < a_J` with `a_q` the largest rung at which the smallest admissible `q` satisfies the subfield inequality
(size-only not refuted), and `a_* ≤ a ≤ a_q` (primality needed), with query counts `128/(−log₂(½ + a/n))`. A random admissible prime at
setup (39.2) converts the structured census at rung `a_*` into a theorem with loss `2^{−63}` (49.2 summed over `< 2^{40}` pencils) and leaves
(L1). **The prize is not proved.**

**49.6 The exponent is the entropy–cost accounting of the probabilistic heuristic, made rigorous by the divisor bound `[D]`.** Every
exponent in this section has the form `log₂(candidates) + log₂(per-candidate mass) − log₂(slots) − threshold`: it is the accounting of
the probabilistic heuristic for Diophantine problems (Cramér for primes, Hardy–Littlewood for equations, the abc/Szpiro/Vojta
heuristics, Lang–Weil's `p^{dim − codim}`), which Tao writes as "expected number of solutions = number of candidates × probability that
a candidate satisfies the conditions", with `log` of that being entropy minus cost. The cost–entropy horizon of 10.1 (`log₂|X| ≈ L`) is the
same accounting at its critical point, where the expected count is `O(1)`. The one difference, and it is the whole point: in the
heuristic the per-candidate probability `1/p` is an *assumption* of independence; in 49.2 and 49.3 it is replaced by the **divisor
bound**, a nonzero algebraic integer of height `H` has at most `H/log P` prime-ideal divisors of norm `≥ P`, which is a deterministic fact,
and the sum over primes of the heuristic probabilities becomes a sum over candidates of divisor counts, with Markov turning it into a
theorem. That is why the heuristic exponent is rigorous in the quantifier "for most primes" (the sum over primes is where the divisor
bound lives) and stays a heuristic in the quantifier "for this prime" (where independence would be needed). The strong linear theorem
48.2 is the case where the candidates are so few (`3^m`) and the mass so small (`m log₂(cm)`) that the rigorous version has room to spare;
the quadric is the case where the heuristic and the rigorous accounting differ by the height, `2^{14.9}` bits of mass against the `4`
bits of a window share (12.3), and the single prime is the case where no accounting applies.

## 50. Counterexamples to the conjecture itself `[T]`/`[X]`/`[D]`, 2026-10-19 (on the question "can you create counterexample to the conjecture?")

**50.1 One exists, to (G0) as written in 26.2, and it is already in the data `[T]`/`[X]`.** (G0) asserts the random count for *every* fixed
variety `V`, including hyperplanes. At the Fermat prime `p = 65537` (split, `p ≡ 1 mod 32`, a prime field) and `V = {p_1 = 0}`, the exhaustive
count of 27.2 gives **zero accidents** against the random `|X'|/p = 7 193` (`225` orbits, a `15σ` deficit), because the polygon is the doubling
orbit and the first moment is the difference `A − B` of two 16-bit halves with `|A − B| < p`, so it vanishes only exactly. The same holds at
every Fermat prime `2^{N/2} + 1` (`N = 2, 4, 8, 16, 32`: `3, 5, 17, 257, 65537`) and at no other prime (at `641 | 2^{32} + 1` the halves are 32-bit
and `A − B ≡ 0 mod 641` has many solutions). So **(G0) is false for linear `V` at the Fermat primes**, a finite, explained family; `[X]`
26.2 (G0) must exclude either hyperplanes or the primes at which `2` generates the polygon with `p > 2^{N/2}`. It survives, in the data, for
the quadric at the same prime (`7 040` against `7 193`, 27.2), because the weight-5 relation among the digit dilations is not carry-free.

**50.2 The Hankel candidate is not one `[T]`.** The order-7 Hankel zeros of 37.2 (`98×` random) were either exact or accidental; a direct
test (4 000 configurations each with `4, 5, 6` antipodal pairs, the determinant evaluated at a complex embedding and modulo `p = 100129`)
finds that **every zero modulo `p` is an exact zero**: `9/9`, `27/27`, `47/47` (rates `0.23%, 0.68%, 1.18%`, consistent with 37.2's exhaustive
`0.34%, 0.82%, 3.9%` up to sampling and the slice). The Hankel hypersurfaces have a large unclassified *exact* zero set and no accidents
beyond it: structure, not a counterexample, and (G0) holds for them once `Z_0` is taken as the true exact set.

**50.3 For the prize's conjecture (10.7, the quadric on the slice at a split prime) there is none, and none can be built `[D]`.** The
constructive analysis of 36.1 is exhaustive for shared factors (the skew Schur expansion leaves a common factor only for an antipodal
core with at most two singles), so the largest family that one prime can make accidental at once is one rotation class of a near-exact
clump, `C(N − |U|, 2)·N/2 ≈ 2^{20}` configurations at the horizon, against the `2^{126}` the weak form allows; a designed resonant prime
(36.4) violates the orbit-level Poisson refinement (`3.5σ`) and stays inside the stated error term `C·κ_D·log p·√(|X|/p)` of 10.7 by a factor
of order `50`. The Fermat mechanism of 50.1 does not reach the quadric (27.2). Non-split primes and extension fields are outside the
hypotheses; `F_{q²}` (10.11) is the counterexample to the *field-uniform* safety statement, the most consequential counterexample of
the campaign, and not to the prime-field conjecture. **So: the generalised statement has a sharp finite exception at the Fermat primes
for linear varieties; the prize's conjecture has no counterexample, known or constructible, and the reason is the same skew expansion
that makes the near-exact family the only structured one.** **The prize is not proved.**

## 51. The most elegant, elementary writings of the conjecture and of what a proof would be, parametric `[D]`, 2026-10-19 (on the question "what do you see as the most elegant and elementary and fundamental and simple ways of writing and proving the conjecture, particularly with regards to the prize; keep parametric")

**51.1 Three writings, from the most conceptual to the most elementary.** Parameters: `N = 2^n`, `m = N/2`, a prime `p ≡ 1 mod N`, `L = log₂p`,
`𝔭` a prime of `Z[ζ_N]` above `p`, `h` the hole count, `X = {T ⊂ μ_N : |T| = h}`, `λ` the two-column partition of the window (weight `d = |λ|`,
`λ = (2,2,1)`, `d = 5` at the model and the horizon window), `w` the threshold of the weak form.
- *(Character.)* Let `g_T ∈ U(h)` have eigenvalues `T`. Then `χ_λ(g_T) = s_λ(T) ∈ Z[ζ_N]`, it vanishes iff `g_T ∼ −g_T` (odd weight), and
  **the conjecture is: `χ_λ(g_T) ∉ 𝔭` for all but `|X|/p + O(√(|X|/p))` of the remaining `T`.** One line, and the exact half is the parity of `d`.
- *(Moments.)* With `P(T) = (p_1(T), …, p_4(T))`, `p_k = Σ_{y∈T} y^k`, the moment map `X → F_p^4` is linear in the indicator of `T` and `s_λ(T) =
  F(P(T))` for the fixed weight-`d` polynomial `F` (the Frobenius formula with the `S_d` character of `λ`): **the subset sums of the moment
  curve at the `N`-th roots of unity meet the hypersurface `F = 0` only at the antipodal-union sums, up to `|X|/p + O(√(|X|/p))`.**
- *(Casting out.)* If `ω = 2^k` in `F_p` (always at `r`), `s_λ(T) mod 𝔭` is the base-`2^k` integer whose digits are the cyclotomic coefficients
  of `s_λ(T)`, reduced modulo `p`: **the divisibility-by-`p` rule in base `2^k` with the polygon as weight pattern passes on the configurations'
  digit strings exactly as often as on random ones.**
The first is the one I would put in a paper; the third is the one I would put on a blackboard.

**51.2 The simplest chain of implications for the prize.** (a) Prize safety half `⇐` (RB): every line over `F_r` has at most `2^{w}` non-clique
bad parameters, `w = 126.6` `⇐` (L1) for general lines + the census on carriers. (b) The census on carriers at the horizon `⇐` the **weak form**
`acc(𝔭_r) ≤ |Z_0| + 2^{w}` for the window minor. (c) Weak form `⇐` **second-moment form**: collisions between exact-collision classes at
most `2^{w − log₂|X| + L/2}`-fold... precisely `C̄_𝔭 ≤ 2^{2(w − log₂|X|) + L}·|X̄|²/… ` i.e. the class-collision count is at most `2^{2w}/κ²`, which
holds with room `2(w − log₂|X|) + L` bits (`= 3.8`) if the collisions are random, by Cauchy–Schwarz (43.2), an elementary step. (d)
Second-moment form `⇐` **(G2)-type independence at `𝔭_r`**: the class histogram of `s_λ mod 𝔭_r` has `L²` norm within a constant of
uniform. (e) That `⇐` a **correlation bound along cosets** (46.2, linear case; the quadric needs its four-moment version): the mean over the
cosets `C` of `μ_N` in `F_p^×` of `Π_{x∈C} cos²(πx/p)` is within a constant of `2^{−m}`. Each arrow is elementary (counting, Cauchy–Schwarz,
Parseval); the chain has no step that needs more than first-year analysis *except the last statement, which is the whole content.*
(L1) is the same statement (e) for the moment maps of general lines (24.2), and the random-prime quantifier (39.2) is the one place a
theorem replaces it.

**51.3 The elementary proofs that exist, in one sentence each.** *Pairing lemma:* `d` is odd, so `χ_λ(−g) = −χ_λ(g)` vanishes when `g ∼ −g`.
*Averaged weak form (12.2):* a nonzero algebraic integer of height `H` has at most `H/L` prime divisors above `2^L`, so `Σ_p acc(p) ≤
|X|H/(m·L)` and Markov. *Strong linear theorem (48.2):* an accident of an odd moment is a ternary vector of `𝔭` on a half-system, there are
`3^m` of them, each with at most `m log₂m/L` large prime divisors, fewer than the primes. *Dirichlet lemma (26.3):* pigeonhole on `p` points
in `(R/Z)^{|H|}` with boxes of side `½`. *Energy bound (43.2):* `h(0)² ≤ Σ_v h(v)²`. *Near-exact factorisation (36.1):* the skew expansion of
`s_λ(U ∪ {a,b})` on an antipodal `U`. Everything else in the note is a reformulation of these or a measurement.

**51.4 The most elementary possible proof of the single-prime statement, and the one inequality it rests on. `[X]` 2026-10-19: withdrawn, see 52; the energy route is 2.9 bits short and the correct elementary form is the sign balance of 52.2.** The shape is fixed by
26.3 and 43.2: it cannot be an amplitude bound (short by `|H|/2 − w` bits) and it can be an energy bound (room `2(w − log₂|X|) + L` bits).
So the elementary proof, if it exists, is: **(i)** Cauchy–Schwarz to the class-collision count; **(ii)** Parseval to the Weyl energy
`Σ_t |S(t)|²`; **(iii)** one inequality: `(1/p) Σ_{t≠0} |Σ_{T̄} e(t s_λ(T̄)/p)|² ≤ (1 + c)·|X̄|` for a constant `c` with `log₂(1 + c) < 2(w −
log₂|X|) + L`, i.e. *the Weyl energy of the quadric on the exact-collision classes is within a constant of its diagonal.* In the linear
case the same inequality is the coset-correlation statement of 46.2, positive-term, and proved on average by 48.2. That is the
simplest, most fundamental form I can give it: *one `L²` inequality for one explicit function on one finite set, with a constant.* Its proof
would have to use the two facts that distinguish the setting, that `H` is a multiplicative subgroup (so the Fourier transform of the
moment map is a product over `H`, 20.1) and that `F_p` has no subfield (so no coset is a subspace), and nothing else, because nothing else
is true at a split prime (45.2).

**51.5 The prize, parametrically and plainly.** For the code `RS[F_p, μ_M, M/2]` with `p ≡ 1 mod M` prime and rung `a`: *the number of
bad parameters on any line equals its characteristic-zero number plus an error of at most `2^{w(a)}`, with `w(8193) = 126.6` at
`M = 2^{20}`.* Proved: Johnson (`a ≥ a_J`, field-free); the exact half at every `a`; the linear statistics at the horizon at almost every
`p` (48.2); the carriers' census at almost every `p` (12.2). Open: the error term for the quadric at the one prime, which is 51.4(iii), and
(L1). If one inequality of the form 51.4(iii) were proved for the multiplicative subgroup `μ_M` of a prime field with a constant, the
prize's safety half at the answer point would follow by the elementary chain of 51.2 with the room computed in 49.4. **The prize is not
proved.**

## 52. The attempt on the `L²` inequality: a correction, and the sign-balance form of the weak form `[X]`/`[P]`/`[M]`, 2026-10-19 (on the request "attempt the one L² inequality")

**52.1 Retraction `[X]` of the room claimed in 43.2, 51.2(c) and 51.4.** The Cauchy–Schwarz step `acc ≤ √(Σ_v h(v)²)` was evaluated with
the collision count's off-diagonal term `|X̄|²/r` and *without its diagonal* `|X̄|`. At the horizon the histogram is sparse (`|X| = 2^{251.6} < r`),
so the diagonal dominates: `Σ_v h̄(v)² ≈ |X̄|(1 + |X̄|/r) ≈ |X̄|`, and the bound is `acc ≤ κ√|X̄| = √(κ|X|) = 2^{128.9}` for `κ = 70`,
**2.9 bits short** of `2^{126}`, with `2^{125.8}` (0.2 bits of room) only if `κ = 1`. Worse, the inequality of 51.4(iii) (energy within a constant
of its diagonal) is not a route to the weak form but a stronger statement that contains it (it controls every level set at once), and
with `κ > 1` it does not even imply it. **`[X]` 2026-10-19, see 67.1: the diagonal must be subtracted, not kept — `h(0)(h(0)−1) ≤ Σ_v h(v)(h(v)−1) = \text{Coll}` (off-diagonal collisions), so the energy route gives `acc ≤ κ(\sqrt{\text{Coll}} + 1) = 2^{124.2}` at the random collision count, `1.8` bits of room, and needs only `\text{Coll} ≤ 12×` random; the route is not dead, it transfers (H) to a collision statement.** The energy route is dead at the horizon for the same reason as the amplitude route: every `L²`
or `L^∞` method lands at `√|X|`-type bounds, the threshold is `2^{w} = 2^{126} ≈ √|X|·2^{0.2}` (cost equals entropy), and the exact collisions
(`√κ = 2^{3.05}`) and the Dirichlet frequencies (`2^{2}`) push it over. *The flatness of the Weyl energy is true in the random model and
measured at the model* (`C = 4709.23·|X'|` against the random `4709.17`, the exact collisions adding `6%` at conductor 32), *and it is
not what the weak form needs.*

**52.2 The sign-balance form of the weak form `[P]`.** On the exact-collision classes, `acc = κ·(1/p)Σ_t S̄(t)` with `S̄(t) = Σ_{T̄} e(t s_λ(T̄)/p)`
real (the half-turn); the `L¹` size is `(1/p)Σ_t |S̄(t)| ≈ 0.80·√|X̄|` in the random model and cannot be smaller than `κ^{−1}·…`; so the weak
form `acc ≤ 2^{w}` is **equivalent, up to the random-model value of the `L¹` norm, to the sign balance**

`Σ_{t≠0} S̄(t) ≤ θ · Σ_{t≠0} |S̄(t)|`, `θ = 2^{w}/(0.80·√(κ|X|)) = 0.17` at the horizon:

*the `2^{247}` real class-Weyl sums carry at most `58.5%` of their absolute mass on one sign.* The random model gives balance `2^{−124}`;
the trivial bound is `θ = 1` (no cancellation), which is the `2.9`-bit shortfall. Measured at the model: `E|S'|/√|X'| = 0.82`, `rms = 1.03√|X'|`,
`E|S|/rms = 0.800` (half-normal: `0.798`), sign balance `−0.025` against the random `±0.018`, and the energy bound `√C = 1.5·10^6` against
`acc = 4 256` (the model's histogram is dense, `|X'|/p = 4 708`, where the energy bound is lossy for the opposite reason). **So the field
half's weak form, in its most elementary form, is a sign statement: the real Weyl sums of the window minor over the exact-collision
classes are not `82%` aligned; it needs a constant-factor cancellation, not a square-root one, and no `L²` quantity sees it.** This is
26.3 (signs, not sizes) made quantitative: the required cancellation factor is `1/θ ≈ 5.9 = 2^{2.56}`, the Dirichlet shortfall is `2^{2}`, the
collision shortfall `2^{3.05}`, and the three numbers are the same fact.

**52.3 What a proof of the sign balance would have to do, and the honest end of the attempt.** It would have to show that, for the
fixed function `t ↦ S̄(t) = Σ_{T̄} cos(2π t s_λ(T̄)/p)` on `F_p^×/μ_N`, the positive and negative parts of the `L¹` mass differ by less than
`17%`. Positivity arguments (as in the linear warm-up, 46.2, where the pairing made every term a `cos²`) do not apply to the quadric: the
class representatives have no antipodal pairing of their *values*, and `S̄(t)` genuinely changes sign (half positive at the model,
30.2). The only structure in `t` is the rotation invariance `S̄(ct) = S̄(t)` and the Mellin side (character sums of the minor, 30.2(v)),
and no identity relates the sign of `S̄(t)` to anything computable. I do not see a proof, and the attempt ends with the correction above
and the sharpest statement of the requirement: a `17%` sign balance of `2^{247}` explicit real numbers. **The prize is not proved; 43.2's
room and 51.4's reduction are withdrawn.**

## 53. The attempt on the sign balance `[P]`/`[M]`, 2026-10-19 (on the request "attempt the sign balance")

**53.1 It is the count, exactly `[P]`.** By orthogonality of the additive characters, `Σ_{t≠0} S(t) = Σ_v h(v)(p[v = 0] − 1) = p·acc − |X|`,
an identity (checked to the unit at the model: `−45 275 136` both ways). So the sign balance `Σ_{t≠0} S̄(t) ≤ θ Σ_{t≠0} |S̄(t)|` is not a
statement about signs that could be proved separately and then applied: it *is* the weak form, divided by the `L¹` norm of the Weyl
sums. The only non-tautological content is the `L¹` norm itself, which is at its random (half-normal) value in every measurement
(52.2), so the cancellation required is genuine and is the whole problem.

**53.2 The signs have no structure `[M]`.** If the sign function `t ↦ sgn S̄(t)` had structure (correlation with an additive or
multiplicative character of `t`, with `t ↦ t + 1` or `t ↦ 2t`, or with the magnitude `|S̄(t)|`), a proof could use it. At the model (`p =
100129`, all configurations): fraction positive `0.4886`; additive spectrum of the sign function `mean |F|²/n = 0.999`, maximum `16.5` (random
`≈ ln p + 5`), fraction above `3n` `0.082`; multiplicative spectrum on the rotation cosets `1.000`, maximum `6.7`; autocorrelation `t, t+1`
`−0.0015`, `t, 2t` `0.032`; correlation of the sign with the magnitude `−0.0035`. **The signs of the Weyl sums of the minor are a
structureless `±1` sequence in every measurable sense**, and their balance (`−0.025`, random `±0.018`) is the Poisson fluctuation of the
count. There is nothing for an argument to hold.

**53.3 End of the attempt.** The chain of elementary reformulations closes on itself: count ↔ Fourier average ↔ sign balance, with the
`L¹` norm as the only free quantity and that quantity random. Every rewriting of the field half since §10 (Weyl sums, products of cosines,
energy, characters, signs) is exact and none supplies a handle, because the object has, as far as anything can be measured, no handle:
no symmetry beyond the classified ones, no subring, no digital structure at `r`, no correlation in `t`, no structure in its signs. That is
the content of the conjecture and the reason it is not proved. **The prize is not proved.**

## 54. Above the horizon: the ideal of the rung-3 minors, measured exactly `[T]`/`[D]`, 2026-10-19 (continuing where things are clear and actionable)

**54.1 The correction first.** 39.2 and 23.2 said a random admissible prime makes "the structured census" at the answer point a theorem;
12.2 covers the horizon level (256, one minor per configuration) only, and the levels `512` and up need the coprimality of two or more
minors, (F) of §288(i) and 10.4. Both passages now carry `[X]` tags. This section measures (F) exactly at the model.

**54.2 The rung-3 ideal is the unit ideal except at the codimension-two rate `[T]`.** `unit_ideal_rung3.py`: the syndrome matrix at rung
3 for the line `(x^{20}, x^{18})` is `[[e_1, e_2, e_3], [e_3, e_4, e_5]]` of the holes, with three `2×2` minors `m_{01}, m_{02}, m_{12}`, and the
accident is `𝔭 ⊇ I_T := (m_{01}, m_{02}, m_{12})`; `N(I_T)` computed by the Hermite normal form of the `Z`-module they span. *Conductor 16,
exhaustive* (all `4 368` hole sets of size 5): `N(I_T) = 1` for `4 304`, and `49 = 7²` for `64`: the only non-unit ideals are a degree-two prime
above `7` (`7` has order 2 modulo 16) at 64 symmetric configurations, the non-split mechanism of 16.4(b) once more. *Conductor 32, 3 000
random hole sets of size 13:* `N(I_T) = 1` for `2 988`; the twelve exceptions have norms `97 (×5), 193, 257, 449 (×2)` (split primes
`≡ 1 mod 32`, one prime ideal each), `289 = 17²` and `2 401 = 7⁴` (degree-two and degree-four primes), and `9 409 = 97²`. *Rung 4* (six minors
of a `2×4` matrix, 1 000 hole sets of size 12): `N(I_T) = 1` throughout. **Reading:** the three minors satisfy the syzygy `e_3 m_{01} − e_2
m_{02} + e_1 m_{12} = 0`, so the rank condition is codimension two and the accident rate per prime ideal is `1/p²`, `16/p²` over the sixteen
ideals above `p`; at `p = 97` that is `1.7·10^{−3}`, and `5/3 000 = 1.7·10^{−3}` is observed. The "unit ideal for every configuration" that the
first 400 samples suggested is false; what is true, to the accuracy of 3 000 samples, is **(F) in its random form: above the horizon the
window conditions are independent, the accident rate at rung `a` is `p^{−(a−1)}` per ideal, and the per-prime content of the tower is
concentrated at the horizon by the factor `1/p` per rung, not by an identity.** At `r` the rung-3 rate is `2^{−510}` per ideal against `2^{−255}`
at the horizon, which is the quantitative content of "the horizon is the only per-prime place" (10.1, 10.4), measured rather than proved.

**54.3 What is actionable from it.** (i) The averaged theorem for levels `≥ 512` needs `Σ_T log N(I_T)`, which is small *because* most
`I_T` are the unit ideal, but that is exactly the measured fact; a proof would have to show `N(I_T) = 1` away from a family of density
`O(Σ_p 16/p²)`, which is the two-condition random model and of the same type as the conjecture. (ii) The exceptions at non-split primes
(`7`, `17`) are structured and classifiable, as at the horizon. (iii) The one new rigorous crumb: for a configuration with `N(I_T) = 1`,
*no prime at all* makes it a rung-3 accident, so the rung-3 accident set at every prime is contained in the (sampled) `0.4%` with
non-unit ideal, and for those the prime is one of the few dividing `N(I_T)`; at the model this gives an exact per-configuration
certificate of safety at all primes simultaneously, which is the strongest form of "the accident is a property of the configuration's
ideal, not of the prime". For the prize it says: the field half above the horizon is the statement that `N(I_T) = 1` for all but a
`p^{−2}`-fraction of configurations at the next level, and that fraction is `2^{−510}` at `r`. **The prize is not proved.**

## 55. Counterexamples specific to a configuration: the resonance spectrum `[T]`/`[D]`, 2026-10-19 (on the request "create counterexamples specific to a configuration")

**55.1 The object.** For a fixed configuration `T`, the set of primes at which it is an accident is finite and explicit: the prime ideals
dividing `D(T) = s_{(2,2,1)}(T)`, read off from the factorisation of `N(D(T))`, each with the conjugate ideal `𝔭_t` it lies in (the `t` with
`D_T(ω^t) ≡ 0`). This is the per-configuration certificate of 54.3 in reverse: `T` is safe at every prime not in its spectrum, and a
counterexample "specific to `T`" is any prime in it. *At the model* (`config_spectrum_c32.py`, `3 000` random hole sets of size 14, norms
factored by trial division, every entry verified by evaluation): the number of accidental split primes per configuration is
`0: 12, 1: 835, 2: 1 334, 3: 694, 4: 118, 5: 7`, mean `2.03` against the Mertens prediction `Σ_{97 ≤ p < 2^{45}, p ≡ 1 (32)} 16/p ≈ 1.9` for a 45-bit
norm, with a variance below Poisson's because the norm's size is fixed (its prime factors' logarithms sum to 45 bits). Examples:
`T = {0,1,2,4,6,7,11,12,14,16,22,27,28,29}` is an accident exactly at `97` (ideal `t = 17`), `13 441` (`t = 15`) and `860 417` (`t = 27`);
`T = {2,3,4,6,7,10,15,16,17,18,19,20,22,27}` at `353, 1 217, 4 209 889`; the record in the sample has five: `97, 577, 769, 1 889, 79 873`. For
a near-exact configuration `U ∪ {a, b}` the spectrum is that of the shared factor `x_U` (36.1), common to the whole clump.

**55.2 What it means for `r`.** A horizon configuration has a minor of norm about `2^{15 000}` with, by the Mertens law (12.3), about
`ln ln N ≈ 9` prime-ideal divisors of all sizes and a tail reaching to `2^{15 000}`; its spectrum of accidental 255-bit primes has expected
size `2^{−251.6}·…`, i.e. the specific `T` is an accident at `r` with probability `2^{−255}` and at *some* admissible 255-bit prime with
probability `≈ 4/255` (its window share, 12.3). Creating a configuration-specific counterexample at `r` would mean finding `T` with
`𝔭_r | s_λ(T)`, a `2^{252}`-element search for a `2^{−3}`-expected needle, or factoring a `31 000`-bit integer; neither is possible. So at the
model the spectrum is the complete, verifiable answer to "where is this configuration unsafe", and at `r` the same object exists, is
finite, and is out of reach, which is one more way of saying what the field half is: *the spectra of `2^{252}` configurations are each
finite and explicit, and the question is whether one specific prime lies in any of them.* **The prize is not proved.**

## 56. Intuition for the prize proof, after everything: why it holds, and how it could close `[D]`, 2026-10-19 (on the question "what is your intuition for the prize proof? why does it hold, and how to close?")

**56.1 Why it holds, in the language the campaign ended up with.** Every configuration `T` has a finite spectrum (55): the prime ideals
dividing its minor, a Mertens-distributed set with total mass bounded by the height `2^{15 000}`. The field half says that the one prime
`𝔭_r` lies in none of the `2^{252}` spectra beyond the exact zeros. For a *generic* algebraic integer of that height the chance is `2^{−255}`
each, `2^{−3}` in all. A failure would need the minors to be *correlated with `r`*, and there are exactly five known ways a family of
cyclotomic integers can be correlated with a prime, each tested: a Galois symmetry compatible with the prime (absent: `r` is split, so
the decomposition group is trivial, 16.4(b), 34.1); a subfield (absent: `F_r` is prime, 10.11); a digital structure (absent: `ω = 2^{k}` with
`k` of 231 bits, so the polygon samples the binary expansion of `1/r` sparsely, 20.3, 27.3); a shared factor across a large family (only the
near-exact clumps, `2^{20}` configurations each, `2^{−130}` expected at `r`, 36); a short vector of the prime ideal (none below support 16
rigorously, none found by BKZ down to squared norm 366 against the 128 a ternary vector would need, 42.4, 48.4). What remains is the
unknown sixth mechanism, and against it stands every measurement: Poisson at the orbit level at four means (10.37), Mertens across
primes (12.3), flat Weyl, Mellin and sign spectra (30.2, 53.2), flat power-residue classes (17.6), uniform residues at `r` itself on every
visible scale (39.3), and the local rule wherever structure exists (37.1, 54.2). **It holds because the minors are generic algebraic
integers and `r` is a generic split prime, and every way for either to be non-generic has been named and excluded or measured.**

**56.2 Why it is not proved, in one sentence.** Genericity of one object at one prime is an absence of mechanism, and mathematics
proves absences only by counting over a family (12.2, 48.2), which the prize forbids, or by a variety's cohomology (Weil), which a
zero-dimensional scheme of degree `2^{252}` does not have (25.3, 32).

**56.3 How it could close, honestly ranked.**
1. *As a protocol statement* (39.2, corrected in 54.1): a random admissible prime at setup makes the horizon census a theorem (12.2) and
   the odd linear statistics exact (48.2); the higher levels are the two-condition random model (54.2) and (L1) the inverse statement for
   general lines, both open but at rates `p^{−2}` and below. This is closable in the sense that a precise theorem exists today and the
   remaining pieces are of lower order; it is not the prize.
2. *As the prize, at `r`:* only through an inverse theorem at square-root strength for the moment map of `μ_{2^{20}}` in `F_r^×` (16.2,
   26), whose only known ancestor is Bourgain–Glibichuk–Konyagin at power strength. The attempts of this note (energy, signs,
   decoupling, transfer matrices, ultrametricity, Riemann hypotheses) each reduced to that statement or to a tautology; none made it
   weaker. My estimate stands: not within present tools.
3. *As a different prize:* the height-two code (10.22, 14.3), where the accident becomes a point count on a CM object and Gross–Zagier-type
   factorisations are the model of a per-prime formula; or a code built on Gauss periods (23.3), where Stickelberger decides. Both change
   the statement.

**56.4 What I would do tomorrow.** Bank 48.2 (the strong linear theorem) with a harness, since it is the only new theorem of the session
with the prize's numbers in it; bank the random-prime horizon theorem in the corrected form (54.1); write the conjecture in the character
form (51.1) with the orbit-level, sign-balance (52.2) and spectrum (55) readings and the full evidence table; and stop looking for the
single-prime proof until a square-root sum–product theorem exists, because every path from here leads to it. **The prize is not
proved.**

## 57. The Bourgain–Glibichuk–Konyagin machinery read against the field half `[P]`/`[D]`/`[M]`, 2026-10-19 (on "continue toward proving the prize", with `refs/bourgain2006.pdf` and `refs/0904.2075v1.pdf`)

**57.1 What the papers prove, with the prize's numbers put in `[P]`.** (a) BGK Theorems 5–6 (Green's Theorem 1.2): for a subgroup
`H ≤ F_p^×` with `|H| ≥ p^δ`, `max_{ξ≠0} |Σ_{x∈H} e(xξ/p)| ≤ |H| p^{−γ}`, `γ = exp(−C_1/δ^{C_2})`, and the `k`-fold product sums
`S_k(ξ, A) ≤ |A|^k p^{−γ}` for any `A` with `|A| ≥ p^δ`. At the prize the clock `μ_{2^{20}}` has `δ = 20/254.86 = 0.0785` and the hole polygon
`μ_{256}` has `δ = 0.0314`; even with `C_1 = C_2 = 1` the savings are `7·10^{−4}` and `4·10^{−12}` bits, where the field half needs `126`. So the
Fourier property of §20 (`G4` of §26) *is a theorem* — the first theorem in this note's chain that uses the primality of `r`, through
Cauchy–Davenport inside Lemma 3 / Theorem 3.2 — with a constant that gives nothing. (b) The algebraic (Stepanov-method) results that give
a genuine power saving need `|H| ≥ p^{1/4+δ}` (Konyagin; `p^{1/3}` Heath-Brown–Konyagin, `p^{3/7}` Shparlinski). At `r`, `r^{1/4} = 2^{63.7}`: the clock
is `44` bits and the polygon `56` bits below the lowest threshold at which any algebraic method is known to save anything; the
classical `√p` bound (`2^{127.4}`) is weaker than the trivial bound `|H| = 2^{20}`. For the prize's subgroups the only known nontrivial
Gauss-sum bound is BGK's. (c) BGK Theorems 2–4 and Green's Corollary 3.3, the sum–product growth below `√p`: `|3A − 3A| ≥ |A|²/2` for
`A = μ_{256}` (a subgroup, `A² = A`), and `kμ_{256} − kμ_{256} = F_r` for some `k(δ) ≤ e^{C/δ^C}`. True, qualitative, and not the object: the
field half's Weyl sums run over *subsets* of the polygon, not over the subgroup.

**57.2 The three ingredients of the method and their images in the prize `[P]`.** The BGK proof is an inverse theorem of exactly the
type §16 and §26 asked for: (i) the large spectrum `Spec_α(H) = {ξ : |Σ_H e(xξ/p)| ≥ α|H|}` is `H`-invariant; (ii) it has additive
structure (Green's Lemma 6.1, one Cauchy–Schwarz: a proportion `α²/2` of its differences lie in `Spec_{α²/2}`); (iii) an invariant set with
additive structure contradicts sum–product (Corollary 3.5 with Bourgain's additive-multiplicative Balog–Szemerédi–Gowers, Proposition 4.1).
In the prize: (i) holds verbatim — `S(ξ) = Σ_T e(ξD(T)/r)` satisfies `S(ω^5ξ) = S(ξ)` since `D(ωT) = ω^5D(T)` and `5` is odd, so `S` is
`μ_{256}`-invariant, and at the model it is real (30.2); (ii) holds for any set; (iii) is where primality enters and where every bit is
lost: each step costs a power of the roughness `K`, and the growth from `|A| = p^δ` to `F_p` takes `e^{C/δ^C}` iterations. The shape is
right; the strength is `p^{−γ}`.

**57.3 Two independent reasons it cannot reach the prize, the second independent of all constants `[P]`/`[M]`.** *(a) Strength.* `p^{−γ}`
against `p^{−1/2}`: the best conceivable `γ = δ` gives `2^{−20}`. *(b) Type.* The framework bounds `max_ξ |S(ξ)|` by acting on `Spec_α`, which must
be a small set for (ii)–(iii) to bite; Parseval gives `|Spec_α| ≤ r κ_2/(α²|X|²)` with `κ_2 = Σ_v h(v)² ≥ |X|` the collision count, and the
prize's level is `α ≈ |X|^{−1/2}` (the needed average of `S(ξ)` over `ξ ≠ 0` is `2^{126} ≈ √|X|·2^{0.2}`, 52.1). At that level the Parseval bound on the
spectrum is `≥ r`: vacuous. And it is the truth, not a weakness of the bound: at the model (30.2) the orbit-level sums `S̄(t)` are Gaussian
with variance `|X̄|`, so `Spec_{|X|^{−1/2}}` is `32%` of the field, `Spec_{√3|X|^{−1/2}}` is `9%` (`0.092` measured), and the Dirichlet frequencies of
26.3 are its extreme tail. **At the prize's level the large spectrum is the bulk of the field, and the framework has no object to act
on.** Equivalently: BGK answers "large Weyl sums are rare"; the prize asks "the Weyl sums, all of the same size `√|X|`, have balanced
signs" (§53), which no method that sees only `|S(ξ)|` can address.

**57.4 The one BGK step that is the averaged theorem, and the quantifier flip located `[P]`/`[D]`.** BGK Lemma 3:
`Σ_{ξ∈G} Σ_s f_ξ(s)² ≤ |A|²|G| + |A|⁴`, because a nondegenerate quadruple `a_1 + b_1ξ = a_2 + b_2ξ` *determines `ξ`*; so the additive energy of
`A + ξA`, averaged over the group `G` of dilations, is its random value plus the diagonal. This is the mass method of §12 and the divisor
bound of §48 in miniature: a nontrivial relation determines the parameter (there the prime dividing the norm, here the dilation), and
counting (relation, parameter) pairs gives the random value *on average over the parameter*. BGK then pigeonholes to **one** good `ξ`
("there exists `ξ ∈ G` with…"), because the structural argument needs only one, and the Ruzsa calculus propagates approximate structure
from that one. The prize's quantifier is the opposite: the parameter `r` is given. The sum–product literature never proves its statement
at a *specified* dilation — it is false at some (`ξ = 1` for an interval) — and the structural calculus that moves from "some `ξ`" to the
conclusion has no analogue across primes: the accident counts at `p` and `p′` are related only through the integers `N(D(T))`, which the
divisor bound controls on average and nothing controls one prime at a time. The averaged theorem (§12, exceptional fraction `2^{−103.8}`;
§48, `2^{−24.7}` for the odd moments) is therefore the exact analogue of BGK's Lemma 3, and the step BGK takes next is the step that does
not exist here.

**57.5 The zero fibre is the fixed point of the group action `[P]`.** In BGK the group acts on the relation and the count works because
`ξ` moves. In the prize the clock acts on values by `v ↦ g^5v`; the fibres `h(v)` are constant on `μ_{256}`-orbits of values (30.2(i)), and the
zero fibre is the unique orbit fixed by the whole group. Dilation-averaging, the engine of every sum–product count, acts trivially on the
accident count; the orbit-level law (10.37) is a statement about one fixed orbit, not an average over a moving parameter. Whatever is
averaged must move the zero: the additive shifts `v ↦ v + c` (the level sets, i.e. the energy `κ_2`, 2.9 bits short by 52.1), or the
prime (the averaged theorem). There is no third parameter in the problem.

**57.6 What is actionable from the reading `[D]`/`[T]`.** *(a) The linear warm-up at `r` as a lattice statement, sharpened from 48.3.*
"No ternary half-system vector in `𝔭_r`" says the ball of radius `√128` in the 128-dimensional lattice `𝔭_r` (coefficient embedding,
determinant `r`) contains no point with entries in `{−1, 0, 1}`. The ball's volume is `2^{257.6}`, so it holds about `2^{257.6}/r ≈ 7` lattice
points (Gaussian heuristic for the first minimum `11.15`, norm² `124`; `48.3`'s `118` is the `√(n/2πe)` approximation), all integer vectors, and
the ternary ones are a `3^{128}/2^{257.6} = 2^{−55}` fraction of the integer points of the ball: expected number `2^{−52}`, as in 48.3. BKZ-40 reaches
norm² `366` (ratio `1.7` to the heuristic, normal for block 40 at dimension 128); BKZ-50 is running (48.4). A sieve (G6K) at dimension 128 would
list the `≈ 7` shortest vectors — about `2^{37}` operations, a database of `2^{26.6}` vectors, about `25 GB`, hours on a large machine — and
would *exhibit* a ternary vector if one exists, but a sieve is heuristically complete, not certified: a negative answer is not a proof.
Certified non-existence needs unpruned enumeration, `2^{Θ(n log n)}` at `n = 128`, infeasible; pruned enumeration (the SVP-challenge
records near this dimension) certifies success, not absence. **So the strong linear theorem at `r` is: true with probability `1 − 2^{−52}`
under the random-prime measure, decidable heuristically for about `25 GB`-hours, and not certifiable by any lattice algorithm available.**
Not run here (memory). *(b) The quadric.* Nothing from this family. Its accidents are zeros of a weight-5 form in the four power sums, not
short vectors of a lattice; the field half stays the sign balance of §53, equivalently an inverse theorem at square-root strength (§16),
which is beyond BGK by 57.3 in both strength and type.

**57.7 Intuition after the reading `[D]`.** The Bourgain world is the world of `p^{−γ}`: structure against pseudorandomness at the scale of
positive-density structure, with a group action to average over and a pigeonhole to pick the good parameter. The prize lives at
`p^{−1/2}`: the random-fluctuation scale, where every Weyl sum has the same size and the whole content is in signs, and where the parameter
is fixed. Between the two scales there is exactly one theorem family, Weil–Deligne, which is square-root for complete sums over the field
(positive-dimensional varieties, cohomology), and nothing for a thin algebraic multiset: `{D(T)}` is `2^{251.6}` values of a 2^{256}-point
Boolean cube's image in a field of `2^{254.9}` elements, with no symmetry beyond the clock (§56). What I think holds: the random model, as
every measurement says, including at `r` on every visible scale (§39). What would prove it, unchanged by the reading: counting over a
family (the averaged theorem, a protocol with a random prime), or an inverse theorem at square-root strength that does not exist, or a
different code. The prize is not proved.

## 58. Intuition for the prize proof and the signature ideas `[P]`/`[D]`, 2026-10-19 (on "any intuition for the prize proof? elegant signature ideas?")

**58.1 The intuition in plain words.** Two hundred and fifty-six points sit on a circle. Choose a hundred and twenty-six of them, compute
one number from the choice (the window minor, a weight-5 symmetric function), and ask whether a given 255-bit prime divides it. Over the
complex numbers the number is zero only for the symmetric choices (every point with its antipode): that is the exact half, proved, and it
is a statement about the number 2. Modulo the prime, the number is zero for the symmetric choices and, in addition, by chance: the prize
is that chance produces fewer than `2^{126}` extra zeros among `2^{251.6}` choices, where chance predicts about one eighth of a zero. The
truth is therefore *far inside* the prize; the prize is set where the proof tools stop, not where the phenomenon lives. Every tool that
bounds from above (polynomial method, `L^∞`, `L²`) measures zeros against the cube or its square root; the only tool that computes exactly
(Weil–Deligne) needs a positive-dimensional variety and the circle is zero-dimensional. The prize's threshold is the geometric mean of the
trivial bound and the truth, `2^{126} = √(2^{252}·1)`, and no method lives at the geometric mean.

**58.2 Signature: a count below its modulus is its own residue `[P]`.** `acc_0 ≤ |X| = 2^{251.6} < r`, so the accident count of the slice at one
coset is determined by its residue modulo `r`, and that residue is one polynomial identity by Fermat: `Σ_T (1 − D(T)^{r−1}) ≡ acc_0 (mod r)`.
The strong field half is the single congruence `Σ_{T} D(T)^{r−1} ≡ |X| − |Z_0| (mod r)` on the Boolean slice; the weak form is that the
residue lies in a window of width `2^{126}` out of `2^{255}`. Primality enters exactly as the Fermat exponent `r − 1`, which is the casting-out-`r`
of §44 written as a polynomial. Why Chevalley–Warning does not apply: the cube `y_i² = y_i` exhausts the variables (Ax–Katz divisibility
exponent is negative), and the degree of the Fermat power is `5(r−1)`. The polynomial method knows the count modulo primes other than the
one that matters.

**58.3 Signature: atoms, and the one symmetry that makes them `[P]`/`[D]`.** Each minor has at most `16` prime-ideal factors of norm `≥ 2^{252}`
(norm `≤ 2^{3968}`), so the "factor measure" of the family — the multiset of (configuration, large prime) incidences — has total mass
`≤ 2^{255.6}` over `2^{229.9}` admissible primes, `2^{25.7}` per prime on average. The prize says `r` is not a `2^{−129.6}`-atom of this measure.
Atoms exist: at a degree-two prime (`p ≡ −1 mod 256`) Frobenius is conjugation on the polygon and the minor acquires a symmetry
(`16.4(b)`, the field-uniformity no-go of 10.11). So the proof's shape is an inverse theorem, *an atom forces a symmetry*, and at a
degree-one prime the only candidate symmetry is a short vector of `𝔭_p` (a low-complexity relation among the polygon's residues). For
the linear problem that is exactly right (§48). For the quadric it is empty: the minors have coefficient norm `≈ 2^{35}`, `2^{31}` Gaussian-
heuristic radii of `𝔭_r`, where the lattice holds `2^{4035}` vectors and knows nothing of which `2^{251.6}` are minors.

**58.4 Signature: orbit quantisation of the lattice count `[P]`.** Multiplication by `±ζ^j` is an isometry of the coefficient norm of
`Z[ζ_{256}]` (negacyclic shift) and acts freely on nonzero vectors, so *the number of vectors of `𝔭_r` in any ball is a multiple of `256`*.
The ball of radius `√128` (the largest a ternary vector can have) has volume `2^{257.7}` and holds `7.2` lattice points by the Gaussian
heuristic (first minimum `11.14`); quantised, it is empty with heuristic probability `1 − 7.2/256 ≈ 97%`, and empty of ternary vectors with
probability `1 − 2^{−52}`. So the strong linear theorem at `r` is "the Gaussian-heuristic ball of `𝔭_r` is empty", a statement about at most
one orbit, and a certificate would be a theta-function inequality `Θ_{𝔭_r}(r^{1/128}) < 1 + 256e^{−π·128/r^{2/128}} = 1 + 2^{−28.7}`; by Poisson
summation that equals a statement about the dual lattice's vectors of norm `≈ 0.7` (its own Gaussian-heuristic radius) to the same
precision — transference, no certificate. Elegant and closed.

**58.5 Signature: Jensen, and why `L²` sees the wrong number `[P]`/`[D]`.** The Fourier transform of the moment image of the polygon's
subsets is a product, `P(η) = Π_{y∈μ_{256}} (1 + e(f_η(y)/r))`, `f_η(y) = η_1y + η_2y² + η_3y³ + η_4y⁴`. Jensen's formula `∫_0^1 \log|1 + e(θ)|dθ = 0`
says each factor has geometric mean `1`, so for equidistributed phases `\log_2|P(η)|` is a sum of `256` mean-zero terms of variance `π²/12`:
**the median of `|P|` is `2^{±21}`, its mean about `2^{89}` (`(4/π)^{256}`), its root mean square exactly `2^{128}`** (Parseval, the moment map
being injective). The `L²` mass is log-uniform across scales, carried by the Dirichlet frequencies of 26.3 (the `η` with many phases
near `0`). Every `L²` argument (the energy, 52.1) pays `2^{128}` for a transform whose typical size is `2^{21}`; the hundred bits between the
median and the root mean square are where the proof would have to live, and they are an `L¹`/multifractal statement, not a moment. The
accident count in this language: `acc = (1/r)Σ_ξ Σ_η Ŵ_ξ(η)P(η)` with `Ŵ_ξ` the Fourier transform of the hypersurface's phase on `F_r^4`,
`|Ŵ_ξ(η)| ≤ C r^{−2}` uniformly for a Newton-nondegenerate weight-5 polynomial (Deligne–Adolphson–Sperber, `[D]`): the Weil side *is*
square-root; the loss is entirely in pairing it with the heavy scales of `P`. Hölder gives `C r²·2^{89}`, Cauchy–Schwarz `r²·2^{128}`; the
truth is `2^{−3}`.

**58.6 Signature: the rank-one window and the pencil `[P]`.** `D(T) = e_2e_3 − e_1e_4` is the determinant of the `2×2` window
`[[e_1, e_2], [e_3, e_4]]`, so an accident is a configuration whose window drops rank modulo `r`: `(e_3, e_4) ≡ λ(e_1, e_2)` for some
`λ ∈ P¹(F_r)`, the coincidence of the two ratio maps `e_3/e_1` and `e_4/e_2` on the slice. The count is `Σ_{λ} N_λ` over the `r + 1` planes of a
pencil through the origin of `F_r^4`, each expected to catch `|X|/r² = 2^{−258}` points of the moment image, and rotation by `ω` moves
`λ ↦ ω²λ`, so the planes come in orbits of `128` with equal counts: the field half is "a pencil of `2^{247}` plane-orbits through a
`2^{251.6}`-point Boolean image catches at most `2^{126}` points". The quadric is split (self-dual: rank-one matrices), so its Gauss-sum
duality returns the pencil itself; the elegant form and the hard form coincide.

**58.7 What a proof would look like, and what I think holds `[D]`.** Every specific-instance pseudorandomness theorem I know has two
parts: a count over a family and a rigidity step that transports the count to the instance (Weil: the family is the Frobenius
eigenvalues, rigidity is the trace formula; sum–product: the family is the dilations, rigidity is Ruzsa calculus; Chebotarev: the family
is the primes, rigidity is the Galois group). Here the count over the family exists (§12, §48, §173: the averaged theorem) and the
rigidity step does not: the only symmetries transporting between primes are the `128` conjugates of `𝔭_r` and the `2^{12}` cosets, which
carry the same count, and the integers `N(D(T))`, which the divisor bound controls only on average. What holds, with the confidence of
every measurement at every scale including at `r`: the random model, `acc_0 ≈ 1/8`, a hundred and twenty-six bits inside the prize. How
it closes, ranked as before and unchanged by §57–58: (i) as a protocol theorem with a random prime, where the one provable open piece is
the two-minor coprimality above the horizon (§54); (ii) for the linear problem alone, a 128-dimensional lattice computation that can
exhibit but not certify (58.4); (iii) for the prize as stated, an inverse theorem at square-root strength for a thin algebraic multiset
in a prime field, which does not exist and which the signatures above say would have to be an `L¹`-type statement living in the hundred
bits between Jensen's median and Parseval's mean. The prize is not proved.

## 59. The search in the smooth domain for the missing piece `[P]`/`[T]`/`[D]`, 2026-10-19 (on "search for the missing piece that would get us the closing proof; the smooth domain has all math and physics")

**59.1 What the smooth domain is here, and the bridges.** The smooth domain is the circle with the polygon on it, the archimedean sizes
`|σ_k(D(T))| = |D(T^k)|` of the minor over the Galois orbit of the configuration, Gaussians and theta functions on the lattices, modular
forms, `r`-adic analytic functions. The prime `r` is not in it. What connects them are exact bridges, each an identity: Poisson summation
(theta duality), Hecke's theta decomposition (lattice counts through the class group), Stickelberger and Gross–Koblitz (valuations at `𝔭_r`
of Gauss sums through the `r`-adic Gamma function), Dwork's trace formula (point counts through `r`-adic analytic operators), and
Siegel–Rogers (lattice point counts on average). I ran the field half through each.

**59.2 Theta duality `[P]`.** The linear problem is a theta identity: with the product weight `w(c) = 2^{128−|supp c|}` on ternary vectors,
`Σ_{c ∈ 𝔭_r} w(c) = (1/r)Σ_{ξ ∈ F_r} Φ(ξ)`, `Φ(ξ) = Π_{i<128} 4\cos²(πξρ_i/r)`, which is Poisson summation over the lattice `𝔭_r` (index `r` in
`Z^{128}`). The primal side is what the prize wants (`c = 0` only, `2^{128}`); the dual side's large values sit at the short vectors of the dual
lattice `𝔭_r^*` (the Dirichlet frequencies of 26.3: all `128` phases within `0.06` of zero, `Φ ≈ 2^{250}`), and those contribute only `2^{3}` to the
mean. The identity is exact and symmetric; reading it either way returns the other side. The Gaussian version, `Θ_{𝔭_r}(s) = (s^{128}/r)Θ_{𝔭_r^*}(1/s)`,
at the self-dual point `s = r^{1/128}` has corrections of size `2^{−29}` on the primal side (a vector at the ternary radius) and `2^{−27}` on the dual
(a vector at the dual Gaussian radius): the transference wall of 58.4, now seen as the statement that both lattices sit exactly at their
Gaussian heuristics and the theta function cannot tell which of the two carries the `256`-orbit.

**59.3 The prime ideal above `r` is generated by Jacobi sums `[P]`+`[T]` (new; `jacobi/prime_generated_by_jacobi.py`, 10 s).** Stickelberger gives
`(J(χ^a, χ^b)) = Π_{t ∈ S(a,b)} 𝔭^{(t)}` with `S(a,b) = {t \text{ odd} : ⟨ta/256⟩ + ⟨tb/256⟩ < 1}` (the table's convention; the exponent is the
*carry* of the two fractions, `v_𝔭(J) = ⟨a⟩ + ⟨b⟩ − ⟨a+b⟩`, and by Gross–Koblitz `v_𝔭(g(χ^a)) = a/256`, so the valuations of Gauss sums at a
degree-one prime are the digits and those of Jacobi sums the carries — §44's "signs and carries" at base `r`). The intersection of all supports
containing `t = 1` is `{1}` at every conductor `8` to `256`, and `21` sums `J(χ, χ^i)`, `i ∈ {1,…,13, 15, 17, 19, 23, 28, 36, 51, 85}`, already
intersect to `{1}`. Hence **`𝔭_r = (J(χ,χ^i))_{i}`: the prime above `r` is the ideal generated by Jacobi sums of order `256`**, equivalently by
`r`-adic Gamma values `Γ_r(a/256)Γ_r(b/256)/Γ_r((a+b)/256)` with a carry. Certified on the computed table (§13): the zero set of each
`J(χ,χ^i)` at the `128` roots `ω^t` modulo `r` is exactly `S(1,i)`, `127` rows. What it gives: membership `c ∈ 𝔭_r` is `Z[ζ]`-linear dependence on
`21` explicit elements, each of coefficient norm `√r = 2^{127.4}` (every conjugate has absolute value `√r`), and the field half reads "*the
minor is a `Z[ζ]`-combination of Jacobi sums*". What it does not give: a decision procedure. The Jacobi sums are the only elements of `𝔭_r`
whose membership is known a priori, and they are `2^{117}` times longer than a ternary vector and `2^{92}` times longer than a minor.

**59.4 Hecke theta and the class group `[P]`/`[D]`.** In the canonical embedding the coefficient norm is the trace form, `Tr(cc̄) = 128|c|²`, so
`Θ_{𝔭_r}` is the theta series of the ideal `𝔭_r` of the CM field `K = Q(ζ_{256})`, a modular form of weight `64` and level about `r`, and its
coefficients decompose through Hecke: `#\{α ∈ 𝔭_r : αᾱ = β\} = 256·#\{𝔠 \text{ integral} : 𝔭_r𝔠 \text{ principal}, 𝔠𝔠̄ = (β/π^+)\}`. A ternary vector of
`𝔭_r` is a principal ideal `𝔭_r𝔠` with `𝔠` of norm at most `128^{64}/r = 2^{193}` whose relative norm is a ternary autocorrelation; the question
is therefore about the ideal class `[𝔭_r] ∈ Cl(K)`, an element distributed by Chebotarev in a group of order `h^+h^-` with `h^-` large and `h^+`
Weber's problem, and about which small-norm ideals lie in its inverse class. For the quadric, `𝔭_r | (D(T))` says the cofactor of the minor's
ideal lies in `[𝔭_r]^{−1}`; every accident satisfies it and it decides nothing. The Iwasawa tower `Q(ζ_{2^n})` is the fold tree of the exact
half: `r` splits completely to level `2^{32}` and has degree two beyond (§34), which fixes the Frobenius of `r` in the tower and says nothing
about `[𝔭_r]` in the (unramified) Hilbert class field. Coefficients of index `≤ 2^{14}` of a weight-`64` form of level `2^{255}` lie below the
Siegel main term, where no theory of representation numbers reaches.

**59.5 Dwork, Siegel–Rogers, statistical mechanics `[D]`.** Dwork's trace formula writes `Σ_x ψ(f(x))` over `F_r^n` as a trace of an `r`-adic
operator; to put the polygon into it one writes `x_i = y_i^{(r−1)/256}`, and the degree becomes `5(r−1)/256`: the degree-`r` wall of §45. Siegel's
mean value theorem and Rogers' second moment give the lattice count averaged over lattices: the averaged theorem (§12, §48) once more, with
the admissible primes as the family of Construction-A lattices `\{c : c·(1, ω_p, …, ω_p^{127}) ≡ 0 \pmod p\}`. The Weyl sum over the Boolean cube,
`Σ_y e(ξD(y)/r)`, is the partition function of a five-spin model on the polygon at imaginary temperature; Lee–Yang locates zeros of partition
functions on circles and says nothing about a count; the transfer matrix of the value has bond dimension `28` and the count has none (§31).

**59.6 Verdict.** Every bridge is exact, and every one returns the same unknown under a new name: the ideal class of `𝔭_r`, the small-index
coefficients of its theta series, the `r`-adic digits of the Teichmüller root `ω̃`, the dual lattice's Gaussian-radius vectors, the sign balance.
These are five names for one residue system, and the smooth domain, which has all the mathematics, has no handle on a residue: it sees the
family (Siegel, Hecke, Chebotarev — all theorems, all averaged) and transfers to the instance only through identities that hold both ways.
The one new exact fact, that `𝔭_r` is the ideal of Jacobi sums, is the cleanest description of the prime there is, and it describes the
prime, not the minors. The missing piece is not a theorem waiting in the smooth domain; it is information, and the three closings stand
(random prime; the linear problem by computation; a different code). The prize is not proved.

## 60. The approach of `r`, and whether an alternative approach gives the missing piece `[P]`/`[T]`/`[D]`, 2026-10-19 (on "explain the approach of r, and whether there is an alternative that gives the missing piece")

**60.1 What `r` is, and the four directions from which the proof approaches it `[P]`/`[T]`.** *(a) From the integers.* `r` is not a random
prime: it is the BLS12-381 scalar field, `r = Φ_{12}(x_0) = x_0^4 − x_0^2 + 1` with the sparse parameter `x_0 = −(2^{63} + 2^{62} + 2^{60} + 2^{57} + 2^{48} + 2^{16})`
(six bits), verified. Consequences: `x_0` is a primitive twelfth root of unity in `F_r`; `i = x_0^3` (a `191`-bit sparse integer), `−1 = x_0^6`;
`r = (x_0^2 − 1)^2 + x_0^2`, so the Gaussian prime above `r` is `x_0^2 − 1 − i·x_0`, principal with a sparse generator, and the prime of
`Z[ζ_{12}]` above `r` is `(x_0 − ζ_{12})`, principal with a two-term generator; `2^{16} | x_0` gives `2^{32} ∥ r − 1`, which is why the clock `μ_{2^{20}}` and
the polygon `μ_{256}` exist, both inside the 2-Sylow `μ_{2^{32}}`; the element `2` has `v_2(\mathrm{ord}_r 2) = 28`, so `μ_{256} ⊂ ⟨2⟩` but with an exponent
`\mathrm{ord}_r(2)/256` of `250` bits: the polygon is *not* digital in `F_r`. *(b) From the cyclotomic field.* `𝔭_r = (r, ζ_{256} − ω)` is a degree-one
prime of `Z[ζ_{256}]`, one of `128` conjugates carrying equal accident counts; generated by `21` Jacobi sums (59.3); its class in `Cl(Q(ζ_{256}))`
unknown. The sparsity of the generators at conductors `4` and `12` does not propagate: at conductor `8` the generator is only constrained by
its relative norm `x_0^2 − 1 − i x_0`, and from conductor `64` on the class number exceeds one. The polygon above the 4-torsion (`ω, …, ω^{63}`)
sees nothing of `x_0`. *(c) From the family.* The admissible primes `p ≡ 1 \pmod{2^{20}}` in `[2^{252}, 2^{256})`: the averaged theorem (§12, §48,
§173), exceptional fractions `2^{−103.8}` and `2^{−24.7}`. The BLS family `r(u) = Φ_{12}(2^{16}u)` has about `2^{40}` primes in the window, far below the
`2^{129.6}` exceptional primes the mass bound allows: averaging over the family that produced `r` says nothing. *(d) From `2`.* The fold tower
`Q(ζ_{2^n})` approaches `r` from below: `r` splits completely up to `n = 32` and has degree two from `n = 33` (§34), where its Frobenius is the
antipodal map `ζ ↦ −ζ` on the new torsion — the same involution that makes the exact zeros, acting one level above where the prize lives.

**60.2 What the integer structure of `r` gives, exactly `[P]`/`[D]`.** In base `x_0` the prime reads `1, 0, −1, 0, 1`, so reduction modulo `r` of an
integer `n = Σ n_j x_0^j` is the fold of its base-`x_0` digits by the period-12 sign pattern of `Φ_{12}` (`x_0^6 ≡ −1`, `x_0^4 ≡ x_0^2 − 1`), and *when the
folded digits stay below `x_0/2` the rule is exact*: `r | n` iff the four folded digits vanish (balanced base-`x_0` uniqueness). The norms of
the minors have `62` base-`x_0` digits, folded sums `≈ 10x_0`: the rule is not exact for them, and the casting-out of §44 keeps its carries. The
4-torsion of the polygon is sparse (`±1, ±x_0^3`); the first-moment relations it supports are the antipodal ones already in `Z[ζ]`. Nothing of the
BLS structure reaches the window minor `[D]`.

**60.3 The alternative approach: a prime approached from `2` `[P]`/`[T]`/`[D]`.** The field half becomes digit arithmetic exactly when the polygon is
digital, i.e. `\mathrm{ord}_p(2) = 256d` with `d` small, i.e. `p | Φ_{256d}(2)`. Then `ω = 2^{3d'}`, the polygon is the powers of a small power of `2`, and:
*(i) the linear problem is proved outright* — a signed sum of distinct powers of two is nonzero and below `p` (binary uniqueness), so the
strong linear theorem holds with zero accidents: the Fermat toy theorem of §27, the `15σ` deficit at `65537` of §50; *(ii) the quadric does not
follow*: `D(T) ≡ P_T(8) \pmod p` with `P_T(8)` an explicit integer of about `3850` bits (the minor of the integers `8^i`), and the accident is "the
negacyclic fold of this integer is a multiple of `p`", a statement about the binary digits of *products* (`e_3e_2 − e_4e_1`), the regime where
Mauduit–Rivat stops (sums are exact, products are open), and measured random at `65537` (§27). Candidates at the prize's size: `Φ_6(2^m) =
2^{2m} − 2^m + 1` is prime for `m = 32` (Goldilocks) and composite for `m = 64, 96, 127, 128` `[T]`; `2^{256} − 2^{128} + 1 = Φ_{768}(2)` has no prime factor
below `2·10^6`, so a large prime factor of it (every such `p` has `\mathrm{ord}_p 2 = 768` and a digital conductor-256 polygon) would be the natural
"approached from `2`" field; finding it is the Cunningham factorisation of `2^{384} + 1`, not available here. So: **an alternative approach
exists and converts half of the missing piece into a theorem — the linear half, by binary uniqueness — and leaves the quadric's half as
the digit distribution of products, in base `2`, where at least the exact half's tools live.** It is not available for the prize as posed,
whose prime is approached from `x_0` and from the family, not from `2` `[P]`.

**60.4 Verdict.** The proof approaches `r` through its family (averaging, a theorem that never reaches the instance), through its ideal
(generated by Jacobi sums, a description of the prime and not of the minors), through its integer form (sparse at conductors 4 and 12,
invisible above the 4-torsion), and from `2` through the fold tower (which reaches `r`'s own structure one level above the prize). The only
approach under which the field half becomes a theorem is from `2`, at a prime with a digital polygon; the prize's prime is not such a
prime, and even there the quadric stays open. The prize is not proved.

## 61. Parametric dictionary, the radius as a polygon ratio, and three more forbidden moves `[P]`/`[D]`, 2026-10-19 (on "work parametrically; I thought r was some type of ratio of the polygons; try forbidden moves")

**61.1 The parameters, and which of them are ratios `[P]`.** Field `F_p`, `p` prime (the prize's `p = r`, the BLS12-381 scalar modulus: a *size*,
not a ratio). Domain `μ_D`, `D = 2^d` (`d = 20`); polygon (horizon conductor) `μ_N`, `N = 2^n` (`n = 8`); both exist because `2^{v} ∥ p − 1` with
`v ≥ d` (`v = 32` at `r`). The ratios in the problem: the polygon index `M = (p−1)/N` (the number of cosets of the polygon in `F_p^×`, `2^{247}` at `r`,
the number of independent real Weyl sums, 30.2); the clock-to-polygon ratio `D/N = 2^{d−n}` (`2^{12}` cosets of the polygon in the domain, each
carrying the same accident count); the code rate `k/D = 1/2`; the slice `h = N/2 − 2` (`126`), `|X| = C(N, h)` (`2^{251.6}`), and the threshold
`2^w` with `w = 126 ≈ ½\log_2|X|`. **The answer point is a polygon ratio:** `δ^* = ½ − 8193/2^{20} = ½ − 2/N − 1/D` exactly (`8193 = 2^{13} + 1`,
`2^{13}/2^{20} = 2/256`): half, minus two polygon steps, minus one domain step. The prize sits two points of the horizon polygon inside the
half-distance, which is where the slice `h = N/2 − 2` comes from. So "`r` as a ratio of polygons" is the radius, not the prime; the prime is
the modulus in which the polygon's coincidences are counted.

**61.2 Forbidden move 10: anneal over the ratio of the progression `[P]`.** The minor of a hole set `T ⊂ Z/N` is the value at `x = ω` of one
integer polynomial `P_T(x) = (e_3e_2 − e_1e_4)(\{x^i : i ∈ T\}) ∈ Z[x]`, of degree `≤ 5(N−1)`, nonzero, with coefficients below `p`. For *any* ratio
`x ∈ F_p^×` the points `x^i`, `i ∈ T`, form a geometric progression of length `≤ N`, and `P_T(x) ≡ 0` is "the window minor of the progression
vanishes". The polygon is the one ratio at which the progression closes (`x^{N/2} = −1`), which is what creates the exact zeros and the
rotation orbits; every other ratio of large order gives a progression with no symmetry. Degree counting: each `P_T` has at most `5N` roots,
so **`Σ_{x ∈ F_p^×} acc(x) ≤ 5N·|X|`, the ratio-average of the accident count is at most `5N/(p−1)·|X| = 5N × \text{random}`** — a theorem at the
prize's prime, for the prize's polynomial, with no averaging over primes. What it exposes: the polygon ratio `ω` is one of `p − 1` ratios and is
visibly exceptional (its `2^{N/2 − 1}`-type exact zeros against a ratio-average of `2^{11}` per ratio), so the move cannot transfer the average
to it; the field half in this language is "*the closed progression is exceptional only by its exact zeros*". The family of ratios is thick
(`2^{255}`), so the mass bound allows up to `5N|X|/2^{w} = 2^{136.6}` exceptional ratios: the `N/2` conjugates of `ω` would fit a million times
over. Restricting the anneal to the 2-Sylow `μ_{2^{v}}` (the fold clock, the only ratios whose progressions ever close at a 2-power) gives
`Σ_{x ∈ μ_{2^v}} acc(x) ≤ 5N|X|` still, averaged over `2^{v} = 2^{32}` ratios: `2^{230.6}` per ratio, vacuous — the thin-family wall again. Over the
configurations instead (forbidden move 11): `#\{x : P_T(x) = 0\}` by Weil is `≤ 1 + (5N − 1)√p`, worse than the degree bound, because the
degree `5N` of the minor polynomial is what it is: the degree wall of §45 in its simplest form.

**61.3 Forbidden move 12: the prize at its own splitting horizon `[D]`.** Pretend the code's conductor were the prime's horizon `2^{v}`
(34.1): then the local rule (G1) applies, generic configurations are accidental at rate `1/p^2` and only the Frobenius-fixed and near-exact
strata at rate `1/p`; the dangerous configurations become a *census* (structured strata, countable, the exact half's methods), and the
generic ones are twice as safe as needed. This is the closest the catalogue comes to a provable shape: a census of symmetric configurations
plus a generic rate. What it exposes: the generic `1/p^2` is two independent conditions, and its proof is the same genericity statement as the
split case's `1/p`, one condition up. The code sits `v − n = 24` folds below `r`'s horizon; the move cannot be legalised by folding, because the
conductor of the code is fixed by the answer point (61.1).

**61.4 The parametric missing piece after all anneals `[D]`.** Every anneal gives "the instance is at most a constant times the family average"
as its forbidden step, and the mass bound fixes which families can carry it: a family of size `Φ` allows `≤ \text{mass}/2^{w}` exceptional members,
mass `= |X|·\text{(divisors per element)}`; so the step is *consistent* with the family only when `Φ ≫ |X|·H/2^{w} ≈ 2^{130}`. Primes (`2^{229.9}`) and
ratios (`2^{255}`) pass and give the random model on average; conjugates (`2^{7}`), cosets (`2^{12}`), the 2-Sylow ratios (`2^{32}`), and the BLS family
(`2^{40}`) fail, and the instance itself is a family of size one. Between a thick family's average and its one member there is no legal move in
the catalogue, old or new: the ten forbidden moves each remove one quantifier (prime, ratio, configuration, field, place, level) and each
returns the random model for the family and silence for the member. Parametrically, the prize's field half is the statement
`acc(ω, p) ≤ 2^{w}` for one `(ω, p)` with `2^{w} ≈ √|X|`, and the theorems are `\mathbb{E}_{p}\,acc ≈ |X|/p` and `\mathbb{E}_{x}\,acc ≤ 5N|X|/p`. The prize is not proved.

## 62. The generic member of a prime family, and the crystal theorem `[P]`/`[T]`, 2026-10-19 (on "get the generic formula for prime members, and see how it relates to the problem")

**62.1 The generic formula `[P]`.** A family of primes `p = Φ_K(y)` (`K` the family's conductor, `y` the parameter) has as *generic member* the
ring `Z[ζ_K]`: `F_p = Z[ζ_K]/(y − ζ_K)`, the prime ideal above `p` at conductor `K` is principal with the two-term generator `y − ζ_K`, and every
identity in `Z[ζ_K]` holds modulo every member. The BLS family is `K = 12`: its generic member is `Z[ζ_{12}] = Z[i, √3]`, which contains the
polygon's 4-torsion and nothing above it (60.1). The problem lives at conductor `N = 2^n`; the field half is generic for the family exactly
when `ζ_N ∈ Z[ζ_K]`, i.e. `N | K`. The family that matches the polygon is `K = N`: **`p = Φ_N(y) = y^{N/2} + 1`, the generalised Fermat primes.** Then
`𝔭 = (ζ − y)`, `F_p = Z[ζ_N]/(ζ − y)`, and reduction modulo `𝔭` is evaluation of the power-basis coordinates at `ζ = y`: *the field half is a digit
statement in the exact half's own ring.* The clock exists there too: `p − 1 = y^{N/2}`, so `v_2(p − 1) = (N/2)v_2(y) ≥ 128` for even `y`.

**62.2 Theorem (crystal primes) `[P]`.** *Let `N = 2^n`, `p = y^{N/2} + 1` prime, `y ≥ 2`, and `α = Σ_{j<N/2} c_j ζ_N^j ∈ Z[ζ_N]` with `|c_j| < y` for all `j`.
Then `α ∈ 𝔭 = (ζ − y)` iff `α = 0`.* Proof: `α ∈ 𝔭` iff `Σ c_j y^j ≡ 0 \pmod p`; `|Σ c_j y^j| ≤ (y−1)(y^{N/2} − 1)/(y − 1) < p`, so the integer is `0`; then
`y | c_0` with `|c_0| < y` gives `c_0 = 0`, divide by `y` and repeat. *Corollary.* For any family of cyclotomic integers of coefficient height
`B` (the window minors `D(T)`, every rung's minors, every determinant of the census), **the accident set at a crystal prime with `y > B` is
exactly the exact zeros, at every conductor dividing `N`.** The strong linear theorem is the case `B = 1`, `y = 2` (Fermat primes, binary
uniqueness, §27, §48); the quadric is the case `B = B(N,h)`. The condition is "Kummer at base `y`": the exact half's mechanism (uniqueness of
digits at the place `2`) transported to the place `p`, which is possible precisely when `p` has enough bits per antipodal pair to hold a digit:
`\log_2 p / (N/2) = \log_2 y > \log_2 B`.

**62.3 Numbers `[T]`** (`genfermat/genfermat_theorem.py` 20 s, `genfermat/height_256.py` 4 min). Conductor `16`, slice `6`: exact height `B = 21`;
`110` primes `y^8 + 1` with `y < 3000` (`y = 2, 4, 118, …`): zero accidents at every one, including the two with `y ≤ B`. Conductor `32`, slice `14`:
sampled height `≥ 275` (crude bound `47 138`); at the first prime `y^{16} + 1` with `y > 47 138` (`y = 47 146`, `249` bits) zero accidents in
`20 000` hole sets. **Conductor `256`, slice `126` (the prize):** sampled height `B ≥ 29 843 = 2^{14.9}` over `20 000` hole sets (rms coefficient
`2^{10.2}`; near-exact sets are small, `2^{5.2}`); rigorous crude bound `B ≤ C(126,3)C(126,2) + C(126,4)·126 = 2^{31.8}`. The smallest generalised
Fermat prime above the sampled height is `y = 29 858`, `p = y^{128} + 1` of `1 903` bits; the rigorous theorem needs `y > 2^{31.8}`, `p` of at least
`4 096` bits. **The prize's prime has `254.86/128 = 1.99` bits per antipodal pair; the crystal threshold is `14.9` (sampled) to `31.8` (proved).**

**62.4 How it relates to the problem `[P]`/`[D]`.** (a) `r` is a generic member of the conductor-12 family, so the generic-member theorem holds
at `r` only at conductor `12` (the exact casting-out rule of 60.2 for small folded digits); at conductor `256` it is `13` to `30` bits per pair
below the crystal threshold, which is the parametric statement of why the field half is open at `r`: *the prime is too small for its polygon
to be a crystal.* (b) Above the threshold the field half *is* the exact half (one theorem, digit uniqueness); below it the digits overflow,
reduction modulo `p` adds carries across the `N/2` positions, and the accident count becomes the random model — the crystal/gas transition
of §38 located at `\log_2 y = \log_2 B`. (c) The prize's `2` bits per pair is the "cost equals entropy" line (`\log_2 p ≈ \log_2|X|`); the
crystal needs `16` times more. (d) A protocol over a generalised-Fermat field of `≥ 4 096` bits (heuristically `≥ 1 903`) has every
bounded-height accident at every level exact, so its whole field half collapses to the exact half; what remains open there is only what
is not a bounded-height cyclotomic statement (the pieces fenced outside the census), and the field size then makes counting arguments
available that the `255`-bit field forbids. For the prize as posed, the theorem says exactly how far `r` is from a prime at which the
field half is a theorem: `13`–`30` bits per pair. The prize is not proved.

## 63. Is the prize configuration-specific, and the formulas for one configuration and for the count `[P]`, 2026-10-19 (on "so the problem we are concerned for the prize is configuration-specific? how to express this as a formula: divisibility, trigonometry, norms, powers")

**63.1 What is specific to the configuration and what to the prime `[P]`.** For a hole set `T ⊂ Z/N` the minor is a cyclotomic integer with an
explicit integer coordinate vector, `D(T) = Σ_{j<N/2} c_j(T) ζ^j`, `c(T) ∈ Z^{N/2}`, computed by the exact half alone (no prime: `c(T)` is the fold
of the convolution `E_3*E_2 − E_4*E_1` of the subset-sum counts of `T`, `height_256.py`). The prime enters as *one linear form*
`λ_ω(c) = Σ_j c_j ω^j \bmod p`, equivalently as the lattice `𝔭_p = \ker λ_ω ⊂ Z^{N/2}` of index `p`. So:

> **accident**`(T, p)` ⟺ `λ_ω(c(T)) ≡ 0 \pmod p` ⟺ `c(T) ∈ 𝔭_p`; **exact zero** ⟺ `c(T) = 0`.

The configuration-specific object is the point `c(T)`; the set `C = \{c(T) : T\}` of all of them is fixed, finite (`2^{251.6}` nonzero points of
height `≤ B`), and prime-free; the prime-specific object is the hyperplane. **The prize is not configuration-specific: it is the count**
`acc(p) = #(C ∩ 𝔭_p) ≤ 2^{w}`. The quadric's nonlinearity lives entirely in `C` (a Boolean slice pushed through a weight-5 map); the prime acts
linearly. Per configuration everything is decidable by evaluation; the prize is about `2^{251.6}` evaluations at once.

**63.2 The same predicate in every language, for one configuration `[P]`.** With `Q_T(x) = Σ_j c_j(T)x^j ∈ Z[x]` (degree `< N/2`) and `ω` the
polygon root modulo `p`:
- *divisibility:* `p \mid Q_T(ω)` (an integer below `p·N B/2` once `ω ∈ [0,p)`), i.e. `Q_T(ω) = kp` for some `|k| ≤ NB/2`;
- *polynomial:* `ω` is a root of `Q_T` modulo `p`; across the conjugates, `\gcd(Q_T(x), x^{N/2} + 1) ≠ 1` in `F_p[x]`;
- *norm:* `p \mid \mathrm{Res}_x(x^{N/2} + 1, Q_T(x)) = N_{K/Q}(D(T)) = Π_{k \text{ odd}} Q_T(ζ^k)` — an integer of about `(N/2)\log_2(NB/2) ≈ 2^{11.5}` bits
  at the prize — is the accident at *some* conjugate; at the prime itself the norm cannot say which, and `Σ_k acc_k = (N/2)·acc` with all
  conjugates equal, so `acc ≈ (2/N)·#\{T : p \mid \mathrm{Res}\}`;
- *trigonometry:* write `D(T) = a_T(C) + ζ b_T(C)` with `C = ζ + ζ^{−1}` and `a_T, b_T ∈ Z[C]` (Chebyshev coordinates); the modular cosine
  `C_1 = ω + ω^{−1} ∈ F_p` is a root of the real cyclotomic polynomial `Ψ_N` (degree `N/4`), and the accident at `𝔭` or `𝔭̄` is
  `p \mid a_T(C_1)^2 + a_T(C_1)b_T(C_1)C_1 + b_T(C_1)^2`, i.e. the relative norm `N_{K/K^+}D(T) = D(T)\overline{D(T)}`, a polynomial identity in
  `\cos(2π/N)` read modulo `p`; over `C` the same polynomial at the real angle is `|D(T)|^2 > 0` for every non-exact `T`;
- *powers:* `[\text{accident}] = 1 − Q_T(ω)^{p−1} \bmod p` (Fermat), and `Q_T(ω) = F(p_1, …, p_4)` with the power sums `p_k = Σ_{i∈T} ω^{ik} = Σ_{i∈T} g^{ik(p−1)/N}`;
- *characters:* `[\text{accident}] = (1/p)Σ_{ξ ∈ F_p} e(ξ Q_T(ω)/p)`;
- *crystal (62):* if `p = y^{N/2} + 1` and `|c_j| < y`, then `p \mid Σ c_j y^j` ⟺ `c = 0`: the digit form.

**63.3 The count, in the same languages `[P]`.** `acc(p) = #(C ∩ 𝔭_p) = Σ_T (1 − Q_T(ω)^{p−1}) = (1/p)Σ_ξ Σ_T e(ξ Q_T(ω)/p) ≈ (2/N)·#\{T : p \mid N(D(T))\}`.
The random model is "`λ_ω` is a random linear form on `C`", (G0). What each language adds: divisibility gives the averaged theorem (a nonzero
integer has few large prime factors); the norm gives the unconditional exact-half-type exclusions (`N(D(T)) < p` never accidental; ternary
supports `≤ 15` by AM–GM); trigonometry gives the archimedean picture (the near-exact family is where `|D(T)|` is small, 34); powers give the
Fermat congruence of 58.2 (the count is its own residue); characters give the Weyl sums and the sign balance; the crystal form gives the
only proved field half (62), at primes with a digit per antipodal pair. **None of them changes the object: a fixed finite set of integer
vectors of bounded height and one hyperplane of index `p` through the origin; the prize is the number of points on the hyperplane.** The
prize is not proved.

## 64. Assuming the missing property: the conditional chain and what it leaves `[D]`/`[P]`, 2026-10-19 (on "assume that we have the missing property, continue with the conjecture")

**64.1 The property, stated once, parametrically `[D]`.** Let `p` be an admissible prime, `𝔭 = 𝔭_p` the degree-one prime of `Z[ζ_N]` above it, and call
a family `C ⊂ Z[ζ_N] ∖ \{0\}` *explicit* if it is indexed by configurations of the census (hole sets, pencils, lines, strata) through a fixed
polynomial map of bounded height, and likewise an explicit family of polynomials in `Z[ζ_N][γ_1, …, γ_t]`. **(A_p), arithmetic
transversality of `𝔭` at the square-root scale:**
> *(A1)* for every explicit family `C`, `\big|\#(C ∩ 𝔭) − |C|/p\big| ≤ \sqrt{|C|}`, and for an explicit family of polynomials the number of
> `γ ∈ F_p^t` at which all members vanish is within `\sqrt{·}` of the random model `|C|·p^{t−c}` (`c` the number of independent conditions);
> *(A2)* no single explicit nonzero census integer (base-locus minor, elimination constant, `G_{2^{128}}`) is divisible by `p`.

(A1) is the orbit-level Poisson conjecture (10.7) with the distribution forgotten and only its square-root discrepancy kept; (A2) is the
finitely many "`p ∤ M`" statements the chain names. Both hold in the random model; (A1) is proved on average over primes for the horizon
family (§12: exceptional fraction `2^{−103.8}`; §48/§173 for the odd moments) and (A2) is a `1/p` event per integer. Neither is proved at `r`
(§§57–63: the information is one residue system). This section takes (A_r) as given.

**64.2 What (A_r) closes, in the order of the chain `[D]`.**
1. *The horizon (10.7, §367 of the framework).* `|X| = C(N, N/2 − 2) = 2^{251.6}`, so `\#(C ∩ 𝔭) ≤ 2^{251.6}/r + 2^{125.8} < 2^{126}`: the window
   minor's accidents are within budget, with `0.2` bits to spare, the exact zeros being handled by the pairing lemma (exact half, proved).
2. *Levels above the horizon (§54).* The two-minor condition: apply (A1) to `\{D_1(T)\}` to get `X_1 = \{T : D_1 ∈ 𝔭\}` of size `≤ |X|/p + \sqrt{|X|}`,
   then (A1) to the explicit subfamily `\{D_2(T) : T ∈ X_1\}`: `≤ |X|/p^2 + \sqrt{|X|/p} + |X|^{1/4}`, the `1/p` per rung of §54 with the unit-ideal
   exceptions (`16/p^2`, measured) absorbed. Every level of the census gets the random rate with square-root error.
3. *The census-bearing layer* is already closed at `r` unconditionally (peel note §12.1, `2^{126.64} < 2^{126.857}`); (A_r) adds nothing.
4. *Quadratic type* (peel §12.2): the Laurent statement for `S ↦ q_S` and "no accidental concurrency at `r`" (expected `10^{−53}`) are (A1)/(A2)
   for explicit families of resultants; type 1 and 2 were bounded at `r` already. Closes.
5. *One-class levels 256–1024* (peel §12.3): the base-locus statement "the monomial line is not in `Bs_r`" is one fixed integer matrix of
   full rank over `Q` whose relevant minor must be nonzero modulo `r`: (A2). Closes.
6. *(L1), rich lines are carrier lines* (peel §12.4′): over `F_r` richness beyond `128` bad parameters is a rank drop of a structured matrix
   whose minors are explicit polynomials in `(γ_1, …, γ_t)` over `Z[ζ]`; (A1) in polynomial form bounds the bad `γ` by the random model, i.e.
   rich lines are carrier lines at `r`. Closes, *given* the overdetermined-rank formulation of §12.4′, which is a reading there.
7. *Pair-poor strata at levels `≥ 2048` (SR)* and *layers `≥ 3`*: recorded as "an arithmetic input at a single split prime" and "a global
   argument"; under the end-state's reading that every open piece is arithmetic transversality at `r`, (A1) closes them, with the same caveat
   as 6: the reduction to transversality is a reading, not a theorem, for these two.

**64.3 The conditional theorem and its parametric shape `[D]`.** *Assume (A_r), and the reductions of 64.2(6–7) as recorded. Then the structured
census at `δ^* = ½ − 2/N − 1/D` is within budget at `r`, and the proximity gap holds for `RS[F_r, μ_D, D/2]` at `δ^*` with the list size of the
exact half.* Parametrically, (A_p) is consistent with the budget only when `\sqrt{|X_N|} ≤ 2^{w}`, i.e. `N·H(½ − 2/N) − ½\log_2 N ≲ \log_2 p`:
**the horizon polygon is the largest polygon the field can count**, `N ≈ \log_2 p` rounded to a power of two, and the radius it buys is
`δ^*(p, D) = ½ − 2/N − 1/D`. At `r` that is `N = 256`, `δ^* = ½ − 8193/2^{20}`: the prize point is the extremal point of the family under (A), which
is why the margin there is `0.2`–`0.86` bits and why no polygon ratio beyond it is reachable at `255` bits. Under the full conjecture (10.7,
Poisson at mean `|X|/(|\mathrm{rot}|·p)`) the count is `O(1)` instead of `2^{126}`, and the margin becomes `124` bits: the conjecture is far
stronger than what the prize uses, and (A1) is the exact amount used.

**64.4 What (A_r) does not close `[D]`.** The characteristic-zero pieces: the exact half `(E)` for general pencils (framework §380.2, "which
configurations have a balanced histogram with distinct ratios", a finite algebraic question over `Q(ζ)`); the field-free content of (L1) if
the rank-drop formulation of §12.4′ does not cover every rich line; the global argument for layers `≥ 3`. These are not about `r`; they are
the exact half's unfinished business, and (A) neither helps nor hurts them. **So the prize, with the missing property granted, reduces to
finitely many characteristic-zero statements, each decidable in principle over `Q(ζ_N)` and none yet proved in general.** And (A_r) itself
remains what §§57–63 say it is. The prize is not proved.

## 65. The one property `[C]`, 2026-10-19 (on "select one property, the core missing property, which you believe holds")

**65.1 The property.** Let `p` be an admissible prime, `𝔭 = (p, ζ_N − ω)` the degree-one prime above it, `X` the set of hole sets `T ⊂ μ_N` with
`|T| = N/2 − 2`, `Z_0 ⊂ X` the antipodal unions (the exact zeros, pairing lemma), and `D(T) = e_2e_3 − e_1e_4 ∈ Z[ζ_N]` the window minor.

> **(H) — no resonance at the horizon.**  `#\{T ∈ X ∖ Z_0 : D(T) ∈ 𝔭\} ≤ \sqrt{|X|}`.

At the prize: `N = 256`, `|X| = 2^{251.6}`, `\sqrt{|X|} = 2^{125.8}`, budget `2^{126}`; `𝔭 = 𝔭_r`. This is (A1) of §64 for the one family that matters,
the minimal statement that closes the horizon, and the statement every route of §§12–63 reduced to: the sign balance of the `2^{247}` real Weyl
sums (§53), "`r` is not an atom of the factor measure" (58.3), "the hyperplane `\ker λ_ω` of index `r` holds at most `\sqrt{|C|}` of the minor
vectors" (63.1), the inverse theorem at square-root strength (§16), the moment-map transversality (G0) at the horizon (§26).

**65.2 What I believe holds, and how strongly.** The truth, I believe, is the strong form: **zero accidents at `r`** — `𝔭_r` contains no window
minor of a non-antipodal hole set — with the orbit-level Poisson law (10.37) giving it probability `1 − 2^{−11.3}` (mean `|X|/(256·r) = 2^{−11.3}`
accidental orbits), and (H) itself failing with probability below `2^{−200}` under every model consistent with the measurements. The reasons,
in the order I weight them: (i) *no mechanism* — an excess needs a correlation between `r` and the Mertens-distributed resonance spectra of the
configurations, and the five known mechanisms (Galois/Frobenius symmetry, subfield, digital structure, shared factors, short vectors of `𝔭_r`)
are each excluded or measured negligible at `r` (§56, §§59–60: the prime is generic at conductor 256, a crystal only at conductor 12);
(ii) *the family* — (H) holds at all but `2^{−103.8}` of the admissible primes by the averaged theorem (§12), and the stronger odd-moment
statement at all but `2^{−24.7}` (§48, §173); (iii) *the measurements* — orbit-level Poisson exact at the model primes (10.37), the minor's
residues at `r` uniform on every visible scale (§39), Weyl sums and their signs structureless (§§30, 53), degree-two decomposition with nothing
unexplained; (iv) *the physics* — at two bits per antipodal pair the digits of the minor overflow the modulus by `13`–`30` bits (§62), so the
reduction is a carry-mixing map with no conserved quantity beyond the exact zeros: a gas, not a crystal.

**65.3 What would refute it, and what it is worth.** A refutation is a vector: `2^{126}` hole sets whose minors lie in `𝔭_r`, which by 63.1 is a
family of explicit integer vectors on one hyperplane; it would come with a mechanism (a short vector of `𝔭_r` at the ternary radius for the
linear shadow, a symmetry of the configuration family relative to `ω`), and none is in sight. Granted, (H) closes the horizon with `0.2` bits
to spare and, with its polynomial form at the other levels (§64), everything arithmetic in the chain; what remains is characteristic zero.
Proved, it would be the first square-root-strength statement about one prime ideal and one explicit thin set in a prime field; nothing of
that kind exists, and §§57–63 say why. The prize is not proved.

## 66. Investigating (H): the core–singles decomposition, the strata, and the incidence form `[P]`/`[T]`/`[D]`, 2026-10-19 (on "investigate it")

**66.1 The decomposition `[P]`** (`coresingles/core_singles.py`, identity verified at conductors 32 and 256 on 700 random hole sets at three
primes). Every hole set splits uniquely as `T = A ∪ U`: `A` its antipodal pairs (the *core*, `a` pairs), `U` its pair-free *singles*
(`|U| = h − 2a`). Since `A = −A`, all odd elementary symmetric functions of `A` vanish and the even ones are those of `B = A^2 ⊂ μ_{N/2}` (one
square per pair): `e_2(A) = −e_1(B)`, `e_4(A) = e_2(B)`. Expanding `e_k(A ∪ U) = Σ_j e_j(A)e_{k−j}(U)` in `D = e_2e_3 − e_1e_4`:
> **`D(T) = D(U) + e_1(U)·h_2(B) − e_1(B)·e_3(U)`**, with `h_2(B) = e_1(B)^2 − e_2(B) = Σ_{i≤j} b_ib_j` the complete homogeneous function.
The core enters only through its first two moments at conductor `N/2` (the fold-down), the singles through their own minor and `e_1, e_3`.
Special cases: `|U| = 0`: `D = 0` (the exact zeros, pairing lemma); `|U| = 2`: `D = (u + v)·h_2(B)`, a *product* — the accident depends on
the core alone and every choice of the two singles shares it (the clump of §36); `|U| ≥ 3`: no factorisation, accidents are individual.

**66.2 The strata `[T]`.** At the model (conductor `32`, slice `14`, `p = 100129`, `3·10^6` samples) the accidents by number of pairs `a` are
`0, 2, 6, 12, 8, 0, 0` for `a = 0, …, 6` against the random `0.1, 1.9, 7.8, 11.7, 6.8, 1.5, 0.1`: **the random rate stratum by stratum**, total
`28` against `30`, and all `80` exact zeros at `a = 7`. At the prize (`N = 256`, `h = 126`), `|X_a| = C(128,a)C(128−a, 126−2a)2^{126−2a}`: the bulk is
`a ≈ 31 ± 4` (`2^{248.8}` at `a = 31`), the near-exact strata are negligible as sets (`a ≥ 50`: `2^{−38}` of `X`; `a = 62`: `2^{137.2}`, i.e. `2^{124.15}`
cores × `8580` single-pairs; `a = 63`: the `2^{124.15}` exact zeros). A failure of (H) can therefore sit in the bulk only as individual accidents,
or in a near-exact stratum only through its lower-conductor condition.

**66.3 The clump family and the norm wall `[T]`/`[P]`** (`coresingles/clump_rate.py`, `clump_norms.py`). The `|U| = 2` stratum is accidental iff
`h_2(B) ∈ 𝔭` for the core. At the model (`B` a 6-subset of `μ_{16}`, `8008` cores), over `60` primes `≡ 1 \pmod{32}` in `[10^4, 1.8·10^4]` the count of
accidental cores is **`0` against `35` expected** — and the reason is exact: the norms `N(h_2(B))` over `Z[ζ_{16}]` are at most `18 433` (no exact
zero, minimum `1`), so no prime above `18 433` ever divides one; the resonance spectrum of the family is the finite set of `20` primes
`\{97, 193, 257, 449, …, 18433\}`, residues `1, 3, 7, 17, 31 \pmod{32}`. This is the exact-half mechanism of §34 ("`N(D) < p` is never accidental")
switching off an entire stratum. At the prize the same family (`B` a 62-subset of `μ_{128}`) has `|h_2(B)| ≈ 35` per embedding, norms about
`2^{328} > r`: the wall is not in force, the random count is `2^{124.15−254.9} = 2^{−131}` accidental cores, and (H) would need `2^{126}/8580 = 2^{112.9}`
of them — `51` bits above the square root of the family, `11` bits below its size. The threatening strata are thus those where the lower
conductor statement has least room, which is the bulk itself.

**66.4 The incidence form of (H) `[P]`/`[D]`.** Write `M(B) = (e_1(B), h_2(B)) ∈ F_p^2`, the fold-down moment image of the core, and for the
singles the line `L_U : e_1(U)·q − e_3(U)·e + D(U) = 0` in the `(e, q)`-plane. By 66.1,
> **accident**`(T)` ⟺ `M(B) ∈ L_U`, and `(H)` ⟺ `Σ_a I(P_a, L_a) ≤ \sqrt{|X|}`,
an incidence count between the point multiset `P_a = \{M(B) : |B| = a\}` (at most `2^{124}` points, with multiplicity the fibres of the two-moment map
at conductor `N/2`, whose exact collisions are `μ_4`-coset exchanges) and the line family `L_a` (`2^{150}` lines at the bulk). The random model gives
`|P_a||L_a|/p ≈ 2^{3}` at the bulk and `2^{−3}` in total; the finite-field Szemerédi–Trotter bounds (Stevens–de Zeeuw `I ≲ (|P||L|)^{11/15}`) give
`2^{184}` against the needed `2^{126}`: polynomial savings, where the square root is needed, as in §57. Two readings: for a fixed core the
accidents among its singles are the zeros of the *deformed minor* `D(U) + q·e_1(U) − e·e_3(U)` with `(e,q) = M(B)` — the same problem with two
parameters and no exact half; for fixed singles the accidental cores are the 62-subsets of `μ_{N/2}` on the quadric `h_2 = α e_1 + β`,
`(α, β) = (e_3(U)/e_1(U), −D(U)/e_1(U))` — (H) one conductor down, with parameters. Averaged over *all* `(α, β) ∈ F_p^2` the quadric count is exactly
`|P_a|/p` per parameter (each core lies on `p` of the `p^2` quadrics): a theorem, the thick-family anneal of 61.4. The parameters the problem
uses are the image of the singles map, a thin algebraic set of `2^{150}` points in a plane of `2^{510}`; **(H) is the statement that the
singles' parameter image is not correlated with the cores' moment image**, two explicit thin sets from one polygon.

**66.5 What the investigation establishes `[D]`.** (i) (H) is self-similar across the fold: core at conductor `N/2`, singles as a two-parameter
deformation, so a proof by induction on the conductor would have to carry a deformed minor with parameters in `F_p^2` — the deformation
destroys the exact half (no antipodal structure for generic `(e,q)`), which is why the induction of §41 does not close. (ii) Accidents cannot
clump except through the `|U| = 2` family, whose condition is a lower-conductor statement with `51` bits of room, dead at the model by the norm
wall; the bulk is individual, so a failure of (H) would be `2^{126}` unrelated coincidences on a hyperplane. (iii) The incidence form puts (H)
in the one finite-field geometry where the gap between the known bounds and the truth is quantified: `2^{184}` (Szemerédi–Trotter) against
`2^{126}` (needed) against `2^{−3}` (random). Nothing here changes 65.2; it sharpens where a counterexample cannot be. The prize is not proved.

## 67. Correction to the energy route, and (H) as a collision statement with room `[P]`/`[X]`/`[D]`, 2026-10-19 (on "continue exploring for a closing proof")

**67.1 The off-diagonal inequality `[P]`, correcting 52.1.** Let `h(v) = #\{T ∈ X̄ : D(T) ≡ v\}` on class representatives (`κ = 70` exact-collision
classes, `|X̄| = |X|/κ = 2^{245.5}`), and `\text{Coll} = Σ_v h(v)(h(v) − 1) = #\{(T, T′) : T ≠ T′, D(T) ≡ D(T′) \pmod{𝔭}\}` the *off-diagonal* collision count.
Trivially `h(0)(h(0) − 1) ≤ \text{Coll}`, so **`acc = κ·h(0) ≤ κ(\sqrt{\text{Coll}} + 1)`.** 52.1 used `h(0) ≤ \sqrt{Σ_v h(v)^2}` and kept the diagonal `|X̄|`,
which dominates in the sparse regime (`|X̄| < p`) and produced `2^{128.9}`; subtracting it, the random value `\text{Coll} = |X̄|^2/p = 2^{236.1}` gives
`acc ≤ 2^{124.2}`, **`1.8` bits inside the budget**, and the budget is met as long as
> **(C12)** `\text{Coll} ≤ (2^{126}/κ − 1)^2 = 2^{239.7} = 12.1 × |X̄|^2/p`.
So the energy route is not dead: it transfers (H) (`0.2` bits of room, a count at one value) to (C12) (`3.6` bits of room relative to random, a
count over all values at once). (C12) is stronger than (H) — it bounds every fibre — and of the same type: `\text{Coll}` is the accident count of the
difference polynomial `D(T) − D(T′)` on `2^{491}` ordered pairs, random `2^{236.1}`, needed `2^{239.7}`, below the pair family's own square root
`2^{245.5}`. At the model (conductor 32, `p = 100129`) the Weyl energy is `4709.23|X′|` against the random `4709.17` (52.1), i.e. `\text{Coll}` within
`10^{−5}` of random where a factor `12` is needed. The retraction tags are placed in 52.1; 43.2's original claim of room was right in
conclusion and wrong in derivation, and stays `[X]` as written.

**67.2 (C12) in multiplicative form `[P]`.** Dilating one member of a pair by the clock, `D(gT) = g^5 D(T)`, so `\text{Coll}_c = #\{(T,T′) : D(T) ≡ c·D(T′)\}`
is the same for all `c ∈ μ_{256}`, and `Σ_{c ∈ μ_{256}} \text{Coll}_c = #\{(T,T′) : D(T)/D(T′) ∈ μ_{256}\}`. Over all `c ∈ F_p^×` the classes sum to the number of
pairs with both minors nonzero (each pair determines its `c`): the dilation anneal of 61.2 and BGK's Lemma 3, exact. By orthogonality on
`F_p^×/μ_{256}`,
> `256·\text{Coll} = \dfrac{256}{p − 1} Σ_{χ^{(p−1)/256} = 1} |S_χ|^2 − (\text{diagonal})`, `S_χ = Σ_{T ∈ X̄} χ(D(T))`,
and (C12) reads: **the mean square of the `2^{247}` multiplicative character sums `S_χ`, over the characters trivial on the polygon, is at most
`4.45·|X̄|`** (random: `|X̄|`). Additive side: `\text{Coll} + |X̄| = (1/p)Σ_ξ |S(ξ)|^2` (the Weyl energy, 52.1); multiplicative side: the character
sums trivial on the polygon. Both are Parseval identities; the content is the same `12×`.

**67.3 Where this leaves the search `[D]`.** The closing statement now has three equivalent faces with their rooms: (H) itself (`0.2` bits, one fibre),
(C12) (`3.6` bits, all fibres, additive energy), and the character form (`2.2` bits in the mean square, multiplicative). A method that loses a
constant factor below `12` in the collision count would close the horizon; every known method loses `p^{γ}` or more (§57), so the gain is
in the *shape* of the target, not in its reach: (C12) is an additive-energy statement about an explicit multiset in `F_p`, the object the
sum–product literature is built around, with the multiplicative symmetry of the clock already built into its character form. The
mass criterion (61.4) applied to the dilation classes: the `256` polygon classes are `2^{−247}` of all classes and the pigeonhole over classes
allows `2^{−3.6}` of them to be `12×` heavy — the identity class is not excluded by counting, as always. The prize is not proved.

## 68. The framing for a paper: statement, theorems, the conjecture, and what is pending `[D]`, 2026-10-19 (on "clarify the framing, how would you present it on a paper, what is pending, what is the final conjecture")

**68.1 Title and thesis.** *Proximity gaps for Reed–Solomon codes over prime fields: the characteristic-zero half, the averaged theorem, and the
genericity of one split prime.* Thesis: the proximity gap of `RS[F_p, μ_D, D/2]` at the radius `δ^* = ½ − 2/N − 1/D` (`N = 2^n` the horizon
polygon, `D = 2^d` the domain) is a statement about the zeros of one explicit family of cyclotomic integers, the window minors of the
hole sets of the polygon, in two halves: their zeros in characteristic zero (classified, a theorem) and their extra zeros modulo the one
degree-one prime `𝔭_p` of `Z[ζ_N]` above `p` (the field half). The field half is proved on average over primes, proved exactly at crystal primes,
reduced at every prime to a square-root-discrepancy statement about one explicit set and one hyperplane, and conjectured at `p = r`.

**68.2 Section plan.**
1. *Setup.* The code, the answer point as a polygon ratio, the structured census, and its horizon: hole sets `T ⊂ μ_N`, `|T| = N/2 − 2`, and
   the window minor `D(T) = e_2e_3 − e_1e_4 = s_{(2,2,1)}(T)`, a weight-5 Schur function; the coordinate vector `c(T) ∈ Z^{N/2}` in the power basis.
   Accidents: `D(T) ∈ 𝔭_p` with `D(T) ≠ 0`. (§§10, 35, 61, 63.)
2. *The characteristic-zero half* `[P]`. The pairing lemma: `D(T) = 0` in `Z[ζ_N]` iff `T` is a union of antipodal pairs (2-adic valuations, the fold
   tree, Kummer at the prime `2`); the core–singles decomposition `D(T) = D(U) + e_1(U)h_2(B) − e_1(B)e_3(U)` (66.1); the exact-collision classes.
3. *The field half: theorems.* (a) *Averaged theorem* `[P]`: for all but a `2^{−103.8}` fraction of the admissible primes in `[2^{252}, 2^{256})` the accident
   count is within budget (§12; mass method, divisor bound). (b) *Strong linear theorem* `[P]`+`[T]`: odd-moment accidents are ternary vectors of
   `𝔭_p`; zero at all but `2^{−24.7}` of the admissible primes (§48, round note §173, harness o026uf). (c) *Crystal theorem* `[P]`+`[T]`: at
   `p = y^{N/2} + 1` with `y` above the coefficient height, the accidents are exactly the exact zeros (§62). (d) *Energy reduction* `[P]`:
   `acc ≤ κ(\sqrt{\text{Coll}} + 1)`, so the budget follows from off-diagonal collisions within `12×` of random (§67), equivalently from the mean square
   of the polygon-trivial multiplicative character sums (67.2). (e) *Unconditional exclusions at `r`* `[P]`: no configuration of norm below `p`,
   no ternary support `≤ 15`, no digital or subfield mechanism; the prime ideal is generated by `21` Jacobi sums (59.3); orbit quantisation (58.4).
4. *The conjecture and its evidence.* Stated in 68.3; evidence: exact orbit-level Poisson at the model primes (10.37), the random rate stratum by
   stratum (66.2), residues at `r` uniform on every visible scale (§39), Weyl sums and signs structureless (§§30, 53), degree-two decomposition
   complete, the Fermat deficit (structure gives fewer zeros, §50), the five mechanisms excluded (§56), the crystal threshold placing `r` in the
   gas regime by `13`–`30` bits per pair (62.4).
5. *The conditional theorem.* Under (A_r) — the conjecture's square-root form for the explicit census families plus the finitely many named
   integers — the structured census at `δ^*` is within budget and the gap holds (§64), with the characteristic-zero remainders listed.
6. *Why one prime is hard.* The quantifier (family average versus member), the scale (`√|X|`, where the large spectrum is the whole field), the
   BGK no-go (§57), the mass criterion for families (61.4), the crystal threshold (62), the information reading (59.6).
7. *Open problems* (68.4).

**68.3 The final conjecture.** It should be about a subgroup and a prime, not about a code.

> **Conjecture (genericity of a degree-one prime on a small subgroup).** Let `N = 2^n`, let `p ≡ 1 \pmod N` be prime, and let `𝔭` be a degree-one
> prime of `Z[ζ_N]` above `p`, so that `Z[ζ_N]/𝔭 ≅ F_p` maps `ζ_N` to a generator `ω` of the subgroup `μ_N ⊂ F_p^×`. Let `F` be a symmetric polynomial with
> integer coefficients, and for `h ≤ N` let `X_h` be the `h`-subsets of `μ_N` and `Z_h = \{T ∈ X_h : F(T) = 0 \text{ in } Z[ζ_N]\}` the characteristic-zero
> zeros. Then the accidental zeros `A_h(𝔭) = \{T ∈ X_h ∖ Z_h : F(T) ∈ 𝔭\}` are, over the `N` rotation orbits of `X_h`, Poisson-distributed with mean
> `|X_h ∖ Z_h|/(N·p)`; in particular
> **`|A_h(𝔭)| ≤ |X_h|/p + \sqrt{|X_h|}`.**

In words: *reduction modulo a degree-one prime adds to the characteristic-zero zeros of a symmetric family on the 2-power polygon only Poisson
noise at the rate `1/p`.* The prize is the case `N = 256`, `h = 126`, `F = s_{(2,2,1)}`, `p = r`, where `\sqrt{|X_h|} = 2^{125.8}` against the budget `2^{126}`;
the Poisson form gives `O(1)` accidents and a `124`-bit margin. What is known about it: true at every crystal prime (with zero noise, 62), true on
average over primes for the horizon family (§12) and for `F = p_k`, `k` odd, at all but `2^{−24.7}` of primes (§48), true in the random model, exact at
the orbit level at every model prime tested, and reducible at any prime to the collision form (C12) or to the incidence form (66.4). False
over `F_{p^2}` (10.11) and false for hyperplanes at Fermat primes in the *other* direction (fewer zeros, §50): the conjecture is about degree-one
primes and is a lower bound on nothing.

**68.4 What is pending.**
1. *The conjecture at `r`* — the field half. One residue system's worth of information (§59.6); no method at square-root strength for one prime
   (§57); the energy form needs collisions within `12×` of random (§67); the linear shadow is decidable heuristically (sieve, 57.6) but not
   certifiably.
2. *The characteristic-zero remainders* (§64.4): the exact half `(E)` for general pencils; the field-free content of (L1) beyond the rank-drop
   formulation; the global argument for layers `≥ 3`. These are finite algebraic questions over `Q(ζ_N)`, not about `r`.
3. *Reductions recorded as readings* (peel note §12.4′, §12.5): that (L1), the pair-poor strata and layers `≥ 3` are exactly arithmetic
   transversality at `r` — to be made theorems before the conditional theorem of §64 is a theorem under the conjecture alone.
4. *Numerical residue*: the coefficient height `B(256, 126)` (sampled `2^{14.9}`, proved `2^{31.8}`); the BKZ block-50 line for 48.4; the two-minor
   coprimality above the horizon as an instance of the conjecture for pairs (§54).
5. *The protocol theorem*: the gap at `δ^*` for a random admissible prime, provable today at the horizon (§12) and at all levels once item 4's
   pair statement is averaged; the honest deliverable if the prize's prime is replaced by a random one.

The prize is not proved.

## 69. Attacking (C12) with the core–singles decomposition `[P]`/`[T]`/`[D]`, 2026-10-19 (on "attack (C12), the collision form, with the core–singles decomposition")

**69.1 The Weyl sum factors through the core transform `[P]`** (`coresingles/weyl_factor.py`; identity verified to `10^{−11}` on 40 random `ξ` at the
model). On a stratum (`a` antipodal pairs, singles `U` of size `h − 2a`), by 66.1,
> `S(ξ) = Σ_T e(ξD(T)/p) = Σ_U e(ξD(U)/p)·P̂_U(ξ·v_U)`, `v_U = (−e_3(U), e_1(U))`, `P̂_U(η) = Σ_{B \text{ compatible with } U} e((η_1e_1(B) + η_2h_2(B))/p)`,
the two-dimensional Fourier transform of the core moment image at conductor `N/2` (cores disjoint from the classes of `U`), sampled at a
frequency set by the singles, and twisted by the singles' own minor phases. The core transform has an explicit inner structure: `h_2 = (p_1^2 + p_2)/2`,
and the quadratic phase in `p_1` linearises by the Gauss-sum identity `e(αx^2/p) = (G(α)/p)Σ_s e((sx − s^2/4α)/p)`, so
> `P̂(η) = (G(η_2/2)/p)·Σ_{s ∈ F_p} e(−s^2/(2η_2 p))·Λ_a(η_1 + s, η_2/2)`, `Λ_a(α, β) = [z^a]\,Π_{b ∈ μ_{N/2}}\big(1 + z·e((αb + βb^2)/p)\big)`:
the core side is a Gauss integral of the *moment-curve products* `Λ_a(α, β)` — the products over the polygon of conductor `N/2` with the quadratic
phase `αb + βb^2` that §42 (decoupling for the moment curve) and §46 (`β = 0`: `Φ(ξ) = Π 4\cos^2`) studied as the base of the fold tower. So the
collision count `\text{Coll} + |X̄| = (1/p)Σ_ξ|S(ξ)|^2` is the energy of a bilinear pairing: *singles phases* `e(ξD(U))` — the minors of pair-free
configurations, the irreducible objects (no core, the decomposition stops) — against *core transforms*, Gauss-averaged moment-curve products.

**69.2 The three scales at the model `[T]`** (conductor 32, slice 14, `p = 100129`, stratum `a = 5`, 400 of the 4368 cores, `2.1·10^6` configurations,
40 random `ξ`): `|S(ξ)|^2/|X_a| = 0.91` on average (random model `1`); dropping the singles' phases but keeping the core transform,
`(Σ_U |P̂_U|)^2/|X_a| = 2^{14.5}`; dropping everything, `2^{21.0}`. So at the model the core transform alone supplies `2^{6.5}` of the `2^{21}` of
energy cancellation and **the singles' phases supply `2^{14.5}` — the number of distinct singles keys is `2^{14.8}`**: the cancellation across
the singles is complete (their phases behave as independent), and the core side is square-root-cancelled relative to its own size (`|P| ≈ 2^{8.8}`,
`2^{6.5}` of a possible `2^{8.8}`, the exact-collision classes taking the rest).

**69.3 What the attack yields `[D]`.** (C12) needs `\text{Coll} ≤ 12×` random, i.e. the energy within a factor `12` of `|X̄|`. At the prize bulk
(`a ≈ 31`) the singles number `2^{150}` per core-class and the cores `2^{101}`; the two sides must each cancel to their square root *and* the pairing
must not correlate. The decomposition shows exactly which cancellation is which: the core side is an explicit integral of moment-curve products
(the object of finite-field decoupling, which gives `p^{−γ}` savings, not `√`, §42 and §57); the singles side is the pair-free minor, for which the
decomposition is trivial — the pair-free configurations are where the exact half has its deepest results (the rank theorem, framework §316)
but no field-half tool. Without the singles' phases the bound is `|L|·(\text{core energy})`, a loss of `|L| = 2^{150}` at the prize, as the model's
`2^{14.5}` shows in miniature. **So (C12) through the decomposition is: the `2^{150}` pair-free minors of the singles have square-root-cancelling
phases against the Gauss-averaged moment-curve products of the cores.** Neither factor is provable at `r` today; the decomposition converts the
one unknown into two cleaner unknowns, both at the random scale, and locates `2^{150}` of the `2^{251}` needed bits in the pair-free stratum. The
prize is not proved.

## 70. How far `δ^*` is proved without the conjecture `[P]`/`[D]`, 2026-10-19 (on "how far can we prove δ* without the conjecture?")

With `δ = ½ − a/D`, `D = 2^{20}`, the answer point `a^* = 8193` (`δ^* = 0.4922`), and the three regimes of 28.2:

| what | rung `a` | `δ` | status |
|---|---|---|---|
| all lines, every field | `≥ 217 167` | `≤ 0.293` (Johnson) | **proved**, field-free (pairwise agreements) |
| the coordinate line, every 255-bit prime | `≥ 39 088` | `≤ 0.4627` | **proved** at `r` by the conjugacy lever (framework §385), `γ`-free windows only (§386) |
| carrier lines, linear type, the census-bearing layer | `8193` | `0.4922` | **closed at `r`** unconditionally (peel §12.1, census `2^{126.64} < 2^{126.857}`, all finite checks at `r`) |
| carrier lines, quadratic types 1–2 | `8193` | `0.4922` | bounded at `r` (`0.72·C_1`); the classification and "no accidental concurrency" open |
| a random admissible prime, the horizon level | `8193` | `0.4922` | **proved** on average (§12: all but `2^{−103.8}`); levels above need the pair form (§54) |
| all lines, `45 722 < a < 217 167` | | `0.293 < δ < 0.456` | not proved; a size-only argument is *not refuted* (no subfield counterexample); worth `110` queries |
| all lines, `8193 ≤ a ≤ 45 722` | | `0.456 < δ ≤ 0.492` | not proved; **every proof must use primality** (subfield lines refute size-only arguments); worth `15` queries; needs (H) for carriers and (L1) for the rest |

So without the conjecture: the proximity gap at `δ^*` is proved for the coordinate line, for the carrier lines of linear type (the family that
realises the census at the answer point), and for a random prime at the horizon; for *all* lines it is proved only to Johnson. Between Johnson
and `δ^*` lie `110` queries of size content, where an unconditional improvement is conceivable and unproved, and `15` queries of primality content,
where (H) and (L1) at `r` are necessary. The prize is not proved.

## 71. What keeps us from all lines, and induction across the tower, the rungs, the fold and the bases `[P]`/`[D]`, 2026-10-19 (on "what keeps us from all lines? can we use induction across the tower/rungs/fold/numerical bases?")

**71.1 The one statement: (L1), rich lines are carrier lines.** A line is a pencil `u + γv` of received words; `γ` is *bad* at rung `a` when `u + γv`
agrees with some codeword on `k + a` positions (a witness set); the line is *rich* when its bad set exceeds the list budget. The proven safety
beyond Johnson is for *carrier* lines, whose witnesses come from the structured census (block and free-row pencils, the polygon configurations).
(L1) says every rich line is a carrier. What keeps us from it, in the order the campaign found: (i) over a field of size below `2^{128}` it is
*false* — a random line has essentially every `γ` bad (peel §12.4′) — so no field-free proof exists and every proof must use `|F| ≥ 2^{255}` or
primality; (ii) at `r` a random line is safe from rung `4 114` on, and a line with more than `128` bad parameters is a solution of an
*overdetermined* system (`t·8192` witness conditions on `2^{20}` unknowns), i.e. lies on a proper subvariety whose equations have coefficients in
`Z[ζ][γ_1, …, γ_t]`; (L1) is then two statements — *characteristic zero*: the consistency variety of `> 128` witnesses is exactly the carrier family
(a finite algebraic question, unproved, §64.4), and *at `r`*: its reduction acquires no new component, the elimination constants are prime to
`r` ((A2) of §64); (iii) every counting route to (L1) has a floor: flat counting bottoms at `2^{135.4}` against `2^{126.857}` (§12.4), the long-arc
certificate covers only patterns with `≤ 32` arcs, peeling and amplification never meet (`j ≈ 38`), moments over lines are dominated by the
carriers. **So for all lines the obstruction is a structure theorem over `Q(ζ)` that has not been proved, plus the same one-prime genericity as
the carriers.** The conjecture (H) controls the carriers; (L1) controls everything else; both are needed in the last 37 500 rungs (§28.2).

**71.2 The rungs are the fold tower `[P]`.** With `n = 2^{20}` and `δ = ½ − a/n`, the horizon conductor of rung `a` is `L = 2n/a`:

| rung `a` | `δ` | queries | horizon conductor `L` | the horizon census at `r` |
|---|---|---|---|---|
| `217 167` (Johnson) | `0.293` | `256` | `≈ 10` | trivial |
| `131 073` | `0.375` | `189` | `16` | `C(16,6) = 8008`, exhaustive in a second |
| `65 537` | `0.4375` | `154` | `32` | `C(32,14) = 4.7·10^8`, **exhaustive at `r` in minutes** |
| `32 769` | `0.4687` | `140` | `64` | `C(64,30) = 2^{60.7}`: the computational wall |
| `16 385` | `0.4844` | `134` | `128` | `2^{124}` |
| `8 193` (answer) | `0.4922` | `131` | `256` | `2^{251.6}` |

Climbing from Johnson to the answer point is five folds. Each fold squares the configuration count and squares the budget (cost equals entropy
at every level, 28.3): no level is easier by counting, but levels `≤ 32` are *decidable* — the horizon census at rung `65 537` can be certified at
`r` by exhaustive evaluation, the same enumeration the model ran at `p = 100129`. That is the furthest the field half of the horizon can be
*computed* at `r`: `δ = 0.4375`, `154` queries, for the carrier family, with the levels above the horizon still needing the pair form (§54).

**71.3 Induction across the fold `[P]`/`[D]`.** Folding is linear: `(u + γv)_{\text{fold}} = u_{\text{fold}} + γ v_{\text{fold}}`, so a line folds to a line one
conductor down with the same parameter `γ`. A witness set `S` folds to a witness set iff it is *pair-rich*: agreement on `x` and on `−x` gives
agreement of the fold at `x^2`, so the folded agreement set is `S ∩ (−S)`, of relative size `≈ ρ_S^2` for a set of density `ρ_S` with no pair
structure. At `δ^*` the agreement density is `½ + 2^{−7}`, and a pair-poor set folds to density `¼`: below everything. So **the induction along the
tower transports exactly the pair-rich witnesses**, which are the structured ones — the carriers — and this is the mechanism by which the
carrier family is closed (block theorem and descent, framework §§136–145, the exact half lifting adiabatically, 28.3). The pair-poor witnesses
are invisible to the fold; (L1) is the statement that they do not make a line rich; and the pair-poor strata are precisely the open item (SR)
at levels `≥ 2048` (peel §12.5). The induction cannot be completed from below because its hypothesis at level `L` says nothing about the
pair-poor sets at level `2L`, and the accidents do not lift either ((G2): independent level to level). What an induction *can* carry is the
exact half; what it drops is the field half and the pair-poor bulk — the two open halves.

**71.4 Induction on the rung, and on the numerical base `[D]`.** On the rung within one conductor: the bad sets are monotone (`bad at a ⟹ bad at
a′ < a`), the budget is not, and the step `a ↦ a − 1` costs one more witness position with no structure to exploit; the exact half's rung inductions
(the radial law, escape depth, §16 of the chart) are 2-adic statements about valuations and do not see the prime. On the base: the crystal
theorem (§62) is base-`y` digit uniqueness, and at a crystal prime (A2) comes for free — every named elimination constant is a bounded-height
cyclotomic integer, hence prime to `p` — so at such primes (L1) reduces to its characteristic-zero half alone. At `r`, two bits per antipodal pair,
the digits overflow and no base carries the induction; the casting-out of §44 and §60 is exact only for small folded digits.

**71.5 Verdict.** All lines fail on one unproved characteristic-zero structure theorem (overdetermined witnesses ⟹ carrier), on the same one-prime
genericity as the carriers, and on the fact that every induction available — the fold, the rung ladder, the numerical base — transports the
pair-rich, exact, structured part and drops the pair-poor, accidental, generic part, which is exactly where the gap between Johnson and `δ^*`
lives. The computable frontier at `r` is conductor `32`, rung `65 537`, `δ = 0.4375`, for the horizon census of the carrier family. The prize is
not proved.

## 72. The parametric map `[P]`/`[D]`, 2026-10-19 (on "continue parametrically")

**72.1 The formulas.** Field bits `b = \log_2 p`, domain `n = 2^d` (`d = 20`), rate `½`, rung `a` (`δ = ½ − a/n`), budget `2^{w} ≈ p^{1/2}` (128-bit
soundness). Horizon conductor of a rung: **`L = 2n/a`**; horizon census `|X_L| = C(L, L/2 − 2) ≈ 2^{L − ½\log_2(πL/2)}`; the structured census of the
carrier family is `≈ 2^{n/a} = 2^{L/2}`. Hence:
- **Answer point.** Safe iff `2^{L/2} ≤ 2^{b/2}` iff `L ≤ b`: `L^*(b) =` the largest 2-power with `|X_L| ≤ 2^{b}`, i.e. **`L^* ≈ b`**, `a^* = 2n/L^*`,
  `δ^* = ½ − 2/L^* − 1/n`. At `b = 255`: `L^* = 256`, `a^* = 8192 (+1)`, `δ^* = 0.49219`: the prize point. *The radius of the prize is half minus two over
  the bit length of the field.*
- **Bits per antipodal pair at the answer point:** `b/(L^*/2) = 2` for every `b` that is (just below) a 2-power — by construction the answer
  point is the critical line, cost = entropy, and the margin `b/2 − ½\log_2|X_{L^*}| = ¼\log_2(πL^*/2) + (b − L^*)/2` is logarithmic: `1.1` to `3.2` bits
  across all field sizes. For `b` strictly between 2-powers (`192`, `384`) `L^*` stays at the lower 2-power and the margin jumps to `(b − L^*)/2`
  (`34`, `66` bits): **a 255-bit field is the worst case of its answer point, a 384-bit field has the same answer point with 66 bits to spare.**
- **The trivial fold.** `acc ≤ |X_L| ≤ 2^{b/2}` iff `L ≤ b/2`: one fold below the answer point the horizon field half is trivial by counting
  (`b = 255`: `L = 128`, `a = 16 384`, `δ = 0.4844`, `134` queries). The prize lives in the single fold between `L = b/2` and `L = b`.
- **Crystal.** Exact (zero accidents) at `p = y^{L/2} + 1` with `b/(L/2) > \log_2 B(L)`, `B` the coefficient height (`2^{14.9}` sampled, `2^{31.8}` proved at
  `L = 256`): the answer point's own `2` bits per pair are `7.5`–`16×` short; the gap at `δ = ½ − 2/256` is a theorem over crystal fields of `1 903`
  (heuristic) to `4 096` (proved) bits.
- **Averaged.** The exceptional fraction of admissible primes is `≈ 2^{\,\log_2|X_L| + \log_2(H/b) − b/2 − \log_2 Π}` with `Π ≈ 2^{b}/(b\ln 2·n)`: `≈ 2^{−b/2 + d + O(\log b)}`;
  at the answer point: `2^{+10}` (vacuous) at `b = 31`, `2^{−6}` at `64`, `2^{−37}` at `128`, `2^{−99}` at `255`, `2^{−228}` at `512`. **The averaged theorem needs
  `b > 2d + O(\log b)`:** the field must have more than twice the domain's bits.
- **Decidable.** The horizon census is enumerable iff `|X_L| ≲ 2^{34}` iff `L ≤ 32`: at a `b`-bit field the computable rungs are `a ≥ 2n/32 = 65 536`
  (`δ ≤ 0.4375`); the answer point itself is computable only for `b ≤ 32` (BabyBear-size fields).
- **Lines.** A random line is safe from rung `a_{\text{safe}} = n/b` (`4 112` at `255` bits); size-only (field-uniform) proofs are refuted up to
  `a_{\text{size}} = n/\log_2 q_{\min}(n)`, `q_{\min}` the least prime `≡ 1 \pmod n`: `45 975` at `n = 2^{20}` (`δ = 0.456`), `4 096` at `2^{16}`, `614 057` at `2^{24}`.
  Primality is needed exactly for `a^* ≤ a ≤ a_{\text{size}}`.

**72.2 The table** (`n = 2^{20}`; `L^*`, `a^*`, `δ^*`, margin in bits, bits per pair, crystal, decidable, exceptional fraction, random-line safety rung, queries):

| `b` | `L^*` | `a^*` | `δ^*` | margin | bits/pair | crystal | decidable | exc. fraction | `a_{\text{safe}}` | queries |
|---|---|---|---|---|---|---|---|---|---|---|
| 31 | 32 | 65 536 | 0.4375 | 1.1 | 1.94 | no | **yes** | `2^{+10}` | 33 825 | 154 |
| 64 | 64 | 32 768 | 0.4688 | 1.8 | 2.00 | no | no | `2^{−6}` | 16 384 | 140 |
| 128 | 128 | 16 384 | 0.4844 | 2.0 | 2.00 | no | no | `2^{−37}` | 8 192 | 134 |
| 192 | 128 | 16 384 | 0.4844 | 34.0 | 3.00 | no | no | `2^{−133}` | 5 461 | 134 |
| **255** | **256** | **8 192** | **0.4922** | **1.7** | **1.99** | no | no | `2^{−99}` | 4 112 | 131 |
| 384 | 256 | 8 192 | 0.4922 | 66.2 | 3.00 | no | no | `2^{−293}` | 2 731 | 131 |
| 512 | 512 | 4 096 | 0.4961 | 2.4 | 2.00 | no | no | `2^{−228}` | 2 048 | 129 |
| 4096 | 4096 | 512 | 0.4995 | 3.2 | 2.00 | no | no | `2^{−2018}` | 256 | 128 |

**72.3 What the map says `[D]`.** (i) The prize is not a coincidence of BLS12-381: every field sits on its own critical line at its own answer
point, with two bits per antipodal pair and a logarithmic margin; the choice of a 2-power field size makes the margin minimal. (ii) The field
half is trivial one fold down, exact at crystal primes many folds up in field size, and provable on average whenever the field has twice the
domain's bits; at the answer point of a 2-power field none of these applies, which is the design of the prize. (iii) The same answer radius
`δ^* = ½ − 2/256` over a 384-bit prime (not a 2-power size) has `66` bits of margin: there the energy route (§67) needs collisions within `2^{132}`
of random instead of `12×` — still unproved at one prime, but the first regime where a lossy method could close. (iv) Primality is needed in a
window of rungs that depends only on the domain (`a^* ≤ a ≤ n/\log_2 q_{\min}(n)`), and the random-line safety rung `n/b` falls below `a^*` exactly
when `b > L^*/… `, i.e. always at the answer point: random lines are never the problem, structured ones are. The prize is not proved.

## 73. The open part besides the conjecture, parametrically `[P]`/`[D]`, 2026-10-19 (on "work on the open part besides the conjecture, parametrically")

**73.1 The list.** Besides (H) at `r`, the chain leaves (§64.4, §68.4, peel §12.5): (i) **(L1)₀**, the characteristic-zero structure theorem for
lines, "rich ⇒ carrier"; (ii) **(E)** for general pencils (balanced histograms with distinct ratios, over `Q(ζ)`); (iii) the global argument for
layers `≥ 3` and the quadratic classification (the Laurent statement for `S ↦ q_S`); (iv) **the pair statement above the horizon**, the only
*arithmetic* open piece with room, which upgrades the random-prime protocol theorem from the horizon to all levels. This section works (i) and
(iv), the two that can be stated and attacked parametrically; (ii) and (iii) are finite algebraic questions in the framework's own language.

**73.2 (L1)₀: the witness relations `[P]`.** Code `C = RS[F, μ_n, k]`, `k = n/2`, distance `d = n/2 + 1`, rung `a`, line `u + γv`. A parameter `γ_i` is bad
iff `u + γ_i v = c_i + w_i` with `c_i ∈ C` and `w_i` supported on a *hole set* `T_i`, `|T_i| = n/2 − a`. Eliminating `u`: **`(γ_i − γ_j)·v ≡ w_i − w_j \pmod C`**,
so `v \bmod C` is determined by any two witnesses, and three witnesses `i, j, k` with distinct parameters give the *cyclic codeword*
> `Ω_{ijk} = (γ_j − γ_k)w_i + (γ_k − γ_i)w_j + (γ_i − γ_j)w_k ∈ C`, supported on `T_i ∪ T_j ∪ T_k`.
*Overlap lemma.* If `|T_i ∪ T_j ∪ T_k| ≤ n/2` then `Ω_{ijk} = 0` (a codeword below the distance), and then on `x ∈ T_i ∖ (T_j ∪ T_k)` the relation reads
`(γ_j − γ_k)w_i(x) = 0`, so `\mathrm{supp}\,w_i ⊆ T_j ∪ T_k` for each of the three: *each essential hole set is covered by the other two.* For hole sets
in general position the union has size `≈ 3(n/2 − a) > n/2`, `Ω_{ijk}` may be a nonzero codeword, and one triple constrains nothing (`a < n/6`); the
constraint comes from the number of witnesses: the conditions `H_{T_i}(u + γ_iv) = 0` are `a` linear conditions each on the `n` syndrome unknowns
`(σ_u, σ_v)`, so **for `t > n/a` witnesses the system is overdetermined** and has a nonzero solution only on the determinantal locus of the
`ta × n` matrix `M(T_1..T_t; γ_1..γ_t)`, whose minors are polynomials in the `γ_i` with coefficients in `Z[ζ_n]` (the Lagrange weights `λ_{S}(x)x^j`).
At the answer point `n/a = 128`; a rich line has `2^{126.9}` witnesses, `2^{140}` conditions on `2^{20}` unknowns: the dependencies among the conditions
must be structural, and the carrier family (hole sets = unions of cosets of `μ_M` plus `< ℓ_0` points, Theorems A and C of the framework) is the
known source of such dependencies: its witnesses descend to the quotient polygon `μ_{n/M}` and the dependencies are the exact-half identities.
**(L1)₀, parametric:** *for `t > n/a` witnesses with distinct parameters, every irreducible component of the locus `\{\mathrm{rank}\,M < n\}` on which the
line is non-degenerate (`v ∉ C`) is a carrier component (periodic hole sets up to `< ℓ_0` points).* What is proved: the random case (generic hole
sets give `\mathrm{rank}\,M = n` — the field-free content of 12.4′, exact in characteristic zero by the Lagrange structure), the carrier components
(Theorems A, C, the block theorem), and at `(n, k, a) = (16, 8, 4)` over `F_{17}` the extremality of the periodic family among all lines `[T]`. What is
not: that there is no third kind of component. The proof plan the relations suggest: the cyclic codewords `Ω_{ijk}` over all triples of a rich line
span a subcode supported on unions of three hole sets; a subcode of `RS[μ_n, k]` with many low-weight words supported on structured sets is a
"subfield/coset" subcode (the BCH-type structure of codewords vanishing on cosets), which is the periodicity. This is a statement about low-weight
codewords of an RS code on a group — characteristic-zero, combinatorial — and it is where (L1)₀ should be attacked.

**73.3 The pair statement above the horizon `[P]`/`[D]`.** At the horizon the averaged theorem is the mass method on one minor: incidences `(T, 𝔭)`
with `𝔭 | D(T)`, `N𝔭 ≥ P_0`, are at most `|X_L|·H/\log_2 P_0`, which spread over `Π` primes gives the random rate `|X_L|/p` with room
`\log_2(2^{w}Π) − \log_2|X_L| ≈ 104` bits (`2^{−103.8}` exceptional fraction). One level up the census needs two minors to vanish, `D_1 = e_2e_3 − e_1e_4` and
the next window `D_2 = e_3e_4 − e_2e_5`, and the mass method on either gives only the one-condition rate `1/p`, which is not enough (the level's
configurations outnumber the horizon's by `2^{L}`). The two-condition rate needs the *joint* incidence count `#\{(T, 𝔭) : 𝔭 \mid D_1(T), 𝔭 \mid D_2(T), N𝔭 ≥ P_0\}`,
i.e. `Σ_T ω_{P_0}((D_1(T), D_2(T)))`, the number of large prime factors of the ideal generated by both minors: so
> **the pair statement:** all but a `2^{−ρ}` fraction of the level-`2L` configurations have `(D_1(T), D_2(T))` free of prime factors of norm `≥ P_0`,
with `ρ` set by the budget (`ρ ≈ 148` at level `512` with the naive slice count; the random fraction is `≈ P_0^{−1} = 2^{−252}`, so the room is about
`100` bits; the campaign's level structure, peel §12.3, fixes the exact `ρ`). It is arithmetic but *averaged over primes*, with room, and it is
exactly what §54 measured: the unit ideal except at the syzygy rate `16/p^2` and at non-split small primes, which do not count. Its content, by the
window matrix: `𝔭 | D_1, D_2` means the `2 × 3` window `[[e_1, e_2, e_3], [e_3, e_4, e_5]]` has rank `≤ 1` modulo `𝔭` (when `e_1, e_3 \not≡ 0`), i.e. the
elementary symmetric functions of `T` are *geometric modulo `𝔭`* through five terms, `e_{j+1} ≡ λe_j`: a Prony/Padé rank-one condition on the
configuration's generating function `E_T(z) ≡ 1 + e_1z/(1 − λz) + O(z^6) \pmod 𝔭`. In characteristic zero no subset of the polygon is geometric through
five terms except the structured ones (an exact-half statement); the pair statement says that modulo large primes this happens at the random
rate, averaged. A proof would bound `Σ_T \log N((D_1(T), D_2(T)))` outside an explicit structured set; elimination identities `αD_1 + βD_2 = R(e)` do not
suffice (they bound the primes of `R(T)`, a large number, not of the gcd), so the needed input is the coprimality of two consecutive window minors
as algebraic integers for all but a `2^{−ρ}` fraction of configurations — a statement about *pairs of values*, with `100` bits of room, the most
provable-looking arithmetic statement left in the chain.

**73.4 Summary of the open part, parametric.** (L1)₀: a characteristic-zero theorem about low-weight codewords `Ω_{ijk}` of `RS[μ_n, n/2]` supported on
unions of three hole sets of size `n/2 − a`, for `t > n/a` witnesses — attackable by coding theory. The pair statement: coprimality of consecutive
window minors at large primes for all but `2^{−ρ}` of configurations one level above the horizon — attackable by averaging with `100` bits of room.
(E) and layers `≥ 3`: finite algebra over `Q(ζ)`. None of these is (H); each is needed with it. The prize is not proved.

## 74. Following the elegant proofs `[P]`/`[D]`, 2026-10-19 (on "continue parametrically, follow the elegant proofs")

**74.1 The exact half of the pair statement `[P]`.** Both window minors are odd in the odd elementary functions: `D_1 = e_2e_3 − e_1e_4` and
`D_2 = e_3e_4 − e_2e_5` vanish whenever `e_1 = e_3 = e_5 = 0`, i.e. on every antipodal union, and `D_1 = 0` forces an antipodal union on the slice
(pairing lemma). So the exact rank-one locus of the window `[[e_1,e_2,e_3],[e_3,e_4,e_5]]` is exactly the exact-zero locus of the horizon:
`Z(D_1, D_2) = Z(D_1) = \{\text{antipodal unions}\}` — the second condition adds no exact zeros and, modulo a large prime, adds one independent
condition on every non-antipodal configuration: the `1/p^2` rate of §54 has its exact half for free. (A geometric window `e_{j+1} = λe_j`
through five terms with `e_1 ≠ 0` never occurs on the polygon; the rank-one locus is the degenerate `e_{odd} = 0` one.)

**74.2 The small-element criterion `[P]`.** For the ideal `I_T = (D_1(T), D_2(T)) ⊂ Z[ζ]`: *if `I_T` contains a nonzero element of norm below `P_0`,
no prime of norm `≥ P_0` divides `I_T`* (such a prime would divide the element). So the pair statement follows from exhibiting, for all but a
`2^{−ρ}` fraction of configurations, a combination `αD_1(T) + βD_2(T)` of norm `< 2^{252}` — per-embedding size below `4`: a near-unit. The syzygy
`e_3D_1 + e_1D_2 = −e_2(e_1e_5 − e_3^2)` gives explicit elements, all of the minors' height; a near-unit combination is a Bézout certificate
`I_T = (1)`, which is the statement itself. The criterion says what a proof must produce (units in the ideal) and that no formal elimination
produces it: the pair statement is the generic coprimality of two explicit algebraic integers, averaged over configurations.

**74.3 (L1)₀ as sparse recovery on the half-spectrum `[P]`.** For `RS[F, μ_n, k]`, `k = n/2`, the syndrome of a word `w` is its half-spectrum
`ŵ(j) = Σ_{x ∈ μ_n} w(x)x^j`, `j = 1, …, n/2` (the dual code is the other half). A witness `u + γv = c + w` with `w` supported on a hole set `T`,
`|T| = ρ = n/2 − a`, says exactly:
> **`γ` is bad iff `μ + γν` is the half-spectrum of a `ρ`-sparse signal on `μ_n`**, `μ = σ(u)`, `ν = σ(v) ∈ F^{n/2}`,
and `V_T = \{\text{half-spectra supported on } T\} = \mathrm{span}\{(t^j)_{j ≤ n/2} : t ∈ T\}` has codimension `a`, with `V_T^⊥ = x·Z_T(x)·F[x]_{<a}`,
`Z_T = Π_{t∈T}(x − t)`: `p ∈ V_T` iff the sequence `(p_j)` satisfies the recurrence of `Z_T` on its `a` windows — Prony on the half-spectrum. A
rich line is a line in `F^{n/2}` meeting more than budget-many of the `C(n, ρ)` subspaces `V_T` at distinct points. Pairs of bad parameters give
`ν = \widehat{(c_i − c_j)}/(γ_i − γ_j)` on the half: *the fixed vector `ν` is the half-spectrum of a `2ρ`-sparse signal in `\binom{t}{2}` ways*, and
triples give `3ρ`-sparse signals with vanishing half-spectrum, the cyclic codewords of 73.2. **The carrier family is the extremal family of the
uncertainty principle on `Z/2^k`**: signals supported on unions of cosets of a subgroup have lacunary spectra (the Donoho–Stark–Meshulam
extremals, already placed at 10.x of this note), which is why a line of coset-supported signals has a whole subgroup's worth of bad parameters.
(L1)₀ in this language: *if a line in half-spectrum space meets more than `n/a` of the `V_T` in general position, then the sparse preimages
are periodic* — a Kneser-type structure theorem (small doubling of supports ⇒ a stabiliser subgroup) for the specific additive relation
`c_i − c_j ≡ (γ_i − γ_j)·s \pmod{C^⊥}` among the `ρ`-sparse preimages. That is the elegant proof to follow: it is a theorem about supports in
`Z/2^k` and spectra, with no prime in it, and its known cases are the periodic side (framework §116, `[P]`) and the toy `(16, 8, 4)` over `F_{17}` `[T]`.

**74.4 What this buys, parametrically `[D]`.** The three open pieces now sit in two classical frames. The pair statement is generic coprimality of
two explicit algebraic integers over the configurations (74.2), with `≈ 100` bits of room and no formal route. (L1)₀ is sparse recovery of
`ρ = n/2 − a` atoms from `n/2` spectral samples constrained to a line, with the uncertainty principle's extremals as the only structured solutions
(74.3) — the statement "`t > n/a` solutions on a line force periodicity" is the one to prove, and the tools are Kneser's theorem on `Z/2^k` and
the structure of low-weight codewords of `RS[μ_n, n/2]` supported on unions of hole sets. (H) is untouched by either frame: it is the one place
where the prime enters alone. The prize is not proved.

## 75. Two small theorems on lines from the sparse-recovery frame `[P]`, 2026-10-19 (on "continue")

**75.1 The divided-difference form of a bad parameter `[P]`.** For `Q ⊂ μ_n` with `|Q| = n/2 + 1` let `u[Q] = Σ_{y ∈ Q} u(y)/Z_Q′(y)` be the `(n/2)`-th
divided difference (a linear functional of `u`; it vanishes iff `u` agrees on `Q` with a polynomial of degree `< n/2`, i.e. with a codeword).
Then `u + γv` agrees with a codeword on a set `S` iff `(u − γ v)[Q] = 0` for every `Q ⊂ S`, i.e.
> **`γ` is bad at rung `a` iff some `(n/2 + a)`-set `S` has `u[Q] = γ·v[Q]` for all `(n/2+1)`-subsets `Q ⊂ S`.**
Fixing a reference set `P ⊂ S` of size `n/2`, the interpolation error is `(u − I_Pu)(x) = Z_P(x)·u[P ∪ x]`, so the condition is that the *ratio
function* `R_P(x) = u[P ∪ x]/v[P ∪ x]` on the `n/2` points `x ∉ P` has a level set of size `≥ a` at the value `γ`. Consequences: **(i) one reference
set yields at most `n/(2a)` bad parameters** (its level sets partition `n/2` points; `64` at the answer point), so a rich line draws its `2^{127}`
parameters from `2^{121}` or more distinct reference sets; **(ii)** the bad set of the line is the set of values of the ratio map `Q ↦ u[Q]/v[Q]` on
`(n/2+1)`-sets whose level sets contain all subsets of some `(n/2 + a)`-set. This is the framework's ratio `λ` and its "distinct ratios" census
(§351) written for a general line: the carrier census is the number of distinct values of `u[Q]/v[Q]` over the structured `Q`, and (L1)₀ is the
statement that a ratio map of this form has more than budget-many "full" level sets only when `u, v` are coset-structured.

**75.2 The affine-line lemma, and where it stops `[P]`.** Witnesses `u + γ_iv = c_i + w_i` (`c_i ∈ C`, `w_i` supported on `T_i`, `|T_i| = ρ = n/2 − a`)
give `s_{ij} := (w_i − w_j)/(γ_i − γ_j) ≡ v \pmod C`, and `s_{ij} − s_{ik} ∈ C` with support in `T_i ∪ T_j ∪ T_k`. *If `3ρ ≤ n/2`, i.e. `a ≥ n/3`, then all
`s_{ij}` equal one word `s`, the witnesses form the affine line `w_i = w_1 + (γ_i − γ_1)s`, and a non-degenerate line has at most `ρ + 1` bad
parameters:* writing `U = \mathrm{supp}\,w_1`, `S = \mathrm{supp}\,s`, `m = |U ∪ S| − ρ ≥ 1`, the word `w_1 + (γ − γ_1)s` is `ρ`-sparse iff the level set
`\{x ∈ S : w_1(x)/s(x) = γ_1 − γ\}` has size `≥ m`, and these level sets partition `S`, so `#\text{bad} ≤ |S|/m ≤ (ρ + m)/m ≤ ρ + 1`. (This regime, `δ ≤ 1/6`,
is inside unique decoding, where the sharp gap is classical; the lemma is the mechanism, not the bound.) For `a < n/3` the cyclic codeword can
be nonzero and the witnesses form an affine line only *modulo `C`*: `w_i = w_1 + (γ_i − γ_1)s + κ_i`, `κ_i ∈ C`, with each `w_i` `ρ`-sparse; by 75.1 the
`κ_i` are the interpolants, affine in `γ` on each reference set, and the structure theorem is about which families of codewords `κ_i` make a
one-parameter family of words sparse. At the answer point `ρ = n/2 − a` is nearly `n/2`: the sparsity constraint is `a` equations per witness,
the ratio level sets of 75.1, and the periodicity of the carriers is what makes `2^{127}` of them coincide. The prize is not proved.

## 76. Directly on the core problem: the one-point extension quadratic `[P]`/`[T]`/`[D]`, 2026-10-19 (on "continue parametrically, work directly on the core problem")

**76.1 The extension quadratic `[P]`** (`extension/extension_quadratic.py`, identity verified on `38 000` (core, point) pairs at the model). For a
core `T_0` with `|T_0| = h − 1` and a point `x ∉ T_0`, `e_k(T_0 ∪ x) = e_k + x e_{k−1}` gives
> **`D(T_0 ∪ x) = D(T_0) + x·A(T_0) + x^2·B(T_0)`**, `A = e_2^2 − e_4`, `B = e_1e_2 − e_3` (elementary functions of `T_0`).
So the `N − h + 1` extensions of a core are accidental exactly at the roots of one quadratic over `F_p` that happen to lie in the polygon: **at most
two per core**, unless the core is *degenerate* (`D(T_0) ≡ A ≡ B ≡ 0 \pmod 𝔭`, three conditions), in which case every extension is accidental.
Exactly (characteristic zero), `B = 0` and `D = 0` hold on antipodal cores, and `A = e_2^2 − e_4 = h_2(T_0^2)`: degenerate cores are antipodal cores
whose squared core has `h_2 = 0` — the clump condition of 66.3, with no solutions at the model. Consequences: (i) the *accident graph* (two
accidents adjacent when they differ by one point) has at most one partner per core, hence degree `≤ h`, and partners `x_1, x_2` of a core satisfy
`x_1 + x_2 ≡ −A/B`, `x_1x_2 ≡ D(T_0)/B`; at `r` the sums of two polygon points are distinct residues (a support-4 vector of `𝔭_r` is excluded by
`4^{64} < r`, 48.3), so a core's partner pair is unique if it exists; (ii) at the model (`2·10^6` random cores, `19` extensions each): `1 267`
accidental extensions against `380` random plus `≈ 920` exact (antipodal cores), **no core with two accidental extensions** (random `0.03`), no
degenerate core.

**76.2 The unconditional field-free bound, and what it is `[P]`.** Counting (core, accidental extension) incidences, each zero `h` times:
> `Z(𝔭) ≤ \dfrac{2}{N − h + 1}\,|X| + \dfrac{N − h − 1}{h}\,\#\{\text{degenerate cores}\}`, every field, every prime;
at the prize `2|X|/131 = 2^{245.6}` plus the degenerate term — the one-variable Schwartz–Zippel bound (degree `2` over `131` points), `6` bits below
the trivial `|X|`, and the best unconditional bound on the configuration count at `r` that I can prove (the energy bound needs the collision
count at `r`, the norm wall excludes a negligible family, two-variable Schwartz–Zippel is worse, `2/132 + 2/131`). The campaign's polynomial
method on the *line* count (peel §12.3) does better, `2^{131.2}` against `2^{126.857}` at the horizon, `4.3` bits short, modulo the base-locus statement
— the strongest near-unconditional number in the chain. The gap between `2/131` and `2^{−125.6}` is exactly the content of (H) in its most
direct form:
> **(H) ⟺ the roots `x = (−A ± \sqrt{A^2 − 4BD})/2B` of the `C(N, h−1)` extension quadratics lie in the polygon (off the core) at the random
> rate `2(N − h + 1)/p` and not more** — the quadratic formula, applied to the moments of a core, lands in `μ_N` only by chance.
Every root is a specific algebraic expression in the first four moments of the core; the polynomial method counts it as a root in `F_p`,
the prize needs it counted as a root in `μ_N`, and the ratio of the two is `p/N = 2^{247}`, the polygon index: the same `2^{247}` as the number
of independent Weyl sums (30.2) and of cosets (61.1). **The field half is the statement that an algebraic function of the moments is
equidistributed in `F_p^×/μ_N`.** The prize is not proved.

## 77. Directly on the core problem, continued: the polygon condition on a root as a Lucas doubling, and the clock–odd split `[P]`/`[T]`/`[D]`, 2026-10-19

**77.1 The Lucas form `[P]`+`[T]`** (`extension/lucas_form.py`, `2·10^5` cores at the model, exact agreement). A core has an extension in the polygon iff
the quadratic `Bx^2 + Ax + D` of 76.1 has a root with `x^N = 1`, i.e. iff `\mathrm{Res}_x(x^N − 1, Bx^2 + Ax + D) = B^N(x_+^N − 1)(x_−^N − 1) = 0`. With the Lucas
value `W_k := B^k(x_+^k + x_−^k)` (so `W_1 = −A`) and the doubling `W_{2k} = W_k^2 − 2(BD)^k`,
> **`Φ(T_0) := D^N + B^N − W_N ∈ Z[ζ_N]`, `W_N` obtained from `−A` by `n = \log_2 N` doublings, and `T_0` has a polygon extension iff `Φ(T_0) ∈ 𝔭`.**
So `(H)` ⟺ `#\{T_0 : Φ(T_0) ∈ 𝔭\} ≲ h·2^{w}` (each zero counted through its `h` cores, two extensions per core at most): one condition on one explicit
element per core, obtained from the core's four moments by the Lucas–Lehmer-type iteration `s ↦ s^2 − 2q`, `q ↦ q^2`, run `n` times — **the fold
clock acting on the root instead of on the configuration**: membership in the 2-power polygon is `n` squarings. In Dickson/Chebyshev language
`W_N = B^N D_N(−A/B, D/B)` with `D_N` the Dickson polynomial, `D_N(P, Q) = 2Q^{N/2}T_N(P/2\sqrt Q)`, and the condition is `T_N(\cosh θ) = \cosh(Nφ)` for
the core's "angle" `\cosh θ = −A/2\sqrt{BD}` and `e^{φ} = \sqrt{D/B}`: the root lies on the polygon iff the angle of the core is a multiple of `2πi/N`
up to the log of `Q` — the trigonometric reading of §63 made exact, over `F_p` where it has no analytic content.

**77.2 The clock–odd split `[P]`/`[D]`.** `F_p^× ≅ μ_{2^v} × μ_m` (`2^v ∥ p − 1`, `m` odd; at `r`: `v = 32`, `m ≈ 2^{223}`), and `x ∈ μ_N` iff `x ∈ μ_{2^v}` (odd part
trivial, density `2^{−223}`) and then `x^N = 1` inside the clock (density `N/2^v = 2^{−24}`). Let `R = 2C(N, h−1) ≈ 2^{252.6}` be the number of roots and
`K = #\{\text{roots in } μ_{2^v}\}`: `(H) ⟸ K ≤ h·2^{w} = 2^{133}`, whose random value is `R·2^{v}/p = 2^{29.7}` — **103 bits of room**, but in the *dense*
regime: the roots' odd parts fall into `m = 2^{223}` classes with `2^{29.7}` per class on average, and the energy bound gives only
`K ≤ \sqrt{\text{Coll}_{\text{odd}}} ≈ R/\sqrt m = 2^{141.2}`, **8 bits short** (parametrically `R·2^{v/2}/\sqrt p` against `h\sqrt{|X|}`: the split loses `2^{v/2}`
and gains `h`, net worse than §67 for `v > 2\log_2 h + 1`). A third-moment statement would close with `29` bits of room (`\max_y n(y) ≤ (Σ n^3)^{1/3}`,
random `2^{104}`), and the third moment is the triple-collision count of the odd parts of the roots: the same wall, one moment higher. What
the split shows: the `2^{247}` of the polygon index is `2^{223}` (odd part: a concentration statement in a dense distribution, provable from a
third moment) times `2^{24}` (the clock: a statement inside the 2-Sylow subgroup, where the fold acts), and neither factor is reachable alone.

**77.3 Where the direct work stands `[D]`.** Three exact faces of (H) are now in hand at the level of one core: the quadratic (76.1), the Lucas
doubling (77.1), the clock–odd factorisation (77.2). Each turns "the minor vanishes" into "an explicit algebraic function of four moments takes
a value in a subgroup of index `2^{247}`", and each measures the same gap: the polynomial method sees roots in `F_p`, the prize needs roots in
`μ_N`, the ratio is the index. The one new handle is the dynamical one: `Φ(T_0) ∈ 𝔭` is an orbit statement for the squaring map on `F_p`, and
orbits of squaring modulo `p` are where the clock lives; what would be needed is the equidistribution of the `n`-th iterate of `s ↦ s^2 − 2q`
over the explicit family of starting points `(−A(T_0), B(T_0)D(T_0))`, a problem of the Bourgain–Gamburd type (iterates of polynomial maps over
`F_p` from a thin set of initial conditions), where again only `p^{−γ}` savings are known. The prize is not proved.

## 78. Intuition first: what (H) is, and the descent to cores `[D]`/`[P]`, 2026-10-19 (on "continue parametrically, work directly on the core problem, lead with intuition")

**78.1 The intuition.** Everything in the field half is one phenomenon: *sums of elements of a small multiplicative subgroup, pushed through an
algebraic map, do not return to the subgroup more often than chance.* The moments `e_k(T)` are sums of products of polygon points — additive
combinations of a multiplicative object; the window minor is a quadratic in them; by 76.1 its vanishing on an extension is "the quadratic-formula
root of the core's moments lies in the polygon", by 77.1 "the `n`-th squaring of a Lucas value returns to a prescribed element", and in the
language of discrete logarithms, with `x = g^t`, "the logarithm `t` of the root is divisible by `(p−1)/N`". The discrete logarithm is the one function
of `F_p^×` with no algebraic description, and the polygon is a condition on it: that is the sum–product heart, and it is why every algebraic tool
(polynomial method, resultants, Weil over the field) sees `F_p` and not `μ_N`, losing exactly the index `2^{247}`. At `r` the polygon is *exactly
characteristic-zero-like for every additive relation of length below `16`* (a vanishing signed sum of `L` distinct polygon points has norm
`≤ L^{64} < r` for `L ≤ 15`; parametrically `L < p^{2/N}`): all additive energies of `μ_N` of order `≤ 7` are their exact values, and no sum–product theorem
is needed or helps there. The minor is a relation of length about `2^{30}` with coefficients of height `2^{15}`; between length `15` and `2^{30}` there
is no theorem, only the random model, and (H) lives at length `2^{30}`. So the intuition for the proof is also the intuition for its absence: the
polygon's additive relations are rigid up to the norm wall and generic beyond it, and the prize sits far beyond.

**78.2 The descent lemma `[P]`.** Each zero `T` has `h` cores and each non-degenerate core carries at most two zeros (76.1), so with `Φ` the Lucas element
of 77.1 (rotation-invariant: `A, B, D` scale by `ω^4, ω^3, ω^5` and `Φ = D^N + B^N − W_N` is fixed),
> `Z(𝔭) ≤ \dfrac{2}{h}\,\#\{T_0 : Φ(T_0) ∈ 𝔭\} + \dfrac{N − h + 1}{h}\,\#\{\text{degenerate cores}\}`.
Hence **(H) follows from the square-root discrepancy for `Φ` over cores with constant `2^{6.2}`** (`#\{T_0 : Φ ∈ 𝔭\} ≤ (h/2)2^{w} = 2^{132}` against
`\sqrt{\#\text{cores}} = 2^{125.8}`), and, through the off-diagonal inequality of §67 on rotation orbits of cores, **from the collision count of `Φ` being
within `2^{15.7}` of random** (needed `2^{248.0}`, random `2^{232.3}`), against `2^{0.2}` and `2^{3.6}` for the minor itself. The descent buys `\log_2(h/2)` bits in
the count and twice that in the energy; descending two points (an elliptic curve `P_{T_1}(x, y) = 0` of bidegree `(2,2)` per sub-core, at most
`2(N − h + 2)` polygon points) buys less (`5.1` bits), because Schwartz–Zippel worsens with the number of variables: one point is optimal. In the
Johnson graph the accident set is a family of `h`-sets with every `(h−1)`-set below at most two members, the Kruskal–Katona-type bound
`Z ≤ (2/h)C(N, h−1)` of 76.2, and nothing in the symmetry (rotation only) sharpens it.

**78.3 What the intuition says to try, and why it stops `[D]`.** The one classical place where the discrete logarithm of an algebraic family *is*
controlled is a complete interval: `Σ_{n ≤ H} χ(f(n)) ≪ \sqrt p \log p` by Weil, because an interval is additively complete. The family of cores is a
Boolean slice of a multiplicative subgroup — additively thin, multiplicatively rigid — and its character sums have no completion; the dynamical
form (`n` squarings from a thin set of initial conditions, 77.3) is Bourgain–Gamburd's setting with `p^{−γ}` savings. The descent lemma is the last
exact move: it converts (H) into a statement with `6` bits (count) or `16` bits (energy) of room about a rotation-invariant element of weight
`4N` in the moments, and that element is as generic as the minor. The prize is not proved.

## 79. The levels above the horizon reduce to the same statement: the common root `[P]`/`[T]`/`[D]`, 2026-10-19 (on "continue parametrically")

**79.1 Two windows at once `[P]`+`[T]`** (`extension/common_root.py`, `4·10^5` cores at the model). The rung-3 accident of §54 is `𝔭 ⊇ (D_1, D_2)` for the
two consecutive windows `D_1 = e_2e_3 − e_1e_4`, `D_2 = e_3e_4 − e_2e_5` (the third minor follows by the syzygy off `e_1 ≡ e_3 ≡ 0`). Both are quadratic
in an added point, `D_i(T_0 ∪ x) = D_i + xA_i + x^2B_i`, so `T_0 ∪ x` is a rung-3 accident iff `x` is a *common root* of the two quadratics modulo `𝔭`,
which exists iff `𝔭 | R(T_0) := \mathrm{Res}_x(Q_1, Q_2)` and then equals
> **`x_c(T_0) = (D_1B_2 − D_2B_1)/(B_1A_2 − B_2A_1)`**, a rational function of the core's five moments (verified on all `173` hits).
At the model the cores with `R ≡ 0` are `177`: `173` antipodal-union-minus-one cores (exact: `R` vanishes identically on them, the common root
is the missing antipode) and `4` generic ones (random `4.0`), none of which has its common root in the polygon. So, exactly as at the horizon,
the rung-3 event splits into an exact part (the antipodal locus, 74.1) and a generic part at the random rate.

**79.2 What the mass method can and cannot do with it `[P]`.** For the *same* hole sets, `#\{T : 𝔭 ⊇ (D_1, D_2)\} ≤ #\{T : D_1 ∈ 𝔭\}`, so the averaged
theorem of §12 already covers rung 3 on the horizon slice with the same `2^{−103.8}`; what the levels `≥ 512` need is the rate `1/p^2` on a family of
size about `2^{2L}` (the hole sets of the next conductor), and the mass method counts prime factors of *one* element, hence gives `1/p` on any
family. The common root is exactly where the second condition sits: the two-condition event at `T = T_0 ∪ x` is `𝔭 | R(T_0)` *and* `x_c(T_0) ≡ x ∈ μ_N`;
the first is a one-condition count on `R` over cores (the mass method handles it, `H_R/\log_2 P_0 ≈ 60` large primes per core), the second is
> **the algebraic function `x_c(T_0)` of the core's moments lands in the polygon modulo `𝔭` only by chance** —
the statement of 76.2 for a different algebraic function. Eliminating further (the pair `(R, Ψ)` with `Ψ = \text{num}^N − \text{den}^N` over the next
core, and so on down to the empty core) only moves the two conditions to the level's *resonance spectrum*, the fixed set of primes at which the
system `\{x_i^N = 1, D_1 = D_2 = 0\}` has a non-exact solution, whose logarithmic size is the sum over configurations: no gain. The same holds at
rung `k`: `k − 1` conditions, a common root of `k − 1` quadratics, one resultant-type condition on the core per extra window and the polygon
condition on the common root.

**79.3 Parametric verdict `[D]`.** Every level of the census has the same field half: *an explicit algebraic function of the moments of a core takes a
value in `μ_N` modulo `𝔭` at the random rate `N/p` and not more* — the quadratic-formula root at the horizon (76.2), the common root `x_c` one rung
up, a common root of more quadratics at higher rungs. The random-prime protocol theorem is proved where this is implied by one-condition
counting (the horizon, `2^{−(b/2 − d − O(\log b))}` exceptional primes) and conjectural above it, with the same conjecture as at a single prime
but under the averaged quantifier: the common roots of the explicit family land in the polygon no more than `2^{ρ}` times their random rate,
averaged over primes. That averaged statement has a hundred bits of room (§73) and is the most provable arithmetic piece left; its mechanism is
the one of 78.1, sums of a multiplicative subgroup returning to it only by chance, now for the rational function `x_c`. The prize is not proved.

## 80. The extended Pascal triangle and the fold calculus on the minor `[P]`/`[T]`/`[D]`, 2026-10-19 (on "use the extended Pascal triangle and the fold calculus")

**80.1 The weighted Pascal triangle `[P]`.** The elementary functions of a configuration are the entries of a Pascal triangle with weights: adding
a point `x` is the rule `e_k ↦ e_k + x·e_{k−1}` (row `h`, column `k`), the window minor is the `2 × 2` determinant `e_2e_3 − e_1e_4` read in one row, and
76.1 is the one-row Pascal step on that determinant. The fold calculus is the *pair* step: adding an antipodal pair `\{x, −x\}` multiplies the
generating function by `1 − x^2z^2`, i.e. `e_k ↦ e_k − y·e_{k−2}` with `y = x^2 ∈ μ_{N/2}`, and on the minor (`extension/pascal_fold.py`, verified at
conductors 32 and 256):
> **`D(T ∪ \{x, −x\}) = D(T) − y·e_3(T) + y^2·e_1(T)`, `y = x^2`.**
A pair-core (`h − 2` points) has at most two accidental pair-extensions, at the roots `y_± = (e_3 ± \sqrt{e_3^2 − 4e_1D})/2e_1` when they lie in the
*folded* polygon `μ_{N/2}`, unless it is degenerate, `e_1 = e_3 = D = 0`, which is exactly "`T` is an antipodal union" (odd `e`'s vanish, and then
`D = 0`). **So the exact half is precisely the degenerate locus of the pair descent:** the fold calculus sees the exact zeros as the configurations
whose pair-extension quadratic vanishes identically, and every other pair-core contributes at most two zeros, at points of the half polygon
determined by its odd data `(e_1, e_3, D)`. One fold down, the same statement: the quadratic-formula expression in the odd moments of a pair-core
lands in `μ_{N/2}` only by chance; the room of this descent is `\log_2(a/2) ≈ 4` bits at the bulk (`a ≈ 31` pairs), less than the point descent's `6`.
The Lucas form 77.1 is Graeffe applied to the extension quadratic (the fold of the *root*), and the pair step is Graeffe applied to the
configuration (the fold of the *points*); the two commute, and the `n` doublings of 77.1 are the `n` folds from conductor `N` down to `1`.

**80.2 The q-Pascal triangle: arcs `[P]`+`[T]`.** For an arc `T = \{ω^a, …, ω^{a+h−1}\}` the weights form a geometric progression and the Pascal entries
are Gaussian binomials, `e_k = ω^{ka + k(k−1)/2}[h \atop k]_ω`. The minor collapses to a product of q-integers `[n] = (1 − ω^n)/(1 − ω)`:
> **`D(\text{arc}) = ω^{5a+4}\,[h]^2[h−1][h−2][h+1]\,/\,([2][3][4])`**, the q-analogue of `h^2(h−1)(h−2)(h+1)/24` (verified on 400 arcs at two conductors).
Over `Z[ζ_N]` each `[n]` has norm a power of `2` (a unit for odd `n`), so the minor of an arc has norm a power of `2` — exactly `2` for the 126-arc
at conductor 256, the "minors of norm 2" of §34's archimedean run — and **an arc is never accidental at any odd prime** `[P]`: the arc is the
crystal inside the gas, its minor a 2-adic object. A configuration is a union of arcs separated by gaps, and its minor is a polynomial in the
Gaussian binomials of the arc lengths with monomials `ω^{(\text{gap data})}`: the field half, in this parametrisation, is that *polynomial identities
among the chord lengths `1 − ω^n` of the polygon hold modulo `𝔭` only at the random rate* — single arcs never (a product), two or more arcs by chance
(a sum). The q-Lucas theorem adds nothing below conductor `N` (`[h \atop k]_ω ≠ 0` for `h < N`), which is the statement that the Pascal triangle of
the polygon has no carries until the row equals the conductor — the horizon again.

**80.3 The fold of the triangle `[P]`.** Graeffe on the generating function, `E_T(z)E_T(−z) = E_{T^2}(z^2)`, folds the weighted Pascal triangle of `T`
to that of the squared multiset: `e_k(T^2) = (−1)^k Σ_i (−1)^i e_ie_{2k−i}`, so `e_1(T^2) = p_2`, `e_2(T^2) = e_2^2 − 2e_1e_3 + 2e_4`, and the folded
minor `D(T^2)` is a weight-10 form in the `e`'s of `T`, *not* a multiple of `D(T)`: accidents do not fold to accidents (the independence (G2) of
§12, now as an identity), while antipodal unions fold to doubled sets, `E_{T^2} = E_B^2`, with `D(2B) = 4D(B) + 2e_1(B)(e_2^2 − e_1e_3 + e_1^2e_2)`: the
exact zeros fold to a structured, generally nonzero, configuration one level down — the exact half lifts through the tower as *structure*, not as
zeros, which is what the adiabatic reading of 28.3 means.

**80.4 What the two calculi give `[D]`.** Three exact facts (the pair-extension quadratic with the exact half as its degenerate locus; the arc closed
form and its 2-adic norm; the fold identity for the minor) and one more descent (pairs, `4` bits). The parametrisation by arcs puts the
accident as a polynomial identity among chord lengths, where products never vanish and sums vanish by chance; the fold puts every accident at
conductor `N` beside a fresh, independent condition at `N/2`. Neither yields a bound beyond 78.2; both say, in the exact half's own language, what
the gas is: everything that is a product of Pascal entries is rigid, everything that is a sum of them is random. The prize is not proved.

## 81. The exact half as a theorem about subtori: a general proof shape with its key lemma `[P]`/`[D]`, 2026-10-19 (on "work on the pairing lemma or an equivalent that closes the exact half"; "an elegant general proof, not censuses and families")

**81.1 What is actually open, stated once.** The pairing lemma (framework §§381–383) is a theorem for the *model* minor `e_ne_{n−3} − e_{n−2}e_{n−1}`
at every position where its first-turn binomial is odd — in particular at every position when `t/2 = 2^k − 1`, which covers the window
`e_2e_3 − e_1e_4` of this note. The prize's *true* horizon minor (framework §389) is `D_n(E) = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}` on `126`-subsets of
`μ_{256}`, the `(n, n−2)` minor of the even and odd parts `(F, G)` of the locator (`L_E(X) = F(X^2) + XG(X^2)`, a Pell pair: `F^2 − YG^2 = L_{E^2}(Y)`);
its first-turn unit vanishes at `t/2 = 2^k − 1`, and its exact zeros contain, beyond the antipodal unions, the `μ_4`-coset-plus-two-singles
family and the reflection quadruples. **The open exact half is the classification of the exact zeros of `D_n` over `Q(ζ)`, with the count of
distinct ratios below the budget.** Everything below is about that.

**81.2 The right general frame `[P]` (Laurent).** `D_n` is a polynomial in the `t` coordinates of a configuration, and a polygon configuration is
a torsion point of the torus `G_m^t`. By Laurent's theorem (Lang's conjecture for tori), the torsion points of the hypersurface `\{D_n = 0\}`
lie on finitely many torsion cosets of subtori contained in it. So **the exact zeros are exactly the polygon configurations on the special
subtori of the hypersurface**, and the exact half is: *list the maximal subtori of `\{D_n = 0\}` and count their polygon points.* The pairing
subtorus `\{x_{i′} = −x_i\}` is one of them (dimension `t/2`); the two families of §389 are two more (dimension about `t/4 + 2`). A general proof
is a proof that every subtorus of the hypersurface is built from patterns with exact vanishing sums, which the next lemma gives.

**81.3 The leading-term lemma `[P]`.** Let a torsion coset `\{x_i = u_i z^{m_i}\}` (`z` free in `G_m^d`, `u_i` roots of unity, `m_i ∈ Z^d`) lie in `\{D_n = 0\}`,
and take a generic weight `w ∈ R^d`. Order the coordinates by `⟨w, m_i⟩`; the coordinates with equal character `m_i` form *tied groups*
`G_1, G_2, …` with patterns `\{u_i : i ∈ G_j\} ⊂ μ_N` (up to a common scalar). The `w`-leading part of `e_k` is `(Π_{\text{full groups}} e_{|G|}(G))·e_r(G_j)`
with `G_j` the group holding the `k`-th position and `r` the offset into it. Write `S(k)` for the sum of the `k` largest weights; `S` is concave
and the two products of `D_n` have leading weights `S(2n) + S(2n−3)` and `S(2n−4) + S(2n+1)`, whose difference is `w_{(2n−3)} − w_{(2n+1)} ≥ 0`, with
equality iff the five positions `2n−3, …, 2n+1` lie in one tied group `G`. Hence, since `D_n` vanishes identically on the coset:
> **either** the five window positions lie in one group `G` with offset `r`, and the pattern satisfies the *same minor identity* at the induced
> position, `e_r(G)e_{r−3}(G) − e_{r−4}(G)e_{r+1}(G) = 0`;
> **or** the positive product is strictly heavier, and its leading coefficient must vanish: some pattern `G` adjacent to the window has
> **`e_a(G) = 0` with `0 < a < |G|`**, an exact vanishing sum of `N`-th roots of unity.
(The leading coefficient of the heavier product is a product of `e_{|G|}(G)`'s, which are nonzero, and of two partial `e_a(G)`'s.) Both
alternatives are statements about torsion *patterns*, smaller than the configuration, and the weight is free, so the alternative holds for
every ordering of the groups: the recursion on patterns terminates in a finite base case.

**81.4 The base case is the vanishing-sum principle, and it explains every known family `[P]`/`[D]`.** `e_a(G) = 0` for `G ⊂ μ_N` means that the
`a`-fold products of `G` are antipodally balanced (Lam–Leung for 2-power roots of unity, the group-ring form of framework §374.1). The solutions
found so far: *antipodal* `G` (`e_{odd} = 0`: the pairing subtorus), *coset* patterns (`G` a union of `μ_{2^j}`-cosets: `e_a = 0` for `2^j ∤ a`, the
`μ_4`-coset family), and *reflection* patterns (`G = \{1, −1, y, 1/y\}` has `e_2 = −1 + y·y^{−1} = 0`; scaled by `e` this is `\{±e, x, e^2/x\}`, the reflection
quadruples of §389.3 with `κ = e^2`). So the two "special subtori" of §389 are not sporadic: they are the first two non-antipodal solutions of
`e_a(G) = 0` on small patterns, exactly as the lemma predicts. **The exact half closes with one lemma:** *classify the pairs `(G, a)`, `G ⊂ μ_N`,
`0 < a < |G|`, with `e_a(G) = 0`* — a finite, structural statement about vanishing sums (antipodal, coset and reflection symmetries, and whatever
else the principle allows), not a census of configurations — together with the count: a subtorus assembled from such patterns has at most
`t/2` free parameters, with equality only for the all-antipodal assembly, so the pairing subtorus is the maximum and the budget
`C(N/2, t/2) < 2^{w}` of §351 is the bound for every pencil at once.

**81.5 What this is and is not `[D]`.** It is a general proof shape — Laurent's theorem for the frame, a tropical leading-term dichotomy for the
reduction, the vanishing-sum principle for the base — that reproves the pairing lemma for the model minor (the first alternative gives the
model identity on a pattern, the second gives antipodal patterns, and no other base solution reaches the window) and extends it to the true
minor and to any Hurwitz-type minor of any pencil, replacing the 2-adic turn calculus by the geometry of the torus. It is not finished: the
base lemma (which patterns have a vanishing elementary function) is stated, not proved in general, and the counting step is sketched. The
exhaustive check of the true minor at conductor 32 (`exact/true_minor_census.py`, running) is a test of the base lemma, not part of the proof.
The prize is not proved.

## 82. The base lemma: vanishing elementary functions of a set of 2-power roots of unity `[P]`/`[T]`/`[D]`, 2026-10-20 (on "continue")

**82.1 Complement duality `[P]`.** `Π_{x∈μ_N}(1 + xz) = 1 − z^N`, so for `G ⊂ μ_N` with complement `H`: `E_G(z)E_H(z) = 1 − z^N`, hence
> **`e_a(G) = (−1)^a h_a(H)`** for `a < N`, `h_a` the complete homogeneous function.
The base equation `e_a(G) = 0` is the same as `h_a(H) = 0` on the complement; in particular `h_2(H) = e_1(H)^2 − e_2(H) = 0` — the clump condition of
66.3 and the degenerate-core condition of 76.1 — is the base equation `e_2(G) = 0` for `G = μ_N ∖ H`. The exact half and the clump stratum are
the same lemma seen from the two sides of the polygon.

**82.2 Three mechanisms, by sign-reversing involutions `[P]`.** (A) *Antipodal:* `G = −G` and `a` odd: on `a`-subsets, replace the first `x ∈ S` with
`−x ∉ S` by `−x` (some such `x` exists since `a` is odd); the product changes sign; `e_a(G) = 0`. (B) *Coset:* `G` a union of cosets of `μ_{2^j}`: `E_G(z)`
is a polynomial in `z^{2^j}`, so `e_a = 0` for `2^j ∤ a`. (C) *Reflection:* `G = κ/G` with both square roots of `κ` in `G`: reindexing by `x ↦ κ/x` gives
`e_a = (Π_G x)^{−1}κ^a e_{g−a}`, and `Π_G x = −κ^{g/2}` (the pairs `\{x, κ/x\}` give `κ` each, the two fixed points give `−κ`), so `e_{g/2} = −e_{g/2} = 0`;
the involution is `S ↦ G ∖ (κ/S)` on `g/2`-subsets, fixed-point free, product `↦ −`product. (C) with `κ = e^2` is exactly the reflection-quadruple
pattern `\{±e, x, e^2/x, x′, e^2/x′\}` of framework §389.3 (`e_3 = 0`); (B) with `j = 2` is its `μ_4`-coset family; (A) is the pairing lemma's pattern.

**82.3 The zoo `[T]`** (`exact/base_lemma.py`, every subset of `μ_{16}`, exact arithmetic in `Z[ζ_{16}]`). Of the `2 841` vanishing pairs `(G, a)` with
`0 ∈ G`, all but `72` are explained by (A), (B), (C) and their product closure (`E_{G_1 ⊔ G_2} = E_{G_1}E_{G_2}` with each term of the convolution
killed on a factor). The `72` are **6 patterns up to rotation and inversion**, all of the same kind: `|G| = 9`, `a ∈ \{2, 7\}` (the two related by
inversion), i.e. by 82.1 **seven-point sets `H ⊂ Z/16` whose pairwise-sum histogram (with repetition) is `8`-periodic** — `h_2(H) = 0`,
`p_1(H)^2 = −p_2(H)` — for instance `H = \{1, 2, 4, 7, 8, 9, 15\}`; none has an antipodal, coset or reflection symmetry, and none becomes symmetric
by deleting a point. So the base equation has solutions beyond the involutions: **the vanishing-sum principle classifies vanishing sums of
roots of unity, not vanishing elementary functions of sets**, whose `a`-fold product histograms can balance without a symmetry of the set.
For `a = 1` there is nothing exotic (`e_1 = 0` iff antipodal, a basis statement); the first exotic level is `a = 2`, the clump equation.

**82.4 What this does to the proof shape of §81 `[D]`.** The leading-term lemma reduces a subtorus of `\{D_n = 0\}` to patterns satisfying the base
equation at *one* offset. But the weight is free: reordering the other groups moves the window's offset into a pattern through every value
`2n − (\text{sum of sizes of a subset of the other groups})`, and the pattern must satisfy the base equation (or the minor identity) at **every
reachable offset**. Symmetric patterns do: (A) at all odd `a`, (B) at all `a ∉ 2^jZ`. An exotic pattern vanishes at one `a` (and its inversion
partner), so it can sit in a subtorus only if the other groups' sizes pin the offset — a rigid assembly, as in the reflection family, where the
other groups are `μ_4`-cosets and one pair and the offsets reachable are constrained modulo `4`. So the closing lemma is the **assembly lemma**:
*a pattern with a single vanishing coefficient enters a subtorus of the hypersurface only through an assembly whose other groups are cosets,
and such assemblies have at most `t/4 + O(1)` free parameters.* With it, every subtorus is either all-antipodal (dimension `t/2`, the pairing
family) or has dimension at most `t/4 + O(1)`, and the count `C(N/2, t/2) + N^{t/4 + O(1)} < 2^{w}` closes the exact half for the true minor and for
every pencil whose minor is Hurwitz-type. That lemma is the one thing left on the characteristic-zero side; it is a statement about offsets
and group sizes, not about configurations. The prize is not proved.

## 83. The subtorus criterion: one identity, and it is the extended Pascal triangle `[P]`/`[T]`/`[D]`, 2026-10-20 (on "continue parametrically on the general elegant proof")

**83.1 The criterion `[P]`** (`exact/assembly.py`: checked against direct evaluation on random assemblies, and the three known families verified as
identities in *free, non-torsion* scalars, i.e. as genuine subtori). Let the configuration be assembled from scaled patterns, `E = ⊔_j c_jP_j`
(`P_j ⊂ μ_N` up to scale, `c_j` free), and let the minor be Hurwitz-type, `D = e_ae_b − e_{a−δ}e_{b+δ}` (true minor: `(a, b, δ) = (2n, 2n−3, 4)`; model
minor: `(n−2, n−1, 1)` up to sign). Since `e_k(E) = Σ_{|α| = k} Π_j c_j^{α_j}e_{α_j}(P_j)`, collecting the monomial `c^m` gives
> **`D(E) ≡ 0` on the coset iff for every `m` with `|m| = a + b`:  `[y^a]F_m(y) = [y^{a−δ}]F_m(y)`,  `F_m = Π_j Q_{j,m_j}(y)`,  `Q_{j,μ}(y) = Σ_{α} e_α(P_j)e_{μ−α}(P_j)\,y^α`.**
Each `Q_{j,μ}` is palindromic of degree `μ` (so `F_m` is palindromic of degree `a + b` and the condition also reads `[y^b] = [y^{b+δ}]`), and `Q_{j,μ}`
is the pattern's own data: `Q_{j,a+b}` alone (all weight on one pattern) gives `D(P_j) = 0` as a necessary condition whenever `2|P_j| ≥ a + b`.
This is the leading-term lemma of §81 made exact at every order at once: the subtorus question is a question about products of the
patterns' self-convolution polynomials.

**83.2 Symmetric patterns give binomials: the extended Pascal triangle `[P]`.** A `μ_{2^j}`-coset of size `s = 2^j` has `E_P(z) = 1 − γz^s`, so
`Q_{s} = γ(1 + y^s)`, `Q_{2s} = γ^2y^s`, and nothing else; a pair is the case `s = 2`; a free single has `Q_1 = x(1 + y)`, `Q_2 = x^2y`. For an assembly
of cosets of sizes `s_j` and `u` singles, `F_m = (\text{units})·y^{(\text{shift})}·Π_{j ∈ J}(1 + y^{s_j})·(1 + y)^{i}` with `J` the cosets at weight `s_j` and `i ≤ u`
the singles at weight `1`: **the coefficients of `F_m` are the numbers of ways to write an integer as a sum of distinct coset sizes** — the
Pascal triangle extended to a multiset of 2-powers, Lucas and Kummer territory — and the criterion `[y^a] = [y^{a−δ}]` is a binomial identity.
Examples. *Pairing* (`s_j = 2` for all `j`): `F_m` is even in `y` while `a + b` is odd for the true minor, so `F_m = 0` and the identity is `0 = 0`:
the parity rule of framework §374. *`μ_4`-cosets plus two singles* (`r` cosets at weight `4`, `r′` at weight `8`, one single at weight `1`,
`r + 2r′ = n − 1`): `F_m = x\,γ\,y^{4r′}(1 + y)(1 + y^4)^r`, and for `n` even the condition is `C(r, n/2 − r′) = C(r, n/2 − r′ − 1)` with `r = 2(n/2 − r′) − 1`
— the identity `C(2k − 1, k) = C(2k − 1, k − 1)`, which is exactly the first-turn unit `C(2ν − 1, ν)^2 ≡ 1` of framework §382.3 — and for `n` odd both
coefficients vanish. So the "units" of the 2-adic turn calculus are the binomial identities of the extended Pascal triangle, read without
the prime `2`. *Reflection*: the pattern `\{±e, x, e^2/x, x′, e^2/x′\}` is not a tied group but its `Q_μ` are computable (`e_1, e_3, e_5` related by
`e_3 = κe_1`), and the criterion holds at odd `n` only, as §389.3 found.

**83.3 The assembly lemma, now a statement about polynomials `[D]`.** Free singles act on `F_m` as multiplication by `(1 + y)` and by `y`: an
assembly with `u` singles must satisfy `[y^a](G·(1+y)^iy^k) = [y^{a−δ}](G·(1+y)^iy^k)` for all `i ≤ u`, `k ≤ u − i`, where `G` is the product over the
other patterns. Writing `Δ_δ` for the operator "coefficient at `a` minus coefficient at `a − δ`", the conditions say that `Δ_δ` kills `G` and all its
images under the difference operators `(1 + y)^iy^k`; with `u ≥ δ` singles this forces the coefficient sequence of `G` to be `δ`-periodic on a window
of length `u + δ` around `a`, and a palindromic product of patterns' `Q`'s with `δ`-periodic coefficients over a long window is a product of
`(1 + y^{s})`'s with `s | δ`-compatible sizes — the coset assemblies. An exotic pattern (one vanishing coefficient, 82.3) has a `Q_μ` with no
periodicity, so it survives only when there are fewer than `δ` free singles and the other groups pin the window: the rigid assemblies, of
dimension at most `t/4 + O(1)`. This is the assembly lemma in its final shape: *a difference-operator statement about palindromic polynomials
with coefficients in `Z[ζ_N]`*, parametric in `(a, b, δ)`, with the pairing assembly as the unique maximum (`t/2` free scalars) and everything else
at `≤ t/4 + O(1)`. Proving it is the one remaining characteristic-zero step; it uses no census and no prime. The prize is not proved.

## 84. Consequences of the criterion: the shift lemma, the test vectors, and the coset-assembly table `[P]`/`[T]`, 2026-10-20 (on "continue")

**84.1 Every coset is a window shifter `[P]`.** A `μ_s`-coset pattern (size `s`, a 2-power; `s = 1` is a free single, `s = 2` a free pair) has exactly
two nonzero self-convolution polynomials, `Q_s = (1 + y^s)` and `Q_{2s} = y^s` (units dropped). Taking it at full weight `2s` multiplies `F_m` by `y^s`
and lowers the window by `s`; at half weight it multiplies by `1 + y^s`, whose condition `Δ_a + Δ_{a−s}` acts on products of total degree `a + b − s`, *between* the degrees of the two pure conditions, and is **not** implied by them (`[X]` 2026-10-20, corrected in §85.1: the "iff" below must include the mixed condition; the table of 84.3 enumerated all weights and is unaffected). Hence, with the mixed condition added,
> **Shift lemma.** `A ⊔ (\text{one } μ_s\text{-coset}) ⊂ \{D^{(a,b,δ)} = 0\}` iff `A ⊂ \{D^{(a,b,δ)} = 0\} ∩ \{D^{(a−s, b−s, δ)} = 0\}` (where the weight budget allows).
A single shifts by one, a pair by two, a `μ_4`-coset by four: an assembly with free cosets must sit in the hypersurfaces of all the windows its
cosets can reach. This is why the `μ_4`-coset-plus-two-singles family of framework §389 is a subtorus "for every `n`" and why the exact half
of the true minor is uniform in the window: the structure, not the position, decides.

**84.2 Test vectors `[P]`.** For an assembly of cosets with counts `n_s` (`Σ_s s\,n_s = t`), the criterion is: for every choice of `j_s ≤ n_s` cosets at
half weight and `k_s ≤ n_s − j_s` at full weight with `Σ s j_s + 2Σ s k_s = a + b`,
> `W_j(a − K) = W_j(a − δ − K)`,  `K = Σ_s s\,k_s`,  `W_j(X) = [y^X]Π_s(1 + y^s)^{j_s}` — the number of ways to write `X` as a sum of distinct coset sizes,
the extended Pascal triangle. Single test vectors already decide much, for the true minor `(2n, 2n−3, 4)` whenever the rest can supply the
needed `K` (true in the bulk): *one single at half weight and one pair at half weight* gives `F = y^{2n−3}(1+y)(1+y^2)`, `[y^{2n}] = 1 ≠ 0 = [y^{2n−4}]`,
so **a free single and a free pair never coexist**; *three singles at half weight* gives `y^{2n−3}(1+y)^3`, `1 ≠ 0`, so **at most two free singles**;
*a single and a `μ_4`-coset* gives `y^{2n−4}(1+y)(1+y^4)`, `1 = 1`, allowed; *a single, a `μ_4`- and a `μ_8`-coset* gives `1 = 1`, allowed; *a single and
two `μ_4`-cosets* gives `0 = 0`. The all-pairs assembly passes vacuously (`a + b` odd, every `F_m` even in `y`): the parity rule.

**84.3 The coset-assembly table `[T]`** (`exact/coset_assemblies.py`; all binary partitions of `t` into coset sizes, every `(j, k)`). *Model size
`t = 14` (conductor 32), every window `n = 2, …, 6`:* exactly eight assemblies pass, the same eight at every window: the all-pairs `\{2^7\}` and its
coarsenings into `μ_4`- and `μ_8`-cosets (all of them antipodal unions, no new points), and `\{1^2, 4^3\}`, `\{1^2, 4, 8\}` — two singles with the pairs
forming `μ_4`-cosets. **The coset assemblies of the true minor at the model are exactly the pairing family and the two-singles family of
§389, and nothing else, uniformly in the window** — the two families the exhaustive census found, now derived from the criterion without
enumerating a single configuration. *Prize size `t = 126`* (`25 510` binary partitions, windows `n = 31, 32`): running; its line is appended
here when it ends. The expectation, by the test vectors, is the same list: pairs (dimension `63`, `C(128, 63)` points) and two singles with
`μ_4`-coset companions (dimension `≤ 33`).

**84.4 What remains for the exact half `[D]`.** Non-coset patterns: the reflection pattern (`Q`'s with `e_3 = κe_1`) and the exotic patterns of 82.3.
For these the criterion is not a Pascal identity, and the assembly lemma is the statement that their `Q_μ`, having no periodicity, pass the
test vectors only with coset companions that pin the window (as the reflection family does, with `μ_4`-cosets and one pair, at odd `n` only).
Parametrically: a pattern `P` enters a subtorus only if its polynomials `Q_{P,μ}` satisfy `Δ_{a−K}(Q_{P,μ}·W_j) = 0` for every reachable `(j, K)`, and
with two free singles available (`k ≤ 2`) that is three consecutive windows, which no single-vanishing pattern survives unless `|P| ≤ 6`. So
the exact-zero subtori of the true minor are: the pairing family, the two-singles family, and rigid assemblies of patterns of size at most
six with coset companions — all of dimension at most `t/4 + 3`. The counting that follows is the budget of §351. What is proved: the
criterion, the shift lemma, the test vectors, the coset table at the model. What is stated: the bound `|P| ≤ 6` for non-coset patterns, whose
proof is the three-window argument made exact. The prize is not proved.

**84.5 Provenance, on the question "is this new?" `[D]`, 2026-10-20.** Checked against the repository. *Already there:* the Laurent / torsion-coset /
vanishing-sum frame (`EXACT_SHAPE_20260814`, the AG notes of 2026-08-13, `FOLD_CALCULUS` §XII); the extended Pascal framing with the problem as "a
row with a rank-one window" and the closing proof as a rigidity theorem "rank-one window ⇒ comb up to a smear" (framework §344); the hole
calculus — adding a point erodes a hole, removing one makes a geometric stretch, a window straddling a tooth costs two conditions (§345), which
is the shift lemma of 84.1 in another language; the complement identity `h_j(E) = e_j(E^c)` (§345, so 82.1 is a restatement); the first-turn units
as binomials (§382); the known exact families (§389). *New in form today:* the leading-term lemma (81.3), the subtorus criterion through the
self-convolution polynomials and `[y^a]F_m = [y^{a−δ}]F_m` (83.1), the test vectors (84.2), the classification of coset assemblies *from the criterion*
(84.3), and the exotic zoo of 82.3 (vanishing `e_a` without a symmetry), which the base lemma must now accommodate. *What the user's objection
applies to:* 84.3 and the conductor-32 enumeration are family enumerations and are stopped; they are not the proof. The family-free target is
the repository's own §344.4 rigidity theorem, in characteristic zero: **`D ≡ 0` on a subtorus forces a comb assembly (cosets) with at most two
singles or a reflection smear** — and the criterion of 83.1 is the tool with which to prove it, by the periodicity argument of 83.3, with no
enumeration anywhere. That theorem, not a table, is what closes the exact half.

## 85. Do I see how to prove the rigidity theorem? Partly `[P]`/`[D]`, 2026-10-20 (on "do you see how to prove that theorem?")

**85.1 Correction to the shift lemma `[X]`→`[P]`.** For a pattern `P` with free scalar `s` added to an assembly `R`, expand `D(sP ⊔ R) = Σ_σ s^σ Δ_σ`,
`Δ_σ = Σ_{i+j=σ} e_i(P)e_j(P)·M^R_{ij}`, `M^R_{ij} = e_{a−i}(R)e_{b−j}(R) − e_{a−δ−i}(R)e_{b+δ−j}(R)`. The subtorus condition is `Δ_σ ≡ 0` for every `σ`, as
polynomials in `R`'s scalars. `Δ_0 = D(R)` (the window), `Δ_{2g} = e_g(P)^2·D^{(a−g, b−g)}(R)` (the shifted window), and the intermediate `Δ_σ` are
the *mixed* conditions, which live at other total degrees and are not consequences of the two pure ones; 84.1 said otherwise and is corrected.
For a single, `Δ_1 = e_1(P)(M_{01} + M_{10})(R)`; for a `μ_s`-coset only `Δ_0, Δ_s, Δ_{2s}` are nonzero.

**85.2 The positive-dimensional part: yes, by induction on the number of patterns `[D]`, mechanical.** Induct on `d`. `Δ_0 ≡ 0` says `R` is in
the hypersurface, so by induction `R` is a comb assembly with at most two singles or a reflection smear, and then every `M^R_{ij}` is an explicit
binomial expression (83.2). The conditions `Δ_σ ≡ 0` are then *linear* in the unknowns `q_σ(α) := e_α(P)e_{σ−α}(P)`, i.e. in the coefficients of the
pattern's self-convolution polynomials `Q_{P,σ}`, with coefficient matrix given by `R`'s binomials. Two sub-cases. (i) `R` contains a free single
or a free pair: its `M^R_{ij}` span the difference operators `Δ_a, Δ_{a−1}` (resp. `Δ_a, Δ_{a−2}`) and their mixed sums, and the system forces
`q_σ(α) = q_σ(α + δ)` on a window — periodicity — which for a palindromic `Q_{P,σ}` with `q_σ(0) = e_σ(P) ≠ 0` (choose `σ ≤ g` with `e_σ(P) ≠ 0`)
propagates to all coefficients and forces `E_P(z)` to be a polynomial in `z^{s}` for some 2-power `s`, i.e. `P` a coset union: `P` joins the comb.
(ii) `R` is all cosets of size `≥ 4` (no single, no pair): the reachable offsets are multiples of `4`, the system constrains only every fourth
coefficient of `Q_{P,σ}`, and `P` may be a single, a second single, or a pattern whose `Q`'s vanish at the right residues modulo `4` — the reflection
smear (`e_3 = κe_1`, which is `q_σ ≡ 0` on one residue class) — and nothing else, because a pattern with `Q`'s free on three residue classes
modulo `4` fails some `Δ_σ` once `R` has at least two cosets. Each step is a finite linear-algebra statement in `Z[ζ_N]` with binomial coefficients,
parametric in `(a, b, δ, s)`, and the base case `d = 1` is the pattern itself. I see this part; it is a page of bookkeeping per sub-case, and the
exotic patterns of 82.3 are excluded by (i) exactly as claimed in 83.3.

**85.3 The part I do not see from here: sporadic exact zeros `[D]`.** A configuration `E` with `D(E) = 0` lies on the one-dimensional coset `\{sE\}` by
homogeneity, and Laurent's theorem allows finitely many *maximal* one-dimensional cosets — isolated exact zeros with no pattern structure
(the quadric analogue of the exotic vanishing sets of 82.3). The subtorus criterion says nothing about them: with `d = 1` the condition is
`D(P) = 0` itself. For the model minor the 2-adic first turn excludes them (`D̄ = ē_1·\text{unit}`, every exact zero is a first-turn zero, framework
§383); for the true minor the first-turn unit vanishes at `t/2 = 2^k − 1` (§389) and the exclusion would have to come from the **second turn**,
framework §366.2's affine equation in the sheet set — the campaign's own open item — or from an archimedean argument that I do not have.
At conductor 16 there are none (§389, exhaustive); at 32 the question is open above four singles. So: **the rigidity theorem for subtori of
dimension `≥ 2` I see how to prove with the criterion, by induction; the exclusion of sporadic exact zeros I do not, and it is a 2-adic
second-turn statement, not a torus statement.** The exact half closes with both. The prize is not proved.
