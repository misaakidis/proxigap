# Weinberg's spin-2 theorem: one genuine transfer, one instructive failure

*2026-07-26. Prompted by the Weinberg low-energy theorem — a massless spin-2 particle must couple
universally to `T^{μν}`, hence must be the graviton, hence GR is forced rather than chosen.
Companions: `gauge_and_algebraic_group_framing.md`, `physics_transfers_with_the_hamiltonian.md`.
Tags: `[THM]` proved here · `[DERIV]` diagnosis · `[NO-BRIDGE]` refused.*

---

## 0. The transferable pattern

Weinberg's argument is not about gravity, it is about **rigidity**:

> Fix a symmetry type and a weight. Demand consistency. The dynamics is then *forced* — there is no
> free choice left, and the structure one would have imposed by hand (gauge invariance) emerges as
> an **output** of consistency rather than an input.

That grammar — *fix the symmetry, and the object is unique* — is the part that can transfer. The
content (stress-energy tensor, Lorentz group, masslessness, S-matrix) cannot: every symmetry in our
problem is **finite**, as `gauge_and_algebraic_group_framing.md` §1 already records.

---

## 1. The genuine transfer: the FRI fold is forced `[THM]`

`gauge_and_algebraic_group_framing.md` §1 identifies the fold as the degree-2 isogeny
`[2] : 𝔾_m → 𝔾_m`. That identification has a rigidity consequence the note did not draw:

```text
End(𝔾_m) = ℤ ,   every self-map being  x ↦ x^d  with  deg[d] = |d| .
```

So a degree-2 isogeny forces `d = ±2`, and `[−2] = [−1] ∘ [2]` differs from `[2]` by the unique
non-trivial automorphism (`Aut(𝔾_m) = {±1}`). Hence

> **The fold `x ↦ x²` is the unique degree-2 self-map of the multiplicative group, up to
> automorphism.** It is not a design choice in the protocol; it is the only option.

And `why_powers_of_two.md` supplies the complement in the other variable: demanding the fold be
2-to-1 at *every* level of the tower forces `|L| = 2^v`. Put together:

> **Fix "multiplicative domain" and "fold of degree 2", and both the map and the tower are
> determined.** `μ_{2^v} ⊃ ⋯ ⊃ μ_1` with kernel `{±1}` throughout is the unique such structure.

This is a Weinberg-shaped sentence with an honest proof, and it is an easy theorem — `End(𝔾_m) = ℤ`
does all the work. Its value is **framing**: it upgrades "FRI happens to fold by squaring, and
2-power domains happen to behave well" into *there was nothing else available*. That is the right
way to open a paper whose whole subject is the arithmetic of this one tower.

---

## 2. The instructive failure — and it is exactly our open problem `[DERIV]`

Weinberg's argument works for a reason worth naming precisely. A massless spin-2 field has
gauge-variant components (longitudinal polarizations); consistency forces the coupling to be
conserved **so that those components decouple**. Gauge-variance is a marker of **unphysicality**,
and the cure is to discard it.

Our situation is the exact reverse. From `gauge_and_algebraic_group_framing.md` §2: the gauge group
is `𝒪^× × π^ℤ` (extended by Aut), the gauge-invariant observable is the odd ideal `𝔞`, and

> **sparsity is not gauge-invariant** — unit multiplication preserves `𝔞` and destroys the
> `1_A − 1_B` multiset shape.

So:

| | Weinberg | ours |
|---|---|---|
| gauge-variant part | longitudinal modes | **sparsity of the generator** |
| its status | unphysical | **it is the observable being counted** |
| consequence | forced to decouple | **cannot decouple** |

> **The Weinberg move is unavailable here, and for a structural reason: our gauge-variant quantity
> is not an artifact to be quotiented away, it is the thing `T` counts.** `T` = the number of
> ideals in a Galois orbit admitting a *sparse* generator.

This sharpens the §2 diagnosis into a prediction that the session's own record confirms:
gauge-invariant attacks must fail, not by bad luck but because they cannot see the predicate.
The ledger:

- `𝔽₂`/automata close the `v₂` coordinate completely — `v₂ = v_𝔭(𝔞)` **is** gauge-invariant;
- ESS / Amoroso–Dvornicich / unit-rigidity attack the gauge *group* and fail — (E5′) is false, the
  action is not free;
- the **SGP proxy** `P(𝔞)` was the one serious attempt to build a gauge-invariant surrogate for
  sparsity, and it measured **vacuous at `n=16`** (6 of 13 non-hot ideals more balanced than the
  best hot one);
- everything that *worked* — canonical representatives, direct orbit counts — was explicit
  **gauge-fixing**.

Four independent failures with one cause. Weinberg's theorem is the clean statement of what we do
not have: no consistency condition compels our observable to become gauge-invariant.

**Consistent with the current route.** The sixth-moment reduction (`exc_is_a_sixth_moment.md`,
Formulas 1–6) does not fight this — it *abandons* gauge-invariance and lands on an explicit
cosine sum over `E₃(μ_{n/2})`. Formula 1's `S(λu, λ²v) = S(u,v)` is a gauge-fixing, not an
invariance argument. That the productive route is the gauge-fixing one is what §2 predicts.

---

## 3. `[NO-BRIDGE]` — the numerology, refused explicitly

There is an inviting coincidence: **spin 2**, the prime **2**, the degree-**2** isogeny, and `v₂`
carrying **weight 2** under the fold (Lemma D). These are unrelated. Spin 2 is a tensor rank under
`SO(3,1)`; our 2 is a rational prime, and the weight-2 doubling is `deg[2] = 2`. The
`RESEARCH_METHODOLOGY.md` pun guard covers exactly this shape of claim, and it applies. **No
transfer.**

Likewise refused: stress-energy tensor, equivalence principle, universal coupling. There is no
energy-momentum in this problem and no continuous group for a conserved current to live on.

One weaker item, recorded at its true strength: Weinberg's is a **low-energy** theorem — it
constrains the IR whatever the UV is. The analogue would be that coarse fold scales are forced
regardless of fine structure, which is the role `γ`-doubling and the `m* = log₂(1/γ₀)` breakdown
already play in `physics_transfers_with_the_hamiltonian.md` §4. **Role-match, not formula-match**,
and it adds nothing that note lacks.

---

## 4. Scorecard

| item | verdict |
|---|---|
| rigidity grammar ("fix symmetry ⟹ object forced") | **transfers** — and yields a real theorem: `End(𝔾_m) = ℤ` ⟹ the fold is the unique degree-2 isogeny; with `why_powers_of_two.md`, the whole tower is forced |
| gauge invariance as an *output* of consistency | **fails, informatively** — our gauge-variant quantity (sparsity) is the observable, so it cannot decouple; explains four independent failures with one cause |
| spin 2 ≡ our 2 | `[NO-BRIDGE]` — pun guard |
| stress-energy / equivalence principle | `[NO-BRIDGE]` — no continuous group, no conserved current |
| low-energy ⟹ IR forced | role-match only; already covered by `γ`-doubling |
