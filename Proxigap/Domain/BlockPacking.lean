/-
# Proxigap.Domain.BlockPacking — localising the packing bound, and why blocks alone cannot win

`G-CAPREACH` left a window: between the radius the packing bound certifies and
the KKH ceiling, for `n ≥ 256`, nothing is known — and *neither* side of that
sandwich uses the multiplicative structure of the domain.  This module asks the
obvious next question: can the domain's own geometry — the coset decomposition
`μ_n = ⨆_{j<B} g^j·μ_d` that every other argument in this directory runs on —
be fed to the **prover**?

## Localising the bound

`WorstCase.listSize_mul_choose_le_of_agreement` counts `k`-subsets of agreement
sets inside the whole domain.  Nothing in that argument needs the whole domain:
run it inside any `T ⊆ μ_n` and it gives

```text
        |Λ| · C(b, k)  ≤  C(|T|, k) ,     b = min agreement inside T .
```

(`listSize_mul_choose_le_on`; the global bound is `T = μ_n`.)  Taking `T` to be
one block `g^j·μ_d` is exactly the geometric move.

## And why one block is never enough

Suppose the agreement inside the block is only *proportional*: `B·b ≤ a`, with
`B·|T| = n`.  Then the localised bound is **never better** than the global one:

```text
        C(n, k) · C(b, k)  ≤  C(|T|, k) · C(a, k) .
```

The proof is one line of arithmetic in disguise — `choose_mul_choose_le`, which
says `N ↦ C(B·N, k)/C(N, k)` is antitone, and which reduces termwise to

```text
        (B·N − i)(M − i)  ≤  (N − i)(B·M − i)     for i < k ≤ M ≤ N ,
```

whose difference is `i·(B−1)·(N−M) ≥ 0`.  So the packing bound only gets weaker
as you shrink the arena; localisation costs more than it saves.

## Prior art, and the scope this needs

`global_le_shrunk` is a restatement of the classical **log-concavity of the
binomial coefficient in its upper index**, `C(n,k)² ≥ C(n−1,k)·C(n+1,k)`.
`choose_mul_choose_le` is the *multiplicative* strengthening — concavity of
`x ↦ log C(eˣ,k)` — which does not follow from log-concavity; it appears to be
folklore and no reference was located.

The two consequences are named `global_le_block_of_proportional` and
`global_le_shrunk` — for the inequalities they state, not for the reading
"localisation never helps", which the next paragraph shows is false in general.

**The general principle is false, and the conclusion below must be read
narrowly.**  In classical coding theory the *same two moves* — pass to the link
at a point, delete a point — are the Johnson recursions
`A(n,d,w) ≤ ⌊(n/w)A(n−1,d,w−1)⌋` and `A(n,d,w) ≤ ⌊(n/(n−w))A(n−1,d,w)⌋`
(Johnson 1962; Schönheim 1966), and iterating them gives the Johnson–Schönheim
bound, which **strictly improves** the counting bound: at `v = 12, a = 4, k = 2`
it gives `9` against the floor-free `C(12,2)/C(4,2) = 11`.  What defeats
localisation below is the conjunction of (i) the **floor-free** bound, (ii) a
*block* of an equipartition rather than an arbitrary link, and (iii) merely
*proportional* agreement `B·b ≤ a`.  Under those three the statements are
correct; without them classical theory says localisation **does** help, and
**integrality is where its gain lives** — which this module drops.

## What that means

The block route can only win by **concentration**: it needs
`b/|T| > a/n` *strictly* — some block where the agreement is denser than
average.  Nothing forces that, and the KKH families
(`Proxigap/Domain/Tower.lean`) are built the other way: their agreement sets are
unions of *whole* blocks, so the density is exactly `a/n` in every block and
`concentration_necessary` applies with equality.  The adversary's optimum is
precisely the configuration that defeats the geometric bound.

This does not close the window — a genuine prover-side use of the geometry would
have to *prove* concentration, not assume it, and `listSize_le_of_concentration`
records exactly what such a proof would then deliver.  What it does close is the
two cheapest guesses about how to occupy the window: shrinking the arena to a
block (`global_le_block_of_proportional`) and deleting points from it (`global_le_shrunk`)
both make the bound *worse*, termwise, for the same reason.  At the prize rate
`ρ = 1/2` the block route is not even weaker — it is **vacuous** for every
`B ≥ 2` (`block_rate_bound`).

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.WorstCase
import Proxigap.Domain.PerCode

