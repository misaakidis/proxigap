# What remains to prove the prize — in words

**2026-08-20.** A plain-language statement of the ledger after rounds 390–409. Two mathematical
conditions remain, plus clerical work. Everything else is proved.

---

## 1. Where the proof stands

**The attack side is finished and unconditional.** For every admissible field and every rate on
the challenge menu, explicit words show the capacity cannot exceed `126/256`. This half needs
nothing from the domain: it is the observation that a line in the syndrome space always meets a
hyperplane, so at one step above the answer radius *every* candidate witness fires.

**The safety side is a complete chain of reductions, all proved, ending at two named
quantities.** In order: the pigeonhole collapse (machine-checked) removes everything but
correlated lines; translation by the certified codeword pair turns the two words into "dust"
(weight below the radius); the zero-codeword channel is isolated and contributes at most `126`
challenges; every remaining stray is pinned to a nonzero codeword, at most `42` per codeword;
the window family's determinant is computed and its degenerate locus classified — it is exactly
the "vote" locus, which certifies only the challenges already counted; each surviving stray is
routed to a statement about single words; folding turns those into pairs over a squared
alphabet, where one window still determines one object; the rung halves at each fold, so the
descent may be repeated; and after two folds the raw count already fits, with the total census
`2^{109.5}` against an allowance of `2^{127}` — a margin of `17.5` bits.

Two inputs to that chain are not yet proved. They are described below in plain terms.

---

## 2. Missing condition 1 — the scheduled family (the "Keystone")

**What it is.** After all the reductions, one family of candidate errors survives every
elementary argument: those whose error support is *pair-free* — it never uses both points of an
antipodal pair `\{x, -x\}` of the domain. This is not an artifact: it is exactly the family the
attack itself is built from, so it genuinely exists and genuinely produces bad challenges. Its
members are precisely the configurations for which the domain's own norm form vanishes
identically, so the family is *characterised*, not merely enumerated.

**What must be shown.** An upper bound on the number of *distinct* bad challenges this family
can produce, for an arbitrary line — not merely for the symmetric ones.

**What is known about it.**
* For the most symmetric line (the antipodal pencil) the count is known exactly: it is the
  "ladder", about `2^{100}`, and it is attained. So the family is not empty and the bound cannot
  be much better than that.
* Symmetry is the mechanism: when a configuration is invariant under one of the domain's
  reflections, half of the defining conditions follow from the other half, so symmetric families
  are solvable in abundance while generic ones are not. This is proved.
* The defining conditions never degenerate: they cannot hold identically as the free points of
  the configuration move (proved — and the quantity that forbids it is exactly the rung, the
  gap of two between the radius and the code's redundancy). Consequently every solvable
  configuration is rigid: move a single free point and it stops being solvable.
* The target is loose. Any bound below about `2^{126}` closes the half, and the truth is near
  `2^{100}`, so there are more than **26 bits of slack**: an order-of-magnitude bound suffices,
  and the exact classification is not required.

**Why it is hard, precisely.** Two standard routes are provably unavailable at this radius. The
naive pigeonhole is vacuous, because the number of candidate witnesses (`2^{251.6}`) dwarfs the
allowance (`2^{127}`). And counting the overlaps of agreement sets — the classical Fisher/design
argument — is vacuous *at every rate*, because non-correlation only forces two agreement sets to
share fewer than `s` points, while the double count needs them to share fewer than `s^2/n`, and
`s^2/n` is always the smaller number. So the bound must come from the algebra of the code, not
from the combinatorics of its agreement sets. That is not a limitation of our approach; it is a
theorem about what those approaches can give.

**The sharpest current form.** Because the domain is a group, the whole question compresses to
four dimensions: each candidate window contributes a point in a four-dimensional space, and it
is "bad" exactly when that point lies on one fixed quadratic hypersurface there. All the moments
of that point family are known in closed form — the group turns every sum over windows into a
resultant. **What is missing is the step from exact moments to a bound on how many of those
points lie on the quadric.**

---

## 3. Missing condition 2 — the field's one question (the "dirt")

**What it is.** Every step above is characteristic-free: it holds over the rationals, and the
configurations that satisfy it are determined by the domain alone. But a prime can create
*extra* solutions that do not exist in characteristic zero — an accidental coincidence modulo
`p`. Such an accident is exactly one thing: a nonzero vector with entries in `\{0, +1, -1\}`,
with at most `n/4` nonzero entries, lying in the prime ideal of the cyclotomic ring above `p`.
In lattice language: **a short vector in one ideal lattice.**

**What must be shown.** That the prize's prime admits no such vector.

**What is known about it.**
* If the prime is larger than `(n/4)^{n/4}` — about `2^{384}` at the prize's parameters — no such
  vector can exist: the canonical embedding of a two-power cyclotomic field is orthogonal on the
  power basis, so the arithmetic-geometric mean inequality bounds the norm of any such vector
  below the prime. This is proved, in two lines, and it is `640` bits sharper than the previous
  threshold in the ledger.
* The prize's prime is below `2^{256}`, so that argument leaves a gap of about `128` bits. **The
  gap is quantified and structural: no argument based on sizes and norms alone can close it at
  the prize's own field.**
* Sharpening the same inequality shows an accident would have to be *spectrally flat* — its
  autocorrelation nearly perfect — which is the classical circulant-Hadamard regime, an object
  believed not to exist at two-power lengths.
* Direct measurement over hundreds of admissible primes at small domain sizes shows the number
  of accidents tracking the pure heuristic (cube size divided by prime) with **no exceptional
  prime anywhere**, and every accident that does occur being a short lattice vector, as
  predicted. At the prize's parameters that heuristic is `2^{-153.6}`: zero accidents expected,
  with an enormous margin against a demand that merely asks for fewer than `2^{26.5}`.

**What would close it.** Either (a) a certificate for the specific prime — a finite lattice
computation showing the ideal's shortest vector, measured in the canonical embedding, exceeds
`90.5`; this is feasible and is the "kernel certificate" the ledger has carried for many rounds;
or (b) a structural theorem covering all admissible primes, for which the flatness dichotomy is
the natural route.

**What is already unconditional here.** The safety half holds for all but an explicit thin set of
admissible primes (density below `2^{-58}`), for every prime above `2^{384}`, and over every
field where the ternary configurations are generic.

---

## 4. Clerical remainder

* Compose the two routing branches once, level-uniformly, checking there is no double counting
  between "the direction is dusty" and "the direction is not" — elementary, half a day.
* Lean: formalise the averaging obligation (`O2`) and the kernel certificate. The pigeonhole
  collapse is already machine-checked.
* Fold rounds 390–409 into the paper; the architecture is already written as a ten-step chain
  with four tools.

---

## 5. Summary

| # | condition | in one sentence | status |
|---|---|---|---|
| 1 | **Keystone** | the pair-free family cannot produce many distinct bad challenges | open; `26` bits of slack; reduces to a four-dimensional incidence question with exact moments |
| 2 | **Dirt** | the prime ideal contains no short ternary vector | open at the prize's prime; proved above `2^{384}`; measured true everywhere tested |
| 3 | bookkeeping | branches composed without double counting | clerical |
| 4 | Lean | `O2` and the certificate | clerical |

With (1) and (2), the capacity of the prize instance is exactly `126/256` and the census is
`2^{109.5}` against `2^{127}`. Without them, what stands unconditionally is: the attack at every
rate, the collapse, the entire reduction chain, and the safety half for almost every admissible
prime.

**The prize is not proved.**
