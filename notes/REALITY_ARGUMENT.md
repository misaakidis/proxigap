# Can a "reality argument" close ε = poly(n)? The two-fluid physics, pushed honestly

*2026-07-21. The question: prove ε = poly(n) (equivalently the residue, since they were shown
equivalent in `eps_polynomial_attack.md`) not by construction but by showing its violation
would contradict a conservation law / positivity / sum rule — the way Feynman bounds the roton
gap or Bogoliubov bounds condensate depletion, from consistency rather than microscopics.
Verdict: **a pure consistency argument provably cannot close it, and there is an explicit
witness proving so.** But pushing the analogy correctly points back to the one live method.
Companion to `PHYSICS_REALITIES.md`, `PROOF_STRATEGY.md`.*

---

## 1. The physics analogy is exact — and it is already the Delsarte LP

A "reality argument" in a two-fluid / quantum system means: bound a quantity using only
**sum rules** (exact low moments), **spectral positivity** (`S(q,ω) ≥ 0`), and **symmetry**,
without solving the microscopic model. Feynman's single-mode approximation bounds the
excitation spectrum `ω(q) ≤ m_1/m_0 = ħq²/(2mS(q))` from exactly two sum rules plus positivity.

Translate to our object. We have:
- **sum rules:** `Σ_z G(z) = C(n,m)`, and the exact low moments `R_2 = 2n²−n`, `R_3` diagonal,
  i.e. `Σ_z G(z)^k` for small `k` — these are our `m_0, m_1, m_2, …`;
- **spectral positivity:** `G(z) ≥ 0` in value-space, and `|P(t,u)|² ≥ 0` on the Fourier side
  (the "structure factor" is non-negative);
- **symmetry:** the `μ_n` dilation action and complement duality.

**A bound from sum rules + Fourier positivity + non-negativity is precisely a linear program,
and that LP is the Delsarte LP we already ran.** It is not merely analogous — it is the same
object. And we know its outcome: it certifies `γ ≳ 1/8` (one octave past Johnson), caps at
`Λ_max ≤ 2n−2`, and the certified dual shows the usable degree *grows* with `n` for `r ≥ 3`.
So the reality argument, in its exact LP incarnation, **does not reach into the open window** —
it stops one octave in, and it needs `ε = poly(n)` as an *input*, tolerating it linearly rather
than producing it.

## 2. Why finitely many sum rules cannot do it — moment circularity, restated physically

Feynman's SMA uses two moments. We proved (`random_self_reducibility_fibres.md`, and
`THE_RESIDUE.md` §5) that for `A ≲ 1`,

```
    Σ_z G(z)^k  =  (1+o(1)) · N_max · Λ_max^k      already by k ≈ 8–16,
```

i.e. the high moments *are* the max, and the low moments (`k = 2,3`) carry `0.2–3%` of it. In
moment-problem language: a positive measure on `[0,∞)` with prescribed first `J` moments has
**no upper bound on the support of its atoms** for any fixed `J` — a tiny atom at a huge value
is consistent with bounded low moments. So Hankel positivity + finitely many exact moments
**cannot** bound `Λ_max`. The physical statement "a sharp high-energy peak is invisible to the
first few sum rules" is exactly our circularity. Any Feynman-style argument lives in the dead
low-order regime.

## 3. The decisive obstruction: a REAL object that is consistent and has a large max

This is the reality argument turned against itself, and it is conclusive.

> **There exist objects satisfying *every* sum rule, positivity, and symmetry we can write
> down, which nonetheless have a super-polynomial max.** The **full parabola**
> `{(x, x²) : x ∈ 𝔽_q} ⊆ 𝔽_q²` is a perfect Sidon set (matches our `R_2`/`B_2[1]` sum rule
> exactly) and **attains the representation ceiling** `⌊q/3⌋` at `m = 3` (`sidon_Bm_propagation.md`,
> verified exhaustively). Singer and Bose–Chowla difference sets do the same.

