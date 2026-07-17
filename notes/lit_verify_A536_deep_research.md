# Literature verification: A.5.3.6 load-bearing citations and κ-inputs

**Scope.** Verification/discovery only — no proofs. Tags: `[VERIFIED: source+thm]`, `[PLAUSIBLE: needs check]`, `[NOT FOUND]`.
**Date.** 2026-07-17. **Local context.** `submission_stark_prime_admissibility.md` Thm A.5.3.6 / MRSS / Thorner–Zaman.
**Dead ends (not re-walked).** Pierce/TTBW varying-field Chebotarev; sparse-resultant/Sombra heights; Baker–Munsch–Shparlinski sparse-moduli large sieve (roles reversed); Bilu–Hanrot–Voutier primitive divisors; equidistribution of prime factors across residue classes mod \(s\).

---

## Q1 — MRSS additive energy of multiplicative subgroups

### Source
Brendan Murphy, Misha Rudnev, Ilya Shkredov, Yuri Shteinikov,
*On the few products, many sums problem*,
arXiv:1712.00410; *J. Théor. Nombres Bordeaux* **31** (2019), no. 3, 573–602.
doi:10.5802/jtnb.1095.

**Numbering note.** arXiv HTML numbers the energy theorem as **Theorem 3** and the subgroup restatement as **Corollary 12**. The JTNB print uses **Theorem 1.4** / **Corollary 6.1**. The submission’s “Thm 3 / Cor. for subgroups” matches the arXiv numbering — **not a wrong-author / wrong-theorem error**.

### Exact statement `[VERIFIED: MRSS arXiv Thm 3 + Cor. 12]`

**Theorem 3 (arXiv).** Let \(A\subset\mathbb{R}\) and \(|AA|\leqslant M|A|\). Then
\[
\mathsf{E}(A)\ll M^{8/5}\,|A|^{49/20}\log^{1/5}|A|.
\]
*Same estimate with \(M=1\)* holds for a multiplicative subgroup \(\Gamma\subset\mathbb{F}_p^\times\) with
\[
|\Gamma|\le\sqrt{p}.
\]

**Corollary 12 (arXiv §6).** Let \(\Gamma\subseteq\mathbb{F}_p^\times\) be a multiplicative subgroup, \(|\Gamma|\leqslant\sqrt{p}\). Then
\[
\mathsf{E}(\Gamma)\ll|\Gamma|^{49/20}\log^{1/5}|\Gamma|.
\]

**Range.** The load-bearing hypothesis is **\(|\Gamma|\le\sqrt{p}\)** (equivalently \(O(\sqrt{p})\) in the abstract). It is **not** \(p^{2/3}\). The classical Heath–Brown–Konyagin / Konyagin bound \(\mathsf{E}(\Gamma)\ll|\Gamma|^{5/2}\) holds up to \(|\Gamma|\le p^{2/3}\) and is sharp of that order for \(|\Gamma|\asymp p^{2/3}\).

**Intermediate range (same paper, not our regime).** Theorem 5 / (6.4) in §6 gives a different bound for \(p^{1/2}\le|\Gamma|\le p^{2/3}\):
\[
\mathsf{E}(\Gamma)\ll\log^{1/4}|\Gamma|\cdot\max\Bigl\{\bigl(|\Gamma|^{104}/p^3\bigr)^{1/40},\,\bigl(|\Gamma|^{68}/p^5\bigr)^{1/24}\Bigr\}.
\]
At the TZ edge \(X=s^{12/5}\) one has \(s\le p^{5/12}<\sqrt{p}\), so only the \(\sqrt{p}\) corollary is used — **range check for A.5.3.6 passes**.

### Later improvements to \(49/20\) (2018–2026)
**`[NOT FOUND]`** for a published improvement of the exponent \(49/20\) in the regime \(|\Gamma|\le\sqrt{p}\).
Searches across Shkredov / Rudnev / Petridis / Warren / Roche-Newton lines turned up applications of MRSS and intermediate-range refinements, but no replacement of \(49/20\) by \(49/20-\delta\) for small subgroups. A tiny \(\delta>0\) would move the ladder (\(8.45=8+9/20\) becomes \(8+9/20-c\delta\)), but none is available.

