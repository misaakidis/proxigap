# ITEM 3 — the cyclotomic Z_2-tower as a tower: Iwasawa, Coleman, norm-coherent systems, cyclotomic units at 2-power conductor

Scope note: this file executes **only Item 3** of `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md`. Tool budget used: ~34 web calls (WebSearch + WebFetch), weighted toward questions 1–2 as instructed.

---

## VERDICT ON QUESTION 1 (lead result)

**YES, exactly — with one scope caveat.** The operator 𝒩 of identity (iv), `(𝒩g)((1+U)²−1) = g(U)·g(−2−U)`, is **letter-for-letter** the `p = 2` specialization of Coleman's norm operator `N` on `R = Z_p[[T]]`, as printed in Coates–Sujatha, *Cyclotomic Fields and Zeta Values* (Springer, 2006), Definition 2.2.1 / Proposition 2.2.3, which is their exposition of Coleman's construction in Coleman 1979 (*Division values in local fields*, Invent. Math. 53) built on Coates–Wiles. Verified two independent ways (§A.1–A.2 below): (a) direct substitution at `p=2` into Coates–Sujatha's formula, and (b) specializing Anderson's general Lubin–Tate formula (arXiv math/0510355, after Coleman 1979) to `f(X)=(1+X)^p-1` at `p=2`. Both give `N(g)((1+T)²−1) = g(T)·g(−2−T)` verbatim.

