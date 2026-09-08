# ITEM 1 — Is the keystone (K1)/(K1_p) already in the literature?

## Executive summary (ranked by what changes for us)

1. **(K1) and (K1_p) as we state them — nonvanishing of `e_j(T)`, the elementary symmetric
   function of a *single* index set `T` — are not a theorem anywhere found.** Every paper in
   this literature (Delvaux–Van Barel 2006/2008, Loukaki 2024, Caragea–Lee 2024/2025,
   Caragea–Lee–Malikiosis–Pfander 2025, Zhou 2025, Malavolta–Rosen 2026) studies **minors**
   `det F(I,J)` of the Fourier matrix — a *two*-index-set object (rows `I`, columns `J`) — not
   the elementary symmetric function of *one* index set. This is a real, structural gap between
   our object and theirs; do not expect a citation to close (T1) outright.
2. **Delvaux–Van Barel (DVB), obtained in full (KU Leuven TW470, Sept. 2006 — the arXiv-free
   preprint of LAA 429 (2008) 1587–1605), is the single closest sibling result.** Their Theorem
   10 gives the *exact* extremal rank-deficient-submatrix size (their "Hamming number"
   `H_{F_{p^m}}(d)`) at **every** prime power `p^m` and every column-count `d`, and the extremal
   examples are built **from unions of `p^k`-cosets** (their Lemma 8) — i.e. their "unless"
   clause for the worst case is exactly our crystal-shape guess. But it is a sharp bound on the
   *size* of a rank-deficient submatrix, not a full classification of which `(I,J)` are singular,
   and it says nothing about `e_j`.
3. **Chebotarev's theorem is stronger than the brief assumed at prime order**: it says *every*
   square submatrix of `F_p` (not just principal ones) is nonsingular (DVB Thm 5; Tao Lemma
   1.3, both primary-read and cross-consistent). At composite/non-squarefree order this fails
   already for 2×2 principal minors (Caragea–Lee, explicit witness `F_N(0,pm)` = all-ones for
   `N=p²m`) — consistent with, but not a proof of, our "cosets are the obstruction" picture.
