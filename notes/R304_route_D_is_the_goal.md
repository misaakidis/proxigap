# R304 — route D is not a route; it is the goal wearing a Galois orbit

Brief: `notes/BRIEF_R304_what_route_D_needs.md`, committed at 3db37e2 **before** the round.
Experiment: `experiments/r304_what_route_D_needs.py` (+ `_out.txt`).

## Headline

1. **The restatement is right in kind and wrong in quantifier**, and the correction is the round.
2. **The composition does not hold as stated** — its conclusion is item (3) of its own first
   premise, its second premise is universally true and does no work, and its verb is wrong.
3. **The obstruction, corrected and worse than expected: route D's clause (b) is a non-collision
   witness, strictly stronger than the conclusion it is used to prove, and FALSE at exactly the
   pairs whose existence that conclusion denies.**

---

## 1. The restatement: the orbit, not the point

Derivation, written before the check. pairSep n r A B = Res(Φ_n, c(x^r)) = N(c(ζ^r)).
Admissibility makes p split completely, so the primes above p biject with the φ(n) embeddings
ζ ↦ ω^k, k ∈ (Z/n)*. Reducing the norm through any one of them:

> pairSep ≡ ∏_{k ∈ (Z/n)*} ĉ(r·k)  (mod p)

A product vanishes iff a factor does, so

> **p ∣ pairSep(n,r,A,B) ⟺ ĉ vanishes SOMEWHERE ON THE GALOIS ORBIT r·(Z/n)* — not at r.**

**Checked at n = 16, p = 97 over 10,144 (pair,row) instances with nonzero pairSep:**

| form | mismatches |
|---|---|
| the brief's — `p∣pairSep ⟺ ĉ(r)=0` | **336** |
| the orbit form — `p∣pairSep ⟺ ĉ=0 on r·(Z/n)*` | **0** |

The difference is not cosmetic. |r·(Z/n)*| = φ(n), and **at the prize the orbit is 524,288 points
against a band of 4,096 — 128× the band.** The brief's version names one point of a set that is
two orders of magnitude larger, and every point of it is load-bearing.

## 2. What clause (b) therefore is — the round's actual finding

Substituting: `p ∤ pairSep(n,r,A,B)` ⟺ ĉ ≠ 0 on **all** of r·(Z/n)* ⟹ ĉ(r) ≠ 0 ⟹ **the pair does
not collide at row r.**

> **Clause (b) is a non-collision witness.** H says every non-block band pair *visibly fails to
> collide* somewhere. The conclusion says every pair that *does* collide on the whole band is a
> block. **H is the conclusion restated pair-by-pair with a strictly stronger witness.**

And the corpus already proves the witness is unavailable where it is needed.
`GALOIS.BAND.ORBIT.UNGATED` item (3), verbatim:

> "for every m in the orbit at least q/2 distinct primes above p divide x_m … hence **p^{q/2}
> divides N(x_1)**"

That is derived *from* a band collision. Hence:

> collides on the band ⟹ p^{q/2} ∣ pairSep at every band row ⟹ p ∣ pairSep at every band row
> ⟹ **clause (b) fails at every row.**

