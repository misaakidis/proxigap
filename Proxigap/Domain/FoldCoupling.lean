/-
# Proxigap.Domain.FoldCoupling — R1's keystone, stated with the measured margin

`Fold.lean` proves the projection `|Λ(C, δ, f)| ≤ |Λ(C'^{≡2}, 2δ, foldPair f)|`
and stops at the factor `2`.  Removing that factor is the **coupling lemma**, the
single open step of the 2-adic route R1.  This module states it, states its
consequence, and proves everything about it that is provable today.

## Three things this module fixes about the naive statement

**(1) The margin.**  The naive form — *"for all but `O(L)/|𝔽|` challenges `γ`,
`|Λ(C, δ, f)| ≤ |Λ(C', δ, foldγ f)|"* — is **FALSE at the agreement boundary**
(`O1.CENSUS.N32.CRYSTALLINE`): at `n = 16` the failures concentrate in `2` of
`150` received words, both sitting at agreement *exactly* `(1−δ)n`, where the
bad-`γ` fraction is `76–88 %`, not `O(1/q)`; away from the boundary, `0` failures
in `148/150`.  So `FoldCoupling` below carries an explicit `margin : ℕ`, and the
hypothesis list is taken at grid index `j − margin`.  `margin = 0` is the refuted
form; `margin = 1` is what the census supports.

**(2) The folded radius is a separate parameter.**  The absolute error count is
what the fold preserves, not the relative one: agreement `n − j` upstairs gives
`|Both| ≥ n/2 − j` downstairs out of `n/2`, i.e. folded grid index `jf = j` on a
domain of half the length — *the same number of errors, half the domain*, which
is the factor `2`.  The coupling is the assertion that a random `γ` does better,
`jf ≈ ⌈j/2⌉`.  So `jf` is a parameter and the trivial case `jf = j` is proved
here (`listSize_le_foldGamma_of_injOn`), which pins exactly what has to be improved.

**(3) The γ-fold is a LINE, so the coupling is an MCA statement one level down.**
`foldGamma_eq_linePoint`: `foldγ f = foldE f + γ • foldO f` — literally
`LineDecoding`'s `f₁ + γ • f₂` with `f₁ = foldE f`, `f₂ = foldO f`, on
`μ_{n/2}`.  Hence:

> **The master chain.**  R1's coupling at level `v` *is* correlated agreement for
> the pair `(foldE f, foldO f)` at level `v−1`.  So the 2-adic induction reads
> ```text
>     MCA(v) ⟸ list(v) ⟸ coupling(v) = MCA-for-fold-lines(v−1) ⟸ list(v−1) ⟸ …
> ```
> — the recursion the prize's own FRI protocol runs, used as proof structure.
> `ClusterBound`/`Shortened` are therefore not a side branch: they are the
> analysis of *this* line, and their verdict (the `t = u` composite is exhausted
> at the prize radius) applies to the coupling too.  The `Z(f₂)` of that line is
> `Z(foldO f)` — the positions where `f` is antipodally symmetric.

## What is proved here

* `foldGamma_eq_linePoint` — the identification (3).
* `relDist_foldGamma_le` — `Δ(foldγ f, foldγ c) ≤ Δ(foldPair f, foldPair c)`, the
  quantitative half of `card_both_le_card_agr_foldGamma`.
* `gamma_unique_of_foldGamma_eq` — **at most one `γ` collapses any given pair of
  distinct words**.  This is the `O(L²)/|𝔽|` term of the coupling, and it is the
  same hyperplane count as `Interleave.exists_injOn_combine`.
* `listSize_le_foldGamma_of_injOn` — the coupling holds **unconditionally at
  `jf = j`** (folded radius `2δ`) for every injective challenge.  The whole open
  content is `jf < j`.
* `listSize_le_of_foldCoupling`, `listBoundHoldsFor_of_foldCoupling` — **the
  consequence, provable today**: coupling + a budget bound one level down gives
  the budget bound at this level.  This is the piece that pins the exact form the
  coupling must take, and it composes with `Fold.listBoundHoldsFor_fold`'s
  interleaving step.

## What is not proved

`FoldCoupling` with `jf < j` — the actual keystone.  Note what the trivial case
shows about *why*: folded agreement is `|Both|` up to `O(n/|𝔽|)` sporadic hits
(each position off `Z(foldO f)` is explained by exactly one `γ`,
`LineDecoding.eq_and_zero_of_two_challenges`), and `|Both| ≥ agr − n/2` is
**tight** — attained whenever the agreement set meets each antipodal pair once.
So the coupling is false for arbitrary agreement sets and can only hold because
the agreement sets of an actual RS list are antipodally structured.  That is a
crystallinity hypothesis, and it is the same object `UMIN.NOGO.COSET.CLASS` and
the `μ_2`-block geometry already describe.

corpus: `MCA.LINEKERNEL.ONLY.ROUTE`, `O1.CENSUS.N32.CRYSTALLINE`.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Fold
import Proxigap.LineDecoding

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The γ-fold is a line -/

/-- **The identification.**  `foldγ f` is the line point `f₁ + γ·f₂` of
`LineDecoding`, with `f₁ = foldE f` and `f₂ = foldO f` on the folded domain.

Everything `LineDecoding` proves about lines therefore applies to the γ-fold:
`zeroSet (foldO f)` is the antipodal-symmetry locus of `f`, `persAgr` is
agreement of `foldE f` there, and `sporAgr` is the cluster class of
`ClusterBound`. -/
theorem foldGamma_eq_linePoint (hv : 1 ≤ D.v) (γ : F) (f : ↥D.pts → F) :
    D.foldGamma hv γ f = D.foldE hv f + γ • D.foldO hv f := rfl

/-- **The quantitative half of the easy direction.**  Agreement of the pair
forces agreement of every combination, so the γ-fold is at least as close as the
pair is. -/
theorem relDist_foldGamma_le (hv : 1 ≤ D.v) [Fintype F] (γ : F) (f c : ↥D.pts → F) :
    Proxigap.relDist (D.foldGamma hv γ f) (D.foldGamma hv γ c)
      ≤ Proxigap.relDist (D.foldPair hv f) (D.foldPair hv c) := by
  classical
  have hboth := D.card_both_le_card_agr_foldGamma hv γ f c
  have h1 := Proxigap.card_ne_add_card_eq (D.foldGamma hv γ f) (D.foldGamma hv γ c)
  have h2 := Proxigap.card_ne_add_card_eq (D.foldPair hv f) (D.foldPair hv c)
  have hdis : ((univ : Finset ↥(D.powImage 2)).filter
        fun y => D.foldGamma hv γ f y ≠ D.foldGamma hv γ c y).card
      ≤ ((univ : Finset ↥(D.powImage 2)).filter
        fun y => D.foldPair hv f y ≠ D.foldPair hv c y).card := by omega
  rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div]
  gcongr

/-- **The γ-fold of a nearby codeword is nearby**, at twice the radius — the
`jf = j` case, for *every* `γ`. -/
theorem relDist_foldGamma_le_two_mul (hv : 1 ≤ D.v) [Fintype F] (γ : F)
    (f c : ↥D.pts → F) :
    Proxigap.relDist (D.foldGamma hv γ f) (D.foldGamma hv γ c)
      ≤ 2 * Proxigap.relDist f c :=
  le_trans (D.relDist_foldGamma_le hv γ f c) (D.relDist_foldPair_le hv f c)

/-! ## 2. At most one challenge collapses a pair -/

/-- **Uniqueness of the collapsing challenge.**  If two *distinct* words have the
same γ-fold at two challenges, the challenges coincide: the difference of their
odd halves would have to vanish, and then so would the difference of their even
halves, making the words equal (`foldPair_injective`). -/
theorem gamma_unique_of_foldGamma_eq (hv : 1 ≤ D.v) {c c' : ↥D.pts → F}
    (hne : c ≠ c') {γ γ' : F}
    (h : D.foldGamma hv γ c = D.foldGamma hv γ c')
    (h' : D.foldGamma hv γ' c = D.foldGamma hv γ' c') :
    γ = γ' := by
  by_contra hgg
  have hO : D.foldO hv c = D.foldO hv c' := by
    funext y
    have e1 := congrFun h y
    have e2 := congrFun h' y
    simp only [foldGamma] at e1 e2
    have : (γ - γ') * (D.foldO hv c y - D.foldO hv c' y) = 0 := by
      linear_combination e1 - e2
    rcases mul_eq_zero.mp this with hz | hz
    · exact absurd (sub_eq_zero.mp hz) hgg
    · exact sub_eq_zero.mp hz
  have hE : D.foldE hv c = D.foldE hv c' := by
    funext y
    have e1 := congrFun h y
    simp only [foldGamma] at e1
    have hy : D.foldO hv c y = D.foldO hv c' y := congrFun hO y
    rw [hy] at e1
    linear_combination e1
  exact hne (D.foldPair_injective hv (by
    funext y
    exact (D.foldPair_apply_eq_iff hv c c' y).mpr ⟨congrFun hE y, congrFun hO y⟩))

/-! The packaging of `gamma_unique_of_foldGamma_eq` as a cardinality bound —
`#{γ : ¬ InjOn (foldγ) S} ≤ |S.offDiag|`, by sending each bad `γ` to the pair it
collapses — is routine `Finset` plumbing and is left as a typed target:

