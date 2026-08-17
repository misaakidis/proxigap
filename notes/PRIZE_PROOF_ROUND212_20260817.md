# THE PRIZE — ROUND 212 (analytic): **Theorem 212-A** (the norm-form descent: per folded support, pinned configurations number **≤ 2^{32}** — the flip cap drops from `2^{62}` to `2^{32}` by interpolation) — the parity gate is **no longer load-bearing at its sharp form**; plus one in-round correction (a false Pell rigidity, caught by a counting sanity check)

**2026-08-17.** Attacking the parity gate through the fold's norm-form structure. The gate
weakens by thirty orders of magnitude; one wrong turn is recorded.

## 0. The in-round correction (recorded per campaign discipline)

First attempt: write `P(x)·(−1)^ς P(−x) = R(x²)` as a norm from a quadratic extension and invoke
polynomial-Pell triviality to make the representation unique. **Wrong**: the "extension"
`F_p(u)(√u)` is rational (`u = t²`), the norm form is just `f(t)f(−t)`, and representations are
the `2^ς` sign patterns — caught immediately by the count `C(128,ς)·2^ς ≠ C(128,ς)`. The descent
below is what survives, and it is better than the false rigidity would have been.

## 1. Theorem 212-A (proved) — the sign-fiber pinning

Let `K` be `±`-free of odd size `ς ≤ 63` with `P_K = k₀(x²) + x·k₁(x²)`
(`deg k₀, deg k₁ ≤ (ς−1)/2 ≤ 31`), folded support `U = {y² : y ∈ K}` (`ς` distinct points of
`μ_{n/2}`), and `R_U(u) = (−1)^ς P_K(x)P_K(−x)|_{x²=u} = ∏_{u_i∈U}(u−u_i)`. Then
`k₀² − u·k₁² = R_U` identically, and on the pinned space `L(τ)` (206-A: `k₀(σ_j) = τ_j·k₁(σ_j)`):

> `k₁(σ_j)²·(τ_j² − σ_j) = R_U(σ_j)` — **the values of `k₁` at the 32 node-squares are determined
> by `(U, τ)` up to a sign `ε_j` each** (and only when the required square roots exist in `𝔽_p`);
> since `deg k₁ ≤ 31 < 32`, **interpolation determines `k₁` from the signs, and then `k₀` from the
> pinning**. Hence:
> ### per folded support `U`, the pinned `±`-free configurations number **at most `2^{32}`** — and the global identity `k₀² − uk₁² = R_U` (degree ≤ 63, enforced at only 32 points so far) imposes **32 further conditions cutting the pairs `(U, ε)`**. ∎

Two consequences, immediate:

- **The flip cap improves `2^{62} → 2^{32}`** (206-B/207-B counted sign patterns combinatorially;
  the pinning makes all but 32 of the sign bits *determined*).
- **The budget margins widen enormously**: `(images) × 2^{32} × 2^{58.8}` needs images
  `≤ 2^{35}` — where 207 needed **32** and had to buy it with the torsion-evaluation determinant.
  ### The parity gate survives only in the soft form "pinned folded supports `≤ 2^{35}`", thirty orders of magnitude weaker than the clique-32 statement it replaces.

## 2. The support count is the same problem one fold down — with the sign fibers stripped

The 32 residual identity-conditions on `(U, ε)` are algebraic conditions on the folded support
`U ⊂ μ_{n/2}` — a pinned-type constraint at level `v−1`, now on *ordinary* (not `±`-free)
supports, with the sign freedom already spent. The tower recursion this sets up:

`N_v(pinned, ±\text{-free}) ≤ 2^{32}·N_{v−1}(pinned-type)`,

with the crucial difference from every previous recursion attempt: **the `2^{32}` factor is paid
once per level from an explicitly interpolation-determined fiber, not estimated** — and the
level-`(v−1)` problem needs only the soft bound `2^{35}`-grade, for which even lossy tools
(dimension counts, R173-style union bounds over the *folded* domain, or one more descent step)
are now candidates. The mean-one obstruction still does not apply (the needed bound is
`2^{35}` against a heuristic of `≈ 0`).

## 3. Status

```
DOWNSTAIRS:  eighteen proved links → [soft support count ≤ 2^{35}-grade, one fold down]
             (the torsion-determinant/parity gate demoted from load-bearing to one
              of several routes to the soft count)
UPSTAIRS:    unchanged (given field closes Hecke-typically, 210-B; uniform at the
             knife edge, 211-B)
```

## Fences

212-A's proof is complete as displayed: the only inputs are the fold decomposition, the pinning,
and Lagrange interpolation at 32 points against degree ≤ 31; the square-root existence condition
only shrinks the count. The "32 further conditions" counts the deficit between a degree-63
identity and 32 enforced points — their independence is *not* claimed here (they feed the
level-down problem, where only a soft bound is needed). §0's correction is self-contained. §2's
recursion is set up, not executed; "candidates" are named, none carried out. **No bound moved.
The prize is not proved — the downstairs residue is now a soft folded support count with the
sign fibers gone.**
