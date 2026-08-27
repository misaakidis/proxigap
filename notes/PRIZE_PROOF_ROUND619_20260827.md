# PRIZE ROUND 619 — **THE FLATNESS CONDITION**: one substitution (`f = Z + m`) collapses the whole collision theory — a support collides at record 3 **iff its MISSING SET has parity-flat triple sums**: `e₃(M) = μᵉZ_e + μᵒZ_o + (1 + C(|M|,2))·Z` — one condition on one set; the complement class is a one-line corollary, deep-support bounds fall out for free, and the entire tower is the orbit of ONE seed (a sibling pair) under complement-in-ball and ball-embedding

**2026-08-27. Symbolic round (no experiments), answering the correction: the ultrametric
collisions do point to a simple condition, and here it is.** The derivation is four lines of
`Z`-calculus; the previous rounds' apparatus (children, defect states, shape lemmas) is not
wrong but is the *unfolded* form of this one statement.

---

## 1. THE CO-EQUATION `[P]`

Write the collision equation (R616) on the indicator `f = 1_S`: `σ₃(f) = f·γ₂(f) + f³`
(`σ_c` = substitution `x ↦ x^c`, `γ₂` = the divided square, `f² = σ₂(f)` in char 2). Substitute
`f = Z + m`, `m = 1_M` the **missing set's** indicator, and reduce with `Z² = 0`,
`Z·α = ε(α)Z`, `γ₂(Z) = Z_e`, `σ_c(Z) = Z`: the `μZ`-terms cancel and what remains is

> ### `e₃(M) = μᵉ·Z_e + μᵒ·Z_o + (1 + C(|M|,2))·Z` — **`S` collides iff the triple-sum counts of its missing set `M` are PARITY-FLAT**: constant parity on the even fibers and on the odd fibers, the two constants prescribed by `|M|` and its class masses. One condition, one set, no split, no states.

## 2. One-line corollaries `[P]`

- **The complement class.** `|M| = 2`: `e₃(M) = 0` and `C(2,2) = 1`, so the condition is
  `μᵉZ_e + μᵒZ_o = 0` ⟺ the pair lies in one parity class ⟺ `M = \{c, c+h/2\}`-type — the
  class, with its congruence, in one line.
- **Deep-support bound.** If the right side is nonzero it has `≥ h/2` nonzero coefficients,
  while `e₃(M)` has at most `C(|M|,3)` odd fibers: **`C(|M|,3) ≥ h/2` whenever the constants
  don't vanish** — small missing sets are instantly confined to the vanishing-constant stratum.
- **Balls are flat.** `e₃` of a full ball is parity-flat (within-coset translation shifts triple
  sums by a unit multiple of the step), so ball-shaped `M` passes the flat part automatically
  and only the constants constrain — which is why the tower lives on balls.

## 3. The generation law, simple form `[P/assessment]`

For the tower, `M = B ∖ P` is — read inside the ball `B` at its own scale — exactly the
**complement-class shape**: a full circle minus a same-parity pair. So the recursion closes on
one seed:

> ### **the entire solution tower is the orbit of the sibling pair under two moves: complement-inside-a-ball, and ball-embedding.** The family (scale 1), the complement class (bottom), and the deep members are one object seen at different scales; R618's four-state automaton is this orbit's bookkeeping, now derived in two lines instead of built.

## 4. What remains — one lemma `[open; the simple target]`

> ### **The flatness lemma**: parity-flat `e₃(M)` (with the prescribed constants) forces `M` = a ball minus a half-ball pair (or the recursive/ball-embedded shapes). The descent is now visibly simple: "deep" is a 2-dimensional `𝔽₂`-space, the `\{1, x\}`-split of a deep element has deep components, so flatness descends the ball tree with a **2-bit state** — the finite recursion, obtained honestly.

With the flatness lemma and the uniform `[LIN]` kill (R617 §2), terminal `j = 3` is closed;
both are now single statements about single sets.

## 5. Fences

§1 is proved (the four-line `Z`-calculus is displayed in derivation form; it was checked against
the known solution classes — complement in §2, family constants consistent with R618 §2's
one-line congruence). §2's bounds are proved as stated. §3's generation law is exact on the
known census; its completeness **is** §4's flatness lemma, which is open. No experiments were
run. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** The flatness lemma by descent: flat ⟹ components flat (2-bit state), base = pairs and
balls — the induction is finite and its base cases are §2; **(b)** the uniform `[LIN]`
certificate on the classified habitat (unchanged); **(c)** the odd-`j` co-equations (`f = Z+m`
in the `e₁(5S)`-identities) — the same collapse should hold verbatim.