4. **The best published coset-free/support inequality on `ℤ/p^m` is Meshulam 2003/2006**
   (arXiv:math/0312407, EJC 27 (2006) 63–67; obtained and read in full): for `d₁<d₂` consecutive
   divisors of `n` with `d₁≤|supp f|≤d₂`, `|supp f̂| ≥ (n/d₁d₂)(d₁+d₂-|supp f|)`. This is an
   exact, sharp (DVB's Theorem 10 realizes equality on it) generalization of Tao's prime bound
   to every finite abelian group, `ℤ/p^m` included — but it bounds *support sizes*, not
   individual `e_j`, and its hypothesis is "size stays off the divisor lattice," not "no
   antipodal pair" — not literally our coset-free condition.
5. Nothing found treats a **prime-power Chebotarev "unless"-clause for prime-power order** in
   the vanishing-coefficient/elementary-symmetric-function form we need; Loukaki 2024 is
   squarefree order `pq` only; Malavolta–Rosen 2026's hyperinvertibility theorem is prime order
   `q` only and explicitly does not extend (their own text flags that the finite-field analogue
   of hyperinvertibility is *false* in general — a genuine obstruction-shaped negative result to
   record). **Net: (T1) is still open; nothing here proves or disproves it, but items 2–4 give a
   sharp, ready-made vocabulary (Hamming numbers, Meshulam's divisor bound) for stating what a
   proof of (K1) would need to beat.**

---

## Results

### 1. Delvaux & Van Barel — the priority-1 target, OBTAINED AND READ IN FULL

**Citation.** Steven Delvaux, Marc Van Barel, *Rank-deficient submatrices of Fourier matrices*,
Report TW470, Department of Computer Science, K.U. Leuven, 28 September 2006 (6-page report
cover + 21-page manuscript). Published as: *Linear Algebra Appl.* **429** (2008) 1587–1605.
**Read status: primary, read in full** — but note this is the **2006 technical-report text**,
retrieved directly (`https://www.cs.kuleuven.be/publicaties/rapporten/tw/TW470.pdf`, found via
the KU Leuven CS department's TW-report archive after title-matching TW446–TW620); it is very
likely near-identical to the 2008 journal version (same title, abstract, authors, theorem
numbering through Thm 13) but we have not diffed it against the published pagination
1587–1605, so treat page/theorem-number citations as "TW470" rather than assuming they are
identical to the LAA offprint.

**What it actually proves (verbatim/close paraphrase, with theorem numbers):**

- **Theorem 1** (attributed to **Matolcsi & Szucs 1973**, not to Tao): for
  `F = F_{n_1}⊗...⊗F_{n_k}`, `n=n_1...n_k`, and any nonzero `v`, `H(Fv)·H(v) ≥ n` (`H` = Hamming
  weight). *Correction to the brief*: the generic (non-sharp) uncertainty principle for
  Kronecker products of Fourier matrices predates Tao by three decades; DVB cite Tao 2005 only
  for the *sharp* prime-order refinement.
- **Theorem 3** (Mitchell 1881, reproved): a generalized Vandermonde determinant factors as
  `det V = (Vandermonde)·S(x)`, `S` a symmetric polynomial (a Schur function), with an explicit
  formula (their eq. 8) for the *sum of the coefficients* of `S`.
- **Theorem 5 = Chebotarev's theorem, full strength**: *"Let `p` be a prime number. Then the
  Fourier matrix `F_p` does not contain any singular square submatrix."* — i.e. **every**
  `k×k` submatrix `F(I,J)` with `I,J⊂ℤ/p` (not just principal ones, and `I`/`J` need not even
  be equal or the same size in general) is nonsingular. Proved via Thm 3 + Lemma 9 (the
  necessary condition: a vanishing integer polynomial in `ω=ζ_p` must have its number-of-terms
  invariant divisible by `p`). DVB attribute the 1926 origin to Chebotarev via Frenkel [ref 4],
  crediting also Evans–Isaacs [ref 3] for an alternate proof.
- **Lemma 9**: for `n=p^m`, the minimal polynomial of `ζ_n` over `ℤ` is
  `1+ω^{p^{m-1}}+...+ω^{(p-1)p^{m-1}}`, hence *any* vanishing integer polynomial in `ω` must have
  its number of terms divisible by `p` (this is the necessary condition our team calls the
  "mod-`p` shadow" — DVB use it at **every** `m`, not just `m≤2`, but only to bound the *size*
  of rank-deficient submatrices, not to characterize all vanishing `e_j`).
- **Lemma 8**: the digit-reversing permutation `P_{p^m}` exhibits `P_{p^m}F_{p^m}P_{p^m}` as a
  `p^{m-k}×p^k` grid of rank-one blocks, for every `k=1,...,m-1` — i.e. every extremal
  rank-deficient submatrix is built by **collecting whole `p^k`-residue-class blocks**
  (cosets of the order-`p^{m-k}` subgroup). This is the direct coset-structure statement the
  brief asked about.
- **Theorem 10, the key exact result**: for `p^m` a prime power, `d∈{1,...,p^m}` with
  `cp^k ≤ d < (c+1)p^k`, `c∈{1,...,p-1}`, `k∈{0,...,m-1}`, define the Hamming number
  `H_{F_{p^m}}(d)` = the minimal number of rows one must delete so that the remaining
  `(p^m − |I|)×d` submatrix (any `d` columns) is guaranteed rank-deficient. Then, **exactly**:
  `H_{F_{p^m}}(d) = (p-c+1)·p^{m-k-1}`. The lower-bound (achievability) direction is Lemma 8's
  coset construction; the upper-bound (no smaller Hamming number is possible) direction is
  proved *by the same mod-`p`-divisibility mechanism as Theorem 5*, reduced to a classical
  Vandermonde argument on the assigned row-residues mod `p`.
- **Remark 11**: DVB explicitly identify Meshulam's 2003 preprint result (see §2 below) as the
  *general* form of their Theorem 10's sharpness statement — "these grid points must lie on or
  above the polyline through the divisor points" — and note Theorem 10 shows this polyline bound
  is *exactly attained* at every prime power `p^m`.
- **Theorem 13** (new, unpublished-elsewhere per the authors: *"which might be well-known,
  although we could not find a reference for it"*): `F_n` for `n` **odd** can be brought to real
  block-diagonal form `diag(C,S)` (cosine/sine blocks) by a unitary similarity built from Givens
  rotations pairing `k` with `n−k`.

**Ring/direction/regime.** Ring: `ℂ` (Fourier matrix entries), with the divisibility mechanism
(Lemma 9) living in `ℤ[ζ_{p^m}]`/its minimal polynomial. Direction: Theorem 10 is an **exact**
two-sided (achievability + sharp lower bound) result on submatrix size, not a valuation
statement in our `𝔭`-adic sense. Regime: **all** prime powers `p^m`, all `m` — this is not
restricted to `m≤2`.

**Does it cover `e_j(T)` or elementary symmetric functions of a subset of roots?** **No.**
The paper's object is `det F(I,J)` for a possibly-unequal row set `I` and column set `J` (a
minor), reduced via the Mitchell/Schur-function machinery (Thm 3) to a *different* symmetric
function (the sum-of-coefficients of a Schur polynomial `S(x)` built from *two* exponent
sequences), not to the elementary symmetric function `e_j` of *one* index set `T` (our
record-polynomial coefficient). The two objects are cousins (both come from the same
generalized-Vandermonde/Schur-function toolbox) but are not literally the same quantity, and
DVB never specialize to `e_j`.

**Relevance to (T1)–(T4), one sentence.** DVB does not contain (K1)/(K1_p), but it hands us
(i) an exact, all-`m` characterization of the *extremal* coset-built rank-deficient
Fourier-submatrix at every prime power (a template for what a sharp "unless" clause looks like),
and (ii) the identical mod-`p`-divisibility necessary condition our own team already found and
already knows is insufficient above `m=2` — so DVB independently confirms, via a different
route, that this necessary condition alone cannot give (K1_p) for `m≥3`.

---

### 2. Meshulam, *An uncertainty inequality for finite abelian groups* — OBTAINED, READ IN FULL

**Citation.** Roy Meshulam, arXiv:math/0312407 (submitted 22 Dec 2003); published *European J.
Combin.* **27** (2006) 63–67. (Brief's "Meshulam 2006" is the journal date; DVB and Tao both
cite the 2003 preprint — both dates are correct, referring to different stages.)

**Statement (verbatim from the paper).** *Theorem 1.2*: Let `G` be a finite abelian group of
order `n`. For `1≤k≤n` let `d₁(n,k)` = largest divisor of `n` that is `≤k`, `d₂(n,k)` = smallest
divisor of `n` that is `≥k`. If `f∈L(G)`, `f≠0`, `|supp(f)|=k`, then
`|supp(f̂)| ≥ (n/(d₁d₂))·(d₁+d₂−k)`.

**Hypotheses.** `G` any finite abelian group; no coset-free/antipodal-free condition — the
hypothesis is purely on the *cardinality* `k=|supp f|` relative to the divisor lattice of `n`.
Proved by induction on `|G|` via a subgroup/quotient-group recursive inequality (Prop. 1.3) plus
an algebraic submultiplicativity lemma (Prop. 1.4), bottoming out at Tao's Thm 1.1 for prime
order.

**Ring + direction.** Statement is about `ℂ`-valued functions on `G`; it is an **exact, sharp**
lower bound on `|supp f̂|` (equality is attained, per DVB Remark 11, by exactly the coset-block
constructions of DVB's Lemma 8 at `n=p^m`).

**Regime.** All finite abelian `G`, in particular **all `ℤ/p^m`, all `m`** — this is a genuine,
already-published, sharp uncertainty inequality at prime-power order. It is (to our knowledge
after this search) *the* best general support inequality on `ℤ/p^m`.

**Coset-free case?** Not directly — Meshulam's hypothesis is "support size avoids being *small
relative to* a divisor," which is related to but not identical with "no antipodal pair / no full
`μ_p`-coset." A set `T` can be fold-injective (no antipodal pair) while `|T|` sits anywhere
relative to the divisor lattice of `n=2^m`, so Meshulam's bound applies to fold-injective `T` but
is not calibrated to the coset-free hypothesis specifically, and it bounds `|supp f̂|` (a count),
not whether a *specific* `e_j` vanishes.

**Read status.** Primary, read in full (both the arXiv text and cross-checked against Tao's own
paper, which credits Meshulam by name for extending Thm 1.1, and against DVB's citation of it).

**Relevance to (T1)–(T4).** Gives the sharp general-`ℤ/p^m` uncertainty inequality that (T4)-style
work should benchmark against, but does not bound or determine `v_2(e_j(T))` and does not prove
or contradict (K1_p).

---

### 3. Tao, *An uncertainty principle for cyclic groups of prime order* — OBTAINED, READ IN FULL

**Citation.** Terence Tao, arXiv:math/0308286 (v6, 22 Jul 2004), *Math. Res. Lett.* **12** (2005)
121–127.

**Statement (verbatim).** *Theorem 1.1*: Let `p` be prime. If `f:ℤ/pℤ→ℂ` is nonzero, then
`|supp(f)|+|supp(f̂)| ≥ p+1`, and this is sharp (converse: any `A,B` with `|A|+|B|≥p+1` are
realized as `supp(f),supp(f̂)` for some `f`).

**Key supporting result — Lemma 1.3, the general Chebotarev statement**: for `p` prime,
`1≤n≤p`, and **any** `n` distinct `x_j∈ℤ/pℤ` and `n` distinct `ξ_k∈ℤ/pℤ`, the matrix
`(e^{2πi x_jξ_k/p})` has nonzero determinant — i.e. *every* (not just principal) square submatrix
of `F_p` is nonsingular. Tao attributes the 1926 origin to Chebotarev, with alternate proofs by
Rešetnyak, **Dieudonné 1970** ("Une propriété des racines de l'unité", *Rev. Un. Mat. Argentina*
25 (1970/71), 1-3 — full citation now confirmed), Newman, **"Evans and Stark" 1977** (see
correction below), Frenkel, and Goldstein–Guralnick–Isaacs.

**Correction to the brief / to Tao's own reference list.** Tao's bibliography item [9] reads
*"R.J. Evans, I.M. **Stark**, ... Proc. Amer. Math. Soc. **58** (**1977**), 51-54"* — this
mis-names the co-author. The correct citation, confirmed by an independent primary source (the
paper itself, hosted at the first author's UCSD page, and by Semantic Scholar), is **R.J. Evans
and I.M. Isaacs**, *Generalized Vandermonde determinants and roots of unity of prime order*,
*Proc. Amer. Math. Soc.* **58** (**1976**) 51–54 — "Isaacs" not "Stark", and 1976 not 1977 (volume
58 of Proc. AMS was published in 1976). Our own brief's citation ("Evans–Isaacs 1976") is
therefore *correct*, and Tao's paper (not our brief) has the error — worth flagging since future
searches for "Evans–Stark" will fail. **Read status for Evans–Isaacs itself: second-hand** (a
direct fetch of the PDF at `mathweb.ucsd.edu/~revans/Vandermonde.pdf` returned a transient
503 during this session; its content is known only via Tao's and DVB's citations plus
Semantic Scholar's abstract, which states it proves a root-of-unity-basis theorem for **prime**
order only — no prime-power statement is indicated anywhere we could find).

**Prime-power remark in Tao's own paper.** Tao explicitly discusses extending beyond prime order:
*"Based on this result for groups of prime order, it seems natural to conjecture that one can
improve (1) substantially for all finite abelian groups G, provided that the cardinality of
|supp(f)| and |supp(f̂)| stays well away from any factor of |G|"* — and reports (by private
communication) that **Meshulam** already had, at the time, an iterated bound
`p^j|supp(f)| + p^{n-j-1}|supp(f̂)| ≥ p^n+p^{n-1}` for `(ℤ/p)^n` (a different group shape than
`ℤ/p^m`, but the same divisor-lattice idea that became Meshulam's 2006 paper, §2 above). Tao
does **not** claim or attempt a coset-free/antipodal-free statement.

**Ring + direction.** `ℂ`; Theorem 1.1 and Lemma 1.3 are exact, sharp results, not divisibility
bounds.

**Relevance to (T1)–(T4).** Confirms (again) the strong form of Chebotarev at prime order (every
minor, not just principal); explicitly flags that the generalization program to composite/
prime-power order was already anticipated in 2003-04 and its first concrete instance (Meshulam)
is exactly item 2 above. No prime-power `e_j`/coset-free statement.

---

### 4. Murty & Whang, *The uncertainty principle and a generalization of a theorem of Tao*

**Citation.** M. Ram Murty, Junho Peter Whang, *Linear Algebra Appl.* **437** (2012) 214–220.
**Read status: abstract/secondary only** — ScienceDirect blocked full text (403) and no free
preprint was located on arXiv or on Murty's Queen's University page in this session (the
homepage listing page itself 404'd after a redirect; not re-attempted further to stay within
budget). What is confirmed (via the ScienceDirect abstract and independent search-engine
snippets, cross-checked twice): the paper uses representation theory of the unitary group and
Weyl's character formula to generalize Tao's sharp prime-order inequality to **arbitrary finite
cyclic groups** `ℤ/nℤ` (this would include `ℤ/p^m` as a special case), via a different proof
technique than Meshulam's induction. **We could not verify the exact inequality it proves**, nor
whether it matches, sharpens, or is subsumed by Meshulam's 2006 bound — this needs a proper
read before being relied on. Flagged as **unverified pending full-text access**.

---

### 5. Loukaki, *Chebotarev's theorem for groups of order `pq` and an uncertainty principle*

**Citation.** Maria Loukaki, arXiv:2412.08600 (v4 read via arXiv HTML). Confirms the brief's
attribution is correct.

**Statement (verbatim, Theorem B / Corollary 2).** Let `n=pr`, `p,r` distinct **odd** primes,
`p` a primitive root mod `r` (i.e. `p` generates `(ℤ/rℤ)^×`) and `p` larger than an explicit
constant `Γ_r` depending on `r`. If `I,J⊆ℤ_n` with `|I∩(a+rℤ)|=|J∩(a+rℤ)|` for every residue
class `a mod r`... [i.e. `I,J` meet every coset of the order-`p` subgroup in equal numbers] then
the submatrix `(ζ_n^{ij})_{i∈I,j∈J}` has nonzero determinant. **Corollary 2**: under the same
hypotheses on `p,r`, every **principal** submatrix of `(ζ_n^{ij})` has nonzero determinant.
Special case **Theorem A**, `n=2p`: same statement with `r=2` (no largeness condition needed).

**Application — uncertainty principle (Propositions 1–2)**: for `n=2p` (Prop 1),
`|supp(f)∩G_i|+|supp(f̂)∩Ĝ_i|≥p+1` for at least one `i∈{0,1}` (`G_i` = the two cosets of the
order-2 subgroup); similarly for `n=pr` with at least one `i∈{0,...,r-1}` (Prop 2).

**Hypotheses/regime.** Order `n=pr`, **squarefree**, `p` large relative to `r` and primitive
mod `r`. **Explicitly not prime-power**: `p^m` is excluded by construction (the two primes `p,r`
must be distinct). No remark found extending to `p^m`.

**Ring + direction.** `ℂ`/`ℤ[ζ_n]`; exact nonvanishing statement, not a valuation bound.

**Read status.** Primary, read in full (HTML).

**Relevance to (T1)–(T4).** Confirms the brief's characterization exactly; irrelevant to
prime-power order by its own hypotheses; the "coset-balance" hypothesis (`I,J` meet each coset
equally) is structurally close in *spirit* to our fold-injective/one-per-coset condition but is
about balance across cosets of `I` vs `J` jointly, not about a single set avoiding cosets.

---

### 6. Caragea & Lee, *On the principal minors of Fourier matrices* — CORRECTS A MISATTRIBUTION

**Citation.** Andrei Caragea, Dae Gwan Lee, arXiv:2409.09793 (v2 read via HTML). **This is NOT
Loukaki's paper** — the brief's item list does not conflate them, but a naive search easily
would; flagging explicitly since arXiv IDs 2409.09793 and 2412.08600 are close and both concern
"Chebotarev for principal minors."

**Statement (verbatim/paraphrase, Theorem 1.1).** For `N≥2` squarefree: all `2×2` principal
minors of `F_N` are nonzero iff `N` is squarefree; for `N>4` squarefree: all `3×3` principal
minors are nonzero iff `N` is squarefree. For `N` **not** squarefree (`N≥4`): there exists a
vanishing `2×2` principal minor; explicit witness given for `N=p²m` (a prime-power-containing
`N`): `F_N(0,pm)` is the all-ones `2×2` matrix (manifestly singular) — **this is the concrete
"coset" witness at composite/prime-power order**: `0` and `pm` differ by a multiple of `N/p`,
i.e. lie in the same coset of the order-`p` subgroup, exactly the shape of obstruction our (K1_p)
already conjectures is excluded by the one-per-coset hypothesis. `N=4` is a special edge case:
2×2 minors vanish, but all 3×3 principal minors remain nonsingular.

**Ring + direction.** `ℂ`; exact (iff) statement for `2×2`,`3×3`; a conjecture (squarefree ⟹ all
principal minors nonzero) is left open for larger minors.

**Read status.** Primary, read in full (HTML). A companion/extension paper by the same
first two authors plus Malikiosis and Pfander, arXiv:2505.24326, *Principal minors of Fourier
matrices of square-free order* (abstract-only read), proves more for squarefree order and
explicitly states "we will discuss the case of composites containing squares [i.e. prime-power
containing] in a subsequent publication" — **so as of this search, no published sequel treating
prime-power order principal minors was found**; searched arXiv listings and citation trails,
none located.

**Relevance to (T1)–(T4).** The `N=p²m` witness independently corroborates (does not prove) our
picture that coset-coincidence is exactly the failure mode; it is a 2-element illustration, not
a structural theorem about `e_j` or about `p^m` specifically (their `N=p²m` need not itself be a
prime power).

---

### 7. Zhou, *Principal Non-singularity of Fourier Matrices on `ℤ_p×ℤ_q` and `ℤ_2^k×ℤ_q`*

**Citation.** Weiqi Zhou, arXiv:2505.01189 (abstract fetched; full theorem text not
independently verified against a second source — **treat as unverified/abstract-only**).

**Statement (per abstract).** (i) All principal minors of `F_p⊗F_q` are nonvanishing for
distinct odd primes `p,q` with `q` large enough and generating `(ℤ/pℤ)^×`; (ii) the Fourier
matrix on `ℤ_2^k×ℤ_q` is principally non-singular up to permutation, for odd prime `q` and
`k=1,2,3` (identity permutation suffices for `k=1`).

**Regime.** `ℤ_2^k×ℤ_q` — this is **elementary abelian `2^k`**, i.e. `(ℤ/2)^k`, **not** the
cyclic group `ℤ/2^k`. This is an important distinction: it is prime-power *order* `2^k` but a
different **group** than our `ℤ/2^m` (cyclic). Does not bear on (K1) as stated, which is
specifically about the cyclic group `ℤ/2^m`.

**Read status.** Abstract only (WebFetch summary of the arXiv abstract page); not independently
corroborated. Flag for a follow-up read if this line is pursued further.

**Relevance to (T1)–(T4).** Low — wrong group (elementary abelian, not cyclic `ℤ/2^m`) even
though the order `2^k` matches superficially.

---

### 8. Malavolta & Rosen, *Uncertainty Principles for the Number Theoretic Transform*

**Citation.** Giulio Malavolta, Alon Rosen, arXiv:2606.08662 (abstract + partial HTML read).
Confirms brief's description.

**Statement (partial, from HTML fetch — flagged as not independently cross-checked against a
second full-text source, so treat individual formulas as unverified beyond the abstract-level
claims).** Additive uncertainty principle for `γ∈𝔽_p^*` of order `q` (`q` **prime**), for all but
finitely many primes `p≡1 (mod q)`: `|supp(v)|+|supp(ℱv)|≥q+1` (the Tao-style sharp bound,
transported to the NTT-over-`𝔽_p` setting rather than `ℂ`). A hyperinvertibility lemma
(equivalence: "every square submatrix nonsingular over `𝔽_p`" ⟺ the support inequality) is used
to derive a black-box identity test for sparse exponential polynomials.

**Prime-power order.** **Explicitly absent** — every stated theorem requires `q` prime; no
prime-power `q=r^m` variant or remark was found in the fetched material.

**A genuinely useful negative-result fragment** (found via search, not yet independently
verified in the paper's own text — **second-hand**, flag accordingly): the paper is reported to
note that hyperinvertibility does **not** automatically transfer from `ℂ` to finite fields — "it
was shown by Zhang that ... there exists a Fourier matrix with a singular submatrix" over a
finite field even where the complex analogue would be nonsingular. If accurate, this is a
genuine obstruction-shaped fact (a *negative* result: the finite-field descent step our own
programme also needs, separately from (K1), is known to be delicate in general) — but we could
not pin an exact citation/theorem number for "Zhang" in the time budget; **recommend a follow-up
targeted fetch of the full HTML/PDF of 2606.08662 before citing this claim**.

**Read status.** Abstract-level primary + one partial-HTML fetch; not a full read. Direction:
the support inequality is exact/sharp at prime order; no valuation-direction claims found.

**Relevance to (T1)–(T4).** Confirms the brief's characterization: prime order only, no
prime-power predecessor or follow-up located in this search.

---

## Items 3–5 of the item-1 list (lacunary polynomials, BCH/coding phrasing) — negative result

Searched: "lacunary polynomials with roots of unity" + vanishing coefficients, "Newman integral
matrices" (Newman's own contribution here turned out, per Tao's reference list, to be *On a
theorem of Cebotarev*, Linear and Multilinear Algebra 3 (1975/76) 259–262 — a proof of the
prime-order Chebotarev theorem, not a book called "integral matrices" as the brief guessed;
**correction**: we could not confirm a Newman work specifically titled/framed as "integral
matrices" bearing on this question — the brief's memory of "Newman's integral matrices" appears
to conflate with M. Newman's Chebotarev paper), "coefficients of ∏(x−ζ^t)" gaps, Turán/Bombieri
nonzero-coefficient counts for unit-circle-root polynomials, "BCH bound at length 2^m",
"singular Vandermonde/Fourier minors over μ_{2^m}" (2024-2026 arXiv, Google): **no paper was
found stating a prime-power analogue of Chebotarev in vanishing-coefficient or BCH-bound
language.** The BCH-bound / cyclic-code literature uses cyclotomic cosets extensively for
*minimum distance* bounds (a different, weaker, one-directional statement: a bound on the
number of *consecutive* zero coefficients, not on whether a *specific* coefficient indexed by an
arbitrary fold-injective set vanishes), and nothing found ties this directly to `(K1_p)`. This is
a negative result: we searched arXiv (2020s), Google Scholar-style web search, and the coding
theory course/survey pages turned up by search, using the query terms listed in the brief
verbatim plus obvious variants, across roughly 6 distinct queries, and found nothing on point.

---

## COULD NOT RETRIEVE

- **Evans & Isaacs 1976** full text (`mathweb.ucsd.edu/~revans/Vandermonde.pdf`): fetch returned
  HTTP 503 (transient server error) on the one attempt made in this session. Tried: direct
  WebFetch of the known-correct URL (found via web search) once; did not retry further to stay
  within budget. Its content is known only second-hand via Tao's and DVB's citations plus a
  Semantic Scholar abstract snippet.
- **Murty & Whang 2012**, full text: ScienceDirect returned HTTP 403; no arXiv preprint located
  under a correctly-guessed identifier (one guess, arXiv:1206.0359, was a *completely unrelated*
  paper on autonomous-vehicle cruise control — flagging this explicitly as a wrong-ID trap for
  any future search); Murty's Queen's University homepage listing page 404'd after a redirect.
  Tried: ScienceDirect abstract page, one wrong-guess arXiv ID, one homepage-listing fetch (two
  redirects). Only the abstract-level description is available.
- **The 2008 LAA-published version of Delvaux–Van Barel**, to diff against the 2006 TW470 text:
  ScienceDirect abstract page loaded but full text is paywalled (403 on deeper content); the
  `core.ac.uk`/`fileserver-az.core.ac.uk` mirror redirected and then 404'd. We instead obtained
  the identically-titled 2006 KU Leuven technical report (TW470) directly and read it in full;
  we did not verify it is byte-identical to the 1587–1605 journal pagination.
  Tried: ScienceDirect landing page, `core.ac.uk` PDF link (redirected to
  `fileserver-az.core.ac.uk`, then 404), a `lirias.kuleuven.be` search (403 on one candidate
  page), and finally the successful route via the KU Leuven CS department's own TW-report
  archive (`cs.kuleuven.be/publicaties/rapporten/tw/TW470.pdf`), located by enumerating report
  numbers TW446–TW620 and grepping titles for "Fourier".
- **Malavolta–Rosen full PDF/complete HTML** (arXiv:2606.08662): only the abstract page and one
  partial HTML fetch were obtained; the "Zhang" finite-field-hyperinvertibility-fails claim and
  the exact statement/number of Lemma 3.2/3.4 given above should be re-verified against a full
  read before being relied on in the main proof programme.
- **Zhou arXiv:2505.01189** full text: only the abstract was retrieved; theorem numbers/exact
  hypotheses for the `ℤ_2^k×ℤ_q` result are unverified.
- **"Newman's integral matrices"** as named in the brief: not located as a distinct work; the
  only Newman citation found in this literature (via Tao's bibliography) is M. Newman, *On a
  theorem of Cebotarev*, Linear and Multilinear Algebra 3 (1975/76), 259–262, which is a
  Chebotarev-theorem proof, not a treatise on integral matrices per se. Flag as a likely
  misremembering in the brief; we did not find the intended source.
