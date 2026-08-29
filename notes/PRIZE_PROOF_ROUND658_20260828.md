# THE PRIZE — ROUND 658 (2026-08-28): **THE (1+i)-ADIC DESCENT** — `(1+i) ↔ w^{h/2}`, the fold is ANF-digit truncation, and the kill equation descends to itself one conductor down; the Gaussian normal form `Ψ'(x^s) = x^s·e₁(S̄∖s)²`; and the **parity-split certificates**, which certify *every* Boolean survivor at `h = 8, 16, 32`

**Script:** `experiments/r658_gauss.py` (assert-driven, all sections pass). Answers R656 §4's
residue problem in the frame it named.

---

## 1. `(1+i)` IS `w^{h/2}`, AND THE FOLD IS DIGIT TRUNCATION `[P + verified]`

In `R_h = 𝔽₂[w]/(w^h)`, `h/2` is a 2-power, so `x^{h/2} = (1+w)^{h/2} = 1 + w^{h/2}`: the `i`-action
is `1 + w^{h/2}` and

> ### `(1+i) ↔ w^{h/2}`, and the fold `π: R_h → R_{h/2}` (reduce exponents mod `h/2`) is **exactly truncation of the ANF digit word**, with kernel `(w^{h/2}) = Ann(w^{h/2})`.

## 2. THE DESCENT IDENTITY `[P + verified exact]`

Multiply the kill equation `Ψ(d) = F` by `w^{h/2}` and read coordinates in `(w^{h/2}) ≅ R_{h/2}`:

> ### `σ₃(πd) + π(e₁)·(πd)² + π(e₂)·(πd) = π(F)` — **the same kill equation one conductor down**, with folded coefficients.

`π` is a ring homomorphism commuting with `σ₃`, so the Boolean-phase relation
`a(b+a²) = σ₃(a)` is **preserved**: the descent is a **morphism of instances** and iterates.

## 3. THE ABSTRACT `ε`-THEOREM `[P]` — R656, generalised and simplified

For *any* instance `(a,b)` satisfying the relation, `Ψ(d) = σ₃(d) + ad² + bd` gives
`ε(Ψ(d)) = ε(d)·(1 + ε(a) + ε(b))`, and the relation forces `ε(a) + ε(b) = 1`. Hence

> ### `ε` annihilates the **whole** image of `Ψ`, at every conductor and every fold level — with no reference to `|S| mod 4` and no need for `V` to be monomial-spanned.

## 4. THE ABSTRACT DIGIT FORMULAS `[P + verified at every fold level]`

> `d₀(Ψ(x^s)) = 0`
> `d₁(Ψ(x^s)) = (s mod 2)(1+ε(b)) + d₁(a) + d₁(b)`
> `d₂(Ψ(x^s)) = d₂(a)+d₂(b) + bit₀(s)[1+ε(a)+d₁(b)] + bit₁(s)[1+ε(b)]`

With `ε(a) = 0` the 3-digit prefix takes at most **two** values — R657's prefix collapse, now
derived abstractly and valid at every level of the descent.

## 5. THE GAUSSIAN NORMAL FORM `[P + verified]`

On the **fully `i`-invariant stratum** (`S` = the full preimage of `S̄ ⊆ ℤ/m`), the folded instance
has `a' = π(e₁) = 0` and `b' = π(e₂) = c²` with `c = e₁(S̄)`. Hence `Ψ'(d) = σ₃(d) + c²d` and, since
`x^{2s} + c² = (x^s+c)²` and `x^s + c = e₁(S̄∖s)`:

> ### `Ψ'(x^s) = x^s·e₁(S̄∖s)²` — the entire Gaussian residue is governed by the **leave-one-out sums** and their ultrametric depths, `v(Ψ'(x^s)) = 2·v(e₁(S̄∖s))`.

Two immediate consequences: an **ultrametric certificate** (`v(πF) ∉ {2v(e₁(S̄∖s))}` kills, since
distinct row depths force every nonzero image element to carry one of them — 20 of 48 at `h = 32`),
and `x^s ∈ ker Ψ' ⟺ v(e₁(S̄∖s)) ≥ m/2 ⟺ S̄∖s` is itself antipodally closed — the Gaussian structure
recurring one level down.

## 6. THE PARITY-SPLIT CERTIFICATES — the butterfly applied to the kill `[P + exhaustive]`

Every `g = P² + wQ²` (even/odd ANF digits); `P` and `Q` are `𝔽₂`-**linear**, so for an additive `Ψ`
and a subspace `V`, `T ∈ Ψ(V)` implies `P(T) ∈ span{P(row)}` **and** `Q(T) ∈ span{Q(row)}`. Both
are therefore certificates. With `θ := σ₃(w)/w = 1+x+x² = x² + w` (so `A = x`, `B = 1`), and
`a = A_a²+wB_a²`, `b = A_b²+wB_b²`:

> ### `P(Ψ(d)) = σ₃(P) + w·σ₃(Q) + A_a·π(d) + A_b·P + w·B_b·Q`
> ### `Q(Ψ(d)) = x·σ₃(Q) + B_a·π(d) + A_b·Q + B_b·P`

On the Gaussian stratum `a = 0` and `b = c²` is a **square**, so `B_a = B_b = 0` and the
`Q`-equation **decouples** — it involves `Q` alone, a half-size problem `[verified]`. That is why
the Gaussian residue is tractable: *`b` being a perfect square is exactly what unlinks the two
halves of the butterfly.*

> ### **Coverage.** With the valuation certificate and the two parity projections, **every** Boolean survivor is certified — `4/4` at `h = 8`, `40/40` at `h = 16`, `656/656` at `h = 32` — and all at **fold level 0**: `576` by valuation, `72` by the `Q`-projection, `8` by the `P`-projection.

## 7. STATUS — what is proved, and what is not

**Proved, all conductors:** the descent identity; the abstract `ε`-theorem; the digit formulas and
prefix collapse; the Gaussian normal form; the ultrametric certificate; and the *validity* of the
two parity projections as certificates.

**Not proved:** that the certificate ladder always fires. Each projection is still a rank question —
now in **half** the dimension, with explicit closed forms for the maps involved, and (on the
Gaussian stratum) decoupled. Safety(3) has moved from "a linear-algebra question in dimension `h`"
to "a rank statement about two explicit half-dimensional linear maps", verified exhaustively at
three conductors.

**The prize is not proved, and safety(3) is not proved.** The remaining statement, sharply:

> For every Boolean survivor, `Q(F) ∉ span{Q(Ψ(x^s))}` or `P(F) ∉ span{P(Ψ(x^s))}` or
> `v(F) < min_s v(Ψ(x^s))`. On the Gaussian stratum the `Q`-form reads
> `Q(πF) ∉ span{Q(x^s·e₁(S̄∖s)²)}` with the map `q ↦ x·σ₃(q) + A_b·q` — an Artin–Schreier-shaped
> additive equation in one variable, which is the natural next target.
