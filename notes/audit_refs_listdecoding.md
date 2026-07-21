# Audit: core list-decoding / proximity-gap reference cluster

*2026-07-21. Companion to `audit_TR25-169.md` (which took priority and carries TR25-169 = ePrint
2025/2055, plus Kambiré `2604.09724`). This note covers Brakensiek–Gopi–Makam and Lam–Leung.
Zhu–Wan and the four unidentified files (`gyxk_2607.10572`, `etr058`, `10325400`, `kt18_141`) are
delegated to a parallel agent; their results are not in this note.
Tags: [THM] (with theorem number) / [DERIV] / [VERIFIED] / [RECALLED].*

---

## 0. Lead: no red flag. One load-bearing citation is over-powered and should be replaced.

| doc | red flag | verdict |
|---|---|---|
| Brakensiek–Gopi–Makam `2206.05256` | **none** — and **not in tension with MacWilliams-blindness; it supplies the positive half of that argument** | **COVERED**, thoroughly |
| Lam–Leung `math-9511209` | **none**, but the corpus cites a **strengthening** of the stated Main Theorem | **needs a citation fix**; the mathematics is sound and the fix is an improvement |

---

## 1. Brakensiek–Gopi–Makam, *Generic Reed-Solomon Codes Achieve List-decoding Capacity* (STOC 2023, arXiv:2206.05256v4)

### 1.1 What it proves, exactly

**[THM, theirs — abstract + §1.1]** Two results:
1. **Higher-order MDS codes.** `MDS(ℓ)` (any `ℓ` subspaces spanned by generator-matrix columns
   intersect as minimally as possible; from BGM21) is **(nearly) equivalent** to Roth's `LD-MDS`
   notion (achieving a generalized Singleton bound for list-decoding).
2. **Generic RS codes are `MDS(ℓ)` for all `ℓ`**, via the **GM-MDS theorem** (generator matrices of
   generic RS codes achieve every possible zero pattern). Corollary: *"with high probability, a
   random Reed–Solomon code of rate `R` over an **exponentially large field** is list decodable from
   radius `1 − R − ε` with list size at most `(1−R−ε)/ε`"*, resolving a conjecture of
   Shangguan–Tamo.

**Parameter range — the load-bearing part:**

| | BGM | our object |
|---|---|---|
| evaluation set | **generic / uniformly random** (Zariski-generic point of the space of evaluation tuples) | **`μ_n`, a specific deterministic algebraic set** |
| field size | **exponentially large in `n`** | `p ≈ n²` (critical) or `p ≈ 2^{31}` with `n` up to `2^{20}` — **polynomially related** |
| quantifier | for *almost all* / *generic* domains | for *the* domain, worst case |

**Three independent mismatches.** `[VERIFIED from the abstract and Def 1.1/1.2]`

### 1.2 Does it bear on (R)? No — and the reason is the corpus's own thesis

**It does not.** But the *interesting* answer is why it is not merely irrelevant:

> **[DERIV] BGM and KKH/Kambiré together PROVE that list-decodability depends on the evaluation set.**
> BGM: the generic domain achieves capacity with list size `O(1/ε)`. KKH/Kambiré: `μ_{2^v}` **fails**
> at `Θ(1/log n)` below capacity. Same rate, same field characteristic, different evaluation set,
> different answer. **`μ_n` is therefore provably non-generic — it lies in the bad locus that BGM's
> genericity hypothesis excludes.**

### 1.3 Consistency with MacWilliams-blindness — CHECKED, and they are NOT in tension

The coordinator asked for this explicitly as a potential red flag. It does not fire.

**Our impossibility (`THE_ROOT.md` §4.1, `PHYSICS_REALITIES.md` §4):** the MDS weight enumerator
depends only on `(n,k,q)`, hence is blind to the evaluation set; therefore *any method whose output
is a function of the enumerator alone is provably insufficient*, since the answer demonstrably
depends on the evaluation set.

**Why BGM does not contradict it:**
1. **BGM is not a function of the weight enumerator.** It works with generic zero patterns of the
   *generator matrix* (`GZP(ℓ)`, `MDS(ℓ)`) — a strictly finer invariant than the enumerator. So it is
   simply not in the class the impossibility quantifies over. No collision. `[DERIV]`
2. **BGM is blind in a different way, and that way is compatible.** Its conclusion holds *outside a
   proper Zariski-closed bad locus*. It says nothing about any particular point — and `μ_n` is a
   particular point which, by §1.2, is *in* the bad locus.
3. **BGM strengthens our premise rather than threatening it.** The MacWilliams argument needs the
   clause "the answer demonstrably depends on the evaluation set". BGM is the cleanest available
   witness for the *good* side of that dependence. **It is evidence for our impossibility, not
   against it.** `[DERIV]`

