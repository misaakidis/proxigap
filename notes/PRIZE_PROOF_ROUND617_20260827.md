# PRIZE ROUND 617 — THE ULTRAMETRIC COLLISIONS, CLOSED INTO ONE LAW: branching solutions of the ternary collision equation are **CO-BALLS WITH A HALF-BALL DEFECT PAIR** — `S = ℤ/h ∖ (B ∖ P)`, `B` a 2-adic ball, `P` a pair inside one half-ball of `B` (empty at the bottom scale) — census-complete at `h = 16`, all 40/192/864 predicted members solve at `h = 16/32/64`; the `⟨3⟩`-orbit constancy is the ball tree's Galois-equivariance; R608's carry dichotomy identifies these as exactly the supports whose parity cheat-books close; and **one layer kills them all: `[LIN]` is insoluble on every tower member of every scale at `h = 32`**

**2026-08-27. The return to the ultrametric collision frame (R608), now with R616's equation in
hand — and the two frames fuse** (`experiments/r617_{coball,killscales}.py`). The classification
that looked like accumulating classes is one ultrametric sentence; the kill that looked like
three layers is (measured) one layer.

---

## 1. THE CO-BALL LAW `[M; census-complete at h = 16; one direction verified at three scales]`

Pass to the missing set `M := ℤ/h ∖ S` (the co-support): `e₁(S) = Z + e₁(M)`,
`e₁(2S) ≡ e₁(2M)`, `e₁(3S) = Z + e₁(3M)` — the equation transfers to `M`, and the census reads:

> ### **branching collision supports are exactly `S = ℤ/h ∖ (B ∖ P)`**: a ball `B` (coset of `2^aℤ`), minus a pair `P` inside **one half-ball** of `B` (`P = ∅` at `|B| = 2`). Scale `a = 1` is the family (`P`'s half-ball condition ⟺ `u ≡ v mod 4`), the bottom scale is the complement class, the middle scales are the "deep" members — one one-parameter-per-scale tower, in pure ball-tree language. All predicted members solve the equation: **40/40, 192/192, 864/864** at `h = 16, 32, 64`; at `h = 16` the predicted set **equals** the measured branching census (the double-parametrization when `P` is a full half-ball accounts exactly for the overlap).

Non-branching members are ball-embeddings (conductor induction, R602). The `⊆` direction beyond
`h = 16` is the remaining classification statement — now a single ultrametric sentence.

## 2. The fusion with R608 `[P/assessment as marked]`

- **Orbit constancy = ball equivariance** `[P]`: units permute the cosets of every scale, so the
  ball tree is `⟨3⟩`-equivariant and co-ball structure is `⟨3⟩`-stable — R616 §2's valuation
  consequence holds *automatically* on the classified solutions, as it must.
- **The carry dichotomy locates the habitat** `[assessment]`: the co-ball supports are precisely
  the configurations whose triple-pairing cheat-books **close at parity** (R590's two flat
  layers = the balanced cheats of the `a = 1` class; each scale has its own balance); R608's
  lemma — *exact books never close* — is what the layer kills have been proving instance by
  instance.
- **One layer suffices (measured)**: at `h = 32`, `[LIN]` is insoluble for **every** tower
  member of **every** scale (the ladder additionally kills most, redundantly). The uniform kill
  conjecture: **`[LIN]` is insoluble on every branching collision support, at every conductor**
  — one theorem, replacing the three-layer bookkeeping; R614's certificate (the fiber class mod
  the pair's gap) is its scale-1 case, and the same gap-class construction generalizes to `P`'s
  gap inside `B`.

## 3. Terminal `j = 3`, final shape `[assessment]`

Two statements, both ultrametric, both with measured answers at three scales:

> ### **(Classification)** branching collision co-sets are ball-minus-half-ball-pair. **(Kill)** `[LIN]` is insoluble on every such support. Together with conductor induction on ball-embeddings, these two close the `j = 3` residue at every conductor; and via Newton mod 2 (all odd records are multiplied-readout equations, R616 §3), the same pair of statements is the template for `j = 5, 7`.

## 4. Fences

§1's law is proved in the `⊇` direction at three scales by direct verification and complete at
`h = 16` only; `⊆` beyond `h = 16` is open (the `h = 32` hunt found no other shapes, 300k
samples). §2's third bullet is measurement at `h = 32`; the uniform `[LIN]` theorem is open
(R614 proves scale 1 for `u ≡ v (mod 8)`; the general certificate is conjectured by shape).
Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 5. Next

**(a)** The uniform `[LIN]` certificate: `CERT = ` the fiber class through the defect pair
modulo its gap, at every scale — one R614-style computation with ball parameters; **(b)** the
classification `⊆` via the co-side equation over the chain ring (the `Z`-component and
`M`-component split is derived; the valuation analysis of `e₁(3M) vs e₁(M)` on non-ball `M`
should contradict orbit constancy); **(c)** bank the arc.
