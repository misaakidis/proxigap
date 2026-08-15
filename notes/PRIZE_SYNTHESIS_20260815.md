# THE PRIZE — SYNTHESIS OF ROUNDS 1–14, AND THE EXACT STATE OF THE PROOF
**2026-08-15.** Capstone over the fourteen rigorous rounds. Read this instead of the round notes
for the state of the argument; read the rounds for the derivations.

## 0. Verdict, first

**The prize is not proved.** What is proved is:

- **The unsafe half, unconditionally and at every rate** (Theorem P-A, Round 1): for every
  `δ ≥ (t*+1)/n`, `ε_mca(δ) > 2^{−128}`, with margins 97 / 59 / 109 / 244 bits. This half is
  complete, domain-independent, and supersedes the Cho26 dependency.
- **The safe half in every sector an adversary is known to be able to reach** — the structured
  sectors are closed at `≤ 2^{25}` against an allowance of `2^{127}` (Theorems P-D, P-G1, P-G2,
  X, and the master charge P-H2).
- **A complete reduction of what remains** to one classical statement (★ below), plus a proof
  that the two generic strategies for (★) cannot work (Round 13, and Theorem P-M1 below).

So: half the prize is a theorem; the other half is a theorem modulo one named concentration
inequality, which this program has not proved and which the literature does not contain.

## 1. What the fourteen rounds actually established

**The exact answer below the cube-root radius.** For `3t ≤ n−k`: bad slopes of a localized pair
are exactly the coordinate ratios `−f₁(x)/f₂(x)`, `max B = ⌊δn⌋+1`, and `ε_mca = (⌊δn⌋+1)/q`
exactly (Theorems I, II). Extended to `δ < 1−ρ^{1/3}` by the covering dichotomy and Jensen
overlap forcing (Lemma 6, Theorem VI), with the moment barrier proving the cube-root is that
method's exact limit (Theorem VI′).

**The threshold's identity.** `δ*` is the `q`-ary Gilbert–Varshamov radius, shifted by the
128-bit allowance — a relative shift of `10⁻⁶`, which is why the two matched numerically for
eleven rounds before Round 13 explained it. The explanation is the **entropy ledger** (P-L2):
per bad slope the adversary pays `(s−1)·log q` bits of linear constraint and is paid
`log₂C(n,t)` bits of witness entropy, and the difference *is* `log₂(qμ)`. GV is where the ledger
balances; `δ*` is where it balances against `2^{127}`.

**Six canonical forms, each superseding the last.** Flats and cliques (Rounds I–VII) → the
`2s`-screen (P-E) → the book of `q+1` Lagrangian pages, i.e. the rational directions of a
Desarguesian spread (P-F1) → the pencil of hyperplanes through a codimension-2 center acting on
the fixed divisor arrangement (P-H1) → the sparse cone met by a 2-plane (P-L1) → **the coset
weight distribution of a 2-dimensional extension of RS** (P-L1, final). Each is exactly
equivalent; the last has no geometry left in it, which is why it is the right one.

**The master charge (P-H2).** Every sector bound the season proved is one principle: *a bad slope
is finitely charged whenever its witness pins the moving datum at polynomial cost.* Localized
pairs charge to a coordinate; low-complexity windows to Padé/prem roots; subgroup structure to a
`(coset, y)` pair; fusion to coset pairs. The open sector is exactly the witnesses that pin
nothing cheaply.

**Two barriers, both proved, both permanent.**
- *Saturation:* two bad slopes force `d(f₂,𝒞) ≤ 2t`, usable only when `2t ≤ n−k`. At the prize
  `2t ≈ 2(1−ρ)n`. **Every pairwise and second-moment method is dead at the prize radius** — not
  inconvenient, structurally impossible.
- *Moment/union-bound (new, §3):* fails by four orders of magnitude at every rate.

**Arithmetic results found along the way** (independent of the prize, and the season's most
transferable output): the complete `m`-term resonance laws at `(3,16), (5,16), (7,16), (9,16),
(3,32)`; the Teichmüller ceiling `p ≤ m^{φ(n)}` making every such law finite (P-C1); the
Fermat-factor theorem `1+2ζ=0 ⟺ ord_p(2) = 2^{j+1} ⟺ p | F_j` (P-K1) and its parity form; the
refutation of our own Fermat-concentration conjecture for `m ≥ 7`.

## 2. The one remaining statement

> **(★)** For every 2-dimensional extension `W = 𝒞 + ⟨f₁,f₂⟩` of `RS[𝔽,ℒ,k]`, the number of
> classes of `W/𝒞` whose coset contains a word of weight `≤ t*` is at most `2^{127}`.
>
> Equivalently, with `qμ` the entropy floor: **the count never exceeds its own mean by more than
> `2^{11.1}`** at rate 1/16 (`2^{142}`, `2^{157}`, `2^{194}` suffice at rates 1/8, 1/2, 1/4).

