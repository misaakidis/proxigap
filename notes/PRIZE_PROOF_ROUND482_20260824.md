# PRIZE ROUND 482 — group vs **semigroup**: the fold is not invertible, the descent is a Young–Deruyts development, and we are in **modular** invariant theory

**2026-08-24. Analytical only.** Three readings, one of which **corrects R481**.

---

## 1. The symmetry is a group; the dynamics is a semigroup `[P]`

`\mathrm{Aut}(T)` and the rotations act *invertibly* on each level. The fold `π : x ↦ x²` does not —
it is **2-to-1**. So the tower carries two different kinds of action at once, and they intertwine:

> ### `π ∘ ρ_a = ρ_{2a} ∘ π` — the fold conjugates rotation by `a` into rotation by `2a`.

So the combined object is `ℤ/2^ν ⋊ ℕ`, with `ℕ` acting by **doubling** — and doubling is nilpotent on
`ℤ/2^ν`, which is exactly why the tower has finite depth `ν`. This is the group-plus-semigroup
structure that the self-similar-group formalism calls a *virtual endomorphism*: a group of symmetries
together with a non-invertible self-map.

Recording the distinction because it matters for orbits: **a semigroup action does not partition.**
Group orbits are an equivalence relation; semigroup fibres are a preorder, and two configurations can
merge without any invertible map carrying one to the other.

## 2. This corrects R481 `[correction]`

R481 wrote *abundance `= G_{\mathrm{cert}}/μ_n`*, i.e. that abundance is a **subgroup** phenomenon.
That is incomplete. Collisions come from two sources with different characters:

| source | character | where it acts |
|---|---|---|
| **group** — extra invertible symmetries fixing the certificate | subgroup of `\mathrm{Aut}(T)` | **within** a stratum (rotations preserve the carry grading) |
| **semigroup** — the certificate factors through a non-invertible fold | *not* a subgroup | **across** strata (the fold does not preserve the grading) |

Measured at `n = 32` (R470): of the `15{,}900` certificate classes, **`1{,}084` — `6.8 %` — occur in
more than one stratum.** So:

> ### The semigroup contribution to abundance is real but **small (`6.8 %`)**; the dominant collisions are **within-stratum**, hence group-theoretic or recursive. R481's subgroup framing is right for the bulk and wrong as a complete account.

Useful either way: it says the search for `G_{\mathrm{cert}}` addresses ~93 % of the phenomenon, and
the residue has a different (non-group) mechanism that must be handled separately.

## 3. Young–Deruyts: the descent identity is a straightening `[identification]`

The Young–Deruyts development writes invariants of an action on `V^m` in terms of invariants
depending on at most `n−1` vectors — a *reduction in the number of arguments*, terminating in a
canonical form. Our descent (R477/B72) has exactly this shape:

> `e_j(T)`, an invariant of `m` points, `= Σ_i ± ε_{2i+1}(U_0)·e_{j_1−i}(T_1)` — invariants of `u`
> points and of `p_1 = (m−u)/2` points, with `u + p_1 = (m+u)/2 ≤ m`.

Iterating terminates at the tower's depth, and the terminal form is the carry tree. And B71's
uniqueness (`V_T = ∏_bD_{U_b}(X^{2^b})`, the configuration and its carry tree determine each other)
is precisely a **straightening law**:

> ### The carry tree is the *standard form* of the invariant: every configuration invariant has a unique expression in the "standard monomials" indexed by the tree.

So the program's central identity has a classical name and, with it, the guarantee the classical
theory supplies — that the reduction is canonical and terminating, not merely available.

## 4. We are in **modular** invariant theory — and that explains the vacuity theorems `[P]`

The acting group has order `2^ν` and the residue characteristic is `2`. Two consequences, both sharp:

**(a) No Reynolds operator.** `|G|` is not invertible mod `𝔮`, so there is **no averaging map** onto
invariants. Every technique that works by summing or averaging over the group is unavailable *as a
matter of algebra*, not of taste.

> This is the invariant-theoretic form of the standing rule R7 ("whenever you must sum or average,
> the accidents cancel — work from the horizon instead"). The rule is a theorem: in modular invariant
> theory the averaging operator does not exist.

**(b) Mod `𝔮` the action collapses entirely.** Every root of unity is `≡ 1 (mod 𝔮)`, so the whole
group acts **trivially** on the residue field: `μ_{2^ν}` is trivial in characteristic 2. Hence
residue-field invariant theory is vacuous, and all structure lives in the `2`-adic ring, where the
group acts faithfully but averaging is gone.

> ### That is exactly "the first digit is blind" (B71/B77), now with a one-line reason: **in the residue field the group is trivial, so the first digit cannot distinguish anything the group could have distinguished.**

Together (a) and (b) say the problem sits in the hardest corner of invariant theory — modular, with a
degenerate residue action — which is a structural explanation for why no averaging, counting or
first-digit method has decided anything, and why every advance has come from exact identities in the
`2`-adic ring.

## 5. What is usable

1. **§3's straightening** is bookkeeping made canonical — it certifies that the carry-tree normal
   form is *the* normal form, which is what R480's automaton needs its states to be.
2. **§2's split** is operationally useful: it separates the `93 %` (group, within-stratum) from the
   `7 %` (semigroup, cross-stratum), and only the first is a subgroup question.
3. **§4 is explanatory, not operational** — but it is the cleanest reason yet for the shape of the
   whole program, and it belongs in the paper's introduction: *modular invariant theory with a
   degenerate residue action admits no averaging and no first-digit separation, so only identities in
   the `2`-adic ring can decide.*

**Not usable:** Molien/Hilbert series (they compute dimensions of invariant rings in the non-modular
case; here the series is not rational in the usual sense and the ring need not be Cohen–Macaulay);
Noether's degree bound (`|G| = 2^ν`, vacuous at our scale).

## Fences

§1 is a proof (the intertwining is one line). §2 is a **correction** to R481, resting on R470's
exhaustive measurement. §3 is an identification of an existing proved identity with a classical
pattern — the analogy is to the *shape* of Young–Deruyts (reduce the number of arguments, terminate
in a canonical form), not a claim that our setting is a `\mathrm{GL}_n`-vector invariant problem.
§4 is proved and explanatory. **Nothing here advances the census, and the prize is not proved.**