namespace Proxigap.Domain

open Finset

/-! ## 1. `N ↦ C(B·N, k)/C(N, k)` is antitone -/

/-- The descending-factorial form, proved termwise:
`(B·N − i)(M − i) ≤ (N − i)(B·M − i)` for every `i < k`. -/
theorem descFactorial_mul_le {B : ℕ} (hB : 1 ≤ B) {M N : ℕ} (hMN : M ≤ N) :
    ∀ k : ℕ, k ≤ M →
      (B * N).descFactorial k * M.descFactorial k
        ≤ N.descFactorial k * (B * M).descFactorial k := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
      intro hk
      have hIH := ih (by omega)
      -- the new factor
      have hterm : (B * N - k) * (M - k) ≤ (N - k) * (B * M - k) := by
        obtain ⟨C, rfl⟩ : ∃ C, B = C + 1 := ⟨B - 1, by omega⟩
        obtain ⟨q, rfl⟩ : ∃ q, M = k + q := ⟨M - k, by omega⟩
        obtain ⟨p, rfl⟩ : ∃ p, N = k + q + p := ⟨N - (k + q), by omega⟩
        have e1 : (C + 1) * (k + q + p) = (C * k + C * q + C * p + q + p) + k := by ring
        have e2 : (C + 1) * (k + q) = (C * k + C * q + q) + k := by ring
        rw [e1, e2, Nat.add_sub_cancel, Nat.add_sub_cancel,
          show k + q - k = q from by omega, show k + q + p - k = q + p from by omega]
        calc (C * k + C * q + C * p + q + p) * q
            ≤ (C * k + C * q + C * p + q + p) * q + C * k * p := Nat.le_add_right _ _
          _ = (q + p) * (C * k + C * q + q) := by ring
      calc (B * N).descFactorial (k + 1) * M.descFactorial (k + 1)
          = ((B * N - k) * (M - k))
              * ((B * N).descFactorial k * M.descFactorial k) := by
            rw [Nat.descFactorial_succ, Nat.descFactorial_succ]; ring
        _ ≤ ((N - k) * (B * M - k))
              * (N.descFactorial k * (B * M).descFactorial k) :=
            Nat.mul_le_mul hterm hIH
        _ = N.descFactorial (k + 1) * (B * M).descFactorial (k + 1) := by
            rw [Nat.descFactorial_succ, Nat.descFactorial_succ]; ring

/-- **The packing bound only gets weaker in a smaller arena.**

```text
        C(B·N, k) · C(M, k)  ≤  C(N, k) · C(B·M, k)        for k ≤ M ≤ N .
```

Read as `C(B·N,k)/C(N,k) ≤ C(B·M,k)/C(M,k)`: the *ratio* the packing bound
computes is antitone in the size of the arena, so shrinking the domain to a block
can never sharpen it. -/
theorem choose_mul_choose_le {B : ℕ} (hB : 1 ≤ B) {k M N : ℕ}
    (hkM : k ≤ M) (hMN : M ≤ N) :
    (B * N).choose k * M.choose k ≤ N.choose k * (B * M).choose k := by
  have h := descFactorial_mul_le hB hMN k hkM
  rw [Nat.descFactorial_eq_factorial_mul_choose, Nat.descFactorial_eq_factorial_mul_choose,
    Nat.descFactorial_eq_factorial_mul_choose,
    Nat.descFactorial_eq_factorial_mul_choose] at h
  refine Nat.le_of_mul_le_mul_left ?_ (Nat.mul_pos k.factorial_pos k.factorial_pos)
  calc Nat.factorial k * Nat.factorial k * ((B * N).choose k * M.choose k)
      = Nat.factorial k * (B * N).choose k * (Nat.factorial k * M.choose k) := by ring
    _ ≤ Nat.factorial k * N.choose k * (Nat.factorial k * (B * M).choose k) := h
    _ = Nat.factorial k * Nat.factorial k * (N.choose k * (B * M).choose k) := by ring

/-- The same termwise trick for the other localisation move — deleting `s`
points from the arena.  Writing `|T| = b + e` and `n = s + b + e`, the agreement
is `s + b` globally and `b` inside `T`, and the factors compare by

