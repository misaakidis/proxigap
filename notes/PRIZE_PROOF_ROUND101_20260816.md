# THE PRIZE — ROUND 101: apolarity, and the square-root barrier in two variables
**2026-08-16.** Continuing into projective geometry. It yields a clean classical reformulation
(apolarity / Waring rank) that reproduces the whole landscape, and **one observation that is worth
more than the reformulation**: the prize's threshold sits within half a bit of the square-root
barrier — on the wrong side in one variable and the right side in the other.

> **THE OBSERVATION.** `ε*|𝔽| = 2^{−128}·2^{255} = 2^{127}`, and:
>
> | variable | square-root barrier | target vs barrier |
> |---|---|---|
> | **`γ`** (the line parameter, ranging over `𝔽_p`) | `√\|𝔽\| = 2^{127.5}` | **0.50 bits BELOW — unreachable** |
> | **`u`** (the character/Fourier variable, R90) | `√C(256,130) = 2^{125.81}` | **1.19 bits ABOVE — sufficient** |
>
> **The prize asks for a count just under the square-root barrier in `γ` and comfortably over it in
> `u`.** Square-root cancellation is the generic ceiling of analytic methods (it is the
> Riemann-hypothesis barrier), so this is not a matter of effort:
>
> > **any method that works in `γ` — Chebotarev, Weil in the line parameter, function-field
> > analytic number theory — is capped `1.41×` above the answer, permanently. Any method that works
> > in `u` has `1.19` bits of room.** The choice of variable is forced, and R90's target was the
> > right one.
>
> **THE REFORMULATION (apolarity).** By Macaulay, the apolar ideal of a binary form of degree `m−1`
> is a complete intersection `(g₁,g₂)` with `deg g₁ + deg g₂ = m+1`. Reading the syndrome `σ(γ)` as
> that form:
>
> > **`γ` is `δ`-close ⟺ the apolar ideal `σ(γ)^⊥` contains a form of degree `≤ t` dividing
> > `x^n − 1`** — i.e. the error locator must *split completely over `μ_n`*.
>
> For `t < d₂` this forces the **minimal generator itself** to divide `x^n−1`; beyond that both
> generators contribute and the locators form a linear system of projective dimension `2t − m`.

---

## 1. The apolarity picture, and what it reproduces

`σ(γ) = (σ_1,…,σ_m)` read as a binary form; `σ^⊥` its apolar ideal. Classically (Macaulay,
Waring rank of binary forms) `σ^⊥ = (g_1, g_2)` is a complete intersection with
`d_1 + d_2 = m+1`, `d_1 ≤ d_2`; Berlekamp–Massey computes `g_1`. An error pattern supported on
`E ⊆ μ_n` corresponds to the locator `∏_{α∈E}(x−α) ∈ σ^⊥`, which divides `x^n−1` by construction.
So:

> **`γ` close at radius `t` ⟺ `∃ h ∈ σ(γ)^⊥`, `deg h ≤ t`, `h ∣ x^n−1`.**

| regime | degree-`≤t` part of `σ^⊥` | consequence |
|---|---|---|
| `t < d_2` (i.e. `δ <` unique decoding) | `g_1·𝔽[x,y]_{t−d_1}` — one pencil | **`g_1` itself must divide `x^n−1`**; the rank condition binds and R95's pencil bound `t+1` applies |
| `t ≥ d_2` (beyond) | `g_1·𝔽_{t−d_1} + g_2·𝔽_{t−d_2}`, projective dimension `2t−m` | the rank condition is free; **all the content is the divisibility** |

At the prize: `m = 524288`, generic `d_1 = 262144`, `d_2 = 262145`, unique decoding at
`t ≤ 262143`, and the attack sits at `t = 516096`. So we are firmly in the second row, with a
locator system of projective dimension **507,904**.

> **Beyond unique decoding the question is purely: for how many `γ` does this linear system contain
> a member that splits completely over `μ_n`?** That is a *splitting-in-a-family* question — the
> natural home for Chebotarev in the `γ` variable. Which is exactly the variable the next section
> rules out.

## 2. The square-root barrier, and why it settles the choice of variable

A splitting-in-a-family count over `γ ∈ 𝔽_p` has the shape
`#bad γ = p·(density) + O(C·√p)`. The density is astronomically small (`≈ C(n,t)/p^t`), so the
whole bound is its error term:

> `#bad γ ≲ C·√p = C·2^{127.5}` against a target of `2^{127}`.

**Even with `C = 1` — perfect square-root cancellation, no genus or degree factor — the bound is
`1.41×` too large.** And `C = 1` is unattainable; any real Chebotarev/Weil argument carries genus
and degree factors that are enormous here.

Against that, R90 computed the `u`-variable barrier: `√C(256,130) = 2^{125.81}`, **1.19 bits under
`2^{127}`.**

> **So the two variables sit on opposite sides of their own square-root barriers, by less than a
> bit and a half in total.** This is the sharpest statement the programme has of *why* the prize's
> parameters are hard, and it is prescriptive: **work in `u`, never in `γ`.**

It also retro-explains three findings. R95's pencil bound `t+1` works only below unique decoding
because that is where the rank condition — not a cancellation estimate — does the work. R99's
finding that Weil is vacuous by 119.5 bits was about the `μ_n` variable, a *third* variable, and is
consistent: `√|μ_n| = 2^4`. And R100's inverse-Littlewood–Offord chain works in `u`-adjacent
coordinates, which is why its parameters landed inside rather than outside.

## 3. Where projective geometry does *not* help

Recorded so the route is not re-run:

- **Bézout against the secant variety.** `Syn_t` with nodes on `μ_n` is a union of `C(n,t)` linear
  spaces, so its "degree" is `C(n,t)` and Bézout returns the union bound (R83 Lemma 83.1). Against
  the *full* secant variety `σ_t(C_m)` (nodes anywhere), Bézout with one `(t+1)`-minor gives `t+1`
  — which **is** R95's pencil bound, rediscovered. Nothing new either way.
- **Arcs and the MDS conjecture.** Our `n = 2^{20}` points on the normal rational curve in
  `PG(k−1,p)` with `p ≈ 2^{255}` are nowhere near the arc bound `q+1`; Segre/Ball is not binding.
- **Projective duality.** The dual of `σ_t(C_m)` is again a secant variety of the same curve
  (apolarity is the duality), so it returns §1 rather than new information.

## 4. Fences

§1 is classical and I have stated it from the standard structure theory (Macaulay's complete
intersection for apolar ideals of binary forms); I have **not** re-derived the `d_1+d_2 = m+1`
normalisation from a source in this session, and an off-by-one there would shift the unique-decoding
boundary by one, not the picture. §2's `γ`-barrier argument assumes any method in that variable
produces at best square-root cancellation with a constant `≥ 1` — that is the standard expectation
and it is why the observation is stated as a *barrier*, but it is not a theorem that no
better-than-square-root method exists in `γ`. The `u`-barrier figure is R90's and inherits its
fence (it assumes the heuristic with no constant). §3's Bézout computations are exact.
**Nothing proved; a variable chosen and a barrier located. The prize is not proved.**
