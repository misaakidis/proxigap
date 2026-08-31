# SYNTHESIS — THE MASS LAW (S128–S140): the minimal-mass safety theorem, the Olson ladder closed on the even branch, and the odd branch reduced to one cluster equation

**2026-09-01, S lane.** Consolidates thirteen rounds: the synthesis/litreview
round (S128), connectivity case 1 (S129 four-address lemma · S130 leaf audit ·
S131 small-mass pair-rigidity · S138 the closing), the import (S132), the mass
ladder (S133 Olson rungs · S134 octave step mechanized · S135 step symmetry
proved · S136 carry ledger + trinomial lemmas · S137 machine pass + σ-filter),
and the odd branch (S139 packet⊔point kill · S140 cluster equation). Successor
to `SYNTHESIS_THE_SURGERY`; eleventh in the chain. Operative document:
`SAFETY_2ADIC.md`.

---

## 1. THE HEADLINE — two theorems

> ### **THE MINIMAL-MASS SAFETY THEOREM `[P]` (S138).** At every conductor, every mass-6 phase member is a lift-tower over the enumerated h=8 base, and is therefore safe. *The first completed infinite stratum of safety(3)* — proved by law and equivalence (the mass-6 lift law ∀h + the lift equivalence), not by census.
>
> ### **THE EVEN-BRANCH MASS THEOREM `[P]` (S135).** No phase set has mass `≡ 0 \bmod 4` (and a phase multiset of such mass is exactly a doubled multiset). With rung 0 (`m ≡ 3` dead) and the scope pin (`m ≤ 2` vacuous): **phase masses are `≡ 1, 2 \bmod 4`, minimal mass 6** — mass quantization is closed on two of its three branches, with clean multiset scoping.

## 2. HOW CASE 1 CLOSED (S129–S131, S136–S138)

Parity decoupling split the mass-6 law by parity classes; **small-mass
pair-rigidity** (no set of mass 3, 4, or 5 is pair-phase — five-line proofs
via the matching observation: equal-label pairs are vertex-disjoint) killed
`(5,1)` for all `h`; the `(3,3)` split became **one trinomial equation**
(ι-equivalence), whose solutions exist (474 at h ≤ 64) but all fail **the
σ-consistency filter** — proved uniformly in two lines (`t ≡ Σ\exp \bmod 4`
always, membership needs `Σ+2`); the `(4,2)` split died in a five-branch case
tree, **every branch a parity clash**, with the h=8 base family *derived* as
the unique κ=3 survivor. Complementation duality (`N₃ = N_{m−3}(σ−·)`) gave
the minimal-mass-6 theorem en route.

## 3. THE LADDER (S133–S135)

Olson's method (imported at S132): the phase identity extracted digit-by-digit.
The rungs mechanized — **rungs `0..2^j−1` ⟺ fold-multiset phase at conductor
`2^j`, affine in the second digits** — and verified wholesale (15/255/65,535
periodic patterns UNSAT at three octaves). Then **the step symmetry proved in
six lines**: the rung block is one ring equation (`R_a(r) = ε_{a−2r}`), the
packet descent yields `m₀·ω(y²) = σ₃(m₀)` with `ω` of even mass, and the
depth/mass clash (sampler preserves depth, Frobenius doubles it ⟹ `ω̃` a unit
⟹ odd mass) kills every pattern at every octave at once. *The engine is the
gate in miniature: a sampler coboundary no isogeny of the wrong parity can
match.*

## 4. THE ODD BRANCH (S134, S136, S139–S140)

The no-go (S136): the per-level relaxation is SAT at every conductor — the
`m ≡ 1` kill lives **only in the cross-level carries**
(`ν̄ = ν + ν' + εε'` — destructive interference deposits its energy one digit
up; in the bright/dark-state dictionary of Villas-Boas et al.
(arXiv:2112.05512, cited at S137): **the carries are the entanglement between
octaves**). Both maximizer families are dead: **coset⊔point** (S137:
`ē₃ = m_{3A} + y^x m_{2c+2H}`, depth `h − 2^{t+1} < h`) and **packet⊔point**
(S139: the functional equation forces `v(m_B) = h/2`, impossible below degree
`h/2` — four lines). Then S140 unified the remaining strata: **every odd
member folds to `ē₃(W̄) = \mathrm{Frob}(ḡ)·m_{W̄}`**, the packet block
eliminates, and the residue is **the cluster condition** (the normalized
triple class is even-supported) — passed automatically exactly by
**lift-shaped clusters**: the odd endgame is **THE CLUSTER DESCENT** through
the lift machinery, walled by per-level depth clashes, terminal at the base.

## 5. THE IMPORT (S132, S137)

Five tools cited, not claimed (CMSvS sharp depth–weight law — with **the
half-depth corollary**: every phase member has `v(m_S) ≤ h/2`, packets
extremal; Jennings filtration; permutation-module coinvariants/Morris–Shore;
Lucas/Nottingham; mod-2 PTE + weight-retention); Olson promoted to the mass
route (executed, S133–S135); P5 (one global index) adopted as the surgery
restructuring directive; the dictionary upgraded to bright/dark collective
modes with **entanglement, not interference, as the load-bearing structure**;
novelty confirmed (block decomposition, lift equivalence, packet transport,
index-flow law — no prior art).

## 6. OPEN, IN ORDER

1. **The cluster descent** (the odd branch's endgame — mono-parity clusters
   through the lift machinery + per-level depth clashes; closing it closes
   mass quantization).
2. **Higher-mass connectivity** (masses 10, 14, … — the surgery moves' home
   turf; the h=16 census families as the map).
3. **The S138 case-tree machine asserts** (queued; every branch is a two-line
   parity clash, but the bookkeeping deserves its harness).
4. The sum rule (Pless form), P5 restructuring, the standing
   verification/scope conditions of `SAFETY_2ADIC.md` §3.

**Arc capstone: thirteen rounds — one completed infinite stratum of safety(3),
one branch of the mass law proved in six lines, one branch reduced to a single
cluster equation, five tools given their true names, and a base that is no
longer an exception but a derivation. Safety(3) is not proved; the prize is
not proved. But for the first time, a piece of it is finished — everywhere,
unconditionally — and the rest of the mass law is one descent away.**
