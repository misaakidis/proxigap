# THE PRIZE — ROUND 678 (2026-08-29): **THE COMPLEMENT LAW IS CUBE-FREE** — and the missing set must be depth-extremal

**Symbolic round — no computations run.** Continues R677 (as amended) in the complement chart,
asked as a depth question throughout. No counts, no masses as bounds.

---

## 1. THE LAW, CUBE-FREE `[P]`

From R677's identity plus Newton (`e₃ = σ₃(e₁) + e₁³ + e₁e₂`), on the mass-legal range:

> ### support: `σ₃(f) = f·( f² + e₂(S) )`   |   **complement: `σ₃(m) = m·e₂(M) + π·Z`**

**The cube is gone.** The complement chart linearizes the phase equation — the one structural
reason to keep the chart at all. (`π` = the parity of `M`'s even-position count; `Z` = the socle.)

## 2. WINDOW FORM `[P + hand-checked]`

`e₂(M)` is a unit on the mass-legal range (`C(n,2)` odd), and `Λ(m) = σ₃(m)/m` is always a unit, so
for `π = 0` the law is a precision window:

> ### `Λ(m) ≡ e₂(M)  (mod w^{h − v(m)})`

*Check on `|M| = 2`, `M = {a, a+h/2}`:* `Λ(m) = x^{2a}`, `e₂(M) = x^{2a+h/2}`, difference
`x^{2a}w^{h/2}` — depth exactly `h/2 = h − v(m)`. The solution sits **on the window boundary**,
which is why it is the extremal case and not an interior one.

## 3. THE DEPTH–WEIGHT BOUND `[D; achievability P]`

Purely ultrametric, no counting: `v(1+x^{2^i}) = 2^i` (lowbit), so
`∏_{i∈I}(1+x^{2^i})` has **depth `Σ_{i∈I}2^i` and weight `2^{|I|}`**, and taking the top `j`
exponents gives depth `h(1−2^{−j})` at weight `2^j`. Hence

> ### `v(g) ≤ h·(1 − 2^{−⌊log₂ wt(g)⌋})`, with equality exactly for (monomial times) products of `(1+x^{2^i})` — i.e. for **ball indicators**.

*(Achievability derived here; the converse is the standard chain-ring / cyclic-RM weight fact and
is owed a restatement in our notation.)*

## 4. WHAT SATURATES IT — the dual of the anchor law `[C]`

`|M| = 2` saturates the bound: the antipodal pair is the unique weight-2 depth-extremal object,
and it is the unique `|M| = 2` solution (R677). This suggests the complement-side counterpart of
the anchor law:

> ### **Conjecture.** The missing set of a phase member is **depth-extremal** — a ball, or a union of balls, at the top of the depth–weight bound.

Support side: the occupied set is a union of ⟨3⟩-orbits (themselves ball-unions) plus a bounded
cherry. Complement side: the missing set is a union of balls. **The same statement read from the
two ends of the tree** — which is what one expects if the chart is a chart and not a new theory.

## 5. THE LAW FOLDS `[P]`

`π` (the fold) is a ring hom commuting with `σ₃`, and `π(Z_h) = 0` (every cell gets two points).
So folding the complement law gives the **`π = 0` law one conductor down**:

> the `π = 1` case is the `π = 0` case seen one level finer — and the whole chart obeys the
> smallest-object principle, exactly as the support chart does under `φ`.

## 6. STATUS

`[P]` §§1, 2, 5; `[D]` §3 (converse owed); `[C]` §4. All symbolic; asserts owed: the cube-free law
on random `M`; the window form and its boundary case; the depth–weight bound both directions; and
the §4 conjecture tested against the classified members at `h = 32` **as a depth statement**
(is every missing set depth-extremal?), not as a population count.

**Safety(3) is not proved; the prize is not proved.**