### Citation hygiene vs submission
| Claim in draft | Verdict |
|---|---|
| MRSS \(E^+\ll s^{49/20}L^{1/5}\) for \(s\le\sqrt{p}\) | `[VERIFIED]` |
| “Thm 3 / Cor.” | `[VERIFIED]` (arXiv numbering); JTNB = Thm 1.4 / Cor. 6.1 |
| Use at \(X=s^{12/5}\) (so \(s\le p^{5/12}\)) | `[VERIFIED]` safely inside range |

**Changes our exponents?** No correction needed. No later \(\delta\) found.

---

## Q2 — Averaged subgroup energy / exponential sums over primes \(p\equiv1\pmod s\)

### Target
Any bound of the shape
\[
\sum_{\substack{p\in(X,2X]\\ p\equiv1\pmod s}} \bigl(E^+(\mu_s)-E^+_{\mathrm{forced}}\bigr)^k
\quad\text{or}\quad
\sum_p\Bigl|\sum_{x\in\mu_s}e^{2\pi i ax/p}\Bigr|^{2k}
\]
with \(s\) fixed (or slowly growing), averaging over the prime modulus / field, especially a **second-moment / variance** in \(p\).

### Search coverage
Shparlinski school phrases: “on average over primes”, double exponential sums, Gauss sums with subgroups on average, \(\gcd(2^n-1,\ldots)\) prime-divisor averages; authors Shparlinski, Garaev, Konyagin, Fouvry, Ostafe, Chang; plus Glibichuk energy averages over *multiplicative shifts* \(b\).

### Verdict `[NOT FOUND]`
No paper was found that averages additive energy (or nontrivial moments of subgroup exponential sums) of a **fixed-order** subgroup \(\mu_s\subset\mathbb{F}_p^\times\) **as \(p\) varies through primes \(p\equiv1\pmod s\)**.

**Nearest neighbours (wrong averaging variable — already logged in the draft):**
- Glibichuk / Rudnev–Shkredov–Roche-Newton–Solymosi / MRSS applications: averages of \(E^+(A,bA)\) over multiplicative shifts \(b\), not over \(p\).
- Pointwise Bourgain–Glibichuk–Konyagin exponential sums over small subgroups in a *fixed* \(\mathbb{F}_p\).
- Shparlinski distribution of subgroup elements in APs *modulo a fixed prime*.
- Baker–Munsch–Shparlinski energy-controlled sparse large sieve (arXiv:2103.12659): shape adjacent, **roles reversed** (sparse moduli, not sparse residue / fixed-order subgroup energy over \(p\equiv1(s)\)).

**Jackpot status.** A second-moment bound \(\sum_p\rho(p)^2\) with a \(\kappa<9/20\) saving over max·sum is **absent from the literature** as of this search. Confirm absence rather than free-associate: **Q2 remains open / missing input.**

**Changes our exponents?** If found, yes (the only plausible \(\kappa<9/20\) route besides Q3). Currently: no.

---

## Q3 — Level-set repulsion / “popular primes”

