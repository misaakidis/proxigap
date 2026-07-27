# What formalizing the domain taught us

*Running log. Each entry is something that was **not** visible in the prose
corpus and became visible only because the proof had to typecheck. Newest
last. Companion register of what is still missing: `GAPS.md`.*

---

## 1. The PTE floor and block elimination are the same theorem

`notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md` §1 proves "the floor": a nontrivial
PTE pair has size `a ≥ w + 1`, because `p_1…p_a` determine `σ_A`.
`notes/MILESTONE_B4_FIRST_MEASUREMENT.md` §3 proves `t`-block elimination by a
step it states independently: "Newton's identities give `e_1…e_{|U|}`, hence
`σ_U`, hence `U`."

These are one lemma. In Lean, `Ew_inj_of_card_le` (`Elimination.lean`) is a
ten-line corollary of `IsPTE.card_ge` (`PTE.lean`) — a collision between two
sets of size `≤ w` *is* a nontrivial PTE pair below the floor.

**Consequence.** There is no independent leverage on the two. Any improvement
to the floor improves block elimination by the same amount, and any argument
that cannot move the floor cannot move `IT.INJECTIVITY` either. The corpus's
`MILE.PTE` and `MILE.TBLOCK` should be read as one claim with two faces, not
as two results that happen to agree.

## 2. The condensate is characteristic-free; every upper bound is not

`Smooth.choose_le_lambdaMax` (`Condensate.lean`) has exactly two hypotheses:
`d ∣ n` and `w < d`. **No characteristic condition, no primality, nothing
about `p` at all.** The blocks vanish because a geometric series over `μ_d`
sums to zero, which is true in every field.

Every upper bound in the directory carries `∀ k ≤ w, (k : F) ≠ 0` — the
Newton-inversion hypothesis. `Ew_inj_of_card_le`, `IsPTE.card_ge`,
`card_fibre_le_of_selector`, `lambdaMax_le_injectivity`: all of them.

**Consequence.** The corpus's forced/accidental split
(`notes/THE_MECHANISM.md`) has a sharper formulation than "structured vs
generic":

> **forced = provable without knowing the characteristic;
> accidental = everything the characteristic hypothesis is needed to exclude.**

That is a criterion you can apply to a candidate argument before running it:
if a proposed bound never uses `p`, it can only ever see the condensate.

## 3. Complement duality is exact only on `m ≤ n`, and Lean found the boundary

`MILE.DUALITY` is stated unconditionally in the notes. The Lean proof would
not close without `m ≤ n`, and the counterexample is immediate: at `m > n` the
fibre is empty so `Λ_max(m,w) = 0`, while `n − m` truncates to `0` and
`Λ_max(0,w) = 1` (the empty set has syndrome `0`). Also needed: `w < n`, so
that `p_r(μ_n) = 0` covers every syndrome coordinate.

Trivial once seen, and it changes nothing — but it is the first of several
places where a note's "exactly" was one hypothesis short of true, and the
hypothesis is the interesting part: `w < n` is what makes the duality an
argument about the *domain* rather than about the fibre.

## 4. Block vanishing does not need the block index to be in range

`psum_block_eq_zero` holds for **every** `j : ℕ`, not only `j < B`. Only the
*counting* statements (`card_blockUnion`, `blockUnion_injOn`, the condensate)
need `j < B`, and they need it for disjointness, not for vanishing.

**Consequence.** Syndrome-invisibility is a property of the subgroup `μ_d`,
not of the coset representatives or of how blocks are indexed. Anything that
tries to exploit a clever indexing of the blocks is exploiting nothing.

## 5. The blocks are within a factor two of the floor, and that is forced

`lt_d0 : w < d₀(w)` and `d0_le_two_mul : d₀(w) ≤ 2w` sandwich the block size
against the PTE floor `a ≥ w + 1`:

```text
        w + 1  ≤  d₀(w)  ≤  2w .
```

The blocks are a structured family sitting at most a factor two above the
smallest size any collision can have. This is why "are there other structured
families?" is a sharp question rather than a vague one: there is almost no
room between the floor and the blocks for a second family to hide, and the
census confirms the first non-block pair appears at `d₀ + 2`.

## 6. The ℓ²/ℓ^∞ gap is exactly two inequalities, with nothing between them

`Λ_max^r ≤ Σ_z h_z^r ≤ Λ_max^{r−1} · C(n,m)` (`Energy.lean`). Both are
one-liners: the left is `single_le_sum`, the right is `h ≤ Λ_max` termwise.

`GAP.SA.TO.C1` records that an ℓ² programme cannot reach an ℓ^∞ target. Its
entire content is the `r`-th root between those two lines. There is no subtler
relation to look for and no third inequality to find — which is worth knowing
before spending another session looking for one.

## 7. Triage rule: algebraic witness vs unbounded search

The claims that formalized in an afternoon all have an **algebraic witness**:
a geometric series (`Vanishing`), a bijection (`Duality`), a locator
polynomial (`PTE`), an explicit family (`Condensate`), a pigeonhole
(`Elimination`).

The claims that did not are exactly the ones whose content is an **existential
over an unbounded search**: `CondensateExact` ("no syndrome ever accumulates
more"), `OnlyBlocksBelow` ("there is no other structured family"). These are
`def`s in `Targets.lean`, not theorems, and no amount of Lean effort would
have changed that — they are open because they are open.

This is usable as triage. Before attempting a claim, ask which kind it is. A
`MEASURED` claim with an algebraic witness is a formalization task; a
`MEASURED` claim whose content is the absence of a counterexample is a
research task wearing a formalization costume.

## 8. The seam between the Domain layer and the 680 challenge is unproved

This is the one that matters, and it is recorded in full as `G-DICT` in
`GAPS.md`.

`objects.md` line 18 states `Λ_max` is a "reparameterization of the list face
**[exact]**", and `notes/core_object.md` derives it "via the
interpolation/Prony bijection". Neither the bijection nor its exactness is
proved anywhere in the corpus, and it is not formalized here.

What *is* provable, and is the honest content of `notes/THE_MECHANISM.md`, is
one step short of it:

```text
    E_w(M) = E_w(M')   ⟺   deg(σ_M − σ_{M'}) < k ,        k := m − w
```

for `m`-subsets `M, M'` — the syndrome fibre is exactly the set of `m`-subsets
whose locators lie in **one coset of the degree-`<k` polynomials**, i.e. one
coset of the Reed–Solomon code in the space of monic degree-`m` polynomials.
That is a genuine RS statement and it is now `Locator.lean`.

The remaining step — from "coset of `RS_k` in locator space" to
"`|Λ(RS[F,μ_n,k], δ, f)|` for a received word `f`" — is a different statement
about a different object (agreement of *values*, not splitting of *locators*),
and it is the load-bearing seam of the whole programme. It has no proof in the
corpus.
