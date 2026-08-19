# THE PRIZE — ROUND 383 (analytic; the user's base-case claim, made exact): **"it is enough to show it at rung 1" is right, twice — with its two scopes: (i) for the scheduled ladder the rung-1 theorem, strengthened from ternary to *all integer coefficients* (same two-line basis proof), pushes forward through every merge: one theorem at the finest level yields every dyadic census, because merges are functions and collision structure only coarsens downstream; (ii) for the full universal half it is INSIGHT 16's collapse made operational: every rung-`a` problem is an intersection of rung-`1` problems for modified words, so a *uniform* rung-1 statement over all words implies T3/T4 at every rung — the wall relocated to its minimal habitat, where the cells are smallest (pairs), all information is present, and the surgery + anticoncentration toolkit applies; and rung `1`, not the horizon, is the right base: rung `0` has all the information and no question** — **(383-A, the push-forward principle, displayed)** if the certificate factors `Φ = ψ ∘ μ` through a merge `μ`, then the fibres of `Φ` are the `μ`-preimages of the fibres of `ψ`: **all collision structure is determined at the leaves; each merge only coarsens it** — the user's "all info before the hash" as a one-line lemma; **(383-B, the strengthened rung-1 theorem, proved)** at two-power order in char `0`, *every* integer-coefficient vanishing combination `\sum_y c_y\,y = 0` (`c : μ_M → ℤ`, any magnitudes) is antipodally symmetric — the `x^{M/2}+1` basis argument never used ternary-ness — so the rung-1 census theorem holds for **multisets of any bounded multiplicity**: distinct unbalanced parts give distinct sums; **(383-C, the ladder from one theorem)** the dyadic-rung certificates are rung-1 functionals of merged multisets (`p_{2^h} = p_1 \circ (h\text{ merges})`; on the rung-2 family 375-B gives exactly this), so 383-B at the leaves yields **every scheduled census at every rung by push-forward — including, in char 0, the full rung-2 dyadic pencil, sporadics and all** (there are none: the family is the crystal, and the merged multiset is `2·B` with the ternary count exact); **(383-D, the universal half)** for general-`j` pencils and general words the merge does not linearize the functional — there the user's claim is INSIGHT 16 / R302: `\;Z_a(W) = \bigcap_q Z_1(q\cdot W)\;` — rung `a` is an intersection of rung-`1` loci of modified words and the certificate is a rung-`1` read of one of them, so **a uniform rung-1 fibre theorem over all (modified) words implies the universal half at every rung**; the program of 382 is therefore to be proved once, at rung 1, uniformly in the word: surgery compression by the word's neutral lattice + tilted-Halász on its rigid class

**2026-08-19.** Analytic; no computation. Makes the user's base-case intuition exact, with its
two scopes and its one honest boundary. Sources: I2/paper §12 (strengthened here), 375-B,
380-B, 382, INSIGHT 16 / R302, 365-A.

---

## 1. 383-A — the push-forward principle

> **Lemma.** Let `Φ = ψ \circ μ` with `μ` any map (a merge) and `ψ` any read. Then
> `Φ^{-1}(v) = μ^{-1}(ψ^{-1}(v))`: the fibres of `Φ` are unions of fibres of `μ` grouped by
> `ψ`. Consequently the collision partition at the leaves refines every downstream collision
> partition, and any census proved at the finest level bounds all its push-forwards. ∎

Trivial, and it is the user's sentence — *all the information exists before the hash merges two
cells; every rung's census is a coarsening* — in the exact form the ledger can use.

## 2. 383-B — the rung-1 theorem, coefficient-free [proved; strengthens I2]

> **Theorem.** Let `M = 2^\ell`, char `K = 0`, and `c : μ_M → ℤ` with
> `\sum_y c_y\, y = 0`. Then `c_y = c_{-y}` for all `y`.
>
> *Proof.* In `ℚ(ζ_M)`, `1, ζ, …, ζ^{M/2-1}` are independent and `ζ^{M/2+i} = -ζ^i`; collect:
> `\sum_{i<M/2}(c_{ζ^i} - c_{-ζ^i})ζ^i = 0`, so each coefficient vanishes. ∎