These are not pathologies; they are perfectly real finite-field objects. They satisfy the same
low sum rules as `μ_n` and violate `Λ_max = poly`. **Therefore no argument using only sum
rules, positivity and symmetry can prove `ε = poly(n)` — such an argument would also apply to
the parabola, where the conclusion is false.** The reductio the question hopes for ("otherwise
something is unreal") fails because the counterexample *is* real.

What separates `μ_n` from the parabola is not a consistency law. It is an **arithmetic** fact:
`μ_n` is a multiplicative *subgroup* (`n | p−1`, `xⁿ = 1`), whereas the parabola is a full
curve with no subgroup constraint. This is exactly `THE_ROOT.md`'s thesis from the other
direction — the distinguishing input is the arithmetic of the domain, and a
consistency/thermodynamic argument is by construction blind to it.

## 4. What the physics actually teaches — and where it points

The real two-fluid bounds (Feynman SMA, Bogoliubov depletion, the `f`-sum rule) are **never**
pure consistency. Each injects the **microscopic Hamiltonian**: Feynman uses the true
interaction to evaluate `m_1`; Bogoliubov diagonalises the actual quadratic Hamiltonian. The
consistency laws organise the microscopic input; they do not replace it.

Our "microscopic Hamiltonian" is the relation `xⁿ = 1` — the multiplicative structure of
`μ_n`. The method that *injects* that relation into a counting bound, rather than averaging
over it, is the **polynomial method** (Stepanov/Weil): it constructs an auxiliary function
using `xⁿ = 1` and reads off a degree bound. This is why `m = 4` closes (a Weil bound) and why
Makarychev–Vyugin's `|G|^{2/3}` is the only non-vacuous subgroup bound. **So the two-fluid
analogy, pushed correctly, does not open a new route — it re-derives `PROOF_STRATEGY.md` §3:
the microscopic input is arithmetic, and the polynomial method is how you use it.**

## 5. The one genuinely open physical tension — worth a cheap probe

There is a single place where the physics has *not* been reconciled, and it is the only
physics-native lead that could still bite (`PHYSICS_REALITIES.md` §3):

> We measured **Poisson** level statistics (integrable side of Berry–Tabor). An integrable
> system does **not** thermalise — its spectral form factor is `K(τ) ≡ 1`, the diagonal
> approximation is exact, and there are **no off-diagonal corrections**. In eigenstate-
> thermalisation language, ETH is *expected to fail* on the integrable side. But ETH failing
> means the gas should be **rigid / structured**, not counting-generic.

So the physics and the measurements are in tension: Poisson statistics predict a rigid gas;
we measure a generic gas. Exactly one of these must give:

- **(a)** the two measurements are of different sectors — the retraction pattern that has
  bitten this corpus repeatedly (the `max|W|` mixed-vs-pure confusion, and five `p_min`
  sampling artefacts). Most likely, and if so the ETH lead is void.
- **(b)** the gas genuinely carries integrable structure we have not found — in which case
  `ε = poly(n)` would follow from an **integrability / action-angle** argument (the arithmetic
  analogue of "integrable ⟹ `K(τ)=1` ⟹ no anomalous fluctuations"), which *would* be a genuine
  reality argument, and the first one not killed by §3's parabola witness — because
  integrability is a structural input, not a mere consistency law, so the parabola (which is
  not the spectrum of an integrable arithmetic system) need not share it.

**This is the only way a "reality argument" survives §3:** not as sum-rules-plus-positivity
(that is the capped LP), but as an *integrability* statement that is itself arithmetic input in
disguise. The cheap, decisive probe is to settle (a) vs (b): re-measure the level statistics
and the gas **on the same sector, at the same parameters, with `p_min` discipline**. If they
still disagree after matching sectors, (b) is live and worth a real attack; if they reconcile,
the physics route is closed and only `PROOF_STRATEGY.md` §3 remains.

## 6. Bottom line

- ε = poly(n) is equivalent to the residue; a reality argument for it is a full proof.
- Pure sum-rule + positivity = the Delsarte LP = capped at `γ ≳ 1/8`, needs ε as input.
- Finite sum rules provably cannot bound the max (moment circularity / moment problem).
- **A real, consistent witness with large max exists (the full parabola), so no
  consistency-only argument can work.** The distinguishing input is arithmetic, not physical.
- The physics analogy, done correctly, points back to the polynomial method.
- The *only* physics-native lead still alive is the Poisson-vs-generic-gas tension; resolving
  it decides whether an integrability argument (a structural, not consistency, input) is
  available. Settle sector-matching first.
