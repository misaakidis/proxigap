# THE PRIZE — ROUND 236 (analytic): the gap attacked in the complex domain — **236-A: the centroid dictionary** (the band residue's coefficients are the odd elementary symmetric functions; its leading coefficient is `−64×` the center of gravity); **236-B: the centering cascade** (each vanishing odd moment sends one planting slot to the torus boundary; sixteen centerings exhaust boundary-hiding and force the crystal); **236-C: yes — the Legendre signs disappear when the nodes are combined** (`M_K ≡ E_K² mod g²`: the sixteen signs collapse into one exact square identity with root `Res(g, E_K)`)

**2026-08-17.** Instruction: understand the fundamental gap; attack it in its complex domain;
relate the unbalanced configuration to the center of gravity; determine what happens to the
Legendre signs under combination. All three asks resolve into theorems.

---

## 0. The fundamental gap, restated once

For every prime `p` and every *adversarial* 16-point node set `S ⊂ 𝔽_p` (apolar roots of the
fiber functional, not torsion in general): at most `2^{68}`-grade `±`-free split `K` satisfy
`g₁₆ | Ḡ_K` (`g₁₆ = ∏(σ − σ_j)`). Proved: `2^{116.2}` (packing). The statement must be
`p`-uniform — no almost-all escape (R234). Everything below is exact structure on this object.

## 1. Theorem 236-A (proved) — the centroid dictionary

Write `A(w) = (w+y₀)P_K(w) = ∏(w − r_i)` (roots `{−y₀} ∪ K`, all on the unit circle), and
`A = E(σ) + w·G(σ)`. Reading off parities:

> ### `G_K(σ) = −Σ_{m} e_{2m+1}(r)·σ^{31−m}` — **the band residue's coefficients are exactly the odd elementary symmetric functions of the configuration** (and `E`'s are the even ones). In particular `[G]₃₁ = −e₁ = y₀ − p₁(K) = −64·(\text{center of gravity of } A)`.

Consequences: **balanced (`p₁(K) = y₀`, centroid at the origin) ⟺ degree drop of `G`**; the
crystal ⟺ all odd `e`'s vanish ⟺ `A` even ⟺ `±`-paired. And the equilibrium points (critical
points of `A(−w)/w^{64}`, R235) have centroid `∝ −e₂/e₁`: **as the configuration centers
(`e₁ → 0`), an equilibrium point escapes to `w = ∞` — the torus boundary.** Centering does not
destroy planting slots; it *hides them at the boundary* — R199-B's boundary-hiding mechanism
identified as the center-of-gravity degeneration. ∎

## 2. Theorem 236-B (proved) — the centering cascade

Say `A` is **centered to depth `r`** if `e₁ = e₃ = ⋯ = e_{2r−1} = 0` (the top `r` odd moments
vanish). By 236-A this is exactly `deg G_K ≤ 31 − r`, so `G_K` has at most `31 − r` roots:

> ### a depth-`r`-centered configuration has at most `31 − r` planting slots; **at `r = 16` the slots are exhausted** — a configuration centered to depth 16 is unplantable unless `G ≡ 0`, i.e. unless it is the crystal. Dually: **every planted exotic has a nonzero odd moment among its top sixteen.**
> Boundary-hiding is *exhaustible*, and it exhausts at exactly `π = 16` — the same threshold as
> the rigidity radius (`deg W < 16`, R226-D) and the co-generator (`a ≤ 16`, R231): three
> appearances of one number, now all visible as "the odd half of the co-dimension".

Stratified form: over a fixed `g₁₆`, planted `K` with centering depth `r` have
`G_K = g₁₆·H_K` with `deg H_K ≤ 15 − r` — the full-mass family's linear freedom **shrinks by
one dimension per centering**, pinning `G_K` up to scalar at `r = 15`. ∎

## 3. Theorem 236-C (proved) — the Legendre signs disappear under combination

From the Pell identity `E² − σG² = M_K` (R235) and planting `g | G`, since then `g² | G²`:

> ### `M_K ≡ E_K² (mod g₁₆²)` — the modulus is a square **modulo the square of the node polynomial**, with the *canonical* root `E_K`. Pointwise this says `M_K(σ_j) = E_K(σ_j)²` exactly — each Legendre condition of 235-B is satisfied *as an identity*, not merely as a sign — and combined over the nodes:
> ### `Res(g₁₆, M_K) = Res(g₁₆, E_K)²` — **the product of the sixteen signs disappears into an exact square whose root is itself a resultant.**

So: for *candidate* `K` the sixteen signs remain sixteen independent `±1` cuts (235-B's
necessary conditions, unchanged); for *planted* `K` they trivialize into the square identity,
and the surviving discrete data is the **`ε`-sign vector** `ε_j := E_K(σ_j)/\sqrt{M_K(σ_j)}`
(a choice-free class in `{±1}^{16}` once roots are fixed) — a 2-descent-shaped invariant
stratifying every planted family. The answer to the round's question is exact: *combining the
nodes (resultant = summing in the exponent) makes the Legendre signs vanish, because planting
promotes the quadratic residuosity from a sign to an identity.* ∎

## 4. What this buys against the 48 bits — honest ledger

- The cascade **retires a degeneration**: the "leading-coefficient-drop / balanced" stratum
  that R235 §3 had to assume away is now classified — it is the centering ladder, exhausted at
  16; no planted exotic hides there past depth 15.
- The gate stratifies as `Σ_{r=0}^{15}` (families of `H`-dimension `15 − r`), and the deepest
  strata are scalar-rigid. Cashing this as bits requires the **moment-determinacy count** —
  how many 64-point torsion configurations share prescribed top-16 odd moments — which is the
  band-coset fiber count again (Law 6): no free bits today, but the question is now *the*
  question, stated in moments.
- The `ε`-vector gives every planted family a 16-bit invariant; pairs in one family with equal
  `ε` satisfy sign-coherent value equations — an unexplored pair-refinement.
- The complex place's role is now precise: it controls the *odd moment vector* (sizes, via
  heights/Mahler; vanishing patterns, via the cascade) — the exact quantity the gate is a
  linear condition on.

## Fences

236-A/B/C are complete elementary proofs (parity bookkeeping; degree counts; one squaring). The
equilibrium-centroid formula `∝ e₂/e₁` is a two-line coefficient computation, stated for the
linearized equilibria. 236-B's "three appearances of 16" is an observation, not a theorem of
equivalence. §4's ledger claims no new bits — the cascade's counting value is conditional on
moment-determinacy, honestly flagged as the coset count in new coordinates. The `ε`-vector's
2-descent shape is a naming, unexploited. **No bound moved. The prize is not proved — but the
gap's complex face is now: a linear condition on the odd moment vector of a circle
configuration, whose degenerations (centering) are exhausted at sixteen, whose quadratic
structure (Pell) squares away under combination, and whose center of gravity is the leading
coefficient of everything.**