```text
        (s+b+e−i)(b−i)  ≤  (b+e−i)(s+b−i) ,     difference  s·e ≥ 0 .
``` -/
theorem descFactorial_sub_mul_le {s b e : ℕ} :
    ∀ k : ℕ, k ≤ b →
      (s + b + e).descFactorial k * b.descFactorial k
        ≤ (b + e).descFactorial k * (s + b).descFactorial k := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
      intro hk
      have hIH := ih (by omega)
      have hterm : (s + b + e - k) * (b - k) ≤ (b + e - k) * (s + b - k) := by
        obtain ⟨q, rfl⟩ : ∃ q, b = k + q := ⟨b - k, by omega⟩
        have h1 : s + (k + q) + e - k = s + q + e := by omega
        have h2 : k + q - k = q := by omega
        have h3 : k + q + e - k = q + e := by omega
        have h4 : s + (k + q) - k = s + q := by omega
        rw [h1, h2, h3, h4]
        calc (s + q + e) * q
            ≤ (s + q + e) * q + s * e := Nat.le_add_right _ _
          _ = (q + e) * (s + q) := by ring
      calc (s + b + e).descFactorial (k + 1) * b.descFactorial (k + 1)
          = ((s + b + e - k) * (b - k))
              * ((s + b + e).descFactorial k * b.descFactorial k) := by
            rw [Nat.descFactorial_succ, Nat.descFactorial_succ]; ring
        _ ≤ ((b + e - k) * (s + b - k))
              * ((b + e).descFactorial k * (s + b).descFactorial k) :=
            Nat.mul_le_mul hterm hIH
        _ = (b + e).descFactorial (k + 1) * (s + b).descFactorial (k + 1) := by
            rw [Nat.descFactorial_succ, Nat.descFactorial_succ]; ring

/-- **Deleting points from the arena never helps.**

The other natural localisation: run the packing bound on `T = μ_n ∖ (s points)`.
Inside `T` the guaranteed agreement drops by at most `s`, and

```text
        C(n, k) · C(a − s, k)  ≤  C(n − s, k) · C(a, k) ,
```

so again the global bound is at least as strong.  Stated subtraction-free with
`|T| = b + e`, `n = s + b + e`, `a = s + b`. -/
theorem global_le_shrunk {s b e k : ℕ} (hkb : k ≤ b) :
    (s + b + e).choose k * b.choose k ≤ (b + e).choose k * (s + b).choose k := by
  have h := descFactorial_sub_mul_le (s := s) (b := b) (e := e) k hkb
  rw [Nat.descFactorial_eq_factorial_mul_choose, Nat.descFactorial_eq_factorial_mul_choose,
    Nat.descFactorial_eq_factorial_mul_choose,
    Nat.descFactorial_eq_factorial_mul_choose] at h
  refine Nat.le_of_mul_le_mul_left ?_ (Nat.mul_pos k.factorial_pos k.factorial_pos)
  calc Nat.factorial k * Nat.factorial k * ((s + b + e).choose k * b.choose k)
      = Nat.factorial k * (s + b + e).choose k * (Nat.factorial k * b.choose k) := by ring
    _ ≤ Nat.factorial k * (b + e).choose k * (Nat.factorial k * (s + b).choose k) := h
    _ = Nat.factorial k * Nat.factorial k * ((b + e).choose k * (s + b).choose k) := by ring

/-! ## 2. The packing bound, localised to any part of the domain -/

namespace Smooth

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] (D : Smooth F)
variable {α : Type*} [DecidableEq α]

/-- **The packing bound inside a subset `T` of the domain.**

Nothing in `WorstCase.listSize_mul_choose_le_of_agreement` needs the whole
domain: the `k`-subsets of the agreement sets are disjoint families whatever
arena they are counted in.  Counted inside `T`,

```text
        |Λ(C, δ, f)| · C(b, k)  ≤  C(|T|, k) ,
```

where `b` is any lower bound on the agreement of a list element *inside* `T`.
The global bound is the case `T = μ_n`, `b = m`.

