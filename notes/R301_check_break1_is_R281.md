# R301-CHECK — BREAK 1 is R281's bound, and BREAK 1 is already discharged

A check, not a round. Verification: `experiments/r301_check_break1_identity.py` (+ `_out.txt`).
R296's separator prompt was run **before** any conclusion, because four briefs in this arc have
been burned by two objects sharing a shape or a numeral across different cells.

---

## The one-paragraph answer

**The coordinator's observation is correct. This is not the fifth instance of the conflation —
it is the same object, and no separating configuration exists.** But the practical conclusion is
neither of the two the question offered. BREAK 1 is **not** a mathematical debt and **not** a
formalization debt: **it is already discharged, at row 1, unconditionally, in Lean.** The ledger
row `BEYOND.JOHNSON.TWO.LEMMAS.SHORT` is **stale, and contradicts its own home file**, and lint
cannot see it because lint checks that the anchor string *exists*, not that the home file still
*agrees*. The live obstruction has moved to **BREAK 1b**, which the row does not mention because
it postdates it, and BREAK 1b is **structural, not an estimate**.

---

## 1. The separator: same object, no separator exists

**R281's predicate.** N = |N_{Q(ζₙ)/Q}(s₁)|, s₁ = Σ_{a∈A} ζ^a − Σ_{b∈B} ζ^b for disjoint
t-subsets A, B of Z/n; product over the φ(n) embeddings indexed by m odd; t the subset size;
bound (4t)^{φ/2}. Fence q=1, x₁ ≠ 0.

**BREAK 1's predicate.** |N(x₁)| ≤ (2√t)^{φ(n)}, "Parseval/AM–GM over ℂ", crude fallback
(2t)^{φ(n)}.

| coordinate | could it separate? | result |
|---|---|---|
| (i) exponent φ(n) vs φ/2 | the trap that burned four briefs | **No** — the bases differ too: (2√t)^φ = 2^φ t^{φ/2} = (4t)^{φ/2}. Identity, checked at φ = 8, 64, 2¹⁹. |
| (ii) what t counts | **the one that could have** | **No** — pinned by the constant. Section 1 of the experiment re-derives R89's identity and shows the "4t" is 2 × (nonzero ±1 coefficients). "2√t" *forces* 2t coefficients = a difference of two t-subsets. A single t-subset would read √(2t). |
| (iii) the crude fallback | | **No**, and this is decisive — R281(d) discusses *the same pair*, verbatim: *"the archimedean (2t)^phi is never attained: (2t)^phi = (4t^2)^{phi/2} > (4t)^{phi/2} for t > 1."* Same two bounds, same comparison, same improvement direction. A shape coincidence does not reproduce an author's fallback estimate. |
| (iv) the cell | the (16,4)/(32,8) pattern | **No** — both are at the **prize cell**, n = 2²⁰, t = 520192. |

**R89's identity re-derived and machine-checked** (the one link in R281's chain I had not
personally re-derived): over 16 cells at n = 8, 16, 32, 64 and t = 1..4, worst deviation from
mean_{m odd}|c^(m)|² = 4t − ‖c_fold‖² is **2.4 × 10⁻¹⁴**.

**The cell test settles the numeral question the hard way.** BREAK 1's "5.5e6" computes to
**5,502,058 bits**, which is *exactly* R288's banked figure for R281's budget, and the two
expressions differ by **0.000e+00 — zero by algebra, not by numerical accident** (both are log₂
of the same product). Its "10.4e6" is the crude bound at **10,479,828**. Its constants 10.4 and
19.9 are 1+½log₂t = 10.4943 and 1+log₂t = 19.9887 at t = 520192.

**This is the inverse of the pattern that burned the earlier briefs: there, two rows shared a
numeral at *different* cells; here, two rows share a derivation at the *same* cell.**

## 2. The formal/mathematical split — and the check disagreeing with its own premise

**(i) Mathematically established?** Yes, and more strongly than BREAK 1's "certainly true
(standard analysis)" concedes. It is a banked corollary with a two-line proof from a banked
identity (R89 → AM–GM → R281(d), "THE BOUND HALF IS A THEOREM"). **And it is tight**, which
BREAK 1 does not know: R301 measured it **attained exactly** at four rungs — max|N| = 2²⁴, 2⁴⁸,
2⁹⁶, 2¹⁹² at (32,2), (64,2), (128,2), (256,2), zero violations over ~9.3M evaluations — and
R282e independently characterised the attaining t-set as {1,2,3,7}. So (2√t)^φ **cannot be
improved as a uniform bound**, and a formalizer cannot be told to prove something weaker.

