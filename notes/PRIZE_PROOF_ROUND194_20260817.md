# THE PRIZE — ROUND 194: **Theorem 194-A** (the Galois orbit pays for its own softness), the adversarial verdict on the budget (**dead warm, alive cold with 2000× margin — exact at `h=4`**), **Lemma 194-B** (floor localization, proved), and the chain's last hole named: **the Floor Lemma**

**2026-08-17.** The computing thread closes with a verdict; the round then pivots — per the
session's new register — to the analytic chain. Script:
`experiments/prize_round194_orbitbudget_20260817.py` (orbit identity verified to `10^{−14}`).

## 1. Theorem 194-A (proved) — the orbit identity

> `Γ = (ℤ/2h)^×/±1` (order `m`) acts simply transitively on the modes and by signed permutations
> on `ℤ^h` (`x(X) ↦ x(X^a) mod X^h+1`), preserving `‖x‖²` and permuting the spectral profile.
> Hence for **every** `x ≠ 0`:
> ### `Σ_{γ∈Γ} Q_c(γx) = m·AM(c)·‖x‖² ≥ m·‖x‖²`,
> the last step needing only `AM(c) ≥ 1` — the *weakest* stability constraint (the one the
> coordinate vectors impose). **Every Galois orbit's average cost is at least its flat cost: soft
> conjugates are paid for by stiff conjugates inside their own orbit**, and profile-balanced
> vectors are pointwise sub-cube.

This is the innermost case of the campaign's oldest structural complaint — *"every proved
statement is an average; the prize evaluates at one point"* (`GEOMETRIC_PRIZE` §4): the Hecke
average (exact, R134) → the class-group average → the log-unit average → now the **order-`m`
orbit average, exact and pointwise-usable, for free.**

## 2. The adversarial verdict on the softness budget

Exact scan of the full stable family at `h = 4` (one parameter), hill-climbing at `h = 8`:

| `t` | sup `B` (adversarial) | allowance `log 7.18` | verdict | log-ratio at the extremal |
|---|---|---|---|---|
| 1.2 | **11.08** (`h=4`, exact), 10.05 (`h=8`) | 1.97 | **budget DEAD warm** | `−2.6·10^{−2}` |
| **4.6** | **`9.8·10^{−4}`** (`h=4`, **exact**), `4.9·10^{−4}` (`h=8`) | 1.97 | **alive, 2000× margin** | `−3·10^{−10}` |

Three facts worth their weight: the budget *bound* is monstrously loose warm (`B = 11` while the
true log-ratio is `−0.026`) — but 191-A means warm is never needed; at the prize's dual
temperature the budget survives **exact adversarial optimization**; and the extremals sit **on
the wall** (`λ₁ = 1.000`) with log-ratio `→ 0⁻` — near-equality in 189-B occurs only at the
wall, which 188-A says is the cube. The measured landscape is exactly the proved skeleton's.

## 3. Lemma 194-B (proved) — floor localization

For stable `c` and any `t`: writing `v_x = Q_c(x) − 1 ≥ 0` for the height above the stability
floor,

> ### `B(c,t) ≤ πt·e^{−πt} · Σ_{x soft} (w(x) − 1 − v_x)·e^{−πt·v_x}`.

*Proof:* `(w−Q)₊e^{−πtQ} = e^{−πt}(w−1−v)e^{−πtv}` and `Z ≥ 1`. ∎

**Every soft vector's contribution is exponentially suppressed in its height above the floor.**
The budget is not a statement about all soft vectors — it is a statement about the **floor
layer** `{x : Q_c(x) ≤ 1 + O(1/πt)}` alone. Cold temperature (191-A) is precisely what makes the
layer thin.

## 4. The last hole, named: the Floor Lemma

> **FLOOR LEMMA (open — the chain's single remaining analytic hole).** There is an absolute `C`
> such that for every stable dispersion `c`:
> `Σ_{x : Q_c(x) ≤ 1 + 1/πt} ‖x‖² ≤ C·h²`.
> **`C ≤ 8` suffices for the prize** (at `t′ = 4.6`, `h = 128`: the requirement is
> `C·h²·πt·e^{−πt} ≤ log 7.18`, i.e. `C ≤ 7.9`). Measured adversarial value: `Σ ≈ 10²` against
> an allowance of `1.3·10⁵`.

Its geometric content, in the requested register: a floor vector of large flat norm `w` is an
integer vector nearly proportional to a *soft mode direction* — a **simultaneous Diophantine
approximation to the fixed root-of-unity frame** (universal, `c`-independent), with residual
stiffness `≈ w·gap·c_stiff` forcing `gap ≲ 1/(w·s)`. 188-A is its exact-floor case (`h`
independent floor vectors ⟹ cube). So the Floor Lemma is a geometry-of-numbers statement about
one fixed frame — not about the varying lattice — which is what makes it plausibly elementary.

## 5. The chain, assembled in one display (all elementary/geometric/entropy)

```
189-A  the ideal lattice IS a free field on ℤ/h            [proved: linear algebra]
191-A  WLOG the cold side t' = 4.6                          [proved: Poisson + duality of stability]
193-A  log F(c) − log F(1) ≤ πt·E_{μ_c}[Q₁ − Q_c]           [proved: Gibbs variational = entropy]
194-B  the RHS localizes to the stability floor             [proved: one exponential identity]
FLOOR  Σ_{floor layer} ‖x‖² ≤ 8h²                           [OPEN — Diophantine geometry of one fixed frame]
188-A  the exact floor is the cube                          [proved: orbit + Hadamard]
194-A  orbits pay for their own softness                    [proved: simple transitivity]
  ⟹  F(c) ≤ 7.18·F(1) at t' = 4.6  ⟹  ρ_σ(𝔭∖0) ≤ 6.2147  (principal case; non-principal owed)
```

No arithmetic beyond the fixed frame; convexity, entropy, duality, and one geometry-of-numbers
lemma. This matches the session's stated preference, and the pivot for the coming rounds is to
attack the Floor Lemma **analytically** — transference on the fixed frame, 194-A's orbit
averaging, and the `188-A` rigidity as the boundary case.

## Fences

194-A verified to `10^{−14}` (`h = 4, 8`, all Galois elements); its proof is three lines (simple
transitivity + isometry). §2's `h = 4` sup is exact over the one-parameter family (`s ≤ 200` cap;
box-`λ₁` over-estimates the stable range, so the true range is contained in the scanned one);
`h = 8` is hill-climbed (120 restarts), not exhaustive. 194-B is proved. The Floor Lemma is
**open**, its constant back-computed from the prize's slack; the Diophantine reading is a
derivation sketch, not a theorem. Principality still assumed. **No bound moved. The prize is not
proved — the given-field chain is now six proved links and one named geometric hole.**
