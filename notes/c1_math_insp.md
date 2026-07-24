Here is a research menu, each item grounded in our actual objects (P(t,u)=Σ_{a∈μ_n}e(ta+ua²), Rk3, Exc, the tower n=2^v, the Hamiltonian H(δ)), with the precise math to import and a concrete first step. Ordered roughly by how directly each attacks the prize targets (max|P| EV, Var_p[Exc], sixth moment, sparse Exc family).

1. Cyclotomic / Chebotarev — the sparse-Exc mechanism (most theorem-shaped)
Every non-diagonal solution is a relation in Z[ζ_n] that vanishes mod p but not in char 0 — i.e. p divides the norm of a nonzero cyclotomic integer α_{(a,b)} (difference of power sums). So Exc(p)>0 is a divisibility/Frobenius condition, and each pair (a,b) contributes to only O(log N(α)/log p) = O(n log n / log p) primes. That automatically gives the annealed scale and a sparse-family shape.

Import: effective Chebotarev with growing conductor (Lagarias–Odlyzko), Kowalski's large sieve for Frobenius, pair correlation of splitting conditions.
Concrete: write Var_p[Exc] as a double sum over pairs ((a,b),(a',b')) of joint-splitting densities; the diagonal reproduces Ē; the question becomes whether joint densities factorize. Under GRH-type inputs this is a computable program — and it is exactly the "family grows with conductor" wall stated in Part I, but now in Galois language where sieve tools exist.
2. Theta sums / quantum chaos — sup-norm technology for max|P|
P(t,u) is a restricted theta/metaplectic sum; max|P| ≪ √(n log n) is a sup-norm problem for an arithmetic eigenfunction (quantum cat maps, Kurlberg–Rudnick; Bourgain's toral eigenfunction bounds).

Import: the Iwaniec–Sarnak amplifier. We have a symmetry group to amplify over — the μ_n-dilation orbit on (t,u) (orbits of size n, on which |P| is constant). An amplified second moment over the orbit could beat the Weil-completion balance at n≍√p.
Concrete: try a short amplifier Σ_λ c_λ P(λt, λ²u) and compute the amplified moment exactly via the DP census machinery; even a n^{1/4} saving beats the current stalemate.
3. Landsberg–Schaar / approximate functional equation — the critical-line reading
Gauss-sum reciprocity makes the quadratic phase self-dual; n≍√p is the self-dual point of the completion↔restriction trade-off — structurally the critical line of ζ, where Hardy–Littlewood's approximate functional equation (two short sums of length √p) replaces one long sum.

Import: approximate functional equations for theta sums; van der Corput iteration at the fixed point.
Concrete: derive an AFE for P(t,u) splitting it into two length-√p pieces plus an error; a Kusmin–Landau-type treatment of the dual piece is a new input the extremal barrier does not forbid (it goes beyond {m₂, m₄, max}).
4. Harper / Aubry–André criticality — why the log is there
The empirical max|P| ≈ √(n log n) is what a critical (multifractal) state gives — exactly what the Harper model produces at its self-dual coupling. Our critical density is a commensurability point between the multiplicative lattice μ_n and the additive torus.

Import: multifractal analysis of |P|² (moment scaling exponents τ(q)).
Concrete measurement (cheap): compute Σ|P|^{2q} scaling for q=1..5 across the tower; if the τ(q) spectrum is genuinely multifractal (nonlinear), the log in the max is intrinsic and the pointwise route's tax cannot be removed — decisive strategic information for whether to hunt route 3 or accept the log.
5. Half-wormholes / factorization — the quenched-vs-annealed template
Rk3 = Σ_z G(z)² is a two-replica partition function; the diagonal Dk3 is the disconnected saddle, Exc the wormhole. Conj:SA is literally the factorization problem of holography: does one instance (fixed p) behave like the ensemble?

Import: Saad–Shenker–Stanford–Yao half-wormholes: for a single SYK instance, the ensemble wormhole is replaced by an instance-specific term whose fluctuation self-averages. The math is an exact identity: (single instance)² = (ensemble avg) + (oscillating remainder with extra cancellation).
Concrete: seek the arithmetic identity Exc(p) = Ē + R(p) where R(p) is a character sum over the conspiracy locus (this is the Chebotarev fluctuating term of idea 1). The half-wormhole literature suggests what "the remainder cancels for a fixed instance" should look like structurally.
6. Tower martingale — self-average along v, not along p
The recorded no-transfer obstruction killed concentration over the prime axis (no i.i.d. blocks). But we have an extensive axis the obstruction never considered: the tower n = 2^v. New relations at level v are governed by fresh characters of order 2^v, and char-0 rigidity forces new-level relations to be sparse.

Import: Azuma/martingale concentration along a filtration; Guerra-style interpolation in v.
Concrete: define F_v(p) = log(1+Exc(2^v;p)) and measure the martingale increments F_v − F_{v−1} at fixed p-column across the census. If increments are uniformly bounded (the "new relations are sparse" statement), Azuma along the tower gives concentration for individual primes — a proof shape that dodges the banked obstruction.
7. Chen–Stein Poissonization — upgrade the gas picture to a theorem
Two-fluid: condensate (forced antipodal, Lam–Leung, exact) + gas (accidents). We measured Exc = n·K(p) with K = accident-orbit count, and relvar(K) not obviously →0. Independent orbits would give relvar ~ 1/E[K].

Import: Chen–Stein method for sums of locally dependent indicators — total-variation distance to Poisson with explicit error from the dependence graph (here: orbits sharing cyclotomic factors).
Concrete: build the dependence graph of accidents empirically (which orbit pairs co-occur across p), then apply Chen–Stein: either get an almost-all-primes Poisson law for K(p) with explicit error, or locate the dependence that blocks it (which is itself the conspiracy structure Conj:SA must tame).
8. Holographic screen / RT transition — the rigidity curve as min-cut
Syndrome map E_w is a holographic screen: bulk = subsets M, boundary = w syndromes. Fibre entropy S(w) = log(max fibre) versus window w should show an RT-like phase transition at w = κ (our diag-below-w proposition: κ≤w ⇒ singleton fibres).

Import: quantum error correction in holography (HaPPY codes, complementary recovery) — list-decodability is bulk reconstruction.
Concrete: map S(w) exactly across cells; a sharp convexity/transition statement would be a clean unconditional theorem ("entanglement wedge" of the syndrome code), and its failure modes mark exactly where the melting curve sits.
9. Entropy language — AEP over the tower
Λ_max = H_∞, Rk3 = Rényi-2 of the m=3 fibre law; the one-log residue is precisely H_2 → H_∞ conversion (smoothing entropy). Self-averaging = an asymptotic equipartition property for the fibre distribution along the tower.

Import: smooth Rényi entropy calculus (Renner); Fekete subadditivity for the entropy rate along v.
Concrete: check subadditivity H_2(v+1) ≤ 2H_2(v) + c empirically; if it holds, an entropy-rate limit exists and the question becomes its value — a reformulation that can absorb ideas 6 and 7.
10. RMT sixth moment — quantify the Weingarten defect
We already have r1_weingarten_exact.py: RMT predicts the Gaussian sixth moment; Exc is the deviation. Arithmetic quantum chaos results (Kurlberg–Rudnick on cat-map value distributions) prove such moments for related arithmetic states.

Concrete: state the exact "RMT + defect" decomposition of Rk3 and see which defect terms are killed by the admissible selection rule from Part I's spectral formulation — the sixth-moment analogue of pinning down which Wick contractions survive.
Suggested priority
1 (Chebotarev variance) and 2 (amplified sup-norm) are the two with existing heavy machinery aimed at exactly our statements. 4 (multifractality) is a cheap decisive measurement about whether the log is removable. 6 (tower martingale) is the most original proof shape and evades a banked obstruction. 5/8/9 supply structure and guardrails; 7 turns the two-fluid picture into a quantifiable theorem candidate; 3 is the deep new-analytic-input bet; 10 keeps the bookkeeping honest.