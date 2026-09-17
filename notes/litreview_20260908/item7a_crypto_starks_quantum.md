# ITEM 7, sub-items 1–3 — property map: lattice/PQC, STARK/FRI, quantum computation

Scope actually executed: item 7 sub-items **1 (lattice/PQC), 2 (STARK/FRI/proximity gaps), 3
(quantum computation)** only, per the calling instructions. Sub-items 4–7 (sequences, signal
processing, physics, combinatorics) were **not** touched.

---

## 0. CORRECTIONS FIRST (per the brief's own rule "correct us")

1. **Bauch–Bernstein–de Valence–Lange–van Vredendaal, EUROCRYPT 2017** ("Short Generators
   Without Quantum Computers: The Case of Multiquadratics") is **about multiquadratic fields**
   (composita of real quadratic fields `ℚ(√p_1,...,√p_k)`), **not 2-power cyclotomics**. The
   brief's item 7.1 already flagged this for verification — confirmed: it is multiquadratic.
   [dblp: EUROCRYPT 2017, pp. 27–59; ePrint 2017/404 abstract, both consistent.] Read status:
   abstract/metadata only (title + abstract corroborated across 3 independent listings).
2. **Peikert–Rosen "Efficient Collision-Resistant Hashing from Worst-Case Assumptions on Cyclic
   Lattices" (TCC 2006)** is about **general cyclic lattices** `ℤ[α]/(α^n−1)` for arbitrary `n`,
   exploiting the factorization of `α^n−1` into cyclotomic polynomials generally — it is **not**
   specifically a "why 2-power" paper, and the brief's phrasing risked over-attributing the
   "no canonical-embedding distortion" argument to it. The "why 2-power" argument (canonical
   embedding is a scaled isometry only at 2-power conductor; tower of subfields) is more properly
   attributed to **Lyubashevsky–Peikert–Regev, "On Ideal Lattices and Learning with Errors over
   Rings" (LPR10/13)** and **Lyubashevsky–Peikert, "A Toolkit for Ring-LWE Cryptography"
   (Eurocrypt 2013)**. Read status: secondary (WebSearch synthesis of the toolkit paper's own
   prose, corroborated across two independent search queries; PDF unreachable — TLS failure on
   `web.eecs.umich.edu`, see register).
3. **Schönhage–Strassen's ring is `ℤ/(2^K+1)ℤ` (a quotient of the rational integers — a "Fermat
   ring"), not the polynomial ring `ℤ[z]/(z^h+1)`.** The brief's claim "that ring is literally our
   `ℤ[z]/(z^h+1)`" conflates two different objects: Schönhage–Strassen does an FFT of *integers*
   over `ℤ/(2^K+1)ℤ` (using that `2` is a primitive `2K`-th root of unity there); the genuinely
   analogous *polynomial* ring `ℤ[z]/(z^h+1)` (or `(ℤ/q)[z]/(z^h+1)`) for negacyclic convolution
   of polynomials is **Nussbaumer's polynomial transforms** — which is the brief's own item 5
   (signal processing), not this item. Read status: secondary (WebSearch synthesis, consistent
   across 2 sources incl. a survey and Wikipedia's "negacyclic convolution" page).
4. **KMM13's "denominator exponent" is defined relative to the base `√2 ∈ ℤ[ω]` (`ω=ζ_8`), not
   directly relative to `(1−ζ_8)`.** The brief's framing "the denominator exponent IS the
   `(1−ζ_8)`-adic valuation" is correct only up to a constant rescaling: since `2 = ε(1−ζ)^4` in
   `ℤ[ζ_8]` (totally ramified, `e=4`), `v_{(1-ζ_8)}(√2) = 2`, so KMM13's `sde/gde(·,√2)` is
   `1/2`-scaled relative to the `(1−ζ_8)`-adic valuation `v` normalised `v(1−ζ_8)=1`. Primary
   read (KMM13 §4, Definitions 1–2, full text extracted from the arXiv PDF's text layer).

---

## 1. THE PROPERTY MAP

Columns: **property** | **where used** | **theorem + citation** | **we use it?** | **what it
might buy for (T1)–(T4)**. Direction/ring tags are given inline where the property is a
valuation statement. ≤25 rows, as required.

| # | Property of the domain | Where used | Theorem + citation | We use it? | What it might buy |
|---|---|---|---|---|---|
| 1 | `X^{2^m}+1` splits into `2^{m-k}` irreducible *quadratics* mod `q` when `q≡1 (mod 2^{k+1})` but `q≢1 (mod 2^{k+2})` — the "incomplete NTT" | Kyber/Dilithium NTT (`q=3329`, 256-degree ring, `q≡1 mod 512` but not `mod 1024` ⟹ 128 quadratic factors, not 256 linear) | Splitting fact stated in the Kyber/Dilithium specs; algorithmic treatment in Longa–Naehrig, *Speeding up the NTT for Faster Ideal Lattice-Based Cryptography*, CANS 2016 (eprint 2016/504) | **No** — we work at conductor `2^m` in char. 0, not mod a rational prime `q`; the "how far does `q` split" question is orthogonal to our `𝔭`-adic (char-0) filtration | Nothing direct for (T1)–(T4): this is a *mod-q* splitting-depth fact, the finite-field analogue of "how many 2-adic layers of Frobenius does `q` see" — conceptually adjacent to our Frobenius tower (iv) but for a *rational-prime* Frobenius, not the fixed prime above 2. Read status: secondary (WebSearch synthesis, cross-corroborated by 2 independent snippets + the Kyber spec's own wording) |
| 2 | Canonical embedding of `ℤ[ζ_{2^m}]` is a **scaled isometry** to the coefficient embedding (`‖Σ_K(α)‖ = √(2^{m-1})‖C(α)‖`) — true *only* at 2-power conductor; general cyclotomics can have unbounded canonical/coefficient distortion | Ring-LWE hardness proofs and noise-distribution control (Lyubashevsky–Peikert–Regev; Lyubashevsky–Peikert *Toolkit*) | LPR *"A Toolkit for Ring-LWE Cryptography"* (Eurocrypt 2013) — statement paraphrased from the paper's own framing (secondary; PDF unreachable, see register) | **No** — our `v` is a `𝔭`-adic (non-archimedean) valuation; this is an *archimedean* (Euclidean-norm) statement | Could matter for a **descent step** we explicitly say is out of scope (ℚ̄ → `𝔽_p`, `p<2^256`): if the record polynomial's archimedean size at every embedding is controlled uniformly (this lemma), that is one ingredient a reduction from char-0 `(K1)` to a finite-field statement would need — worth flagging for the *separate* descent problem, not `(K1)` itself |
| 3 | The group of cyclotomic units `C ⊂ ℤ[ζ_{2^m}]^*`, generated by canonical generators `b_j=(ζ^j-1)/(ζ-1)`, has **explicit dual-basis-norm bound** `‖b_j^∨‖^2 ≤ 2k|G|^{-1}ℓ(m)^2 = O(m^{-1}\log^3 m)` under the log-embedding, `G=ℤ_m^*/\{±1\}`, `ℓ(m)=C\ln m` (Landau bound on `|L(1,χ)|`) | Recovering a short generator of a principal ideal via lattice bounded-distance decoding at prime-power conductor | **Cramer–Ducas–Peikert–Regev, "Recovering Short Generators of Principal Ideals in Cyclotomic Rings"**, Eurocrypt 2016 — **Theorem 3.1**, proved via **Lemma 3.2** (eigenvalue formula for the circulant matrix `Z`) + **Corollary 3.4** (a `√f·L(1,χ)` Gauss-sum identity, from Washington Lemma 4.8/Thm 4.9) + **Theorem 2.6** (Landau's `L(1,χ)` bound). Primary read in full (arXiv/gatech-mirror PDF text extracted verbatim). | **No** | This is a **UPPER bound on the norm of the *dual* basis**, i.e. a lower bound on the *decoding radius* of the log-unit lattice at 2-power conductor — the exact *shape* (T4) wants (an upper bound, not a divisibility floor), but for a different object (unit logarithms, archimedean). It is the strongest concrete "how well-conditioned is the cyclotomic-unit lattice at conductor `2^m`" statement we found and answers the brief's "what is known about these units concretely" directly with a printed asymptotic + a numeric table (row 4 below) |
| 4 | Numeric values of that dual-basis bound at `m=2^k`: `‖b_j^∨‖^{-1} = 5.04, 8.56, 14.69, 25.71, ≥45.85` for `k=6,...,≥10` | same as row 3 | CDPR16, **Figure 1** (numeric table, computed) | No | Concrete numbers "for free" if a 2-power-cyclotomic unit-geometry comparison is ever wanted; not otherwise load-bearing for `(K1)` |
| 5 | `[Λ : \log C] = h^+(m)` (index of the cyclotomic units in the full log-unit lattice equals the class number of the maximal real subfield); at 2-power conductor this index is **1 for `m≤2^8` unconditionally, and for `m=2^9` under GRH** (Weber's conjecture verified in that range) | Recovering a short generator when the attacker only knows *some* generator differing by an arbitrary unit, not just a cyclotomic one | CDPR16 **Theorem 2.8** (index formula, citing Washington Thm 8.2/Cor 4.13/Exercise 8.5) + the **`h^+(2^k)=1` up to `k=8`, GRH up to `k=9`** fact, citing **Miller 2014** (already on our shelf) | **Partially** — Miller 2014 is on our shelf, but *this specific quantitative packaging* (index-1 range tied explicitly to "all units are then cyclotomic units") is new to us | Directly answers the brief's own item 3.3 question ("are all units of `ℤ[ζ_{2^m}]^+` cyclotomic, so the unit factors in (viii) are products of our `U_s`?") with an **unconditional YES for `m≤256`** — see shortlist item 3 below |
| 6 | **Stickelberger ideal** `S = ℤ[G]∩θℤ[G]` (`θ=Σ_a (a/m mod 1)σ_a^{-1}`) annihilates the class group, **and has an explicit binary-coefficient (0/1) short ℤ-basis**, giving `∀t∈ℤ[G] ∃x∈S: ‖x-t‖_1 ≤ n^{3/2}` | Solving the Close-Principal-Multiple problem to get quantum-poly-time Ideal-SVP at `α=\exp(Õ(√n))` | **Cramer–Ducas–Wesolowski, "Short Stickelberger Class Relations and Application to Ideal-SVP"**, Eurocrypt 2017 — Stickelberger's theorem (cited to Washington Thm 6.10) + the "explicit short basis" **Fact** and **Corollary** transcribed above. Read status: **secondary** (author-authored conference slide deck, ePrint PDF itself blocked by the proxy — see register — content cross-checked against the paper's own abstract via dblp/ePrint metadata, consistent) | **No** | Not directly usable (Stickelberger is a class-group-annihilation statement, not a valuation-of-a-sum statement) but structurally the closest published relative of "an explicit short combinatorial object controls something 2-adic/`m`-adic at prime-power conductor" — see shortlist item 2 |
| 7 | **`SWIFFT`**'s ring is `ℤ_{257}[X]/(X^{64}+1)`, `ω` a 128th root of unity (`=2·64`) — a concrete instantiation of our exact `(n,h)=(128,64)` shape, but mod `257` not in char 0 | Provably collision-resistant FFT hashing | **Lyubashevsky–Micciancio–Peikert–Rosen, "SWIFFT: A Modest Proposal for FFT Hashing"**, FSE 2008 | **No** | Nothing transfers directly (mod-257 finite ring, not `ℤ[ζ_{128}]`), but it is a clean witness that the exact `(μ_{2h}, h=n/2)` shape recurs as a cryptographic primitive independent of us |
| 8 | Schönhage–Strassen's Fermat ring `ℤ/(2^K+1)ℤ`: `2` is a primitive `2K`-th root of unity there, giving a negacyclic-convolution FFT purely in *integer* arithmetic (no complex numbers) | Fast large-integer multiplication | Schönhage–Strassen 1971 (classical; not independently re-verified here — general-knowledge citation, uncorroborated by primary read this session) | **No** | Nothing transfers; flagged above (§0.3) as a **correction**, not a hit — the ring is not literally ours |
| 9 | **NTT-friendly primes / "2-adicity"**: a prime `p` is chosen so that `p-1` (or `p+1`, BabyBear/Mersenne style) has a large power-of-2 factor, bounding the *maximum smooth NTT domain size* achievable in `𝔽_p^×`; BabyBear `p=2^{31}-2^{27}+1` has the **maximal 2-adicity (27) among all 31-bit primes** | Choice of scalar field for STARKs/SNARKs (Goldilocks `2^{64}-2^{32}+1`, BabyBear, and — via the `p+1` route — the circle-STARK Mersenne prime `2^{31}-1`) | Standard in the field; specific "maximal 2-adicity among 31-bit primes" claim per public engineering write-ups (RISC Zero's BabyBear announcement / ChainSafe & RareSkills STARK-field tutorials), not a research paper — read status: secondary/engineering-doc | **Structurally yes** — this is exactly "how much 2-power smoothness the ambient prime supports," the finite-field shadow of the `2^m` we fix in char 0 | **Efficiency only.** Confirms the brief's own item 2's framing: 2-adicity of `p±1` is chosen for FFT speed and plays **no role in any soundness argument** we found (see rows 12–13); it does not bound anything relevant to `(K1)`/(T1)–(T4) |
| 10 | **The fold `x↦x^2`, `D_i=D_{i-1}^2`, `ker(π_i)={1,τ,...,τ^{a_i-1}}`; at `a_i=2` this is exactly `{+1,-1}`** | FRI's commit-phase folding | Ben-Sasson–Bentov–Horesh–Riabzev, *Fast RS IOPPs (FRI)*, ICALP 2018 / ECCC TR17-134 §3 — see local digest `refs/lit/fri18_fast_rs_iopp.txt` | **Yes** — item 3 of our "what we have used" list, verbatim | Already fully exploited; listed for completeness of the map |
| 11 | **Claim 8.1 (folding preserves RS-code membership)**: `f^{(i+1)}∈V^{(i+1)}` with `k^{(i+1)}=(k^{(i)}+1)/l^{(i)}-1` — this is a **soundness**-relevant fact (it is what lets the recursive FRI argument bottom out), not merely an efficiency artifact | FRI/batched-FRI soundness (Theorem 8.3) | Ben-Sasson–Carmon–Ishai–Kopparty–Saraf (BCIKS20/23), *Proximity Gaps for RS Codes* — Claim 8.1, proof in Appendix E. Local digest read in full: `refs/lit/bciks20_proximity_gaps_rs.txt` | **Yes**, cited already in our programme's fold discussion per the digest's cross-reference | Confirms the fold is *the* published operation, not a private reinvention |
| 12 | **BCIKS20's correlated-agreement theorems (Thms 1.2/1.4/1.5/1.6) make NO assumption on the evaluation domain `D⊂F_q`** — they are proved for an *arbitrary* subset, and are stated explicitly as **domain-agnostic** (digest's own L6: "no smooth-domain structure is exploited anywhere") | The entire Johnson-radius safety literature for RS codes | BCIKS20 §6 (Limitation L6 in local digest) | We are the mirror image: our whole programme is precisely the "domain-**dependent**" route past Johnson, since domain-agnostic tools provably stop at Johnson | This is the field's own explicit statement of **which properties enter soundness (none, for Johnson-radius CA) vs which are needed only for the fold's linear-time efficiency (smoothness)** — directly answers the brief's item 7.2 request. It is evidence *for* our programme's premise: only a domain-**exploiting** argument can go past Johnson |
| 13 | The FFT/NTT domain requirement ("`D` must be a smooth multiplicative subgroup, or an `𝔽_2`-affine subspace") is **imposed by wanting a linear-time prover**, not by the coding theory itself | FRI's very existence as "**F**ast RS IOPP" | BBHR18a abstract + digest L2: "smooth domain... is not an artefact of the coding theory but of wanting a linear-time prover" | Consistent with our own `§2½` thesis ("smoothness means the fold exists"), already used | Confirms row 12's dichotomy from the opposite side: smoothness ⟹ efficiency (this row); smoothness is *not required* for the Johnson-radius soundness bound itself (row 12) |
| 14 | **`D` closed under negation (`D=-D`)** is explicitly invoked *both* to define the honest FRI folding *and* as the structural ingredient of the standard toy-problem forger's construction (pick a `ρ`-fraction `S⊂D` "closed under negation, to respect the cosets used by the FRI protocol") | ethSTARK's Conjecture 1 (the toy-problem heuristic security proxy) | Local digest `refs/lit/sta21_ethstark_documentation.txt` §5.9 | **Yes** — this *is* our antipode/ground-state structure (dictionary: `ζ^h=-1`), rediscovered independently in the attack-construction literature | Confirms our "ground state `H=[0,h)`, one representative per antipodal pair" object is exactly what both the honest and dishonest FRI-prover literature singles out — a genuine cross-field confirmation that the antipode is the *right* atomic structure to be studying, not an artifact of our own framing |
| 15 | **Circle STARKs (HLP24)**: a genuinely **different** smooth structure — the circle curve `x^2+y^2=1` over `𝔽_p`, `p=2^{31}-1`, of size `p+1`, cyclic under `SO(2)`-style rotation, with a **2-to-1 squaring map** ("the fold exists") but **NOT** a multiplicative coset of a 2-power subgroup of `𝔽_p^×` | The deployed S-two/StarkNet system | **Haböck–Levit–Papini, "Circle STARKs"**, ePrint 2024/278 — local digest `refs/lit/hlp24_circle_starks.txt`, Appendix A read in full | **No** (a different domain from ours entirely) | Two things: (a) BCIKS20's Johnson-radius theorems reach circle codes **for free**, precisely *because* they are domain-agnostic (row 12) — the "transfer" is trivial, not a real generalisation; (b) a **smoothness-EXPLOITING** result (ours) does **NOT** transfer automatically — it is future work. This is the field's own worked example of exactly the dichotomy our programme lives inside: Johnson-only ⟹ portable across domain families; beyond-Johnson (`𝔭`-adic) ⟹ domain-specific |
| 16 | **The "dimension gap of one"**: on the circle curve, the image of the circle-FFT is one dimension short of the full polynomial space of the corresponding degree bound — "FFT domains are one point too small" | Circle-STARK's quotient/low-degree-test bookkeeping | HLP24 §4, per local digest | No | Cautionary precedent only: **any exact-count claim on a structured smooth-ish domain should be checked for an analogous off-by-one**; not directly relevant to `μ_{2^m}` (which has no such gap) but worth remembering if we ever move to a non-multiplicative smooth domain |
| 17 | **Bit-reversal permutation / DIT–DIF ordering** in radix-2 Cooley–Tukey FFT is a pure **relabelling of indices for in-place computation**; it carries no soundness content and is not a property of the mathematical domain `μ_{2^m}` itself, only of the *implementation* | STARK/NTT provers universally | Standard (Cooley–Tukey lineage; general engineering literature, not independently verified against a specific proximity-gap paper this session) | Implicitly no (irrelevant to our char-0 statements) | **Negative finding**: nothing to buy for (T1)–(T4); flagged so the brief's explicit question ("bit-reversal ordering — soundness or efficiency?") gets an explicit "efficiency only, and not really a domain property at all" answer |
| 18 | **KMM13's ring-membership theorem**: single-qubit Clifford+T-exact unitaries `=` `U_2(ℤ[ζ_8,1/√2])` exactly, i.e. the "denominator exponent" is measured w.r.t. the base `√2∈ℤ[ω]` (`ω=ζ_8`), **not literally `(1-ζ_8)`** — see correction §0.4 | Deciding exact-synthesizability and driving the Solovay–Kitaev-beating synthesis algorithm | **Kliuchnikov–Maslov–Mosca, "Fast and efficient exact synthesis of single qubit unitaries generated by Clifford and T gates"**, QIC 13(7,8):607–630, 2013 — **Theorem 1**. Primary read in full (arXiv:1206.5236v4, full text extracted). | **No** | Establishes the correct base for any comparison we make to this literature (see §0.4) |
| 19 | **KMM13 Lemma 2 (EXACT, two-sided)**: for a state `(z,w)` with `\mathrm{sde}(\|z\|^2)≥4`, applying one generator `H(T^k)` changes `\mathrm{sde}(\|z\|^2)` by **at most 1 in either direction**: `-1 ≤ Δ\mathrm{sde} ≤ 1`. Proved via **Lemma 5**: for `x,y∈ℤ[ω]` with `\|x\|^2+\|y\|^2=(\sqrt2)^m`, `\mathrm{gde}(\|x+y\|^2) ≥ \min(m,\,1+\lfloor\tfrac12(\mathrm{gde}(\|x\|^2)+\mathrm{gde}(\|y\|^2))\rfloor)`, itself from expanding `\|x+y\|^2=\|x\|^2+\|y\|^2+\sqrt2\,\mathrm{Re}(\sqrt2\,x\bar y)` and a **floor-function** bound (their ineq. (8)) on `\mathrm{gde}(\mathrm{Re}(\sqrt2 x\bar y))` in terms of `\mathrm{gde}(\|x\|^2),\mathrm{gde}(\|y\|^2)` | Bounding how many generator-applications ("`\mathrm{sde}`-reduction steps") are needed to synthesize any target state, giving the `O(n_{opt})`-time algorithm | KMM13 §4–5, ring `ℤ[ζ_8,1/√2]`, base `√2`. **Direction: EXACT (two-sided).** Primary read in full. | **No** | **Top shortlist candidate — see §3.1 below.** This is a genuinely external "how much can one fold-like step move a 2-adic valuation" lemma, proved by exactly the kind of `\|x+y\|^2` cross-term expansion our own identity (iv) (`E_T(-Y^2)=E_{\tilde T}(Y)E_{\tilde T}(-Y)`) produces, but closed with a *floor-function* inequality rather than an exact equality — worth comparing against our `(vi)` Eisenstein/Hasse-form identity |
| 20 | **KMM13's reduction-to-finitely-many-cases technique**: to prove Lemma 3 (that all three step-sizes `{-1,0,1}` are *achievable*, not just bounded), the authors reduce an infinite family of pairs `(x,y)∈ℤ[ω]×ℤ[ω]` to a check **modulo `2^3`** (i.e., a finite, computer-verified case check on residues mod 8), justified by two explicit quadratic forms `P(x),Q(x)` that determine `\mathrm{gde}` mod 8 | Completing the proof of Lemma 3 (Algorithm 2, MAGMA/hand-verified computer search over `8^4` residue vectors) | KMM13 §5, Proposition 1 + Lemma 3's proof | Structurally **yes** — our own (v)–(vii) (digit formula / carry law / Eisenstein relation mod 4) are exactly this style of "reduce an infinite 2-adic question to a finite mod-`2^r` check" | Confirms the "reduce to finitely many residues mod a fixed power of 2, verify by exhaustive/computer search" strategy is externally validated as *the* right technique at this kind of problem — independent corroboration of our own methodology, not a new tool per se |
| 21 | **FGKM15's Denominator-Exponent-Pattern Theorem (4.1)**: for the Clifford-cyclotomic group `G_n` at `n=2^k s` (`s` odd), the Bloch-sphere rotation matrix of any `U∈G_n` has every nonzero entry of the exact form `w/β^r` with `w` an algebraic integer **coprime** to `β` (`β=2` if `k=1`, else `β=2\cos(π/2^k)`), and the exponent pattern (`N=\sumq_{a_i}`, `q_a=2^{k-1}-2^{k-j}` if `n/\gcd(a,n)=2^j`, else `2^{k-1}`) is **EXACT** — it reconstructs the canonical-form decomposition of `U` uniquely. Ring: `ℤ[ζ_{2n}]`, at the **unique** prime `𝔭` above `2` (citing Washington Thm 2.13 for uniqueness) | Optimal exact-synthesis algorithm over the Clifford-cyclotomic gate set `⟨\mathcal C, U_z(π/n)⟩` for general even `n` (generalising KMM13's `n=4` case) | **Forest–Gosset–Kliuchnikov–McKinnon, "Exact synthesis of single-qubit unitaries over Clifford-cyclotomic gate sets"**, J. Math. Phys. 56, 082201 (2015), arXiv:1501.04944 — **Theorem 4.1**, with the underlying valuation lemmas **Lemma 6.1** (`c_a=2\cos(πa/n)` etc. are units coprime to `α` when `n/\gcd(a,n)` is a power of 2, via a Galois-norm computation) and **Theorem 6.3** (an inductive per-generator bookkeeping of `\mathrm{gde}` across a product of `m` rotation-matrices). Primary read in full (532KB arXiv PDF, full text extracted). | **No** | **Top shortlist candidate — see §3.2 below.** This is the closest published external analogue of a `v`-ladder: an EXACT `\mathfrak p`-adic-valuation formula at 2-power (and prime-power) conductor, proved by (i) a per-generator unit-coprimality lemma and (ii) additive bookkeeping across a canonical decomposition |
| 22 | **`p`-adic valuation with `𝔭` = the unique prime above 2 in `ℤ[ζ_{2n}]`, and the basic identity `x=y/ξ_n^{-v_𝔭(x)}`** (denominator exponent = `−v_𝔭`) used *throughout* FGKM15's proof, including a fact we should double check against our own (v): **`v_𝔭(|x|^2)=2v_𝔭(x)`**, i.e. squared-modulus doubles the valuation exactly (their eq. 38) | Complexity-measure `\mu(x,y)=-\min(v_𝔭(x),v_𝔭(y))` for vectors, driving Theorem 5.1's proof for `n∈\{2,4,6,8,12\}` | FGKM15 §7, eq. (35)–(38) | Analogue of our own `v(2)=h`/`v(1-ζ^s)=2^{v_2s}` bookkeeping, but for **modulus-squared** rather than **subset-sum sums** | Confirms the standard `𝔭`-adic toolkit (norm multiplicativity, `v(\bar x)=v(x)` since `𝔭=\bar𝔭` — the same "self-conjugate prime" fact we use for `v(1-\zeta^s)`) transfers verbatim to any `ℤ[\zeta_{2n}]`; no new content beyond what we already use (item 2 of "what we have used") |
| 23 | **FGKM15 Theorem 5.1 / Corollary 5.5**: the "nice" equality `G_n = U_2(R_n)` (all ring-valued unitaries are exactly synthesizable) holds **only for `n=2,4,6,8,12`**, and the **fraction of even `n≤N` for which it holds `→0` as `N→∞`** — proved via a Dirichlet-density argument: any `n` divisible by a prime `p≡7 \pmod 8` fails, and (by Mertens' third theorem + inclusion-exclusion) almost every `n` has such a prime factor | Bounding how far the `n=4` (Clifford+T) special-case result generalises | FGKM15 **Theorem 5.1, Corollary 5.4/5.5**, §5, using a criterion of **Shastri** (*Integral points on the unit circle*, J. Number Theory 91, 2001) via the Dirichlet Unit Theorem rank computation (`\mathrm{rank}(U_R)` vs `\mathrm{rank}(U_T)`, comparing prime-splitting behaviour of `2` in `ℤ[\gamma_s]` vs `ℤ[\zeta_s]`) | **No** | A structural analogue, not a tool: it is a **"the nice case is measure zero"** result at prime-power/2-power conductor, proved by prime-density methods (`2^t≡-1 \pmod s`, i.e. whether `2` "splits" or is "inert" acting on `\zeta_s+\zeta_s^{-1}`) — methodologically similar in flavour to our own (viii) ("no fixed number of 2-adic layers proves `(K1)`"), an independent confirmation that "generic failure, special-case success" is the right shape to expect in this kind of 2-power-conductor problem, not a specific claim we can invoke |
| 24 | **KMM13's own remark**: `R_z(π/2^m)` for `m>3` is **not** exactly representable in `ℤ[ζ_8,1/√2]`, hence the **QFT over more than 3 qubits cannot be computed exactly by Clifford+T circuits** and must be approximated | Motivates the whole exact-synthesis + Solovay–Kitaev pipeline | KMM13 §2 (Introduction), citing the ring-membership Theorem 1 | **No** | Directly answers the brief's explicit request for "the QFT over `ℤ/2^m` and its exact-arithmetic analyses": the clean, citable statement is a **non-existence** result (Clifford+T-exactness runs out exactly at the 4th phase gate `π/2^3`), not a valuation *bound* — worth recording as the concrete instance the brief asked for, even though it does not feed (T1)–(T4) |
| 25 | **The Clifford hierarchy at level `2^m`** (`ζ_{2^m}`-phase gates `\mathrm{diag}(1,\zeta_{2^m})`) is exactly the Clifford-cyclotomic tower `G_n`, `n=2^m`, of FGKM15/KMM13 | Fault-tolerant gate-set design generally | Implicit in FGKM15's own motivation paragraph (citing Gottesman–Chuang 1999 for the Clifford hierarchy) | **No** | Confirms that "the tower `ℤ[ζ_{2^m}]`, `m→∞`" is *the* standard object studied by this literature under a different name (Clifford-cyclotomic gate sets / Clifford hierarchy) — a naming bridge, not new content |

---

## 2. SUPPORTING CITATIONS — TRANSCRIBED STATEMENTS FOR THE TEN MOST IMPORTANT ROWS

Rows selected: 3, 5, 6, 11, 12, 15, 19, 20, 21, 23 (the rows carrying the heaviest content).

### Row 3 — CDPR16 Theorem 3.1 (cyclotomic-unit dual-basis norm bound)
**Citation.** Cramer, Ducas, Peikert, Regev, *Recovering Short Generators of Principal Ideals in
Cyclotomic Rings*, EUROCRYPT 2016, LNCS 9666, pp. 559–585 (ePrint 2015/313). **Primary read in
full** (arXiv/CWI-mirror PDF via Georgia Tech mirror, full text extracted from PDF text layer).

> **Theorem 3.1.** Let `m = p^k` for a prime `p`, and let `{b_j^∨}_{j∈G\{1}}` denote the basis
> dual to `{b_j}_{j∈G\{1}}`. Then all `‖b_j^∨‖` are equal, and
> `‖b_j^∨‖^2 ≤ 2k|G|^{-1}·ℓ(m)^2 = O(m^{-1}·\log^3 m)`.

Proved via **Lemma 3.2**: `‖b_j^∨‖^2 = |G|^{-1}\sum_{χ∈\hat G\setminus\{1\}}|λ_χ|^{-2}`, and
**Corollary 3.4** (a Gauss-sum identity `|\sum_{a∈ℤ_m^*}\overline{χ(a)}\log|1-ω_m^a|| = \sqrt f·|L(1,χ)|`
for `f|m`, from Washington Lemma 4.8/Thm 4.9), combined with **Theorem 2.6** (Landau-type bound
`1/ℓ(f) ≤ |L(1,χ)| ≤ ℓ(f)`, `ℓ(f)=C\ln f`). Hypotheses as printed: `m` is a **prime power**
(includes `m=2^k` as the case `p=2`); direction: **upper bound** on the dual-basis norm, i.e. a
**lower bound on the decoding radius**.

### Row 5 — CDPR16 Theorem 2.8 and the Weber's-problem numeric range
> **Theorem 2.8.** For a prime power `m > 2`, the index of the log-unit lattice `Λ` over `\log C`
> is `[Λ : \log C] = h^+(m)`.
>
> "For our purposes, we need `h^+(m)` not to be very big. For all power-of-two `m` up to `m=256`,
> and also for `m=512` under GRH, it is known that `h^+(m)=1` (see [Mil14a])."

`[Mil14a]` = J. C. Miller, *Class numbers of totally real fields and applications to the Weber
class number problem*, 2014 — the item already on our shelf. Direction: **exact** index formula
(Theorem 2.8) combined with an **unconditional finite-range verification** (Miller's computation).

### Row 6 — CDW17 Stickelberger ideal (secondary; slide-deck transcription)
**Citation.** Cramer, Ducas, Wesolowski, *Short Stickelberger Class Relations and Application to
Ideal-SVP*, EUROCRYPT 2017, pp. 324–348 (ePrint 2016/885 — PDF fetch blocked, see register).
Content below transcribed from the authors' own Oxford Spring School 2017 slide deck (primary-
adjacent but **not** the journal text; tag as **secondary**).

> **Definition (Stickelberger element).** `θ = \sum_{a∈(ℤ/mℤ)^*} (a/m \bmod 1)\,σ_a^{-1}`, where
> `σ_a: ω↦ω^a`.
> **Definition (Stickelberger ideal).** `S = ℤ[G] ∩ θℤ[G]`.
> **Theorem (Stickelberger's theorem, [Washington, Thm 6.10]).** The Stickelberger ideal
> annihilates the class group: `∀e∈S, \mathfrak a⊂K: [\mathfrak a^e] = [\mathcal O_K]`.
> **Fact.** There exists an explicit (efficiently computable) short basis of `S`; precisely it has
> **binary coefficients**.
> **Corollary.** Given `t∈ℤ[G]`, one can find `x∈S` such that `‖x-t‖_1 ≤ n^{3/2}`.

Result: `\mathrm{Ideal\text{-}SVP}` solvable in quantum polynomial time for `R=ℤ[ω_m]`,
`α=\exp(\tilde O(\sqrt n))`, for `m=p^k` generally (the slides do not restrict to `p=2`, though our
brief's interest is `p=2`).

### Row 11 — BCIKS20 Claim 8.1 (the fold, restated in the FRI-soundness paper's own numbering)
**Citation.** Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, *Proximity Gaps for Reed–Solomon Codes*,
FOCS 2020 / J. ACM 70(5):31 (2023). Local digest `refs/lit/bciks20_proximity_gaps_rs.txt`,
tagged **READ IN FULL, all 61 pp.** by the local digest's own header.

> **Claim 8.1 (folding preserves membership).** `f^{(i+1)}` is a codeword of `V^{(i+1)}` with
> `k^{(i+1)} = (k^{(i)}+1)/l^{(i)} - 1`. (Proof in Appendix E.)

### Row 12 — BCIKS20's domain-agnosticism (its own stated limitation)
From the same digest, §6 Limitations, **L6**: *"Nothing is domain-specific: the theorems hold for
arbitrary `D ⊂ F_q`. That generality is a strength for applicability and a WEAKNESS for
sharpness — no smooth-domain structure is exploited anywhere."* This is the digest author's
paraphrase of the paper's own generality (Theorems 1.2/1.4/1.5/1.6 as printed take an arbitrary
`D`), not a separately numbered theorem in BCIKS20 itself.

### Row 15 — HLP24 Appendix A: domain-agnostic transfer vs. smoothness-exploiting non-transfer
**Citation.** Haböck, Levit, Papini, *Circle STARKs*, ePrint 2024/278. Local digest
`refs/lit/hlp24_circle_starks.txt`, Appendix A tagged **read in full**.

> "Both Theorem 4 and Theorem 5 DO NOT MAKE ANY ASSUMPTIONS ON THE FORM OF THE EVALUATION DOMAIN
> `S` and hence, by Theorem 1, THEY ALSO APPLY TO CIRCLE CODES (Definition 3)."

(Theorem 4/5 there are HLP24's own restatement of BCIKS20 Thms 6.2/7.2 for the paper's numbering.)
The digest's own gloss, worth quoting as the operative one-line lesson: *"A RESULT THAT USES
SMOOTHNESS DOES NOT TRANSFER FOR FREE... Appendix A performs NO transfer, it observes that none
is needed."*

### Row 19 — KMM13 Lemma 2 and Lemma 5 (the two-sided exact valuation-step bound)
**Citation.** Kliuchnikov, Maslov, Mosca, *Fast and efficient exact synthesis of single qubit
unitaries generated by Clifford and T gates*, QIC 13(7,8):607–630 (2013), arXiv:1206.5236v4.
**Primary read in full.**

> **Definition 1 (smallest denominator exponent).** `\mathrm{sde}(z,x)`, of base `x∈ℤ[ω]` w.r.t.
> `z∈ℤ[1/\sqrt2,i]`, is the smallest integer `k` such that `zx^k∈ℤ[ω]`.
> **Definition 2 (greatest dividing exponent).** `\mathrm{gde}(z,x)` is the integer `k` such that
> `x^k` divides `z` and `x` does not divide `z/x^k`.
> **Lemma 2.** Let `(z,w)` be a state with entries in `ℤ[1/\sqrt2,i]` and let
> `\mathrm{sde}(|z|^2)≥4`. Then, for any integer `k`:
> `-1 ≤ \mathrm{sde}\!\left(\left|\frac{z+w\omega^k}{\sqrt2}\right|^2\right) - \mathrm{sde}(|z|^2) ≤ 1`.
> **Lemma 5.** If `x,y∈ℤ[ω]` with `|x|^2+|y|^2 = (\sqrt2)^m`, then
> `\mathrm{gde}(|x+y|^2) ≥ \min\!\left(m,\ 1+\left\lfloor\tfrac12\left(\mathrm{gde}(|x|^2)+\mathrm{gde}(|y|^2)\right)\right\rfloor\right)`.

Ring: `ℤ[ω]⊂ℤ[1/\sqrt2,i]` (`ω=ζ_8`); base: `\sqrt2` (see correction §0.4 for why this is *not*
literally `(1-ζ_8)`). Direction: **EXACT, two-sided** (both a floor and — via the complementary
Lemma 3 — an achievability statement that the bound is tight).

### Row 20 — KMM13's mod-8 reduction (Proposition 1 and the finite-case verification)
From the same paper, §5: *"To prove [Lemma 3] one can consider elements `x` and `y`... We know...
there are three possibilities... It is enough to know `a^2 \bmod 2^3` to decide which class `a`
belongs to."* Formalised as **Proposition 1** (parity of `\mathrm{gde}(a+\sqrt2 b)` determined by
comparing `\mathrm{gde}(a,2)` and `\mathrm{gde}(b,2)`) and verified by **Algorithm 2**, an
exhaustive check over `8^4` residue vectors mod `2^3`, "implemented... result of its execution is
`true`." (KMM13 §5, Lemma 3's proof, Figure/Algorithm 2.)

### Row 21 — FGKM15 Theorem 4.1 (the denominator-exponent-pattern theorem)
**Citation.** Forest, Gosset, Kliuchnikov, McKinnon, *Exact synthesis of single-qubit unitaries
over Clifford-cyclotomic gate sets*, J. Math. Phys. 56, 082201 (2015), arXiv:1501.04944.
**Primary read in full** (532KB arXiv PDF, full text extracted).

> Let `n = 2^k s` with `k≥1` and `s` odd. Define
> `β = 2` if `k=1`, else `β = 2\cos(π/2^k)` if `k≥2`;
> `q_a = 2^{k-1}-2^{k-j}` if `n/\gcd(a,n)=2^j`, else `q_a=2^{k-1}`.
> **Theorem 4.1 (Denominator exponent pattern).** Let `U∈\mathcal G_n`... `N=\sum_i q_{a_i}`. Then
> (a) each nonzero entry of `\hat U` can be written `w/β^r`, `w` an algebraic integer not divisible
>     by `β`;
> (b) the maximum such `r` is `N`; exactly two rows of `\hat U` contain an entry `w/β^N` with `w`
>     coprime to `β`;
> (c) there is exactly one row not containing an entry of that form; the maximum `r` in that row
>     is `N-q_{a_1}`, and it identifies `p_1` (the first rotation axis of the canonical form).

Ring: `ℤ[ζ_{2n}]`, at the unique prime `𝔭` above `2` for `n∈\{2,4,6,8,12\}` (Washington Thm 2.13
cited for uniqueness). Direction: **EXACT** (not merely a bound — the pattern determines the
canonical-form parameters `p_1,a_1,\ldots` **uniquely**, Corollary 4.2).

Underlying valuation lemma:
> **Lemma 6.1.** For `1≤a<n/2`, both `c_a` and `s_a` (`=2\cos(aπ/n)\cdotα^{q_a}` type quantities)
> are algebraic integers coprime to `α=2^{2^{1-k}}`. Moreover, when `n/\gcd(a,n)` is a power of 2,
> both `c_a` and `s_a` are **units**.

Proof method: when `d=n/\gcd(a,n)` is not a power of 2, `N((\mu+\mu^{-1})\mathcal O_K)` is odd
because `\Phi_d(\pm1)` is odd for `d` not a power of 2 (their own **Theorem 6.2**, an elementary
cyclotomic-polynomial-value lemma proved by induction on the number of prime factors of `d`);
when `d` is a power of 2, `c_a` satisfies an explicit iterated-double-angle monic minimal
polynomial `f(x)=(((x^2-2)^2-2)^2\cdots)^2-2` (`j-1` iterations) whose norm computation shows
`N(c_a\mathcal O_K)=1`.

**`[X]` Correction to this row's paraphrase (2026-09-17, `ns1003fo_fgkm.py`).** Above, `c_a` and
`s_a` are glossed as *"`=2\cos(aπ/n)\cdotα^{q_a}` type quantities"*. The paper's definition is
`\cos(aπ/n) = c_aα^{-q_a}` and `\sin(aπ/n) = s_aα^{-q_a}` — **`\cos`, not `2\cos`**, and the
power is `α^{+q_a}` applied to the cosine. The distinction is not cosmetic: with `2\cos` the unit
claim of Lemma 6.1 does not balance in our valuation, with `\cos` it balances exactly
(`v(\cos(aπ/h)) = 2\gcd(a,h) − h = −2q_a`). Conversion to our units and the full reading:
`notes/FGKM_IN_OUR_UNITS_20260917.md`.

### Row 23 — FGKM15 Theorem 5.1 / Corollary 5.5 (density-zero of the "nice" case)
> **Theorem 5.1.** For `n=2,4,6,8,12` we have `\mathcal G_n = U_2(R_n)`.
> **Theorem 5.3** (criterion, via a technique of Shastri): factor `n=2^k s`, `s` odd; the set of
> unit-modulus elements of `R_n` equals the roots of unity in `ℚ(ζ_{2n})` **iff** `∃t>0:
> 2^t≡-1\pmod s`; otherwise it contains an element of infinite order.
> **Corollary 5.5.** `f_N := \frac2N|\{n∈\{2,4,\ldots,N\}: \mathcal G_n=U_2(R_n)\}| \to 0` as
> `N\to\infty`.

Proved via: any `n` divisible by a prime `p≡7\pmod8` fails the criterion (`2` is a QR mod `p` but
`-1` is not), and (Mertens' third theorem + inclusion–exclusion over the primes `≡7\bmod8`) almost
every integer has such a factor.

---

## 3. RANKED SHORTLIST — AT MOST THREE PROPERTIES WE HAVE NOT USED

### 3.1 (rank 1) — The floor-function cross-term valuation lemma (KMM13 Lemma 5), attached to (T4)

KMM13's Lemma 5 bounds the valuation of a **sum** `x+y` from *below*, in terms of the valuations
of the summands **and an explicit floor-function correction from their cross term**:
`\mathrm{gde}(|x+y|^2) ≥ \min(m, 1+\lfloor\tfrac12(\mathrm{gde}(|x|^2)+\mathrm{gde}(|y|^2))\rfloor)`.
It is proved by expanding `|x+y|^2 = |x|^2+|y|^2+\sqrt2\,\mathrm{Re}(\sqrt2\,x\bar y)` and bounding
the cross term's valuation via a **parity/coprimality dichotomy** (their Proposition 4: `P(x)`
even iff `\sqrt2` divides `|x|^2`), checked by an exhaustive mod-8 case search. This is
*structurally* the exact shape (T4) needs — an inequality that turns local (per-generator)
valuation information into a global bound — but for a **sum of two terms under repeated
application of a fixed finite generating set**, not for a **sum over `\binom{|T|}{j}` subset-sums**
as our `e_j(T)` is. Our own identity **(iv)** (`E_T(-Y^2)=E_{\tilde T}(Y)E_{\tilde T}(-Y)`, i.e.
`e_j = \tilde e_j^2 + 2(-1)^j\sum_{i<j}(-1)^i\tilde e_i\tilde e_{2j-i}`) is *also* a sum of a square
term plus cross terms, and our worst-known family (viii) is measured, not derived, precisely at
the point where a cross-term cancellation (the "`Q`-law") needs controlling. KMM13's floor-function
technique — replace an exact but hard-to-track identity by a provably tight two-sided *inequality*
on valuations, verified by a finite mod-`2^r` computer search for the borderline cases — is a
genuinely different attack angle on **(T4)**: instead of trying to prove the `Q`-law exactly
(**T2**), one could ask whether a Lemma-5-style two-sided bound on `v(\tilde e_i\tilde e_{2j-i})`
in terms of `v(\tilde e_i)` (already known exactly, our (i)) suffices to prove the **upper** bound
`v_2(e_j(T))≤C` that (T4) asks for, *without* first proving the exact `Q`-law. This would be a
genuinely new proof strategy, not a citation.

### 3.2 (rank 2) — FGKM15's per-generator-unit-coprimality + canonical-form bookkeeping, attached to (T2)/(T4)

FGKM15 proves an **exact** valuation formula for a *product* of `m` generator-matrices (Theorem
6.3, proved by induction on `m`) by establishing, for each generator, that a small integer
combination of `\cos(aπ/n)`, `\sin(aπ/n)` is **coprime to the uniformizer** `α` (Lemma 6.1), then
propagating this coprimality through the induction using the identity
`v = sw+\alpha^{q_{a_2}}tw'` and showing `v` stays coprime to `α` at each step. This is a genuine
external instance of the methodology our brief's item 3 asks about (Coleman/Iwasawa-style
norm-coherence up the tower), realised very concretely: **a finite, checkable, per-step
coprimality lemma, chained multiplicatively through a canonical decomposition, yields an exact
valuation of the whole product.** Our own record polynomials are built from a **twisted product**
(our (ii): `E_T(X)=E_H(X)\cdot E_s(-X)/(E_W(X)E_s(X))`) — i.e. also a *ratio/product* of simpler
factors, each with an exactly known valuation (our (i), the ground-state law). The open step (the
`Q`-law, **T2**) is precisely the place where this product structure's cross-terms fail to have an
exact valuation yet. FGKM15's proof recipe — "isolate the generators whose factors are units
(Lemma 6.1's `n/\gcd(a,n)`-is-a-power-of-2 case), track everything else multiplicatively" —
suggests asking, for our twisted product (ii), which of the factors `e_{j-i}(H)` (already exactly
known by (i)) are **units** at the prime `𝔭` (i.e. `v=0`) versus genuinely contribute depth, and
whether the `Q`-law's cancellation of `2^{b+1}-4` digits can be reorganised as "the non-unit part
of a coprimality-tracked product," rather than as a Gaussian-binomial finite-difference identity.
This is a candidate re-formulation strategy for **(T2)**, and if it produced only an *upper* bound
rather than the exact law, it would directly serve **(T4)**.

### 3.3 (rank 3) — The unconditional index-1 range for `h^+(2^m)` (CDPR16 §2.4 / Miller 2014), attached to (T2)/(T3)

CDPR16's Theorem 2.8 (`[Λ:\log C]=h^+(m)`) combined with the **specific, quantitative** fact that
`h^+(2^k)=1` is **verified unconditionally for `k≤8` (`m≤256`)** and under GRH for `k=9` (`m=512`)
means that, in exactly the conductor range where our own computational evidence lives (`(K1)`
proved for `n≤32`, tested at `n=64,128`, refuted family at `n=64` and computed up to `h=512` in
(viii)), **every unit of `ℤ[ζ_{2^m}]^+` is provably (not just conjecturally) a product of the
canonical cyclotomic units `b_j`** — with **no missing index**, unconditionally. Our brief's own
item 3.3 already asks "are the unit factors in (viii) products of our `U_s`?" as an open question;
this row supplies a **concrete, citable, and — for `m≤256` — unconditional** "yes, with index
exactly 1" answer, removing the "is there some other unit we're missing" worry for any
`h=n/2≤128` case in our worked examples (all of our (viii) computations, `h≤512`, sit inside or
just at the edge of this unconditional/GRH range). This would not by itself prove the `Q`-law
(**T2**) or find a depth-3 witness (**T3**), but it **removes a genuine possible objection**
("the unit `\varepsilon` in `M(h):=v(e_{h/2-1}(T_h))\cdot(1-\zeta)^6/(4(1-i))` being a `𝔭`-adic
unit — is it *cyclotomic*, i.e. within our existing toolkit's reach?") with a citable, checked-range
guarantee rather than a conjecture, for every `h` we have actually computed.

---

## 4. EXECUTIVE SUMMARY (five lines, ranked)

1. **Nothing found overturns or duplicates any of (i)–(viii)** or `(K1)`/`(K1_p)` — no external
   paper states our keystone or its close relatives in this scan of lattice-crypto/STARK/quantum
   literature; the closest external analogue of our `v`-ladder is FGKM15's Theorem 4.1 (exact
   `𝔭`-adic denominator-exponent pattern in `ℤ[ζ_{2n}]`), and it is for a *different* object
   (products of rotation-generators, not subset-sum sums).
2. **Correct the brief on three points**: Bauch et al. is about multiquadratics, not 2-power
   cyclotomics; Schönhage–Strassen's ring is the integer ring `ℤ/(2^K+1)ℤ`, not the polynomial
   ring `ℤ[z]/(z^h+1)` (that's Nussbaumer, a different item); the "denominator exponent" of
   Kliuchnikov–Maslov–Mosca is measured w.r.t. `\sqrt2`, not literally `(1-\zeta_8)` (off by a
   factor of 2 in the natural normalisation).
3. **The single most transferable idea is KMM13's Lemma 5**: a two-sided, floor-function bound on
   the valuation of a sum via the valuations of its summands and an explicit cross-term
   correction, verified by a finite mod-`2^3` case search — structurally the shape an **upper**
   bound for **(T4)** needs, proved in a genuinely different 2-adic ring by a genuinely different
   (real quadratic-form) route.
4. **STARK/FRI confirms our programme's own premise from the outside**: BCIKS20's Johnson-radius
   correlated-agreement theorems are explicitly domain-**agnostic** (no smoothness used in the
   soundness bound itself — see its own L6), and HLP24's circle-STARK shows this transfers for
   free to a *different* smooth domain precisely *because* it needs no smoothness; a
   smoothness-**exploiting** result (ours) is exactly the kind that does *not* transfer, and none
   was found beyond Johnson anywhere in this scan.
5. **A concrete, checkable, unconditional fact worth banking**: `h^+(2^m)=1` for `m≤256`
   (Miller 2014, via CDPR16 §2.4), so at every conductor our own computations have reached, the
   `𝔭`-adic units appearing in our factorisations are provably products of the canonical
   cyclotomic units `b_j` with index exactly 1 — a citable answer to the brief's own item-3.3
   question, in the unconditional range.

---

## 5. "COULD NOT RETRIEVE" REGISTER

- **`web.eecs.umich.edu` (Chris Peikert's own site)** — TLS certificate verification failure
  (not a proxy 403/407; the site's own certificate chain failed `--cacert` verification even
  against the proxy's CA bundle). Affected: `logunit.pdf` (worked around via the Georgia Tech
  mirror, `sites.cc.gatech.edu`, successfully — see rows 3–5), `toolkit.pdf` ("A Toolkit for
  Ring-LWE Cryptography," LPR13) — **not** recovered via any mirror this session; the "canonical
  embedding is a scaled isometry" claim (row 2) rests on **WebSearch synthesis only**, cross-
  corroborated across two independent queries but **not a verbatim-quoted theorem**. Flagged
  **secondary** throughout.
- **`eprint.iacr.org` via `WebFetch`** — the direct WebFetch tool call to `eprint.iacr.org/2016/885`
  redirected to `iacr.org/you_have_been_blocked.txt` (a 301, apparently a bot-block on the fetch
  path); worked around by `curl`-downloading the PDF directly (succeeded, 552KB) but the CDW17
  **journal/ePrint text itself was not read this session** — only its authors' own conference
  slide deck (Oxford Spring School 2017) was read in full. The Stickelberger-ideal statements in
  §2/row 6 are tagged **secondary** for this reason, though slide-deck and paper are by the same
  authors and the slide content is consistent with the paper's own abstract (dblp/ePrint metadata
  cross-checked).
- **Giles–Selinger, "Exact synthesis of multiqubit Clifford+T circuits"** (arXiv:1212.0506) and
  **Ross–Selinger, "Optimal ancilla-free Clifford+T approximation of z-rotations"**
  (arXiv:1403.2975) — both **downloaded** as PDFs this session but **not read in full**; only
  WebSearch-synthesis-level statements (their own `sde`/reducibility lemmas, paraphrased) were
  obtained. Given the budget guidance to prioritise FGKM15/KMM13 (done in full) and the
  cyclotomic-unit material (done in full), these two were deliberately left at
  **abstract/review-only** depth. If a follow-up session has budget, `rs16.pdf`/`gs13.pdf` are
  already sitting in the scratchpad (`.../scratchpad/litrev/pdfs/`) ready for a primary read.
- **Kliuchnikov–Yard** (the brief's own "any later work" pointer after FGKM15) — **not searched
  at all** this session, purely a budget/priority call (FGKM15 was judged the higher-value single
  paper for the "closest external `v`-ladder analogue" question, and that judgement paid off).
- **Longa–Naehrig, "Speeding up the NTT..."** and the exact Kyber-spec splitting statement (row 1)
  — WebSearch-synthesis only; the primary PDFs were not fetched (judged low-value relative to the
  cyclotomic-unit and quantum-valuation material, per the brief's own priority ranking).
- **NTT-friendly-prime "maximal 2-adicity" claims** (row 9) — sourced from public engineering
  write-ups (RISC Zero, ChainSafe, RareSkills), not peer-reviewed papers; flagged as
  engineering-doc-level, not research-literature-level, evidence.