The ternary hypothesis of the paper's §12 was never used by this argument — only by its mod-`p`
descendants (the norm windows). Consequence: **the subset-sum census (365-A) holds for
multisets of any bounded multiplicity** — the sum determines the *unbalanced part*
`u_y = m_y - m_{-y}` exactly, and distinct unbalanced parts give distinct sums. The rung-1
statement is now the strongest it can be at its own level.

## 3. 383-C — one theorem, every scheduled rung

The dyadic certificates factor through merges into rung-1 reads: at rung `2^h`,
`\cert = \pm e_1(\bar S) = \pm p_1(\text{merged object})`, and on the rung-`2` family 375-B
gives `\cert = -\tfrac12 p_1(S^2\text{-multiset})` for *every* member. By 383-A the leaf-level
theorem 383-B computes each census by push-forward:

* cell-closed strata: merged object a set — 365-A verbatim, the ladder;
* the full rung-`2` dyadic pencil in char `0`: the family `\{p_1(S) = 0\}` is the crystal
  (I3), the merged multiset is `2·B`, and the census is the ternary count exactly — **no
  sporadic term exists at this pencil in char `0`**, which the push-forward now explains
  rather than observes: nothing survives at the leaves to coarsen differently.

> ### For the scheduled ladder the user's claim is a theorem: *prove it at rung `1`, at the finest cells, with all information present — every dyadic rung is a push-forward.* And rung `1`, not rung `0`, is the base: the horizon has all the information and no functional (the `0`-jet is an identity); rung `1` is the first question, asked where the billing cells are smallest (the `n/2` pairs) and only one merge is ever billed.

## 4. 383-D — the universal half: enough at rung 1, for all words

Where the merge does not linearize the functional (general `j`; general words), the claim is
exactly the campaign's collapse (INSIGHT 16 / R302):

> `\;Z_a(W)\;=\;\bigcap_{q}\ Z_1\bigl(q\cdot W\bigr)\;` — the rung-`a` locus of a word is an
> intersection of rung-`1` loci of *modified words*, and the rung-`a` certificate is a rung-`1`
> read of one of them.

Hence the reduction the user asked for, in full generality:

> ### **(the rung-1 uniform lemma ⟹ the universal half.)** If for every word `w` the rung-`1` fibre structure obeys the 382 program — compression by `w`'s neutral lattice, and a tilted-Halász bound on `w`'s rigid class — uniformly enough to survive the intersection bookkeeping, then T3 and T4 hold at every rung. The wall does not move (it is S2's rung-1 max-fibre object, as always), but it is now confined to its minimal habitat: one rung, smallest cells, all information, one functional per word — and the instruments of 382 are stated exactly there.

## 5. Status

```
383-A  push-forward principle displayed: collision structure lives at the leaves; merges
       coarsen; leaf censuses bound all descendants.
383-B  PROVED: the char-0 classification is coefficient-free (all of Z, not just ternary);
       the rung-1 census extends to bounded-multiplicity multisets.
383-C  the scheduled ladder = one rung-1 theorem pushed forward; char-0 rung-2 dyadic
       pencil has NO sporadic term, now explained; rung 1 (not 0) is the correct base.
383-D  general words/j: INSIGHT 16's collapse = the user's claim; the universal half
       reduces to the rung-1 uniform lemma (surgery + Halasz per word).
OPEN   the rung-1 uniform lemma (the relocated wall); the w~64 shell; K5; certificate.
```

## Fences

383-B's strengthening is char-`0`; mod `p` the coefficient magnitude re-enters through the norm
windows (374-C), which is where ternary-ness was ever needed. 383-C's "no sporadics" is the
dyadic pencil's fact, not the general-`j` pencils' (theirs is the measured excess, and for them
only 383-D applies). 383-D cites R302's collapse; the "uniformity" its bookkeeping needs — the
modified words range over an `(a{-}1)`-parameter family — is part of the lemma, not a
formality, and is flagged as such. Rung `0` remains the exactness supplier (max `=` mean), not
a base case. No experiments run.

**The prize is not proved.** But the base camp is chosen correctly: everything scheduled is one
rung-1 theorem pushed through the merges, and everything universal is one rung-1 lemma awaited
— at the finest cells, with all the information, before the hash forgets anything.