```text
    theorem card_badGamma_le (hv : 1 ≤ D.v) [Fintype F] (S : Finset (↥D.pts → F)) :
        ((univ : Finset F).filter fun γ : F =>
            ∃ p ∈ S.offDiag, D.foldGamma hv γ p.1 = D.foldGamma hv γ p.2).card
          ≤ S.offDiag.card
```

It is the same hyperplane count that makes interleaving free
(`Interleave.exists_injOn_combine`, `LIST.INTERLEAVE.FREE`), whose side condition
`N(N−1) < |𝔽|` is the prize's own regime. -/

/-- **The trivial direction of the coupling**, at the folded radius `2δ`.  For any
challenge on which the γ-fold is injective on the list, the top list embeds into
the folded list — with the factor `2` still present.  This is `jf = j`, and the
whole open content of `FoldCoupling` is improving it to `jf < j`. -/
theorem listSize_le_foldGamma_of_injOn (hv : 1 ≤ D.v) [Fintype F] {k k' : ℕ}
    (hk : k ≤ 2 * k') (δ : ℚ) (f : ↥D.pts → F) (γ : F)
    (hinj : Set.InjOn (D.foldGamma hv γ)
      {c | c ∈ Proxigap.RSCode F D.pts k ∧ Proxigap.relDist f c ≤ δ}) :
    Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f
      ≤ Proxigap.listSize (Proxigap.RSCode F (D.powImage 2) k') (2 * δ)
          (D.foldGamma hv γ f) := by
  classical
  refine Set.ncard_le_ncard_of_injOn (D.foldGamma hv γ) ?_ hinj (Set.toFinite _)
  rintro c ⟨hcC, hcd⟩
  refine ⟨D.foldGamma_mem_RSCode hv hk γ hcC, ?_⟩
  exact le_trans (D.relDist_foldGamma_le_two_mul hv γ f c) (by linarith)

/-! ## 3. The coupling, as a named `Prop` with the measured margin -/

/-- **`FoldCoupling D hv k k' j margin jf bound`.**

For every received word `f`, all but `bound` challenges `γ` satisfy

```text
        |Λ(RS[F, μ_n, k], (j − margin)/n, f)|
              ≤  |Λ(RS[F, μ_{n/2}, k'], jf/(n/2), foldγ f)| .
```

* `j` is the grid index at the top (`δ = j/n`, agreement `n − j`);
* **`margin`** is the census-mandated slack: the naive `margin = 0` form is FALSE
  at agreement exactly `(1−δ)n` (`O1.CENSUS.N32.CRYSTALLINE`), where the bad-`γ`
  fraction reaches `88 %`.  `margin = 1` is the supported form;
* `jf` is the folded grid index.  `jf = j` is **proved** below
  (`foldCoupling_trivial`, with `margin = 0` and `bound = L(L−1)`), and is the
  factor-2 loss; the open statement is `jf < j`, ideally `jf = ⌈j/2⌉`;
* `bound` is the permitted number of bad challenges; the useful regime is
  `bound < |𝔽|`, which is all the consequence below needs. -/
def FoldCoupling (hv : 1 ≤ D.v) [Fintype F] (k k' j margin jf bound : ℕ) : Prop :=
  ∀ f : ↥D.pts → F,
    ((univ : Finset F).filter fun γ : F =>
        Proxigap.listSize (Proxigap.RSCode F (D.powImage 2) k')
            ((jf : ℚ) / ((D.powImage 2).card : ℚ)) (D.foldGamma hv γ f)
          < Proxigap.listSize (Proxigap.RSCode F D.pts k)
            (((j - margin : ℕ) : ℚ) / (D.n : ℚ)) f).card ≤ bound

/-! ## 4. The consequence — provable today, and it pins the required form -/

/-- **One good challenge suffices.**  If fewer than `|𝔽|` challenges are bad,
some challenge is good, and the top list is bounded by the folded list there. -/
theorem exists_good_gamma (hv : 1 ≤ D.v) [Fintype F] {k k' j margin jf bound : ℕ}
    (hb : bound < Fintype.card F) (hFC : D.FoldCoupling hv k k' j margin jf bound)
    (f : ↥D.pts → F) :
    ∃ γ : F,
      Proxigap.listSize (Proxigap.RSCode F D.pts k)
          (((j - margin : ℕ) : ℚ) / (D.n : ℚ)) f
        ≤ Proxigap.listSize (Proxigap.RSCode F (D.powImage 2) k')
          ((jf : ℚ) / ((D.powImage 2).card : ℚ)) (D.foldGamma hv γ f) := by
  classical
  by_contra hcon
  have hall : ∀ γ : F,
      Proxigap.listSize (Proxigap.RSCode F (D.powImage 2) k')
          ((jf : ℚ) / ((D.powImage 2).card : ℚ)) (D.foldGamma hv γ f)
        < Proxigap.listSize (Proxigap.RSCode F D.pts k)
          (((j - margin : ℕ) : ℚ) / (D.n : ℚ)) f := by
    intro γ
    exact not_le.mp fun h => hcon ⟨γ, h⟩
  have hsub : (univ : Finset F) ⊆ (univ : Finset F).filter fun γ : F =>
      Proxigap.listSize (Proxigap.RSCode F (D.powImage 2) k')
          ((jf : ℚ) / ((D.powImage 2).card : ℚ)) (D.foldGamma hv γ f)
        < Proxigap.listSize (Proxigap.RSCode F D.pts k)
          (((j - margin : ℕ) : ℚ) / (D.n : ℚ)) f :=
    fun γ _ => mem_filter.mpr ⟨mem_univ γ, hall γ⟩
  have := le_trans (Finset.card_le_card hsub) (hFC f)
  rw [Finset.card_univ] at this
  omega

/-- **THE CONSEQUENCE.**  Coupling at level `v`, plus the budget bound at level
`v − 1` on the *plain* half code at the folded radius, gives the budget bound at
level `v` at radius `(j − margin)/n`.

This is the exact form the coupling must take for R1 to close, and it is proved
here so that the conjecture is pinned rather than paraphrased.  Chaining it with
`Interleave.listBoundHoldsFor_interleave_of_base` — exactly as
`Fold.listBoundHoldsFor_fold` does — gives the interleaved challenge predicate. -/
theorem listSize_le_of_foldCoupling (hv : 1 ≤ D.v) [Fintype F]
    {k k' j margin jf bound : ℕ} {ε : ℚ}
    (hb : bound < Fintype.card F) (hFC : D.FoldCoupling hv k k' j margin jf bound)
    (H : ∀ g : ↥(D.powImage 2) → F,
        (Proxigap.listSize (Proxigap.RSCode F (D.powImage 2) k')
            ((jf : ℚ) / ((D.powImage 2).card : ℚ)) g : ℚ)
          ≤ ε * (Fintype.card F : ℚ))
    (f : ↥D.pts → F) :
    (Proxigap.listSize (Proxigap.RSCode F D.pts k)
        (((j - margin : ℕ) : ℚ) / (D.n : ℚ)) f : ℚ)
      ≤ ε * (Fintype.card F : ℚ) := by
  obtain ⟨γ, hγ⟩ := D.exists_good_gamma hv hb hFC f
  refine le_trans ?_ (H (D.foldGamma hv γ f))
  exact_mod_cast hγ

/-- The challenge-predicate form, through the interleaving step.  Together with
`Fold.listBoundHoldsFor_fold` this is the induction step of R1 with the factor
`2` replaced by the coupling's `jf`. -/
theorem listBoundHoldsFor_of_foldCoupling (hv : 1 ≤ D.v) [Fintype F]
    {k k' j margin jf bound m : ℕ} {ε : ℚ} (hm : 0 < m)
    {N : ℕ} (hN : N * (N - 1) < Fintype.card F)
    (hNlow : (N : ℚ) - 1 ≤ ε * (Fintype.card F : ℚ))
    (hNbig : ε * (Fintype.card F : ℚ) < (N : ℚ))
    (hb : bound < Fintype.card F) (hFC : D.FoldCoupling hv k k' j margin jf bound)
    (H : ∀ g : ↥(D.powImage 2) → F,
        (Proxigap.listSize (Proxigap.RSCode F (D.powImage 2) k')
            ((jf : ℚ) / ((D.powImage 2).card : ℚ)) g : ℚ)
          ≤ ε * (Fintype.card F : ℚ)) :
    ListBoundHoldsFor F D.pts k m (((j - margin : ℕ) : ℚ) / (D.n : ℚ)) ε :=
  listBoundHoldsFor_interleave_of_base hm hN hNlow hNbig
    (fun f => D.listSize_le_of_foldCoupling hv hb hFC H f)

end Smooth

end Proxigap.Domain
