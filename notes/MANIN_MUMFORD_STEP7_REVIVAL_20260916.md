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

## 5. Fence — SUPERSEDED by §6, which verifies it

§5 originally fenced the literature status of effective Manin–Mumford as recollection. That fence
is now discharged: see §6. The rest stands — nothing here is a new theorem.

## 6. The literature check, done (2026-09-16, same day)

**The bound is explicit, and it is doubly exponential in the ambient dimension.**

> **Martínez, *The number of maximal torsion cosets in subvarieties of tori*, arXiv:1509.05898,
> Theorem 1.3.** Let `V ⊂ 𝔾_m^n` have dimension `d` and be defined by polynomials of degree at most
> `δ`. Then `deg(V^j_tors) ≤ c_n δ^{n−j}` for `j = 0,…,d`, where
> **`c_n = ((2n − 1)(n − 1)(2^{2n} + 2^{n+1} − 2))^{nd}`.**

(The same paper proves the Ruppert and Aliev–Smyth conjectures on isolated torsion points of a
hypersurface, via Amoroso–Viada and an extension of Beukers–Smyth. **Martínez: 0 prior hits in this
corpus.**)

Reading the constant: `log₂` of the base is `≈ 2n`, so `log₂ c_n ≈ 2n²d`, and for a hypersurface
(`d = n−1`) that is `≈ 2n³`. At the prize the ambient dimension is `n = t`, running to `h = 2^19`:

| quantity | value |
|---|---|
| `log₂ c_n` at `n = 2^19` | `≈ 2·(2^19)³ = 2^58` |
| so the bound is | `≈ 2^(2^58)` |
| the **entire** pair-free configuration space is | `3^{2^19} ≈ 2^(2^19.66)` |

**The bound exceeds the total number of objects it counts by a tower.** So the option "cite
effective Manin–Mumford and be done" is closed, definitively and by a verified margin rather than
a guess. §4's criterion is what survives: the revival pays **only** in the explicit-list form,
because an effective bound of this shape budgets the family and says nothing whatever about the
designated member — which is precisely R300's selection problem.

**Two cross-checks, both negative for novelty.**

- The Fourier-minor line was already swept: `notes/PRIZE_PROOF_NS1004_20260908.md` §(b) —
  *"the principal-minor conjecture for Fourier matrices is proved for square-free order
  (arXiv:2505.24326); prime powers, and 2-powers in particular, remain open… **(K1) is not a
  theorem waiting to be cited; it is a new conjecture at the frontier.**"* This review confirms it
  from the torsion-coset side as well, and adds nothing to it. A `notes/litreview_20260908/`
  directory already covers the adjacent items.
- One small sharpening worth keeping. In that literature the known vanishing minors at
  non-square-free order `N = p²m` are explicit: a singular `2×2` **principal** minor at indices
  `(0, pm)`. At `N = 2h` that is `(0, h)` — **the antipodal pair, exactly.** So the only obstruction
  the general Fourier-matrix literature exhibits at our order is the one pair-freeness bans; the
  `3×3` construction at `(0, pm, 2pm)` degenerates at `N = 2^k` (since `2pm ≡ 0`). Independent
  external support for the corpus's central structural claim, from a line that reached it
  separately.

**Verdict: nothing borrowable closes anything.** What the review buys is a verified obituary for
the generic route, which is worth having because it stops the next session from re-opening it.
**The prize is not proved.**