### Target
Bounds on \(\#\{p\le x:f\text{ has many roots mod }p\}\) beyond first-moment Chebyshev, for fixed integer sequences or polynomial families; large sieve + square sieve; Elsholtz–Technau-type; Erdős–Ko-style \(\sum_p\#\{n\le N:p\mid a_n\}^2\); anything giving a **power saving** over Chebyshev for primes dividing *many* members of a fixed multiset of \(s^{O(1)}\) integers of height \(2^{O(s)}\).

### Findings

**Classical first-moment / density (not a saving).**
- Chebotarev / Frobenius: density of primes for which a fixed polynomial has a root is \(|C|/|G|\). Gives first-moment size, not repulsion of high-multiplicity level sets for a *growing* family.
- Effective Chebotarev (Lagarias–Odlyzko; Thorner–Zaman ANT 2019): requires \(x\gg\mathrm{disc}^{O(1)}\); for our cyclotomic norms \(\log|\mathrm{disc}|\asymp s\log m\) this is \(\exp(\Omega(s))\), far past \(X=s^{O(1)}\). Already flagged as dead end in the draft.

**Square sieve / large sieve.**
- Classical square-sieve technology (Heath-Brown et al.) bounds integers that are powerful or that are values of polynomials with many prime factors of special shape — not directly “primes dividing many members of a fixed height-\(2^{O(s)}\) multiset of size \(s^{O(1)}\)”.
- Elsholtz–Technau and Elsholtz large-sieve work (additive decomposability of primes / multiplicatively defined sets) use large sieve + Gallagher larger sieve for *inverse Goldbach*-type problems — wrong shape for \(\sum_p\rho(p)^2\).

**Closest formal shape.**
Divisor-correlation / Titchmarsh-type sums \(\sum_p\#\{n\le N:p\mid a_n\}^2\) for *dense* sequences \(a_n\) (e.g. \(n\le x\)) are classical; for a **fixed finite** multiset of cardinality \(s^{O(1)}\) and height \(2^{O(s)}\), the literature does not supply a power saving over the trivial max·sum / Chebyshev packaging used in Thm A.5.3.6.

### Verdict
- Power saving over Chebyshev for our exact multiset shape: **`[NOT FOUND]`**.
- Adjacent tools exist but do not transfer at \(X=s^{12/5}\) with height \(2^{O(s)}\): **`[PLAUSIBLE: needs check]`** only as motivational analogies (square sieve on resultants; Kowalski elliptic sieve — draft already rejects transfer).

**Changes our exponents?** No citation found that moves \(8.45\) or \(\kappa=9/20\).

---

## Q4 — Torsion-point / cyclotomic gcd and Silverman / Ailon–Rudnick

### A. Subspace-theorem gcd theorems (the suspected cluster)

**`[VERIFIED: Bugeaud–Corvaja–Zannier]`**
Y. Bugeaud, P. Corvaja, U. Zannier,
*An upper bound for the G.C.D. of \(a^n-1\) and \(b^n-1\)*,
*Math. Z.* **243** (2003), no. 1, 79–84.
**Theorem.** Let \(a,b>1\) be multiplicatively independent integers, \(\varepsilon>0\). Then for all sufficiently large \(n\),
\[
\log\gcd(a^n-1,b^n-1)<\varepsilon\,n.
\]
Hypotheses: fixed \(a,b\); \(n\to\infty\). **Not** uniform over a family of sparse polynomials with exponents growing with the order.

**`[VERIFIED: Corvaja–Zannier S-unit form]`**
P. Corvaja, U. Zannier (and independently Hernández–Luca): for \(S\)-units \(u,v\),
\[
\log\gcd(u-1,v-1)\le\varepsilon\max\{\log|u|,\log|v|\}
\]
outside a thin exceptional set (Subspace Theorem).

**`[VERIFIED: Corvaja–Zannier 2013 — positive characteristic / subgroup equations]`**
P. Corvaja, U. Zannier,
*Greatest common divisors of \(u-1\), \(v-1\) in positive characteristic and rational points on curves over finite fields*,
*J. Eur. Math. Soc.* **15** (2013), 1927–1942.
Gives bounds on \(\sum\min\{v(1-u),v(1-v)\}\) on curves and, as a corollary, on \(\#\{(x,y)\in G\times G:P(x,y)=0\}\) for multiplicative subgroups \(G\). This is the paper later generalized by Konyagin–Shparlinski–Vyugin (arXiv:2005.05315). **It is about equations in subgroups over finite fields**, not about \(\gcd(f(\zeta),g(\zeta))\) in \(\mathbb{Z}\) for cyclotomic integers \(\zeta\).

**`[NOT FOUND]`** as a single theorem: a Subspace-Theorem bound
\[
\log\gcd\bigl(f(\zeta),g(\zeta)\bigr)=o(\mathrm{ord}(\zeta))
\]
**uniform** over all pairs of bounded-sparsity polynomials whose exponents may grow with the order of \(\zeta\). Closest number-field statements fix the polynomials (or fix \(a,b\)) and let the exponent \(n\) grow; uniformity in sparsity+exponents simultaneously is not what BCZ/CZ supply.

**Cyclotomic-sequence variant `[VERIFIED as adjacent]`.**
A. Bérczes, A. Ostafe, I. E. Shparlinski (and related JTNB work): cyclotomic generalizations \(\gcd(\Phi_m(a^n),\Phi_m(b^n))\); upper bounds of BCZ type under GRH for all \(m\). Still: fixed \(a,b\), varying \(n\) — not our \(\{N(\alpha_\tau)\}\) multiset.

### B. Silverman’s GCD conjecture
**`[VERIFIED: Silverman 2005]`**
J. H. Silverman,
*Generalized greatest common divisors, divisibility sequences, and Vojta’s conjecture for blowups*,
*Monatsh. Math.* **145** (2005), 333–350; arXiv:math/0407415.

Under Vojta’s conjecture applied to blowups, Silverman deduces statements of the shape
\[
\log\gcd(\alpha-1,\beta-1)\le\varepsilon\max\{|\alpha|,|\beta|\}
\]
(with controlled exceptional loci), and a general geometric divisibility-sequence conjecture (Conjecture 10 in later citations / Conjecture in §6 of the paper): for group schemes of dimension \(\ge2\) with Zariski-dense cyclic subgroup, the gcd of terms in the associated divisibility sequence is \(O_\varepsilon(H^\varepsilon)\).

**Which conjecture implies per-pair \(\log\gcd_{>X}^{(s)}=o(s)\) here?**
**`[PLAUSIBLE: needs check]`** — only after translating \(N_\tau=\lvert\mathrm{Res}(\Phi_s,P_\tau)\rvert\) into a height on a blowup of a torus / \(\mathbb{G}_m^k\) along a codimension-\(\ge2\) locus, uniformly in the 4-nomial family. Silverman’s \(\mathbb{G}_m^2\) special case recovers BCZ-type bounds for pairs \((\zeta^a,\zeta^b)\)-style \(S\)-unit configurations; it does **not** automatically give uniformity over all \(\tau,\tau'\) of height \(2^{O(s)}\) without additional work. So: Vojta\(\Rightarrow\)Silverman-GCD is the right *conditional* philosophy for a per-pair \(o(s)\) bar, but **no off-the-shelf theorem** closes Conjecture A.5.3\* below \(9/20\).

### C. Ailon–Rudnick
**`[VERIFIED: Ailon–Rudnick]`**
N. Ailon, Z. Rudnick,
*Torsion points on curves and common divisors of \(a^k-1\) and \(b^k-1\)*,
*Acta Arith.* **113** (2004), no. 1, 31–38.

**Statement.** If \(a,b\in\mathbb{C}[T]\) are multiplicatively independent, then
\[
\deg\gcd(a^n-1,b^n-1)\le C(a,b)\qquad\text{for all }n\ge1
\]
(bounded degree, stronger than the number-field \(\varepsilon n\)).

**Function-field contrast `[VERIFIED: Silverman 2004]`**
J. H. Silverman, *Common divisors of \(a^n-1\) and \(b^n-1\) over function fields*, *New York J. Math.* **10** (2004), 37–44; arXiv:math/0401356.
Over \(\mathbb{F}_q[T]\), for nonconstant monic \(a,b\), one has \(\deg\gcd(a^n-1,b^n-1)\ge cn\) for infinitely many \(n\) (even in fixed congruence classes mod \(q^k\)). So: **\(\mathbb{C}(t)\) bounded; \(\mathbb{F}_q(t)\) linear growth**. Effectivity of Ailon–Rudnick \(C(a,b)\): existence via torsion / Manin–Mumford methods; not an effective Subspace-Theorem constant in the BCZ sense.

**Changes our exponents?** No unconditional citation moves the per-pair \(o(s)\) bar. Conditional Vojta/Silverman is the right north star but not a theorem we can cite as proved.

---

## Q5 — Sparse polynomials’ roots in subgroups

### Canetti–Friedlander–Konyagin–Larsen–Lieman–Shparlinski
**`[VERIFIED: CFKLLS 2000, via Kelley’s quotation of Lemma 7]`**
R. Canetti, J. B. Friedlander, S. Konyagin, M. Larsen, D. Lieman, I. E. Shparlinski,
*On the statistical properties of Diffie–Hellman distributions*,
*Israel J. Math.* **120** (2000), 23–46.

**Lemma 7 (as quoted by Kelley arXiv:1602.00208, Thm 1.1).** For a \(t\)-nomial \(f(x)=\sum_{i=1}^t c_i x^{a_i}\in\mathbb{F}_q[x]\) with \(c_i\neq0\), writing \(R(f)=\#\{\text{distinct nonzero roots in }\mathbb{F}_q\}\),
\[
R(f)\le 2(q-1)^{1-1/(t-1)}D^{1/(t-1)}+O\bigl((q-1)^{1-2/(t-1)}D^{2/(t-1)}\bigr),
\]
where
\[
D(f)=\min_i\max_{j\neq i}\gcd(a_i-a_j,\,q-1).
\]

### Improvement
**`[VERIFIED: Kelley 2016]`**
Z. Kelley, *Roots of sparse polynomials over a finite field*, arXiv:1602.00208; *LMS J. Comput. Math.* **19** (2016).
Replaces \(D\) by the size \(C\) of the largest coset on which \(f\) vanishes completely:
\[
R(f)\le 2(q-1)^{1-1/(t-1)}C^{1/(t-1)},
\]
with an explicit arithmetic upper bound on \(C\) from the exponents.

### Roots *inside* a subgroup of order \(s\)
**`[PLAUSIBLE: standard specialization — needs page-check in KS book]`**
Konyagin–Shparlinski, *Character Sums with Exponential Functions and their Applications*, Cambridge 1999, and the Diffie–Hellman literature, treat the restriction of a \(t\)-nomial equation to a subgroup \(H\subset\mathbb{F}_p^\times\) of order \(s\mid(p-1)\) by the same Stepanov / resultant / coset method, yielding
\[
\#\{x\in H:f(x)=0\}\ll s^{1-1/(t-1)}\,D_H^{1/(t-1)},
\]
with \(D_H\) built from \(\gcd(a_i-a_j,s)\) (or the Kelley \(C\) relative to \(H\)).

**Degeneracy when \(s=2^v\) and exponents share powers of 2.**
If \(\gcd(a_i-a_j,s)\) is large for all pairs (e.g. all exponents divisible by a large power of \(2\)), then \(D\) or \(C\) can be as large as \(s\), and the bound becomes **trivial** (\(\ll s\)). The non-degeneracy condition is essential: the bound **does not automatically survive** for arbitrary 4-nomials on \(\mu_{2^v}\). Forced Lam–Leung relations are exactly the fully degenerate vanishing-on-coset cases.

**Changes our exponents?** Not directly for \(8.45\). Relevant to structure of forced vs accidental vanishing, not to the MRSS max·sum packaging.

---

## Q6 — Strömbergsson–Venkatesh and congruence-lattice second moments

### Primary source `[VERIFIED]`
Andreas Strömbergsson, Akshay Venkatesh,
*Small solutions to linear congruences and Hecke equidistribution*,
*Acta Arith.* **118** (2005), 41–78. doi:10.4064/aa118-1-4.

**Setting.** Odd primes \(p\); random systems of \(j\) linear congruences in \(n\) variables modulo \(p\) (i.e. random rank-\(j\) lattices / kernels in \(\mathbb{F}_p^n\)). Study the number of solutions in a box of side \(\asymp p^{j/n}\) (the Minkowski scale).

**What is averaged.** The Hecke orbit of lattices arising from kernels of random maps \(\mathbb{F}_p^n\to\mathbb{F}_p^j\), via equidistribution of Hecke points on \(\mathrm{SL}_n(\mathbb{Z})\backslash\mathrm{SL}_n(\mathbb{R})\).

**Second-moment / Poisson statement (Thm 2, paraphrase).** For fixed \(j\), compact \(\Omega\subset\mathbb{R}^n\), \(\varepsilon>0\), writing \(c_r=\mu(\{g\in\mathrm{SL}_n(\mathbb{Z})\backslash\mathrm{SL}_n(\mathbb{R}):|\mathbb{Z}^n g\cap\Omega|=r\})\),
\[
\#\{\text{systems with exactly \(r\) solutions in }p^{j/n}\Omega\}
= c_r\,p^{j(n-j)}\Bigl(1+O_{\Omega,r,\varepsilon}\bigl(p^{2\beta(j,n)/n^2+\varepsilon}\bigr)\Bigr).
\]
In particular, as \(p\to\infty\), a random system has exactly \(r\) small solutions with probability \(c_r\) (limit distribution; Poisson-type for suitable \(\Omega\)).

### Thin subfamilies of directions of exact order \(s\)
**`[NOT FOUND]`** for a follow-up that restricts the average to the thin set of direction vectors of multiplicative order exactly \(s\) (i.e. \(\varphi(s)\) out of \(p-1\) directions, or kernels cut out by \(\mu_s\)-constraints). SV averages over the **full** Grassmannian / Hecke orbit.

### Rogers-type mean values, 2015–2026 follow-ups `[VERIFIED as related, not thin]`
- Kelmer–Yu: second moment of Siegel transforms on symplectic lattices (IMRN).
- Ghosh–Kelmer–Yu: congruence second-moment formulae for inhomogeneous Oppenheim / Diophantine approximation.
- Alam–Ghosh–Han (arXiv:2111.00848): higher moment formulae for Siegel transforms on affine unimodular lattices and congruence quotients of \(\mathrm{SL}_d(\mathbb{R})\); functional CLTs.
- El-Baz–Marklof–Vinogradov: second moment on \(\mathrm{ASL}_2\).

These enlarge the **homogeneous-space** average (full congruence lattices), not the thin order-\(s\) direction subfamily relevant to \(\mu_s\).

**Changes our exponents?** No — wrong averaging measure for \(\rho(p)\).

---

## Q7 — Thorner–Zaman edge \(X=s^{12/5}\)

### Correct paper for the PNT-in-AP edge `[VERIFIED]`
Jesse Thorner, Asif Zaman,
*Refinements to the prime number theorem for arithmetic progressions*,
arXiv:2108.10878; *Math. Z.* (2023), doi:10.1007/s00209-023-03414-3.

**Not** the 2019 ANT Chebotarev paper (*A unified and improved Chebotarev density theorem*, *Algebra Number Theory* **13** (2019), 1039–1064). The draft correctly uses TZ 2019 for pointwise Chebotarev (out of range) and needs TZ 2021/2023 for the AP counting edge — **flag mild citation ambiguity**: when the draft says “Thorner–Zaman” for \(X\ge s^{12/5+\varepsilon}\), the precise reference is **arXiv:2108.10878**, not ANT 2019.

### Exact statement `[VERIFIED: TZ 2108.10878 Thm 1.1]`

**Theorem 1.1.** Let \(q\ge2\), \(\gcd(a,q)=1\), \(4\le h\le x\). Define
\[
\theta:=\begin{cases}32/37 & \text{if an exceptional zero }\beta_1\text{ exists},\\ 7/12 & \text{otherwise.}\end{cases}
\]
If \(\lambda h/\varphi(q)\ge x^{\theta+\varepsilon}\), then
\[
\sum_{\substack{x-h<p\le x\\ p\equiv a\pmod q}}\log p
=\frac{\lambda h}{\varphi(q)}\Bigl(1+O_\varepsilon\bigl(\exp(-c_1\tfrac{\log x}{\cdots})\bigr)\Bigr).
\]

**Powerful moduli (Cor. 3.1).** For \(q\) with small squarefree kernel \(d=\mathrm{rad}(q)\) (e.g. \(q=s=2^v\), \(d=2\)), Iwaniec’s zero-free region improves the **error-term quality**; when \(\beta_1\) is absent and \(h/\varphi(q)\ge x^{7/12+\varepsilon}\), one still has the main-term asymptotic (3.2).

### Derivation of \(12/5\) `[VERIFIED as derived convenience]`
For a dyadic window \(x\asymp X\), \(h\asymp X\), modulus \(q=s\), \(\varphi(s)\asymp s\), and \(\theta=7/12\) (no exceptional zero — automatic for large \(2\)-power moduli in the powerful regime):
\[
\frac{X}{s}\ge X^{7/12+\varepsilon}
\quad\Longleftrightarrow\quad
X^{5/12}\ge s^{1+o(1)}
\quad\Longleftrightarrow\quad
X\ge s^{12/5+\varepsilon}.
\]
So **\(12/5\) is not a theorem number in TZ**; it is the inverted \(\theta=7/12\) threshold. The draft’s use is **correct as a derived edge**.

### GRH `[VERIFIED]`
Under GRH for Dirichlet \(L\)-functions, \(\psi(x,\chi)=\delta_\chi x+O(\sqrt{x}\log^2(qx))\), so
\[
\pi(x;s,1)=\frac{\mathrm{li}(x)}{\varphi(s)}+O(\sqrt{x}\log(sx)).
\]
The main term dominates the error once \(x/\varphi(s)\gg\sqrt{x}\log(sx)\), i.e. \(x\gg s^2(\log s)^2\). Thus the edge drops to
\[
X\ge s^{2+\varepsilon}.
\]
(Explicit GRH forms: e.g. Bennett–Martin–O’Bryant–Rechnitzer; Platt–Trudgian-type explicit PNT-AP under GRH — same square-root barrier.)

**Changes our exponents?**
- Unconditional \(12/5\): **no amendment** — derivation checks out; at this edge \(s\le p^{5/12}<\sqrt{p}\), so MRSS applies.
- Mild citation cleanup: cite arXiv:2108.10878 (Math. Z. 2023) for the AP edge, reserve ANT 2019 for Chebotarev.
- Under GRH, hybrid A.5.2− would use \(X=s^{2+\varepsilon}\); then \(s^5/X=s^{3-\varepsilon}\) vs MRSS \(s^{49/20}=s^{2.45}\), so MRSS still wins near the GRH edge, and the max·sum exponent becomes \(8+9/20\) with a different packaging against \(X=s^2\) — **does not by itself beat \(\kappa=9/20\)**.

---

## Load-bearing flags for the recalibration commit

| Check | Result | Amend commit? |
|---|---|---|
| MRSS range \(s\le\sqrt{p}\) | `[VERIFIED]` correct; TZ edge \(s\le p^{5/12}\) safely inside | **No** |
| MRSS theorem number “Thm 3” | `[VERIFIED]` arXiv numbering; JTNB = 1.4 / Cor. 6.1 | Cosmetic only |
| TZ \(X=s^{12/5}\) | `[VERIFIED]` derived from \(\theta=7/12\) in arXiv:2108.10878 | **No** (optional: add exact arXiv ID) |
| Later \(49/20-\delta\) | `[NOT FOUND]` | **No** |
| Q2 averaged energy over \(p\) | `[NOT FOUND]` | — |
| Q3 popular-prime power saving | `[NOT FOUND]` for our multiset | — |

---

## Final table

| Q | Best source | Exact bound | Range / hypotheses | Confidence | Changes our exponents? |
|---|---|---|---|---|---|
| Q1 | MRSS arXiv:1712.00410 Thm 3 / Cor. 12 (JTNB: 1.4 / 6.1) | \(E(\Gamma)\ll\|\Gamma|^{49/20}\log^{1/5}\|\Gamma\|\) | \(\|\Gamma\|\le\sqrt{p}\) | `[VERIFIED]` | **No** (no \(\delta\) found) |
| Q1b | Same paper Thm 5 | Intermediate \(E\) bound | \(p^{1/2}\le\|\Gamma\|\le p^{2/3}\) | `[VERIFIED]` | No (outside TZ edge) |
| Q2 | — | Averaged \(E^+(\mu_s)\) or \(\sum_p\rho(p)^2\) over \(p\equiv1(s)\) | fixed \(s\), \(p\) varies | `[NOT FOUND]` | Would yes if found; **absent** |
| Q3 | — | Power saving on \(\#\{p:\rho(p)\text{ large}\}\) beyond Chebyshev | height \(2^{O(s)}\), \(\#=s^{O(1)}\) | `[NOT FOUND]` | Would yes if found; **absent** |
| Q4a | Bugeaud–Corvaja–Zannier, Math. Z. 2003 | \(\log\gcd(a^n-1,b^n-1)<\varepsilon n\) | fixed mult. indep. \(a,b\); large \(n\) | `[VERIFIED]` | No (not uniform in sparse family) |
| Q4b | Corvaja–Zannier, JEMS 2013 | Subgroup equation / \(u-1,v-1\) in char \(p\) | curves / \(G\times G\) | `[VERIFIED]` | No (wrong object) |
| Q4c | Silverman, Monatsh. Math. 2005 | Vojta \(\Rightarrow\) GCD bounds / Conj. on divisibility sequences | conditional on Vojta | `[VERIFIED]` | Conditional only; **no unconditional move of \(o(s)\)** |
| Q4d | Ailon–Rudnick, Acta Arith. 2004 | \(\deg\gcd(a^n-1,b^n-1)\le C(a,b)\) | \(a,b\in\mathbb{C}[T]\) mult. indep. | `[VERIFIED]` | No; fails over \(\mathbb{F}_q[T]\) (Silverman) |
| Q5 | CFKLLS Israel J. Math. 2000 Lem. 7; Kelley 2016 | \(R(f)\ll (q-1)^{1-1/(t-1)}D^{1/(t-1)}\) | \(D=\min_i\max_{j\neq i}\gcd(a_i-a_j,q-1)\); degeneracy kills bound if \(D\asymp q-1\) | `[VERIFIED]` (+ `[PLAUSIBLE]` for restriction to order-\(s\) subgroup) | No for \(8.45\); **degeneracy warning** for \(s=2^v\) |
| Q6 | Strömbergsson–Venkatesh, Acta Arith. 2005 Thm 2 | Limit law / 2nd moment for \# small solutions of random linear congruences | full Grassmannian / Hecke orbit mod \(p\) | `[VERIFIED]` | No; thin order-\(s\) subfamily `[NOT FOUND]` |
| Q6b | Kelmer–Yu; Alam–Ghosh–Han 2021+ | Rogers/Siegel 2nd+ moments on congruence lattices | full congruence quotients | `[VERIFIED]` | No (not thin) |
| Q7 | Thorner–Zaman arXiv:2108.10878 Thm 1.1 | PNT-AP for \(h/\varphi(q)\ge x^{7/12+\varepsilon}\) (\(\theta=7/12\)) | no exceptional zero; powerful moduli improve error | `[VERIFIED]` | **No** — \(12/5=(7/12)^{-1}\) derived edge is correct |
| Q7b | Classical GRH PNT-AP | asymptotic for \(x\gg q^2(\log q)^2\) | GRH | `[VERIFIED]` | Edge \(\to s^{2+\varepsilon}\); does **not** by itself beat \(\kappa=9/20\) |

---

## Bottom line for A.5.3.6

1. **MRSS range and \(49/20\)**: verified; TZ-edge application legal; no later improvement of the exponent found.
2. **TZ \(12/5\)**: verified as the inversion of Thorner–Zaman (arXiv:2108.10878) \(\theta=7/12\); cite that paper for the AP edge (not ANT 2019).
3. **Q2 / Q3**: both **`[NOT FOUND]`** — no literature \(\kappa<9/20\) input. The open problem stated in the draft is accurately open.
4. **Per-pair \(o(s)\)**: BCZ/Silverman/Ailon–Rudnick are the right family but **do not** supply a uniform unconditional theorem for the cyclotomic-norm multiset; no citation currently moves that bar.
5. **Recalibration commit:** no substantive amendment required for MRSS range or TZ \(12/5\). Optional hygiene: (i) add arXiv:2108.10878 explicitly next to \(12/5\); (ii) note JTNB numbering Thm 1.4 / Cor. 6.1 alongside arXiv Thm 3 / Cor. 12.
