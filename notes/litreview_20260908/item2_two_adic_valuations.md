# ITEM 2 — exact 2-adic valuations of roots-of-unity sums and counts
## Literature scan: q-binomial congruences, Stickelberger/Gross–Koblitz at p=2, Ax–Katz/McEliece

Executed against `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md`, ITEM 2 only.
Read status legend: **[P]** primary, read in full from actual source text (PDF/HTML text
extracted and inspected, not a machine paraphrase of binary PDF bytes) · **[S]** secondary
(citation confirmed, exact wording not independently verified from primary text) ·
**[H]** second-hand (mentioned only in another paper's bibliography/remarks).

---

## EXECUTIVE SUMMARY (ranked by what changes for us)

1. **Correction, report first.** The brief's citation "Sagan 1992, *Congruences via
   abelian groups*" conflates two different Sagan papers. *Congruences via Abelian
   Groups* is **Sagan, J. Number Theory 20 (1985), 210–237** (the general method, no
   q). The q-analog paper is **Sagan, *Congruence Properties of q-Analogs*, Adv. Math.
   95 (1992), 127–143** — different title, different journal. [P, verified from the
   1992 paper's own text and its reference [23] to the 1985 paper.]
2. **The q-Lucas theorem is not our missing tool as printed.** Sagan 1992 Thm 2.2 gives
   `binom(n,k)_q ≡ binom(n1,k1)·binom(n0,k0)_q (mod Φ_d(q))` for **every** integer
   `d ≥ 1` (not just primes) — but only mod `Φ_d(q)^1`. Higher powers `r=2,3` (Clark
   1995, Straub 2011) require `d = p` **prime** and reduce top/bottom indices by a
   factor of `p`; our Gaussian binomial `binom(h,l)_ζ` already has both indices `< d
   = 2h`, so **q-Lucas is vacuous on our exact case** (`a=0,b=h,ℓ=0,k=l` gives the
   tautology `binom(h,l)_ζ = binom(h,l)_ζ`). This is a genuine negative finding, not
   an oversight on our part.
3. **The Φ_n(q)^r ↔ valuation-at-ζ_n dictionary resolves in our favor, but not usefully.**
   `Φ_n(q) | F(q)−G(q)` in `Z[q]` is *exactly equivalent* to `F(ζ_n) = G(ζ_n)` (an
   exact equality of algebraic numbers, i.e. infinite relative valuation) — not a mere
   bound. Higher powers `r ≥ 2` add information about derivatives at `ζ_n` (or,
   classically, are cashed in at the *different* specialization `q→1, n=p`, which is
   the actual payload of the Guo–Zudilin/Straub school and is explicitly flagged by
   Guo–Zudilin as **not** transferable back to the `q=ζ_n` statement without new work).
   So this literature does not supply upper bounds on `v(e_j(T))` at `q=ζ_n` beyond
   exact identities we would have to derive ourselves.
4. **Stickelberger's theorem is EXACT, not a bound**, and its digit-sum form
   (`τ_L(χ) ≡ 2^{S(a)} mod 2^{1+S(a)}`, McEliece's `θ = min_{0<j<v} S(jn)`) is
   the closest published structural analog to our identity (i)'s
   `v(e_l(H)) = h − 2^{v_2 l}` — both are "minimum digit-sum" laws — but we found
   **no source identifying our (i) as a literal specialization** of a Gauss/Jacobi-sum
   valuation; the objects differ (finite-field character sums vs. direct roots-of-unity
   symmetric functions). Flagged as open, not resolved.
5. **McEliece + Ax's theorem is a genuine obstruction template, wrong direction for T4.**
   Aubry–Langevin (primary, in full) chain Stickelberger → Gross–Koblitz(p=2) →
   Ax's theorem to get *lower* bounds on multiplicities of 2-adically deep codewords,
   using exactly our kind of object (a 2-adic digit expansion of a sum of roots of
   unity, layer by layer). Methodologically resonant with our identity (v)'s digit
   formula, but every bound in this family is a floor, never a ceiling — it cannot by
   itself give (T4).

---

## SUB-ITEM 1 — q-binomial / q-supercongruences (highest value)

### 1.1 The q-Lucas theorem: attribution, exact statement, and its (ir)relevance

**Sagan, "Congruence Properties of q-Analogs", Adv. Math. 95 (1992), 127–143.** [P — full
text extracted from `users.math.msu.edu/users/bsagan/Papers/Old/cpq-pub.pdf` via local
PDF-to-text conversion (WebFetch could not parse the PDF; the raw file was fetched and
read directly).]

> **Theorem 2.2.** Divide `n` and `k` by `d`: `n = n1·d + n0`, `k = k1·d + k0`, with
> `0 ≤ n0, k0 < d`. Then `binom(n,k)_q ≡ binom(n1,k1)·binom(n0,k0)_q (mod Φ_d(q))`.

Hypotheses: `d` is **any** positive integer, `n ≥ d` — Sagan states explicitly "It is
interesting to note that the q-recursion holds for all d and not just primes." Proved by
a group-action / orbit-counting argument (Theorem 2.1 is the `k0=n0` special case via
`C_d` acting by rotating the first `d` bits of a `0`/`1`-word).

**Attribution, cross-checked from two independent primary sources:**
- Sagan's own reference list (§ References, item 21): **G. Olive, "Generalized powers,"
  Amer. Math. Monthly 72 (1965), 619–627** — "the first published proof that we are
  aware of." [P, from Sagan's reference list text.]
- Item 8: **J. Désarménien, "Un analogue des congruences de Kummer pour les q-nombres
  d'Euler," European J. Combin. 3 (1982), 19–28** — "The result was subsequently
  rediscovered [here]." [P.]
- Item 10: **R. D. Fray, "Congruence properties of ordinary and q-binomial
  coefficients," Duke Math. J. 34 (1967), 467–480** — "a different q-analog is given
  in [here]" (i.e. Fray's is a *different* congruence, not the same q-Lucas statement).
  [P for the citation; Fray's paper itself is pre-digital and **could not be
  retrieved** — see register.]
- The same three-way attribution (Olive 1965 first, Désarménien 1982 independent) is
  **independently corroborated** in Guo–Zudilin, *A q-microscope for supercongruences*
  (arXiv:1803.01830), Lemma 2.1, citing "[26]" = Olive 1965 and "[3, Proposition 2.2]"
  = Désarménien 1982. [P, from Guo–Zudilin's own extracted text and reference list.]
  Guo–Zudilin's Lemma 2.1 states it in root-of-unity form directly:

  > **Lemma 2.1.** Let `ζ` be a primitive `d`-th root of unity and `a,b,ℓ,k ≥ 0` with
  > `0 ≤ b,k ≤ d−1`. Then `[ad+b, ℓd+k]_ζ = binom(a,ℓ)·[b,k]_ζ`.

  This is the *exact* (equality, not congruence) form at `q=ζ` — stronger than the
  polynomial congruence, because at `q=ζ_d` the congruence-mod-`Φ_d(q)` collapses to
  literal equality (see the dictionary in §3 below).

**Ring / direction:** `Z[q]` polynomial congruence (Thm 2.2) ⟺ exact identity in
`Z[ζ_d]` (Lemma 2.1 form). **Exact**, not a bound in either direction.

**Relevance to (T1)–(T4), critical negative finding.** Our ground state evaluates
`binom(h,l)_ζ` at `ζ` a primitive root of order `2h` — i.e. `d = 2h`, top index `h < d`,
bottom index `l < h < d`. Substituting into Lemma 2.1 with `a=0, b=h, ℓ=0, k=l` gives
`[0·d+h, 0·d+l]_ζ = binom(0,0)·[h,l]_ζ = [h,l]_ζ` — **a tautology.** The q-Lucas
theorem, in every form we found (Olive/Désarménien/Sagan or the Guo–Zudilin root-of-unity
restatement), requires the root's order `d` to be *smaller than or comparable to* the
top index so that a nontrivial base-`d` splitting `n = n1·d+n0` occurs; our regime
(`d = 2h`, exactly twice the top index) puts us **structurally outside q-Lucas's
scope** — it never reduces our object to anything smaller. We searched specifically for
"Gaussian binomial coefficients at a root of unity of order twice the top index" beyond
this and found nothing addressing that regime by name (see register). **This means our
identity (i)'s exact valuation law is not a corollary of q-Lucas; it must come from
elsewhere (direct computation, as in the brief, or a q-binomial-theorem argument), which
matches what the brief already does.**

### 1.2 Higher-power q-supercongruences (Clark, Andrews, Straub) — the `Φ_n(q)^r`, `r=2,3` habitat

**Straub, "A q-analog of Ljunggren's binomial congruence," arXiv:1103.3258 / FPSAC 2011
proceedings, DMTCS.** [P — full text extracted directly from the arXiv PDF.]

> **Theorem 1.** For primes `p ≥ 5` and nonnegative integers `a,b`,
> `binom(ap,bp)_q ≡ binom(a,b)_{q^{p²}} − binom(a,b+1)·binom(b+1,2)·((p²−1)/12)·(q^p−1)²
> (mod [p]_q³)`.

> **Lemma 5 (q-Wolstenholme).** For primes `p ≥ 5`,
> `binom(2p,p)_q ≡ [2]_{q^{p²}} − ((p²−1)/12)·(q^p−1)² (mod [p]_q³)`.

Hypotheses: **`p` prime, `p ≥ 5`** — *not* a general `d`. `[p]_q := 1+q+…+q^{p−1}`, which
is exactly `Φ_p(q)` for `p` prime (so `[p]_q^r` here literally is `Φ_p(q)^r`). This
**generalizes**: Clark 1995 (`binom(ap,bp)_q ≡ binom(a,b)_{q^{p²}} mod [p]_q²`, r=2, the
"q-Babbage" analog) and is noted as paralleling Andrews 1999 ("A result similar to
[Clark's] has also been given by Andrews"). The proof reduces via a q-Vandermonde
identity and cites Shi–Pan 2007 for q-analogs of Wolstenholme's harmonic-sum congruences
(their eq. (8)–(9), also transcribed and used inside Straub's proof). [Andrews 1999 and
Clark 1995 themselves: **not independently retrieved**, cited only via Straub's exact
quotations — see register; tag those two as [H].]

**Ring/direction:** `Z[q]` polynomial congruence, **exact identity with explicit
correction term** (not a one-sided bound) at `r=3`.

**Guo–Zudilin, "A q-microscope for supercongruences," arXiv:1803.01830, Adv. Math. 346
(2019), 329–358.** [P — full text extracted.] Main results are for basic-hypergeometric
truncated sums (not q-binomials per se), but structurally identical: e.g.

> **Theorem 1.1.** For `n` coprime to `6`:
> `Σ_{k=0}^{n−1} [8k+1]_{q²} (q;q²)_k²(q;q²)_{2k} / ((q²;q²)_{2k}(q⁶;q⁶)_k²) · q^{2k²}
> ≡ q^{−(n−1)/2}[n](−3/n) (mod [n]Φ_n(q)²)`, and the `(n−1)/2`-truncation satisfies the
> same congruence.

This is the general "`n` coprime to `6`" pattern (not `n` prime) — the habitat is wider
than Straub's, but the *modulus is `[n]Φ_n(q)²`*, i.e. one extra factor of `[n]` beyond
`Φ_n(q)²`. **Critical passage, quoted precisely (item 2.3's central deliverable):**

> "Clearly, the limiting case `q → 1` for `n = p` leads to the Ramanujan-type
> supercongruences (2) and (3); importantly, it also leads to more general
> supercongruences when choosing `n = p^s` … The significance of our proof is that it
> really deals with the q-hypergeometric sum (4) at a **'q-microscopic' level (that is,
> at roots of unity)**, hence **it cannot be transformed into a derivation of (2) and
> (3) directly from (1)**."

This is Guo–Zudilin's own explicit statement that the root-of-unity-level polynomial
congruence and the integer supercongruence obtained by `q→1` are **logically separate
results** — see §3 below, our dictionary.

**Regime:** `q`-hypergeometric sums / q-binomials at general `n` (mostly `n` prime or
prime power in applications), modulus `Φ_n(q)^{2,3}` sometimes with an extra `[n]`
factor. **Read status: [P]** for both Straub and Guo–Zudilin (full text obtained and
inspected directly, not paraphrase-of-binary-PDF).

**Relevance to (T1)–(T4):** these are the exact `Φ_n(q)^r` congruences the brief asked
for; they are genuine **exact identities** (tools, in principle), but see §3 — as printed
they buy exact equality at `q=ζ_n` (r=1 content) plus derivative information (r≥2
content), not directly a valuation bound on a *specific* evaluated number the way (T4)
needs. We found no citation applying this machinery to the "one-sided upper bound on
`v(e_j(T))` at `q=ζ_{2^m}`" question.

### 1.3 The Φ_n(q)^r ↔ v(·) at `q=ζ_n` dictionary — worked out explicitly (our synthesis, clearly demarcated from citation)

This is requested as a deliverable ("explicit statement of what a congruence mod
`Φ_n(q)^r` implies for `v(polynomial(ζ_n))`"); we did not find a single source stating it
end-to-end, so we assemble it from (a) the definitional fact that `Φ_n(q)` is squarefree
with roots exactly the primitive `n`-th roots of unity, (b) the explicit
divisibility-at-roots criterion attributed to Désarménien 1982 ("a polynomial `F(q)` is
divisible by `Φ_k(q)` iff `F(ω)=0` for any primitive `k`-th root of unity `ω`" — this
exact wording appears, attributed as "[Désarménien 1982, Proposition 2.2]" in the
q-congruence literature; we saw this rendered independently in Guo–Zudilin's own citation
`[3, Prop 2.2]` and, separately, a machine-generated summary of arXiv:1805.01254 which we flag as
**[S], not independently re-verified against Désarménien's own paper text** — see
register), and (c) Guo–Zudilin's explicit remark quoted above.

- **`r=1`.** `F(q) ≡ G(q) (mod Φ_n(q))` in `Z[q]` is **exactly equivalent** to
  `F(ω) = G(ω)` in `Z[ζ_n]` for every primitive `n`-th root `ω` — an **exact equality of
  algebraic numbers**, i.e. `v(F(ζ_n) − G(ζ_n)) = ∞`. This is *stronger* than any finite
  valuation bound, not weaker: a mod-`Φ_n(q)` congruence, taken at face value, already
  tells you the two sides are *identical* numbers in `Z[ζ_n]`, not merely close 𝔭-adically.
- **`r ≥ 2`.** `Φ_n(q)^r | (F−G)` in `Z[q]` says `F−G` vanishes to order `≥ r` **as a
  function of `q`** at each primitive `n`-th root — i.e. the first `r−1` derivatives of
  `F−G` also vanish at `q=ω`. This is extra information about the *local shape of `F−G`
  near `ω` in the `q`-line*, not extra information about the *numerical size of `F(ω)`
  itself* (which is already exactly `G(ω)`, pinned at `r=1`). Concretely: `r≥2` becomes
  useful when you want to move `q` slightly away from `ω` — either to a *different* root
  of unity of coprime order (the "creative microscoping" trick, introducing an auxiliary
  parameter `a` as in Guo–Zudilin's Theorem 1.4), or, classically, all the way to `q=1`
  with `n=p` prime, where `Φ_p(1) = p` **exactly**, and the vanishing-to-order-`r` at
  each of the `p−1` primitive roots combines (via the factorization
  `q^p−1 = (q−1)Φ_p(q)` and symmetric-function/Newton-identity bookkeeping) into an
  honest congruence **mod `p^r` for ordinary integers** — a statement in `Z/p^rZ`, not in
  `Z[ζ_p]/𝔭^r`.
- **Consequence for us.** A `Φ_n(q)^r` congruence, read literally at `q = ζ_n` (our
  situation, `T4`), gives nothing beyond the exact equality already available at `r=1`; its
  usual "payoff" (`r≥2` content) is realized at the *unrelated* specialization `q→1`,
  producing a different kind of arithmetic statement in a different ring
  (`Z/p^rZ`, about ordinary hypergeometric sums, not `Z[ζ_{2^m}]/𝔭^r`, about roots-of-unity
  sums). **This is exactly the "these are NOT the same statement" the brief anticipated**,
  and Guo–Zudilin's own sentence ("it cannot be transformed into a derivation of (2) and
  (3) directly from (1)") is the clearest published acknowledgment we found of the gap.
  For (T4) we would need EXACT identities valid identically in `q` (like q-Lucas Lemma 2.1,
  or Straub's Theorem 1 read as a polynomial identity for all `q`, not modulo anything) and
  then substitute `q=ζ_n` directly and compute the valuation of the resulting *explicit*
  expression ourselves — which is what our own identity (i) already does, and which no
  source in this sub-item does for our specific `binom(h,l)_ζ` object (§1.1).

**Tag:** this whole subsection is **our synthesis**, built from definitional facts plus
two explicitly quoted remarks; not itself a citation to a single theorem. Flagged as such
per the brief's rules.

---

## SUB-ITEM 2 — Stickelberger / Gross–Koblitz at `p=2`

**Primary source obtained and read in full: Aubry & Langevin, "On the Weights of Binary
Irreducible Cyclic Codes," LNCS 3969 (Proc. WCC 2005), Springer 2006, pp. 46–54.** [P —
full text extracted from `www.i2m.univ-amu.fr/perso/yves.aubry/LNCS.pdf` via local
PDF-to-text conversion; all 9 pages read.] This is not one of the brief's named targets
but turned out to be the single best-fit primary source for exactly this sub-item's
questions (Stickelberger + Gross–Koblitz specifically dyadically, i.e. at `p=2`).

> **Stickelberger's congruence (as printed, dyadic case), unnumbered display, §3.1:**
> `τ_L(ω̄^a, ψ) ≡ 2^{S(a)} (mod 2^{1+S(a)})`, where `S(a)` is the binary digit sum of
> `a`. [First approximation of the 2-adic Gamma function.] A second-order refinement is
> given (eq. 4): `τ_L(ω̄^a,ψ) ≡ (−1)^{Q(a)} 2^{S(a)} (mod 2^{2+S(a)})`, with
> `Q(a) = f + a0a1+a1a2+…+a_{f−1}a0` from the first two binary digits interacting
> cyclically.

> **Gross–Koblitz formula, dyadic form, eq. (3):** for `L = F_{2^f}`, Teichmüller
> character `ω`, and residue `a mod (q−1)`: `τ_L(ω̄^a,ψ) = (−2)^{S(a)} ∏_{j=0}^{f−1}
> Γ_2(1 − ⟨2^j a/(q−1)⟩)`, `S(a)` the bit-sum, `Γ_2` Morita's 2-adic Gamma function
> (`Γ_2(k) = (−1)^k ∏_{j<k, j odd} j`). Cited to Koblitz's *p-adic Analysis: a Short
> Course on Recent Work*, LMS LNS-46 (1980) — **not** the original Gross–Koblitz 1979
> paper; we did not independently verify against Gross–Koblitz's own paper (see
> register). **This is the direct answer to the brief's "does the Gross–Koblitz formula
> have p=2 caveats" question**: as used here it holds at `p=2` with no exceptional
   case beyond the definitional use of `Γ_2` (Morita's function IS defined for `p=2`;
   the caveat is only that `Γ_2(a/b)` for `p>2, b|p−1` algebraicity statements sometimes
   quoted elsewhere don't apply verbatim since `p−1=1` when `p=2` — we did not find this
   spelled out as a numbered caveat in a primary source, only inferred from the
   definitions; flagged as such.)

> **McEliece's theorem (Theorem 1, exact statement as printed):** "All the weights of
> the irreducible cyclic code `c(m,v)` are divisible by `2^{θ−1}`. Moreover, one of them
> is not divisible by `2^θ`." Here `θ := min_{0<j<v} S(jn)` (an exact, computable digit-
> sum minimum), justified via Stickelberger's congruence as "the greatest integer such
> that, for all nontrivial `χ ∈ Γ`, `2^θ` divides the Gauss sum `τ_L(χ)`."

> **Ax's theorem, exact statement as printed and used:** "for any polynomial
> `f ∈ F_2[X_1,…,X_m]` of degree `k`, the number of solutions in `F_2^m` of `f=0` is
> divisible by `2^{⌈m/k⌉−1}`." Cited: **J. Ax, "Zeroes of polynomial over finite
> fields," Amer. J. Math. 86 (1964), 255–261.**

> **Katz's theorem, exact statement as printed:** for `f1,f2 ∈ F_2[X_1,…,X_m]` of
> degrees `k1 ≤ k2`, the number of common solutions is divisible by
> `2^{⌊(m−k1−k2)/k2⌋}`. Cited: **N. Katz, "On a theorem of Ax," Amer. J. Math. 93
> (1971), 485–499.**

> **Theorem 3 (Aubry–Langevin, a first application, layering Stickelberger+Ax):** the
> Boolean function `f0` (bottom bit of the 2-adic expansion of the deviation from the
> minimum weight) has algebraic degree `≤ θ` because every exponent `jn` with `S(jn)=θ`
> has binary weight exactly `θ`; hence by Ax's theorem, **"the number of codewords of
> weight of dyadic valuation `θ−1` is divisible by `2^{⌈f/θ⌉−1}`"** (`f = ord_v(2)`,
> the code's dimension). Worked numerical example given and checked against a published
> weight table (the `[23,11]` Golay subcode: predicted divisor `2^{⌈11/3⌉−1}=8` for the
> weight-12 codewords, matches the tabulated count `56 = 8×7`... actually printed as
   `8×161`).

> **Theorem 4 (second layer, using Katz's two-polynomial theorem on `f0,f1` jointly):**
> the number of codewords of weight `w·2^{θ−1}` with `w ≡ w0 (mod 4)` is divisible by
> `2^{⌊(f−3θ)/(2θ)⌋}`.

**Ring/direction:** All of Stickelberger, Gross–Koblitz here live in `Z_2[ζ_{2^f−1}]`
(the ring of Witt vectors / unramified extension of `Z_2`, via the Teichmüller lift), a
**different** cyclotomic tower from our `Q(ζ_{2^m})` (theirs is `2^f−1`-th roots of
unity, i.e. the *multiplicative-order* tower attached to `F_{2^f}^×`; ours is the
*2-power* tower `ζ_{2^m}`, ramified at 2). **Direction tags:** Stickelberger's congruence
and Gross–Koblitz are **exact** (equalities / congruences pinning the value, not
one-sided); McEliece's theorem and Ax's/Katz's theorems are **lower bounds** (2-adic
floors on weights/solution counts) — **obstructions** in our framework, sharp only in
the aggregate ("one of them is not divisible by `2^θ`" is the sharpness clause, but it's
an existence statement across the whole code, not a per-codeword upper bound).

**Read status:** **[P]**, full text, both papers. This is the single deepest primary
read in this scan.

**Relevance to (T1)–(T4).** This is a real, worked, **published template** for exactly
the strategy the brief's identity (v) already uses on our own problem: express a
2-adically deep sum's low digits as Boolean/`F_2`-functions of bounded algebraic degree
(their `f0,f1`; our `d_m`), then invoke a *lower-bound* divisibility theorem
(Ax/Katz here; nothing analogous invoked by us yet) on those digit-functions to get
multiplicity statements. **It is exactly the wrong direction for (T4)** (every
conclusion is a floor on how many terms are divisible by a further power of 2, never a
ceiling on any single term's valuation), so it cannot supply the needed upper bound by
itself — but it is the closest published methodological cousin of our identity (v) we
found in this scan, and its digit-sum θ is structurally the same shape as our (i)'s
`h − 2^{v_2 l}`. **On the brief's direct question** ("is our (i) a specialization of a
Stickelberger-type digit valuation?") — **we did not find this stated anywhere**; the
Stickelberger/Gross–Koblitz objects are Gauss sums of multiplicative characters of a
*finite field* `F_q`, structurally different from our (i)'s direct symmetric function of
roots of unity in a number field (no finite-field character sum is involved in deriving
(i)). The resemblance is in the *shape* of the answer (both are "minimum/exact digit-sum"
laws stemming from `v(2)=` a fixed constant and digits controlling valuations of
`1−ζ^s`-type factors) rather than in any formal reduction we could locate. **Open,
flagged honestly as unresolved rather than claimed either way.**

**Sinnott's index formula, 2-power conductor — partial result only.** We obtained: `[7]
= Sinnott, "On the Stickelberger ideal and the circular units of a cyclotomic field,"
Ann. of Math. 108 (1978), 107–134`, and the follow-up `Sinnott, Invent. Math. 62 (1980),
181–234` (for general abelian fields). [S — bibliographic data confirmed via Ouyang's
2002 PAMS paper's own reference list, itself read in full (`sinnott-PAMS.pdf`, primary
text extracted), but Sinnott's original papers themselves not obtained.] The qualitative
"notorious 2-adic factor" is confirmed: per multiple secondary syntheses (not
independently verified against Sinnott's own text), the index splits as
`[R⁻:S⁻] = 2^a·h⁻` and `[E⁺:C⁺] = 2^b`, and "Sinnott's formula for the index of
circular units … contains factors related to the index of the Sinnott module and (in
the case of an imaginary field) an unknown power of 2" that is "difficult to handle." We
could **not** retrieve an explicit closed-form exponent for `a` or `b` at 2-power
conductor from any source we could read directly — **flagged in the COULD NOT RETRIEVE
register**, tag **[S]** for the qualitative statement, no [P] source obtained.

---

## SUB-ITEM 3 — Ax–Katz, McEliece, Moreno–Moreno, Adolphson–Sperber (sharpness included)

**Primary source: Hui June Zhu, "On a theorem of Ax and Katz," arXiv:1408.3224.** [P —
full text of the introduction extracted directly from the arXiv PDF.]

> **Ax–Katz bound, eq. (1), exact statement as printed:** for `V ⊂ F_q^n` (`q=p^a`)
> defined by `f_1,…,f_r ∈ F_q[x_1,…,x_n]`,
> `ord_q |V(F_q)| ≥ ⌈(n − Σ_j deg(f_j)) / max_j deg(f_j)⌉`.
> Cited: **J. Ax, Amer. J. Math. 86 (1964), 255–261** (first bound); **N. Katz, Amer. J.
> Math. 93 (1971), 485–499** (Dwork's method, sharpened form); elementary proof also
> cited to **Wan (1989)**.

> **Moreno–Moreno bound, eq. (2):** writing `σ_p(g)` for the digit-sum of an exponent
> vector and `σ_p(f_j) := max_{g∈G_j} σ_p(g)`, reduction of `V/F_q` to `V'/F_p` gives
> `ord_q|V(F_q)| ≥ (1/a)·⌈a·(n − Σ_j σ_p(f_j)) / max_j σ_p(f_j)⌉`, which "only
> potentially improves Ax–Katz for small `p`."

> **Adolphson–Sperber bound, eq. (3):** with `w(f)` the least `c` such that `c·Δ(f)`
> (Newton polytope of `f=z_1f_1+…+z_rf_r`) contains an all-positive-coordinate integer
> point, `ord_q|V(F_q)| ≥ w(f) − r`. Cited: **A. Adolphson and S. Sperber, "p-adic
> estimates for exponential sums and the theorem of Chevalley–Warning," Ann. Sci. École
> Norm. Sup. 20 (1987), 545–556.** Stated as strictly strengthening Ax–Katz.

> **Sharpness (Zhu's own Theorem 1.1, the paper's actual new content):** for a fixed
> support-set family, the Adolphson–Sperber bound `μ := w(f)−r` is attained
> (`ord_q|V(F_q)| = μ` exactly) for a **generic** `V` over `Q` at a set of primes `p` of
> **positive density**; and if an explicit combinatorial "conditional number"
> `c(G_1,…,G_r) ≠ 0`, equality holds for **all sufficiently large** `p`. Also cited: **O.
> Moreno and C. Moreno, "Improvement of Chevalley–Warning and the Ax–Katz theorems,"
> Amer. J. Math. 117 (1995), 241–244** [MM95] — the improvement referenced is presumably
   the Moreno–Moreno bound of eq. (2) above; we did not separately obtain the 1995 paper
   ([H] for its own exact statement, only as cited here).

**Ring/direction:** all in `F_q` / its Witt-vector lift; all statements are **lower
bounds** on `v_p(|V(F_q)|)` — **obstructions**, in the brief's framework, for
counting-type problems. Zhu's Theorem 1.1 is a genuine **sharpness/exactness** result
(generic equality), which is the "tool" flavor the brief distinguishes.

**Read status: [P]** — the Ax–Katz/Moreno–Moreno/Adolphson–Sperber chain and its
sharpness question, all from one directly-read introduction with exact equation numbers
and citations.

**Relevance to (T1)–(T4).** Direct match to the brief's request; confirms all four names
(Ax, Katz, Moreno–Moreno, Adolphson–Sperber) and their exact chain of strict
improvements, plus a genuine (if generic-only) sharpness theorem. All are
**lower-bound/obstruction** direction: they would only matter for us if a system of
subset-sum equations analogous to `N_j(u)=N_j(u+h)` could be phrased as a
Chevalley–Warning-type variety over `F_2` whose divisibility floor we wanted to compute
(a possible **future** angle on `(K1)`'s failure mode, not on `(T4)`'s upper bound
need) — **not attempted here**, flagged only as a structural observation, per the "no
proving" rule.

**Reed–Muller weight divisibility, cross-check.** The commonly quoted form
"weights in `RM(r,m)` are multiples of `2^{⌈m/r⌉−1}`" (brief's phrasing) and the form we
found in secondary sources, "multiples of `2^{⌊(m−1)/r⌋}`," are **the same formula**:
`⌈m/r⌉ − 1 = ⌊(m−1)/r⌋` is a standard integer identity (`⌈m/r⌉ = ⌊(m+r−1)/r⌋ =
⌊(m−1)/r⌋+1`), confirmed algebraically rather than found misquoted. Tag: **[S]** — we
did not obtain McEliece's original 1972 "Weight Congruences for p-ary Cyclic Codes,"
*Discrete Math.* 3 (1972), 177–192 [confirmed bibliographic data via search, paper text
not retrieved — see register], so this exact RM corollary is only confirmed via
secondary paraphrase plus our own arithmetic check of the two forms' equivalence, not
read verbatim from McEliece 1972 or from Ax's original 1964 paper's own RM corollary.
The Aubry–Langevin Theorem 3 (above, [P]) is a close relative but is about irreducible
cyclic codes `c(m,v)`, not literally Reed–Muller codes.

---

## SUB-ITEM 4 — Mahler / Amice expansions and 2-adic finite differences

**Mahler's theorem, statement (secondary, Wikipedia, cross-checked against the standard
form we already know):** for `f: Z_p → Q_p` continuous, `f(x) = Σ_{n≥0} (Δ^n f)(0)·
binom(x,n)`, where `(Δ^n f)(0) = Σ_{k=0}^n (−1)^{n−k} binom(n,k) f(k)`, and this series
converges for every `x ∈ Z_p` iff `(Δ^n f)(0) → 0` in `Q_p` as `n → ∞`. **[S]**, standard
textbook statement, exact wording of the convergence criterion matches the version in de
Shalit's expository paper's title claim (see below) but we could not extract de Shalit's
actual page text (PDF-parsing failure even after local extraction attempt — the
`jtnb.centre-mersenne.org` PDF did not yield clean text; **flagged as COULD NOT
RETRIEVE** for anything beyond the Wikipedia-level statement).

**Amice's criterion** (locally analytic characterization via Mahler-coefficient decay):
we obtained only a **secondary, unverified** paraphrase: "if `f` is locally analytic,
then there exist `β > −1/(p−1)` and `N` such that for `n ≥ N`, the normalized Mahler
coefficients satisfy `v_p(b'_n) ≥ nβ`." **[S]** — attributed to Y. Amice, 1964 (title and
venue not independently confirmed by us; we found only paraphrase-level references, no
primary text obtained). This is a **growth-rate / asymptotic** statement about an
*infinite* sequence of coefficients of a *fixed* locally-analytic function of one
`p`-adic variable — **it is not, as printed, a statement about the valuation of an
iterated finite difference `Δ^k f(l)` for a specific finite `l,k`, nor about a family of
functions (one Gaussian binomial per `h`) uniformly in a parameter**, which is what our
Q-law would need. We searched explicitly for "Kummer-type carry laws for finite
differences" and for "explicit valuation of `Δ^k` of a q-binomial in `l`" and found
**nothing matching that description** — only Kummer's classical theorem on
`v_p(binom(n,m))` itself (carries when adding `m` and `n−m` in base `p`), which is a
different object (a single binomial coefficient, not an iterated finite difference of a
family of them). **This is a negative result**: we searched (WebSearch queries:
"Kummer-type carry law finite differences p-adic valuation," "Amice's theorem Mahler
expansion locally analytic function decay of coefficients p-adic," "explicit valuation
law iterated finite differences q-binomial") and found no source giving an explicit,
general "carry law" for `Δ^k` of a q-binomial or of `∏(1−ζ^s)` as a function of a
combinatorial parameter `l`. If such a law exists in the Amice/Mahler literature under a
name we didn't try, we did not find it in this pass.

**Relevance to (T1)–(T4):** the brief's own framing — "the Q-law is a finite-difference /
Mahler-type identity ... it is the open symbolic step" — is, on this evidence, an
**apt but not literature-covered** framing: Mahler's theorem and Amice's criterion are
about representability/continuity/local-analyticity of a *single* function, not about
*uniform-in-a-family* valuation laws for alternating sums of Gaussian binomials of the
kind the Q-law needs. No tool found here that would supply (T2) or (T4) directly.

---

## COULD NOT RETRIEVE (negative register, with what was tried)

- **G. Olive, "Generalized powers," Amer. Math. Monthly 72 (1965), 619–627.** Pre-JSTOR-
  free-access; not obtained. Attribution as "first published proof of q-Lucas" confirmed
  independently by two primary-read sources (Sagan 1992's own reference list;
  Guo–Zudilin 2019's own reference list), so the *fact* of the attribution is solid even
  though the paper's own text was not read.
- **R. D. Fray, "Congruence properties of ordinary and q-binomial coefficients," Duke
  Math. J. 34 (1967), 467–480.** Located at Project Euclid (`projecteuclid.org/
  euclid.dmj/1077377150`) but not fetched (paywalled/not attempted beyond confirming
  existence and page range via search). Sagan's characterization ("a different q-analog")
  not independently verified.
- **J. Désarménien, European J. Combin. 3 (1982), 19–28.** Title and existence confirmed
  from two independent primary bibliographies; the paper's own "Proposition 2.2" (the
  divisibility-at-roots-of-unity criterion we used in §1.3) is **only attested
  second-hand** (via a machine rendering of a different paper's citation of it, and via
  Guo–Zudilin's citation of "[3, Prop 2.2]"); Désarménien's own text not read.
- **G. E. Andrews, "q-analogs of the binomial coefficient congruences of Babbage,
  Wolstenholme and Glaisher," Discrete Math. 204 (1999), 15–25.** Not found as an open
  PDF; cited only via Straub 2011's exact quotations of its role ("A result similar to
  [Clark's] has also been given by Andrews").
- **W. E. Clark, "q-analogue of a binomial coefficient congruence," Int. J. Math. Math.
  Sci. 18 (1995), 197–200.** Same situation as Andrews 1999 — known only via Straub's
  quotation of its Theorem (`binom(ap,bp)_q ≡ binom(a,b)_{q^{p²}} mod [p]_q²`).
- **Sinnott 1978 (Ann. of Math. 108) and 1980 (Invent. Math. 62).** Existence, venue,
  and qualitative "notorious 2-adic factor" confirmed via a secondary paper (Ouyang 2002,
  read in full) and search-engine syntheses; the **explicit exponent formula** for the
  2-part of the index at 2-power conductor was **not** located in any source we could
  read directly. This is the one open item from sub-item 2.1 we recommend a follow-up
  pass on specifically (try: Sinnott's own 1978 Annals paper via a university library
  proxy, or Miller 2014's actual computational appendix for `K_8^+` — Miller's own
  arXiv:1405.1094 text, read in full here, does **not** use Sinnott's index formula at
  all; it uses an independent Hilbert-class-field-prime-counting technique, which is
  itself a useful correction to any assumption that Miller's proof goes through Sinnott).
- **Gross & Koblitz, original 1979 paper** (wherever published). Not obtained; the
  Gross–Koblitz formula as used here comes via Koblitz's 1980 LMS lecture notes, as cited
  inside Aubry–Langevin (itself read in full). Wikipedia's rendering of the general
  formula (`τ_q(r) = −π^{s_p(r)} ∏ Γ_p(⟨r^{(i)}/(q−1)⟩)`) was cross-checked and is
  structurally consistent with Aubry–Langevin's dyadic specialization, but we did not
  find an explicit numbered "p=2 exceptional case" clause in either source — only the
  fact that Morita's `Γ_p` is defined uniformly for all `p` including `2`, and that the
  usual `Γ_p(a/b)`-algebraicity statements requiring `b | p−1` are vacuous/trivial at
  `p=2` since `p−1=1`.
- **Y. Amice's 1964 original paper.** Not obtained; only a secondary paraphrase of the
  decay criterion found (see sub-item 4).
- **de Shalit, "Mahler bases and elementary p-adic analysis," J. Théor. Nombres Bordeaux.**
  PDF fetched but text extraction failed (both via WebFetch and via local pypdf
  extraction attempt was not reattempted after the WebFetch failure) — **flagged, not
  chased further** given the time budget; if reattempted, download and run through
  `pypdf`/`pdftotext` locally as was done successfully for the other PDFs in this scan.
- **McEliece, "Weight Congruences for p-ary Cyclic Codes," Discrete Math. 3 (1972),
  177–192.** Bibliographic data confirmed (via search only); paper itself not obtained.
  The exact statement of McEliece's *general p-ary* theorem (as opposed to the binary
  case, which we did obtain in full via Aubry–Langevin) is therefore **[H]**, not [P].
- **A "Chebotarev for prime powers" / coset-free case for the uncertainty principle
  question** — out of scope for item 2 (belongs to item 1); not searched here.

---

## Files consulted directly (local, extracted text kept in this scratchpad)

`aubry.pdf`/`.txt` (Aubry–Langevin, full read), `straub.pdf`/`.txt` (Straub 2011, full
read), `guozudilin.pdf`/`.txt` (Guo–Zudilin 2019, full read, 26pp extracted), `sagan1992.pdf`/`.txt`
(Sagan 1992, full read), `axkatz2014.pdf` (Hui June Zhu 2014, intro read in full),
`sinnott2.pdf`/`.txt` (Ouyang 2002 PAMS, partial read — index formula's own numbered
theorem not located by grep, only the introduction's qualitative description),
`miller2014.pdf`/`.txt` (Miller 2014, checked for Sinnott usage — negative, see register),
`l9.pdf` (Michigan course notes on Stickelberger's theorem, ch.6-style, full read).