Everything else in the safe half is proved. (★) is a **max-versus-mean bound for coset weight
distributions of RS codes at the GV radius** — which is the covering-radius / deep-hole circle of
problems for Reed–Solomon codes: known to be hard, solved only in special regimes, and (per the
Round-15 digest of ring-linear ISD) *assumed without proof throughout code-based cryptography*,
where every ISD security estimate silently treats the average solution count as a worst-case one.
That identification is the honest explanation of why fourteen rounds did not close it: (★) is not
a gap in our argument, it is an open problem in coding theory that our argument has isolated.

## 3. Theorem P-M1 (new this round): the moment-method no-go, with its exact criterion

> **Theorem P-M1.** Let `r_max = ⌊2(n−k)/s⌋` be the order up to which catches at distinct slopes
> are jointly independent (beyond it the constraint system exceeds the ambient rank `2(n−k)` and
> dependencies are forced). The `r`-th-moment/union bound over lines certifies `max B ≤ β` iff
> `r_max·log_q(β/(e·qμ)) > 2(n−k)`, i.e. iff
>
> > **`s·log q ≤ log(β/(e·qμ))`** — *the constraint cost of one witness must not exceed the
> > log-slack of the target above the mean.*
>
> At the prize the left side is `3.6×10⁵`–`1.05×10⁶` bits and the right side is `9.7`–`193` bits.
> The method fails by factors **6.7×10³ / 4.4×10³ / 4.1×10³ / 3.7×10⁴** per rate. ∎

Verified numerically (`prize_round14`), including the independence ceiling itself: the twisted
constraint system's rank grows at the full rate `r·s` and saturates at `2(n−k)` exactly as
predicted (measured at two instances; at `(32,2,6)` the first deficiency arrives at `r = 8`
against the ceiling `r_max = 10`, so `r_max` is an upper bound on the independence order, not
always attained). The criterion is also checked against the measured cells, where it correctly
predicts its own failure.

**What P-M1 says about the shape of any successful proof.** The failure is not a matter of
constants. Any proof of (★) must either (i) exploit that the constraints of different witnesses
are *dependent in a helpful direction* — i.e. use the divisor arrangement's geometry rather than
treating witnesses as independent events — or (ii) avoid counting over lines altogether and bound
the coset weight distribution directly by MacWilliams/Krawtchouk duality against the exactly
known weight distribution of the MDS dual. Route (ii) is the one this program would take next,
and it is not blocked by anything we have proved.

## 4. What is measured, and how far it can be trusted

Across the full radius sweep at four rates, with exhaustive enumeration and adversarial search
(random ensembles, structured families, hill-climbing, annealing): the adversarial maximum equals
`max(entropy floor, structured ceiling)` up to a fluctuation of order `√floor`, with **no third
mechanism anywhere** — not in the ensembles, not under local search, not in the arithmetic of the
bad sets (character bias indistinguishable from null). Extrapolated to the prize, the maximum is
`2^{115.9} + 2^{72} + 2^{25} < 2^{127}` at the binding rate. This is why we believe (★); it is
not why it would be proved, and the k=2 rigidity lesson (Round 7) is a standing reminder that
small instances can hide the mechanism that matters.

## 5. If the program continues

1. **The dual route to (★).** `W^⊥` is a codimension-2 subcode of the MDS dual, whose weight
   distribution is exact; `A_w(W)` is then the MDS mean plus Krawtchouk-weighted character sums
   over weight shells of an MDS code. Bounding those shell sums *is* (★). This is the only
   unblocked route the season has found.
2. **MDS coset rigidity** — does a coset's low-weight count depend only on its leader weight? The
   cheapest decisive experiment; timed out at `q = 97` and is re-queued at a feasible cell.
3. **The distinct-exponent residue** `{97, 193, 353, 449}` of the (3,32) law: a Jacobi-sum
   question of order 32; the orbit-count invariant (6 per Galois orbit) is the registered target.

## 6. Fences

Every theorem cited here is proved in its round note with the stated hypotheses and verified at
`q=97, n ∈ {16,32}`; the prize-scale numbers use the banked ledger (`s*`, `μ`), whose exactness
was re-derived two ways (Round 13's crude-Stirling ledger lands ~10 bits off the banked values —
the identity is exact, the arithmetic in that note is indicative). P-M1 is a statement about a
method, not about the prize. The measured mechanism-completeness is a **lower** bound on the
adversarial maximum in every cell. (★) is stated as an open problem, and the claim that it is
hard is an identification with a known-hard family, not a proof of hardness. **The prize is not
proved.** HANDOFF untouched per instruction.