**(ii) Formalized?** **Yes.** I wrote "No, and BREAK 1's audit appears correct" on the row's
authority, then grepped `Domain/` instead of trusting it. `Proxigap/Domain/NormBound.lean`
(added at **5149292, after the row**) exists for exactly this purpose, names the row in its
corpus footer, and proves `natAbs_sepRes_expPoly_sq_le`: |sepRes n (Σ_A X^a − Σ_B X^b)|² ≤
(4t)^{φ(n)} **unconditionally** for a disjoint pair of t-sets. **Zero sorry.**

**And the row's own home file now contradicts it.** `PhasePlane.lean` — the row's `home` —
reads at line 26 *"BREAK 1 — the archimedean norm bound: **proved at row 1, false at row 2**"*
and at line 234 *"**BREAK 1, DISCHARGED AT ROW 1**"*, with the firing arithmetic machine-checked
as `archBound_row_one_BJ`:

> (4t)^{φ(n)} = 1926024^{2^19} < 2^{10952192} = 2^{256·q}  **[PROVED]**

margin **3,584 bits out of 10,948,608 — 0.033%**. R22's region is real, and it is that thin.

**Lint cannot see this.** The row's `home_anchor` `beyond_johnson_conditional` still exists in
the file, so the invariant passes. **Lint checks anchor existence, not anchor agreement.** That
is a concrete, fixable gap and it is what produced this entire query.

## 3. Where the obstruction actually is now: BREAK 1b

`PhasePlane.lean` line 48: *"BREAK 1b — the twisted rows, and why they are a **new** break."*

The (4t) energy is the hypothesis Σⱼcⱼ² ≤ 2t on the coefficient vector reduced mod Xⁿ−1. At a
twisted row x_{2^k} = twistPoly f (2^k) that reduction is **2^k-to-one**, so worst-case energy is
2^k·2t and the constant becomes **1 + ½log₂t + k/2**. Equivalently |sepRes n (twistPoly f 2^k)| =
|sepRes (n/2^k) f|^{2^k} is a *relative* norm and the subfield collides exponents — R16.2's
"relative norms strictly lose", located. Machine-checked as `archBound_row_two_fails_BJ`:

> row 2: (8t)^{φ(n)} = 3852048^{2^19} > 2^{256·q}  **[PROVED]**

failing by **516,608 bits** against row 1's 3,584 bits of margin — **a factor of 144**.
`Rigidity15.dyadic_rows_of_orbit_rigid` needs rows 2^l for l < L, and D = 2¹⁶ forces L = 16.
**So BREAK 1 is repaired at l = 0 and open for 1 ≤ l ≤ 15.**

**What would close it is not an estimate.** From the file: a per-pair energy hypothesis
(Σⱼcⱼ² ≤ 2t after reduction mod n/2^l) — a genuine structural condition on the pair. **And the
self-reference is the interesting part, flagged by the file itself: the extremal case of that
hypothesis, A a union of full fibres, is exactly the block-structured crystal case the conclusion
is about.** That is where I would look, and it is a structure question, not a formalization one.

## 4. BREAK 2 is independent and still fatal for the list statement

Nothing in it touches |N(x₁)|. `Dictionary.card_fibre_le_listSize` is proved fibre ≤ listSize —
the fibre bounds the list **from below** — and the reverse is not missing but **refuted with a
witness**: p = 97, n = 16, k = 2, w = 2, m = 4, one received word admitting **seven** codewords
at agreement exactly four, carrying **seven distinct E_w values**. One received word's list
spreads across many syndrome fibres, so no fibre ceiling at any (δ, L) can bound it.

**The distinction, stated so it cannot be blurred:**

> **The 1.57× beyond-Johnson region survives as a statement about Λ_max — the fibre ceiling, the
> corpus's own object and the prize object. It is DEAD as a list-decoding statement.**

And the Λ_max half is **not** blocked on a formalizer round: BREAK 1 is discharged at row 1, and
the block is BREAK 1b's structural condition at rows 1..15. **A formalizer round would produce
nothing, because the thing a formalizer would formalize is already there.**

## 5. Net

| item | grade |
|---|---|
| R281's bound = BREAK 1's bound | **same object**, no separator exists |
| the bound, mathematically | banked (R281/R89), re-derived, **and tight** (attained at 4 rungs) |
| the bound, formally | **discharged** — `NormBound.natAbs_sepRes_expPoly_sq_le`, zero sorry |
| beyond-Johnson row 1 | **DISCHARGED**, margin 0.033% |
| rows 1..15 | **OPEN — BREAK 1b, structural, not an estimate** |
| the list-decoding headline | **DEAD**, BREAK 2's witness, independent of all the above |
| `BEYOND.JOHNSON.TWO.LEMMAS.SHORT` | **STALE**, contradicts its own home file, lint-invisible |
