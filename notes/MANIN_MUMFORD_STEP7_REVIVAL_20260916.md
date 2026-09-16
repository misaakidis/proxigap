# Step 7 has a name, a reduction, and a month of silence

**2026-09-16.** `[M — identification and audit; no new theorem]`. Companion to
`notes/CORPUS_ASK_RECALL_20260916.md`.

## 1. The finding

`notes/PRIZE_PROOF_ROUND278_20260818.md:111`, step 7 of the guessed chain:

> `7. effective Manin-Mumford on Sym^m(G_m) for codim-a` — **`[OPEN — the standing wall]`**

**That is its only occurrence in the corpus.** Written 2026-08-18, dormant since. A sweep of the
surrounding toolkit finds it equally absent: *torsion coset / torsion point* **0 hits**,
*Zilber–Pink / unlikely intersections* **0**, *ABC / Masser / Oesterlé* **0**, *Bogomolov /
Amoroso / Zhang* **0**, *Vojta / Faltings* **0**, *uniform Mordell–Lang (Dimitrov–Gao–Habegger,
Kühne)* **0**. ("Laurent" returns 233 hits, every one of them *Laurent polynomial* — a false
positive that hides Michel Laurent's theorem rather than recording it.)

## 2. Why it is the right shape

`notes/LITERATURE_AND_GEXPANSION_20260916.md` §1.1 sets two filters, and this is the only candidate
found that passes both.

- **Non-archimedean.** `ns1003eg`/`ns1003eh` prove the hard configurations have **equal** absolute
  value at every archimedean place, which kills every size-based instrument (Lee–Yang / stable and
  Lorentzian polynomials, Mahler measure and Lehmer, Cassels and Calegari–Morrison–Snyder house
  bounds, Schur–Cohn). Manin–Mumford is about *torsion points on a variety*, not sizes.
- **It bounds from the correct side.** *"Stickelberger, Ax–Katz, McEliece, Adolphson–Sperber,
  Newton polygons — all bound valuations from below. We need an upper bound."* Manin–Mumford bounds
  the **locus**: the zeros are *contained in* finitely many torsion cosets. "Contained in" is the
  direction a nonvanishing statement needs.

**Structural fit.** `Sym^t(𝔾_m) ≅ 𝔸^t` with coordinates `e_1,…,e_t`, so `{e_j = 0}` is a
*coordinate hyperplane*; pulled back to `𝔾_m^t` it is a symmetric hypersurface of degree `j`. And
pair-freeness is literally the exclusion of a torsion coset — R278 §3: *"the antipodal locus is the
image of `{(t,−t)}`, a coset of the diagonal subtorus."* Hypothesis and theorem-output are the same
kind of object.

## 3. Audit of the inputs

| input | status | source |
|---|---|---|
| Only `S_m`-invariant characters of `𝔾_m^m` are powers of `e_m` (Lemma 278-C) | `[P]` two lines | R278 §3 |
| The isogeny-pullback family is exactly `1+n` | `[P]` | R177-B; **re-derived from scratch in four lines at R279**; and R280 §2 proves the two-mechanism classification in six lines — `σ_B ∈ Stab_{PGL₂}(μ_n) = D_n`, whose involutions are the `n` reflections `y↦ζ/y` (fixed pair `{±√ζ}`, antipodal) and the half-turn `y↦−y` (fixed pair `{0,∞}`) |
| **Character fibres ∪ isogeny pullbacks EXHAUST the positive-dimensional torsion cosets in these flats** | **ASSERTED, not proved** | R278 §3's *"therefore finite and known"* |

> ### The load-bearing gap. Each of the two families is classified and proved. That together they *exhaust* is the unstated step — and it is itself a qualitative Manin–Mumford statement for these flats. So R278 §3's reduction ("what is needed is a degree bound, not a classification") is **partly circular as written**: the classification it relies on is the thing Manin–Mumford would supply. This is what to prove or cite first.

**Chain hygiene around it** (R300's corrections ledger): **278-A was corrected to set-level (R288)**
and **279-B is not universal (R295)**. R278's own steps 4 (Inequality 278-B) and 6 (the R149/R150
joint) were open at the time and I found nothing closing them.

## 4. Why reviving it is worth a round — and in which form only

R300 names the campaign's one wall:

> *"The selection problem … the law budgets the family, Markov counts the exceptions, and the
> problem asks about one designated member … no fourth conservation law will close one — selection
> needs an input that distinguishes the designated member."*

This is the test step 7 must pass. An **explicit finite** coset list *is* such an input: membership
becomes a finite, decidable check on the designated `T`. A merely **effective** bound whose constant
is exponential in the ambient dimension is *not* — it budgets the family and says nothing about the
member. So the revival is worth it in the explicit-list form and worthless otherwise, and the
explicit-list form is exactly what R278 §3 claims to be one step from.

## 5. Fence

The status of effective Manin–Mumford in the literature (Laurent's theorem; quantitative forms via
Schmidt, Evertse, Rémond, Aliev–Smyth; Beukers–Smyth for curves) is **recollection, not verified in
this session**, and the dimension dependence is believed exponential or worse — at the prize `t`
runs to `2^19`, so an off-the-shelf bound would be effective-but-vacuous. Verifying that status is
the first task, before any mathematics.

Nothing here is a new theorem. It is an identification, an audit of three inputs (two proved, one
asserted), and a criterion for when the revival would pay. **The prize is not proved.**