**Checked where collisions actually exist, because at (16,2) there are none and a check there
would be vacuous (R269's absence discipline).** At **(16,4), q = 3**, a search over the first
twelve admissible primes finds band-collision depth 3 at every one:

- **41 band-colliding pairs examined, 39 of them NON-BLOCK.**
- **Rows where p fails to divide a nonzero pairSep: 0.**

**Route D's clause (b) is false at precisely the pairs whose existence its conclusion denies. It
cannot be established by any argument that has not already established the conclusion. It is not
a lemma; it is the goal.**

**And it is not a mere tautology — it is strictly worse.** Exhibited: A = [0,1], B = [2,4], r = 1,
p = 97: |pairSep| = 194, so p ∣ pairSep and clause (b) **fails** — yet ĉ(1) = 20 ≠ 0, so **the pair
does not collide at row 1.** ĉ vanishes on the orbit at j = 3, *outside the band*. **The gap
between "does not collide" and "clause (b)" is exactly the part of the Galois orbit lying outside
[1,q]** — 128× the band at the prize.

## 3. The separator, run on the central composition

**P2 vs P3 are different predicates** — five separating objects computed (n = 16, p = 3, 5, 7, 11,
13: Aut(F_p) = 1 holds, Frob trivial fails). So the brief's *guessed* trap does not fire.

**But the composition fails for a different reason, and the brief's own prediction was right about
the symptom.** Three findings:

1. **P2 does no work.** `Aut(F_p) = 1` is true of *every* prime. A premise true of every prime
   cannot distinguish admissible from inadmissible primes, so it cannot be a leg of an argument
   whose conclusion is about what *admissibility* costs. **The composition reads three-legged and
   is two-legged.** (R297's own cell is (16,4)/the fold, not the band orbit — but that mismatch is
   not what kills it; universality is.)
2. **The conclusion is already banked inside premise 1.** `GALOIS.BAND.ORBIT.UNGATED` item (3):
   *"the decomposition group is trivial, so NO PER-PRIME CONSTRAINT PROPAGATES PAST THE BAND
   EDGE."* Stated at the prize, graded THM. **The composition is item (3) read back.**
3. **The verb is wrong, in the way that matters.** The row does not say the mechanism dies. It says
   the *per-prime* form dies and the *counting* form survives — next sentence: *"But counting
   works: … hence p^{q/2} divides N(x_1)."*

> **Corrected: admissibility does not kill Galois equivariance. It RELOCATES it to the norm, where
> it becomes exactly the divisibility route D must deny. Route D does not need a substitute for
> Galois equivariance — it needs Galois equivariance to be FALSE, and it is an identity.**

So the brief's proposed named requirement ("route D needs a substitute for Galois equivariance at
char p") is **not** the product. The product is its inverse.

## 4. The two pre-assessed candidates — both confirmed vacuous, one sharpened

**(i) BCH/MDS. Confirmed vacuous, for two independent reasons.** The brief's own reasoning is
right: supp(c) ≈ 2t ≈ n = 2²⁰ against q = 4096, and R299's two syndrome conditions sit in
dimensions 2¹⁹ and 2¹⁷, both far above 4096 — so the antipodal/dyadic reduction does **not** get
effective support below q. **But the sharper reason survives any improvement in support:** BCH
bounds *consecutive* Fourier zeros, and §1 shows clause (b) is about vanishing on a *multiplicative
coset* r·(Z/n)*, which is not an interval and has no consecutivity to exploit. Even with support
below q, BCH constrains the *band* and says nothing about the 128× larger *orbit*.

**(ii) Sparse-root counts (Prony / super-resolution). Confirmed vacuous and the lane is expelled,
not merely unpromising.** c is dense at the prize. R290(c3) banks that R185a already carries the
Prony/Ben-Or-Tiwari statement with the constant corrected for this object; R290(c)/(c2) expelled
the Arnold–Giesbrecht–Roche import because its prime acts on **exponents** while ours is the
**characteristic of the coefficient field**. §1 sharpens that expulsion: clause (b) is a statement
about the **mod-p DFT**, i.e. precisely the coefficient-field side AGR does not act on. **Do not
reopen.**

## 5. Registers

- **What route D would need, stated exactly, since that was the commission:** a proof that for
  every non-block band pair, ĉ is nonvanishing on some **full Galois orbit** meeting [1,q]. That is
  strictly more than rigidity itself. **There is no supplier because there is nothing to supply.**
- **What this does NOT retract:** R302's Λ_max results, and `GALOIS.BAND.ORBIT.UNGATED` itself,
  whose criterion (4) is untouched and whose deficit factor at the prize remains exactly 10.
- **The live question this leaves**, and I am not answering it here: `GALOIS.BAND.ORBIT.UNGATED`
  item (4) is the *only* criterion in either route that is a genuine sufficient condition rather
  than a restatement, and it fails at the prize by a factor of 10 in log₂|F| — with the row's own
  knife-edge identity q·log₂|F| = n turning the criterion into 1 ≥ 1 + ½log₂t, **impossible for
  any t ≥ 1**. That is a *structural* impossibility, not a quantitative shortfall, and it deserves
  its own adjudication.
- **Dependence on R303: none** — R303 is consumed as context only; nothing here uses no-mixing.