### 1.4 Could the technique be made evaluation-set-sensitive?

**Not without solving our problem, as far as I can see.** `[DERIV, mine]` To run GM-MDS / `MDS(ℓ)`
on `μ_n` one must decide whether the `μ_n` evaluation tuple satisfies the polynomial identities
defining the bad locus. That locus is Zariski-closed of enormous degree, cut out by the vanishing of
generic-intersection-dimension minors; deciding membership for the specific tuple `(1,ω,…,ω^{n−1})`
is precisely a question about unexpected algebraic relations among powers of a root of unity mod `p`
— i.e. our problem. The genericity is not incidental to the method; it *is* the method (the proofs
are a probabilistic argument over the domain, or identities that fail exactly when the points satisfy
unexpected relations).

The corpus reached the same conclusion independently: `lit_sweep3` records *"No paper found that runs
GM-MDS / MDS(ℓ) analysis for evaluation sets that are arbitrary subsets of a fixed multiplicative
subgroup"* and lists the transfer as open item 5.

### 1.5 Coverage: **COVERED**, in at least seven places

`lit_sweep3` §"Almost all evaluation points" (verdict **[BREAKS] — wrong quantifier**) and its §113
discussion of GM-MDS genericity; `lit_sweep4` dead-end list + §"Randomly punctured RS → capacity
(RW14; ST20; BGM23; GZ23; AGL24) — [VERIFIED] neighbour; [BREAKS] transfer"; `lit_sweep5`
§"Random / generic RS capacity — [BREAKS]"; `lit_sweep6` dead-end list; `core_object.md` (cites
arXiv:2206.05256 by number, [VERIFIED]); `rs-list-decoding-smooth-domains-notes.md`;
`proximity_prize_session_archive.md`. **Genuine delta: only §1.3 — the explicit consistency check
against MacWilliams-blindness, which I did not find recorded anywhere.**

**Technique we lack: none actionable.** Higher-order MDS / GZP is a genericity technology; the corpus
has correctly classified it as a neighbour that does not transfer.

---

## 2. Lam–Leung, *On Vanishing Sums of Roots of Unity* (arXiv:math/9511209) — **the load-bearing citation, checked at last**

### 2.1 What the paper actually proves

**[THM, theirs — Main Theorem, restated as Thm 5.2]** For `m = p_1^{a_1}⋯p_r^{a_r}`, the **weight
set** `W(m)` — the set of `n` for which some `n` `m`-th roots of unity (repetitions allowed) sum to
zero — is exactly `ℕp_1 + ⋯ + ℕp_r`.

**[THM, theirs — Corollary 5.6]** *"Let `m` be an even integer. Then `W(m)` is `2ℕ` when `m` is a
2-power…"*

> **So for `n = 2^v`, what Lam–Leung give is: every vanishing sum has EVEN WEIGHT. That is a
> statement about the weight set, and nothing more.** `[VERIFIED from the source]`

### 2.2 ⚠ What the corpus uses — and it is a strengthening

The corpus (`rem_extreme_value.md` §7.1, and the prose around `CharZeroGeneral.lean`) uses:

> *"By Lam–Leung, a 0/1 vanishing sum of `n`-th roots of unity with `n = 2^v` is an ℕ-combination of
> the length-2 relations `x + (−x)`"* — i.e. `M` is a **disjoint union of antipodal pairs**.

That is a **structural** claim, strictly stronger than "the weight is even". And Lam–Leung
**explicitly raise it and decline to prove it in general**:

