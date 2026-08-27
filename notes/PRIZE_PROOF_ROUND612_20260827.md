# PRIZE ROUND 612 — **THE MOD-8 THEOREM, PROVED PARAMETRICALLY**: for the Boolean family the top ladder line evaluates in closed form to `K ≡ bit₂(u) + bit₂(v) (mod 2)` — the pair-window parity is literally THE THIRD BIT of the odd point (`f(w) = bit₂(w)`), the stratum constants cancel, and `C(m,3)/2` is even — so **the ladder passes ⟺ `u ≡ v (mod 8)`, at every conductor**: half the Boolean family (all of it at `h = 8`) is DEAD BY PROOF, the first parametric closure inside `𝔅`

**2026-08-27. Symbolic round: the proof of R611 §4(a)'s target, with every intermediate formula
verified numerically at `h = 8, 16, 32, 64` (`experiments/r612_verify.py` — all checks pass).**
Setting: family support `S = P ⊔ \{u, v\}` (`P` a full parity class, `u ≡ v (mod 4)` in the
other class), `H = h/2`, `m = H + 2`; the top ladder line demands
`K := Σ_T ⌊σ(T)/h⌋ ≡ C(m,3)/2 (mod 2)`. Since carry 2 is even, `K ≡ \#\{T : σ(T) ∈ [h, 2h)\}`.

---

## 1. Strata, and the two easy pieces `[P]`

Triples sort into (a) three `P`-points, (b) two `P`-points + one of `u, v`, (c) one `P`-point +
both. **(c)**: exactly the `p` in an interval of length `s = u+v` (or its complement) land in
the window; the count is `s/2` resp. `h − s/2`, both `≡ (u+v)/2 (mod 2)`; writing `u = 2a+1,
v = 2b+1` (even class) gives `a+b+1` with `a ≡ b (mod 2)`: **`W_c ≡ 1`** (odd class: `≡ 0`).
**(a)**: the window `[h, 2h)` reads `i+j+l ∈ [H, 2H−1]` on the index triples — a function of
`H` alone. Reflection `i ↦ H−1−i` sends "sum `≥ 2H`" to "sum `≤ H−3`", and `C(H,3)` is even
(one binary bit), so `W_a ≡ N(H−1) + N(H−2)`, the counts of index-triples with sums exactly
`H−1, H−2` — i.e. partitions into `≤ 3` parts of `H−4, H−5`, whose parities from
`p_{≤3}(M) = \mathrm{round}((M+3)²/12)` give, at `M+3 ≡ \{2,3\}` or `\{6,7\} (mod 12)`
(the two classes of `H = 2^s mod 12`), always one odd and one even: **`W_a ≡ 1`** (odd class,
whose window shifts by one: `W_a' ≡ W_a + N(H−1) + N(H−2) ≡ 0`).

## 2. THE KEY LEMMA — the pair-window parity is the third bit `[P]`

For the (b) stratum with `w` odd (even class), the window on index-pair sums `i+j` is
`[H−g, 2H−g−1]` with `g = (w−1)/2` — length exactly `H`. Complementing and using
`Σ_{t≤M}⌊t/2⌋ = ⌊M²/4⌋` for the two tails (the high tail via the reflection symmetry of pair
counts):

> ### `f(w) ≡ ⌊(H−g)²/4⌋ + ⌊(g−1)²/4⌋ (mod 2)`; since `⌊x²/4⌋` is even for odd `x` and `≡ x/2` for even `x`, and `H−g, g−1` have opposite parities, exactly one term survives, and evaluating over `g mod 4` (with `H/2` even) gives **`f(w) = bit₂(w)`** — the count's parity is the third bit of the odd point. (Odd class: the shifted window gives `f'(w) = bit₁(w) ⊕ bit₂(w)`; the difference `f'(u)+f'(v)` reduces to `bit₂(u)+bit₂(v)` since `bit₁` agrees on `u ≡ v (mod 4)`.)

## 3. THE THEOREM `[P]`

Summing the strata (either parity class — the constants `W_a + W_c ≡ 0` in both):

> ### `K ≡ bit₂(u) + bit₂(v) (mod 2)`, and `C(m,3)/2 = 2^{s−1}·(\text{odd})/…` is **even** for all `H = 2^s ≥ 4`; hence the top ladder line holds **⟺ `bit₂(u) = bit₂(v)` ⟺ `u ≡ v (mod 8)`** (bits 0, 1 already agree). ∎

**Corollary (the first parametric closure inside `𝔅`).** Every family member with
`u ≢ v (mod 8)` violates a necessary condition of death: **it can never die, at any conductor**
— by proof, not census. At `h = 8` no `u ≡ v (mod 8)` pair exists: **the entire Boolean family
at `h = 8` is dead parametrically.** The surviving half is exactly `u ≡ v (mod 8)` — the
congruence has climbed one bit, and the cascade's next rung (the mod-4 accounting level, target
`u ≡ v (mod 16)`) is now the sharpest open computation.

## 4. Fences

§1–§3 are proved; every intermediate identity (`f = bit₂`, `f' = bit₁⊕bit₂`, `W_a ≡ 1`,
`W_a' ≡ 0`, `W_c ≡ 1`, `W_c' ≡ 0`, the final `K`-formula, the parity of `C(m,3)/2`) was
verified exhaustively at four conductors with zero failures. The theorem closes members of the
family, not the family: the `u ≡ v (mod 8)` half remains open (its `h = 16` members have no
deaths over any word — R611 — but no parametric proof yet). The ladder is necessary-only
throughout. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 5. Next

**(a)** The mod-4 accounting ladder: sum the per-pair conditions at second 2-adic order and
evaluate on the surviving half — the congruence-climbing conjecture predicts `u ≡ v (mod 16)`;
a second proved rung would make the cascade's general law (`one bit per accounting level`) the
main theorem-target, and the cascade empties the family at every conductor; **(b)** the same
three-strata method on the sub-top ladder lines (they were satisfied by the family — prove
that too, completing the family's ladder profile); **(c)** the one-bracket route in parallel
(R611 §4(c)) — the two threads together now pincer the residue.
