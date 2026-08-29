# THE PRIZE — ROUND 689 (2026-08-29): **THE FAMILY-FREE CRITERION** — safety as one statement about class-counts mod 4, with no classification anywhere

**Symbolic round — no computations run.** Redirects the program off the enumeration route:
classification cannot terminate, so state the kill without it.

---

## 1. THE FOLD LEVEL IS DETERMINED, NOT CHOSEN `[P]`

`π^k(e₁) = 0 ⟺ α ≥ h/2^k` and `π^k(e₂) = 1 ⟺ β ≥ h/2^k`, with `α = v(e₁)`, `β = v(1+e₂)`; and
`β ≤ α` (R687). So with `g := 2^{⌊log₂ β⌋}`:

> ### fold until the ring size is `g ≤ β`. There `Ψ` degenerates to the coboundary `σ₃+1` — **for every phase member, with no structural hypothesis**.

The degeneration was previously established family by family (R671's "universal bottom"). It needs
only `α, β ≥ g`, which are definitions.

## 2. THE ORBIT-SUM IS A CLASS-COUNT MOD 4 `[P]`

Every `(E₃)_s` is even (the phase), so summing over a class and halving commute:
`λ_C(F) = (N_C/2) mod 2`, where `N_C` is the **signed number of triples of `U` whose sum lies in
the class `C`**. Hence

> ### **Safety(3) ⟸ every phase member has some ⟨3⟩-orbit-class `C` at scale `g` with `N_C ≡ 2 (mod 4)`.**

The phase: every *position* has `N_s ≡ 0 (mod 2)`. The kill: some *class* has `N_C ≡ 2 (mod 4)`.
**One statement. No families.**

> ### **CORRECTION (R694, verified): the criterion is INCOMPLETE.** At the valid scale `g ≤ β` it
> fails to fire on **6 of 40** members at `h = 16` (all with `α = 8`, `β ∈ \{2,4\}`); at the finer scale
> where it does fire, the operator has not degenerated, so the certificate is not valid there. The
> fence in the original text ("completeness of the criterion is not proved") is now **refuted**.
> R670's measured completeness was for the **rank test** on the folded columns — a strictly stronger
> instrument than orbit-sums — and the two were conflated here.

## 3. BUILDER AND VERIFIER

**Verifier:** compute `β`; fold to scale `g`; for each of the `2log₂g − 1` orbit-classes count the
signed triples landing in it and test mod 4; reject on the first class reading `2`.

**Builder:** must drive **all** `2log₂g − 1` class-counts to `0 mod 4` at once, on top of the phase.

## 4. WHY THE COARSEST CLASS IS WEAK, AND WHERE THE CONTENT IS `[P]`

For `C =` everything, `N_C` is the signed total, which for `p` pluses and `k` minuses is

> `C(p,3) − C(p,2)k + p·C(k,2) − C(k,3)` — **a function of `(p,k)` alone.**

So the coarsest class sees only the sign counts and the builder can always tune `k` to zero it.
That is exactly why `ε` catches some members and misses others, and it localises the content:
**finer classes see the geometry**, since a class-sum weights triples by *where* their sum lands,
not merely how many there are.

## 5. THE ONE REMAINING THEOREM `[C]`

> ### Why can no phase member drive every geometric class-parity to zero simultaneously?

This replaces "classify the families, then kill each" — which cannot terminate — with a single
statement at arbitrary conductor. The tools already pointed at it: the class functionals are the
`λ_O` of R682 (with visibility `h − v(χ_O)`), their annihilation is R683's adjoint condition, and
the builder's invariance under sign choice is the coboundary fact.

## 6. STATUS

`[P]` §§1, 2, 4; `[C]` §5. Asserts owed: the fold-level formula `g ≤ β` against the measured
per-family bottoms (R671 found bottoms `R₂…R₁₆`; the formula should reproduce them); `λ_C(F) = N_C/2
mod 2`; and the `(p,k)` formula for the total.

**Safety(3) is not proved; the prize is not proved.**