**Caveat (why this is not automatically "PARTIAL" but needs one careful sentence):** the formula-level identification is complete and unconditional. What is *not* automatic is Coleman's full **interpolation theorem** (norm‑coherent unit sequences ↔ the fixed‑point set `W = {f ∈ R^× : N(f)=f}`, Coates–Sujatha Def. 2.3.6/Cor. 2.3.7) applying to *our* objects: that theorem is about genuine local **units** (elements of `U_n`, valuation 0) forming a single Galois‑norm‑compatible sequence interpolated by *one* power series across the *whole* tower. Our `e_j(T)` are generically **not units** — their non‑unit‑ness (positive `𝔭`-adic valuation) is exactly what (viii) is measuring — and a single finite level `T` is not by itself a compatible sequence up the whole tower. So: the operator is Coleman's, confirmed; whether any specific norm‑*compatible family* of our `T`'s (e.g. `T_h`) lies in the fixed‑point set `W`, or forms a genuine element of `U_∞`, is a further question the literature does not answer for us and we did not find addressed. Also worth recording precisely: the "Nf=f vs f^φ" ambiguity in the brief is resolved — Anderson's general Lubin–Tate operator satisfies `N_f[h] = φ(h)` with `φ` the **residue-field Frobenius of H/k** (coefficient-wise); in our case `k = H = Q_2` (no unramified extension), so `φ = id` and the condition is literally `Nf = f`, no twist. (Do not confuse this `φ` with Coates–Sujatha's *different* `φ`, which is the *substitution* `f(T) ↦ f((1+T)^p−1)` — two unrelated objects share the letter φ in the two sources.)

---

## A. Question 1 — Coleman's norm operator

### A.1 Coates–Sujatha's concrete `p`-adic form (primary source, read in full for the relevant chapter)

**Citation.** J. Coates & R. Sujatha, *Cyclotomic Fields and Zeta Values*, Springer Monographs in Mathematics, 2006, Ch. 2 "Local Units", §2.1–2.3. (Freely hosted copy used: https://www.math.mcgill.ca/darmon/courses/16-17/gs/Coates-Sujatha.pdf.)

**Statement (transcribed).** `K_n = Q_p(μ_{p^{n+1}})`, `ζ_n` a compatible generator (`ζ_{n+1}^p=ζ_n`), `π_n=ζ_n−1`, `U_n = O_{K_n}^×`, `U_∞ = lim← U_n` (norm maps). `R = Z_p[[T]]`.

> **Theorem 2.1.2.** For each `u=(u_n) ∈ U_∞`, there exists a unique `f_u(T) ∈ R` such that `f_u(π_n)=u_n` for all `n≥0`.
>
> **Theorem 2.1.3 (Weierstrass preparation).** Each `f(T) ∈ R` can be written uniquely as `f(T)=p^m g(T) w(T)`, `m≥0` an integer, `g(T)` a distinguished polynomial (monic, all lower coefficients in `pZ_p`), `w(T)` a unit in `R`.
>
> **Definition 2.2.1.** For `f ∈ R`, `φ(f)(T) := f((1+T)^p − 1)`. (This φ is injective, Lemma 2.2.2.)
>
> **Proposition 2.2.3.** There exist unique continuous maps `N,ψ: R→R` with
> `(φ∘N)(f)(T) = ∏_{ξ∈μ_p} f(ξ(1+T)−1)`  (2.1)
> `(φ∘ψ)(f)(T) = (1/p)∑_{ξ∈μ_p} f(ξ(1+T)−1)`  (2.2)
> and `N` preserves products, so `N(R^×) ⊆ R^×`.
>
> **Definition 2.3.6.** `W := {f ∈ R^× : N(f)=f}`.
> **Corollary 2.3.7.** `u ↦ f_u` is a `G`-isomorphism `U_∞ ≅ W` (`G=Gal(K_∞/Q_p)`).

**Hypotheses.** `p` is a prime; the construction (§2.1–2.3, through Cor. 2.3.7) is carried out with **no oddness hypothesis stated** — `μ_p` is used generically (for `p=2`, `μ_2={1,−1}`), and the proofs (Lemma 2.2.4 via Weierstrass preparation, Lemma 2.3.1–Cor. 2.3.4 via a `p`-adic contraction argument) use nothing beyond "`p` a prime". Contrast with §B/§C below: the book's *global* structure theory (Ch. 4, Appendix) does impose "`p` odd" as a standing hypothesis, but that is a **different** theorem (the `Λ(G)`-module structure of `U¹_∞/C¹_∞`), not this local interpolation/norm-operator construction.

**Ring + direction.** `R = Z_p[[T]]` (our `Z_2[[U]]`, identifying `T=U`). Not a valuation statement — this is a structural/interpolation identity, no direction tag applies.

**Regime:** `p=2` specialization (`μ_2={1,−1}`): `φ(f)(T)=f((1+T)²−1)`, and (2.1) becomes
`N(f)((1+T)²−1) = f(1·(1+T)−1)·f(−1·(1+T)−1) = f(T)·f(−T−2)`.

This is **exactly** our identity (iv)'s operator form, `f↔g`, `T↔U`.

**Read status:** primary read in full (extracted PDF text via `pypdf`, cross‑read of pp. 13–20 of the book), corroborated independently by A.2 and A.3.

**Relevance to (T1)–(T4):** identifies the exact provenance and generality of the operator behind (iv); relevant to (T2) since it means the `Q`-law inherits a genuine `(φ,Γ)`-module-theoretic (Coates–Wiles/Coleman/Fontaine) interpretation, not just an ad hoc symmetric-function coincidence.

### A.2 The general Lubin–Tate form and the exact Frobenius-twist resolution

**Citation.** G. W. Anderson, "Digit patterns and Coleman power series", arXiv:math/0510355 (2005), §2.1.

**Statement (transcribed).** `k` a nonarchimedean local field, `O` its ring of integers, `π` a uniformizer, `q=|O/π|`. `H` a complete **unramified** extension of `k`, `ϕ` the arithmetic Frobenius automorphism of `H/k` (acting coefficient-wise on `O_H[[X]]`). `F_π = {f(X) ≡ πX mod deg 2, f(X) ≡ X^q mod π}`; for `f∈F_π`, `F_f(X,Y)` the associated Lubin–Tate formal group law.

> "By Coleman's theory [Co79] there exists for each `f ∈ F_π` a unique group homomorphism `N_f : O_H[[X]]^× → O_H[[X]]^×` such that
> `N_f[h](f(X)) = ∏_{λ∈k̄, f(λ)=0} h(F_f(X,λ))` for all `h ∈ O_H[[X]]^×`.
> Let `M_f = {h ∈ O_H[[X]]^× | N_f[h] = ϕh}`. We refer to elements of `M_f` as Coleman power series."

And, specializing (§2.1.5): "in the special case `k=Q_p=H`, `π=p`, `f(X)=(1+X)^p−1 ∈ F_π`, Coleman showed [Co83] that `M⁰_f` is 'nearly' a free `Z_p[[O^×]]`-module of rank 1, ... recovered Iwasawa's result on the structure of local units modulo circular units."

**Hypotheses.** General local field `k`, unramified `H/k` (possibly `H=k`); `f` ranges over the Lubin–Tate set `F_π` for **any** prime `p` (the residue characteristic), no oddness restriction stated in this construction.

**Direct computation at our case.** `f(X)=(1+X)²−1=X²+2X`; roots of `f(λ)=0` are `λ=0,−2`; the multiplicative formal group law is `F_f(X,Y)=(1+X)(1+Y)−1`. So `F_f(X,0)=X`, `F_f(X,−2)=(1+X)(−1)−1=−X−2`. Hence
`N_f[h](f(X)) = h(F_f(X,0))·h(F_f(X,−2)) = h(X)·h(−X−2)`,
matching A.1 and our (iv) exactly.

**Ring + direction.** `O_H[[X]]` (here `H=k=Q_2`, so `O_H=Z_2`); structural identity, no valuation direction.

**Resolution of the `Nf=f` vs `f^φ` question.** When `H=k` (our case: base field is `Q_2` itself, no unramified extension needed since `Q_2(ζ_{2^n})/Q_2` is totally ramified), `ϕ = id`, so `M_f = {h : N_f[h]=h}` — literally `Nf=f`, agreeing with A.1's `W`. The `f^φ` twist in the general statement is needed only when the base field `k` is enlarged by an honest unramified extension `H⊋k` (e.g., in supersingular/CM Iwasawa theory over a general local field). **This settles the brief's "get the exact form" request: for our tower it is `𝒩g=g`, no Frobenius twist — but this equality characterizes norm-*coherence*, and is a separate condition from the tautological operator identity (iv), which holds for every `g`, coherent or not.**

**Read status:** primary read in full (arXiv HTML via ar5iv + PDF text extraction cross‑check).

**Relevance to (T1)–(T4):** confirms the operator match is not an artifact of one exposition; also flags that a genuine "is `T_h`'s tower norm‑coherent" question is open and not resolved by citing Coleman.

### A.3 Independent confirmation from a 2023–24 exposition

**Citation.** H. Zhao, "A proof for Ando's theorem on norm-coherent coordinates via the Coleman norm operator", arXiv:2310.09837.

**Statement (transcribed, via ar5iv extraction).** "Theorem 2.3 [citing Coleman 1979, Thm. 11 and Cor. 12]: there exists a unique function `𝒩_{F_α}: O_K((T)) → O_K((T))` satisfying `𝒩_{F_α}(g)∘[p]_{F_α}(T) = ∏_{λ∈Λ_{α,1}} g(T +_{F_α} λ)` for every `g`," and separately, "`𝒩_{F_α}(u)=u`" used as the norm-coherence criterion for a coordinate `u` (their Prop. 3.3) — i.e. **no Frobenius twist appears in this paper's normalization**, consistent with A.2's `H=k` reduction (this paper's setting also has trivial residue extension).

**Ring + direction.** `O_K((T))` (Laurent series over the base ring); structural, no direction.

**Read status:** primary read in full (via ar5iv HTML rendering — this one rendered cleanly, unlike the raw PDF).

**Relevance:** a third, independently-worded confirmation of the exact two-term/`∏`-over-roots shape and of the no-twist normalization in the `H=k` case.

### A.4 Sharifi's citation trail (context, not independently verified formula)

**Citation.** R. Sharifi, "Modular curves and cyclotomic fields", Arizona Winter School 2018 notes, §2.5.

**Statement (transcribed).** "Theorem 2.5.5 (Coleman). Given a norm compatible sequence `u=(u_n)_{n} ∈ U_∞`, there exists a unique power series `f ∈ Z_p[[T]]` with `f(ζ_{p^n}−1)=u_n` for all `n≥1`." Citing `[Col1]` = Coleman, *Division values in local fields*, Invent. Math. 53 (1979), 91–116; `[Col2]` = Coleman, *Local units modulo cyclotomic units*, Proc. AMS 89 (1983), 1–7.

**Hypotheses.** The surrounding apparatus (§2.5, ω^k-eigenspaces mod `p−1`, Mazur–Wiles main conjecture) is implicitly for odd `p` (needs `p−1` invertible/nontrivial), but Theorem 2.5.5 itself, as stated, carries no explicit oddness hypothesis and is the same statement as Coates–Sujatha's Thm. 2.1.2.

**Read status:** primary read in full (PDF text extraction).

**Relevance:** corroborates A.1's Thm. 2.1.2 verbatim from a second textbook/course-notes source, and supplies the exact second Coleman citation (1983 Proc. AMS paper) the brief asked to "transcribe."

---

## B. Question 2 — Weierstrass preparation and the unit factorisation

### B.1 The theorem as printed (two independent primary sources, word‑for‑word compatible)

**Citation 1.** Coates–Sujatha, op. cit., Theorem 2.1.3 (quoted in A.1 above): `f(T)=p^m g(T)w(T)` uniquely, `g` distinguished, `w∈R^×`, citing Bourbaki [Bou, Ch. VII].

**Citation 2.** H. Hida, "Elementary Iwasawa Theory for Cyclotomic Fields", UCLA lecture notes (https://www.math.ucla.edu/~hida/207a.1.18w/Lec1.pdf), Theorem 11.3:

> "Let `f(T)=∑a_iT^i ∈ Z_p[[T]]`, and suppose `(f(T) mod p) = ∑_{i≥n} a_iT^i ∈ F_p[[T]]` with `a_n≠0`. Then there exists a distinguished polynomial `P(T)` of degree `n` and a unit `U(T)∈Z_p[[T]]` such that `f(T)=P(T)U(T)`. More generally, for any nonzero `f(T)∈Z_p[[T]]`, we can find an integer `μ≥0` and a distinguished polynomial `P(T)` and a unit such that `f(T)=p^μP(T)U(T)`. The triple `P(T), μ, U(T)` is uniquely determined by `f(T)`."

**Hypotheses.** General prime `p`, no oddness restriction in either source, for this purely commutative‑algebra fact (`Λ = Z_p[[T]]` a complete DVR‑coefficient power series ring — the Weierstrass theorem is the standard commutative-algebra one, Bourbaki *Alg. Comm.* Ch. VII, and does not depend on arithmetic of the tower at all).

**Ring + direction.** `Z_2[[U]]` in our notation; `μ` is by definition a **nonnegative integer** — this is an exact factorization statement, not an inequality, but note the definitional constraint "`μ∈Z_{≥0}`" is load-bearing for §B.2 below.

**Read status:** both primary read in full (PDF text extraction; independently phrased, word‑for‑word compatible statements from two different books/notes, high confidence).

**Relevance to (T1)–(T4):** directly answers "get the Weierstrass preparation theorem over `Λ=Z_2[[T]]` as printed" — done, twice over, matching exactly.

### B.2 Comparison to our growth law (T4/(viii)) — our synthesis, explicitly requested by the brief, built only from cited theorems

The brief's own item (viii) states (correcting a sign slip in the task‑message's restatement of it — the *brief itself*, not our correction of the literature, uses the internally‑consistent form): `e_{h/2−1}(T_h)·(1−ζ_n)^6 / (4(1−i))` is a `𝔭`-adic unit for `h≥64`, equivalently `v(e_{h/2-1}(T_h)) = 5h/2 − 6` exactly for `h≥64`, i.e. **in `v_2`-units, `v_2 → 5/2` as `h=2^a→∞`, approached from below, never attained.** (We checked this is internally consistent: `v(4)=2h`, `v(1−i)=h/2`, so `v(4(1−i))=5h/2`, and `v(e)+... ` — the reader should use the (viii)-bullet's exact form, not the task‑message's paraphrase, which has the exponent sign reversed; this is *not* a literature‑sourced correction, just an arithmetic consistency check on the brief's own numbers, flagged per the "correct us" rule.)

Two cited facts bear directly on "is this the shape Iwasawa theory predicts":

1. **Iwasawa's asymptotic formula** (Hida notes, Theorem 11.1, and its general form): "There exist integer constants `λ,μ,ν` such that `|A_n^-| = p^{λn+μp^n+ν}` for all `n` sufficiently large." And, more generally (Hida, **Remark 11.8**, citing **Washington, *Introduction to Cyclotomic Fields*, Theorem 13.3**): "for **any** `Z_p`-extension `K_∞/K` of a number field `K`" (any prime `p`, so including `p=2`), "writing the `p`-primary part of the class number of `K_n` as `p^{e_n}`, ... `e_n = ln+mp^n+c` for constants `l,m,c` if `n` is sufficiently large."
   — **Ring/direction: `Z_p`, exact (eventual equality, not a bound); regime: general `p`, general number field (Remark 11.8); read status: primary read in full (Hida notes, PDF extraction) — the citation to Washington Thm. 13.3 itself is second-hand (we did not independently pull Washington's book text; note the brief's own guess of "13.13/13.14/13.15" for this theorem appears to be off — Hida's citation gives 13.3).**

2. **Ferrero–Washington theorem** (Hida notes, Theorem 11.2, citing [FW] = Ferrero–Washington, *Ann. of Math.* 109 (1979)): "`μ=0`" — for the classical eigenspace-decomposed setting of that section. (General statement, via secondary confirmation/Wikipedia-summary only, not independently verified against the original: "Iwasawa's `μ`-invariant vanishes for the cyclotomic `Z_p`-extension of any abelian number field, for any prime `p`." — **read status for the "any p" generality: abstract/summary only, not independently verified by us against Ferrero–Washington's own paper.**)

**Our comparison (as explicitly requested by the brief, not a new theorem):** Iwasawa's formula has the shape `μ·p^a + λ·a + ν` with `μ,λ ∈ Z_{≥0}` a **nonnegative integer** by the very construction (§B.1: `μ` is literally the power of `p` pulled out in Weierstrass preparation of a characteristic power series, evaluated along `ω_n=(1+T)^{p^n}-1`). Our measured `v(e_{h/2-1}(T_h)) = (5/2)·2^a − 6` for `h=2^a≥64` is **not** of this shape in either of two independent ways: **(i)** its "exponential-in-`a`" coefficient is `5/2`, not an integer — this alone rules out a literal identification with any single Weierstrass `μ`-invariant of a fixed power series in `Z_2[[U]]` evaluated at `U=ζ_{2^a}-1` (a genuine Iwasawa-`μ` term would force an *integer* coefficient on `2^a`); **(ii)** there is no `λ·a` (linear‑in‑`a`) term at all — our law is *purely* exponential-in-`a` with no linear correction, whereas the generic Iwasawa shape has both, and, per Ferrero–Washington, the classical arithmetic objects of an abelian cyclotomic tower have `μ=0` identically, which would force the *linear* term to dominate — again not what is observed. **So: NO, `5h/2-6` is not the shape Iwasawa theory predicts for the objects Iwasawa theory classically attaches to this tower** (class numbers, characteristic ideals of `X_∞`, `U¹_∞/C¹_∞`); it is closer in *shape* to a single evaluation `f(ζ_{2^a}-1)` of a **fixed** power series `f∈Z_2[[U]]` whose Newton polygon/leading term gives a valuation growing linearly in `h` itself (not in `a`) — which is exactly the elementary fact that `v(1-ζ_{2^a})=1` in our normalization, i.e. `v_2(1-ζ_{2^a})=1/h→0`, or dually that `v(2)=h` grows linearly in `h`: **a bounded-`v_2` phenomenon (`v_2→5/2`, a finite non-integer constant) is not a class-group/characteristic-ideal phenomenon at all in the classical sense — it behaves like the valuation of a fixed algebraic number (e.g. `(1-ζ)^{-6}·unit·const`) evaluated along the tower, not like an Iwasawa module's order.** This is consistent with, and explains, why (viii) reads as "the depth of the worst known family saturates at 2" rather than growing — Iwasawa's μ,λ,ν formula is precisely a theorem about *unbounded* growth (or provably-zero growth, μ=0 case); our law is a *bounded, saturating* one, a different phenomenon.

**Relevance to (T1)-(T4):** directly answers the brief's explicit ask ("say whether that is or is not the shape Iwasawa theory predicts, with a citation") — **NO**, with citations (Hida Thm 11.1/Remark 11.8/Washington Thm 13.3, Ferrero–Washington). Bears on (T4): a genuinely *uniform upper bound* `v_2 ≤ C` is exactly what a "bounded, non-Iwasawa-shaped" valuation law would produce, so the absence of Iwasawa-type unbounded growth in the *known* worst family is mild positive evidence for (T4)'s existence, though of course not a proof.

---

## C. Iwasawa theory at `p=2` specifically

### C.1 The oddness hypothesis is explicit and load-bearing in the standard structure theory

**Citation.** Coates–Sujatha, op. cit., Appendix (Ch. 7), p. 102, and Ch. 4 proof of Theorem 4.4.1.

**Statement (transcribed).**
> Appendix, opening of the structure-theory section: "The classical structure theory from commutative algebra (see [Bou, Chapter VII]) is usually only given for modules over the Iwasawa algebra of a group `G` which is isomorphic to `Z_p`, or more generally `Z_p^d`... **Henceforth, we assume that `p` is an odd prime number**, and `G` is a group of the form `π×Γ`, where `π` is a quotient of `F_p^× = (Z/pZ)^×` of order `k`, and `Γ` is topologically isomorphic to the additive group of `Z_p`." [Then: idempotents `e_{θ^i} = (1/k)∑_{δ∈π}θ^{-i}(δ)δ` decompose any `Λ(G)`-module `M = ⊕_i M^{(i)}`, dividing by `k=|π|`.]
>
> Proof of **Theorem 4.4.1** (`U¹_∞/C¹_∞ ≅ Λ(G)/I(G)·ζ_p`): "... **As `p` is odd**, the above sequence remains exact after taking invariants under `J={1,ι}`. Since `T_p(μ)^J=0`, there is a canonical `Λ(G)`-isomorphism `L_1 : U¹_∞ ≃ Λ(G)`."

**Hypotheses / mechanism of the pathology (our reading of the transcribed text, not an independent theorem):** the idempotent decomposition `e_{θ^i}=(1/k)∑θ^{-i}(δ)δ` requires `k=|π|` invertible in the `p`-adic coefficient ring — automatic when `π` is a quotient of the *prime-to-p* group `F_p^×` (order `p-1`, coprime to `p`, for `p` odd). At `p=2`, `Gal(Q(ζ_{2^∞})/Q) ≅ (Z/2)×Z_2` (generated by complex conjugation and the `Z_2^×`-action) rather than `Δ×Γ` with `|Δ|` coprime to `p` — the "torsion part" `{1,ι}` has order `2=p`, **not** coprime to `p`, so the same averaging idempotent is not defined over `Z_2`. This is exactly why the proof of Theorem 4.4.1 flags "as `p` is odd" at precisely the step where it takes `J`-invariants.

**Ring + direction.** `Λ(G) = Z_p[[G]]`; structural (module isomorphism), no valuation direction; regime: `p` odd required by this specific proof technique.

**Read status:** primary read in full (PDF extraction of the Appendix and Ch. 4 text, both quoted verbatim above).

**Relevance to (T1)-(T4):** this is the precise, citable form of "the known pathologies at 2" the brief asked for — it is not a vague folklore remark but a specific averaging-argument failure, load-bearing in the proof of Iwasawa's structure theorem for `U¹_∞`.

### C.2 The p=2 case is a live, separately-developed research topic (not fully closed by Coates–Sujatha-style methods)

**Citation.** T. Tsuji, "Semi-local units modulo cyclotomic units in the cyclotomic `Z_2`-extensions", *J. Théor. Nombres Bordeaux* 36 (2024), no. 2, 445–479.

**Statement (via WebFetch's extracted summary — flag: this is a summary, not our own primary read of the paper's mathematical content).** The paper studies the Galois module structure of `𝒰_ψ/𝒞_ψ` and `(𝒰/𝒞)^ψ` for a nontrivial even character `ψ`, for abelian `k` of conductor not divisible by 8, "taking into account the case `2 | [k:Q]`" — i.e., explicitly treating a residual case of the `p=2` local-units-mod-cyclotomic-units structure problem left open by earlier work. Cites Coleman 1983 (*Local units modulo circular units*), Gillard 1979 (*Unités cyclotomiques, unités semi-locales et `Z_l`-extensions II*), Greenberg 1978 (*On 2-adic L-functions and cyclotomic invariants*), and the author's own 1999 paper on the same topic.

**Ring + direction.** `Λ`-module structure of `U/C` at `p=2`; no valuation direction; structural/existence result.

**Read status:** **abstract/summary only** (AI-extracted synopsis of the paper via WebFetch, not independently read in full by us — flagged per the hard rules; corroborates but does not itself certify the exact statements).

**Relevance:** confirms the `p=2` local-units-mod-cyclotomic-units problem was still being actively resolved as recently as 2024, i.e., is a genuinely non-classical, still-developing corner of the theory — consistent with, and amplifying, C.1's finding that the textbook treatment (Coates–Sujatha) simply excludes `p=2` from its main structure theorem.

### C.3 Kummer's lemma is classically an odd-`p` statement; no clean `p=2` analogue found

**Citation.** K. Conrad, "Kummer's Lemma" (lecture notes), https://kconrad.math.uconn.edu/blurbs/gradnumthy/kummer.pdf.

**Statement (transcribed, first line).** "KUMMER'S LEMMA. **Let `p` be an odd prime** and `ζ=ζ_p`..." — the lemma is stated (and, per its historical use in Kummer's proof of FLT Case I/II for regular primes, is only meaningful) for odd `p`: "if `p` is a regular prime and `u ∈ Z[ζ]^×` with `u ≡ a mod p` for some rational integer `a`, then `u=v^p` for some `v ∈ Z[ζ]^×`."

**Hypotheses.** `p` odd, `p` regular.

**Read status:** primary read of an exposition (not Kummer's original 1857 paper).

**COULD NOT RETRIEVE / negative result.** We searched explicitly for a stated "`p=2` analogue of Kummer's lemma" and for "units `≡1 mod 4`" as a named theorem (queries: `Kummer's lemma p=2 units congruent 1 mod 4 Hilbert cyclotomic field`, `Kummer's lemma statement p-th power unit congruent Vandiver p=2 analogue Hilbert theorem 90 mod 4`) and found **no citable source** stating a direct `p=2` counterpart in this exact form. What we can report with confidence is only the negative fact: Kummer's lemma as classically formulated is an odd-`p` statement (mod-`p` congruence structure genuinely needs `p` odd, since the residue field `F_p` argument underlying it is different in kind at `p=2`, where `F_2^×` is trivial). We did not find, and are not asserting, any specific "units `≡1 mod 4`" theorem — this should be treated as **unresolved by our search**, not as a confirmed absence in the literature.

**Relevance:** a genuine negative result — flags that "Kummer's lemma at 2" is not a simple substitution and should not be assumed to exist in the form the brief's phrasing suggests without further, more specialized search (e.g., directly in Washington's book §5.3–5.4 or in Iwasawa's original Z_2-extension papers, which we did not get primary-source access to in the time available).

---

## D. Cyclotomic units at 2-power conductor

### D.1 Sinnott's index formula at 2-power conductor, exact form (no extra 2-adic correction factor)

**Citation.** W. Sinnott, "On the Stickelberger ideal and the circular units of a cyclotomic field", *Ann. of Math.* 108 (1978), 107–134 — statement as transcribed **second-hand**, via M.-X. Luo, "Module Lattice Security (Part I): Unconditional Verification of Weber's Conjecture for `k≤12`", arXiv:2604.15858v2 (2026), §2.6, Theorem 2.1 (their numbering, attributed to Sinnott [26]).

**Statement (transcribed from Luo's paper).** With `K_k^+ = Q(ζ_{2^k}+ζ_{2^k}^{-1})`, cyclotomic units `ξ_a = (ζ^a-ζ^{-a})/(ζ-ζ^{-1}) = sin(πa/2^k)/sin(π/2^k)` for odd `1<a<2^k`, `C^+ = ⟨-1, ξ_a⟩ ⊆ O_{K_k^+}^×`:

> "Theorem 2.1 (Sinnott [26]). For `k≥3`, we have `h_k^+ = [O_{K_k^+}^× : C^+]`."

"Sinnott's formula converts the class number into the index of an explicit, finitely generated subgroup. In particular, `h_k^+ = 1` if and only if every unit in `O_{K_k^+}^×` is a product of cyclotomic units."

**Hypotheses.** `k≥3` (conductor `2^k≥8`); this is the *exact* index with **no extra factor** — contrast with the general Sinnott index formula for an arbitrary abelian field, which carries a rational factor `Q∈{1,2}` (the "notorious 2-adic factor" the item‑2 goal text of the brief refers to); at 2-power conductor and the maximal real subfield, that factor is 1.

**Ring + direction.** Index of subgroups of `O_{K_k^+}^×`; exact equality, not a valuation per se, but it directly controls the 2-part (indeed the *whole* part) of `h_k^+`.

**Read status:** **second-hand** (transcribed from a 2026 preprint's citation of Sinnott, not independently checked against Sinnott's 1978 paper by us). Should be corroborated against Washington Ch. 8 or Lang's *Cyclotomic Fields I* before being relied on for a proof step.

**Relevance to (T1)-(T4):** directly answers "are all units of `Z[ζ_{2^m}]^+` cyclotomic" — **yes, exactly when `h_k^+=1`** (which is Weber's conjecture, see D.2); this is the precise mechanism connecting Weber's problem to the brief's item-(viii) unit-factorization question.

### D.2 Weber's class number problem: the exact verified range (correcting/confirming the brief's own citation)

**Citation.** J. C. Miller, "Class numbers of totally real fields and applications to the Weber class number problem", arXiv:1405.1094 (2014).

**Statement (transcribed, primary read in full via PDF text extraction).**
> "Van der Linden [3] proved that the class number of `Q(ζ_128+ζ_128^{-1})` is 1, and, under GRH, proved that `Q(ζ_256+ζ_256^{-1})` has class number 1. However, ... his method could neither unconditionally prove that `Q(ζ_256+ζ_256^{-1})` has class number 1, nor could it be applied to `Q(ζ_512+ζ_512^{-1})`, even under GRH."
>
> "**Theorem 2.1.** The class number of the real cyclotomic field `Q(ζ_256+ζ_256^{-1})` is 1." [UNCONDITIONAL]
>
> "**Theorem 2.2.** Under the assumption of the generalized Riemann hypothesis, the class number of the real cyclotomic field `Q(ζ_512+ζ_512^{-1})` is 1." [GRH-CONDITIONAL]

**Indexing check.** `ζ_256=ζ_{2^8}` ⟹ `m=8` unconditional (Miller, building on van der Linden's unconditional `m≤7`); `ζ_512=ζ_{2^9}` ⟹ `m=9` **only under GRH**.

**Verdict on "we may be overstating it":** the brief's phrasing "Miller 2014 for `m≤8`" is **exactly correct, not an overstatement** — `m≤8` unconditional is precisely Miller's (and, combined with van der Linden's, cumulative) result. `m=9` is GRH-only, and `m≥10` was, as of 2014, entirely open.

**Ring + direction.** Class number (an integer), not a valuation; exact statement (equals 1).

**Read status:** primary read in full.

**Relevance to (T1)-(T4):** pins down exactly which conductors' worth of D.1's "all units are cyclotomic" is unconditionally known: `m≤8`.

### D.3 IMPORTANT UPDATE — a 2026 preprint claims unconditional verification to `m≤12` (unrefereed; flagged per house-fence spirit)

**Citation.** M.-X. Luo, "Module Lattice Security (Part I): Unconditional Verification of Weber's Conjecture for `k≤12`", arXiv:2604.15858v2, submitted 17 Apr 2026, revised 7 May 2026. Southwest Jiaotong University, School of Information Science and Technology. Category `cs.CR` (cryptography), single author.

**Statement (transcribed, Table 1 and abstract, primary read in full via PDF extraction).**
> Abstract: "Existing verifications for `k≥9` rely on Generalized Riemann Hypothesis (GRH). In this paper, we present the first unconditional proof for `k≤12`. Our method combines the Fukuda–Komatsu computational sieve, inductive structure of the cyclotomic `Z_2`-tower, and Herbrand's theorem."
>
> Table 1 (History of Weber's conjecture): `k≤5` classical (Weber, Bauer), GRH-free; `k=6` van der Linden, GRH-free; `k=7` Fukuda–Komatsu (also Cohn–Llorente), GRH-free; `k=8` Miller [23], GRH-free; `k=9,10,11,12` Fukuda–Komatsu, **conditional** on GRH; `k≤12` **this paper**, claimed GRH-free.

**Hypotheses / status flags.** This is a **very recent (≈4 months old at task time), single-author, unrefereed preprint in a cryptography (not number theory) arXiv category**, not yet corroborated by any second source we could find. Per the brief's house-fence rule (claims of resolving a famous open problem must be reported as "claimed, status X", never asserted as fact): **we report this as CLAIMED, STATUS UNVERIFIED / UNREFEREED**, not as an established extension of D.2. If independently confirmed, it would extend D.1's "all units are cyclotomic" conclusion (and hence the (viii) unit-factorization picture) to `m≤12`; until then, **`m≤8` (Miller 2014, peer-reviewed-equivalent, widely cited) remains the safe, citable bound**, exactly as the brief already has it.

**Read status:** primary read in full (PDF extraction), but the *content being reported* (the claim itself) is unrefereed — the read-status tag applies to our transcription accuracy, not to mathematical correctness of the claim.

**Relevance to (T1)-(T4):** a live update the brief's authors should be aware of, but not something we recommend relying on without independent verification.

### D.4 Cyclotomic units mod 2 / F_2-rank of `C/C²` — not retrieved

**Search performed.** `Ennola cyclotomic units mod 2 F_2-rank C/C^2 2-power conductor` (WebSearch). Result: only tangential hits (signature ranks of units, semi-local units mod cyclotomic units at `Z_2`-extensions — already covered in C.2 — and a general circular-units-at-prime-power-conductor paper we did not have budget to open). **No source found stating the `F_2`-rank of `C/C²` for `Q(ζ_{2^m})^+` or a "cyclotomic units mod 2/mod 4" congruence theorem in citable, transcribable form.**

**COULD NOT RETRIEVE.** This sub-question (explicitly flagged "Ennola on shelf" in the brief) needs direct access to V. Ennola's papers (1972, not on arXiv, likely only in print journals from that era) which we could not locate a free full text of in the time budgeted. Recommend: a dedicated pass through Ennola, "On relations between cyclotomic units", J. Number Theory 4 (1972), and Kobayashi/Sinnott-adjacent circular-units-at-prime-power papers (one hit found but unopened: "Circular units of abelian fields with a prime power conductor", kkms.org/kkms/2010/180206.pdf) if this sub-question is pursued further.

---

## E. δ-rings, q-de Rham, prismatic — at most three concrete identities (per instructions)

### E.1 The q-de Rham prism specializes exactly to `Z_2[ζ_2]` at `q=ζ_2` — matches our filtration-by-(q-1) picture

**Citation.** P. Scholze, "Canonical q-deformations in arithmetic geometry", *Ann. Fac. Sci. Toulouse* 26 (2017), no. 5, 1163–1192 (freely available lecture-notes version: https://people.mpim-bonn.mpg.de/scholze/Toulouse.pdf), §3, around Proposition 3.4.

**Statement (transcribed).** "Let `Φ_p(q) = [p]_q = (q^p-1)/(q-1)` [the `p`-th cyclotomic polynomial in `q`]. Note that by sending `q` to `ζ_p`, `Z[[q-1]]/Φ_p(q) = Z_p[ζ_p]`, where `ζ_p` is a primitive `p`-th root of unity." Together with Proposition 3.4's Frobenius lift `ϕ: R̂[ζ_p]→R̂[ζ_p]` extended by `ϕ(ζ_p)=ζ_p`.

**Hypotheses.** General prime `p` (`p=2` included; no restriction stated for this specific identification).

**Ring + direction.** `Z[[q-1]]` (our `Z_2[[U]]` with `q=1+U`), specializing at `q=ζ_p`; structural identity, no valuation direction.

**Read status:** primary read in full (PDF text extraction of the freely hosted lecture notes).

**Specialization to our filtration.** At `p=2`, `Φ_2(q)=q+1=[2]_q`, and `Z[[q-1]]/(q+1) = Z[ζ_2]=Z` (trivial); the interesting tower-level statement is really the iterated one — `Z[[q-1]]` filtered by the sequence `[2^a]_q = ∏_{0≤i<a}Φ_2(q^{2^i})`-type factorizations — evaluated at `q=ζ_{2^a}`, matching exactly the brief's "our filtration is by `(q-1)`, our objects are q-binomials at `q=ζ_{2^a}`" framing. **This is a direct, exact match of setting**, though Scholze's paper does not itself discuss our specific (iv)-(vi) identities — it supplies the ambient formalism, not a ready-made specialization of them.

**Relevance to (T1)-(T4):** confirms that (iv)-(vi) live natively in exactly the ring the prismatic literature studies (the q-de Rham prism `(Z_p[[q-1]], [p]_q)` at `q` a root of unity), suggesting this literature is the right home for a conceptual proof of (T2)'s `Q`-law, though we found no ready-made theorem there that specializes to it.

### E.2 The `Z_p^×`-action on `q` matches the classical Iwasawa-algebra action on `Z_p[[T]]` exactly

**Citation.** Scholze, op. cit., §6, Conjecture 6.1–6.2.

**Statement (transcribed).** "there is a semilinear `Z_p^×`-action on the Wach module `M_p`. For any `a∈Z_p^×`, this is semilinear with respect to the map `Z_p[[q-1]]→Z_p[[q-1]]` which sends `q` to `q^a = (1+(q-1))^a = ∑_{n≥0} \binom{a}{n}(q-1)^n`."

**Cross-check against the classical Iwasawa-algebra picture.** Compare directly to Sharifi's notes (§A.4 citation, Coleman-power-series section): "The completed group ring `Z_p[[Z_p^×]]` acts on `Z_p[[T]]` via the continuous `Z_p`-linear action under which `a∈Z_p^×` maps `T` to `(1+T)^a - 1`." **This is the identical action**, `q=1+T`, `q^a=(1+T)^a`. So Scholze's `γ_a` (q-de Rham) and the classical `Z_p[[Z_p^×]]`-action used to build Coleman's `𝓁_p`/Coates–Wiles homomorphism (§A.4) are the same operation, stated in two different modern/classical vocabularies.

**Hypotheses.** `a∈Z_p^×`; general `p`.

**Ring + direction.** `Z_p[[q-1]] = Z_p[[T]]`; structural (group action), no valuation direction.

**Read status:** primary read in full for both halves of the comparison (Scholze §6, Sharifi §2.5, both PDF-extracted and quoted above).

**Relevance to (T1)-(T4):** a genuine, verifiable bridge between the "our Galois group `(Z/2^m)^× = ⟨-1⟩×⟨3⟩`" dictionary entry (already used in "What we have used" #1) and the prismatic `γ_a`-action language, suggesting the dilation-Galois-action half of our machinery is literally the restriction of the prismatic `Z_p^×`-action to integer `a`.

### E.3 δ-ring Frobenius identity — general definition, not yet a specific q-Lucas/(iv)-(vi) match

**Citation.** B. Bhatt & P. Scholze, "Prisms and prismatic cohomology", *Ann. of Math.* 196 (2022), 1135–1275 (arXiv:1905.08229) — statement via search-result summary, **not independently read in full by us this session**.

**Statement (as summarized, standard and uncontroversial).** "A δ-ring is a pair `(R,δ)` where `R` is a commutative ring and `δ:R→R` a map of sets such that the associated `φ(x):=x^p+p·δ(x)` is a ring homomorphism `R→R` lifting Frobenius on `R/p`."

**Hypotheses.** General δ-ring, general `p`.

**Ring + direction.** Abstract δ-ring; structural definition, matches the brief's item-5 framing (`φ(x)=x^p+p·δ(x)` "in shape") exactly at the level of the *definition*.

**Read status:** **second-hand** (search-engine summary of the paper's definitions, not our own primary reading of Bhatt–Scholze's PDF this session — we did not have budget remaining to fetch and extract this 140-page paper). This is the standard, uncontroversial definition of a δ-ring (it also appears, identically, in many other sources), so confidence in the statement itself is high even though our reading of *this specific paper* is second-hand.

**Not found / honesty note.** We did **not** find, in the time budgeted, an exact citable statement in this literature phrased as "q-Lucas as a statement about `φ`" or "q-binomials as q-divided powers" specifically. We report the general δ-ring definition (which our (iv) visibly instantiates, per the brief's own observation) but decline to manufacture a more specific match — this is exactly the "at most three, do not invent" instruction being respected by *stopping at two solid identities plus this one general-definition confirmation*, rather than forcing a third specific theorem we could not verify.

---

## FIVE-LINE EXECUTIVE SUMMARY

1. **Question 1 = YES, exactly.** 𝒩 in (iv) is Coleman's norm operator `N` for `f(X)=(1+X)²-1` on `Z_2[[U]]`, verified letter-for-letter against Coates–Sujatha (2006) Prop. 2.2.3 and independently against Anderson's (2005) general Lubin–Tate formula; the "no Frobenius twist" form (`Nf=f`, not `f^φ`) is exactly right for our `H=k=Q_2` case — but the *interpolation theorem* (norm-coherent units ↔ fixed points of N) is not automatically applicable to our non-unit `e_j`'s, and no source addresses whether our specific self-similar `T_h` family is norm-coherent.
2. **Question 2: the shape `5h/2-6` is NOT the Iwasawa `μp^n+λn+ν` shape** — its "exponential" coefficient `5/2` is non-integer (violating the very definition of a Weierstrass-preparation `μ`) and it has no linear-in-`a` term, whereas Ferrero–Washington forces `μ=0` for the classical arithmetic objects of this tower; the Weierstrass preparation theorem itself (Coates–Sujatha Thm. 2.1.3 = Hida Thm. 11.3, verbatim-compatible) is confirmed as printed and does directly support the "distinguished polynomial × unit" reading of the brief's item (viii).
3. **`p=2` genuinely breaks the standard Iwasawa module-structure machinery** at an identifiable, citable step (Coates–Sujatha's Appendix requires "`p` odd" precisely to build the idempotent eigenspace decomposition of `Λ(G)`), and the `p=2` local-units-mod-cyclotomic-units problem was still being resolved as late as 2024 (Tsuji) — this is real, sourced pathology, not folklore.
4. **Weber's problem: Miller 2014's `m≤8` unconditional is exactly right, not an overstatement** — but flag a brand-new (April/May 2026), unrefereed, single-author `cs.CR` preprint (Luo, arXiv:2604.15858) claiming unconditional `m≤12`, reported here as CLAIMED/UNVERIFIED per the house-fence rule, not as established; Sinnott's index formula at 2-power conductor is confirmed exact (`h_k^+=[O^×:C^+]`, no extra 2-adic factor) for `k≥3`, second-hand via the same 2026 preprint's citation.
5. **q-de Rham/prismatic:** two solid, primary-read matches (the q-de Rham prism specializes exactly to `Z_p[ζ_p]` at `q=ζ_p`; the prismatic `Z_p^×`-action `q↦q^a` is identical to the classical Iwasawa-algebra action `T↦(1+T)^a-1`), but no specific "q-Lucas as φ" theorem was found to specialize to (iv)-(vi) — reported honestly as not found rather than manufactured.

---

## COULD NOT RETRIEVE (register)

- **de Shalit's book** (*Iwasawa theory of elliptic curves with complex multiplication*, Academic Press 1987) — not on arXiv, no free full text located; we could not independently verify its Chapter I statement of the Coleman map/norm operator. All Q1 findings instead rest on Coates–Sujatha (2006), Anderson (2005), Sharifi (2018), Zhao (2023) — three independent modern sources giving the identical formula, which we consider adequate corroboration in de Shalit's absence, but the brief's specific request to check de Shalit's own wording is **not fulfilled**.
- **Lang, *Cyclotomic Fields II*** — not located in free full text; not consulted.
- **Washington, *Introduction to Cyclotomic Fields*, Ch. 13** — not independently read; all citations to it here are second-hand (via Hida's lecture notes, which cite "Theorem 13.3" for the general Iwasawa asymptotic formula — note this is a different number from the brief's guessed "13.13/13.14/13.15", so the brief's own citation guess should be corrected to Theorem 13.3, but even this correction is itself second-hand and should be checked against the physical book before use).
- **Sinnott 1978/1980 original papers** — not independently read; the exact-index statement (D.1) is transcribed second-hand via a 2026 preprint's citation of it. Should be corroborated against Washington Ch. 8 or Lang before relying on it for a proof step.
- **Ennola's papers (1972)** on cyclotomic units mod 2/mod 4 and the `F_2`-rank of `C/C²`, and the general "Kummer's lemma at 2 / units ≡1 mod 4" question — no citable source found (§D.4, §C.3); genuinely unresolved by our search, flagged as a negative result with the exact queries used, not as a confirmed absence in the literature.
- **Bhatt–Scholze, "Prisms and prismatic cohomology"** — 140-page paper, not fetched/read in full this session; the one citation given (§E.3, the δ-ring definition) is second-hand via search summary, though it is a standard, low-risk definition.
- **A specific "q-Lucas as a statement about φ" or "q-binomials as q-divided powers" identity** specializing to our (iv)-(vi) — actively searched for, not found; reported as not found rather than invented (§E.3).
- **Coleman's original 1979 and 1983 papers** — only the Springer-hosted PDF's abstract/front matter was reachable via WebFetch (paywalled full text); all statements attributed to Coleman here are via secondary expositions (Coates–Sujatha, Anderson, Sharifi, Zhao) that themselves cite exact theorem/corollary numbers from the originals (Thm. 11, Cor. 12 of Coleman 1979, per Zhao's citation) — we did not verify those numbers against Coleman's own paper directly.
