# R300 — IS THE SPORADIC LATTICE AN IDEAL LATTICE? THE ζ-STABILITY TEST

Brief: `notes/BRIEF_R300_zeta_stability.md`, committed **before** the round at 19c5ec6
(second brief under R298's remedy, after ad0fb2f).
Verification: `experiments/r300_ideal_lattice_zeta_stability.py`, transcript `..._out.txt`
(exit 0, **47 checks, zero inconsistent**). Pure stdlib — no numpy, no sympy, no fpylll,
no Wolfram (unauthorized). Shares no code with r297 or r299.
Cell owned: **(n, m) = (32, 8)**. R301 owns (128, 2) and the cost model; not touched here.
Every number re-derived from its defining source (R289); nothing crosses the boundary.

---

## THE ONE-LINE VERDICT

> **THE LATTICE IS AN IDEAL LATTICE — Λ₁ IS A PRIME IDEAL OF Z[ζ₃₂] OF NORM EXACTLY p —
> AND THAT BUYS THE CONJECTURE NOTHING, BECAUSE THE SPORADIC LOCUS IS NOT CUT BY THE
> LATTICE BUT BY THE COMPATIBILITY RELATIONS, WHICH ARE NOT LINEAR.**

Both of the brief's pre-registered kills **failed to fire**, and the conjecture is
**REFUTED anyway**, at a place the brief did not look. What survives is the *opposite
polarity* to what was wanted: λ₁ is a **certificate of ABSENCE**, never of presence.

---

## 1. THE NORM QUESTION — SETTLED FIRST, FROM THE OWNING ROW'S OWN DEFINITION

The owning row is the banked THM
`THE.SPORADIC.SOLUTION.IS.A.NONZERO.SHORT.LATTICE.VECTOR.AND.THE.TWO.CONDITIONS.LIVE.IN.DIMENSIONS.SIXTEEN.AND.EIGHT`.
Quoted, its own words, no inference from the word "short":

> `c_r = [r in S] - [r+16 in S] in {-1,0,1}` (the antipodal DIFFERENCE)
> compatibility: `a_r = c_r mod 2`, `|c_r| <= a_r`, `|S| = sum_r a_r`
> "the box `{-1,0,1}^16` holds `3^16` points, so about `3^16/p` lie in `Lambda_1`"

**The row fixes no inner product.** Its "short" is (i) a **coordinate box** — the
ℓ^∞ unit ball — and (ii) a **weight budget** `|S| = Σ a_r = m`. Neither is Euclidean.
So the brief's pre-registered kill looks live.

**IT IS A FALSE DICHOTOMY, AND THAT IS THE ROUND'S FIRST FINDING.** Because the
antipodal *difference* is forced into `{-1,0,1}` **by its own definition**, on the legal
set the two candidate norms are *the same function*:

    for c ∈ {-1,0,1}^d :   ‖c‖₂²  =  wt(c)   identically.

So Hamming-short and Euclidean-short are not rival readings here; they coincide. The
Euclidean reading is not an import — **it is the row's own weight budget, read as a norm.**
Legality solved exactly from the compatibility relations: `w + 2k = 8`, `0 ≤ k ≤ 16−w`, so

    legal weights  w ∈ {0, 2, 4, 6, 8},   hence  **B² = 8**, i.e. B = 2√2,

and the observed sporadic nuclei have `‖c‖₂² = wt ∈ {4, 8}` at the eight hot primes.

**NORM VERDICT: NOT REFUTED — and not for the reason the conjecture needed.** The
coincidence is *exactly as wide as the box and no wider*: off the box they differ
(`c = (2,0,…,0)` has wt 1 and `‖c‖² = 4`), and λ₁ is a statement about the **whole
lattice**, not the box. That gap is §4–5's business, and it is where the round turns.

---

## 2. THE LATTICES, COVOLUME BY DETERMINANT

`Λ₁ = {c ∈ Z¹⁶ : Σ c_r ζ₀^r ≡ 0 mod p}`, `Λ₂ = {b ∈ Z⁸ : Σ b_s η₀^s ≡ 0 mod p}`, `η = ζ²`.
Explicit bases produced (HNF from the kernel), and **covolume = p verified by exact
fraction-free determinant at all 23 primes in both dimensions** — by determinant, not by
citation, as the brief required. `ζ₀` verified of exact order 32 with `ζ₀^16 = −1`
(i.e. `Φ₃₂ = X¹⁶+1` holds at it) at every prime. Every sporadic verified to give
`c ∈ Λ₁` **and** `b ∈ Λ₂`.

Window re-derived from scratch: `p ≡ 1 mod 32` in `[n², 4n²] = [1024, 4096]` — **23 primes**;
`N_sp ∈ {0,1}`; hot at exactly **1153, 1217, 1249, 1409, 2113, 2689, 3457, 4001**; fibre
60 hot / 28 cold; `Λ₀ = 28 = C(8,2)`. All eight, the 23, the 60/28 and the 28 re-derived,
none carried.

---

## 3. THE ζ-STABILITY TEST — **PASSES**

Multiplication by ζ is the negacyclic shift `c ↦ (−c₁₅, c₀, …, c₁₄)` on `Z[X]/(X¹⁶+1)`.
Applied to all 16 basis rows at all 23 primes: **`ζ·Λ₁ ⊆ Λ₁`**, and likewise
**`η·Λ₂ ⊆ Λ₂`** (8 rows, 23 primes). So both are **ideals**, and they are identified:

    Λ₁ = ker( Z[ζ₃₂] → F_p , ζ ↦ ζ₀ ) = (p, ζ − ζ₀),

a **prime** ideal above p (p ≡ 1 mod 32 splits completely; 16 primes each of norm p),
with `N(Λ₁) = [Z¹⁶ : Λ₁] = p` — the index, already verified as the determinant. Proper
and nonzero at every prime.

It passes, and it **passes trivially**: the defining condition `Σ c_r ζ₀^r ≡ 0` is
preserved by multiplying by `ζ₀`. **The brief's second candidate kill — "the lattice may
sit in Z^d with no ring action at all" — is REFUTED.** So both pre-registered kills miss.

---

## 4. λ₁ EXACTLY, AGAINST BOTH BOUNDS

Canonical embedding on `K = Q(ζ₃₂)`, `d = 16`: `‖x‖²_can = Σ_σ |σ(x)|² = Tr(x x̄) = 16·Σ c_r²`
(the cross terms `r−s ∈ [−15,15]` hit `0 mod 16` only at `r = s`). **Verified numerically.**
So the coefficient lattice *is* the canonical lattice scaled by `√d`, the scale-free ratio
`λ₁/covol^{1/d}` is the same in either, and I work in coefficients throughout with
`Q := ‖c‖₂²`.

- **AM-GM ideal lower bound**: `16 Σc² ≥ 16(Π|σx|²)^{1/16} = 16|N(x)|^{1/8} ≥ 16 p^{1/8}`,
  so **`Q ≥ p^{1/8}`**.
- **Minkowski/Hermite upper bound**: `Q ≤ γ₁₆ · p^{1/8} = 4 p^{1/8}` (`γ₁₆ = 4`, Barnes–Wall).

Exactly a factor `γ₁₆ = 4` apart in `Q`, i.e. **a factor 2 in λ₁**. λ₁ computed **exactly**
(own LLL over `Fraction` + Fincke–Pohst enumeration; dimensions 16 and 8), and both bounds
verified to hold at all 23 primes in both lattices.

| | value |
|---|---|
| **λ₁²(Λ₁) over the window** | **4 or 5** (never 3, so the AM-GM floor is not attained) |
| λ₁²(Λ₂) over the window | 7, 8, 9, 10 |
| AM-GM lower bound `p^{1/8}` | 2.414 … 2.820 |
| Hermite upper bound `4p^{1/8}` | 9.656 … 11.281 |
| measured `Q/p^{1/8}` | 1.418 … 1.988 |

So the true λ₁ sits at **1.42–1.99×** the ideal lower bound — comfortably better than the
guaranteed factor 2, and **the pinning is real**: the brief's step-3 antecedent is true and
its "λ₁ pinned from both sides" consequent is *correct*.

### 4b. WHAT λ₁ ACTUALLY SEES — AND MY OWN ERROR, RECORDED NOT EDITED OUT

    λ₁² = 4 : 11 primes, **8 hot** → 1153* 1217* 1249* 1409* 2113* 2273 2593 2689* 3137 3457* 4001*
    λ₁² = 5 : 12 primes, **0 hot** → 1601 1697 1889 2017 2081 2657 2753 3041 3169 3329 3361 3617

I first wrote the derivation *"every hot prime carries a weight-4 sporadic, hence λ₁² ≤ 4"*.
**FALSE, and my own check caught it**: only **3 of 8** do (1249, 2689, 4001); five carry
only weight-**8** sporadics. I record it rather than deleting it, per R299g.

**The repair is a banked row, not a patch.** R299's angular place records the form of every
nucleus: `c = ζ^a v` (`Σc² = 4`) or `c = ζ^a(i−1)v` (`Σc² = 8`), `i = ζ⁸`. **Tested rather
than cited**: `(X⁸−1)^{-1} = −(X⁸+1)/2` in `Q[X]/(X¹⁶+1)` (since `y = X⁸` has `y² = −1`),
so the division is exact and checkable. Every weight-8 nucleus **is** `(i−1)` times an
integral vector, and that vector has **`‖v‖² = 4` at every hot prime**. So:

> **N_sp(32,8,p) ≥ 1  ⟹  Λ₁ contains a vector of norm² exactly 4  ⟹  λ₁²(Λ₁) ≤ 4**,
> and with the **AM-GM ideal lower bound** `λ₁² ≥ p^{1/8} > 2.41` on this window,
> **N_sp ≥ 1 ⟹ λ₁²(Λ₁) ∈ {3, 4}**.

**It is the ideal structure that closes the interval from below. That is the one thing it
buys — and it buys it in the EXCLUSION direction.** Contrapositive:

> **λ₁²(Λ₁) = 5 CERTIFIES N_sp = 0.** 12 of 12 such primes are cold. **Exclusion power
> 12/15 = 0.800** of the cold primes, 3 undecided (2273, 2593, 3137), **0 false negatives.**

**NOT sufficient**, and no significance is claimed: because the implication is *derived*,
the 8-for-8 agreement is a **theorem and not evidence** — it could not have come out
otherwise. The exact hypergeometric tail `C(11,8)/C(23,8) = 3.365e−04` is computed in the
transcript and **deliberately not quoted as a p-value: it would be testing a tautology.**
The only empirical quantity is the certificate's **bite**, above.

**This is the opposite polarity to the brief's conjecture, which wanted λ₁ to FORCE EXISTENCE.**

---

## 5. THE CUTOFF B AGAINST λ₁ — **sign(B − λ₁) IS POSITIVE AT ALL 23 PRIMES**

`B² = 8` (derived in §1), `λ₁² ∈ {4,5}`, so `B² − λ₁² = +4` or `+3`, **positive everywhere**.
And the two bounds **straddle** the cutoff at every prime: `p^{1/8} < 8 < 4p^{1/8}` — 23 of 23.

**So the pinning, though real, cannot decide the question.** The Euclidean criterion says
"a lattice vector shorter than the cutoff exists" at **every** prime, while `N_sp = 0` at
**15 of 23**. The criterion **over-predicts 23 against 8.**

---

## 6. THE MINKOWSKI EXISTENCE-FORCING CRITERION — BANKED SEPARATELY, AND **TRUE BUT VACUOUS**

The brief's step 5 asked this be banked whatever else happened. Made precise and *tested*
rather than asserted. In the row's own ℓ^∞ norm, `λ₁^∞ ≤ 2(covol/vol K)^{1/d} = p^{1/d}`:

| lattice | d | radius `p^{1/d}` over the window | forced |
|---|---|---|---|
| Λ₁ | 16 | 1.554 … 1.679 | a nonzero `c ∈ {−1,0,1}¹⁶ ∩ Λ₁` at **every** prime |
| Λ₂ | 8 | 2.414 … 2.820 | a nonzero `b ∈ {−2..2}⁸ ∩ Λ₂` at **every** prime |

Witnesses exhibited at all 23 primes. It is a **genuine unconditional theorem with no
census**. And it **forces nothing about sporadics.** Counted exhaustively (meet-in-the-middle
over both halves), the vectors satisfying the *whole* of the legal predicate — nonzero,
in Λ₁, `‖c‖_∞ ≤ 1`, weight even and ≤ 8 — number

    960 … 3648 per prime,  at hot and cold primes alike  (cold p = 1601: 2560, and N_sp = 0).

**MINKOWSKI VERDICT: TRUE, AND VACUOUS ON THIS OBJECT.** The reason is **not the norm**.
"Sporadic" is not membership in either lattice's box; it is *simultaneous* membership under
the **compatibility relations**

    a_r = c_r mod 2,   |c_r| ≤ a_r,   Σ_r a_r = m,   b_s = a_s − a_{s+8},

which couple c and b through a **single a** and are **not linear**. So the sporadic locus is
**not a lattice, not a coset of one, and not an intersection of two** — and a lattice
existence theorem cannot be a criterion for it. **This, not the norm, is what kills the
conjecture.**

---

## 7. R296 SEPARATOR PROMPT — RUN ON *THIS* ROUND'S CENTRAL MOVE

The brief cited this rule and R299 recorded that my last brief cited it and then failed to
run it. Run here, on the composition this round actually attempted.

- **Predicate A**: `c` is a nonzero vector of Λ₁ with `‖c‖_∞ ≤ 1` and `wt(c)` even ≤ 8.
- **Predicate B**: `S ⊂ Z/32`, `|S| = 8`, `p₁ ≡ p₂ ≡ 0 mod p`, not char-0 vanishing.

**Object satisfying A and not B, exhibited**: at the cold prime `p = 1601`,
`c = (0,0,0,−1,0,0,−1,0,−1,−1,−1,−1,0,−1,0,1)` — in Λ₁, `‖c‖_∞ = 1`, `wt = 8 = ‖c‖₂² ≤ B²`.
A holds; **B has no witness at all at this prime**. And A is not merely satisfiable but
**massively** satisfiable — 2560 witnesses there against `N_sp = 0`, 3040 at hot 1153
against `N_sp = 1`. The predicates differ by orders of magnitude, not a constant.

**Object satisfying B and not A: none** — B ⟹ A (§2). So the implication runs **one way only**:

    sporadic  ⟹  short vector of the ideal lattice
    short vector of the ideal lattice  ⇏  sporadic

**THE COMPOSITION IS FORBIDDEN IN THE DIRECTION THE BRIEF NEEDED** (a lower bound on N_sp,
a forcing criterion). It is licensed only in the direction giving an **upper** constraint on
sporadics — which is the direction harith does not need. This is also exactly why §4b's
surviving result has exclusion polarity: it is the licensed direction, and nothing else was
ever available.

---

## 8. R297 OVER-MERGING CONTROL — **IT FAILS**

Enlarge the ideal-lattice frame to `n = 16`. Re-derived: the `n = 16` window has 15 primes;
at every one, Λ₁ ⊂ Z⁸ has covolume p and is ζ-stable — **the entire construction goes
through verbatim** — and `N_sp = 0` at all fifteen (banked, and consistent with R299).

**It fits equally well and the phenomenon is absent.** By R297's own control that is the
diagnostic signature of **a frame that is FITTING rather than EXPLAINING**: the ideal
structure is a property of the **ambient** — any `p ≡ 1 mod n` gives split primes of norm p
in `Z[ζ_n]` — and carries **no information about the sporadic sector**. **THE CONTROL FAILS.**
The frame is real mathematics and it is not about sporadics.

---

## CITATION AUDIT OF THE BRIEF — **I LOOKED** (R298's addition)

Twelve checkable citations. **Four load-bearing errors, seven correct, one unverifiable.**

**ERRORS.**

1. **THE MOTIVATING PREMISE IS INVERTED — THE BRIEF'S WORST ERROR.** The brief says
   *"Geometry of numbers is a DETERMINISTIC counting tool, which is exactly the type the
   probabilistic frame could not supply."* The corpus has adjudicated geometry of numbers
   **three separate times, all against**:
   - `notes/THE_RESIDUE.md` §5 lists it under **EXCLUDED TOOL CLASSES**: *"lattice is
     unimodular on (1−γ)n free coordinates; bound 3^{(1−γ)n}, and it is attained."*
   - `notes/archimedean_smart_sharpening.md` Technique 3 grades Bombieri–Vaaler /
     geometry of numbers **REDUCES → INADMISSIBLE on the p-side**, with the reason
     *"Adding a 𝔭-adic constraint makes the adelic-Minkowski count return
     (volume)/p^{#constraints} = C(n,m)/p^w = the ANNEALED zeroth moment. Successive minima
     are a VOLUME/mean statement, never max_z."*
   - `notes/collision_code_MDS.md`: *"Geometry of numbers in Box ∩ Λ — Open; **Minkowski
     existence doesn't forbid, need counting**."*

   So the tool is graded **INADMISSIBLE precisely because it returns the ANNEALED count** —
   i.e. it is **not** the deterministic tool the brief claims it is, and the claimed contrast
   with the probabilistic frame is exactly backwards. This is the **INVERTED** kind (R280,
   R299): *cited FOR what the corpus REFUSES.* **And my §6 independently re-derived the
   recorded reason at (32,8), from scratch, having found the expulsions only afterwards.**
   The round therefore **confirms a banked expulsion by fresh measurement.**

2. **"Wherever the band's cutoff exceeds the Minkowski radius, the gap FAILS
   unconditionally, with no census."** **FALSE as stated, and measured false.** The cutoff
   exceeds the Minkowski radius at **all 23** primes and the gap fails at **8**. This was the
   brief's one claimed *surviving* theorem, and `collision_code_MDS.md` had already recorded
   the exact defect — *"Minkowski existence doesn't forbid, need counting"* — before the round.

3. **"With N(I) = p this MATCHES Minkowski up to a constant"** presented as a general fact
   about ideal lattices. It is **true here and not in general**: the AM-GM bound is a
   *canonical-embedding* statement while "covolume p" is the *coefficient* lattice, and the
   two are commensurable only because `Z[ζ_{2^k}]` has canonical Gram `= d·I` in the power
   basis (verified in §4). For general K the covolume carries `√|d_K|`, which does not
   cancel. Load-bearing for the *generality* of the "pinned from both sides" claim.

4. **"the 44"** in the R289 re-derivation list. The 44 is R297's reflection-paired orbit
   count at **(16,4)**; this round is **(32,8)**. It is a residue of the *same* conflation
   R299 diagnosed four instances of in the previous brief — **the fifth instance**, and it
   made it into the brief that cites R299's diagnosis of it.

**UNVERIFIABLE.** *"'first bound on V via geometry of numbers' has been sitting unactioned
as a consultation item."* No such consultation item exists in `notes/` — grep finds the
phrase only in the brief itself, and the sole open V register (`HANDOFF_20260806B.md`) reads
*"V(n,t,q) beyond the measured range"*, with no geometry-of-numbers content.

**CORRECT (seven).** R299's recovered THM quoted verbatim; covolume p and dimension d;
the AM-GM ideal bound `λ₁ ≥ √d·N(I)^{1/d}` as a canonical-norm statement; the pre-registered
norm kill correctly *identified as the most likely one to matter* (it was the right place to
look, even though the answer was "false dichotomy"); R296, R289, R297 and R298's rules all
correctly stated and correctly binding; R299f's diagnosis of the previous brief.

**NO RULE IS MINTED.** Error 1 is R280/R299's INVERTED kind, error 4 is R299's conflation,
errors 2–3 are ordinary over-statement. What *is* new and worth one sentence: **error 1 is
the first instance where the round's own independent computation re-derived the very reason
the corpus had already recorded for expelling the tool.** That is the detector working from
the object rather than from the ledger, and it argues the expulsions are load-bearing rather
than decorative. It is a fact about the corpus, not a new failure mode. Per R297e/R298e/R299f
I decline to mint.

---

## THE OVER-MERGING CONTROL ON MY *OWN* SURVIVING RESULT

§4b's exclusion certificate is the only thing this round adds. Enlarge it: does
"λ₁²(Λ₁) = 5 ⟹ N_sp = 0" fit no worse at `n = 16`? There `N_sp = 0` at **all** 15 primes, so
*every* criterion whatsoever has perfect exclusion power and the enlarged fit is **vacuously
no-worse**. **The control is INCONCLUSIVE at the only available enlargement, and I say so
rather than claiming a pass.** The certificate's evidence is 23 primes at one cell.

---

## WHAT WOULD KILL §4b's CERTIFICATE

The derived half (`N_sp ≥ 1 ⟹ λ₁² ≤ 4`) rests on **every nucleus having the form
`ζ^a v` or `ζ^a(i−1)v` with `‖v‖² = 4`** — R299's angular place, re-tested here at 8 of 8.
A hot prime whose nucleus has `‖v‖² > 4`, at any cell, breaks the derivation immediately.
The empirical half (bite) dies if `λ₁² = 5` stops occurring — which it must as `p` grows,
since `λ₁² ≤ 4p^{1/8}` is the *only* upper bound and `p^{1/8} → ∞` slowly while `λ₁²` is an
integer: **the certificate's bite is a small-p phenomenon and should not be extrapolated.**

---

## LEDGER / GATES / BIT-GAIN

**Counting law.** Nothing here supplies a count reduction on harith. The ideal structure is
ambient (fails the over-merging control); the Minkowski half is true and vacuous; the
exclusion certificate is **prime-SELECTING at a toy cell**, which is precisely the category
R288 established owns **zero bits**. Worse, it is **prize-INFEASIBLE by construction**:
evaluating it requires solving SVP exactly in dimension `φ(n)/2 = 2^{v−2}`, which at the
prize is dimension `2^18`. No bound on `N_sp`, `TARGET.N8`, `Λ_max` or `V` is produced or
improved. **BIT-GAIN 0.0000. NO ROUTE MINTED.**

**Rendering-map law.** No rendering map invoked — every object is an integer vector, a
lattice, an ideal of `Z[ζ_{2^k}]`, a subset of `Z/n`, or a rational polynomial mod `X¹⁶+1`.

**Gate counts derived fresh** (not carried, and re-derived from `corpus/ledger.json` rather
than read off a handoff): counting law **395** applications / **0** passes; rendering map
**50** invocations / **0** maps. Ledger **788 → 791** (+3 claims, **5 typed edges**), lint
**0 problem(s) / 791 claims**.

**Views**: the corruption is **still live and was measured, not assumed**. After this round's
`add_claim`/`add_link` calls the MCP's stale `build` module rewrote `corpus/views/ATLAS.md`
losing entries of **every** link kind against HEAD — `needs` 414→407, `identity` 452→446,
`analogy` 65→62, `bounds` 104→102, `implies` 115→114, `equivalence` 94→93 — *while this round
ADDED five edges*. **The regenerated views are reverted and are NOT in this commit** (R299h;
R298 committed exactly this). Ledger only, and the ledger was queried directly for all typed-link
structure throughout.

---

## ADDENDUM (post-round, answering the coordinator's three questions)

No new round; no new measurement beyond arithmetic on numbers already banked here.

### THE CONTAINER IS NON-EMPTY EXACTLY IN THE harith REGIME — the whole class dies

The coordinator's reading of the polarity is **correct**: exclusion transfers through
containment for free (Sporadic ⊆ C ⟹ C = ∅ ⟹ no sporadic), existence does not, and that is
precisely why §6's Minkowski half came out vacuous while §4b's certificate survived. It also
survives contact with the nonlinear compatibility relations without difficulty — containment
does not care how the subset is cut.

**And that is exactly what kills it.** Drop the compatibility relations and the container is

    C = { c ≠ 0 ∈ Λ₁ : ‖c‖_∞ ≤ 1, wt(c) even ≤ m },   |C| ≈ ( Σ_{w even ≤ m} C(φ(n),w) 2^w ) / p

— a lattice point count in a box, i.e. **the annealed count of the relaxed problem**, and it
concentrates (box lattice counts do) where the true count *condenses*. Checked against §6's
exhaustive enumeration at (32,8): predicted 3328 / 2397 / 959 at p = 1153 / 1601 / 4001
against measured 3040 / 2560 / 992. So:

> **`C = ∅`  ⟺  Σ_{w even ≤ m} C(φ(n),w)·2^w  <  p  ⟺  the annealed count is < 1.**

That is *precisely* the condition under which the plain first-moment / union bound already
proves `N = 0` with no lattice theory at all. Worked both ways:
- **(128,2)**: `1 + C(64,2)·4 = 8065` against `p ≈ 2^14…2^16` → `|C| ≈ 0.12`. Container
  typically **empty**, certificate fires — and the first moment already gave it.
- **(32,8)**: `3.84e6` against `p ≤ 4096` → `|C| ≈ 10³`. Container never empty (measured
  960–3648 at all 23 primes), certificate silent.
- **prize**: banked `E[N] = 2^60906`. Container non-empty **by ~60,906 bits.**

**THE RELAXATION BARRIER: a containment certificate is non-vacuous only where it is
unnecessary, and vacuous exactly in the regime harith is defined by.** It adds nothing
anywhere. This kills not this lattice route but the whole class of "relax to a container,
show the container is empty" arguments, by **cardinality** — the same move R290 used on S(P).
It also retro-explains every negative in this round at once: the Minkowski half, the failed
over-merging control, and the 23-against-8 over-prediction are one fact.

### THE INFEASIBILITY GRADE WAS ATTACHED TO THE WRONG QUANTITY — and correcting it makes it worse

The coordinator is right that an exclusion certificate needs only a **lower** bound on λ₁, and
that for an ideal lattice that comes from the norm with no SVP. So my "prize-infeasible on
exact SVP in dimension 2^18" grade is **misattributed**. The correct grade is **feasible and
vacuous**, which is strictly worse news and more useful: infeasible invites a better
algorithm; vacuous closes the question.

The cheap certifiable bound is `Q ≥ p^{2/φ(n)}`. The certificate needs `Q > T`, `T` the max
legal weight (`T = 4` sharp at (32,8), `T = m` in general). It fires iff **`p > T^{φ(n)/2}`** —
while the corpus's own window convention is `p ≈ n²`. **Doubly exponential in v against
quadratic. Named shortfall, in bits of p:**

| cell | φ(n) | T | need `log₂p >` | window ceiling `log₂4n²` | **shortfall** |
|---|---|---|---|---|---|
| (32,8) | 16 | 4 (sharp) | 16 | 12 | **4 bits** (p must be 16× the window ceiling) |
| (32,8) | 16 | 8 (robust) | 24 | 12 | **12 bits** |
| (128,2) | 64 | 2 | 32 | 16 | **16 bits** |
| prize `n=2^20` | 524288 | 2 | 262144 | 42 | **262,102 bits** |

And what the cheap bound actually delivers at the prize: `Q ≥ 2^{128/524288} = 1.000169` —
**"λ₁ has at least one nonzero coordinate", the trivial bound for an integer lattice.** The
ideal structure buys nothing asymptotically because `N(I)` stays a **single prime** while the
dimension explodes; `p^{1/d} → 1`. The owning row's own note already said this in one clause —
*"dimension grows while covolume stays a single prime"* — and this is the quantification of it.

**Note the shortfall is real even at n = 32**: §4b's certificate fired only because I solved
SVP **exactly** (λ₁² = 5 measured, against a cheap bound of 2.41 versus threshold 4). The cheap
bound certifies **nothing, at any cell in the corpus's window convention, ever.**