Taking `T = g^j·μ_d` a block is the geometric instance; `global_le_block_of_proportional`
below says that instance never wins on its own. -/
theorem listSize_mul_choose_le_on [Fintype α] (C : Set (↥D.pts → α))
    {k b : ℕ} (T : Finset ↥D.pts) {δ : ℚ} (f : ↥D.pts → α)
    (hag : ∀ c ∈ C, ∀ c' ∈ C, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card < k)
    (hloc : ∀ c ∈ C, Proxigap.relDist f c ≤ δ → b ≤ (D.agreementSet f c ∩ T).card) :
    Proxigap.listSize C δ f * b.choose k ≤ T.card.choose k := by
  classical
  set S : Set (↥D.pts → α) := {c ∈ C | Proxigap.relDist f c ≤ δ} with hS
  have hfin : S.Finite := Set.toFinite _
  set L : Finset (↥D.pts → α) := hfin.toFinset with hL
  have hmemL : ∀ c ∈ L, c ∈ C ∧ Proxigap.relDist f c ≤ δ := fun c hc =>
    (Set.Finite.mem_toFinset hfin).mp hc
  have hdisj : ∀ c ∈ L, ∀ c' ∈ L, c ≠ c' →
      Disjoint ((D.agreementSet f c ∩ T).powersetCard k)
        ((D.agreementSet f c' ∩ T).powersetCard k) := by
    intro c hc c' hc' hne
    rw [Finset.disjoint_left]
    intro U hU hU'
    rw [Finset.mem_powersetCard] at hU hU'
    have hsub : U ⊆ D.agreementSet f c ∩ D.agreementSet f c' :=
      Finset.subset_inter (le_trans hU.1 Finset.inter_subset_left)
        (le_trans hU'.1 Finset.inter_subset_left)
    have := hag c (hmemL c hc).1 c' (hmemL c' hc').1 hne
    have hcard := Finset.card_le_card hsub
    rw [hU.2] at hcard
    omega
  have hlow : ∀ c ∈ L, b.choose k ≤ ((D.agreementSet f c ∩ T).powersetCard k).card := by
    intro c hc
    rw [Finset.card_powersetCard]
    exact Nat.choose_le_choose k (hloc c (hmemL c hc).1 (hmemL c hc).2)
  have htop : L.biUnion (fun c => (D.agreementSet f c ∩ T).powersetCard k)
      ⊆ T.powersetCard k := by
    intro U hU
    obtain ⟨c, -, hUc⟩ := Finset.mem_biUnion.mp hU
    rw [Finset.mem_powersetCard] at hUc ⊢
    exact ⟨le_trans hUc.1 Finset.inter_subset_right, hUc.2⟩
  have hchain : L.card * b.choose k ≤ T.card.choose k := by
    calc L.card * b.choose k
        = ∑ _c ∈ L, b.choose k := by rw [Finset.sum_const, smul_eq_mul]
      _ ≤ ∑ c ∈ L, ((D.agreementSet f c ∩ T).powersetCard k).card :=
          Finset.sum_le_sum hlow
      _ = (L.biUnion (fun c => (D.agreementSet f c ∩ T).powersetCard k)).card :=
          (Finset.card_biUnion hdisj).symm
      _ ≤ (T.powersetCard k).card := Finset.card_le_card htop
      _ = T.card.choose k := Finset.card_powersetCard _ _
  have hls : Proxigap.listSize C δ f = L.card := by
    show S.ncard = L.card
    rw [hL]
    exact Set.ncard_eq_toFinset_card S hfin
  rw [hls]
  exact hchain

/-- The localised bound for Reed–Solomon, where the agreement hypothesis is the
minimum distance. -/
theorem listSize_mul_choose_le_on_rs {k b : ℕ} (T : Finset ↥D.pts) {δ : ℚ}
    (f : ↥D.pts → F)
    (hloc : ∀ c ∈ Proxigap.RSCode F D.pts k, Proxigap.relDist f c ≤ δ →
      b ≤ (D.agreementSet f c ∩ T).card) :
    Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f * b.choose k
      ≤ T.card.choose k :=
  D.listSize_mul_choose_le_on _ T f
    (fun _ hc _ hc' hne => D.card_inter_agreementSet_lt f hc hc' hne) hloc

/-- **The payoff a concentration proof would have.**

If some part `T` of the domain carries agreement `b` for every list element, the
budget only has to accommodate the pair `(|T|, b)` rather than `(n, a)`:

```text
        C(|T|, k)  ≤  ε·|F| · C(b, k)      ⟹      |Λ(δ, f)|  ≤  ε·|F| .
```

This is the localised twin of `PerCode.listBoundHoldsFor_of_packing`, and it is
the shape any geometric argument would have to end in.  What it does not supply
is `hloc` — see `concentration_necessary` for why a *proportional* `b` is never
enough. -/
theorem listSize_le_of_concentration {k b : ℕ} (T : Finset ↥D.pts) {δ ε : ℚ}
    (f : ↥D.pts → F) (hkb : k ≤ b)
    (hloc : ∀ c ∈ Proxigap.RSCode F D.pts k, Proxigap.relDist f c ≤ δ →
      b ≤ (D.agreementSet f c ∩ T).card)
    (hbudget : ((T.card.choose k : ℕ) : ℚ)
      ≤ ε * (Fintype.card F : ℚ) * ((b.choose k : ℕ) : ℚ)) :
    (Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f : ℚ)
      ≤ ε * (Fintype.card F : ℚ) := by
  have h := D.listSize_mul_choose_le_on_rs T f hloc
  have hpos : (0 : ℚ) < ((b.choose k : ℕ) : ℚ) := by
    exact_mod_cast Nat.choose_pos hkb
  have hq : (Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f : ℚ)
      * ((b.choose k : ℕ) : ℚ) ≤ ((T.card.choose k : ℕ) : ℚ) := by exact_mod_cast h
  exact le_of_mul_le_mul_right (le_trans hq hbudget) hpos

end Smooth

/-! ## 3. A block, on its own, never helps -/

section Blocks

/-- **Localising to a block is never better than the whole domain**, as long as
the agreement inside the block is only proportional.

If `n = B·d` and the guaranteed agreement inside a part of size `d` is `b` with
`B·b ≤ a`, then

```text
        C(n, k)/C(a, k)   ≤   C(d, k)/C(b, k) ,
```

i.e. the global packing bound is at least as strong as the localised one.  This
is `choose_mul_choose_le` plus monotonicity of `C(·,k)`.

So the coset decomposition `μ_n = ⨆_j g^j·μ_d` — the geometric object every other
argument in this directory runs on — buys the prover **nothing** by itself. -/
theorem global_le_block_of_proportional {B d k a b : ℕ} (hB : 1 ≤ B) (hkb : k ≤ b) (hbd : b ≤ d)
    (hprop : B * b ≤ a) :
    (B * d).choose k * b.choose k ≤ d.choose k * a.choose k :=
  le_trans (choose_mul_choose_le hB hkb hbd)
    (Nat.mul_le_mul_left _ (Nat.choose_le_choose k hprop))

/-- **The block route needs rate `ρ ≤ 1/B` just to be non-vacuous.**

For the localised bound to say anything at all one needs `k ≤ b`; with only
proportional agreement `B·b ≤ a ≤ n` that forces `B·k ≤ n`, i.e. `ρ ≤ 1/B`.

At the prize rate `ρ = 1/2` this kills every `B ≥ 2` outright: a block would need
agreement `a ≥ 2k = n`, i.e. `δ = 0`.  Measured
(`experiments/localisation_never_helps.py`): at `ρ = 1/2` and `δ = 0.35` the
block bound is vacuous for `B = 2, 4, 8` at every `n`; at `ρ = 1/8` it is
finite but `8.9×` to `10^16×` weaker than the global one. -/
theorem block_rate_bound {B k a b n : ℕ} (hkb : k ≤ b) (hprop : B * b ≤ a)
    (han : a ≤ n) : B * k ≤ n :=
  le_trans (le_trans (Nat.mul_le_mul_left B hkb) hprop) han

/-- **Concentration is necessary.**

Contrapositive of `global_le_block_of_proportional`: if localising to a part of size `d` in a
`B`-fold decomposition ever *strictly* beats the global bound, the agreement
inside that part must exceed its proportional share, `a < B·b`.

That is the exact obligation a geometric prover-side argument has to discharge —
and it is the one thing the KKH families are designed to deny: their agreement
sets are unions of *whole* blocks, so `B·b = a` in every block and this theorem
applies with equality. -/
theorem concentration_necessary {B d k a b : ℕ} (hB : 1 ≤ B) (hkb : k ≤ b)
    (hbd : b ≤ d)
    (hwin : d.choose k * a.choose k < (B * d).choose k * b.choose k) :
    a < B * b := by
  by_contra hcon
  exact absurd (global_le_block_of_proportional hB hkb hbd (by omega)) (not_le.mpr hwin)

end Blocks

end Proxigap.Domain