**[VERIFIED — Remark 5.3]** They ask whether every `x ∈ ℕG ∩ ker(φ)` can be written
`x = z_1σ(P_1) + ⋯ + z_rσ(P_r)` with `ε(z_i) ≥ 0` (`P_i` the subgroup of order `p_i`), note this
*"would, of course, imply Theorem 5.2 directly"*, and then say: ***"Unfortunately, such a
representation is not possible in general, if `r ≥ 3."*** They give a counterexample at `|G| = 30`.

**The saving grace: for `m = 2^v` we have `r = 1`**, so the obstruction they exhibit cannot arise.
But they **never state the `r = 1` case as a theorem.** So:

> **VERDICT: the corpus is citing a strengthening of the Main Theorem, not the Main Theorem.** The
> conclusion is true; the attribution is wrong.

### 2.3 The fix: the needed fact is elementary, and I verified it

**[THM, mine — complete proof]** Let `n = 2^v`, `ζ` a primitive `n`-th root of unity, and
`c_0,…,c_{n−1} ≥ 0` integers with `Σ_i c_i ζ^i = 0`. Then `c_j = c_{j+n/2}` for all `j < n/2` — i.e.
the multiset is a disjoint union of antipodal pairs `{ζ^j, −ζ^j}`.

*Proof.* `Φ_n(X) = X^{n/2} + 1` for `n = 2^v`. Put `f(X) = Σ_i c_i X^i`, `deg f < n`. Since `f(ζ) = 0`
and `Φ_n` is the minimal polynomial of `ζ`, `Φ_n | f` in `ℚ[X]`; as `Φ_n` is monic with integer
coefficients, Gauss gives `Φ_n | f` in `ℤ[X]`. Write `f = (X^{n/2}+1)·Q` with
`Q = Σ_{j<n/2} q_j X^j`. Comparing coefficients: `c_j = q_j` for `j < n/2`, and `c_{j+n/2} = q_j`.
Hence `c_j = c_{j+n/2}`. ∎

Four lines, no group rings, no Lower Bound Theorem, no Lam–Leung. It holds for **multisets**
(`c_i ≥ 0`), hence a fortiori for sets. **Note it also covers the difference form** used for
collisions: a `{−1,0,+1}` combination becomes an `ℕ` combination because `−1 = ζ^{n/2} ∈ μ_n`, so the
`±` case reduces to this one. `[DERIV]`

### 2.4 Good news on the formal artifact

**`Proxigap/CharZeroGeneral.lean` does not depend on Lam–Leung.** `grep -n "Lam\|Leung"` on it
returns nothing; its header states it *"reuses exactly the same engine: the banked 2-power vanishing
lemma `Proxigap.Converse.vanishing_iff` (`ConverseBase.lean`)"*. **So the Lean development is
self-contained and the Lam–Leung citation is prose-level only.** `[VERIFIED]` The load-bearing
formal chain is therefore *not* at risk — only the prose attribution is wrong.

### 2.5 Scope of what I checked, stated plainly

- I verified **the `w = 1` building block** (`p_1(M) = 0 ⟹ antipodal pairs`) — §2.3, complete proof.
- I did **not** audit the general `(m,w)` classification (`collisions = μ_{d₀}`-coset exchanges,
  `d₀` = least power of 2 exceeding `w`). That is a further tower argument built *on* this block;
  `CharZeroGeneral.lean` proves it by iterating `vanishing_iff` down a dyadic tower, and **the Lean
  proof is the warrant for it, not this paper.**
- I read Lam–Leung pp. 1–3 and 12–15 (intro, Main Theorem, Remark 5.3, Cor 5.6, §6 uniqueness). I did
  **not** read §§2–4 or the rest of §6.

### 2.6 Recommended edits

1. In `rem_extreme_value.md` §7.1 and any prose citing "Lam–Leung" for the *structure* of 2-power
   vanishing sums: **replace the citation with the four-line proof of §2.3.** It is shorter than the
   citation, elementary, and self-contained.
2. Keep Lam–Leung as the citation for the *weight* statement (`W(2^v) = 2ℕ`, Cor 5.6) if that is
   ever used on its own.
3. Record that Conway–Jones / Lam–Leung remain the right citations for the *general-`m`* theory
   (which the corpus invokes elsewhere, e.g. "`n = 2^v` has no cube roots of unity" in
   `THE_ROOT.md` §5) — that use is correct.

---

## 3. Ledger

| item | tag |
|---|---|
| BGM: generic RS achieve capacity, list `(1−R−ε)/ε`, **exponentially large field**, generic domain | **[THM, theirs]** |
| BGM does not bear on (R): generic vs specific, exp field vs poly field | **[DERIV]** |
| BGM + KKH/Kambiré jointly prove list-decodability depends on the evaluation set | **[DERIV]** |
| **BGM is NOT in tension with MacWilliams-blindness; it supports it** | **[DERIV]** — the genuine delta |
| GM-MDS cannot be made evaluation-set-sensitive without solving our problem | **[DERIV]** — matches `lit_sweep3` item 5 |
| Lam–Leung Main Thm 5.2 / Cor 5.6 = **weight set only**; `W(2^v) = 2ℕ` | **[VERIFIED from source]** |
| Lam–Leung Remark 5.3: structural representation **fails for `r ≥ 3`**, `r = 1` not stated | **[VERIFIED from source]** |
| **Corpus cites a strengthening of the Main Theorem** | **[VERIFIED]** — attribution wrong, conclusion true |
| The needed structural fact has a 4-line elementary proof | **[THM, mine, proof given]** |
| `CharZeroGeneral.lean` does not depend on Lam–Leung (self-contained) | **[VERIFIED by grep]** |
| general `(m,w)` char-0 classification | **NOT AUDITED** — warranted by Lean, not by this paper |
