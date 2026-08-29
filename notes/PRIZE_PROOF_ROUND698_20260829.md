# THE PRIZE — ROUND 698 (2026-08-29): **FREE ORBITS CARRY THE PHASE, SHORT ORBITS CARRY `H¹`** — §§1–2, 4 confirmed; §3 REFUTED

> ### CORRECTION (R699, verified). §§1, 2, 4 stand, and §1's correction of R697 is **confirmed**:
> the free-orbit sums of `G` vanish on **all 40** members at `h = 16` and **all 656** at `h = 32`,
> zero exceptions. But §3's complementarity — *"the kill fires in the short-orbit / `H¹` directions"* —
> is **false**: at the folded scale the firing orbits are predominantly **free** (32 free / 16 short at
> `h = 16`; 480 free / 304 short at `h = 32`). *(Caveat: the phase constraint is measured at conductor
> `h`, the firing at the folded scale `g`, so the two are not at one scale — but under the natural
> reading the claim fails.)* Also extended: the class criterion is incomplete at `h = 32` too —
> **62 of 656** members have no firing orbit.

**Symbolic round — no computations run.** Works the higher orders of R697's norm condition, and
corrects R697 §3–§4 in the process.

---

## 1. CORRECTION TO R697 §3 `[X → P]`

`(Tr\,g)_t = Σ_{i<N} g_{3^{−i}t}`, and as `i` runs over `0..N−1` the point `3^{−i}t` traverses its
orbit `N/|O|` times, so

> ### `(Tr\,g)_t = (N/|O|)·λ_O(g) \pmod 2`.

For a **short** orbit (`|O| < N`) the multiplier is even and the trace vanishes identically — it
carries **no** information there. R697's "the phase forces every orbit-sum of `G` to vanish" is
therefore too strong; the correct statement is

> ### the phase's first-order content is: **the orbit-sums of `G` vanish on the FREE orbits.**

Orbit sizes are `|O| = N/2^j` for shell `j` (an element `2^j·(odd)` is fixed by `3^i` iff
`2^{κ−j−2} ∣ i`), so **free orbits = shell 0 = the odd positions**; every deeper shell is short.

## 2. THE SHORT ORBITS ARE EXACTLY `H¹` `[P]`

`𝔽₂[ℤ/h] = ⊕_O 𝔽₂[O]` with `𝔽₂[O] = Ind_{Stab}^{ℤ/N}𝔽₂`, so by Shapiro
`H¹(⟨3⟩, 𝔽₂[O]) = H¹(Stab, 𝔽₂) = Hom(Stab, 𝔽₂)`, which is `𝔽₂` exactly when `|Stab| = N/|O|` is even:

> ### `H¹(⟨3⟩, 𝔽₂[ℤ/h]) = ⊕_{\text{short orbits}} 𝔽₂`, and the class of `g ∈ ker Tr` is its vector of **short-orbit sums**.

So `Tr(g) = 0` does **not** make `g` a coboundary — the obstruction is precisely the short-orbit
sums, and Hilbert 90 fails here by exactly that much.

## 3. THE TWO DIGITS SPLIT THE FUNCTIONALS `[P]`

- **Phase (digit 0)**: constrains the **free**-orbit sums of `G` (§1).
- **Kill (digit 1)**: its working certificates are the fixed points and short orbits — R682's
  visibility table showed these see deepest and R661/R680's certificates were exactly these.

> ### The two digits use **complementary halves** of one functional family: the phase pins the free directions, the kill fires in the `H¹` directions the phase leaves untouched.

This refines R697 §4 (which claimed the same functionals govern both) and is a better explanation of
the measured facts: it says *why* the kill can succeed at all — the builder, having spent the free
directions on the phase, has nothing left to spend on the short ones.

## 4. THE NORM'S SECOND ORDER `[P]`

`N(H) = Σ_k e_k(σ^•G)` with `v(e_k) ≥ kβ'`, a graded tower. Order 2 is
`e₂(σ^•G) = [(Tr\,G)² − Tr(G²)]/2` — a **Witt carry of the trace**, since over `𝔽₂` Newton's
`e₂ = (p₁²−p₂)/2` requires the integral lift. So the norm's own expansion reproduces the program's
architecture internally: **first digit = trace, second digit = carry of the trace.**

## 5. STATUS

`[P]` §§1–4. Asserts owed: `(Tr g)_t = (N/|O|)λ_O(g)`; free orbits = shell 0; the `H¹` dimension
count against the orbit lattice; and — the informative one — whether the kill's firing orbit is
always short, on the h = 16, 32 censuses.

**Safety(3) is not proved; the prize is not proved.**
