# THE PRIZE, RIGOROUSLY — ROUND 5: the Kronecker decomposition and the 2s-compression
**2026-08-14.** Round 5, same discipline as Rounds 1–4: derive the chains for the open sector to
completion on paper, then test the survivor. The registered continued-fraction route crystallized
into something sharper than what was registered — the **matrix-pencil (Kronecker) structure** of
the pair of Hankels — and it yields the round's theorems:

> **Theorem P-E1 (common core, unconditional).** `C₀ := ker H_A ∩ ker H_B` has
> `dim C₀ ≥ t+1−2s`, always.
> **Theorem P-E2 (innocence of the core).** A torsion divisor lying in `C₀` never witnesses
> badness — it explains both endpoints, so every slope it touches is mutual.
> **Theorem P-E3 (the 2s-compression).** `u_D = H_A D` and `v_D = H_B D` depend only on
> `D mod C₀`. Hence the *entire* bad-slope structure of a line lives in a quotient of dimension
> `≤ 2s` — at the prize, **dimension `2s ≈ 2^{13.0}` instead of `t+1 ≈ 2^{19}`.**

All verified exactly (`experiments/prize_round5_20260814.py` → `data_prize_round5.txt`): core
dimension `= 13 = t+1−2s` on random, monomial and extremal families; active dimension `= 2s = 12`;
the degenerate control collapses to 6; compression invariance exact; the divisor identity 400/400
against the codeword engine. **The prize is not proved.** HANDOFF untouched per instruction.

---

## 1. The chains derived this round, and the survivor

The registered target was the two-generator continued-fraction dynamics. Deriving it end-to-end:

- **Bézout/incidence count** on the rank-one divisor variety: Bézout degree `n^t` — dead on
  arrival (and consistent with the barrier map).
- **The resultant form** `Res(aΛ¹+bΛ², X^n−1)`: the multiplier freedom `(h₁,h₂)` destroys the pure
  `(a,b)`-form. Closed.
- **The generating-pair dynamics**: correct but unwieldy — and while setting it up, the pencil
  `(H_A, H_B)` of `s×(t+1)` Hankels asked to be put in **Kronecker canonical form**, and the
  threshold's arithmetic (`2s ≪ t+1`) did the rest. Survivor.

## 2. The theorems

**P-E1** is two lines: `dim ker H_A ≥ t+1−s` and likewise for `B`, so the intersection has
dimension `≥ t+1−2s`. No genericity, no hypothesis. Measured: equality on every non-degenerate
family (rank `H_A` = rank `H_B` = `s`, transverse), i.e. the Kronecker form of a threshold line is
generically **`(t+1−2s)` zero-columns (the core) plus `s` blocks of minimal index 1** — the
surplus reappears as the number of active Kronecker blocks.

**P-E2.** If `D = Λ_T ∈ C₀` then `H_A D = H_B D = 0`: *both* `f₁` and `f₂` are `T`-close, so any
slope witnessed by `T` has the pair jointly explained on `S = T^c` — the witness is mutual, never
bad. (This is the two-generator generalization of Round 4's constant-branch innocence, and it is
unconditional.) Verified by construction.

**P-E3.** Immediate from `H_A C₀ = H_B C₀ = 0` — but its content is the round's payoff:

> The map `D ↦ (u_D, v_D)` factors through `π: 𝔽^{t+1} → 𝔽^{t+1}/C₀ ≅ 𝔽^{2s}`. Badness of a slope,
> the rank-one criterion `u_D ∥ v_D`, the value `γ(D) = −u_D/v_D` — all are functions of `π(D)`
> alone. **The `C(n,t)`-point torsion cloud projects into a `2s`-dimensional screen, and the prize
> is decided entirely on the screen.**

At the prize instance: the screen has dimension `2s* = 8226 / 6716 / 4522 / 2818` per rate, versus
the ambient `t+1 ≈ 2^{19}–2^{20}`. Two projections have now stacked: Round 1 compressed the
*measure* question into the surplus (`σ = s/n`); this round compresses the *max* question into
dimension `2s`. Everything the adversary can do is a shadow-play on a screen whose size is twice
the surplus.

**The divisor identity** underneath (verified 400/400): `γ` is close via `T` ⟺
`u_{Λ_T} + γ·v_{Λ_T} = 0` — the season's rank-one criterion, now in its final coordinates, with
the two-point principle built in (one `γ` per divisor).

## 3. What the screen buys, concretely

- **The innocent directions are gone.** All `t+1−2s ≈ 2^{19}` core dimensions — the bulk of the
  divisor space — are proved irrelevant. The open problem involves only `π(D)`: collisions
  `π(D) = π(D')` identify divisors with identical badness behavior, so the effective object is
  the **projected torsion cloud** `π(Div) ⊂ 𝔽^{2s}`, and `B ≤ #{rank-one points of the cloud}`.
- **The degenerate check confirms the mechanism**: for `f₂ = 2f₁ + c` the active dimension halves
  to `s` (the two Hankels are dependent), and such pencils were separately shown innocent — the
  screen sees exactly the right thing.
- **A new counting frame**: the cloud has `≤ C(n,t)` points in `𝔽^{2s}`; `q^{2s}` cells; the
  budget identity reappears as cloud-density `C(n,t)/q^{2s} ≈ q^{−s}·(q^{−s}·C(n,t)) — tiny twice
  over`. The safe half is: *the rank-one locus (a determinantal cone of codimension `s−1` in the
  screen) catches at most `2^{127}` cloud points with distinct ratios.* This is the sharpest
  finite form yet: one fixed cone, one explicit cloud, one count.

## 4. Round 6 registration

(i) **Measure the cloud**: image size, collision structure, and how the cloud sits relative to the
rank-one cone at small instances — the projected-torsion geometry is now a concrete object with no
analogue in the earlier framings. (ii) **The Weil/Deligne route**, now better-posed: bad divisors
are the `𝔽_p`-points of an explicit determinantal slice of the divisor scheme; with `s−1`
independent-ish quadric conditions the heuristic count is `C(n,t)q^{−(s−1)} ≈ qμ ≪ 2^{127}`, and
what is missing is square-root-cancellation control on a *singular* intersection — a standard-
shaped (if hard) problem, which is what étale point-counting machinery exists for. (iii) Connect
the screen to the m-term law: short vanishing sums are cloud points of special height; Round 3's
classification bounds their supply.

## 5. Fences

P-E1–P-E3 are complete proofs (two-line dimension counts and factorizations), verified exactly at
`q=97, n=32, k=2, t=24, s=6`; the Kronecker-form description of the generic stratum (all minimal
indices ≤ 1) is measured at this instance and follows from rank-transversality, which is generic
but not proved for every line — the theorems above do not depend on it. The divisor identity is
sampled (400 divisors), not exhaustive. The `2s`-screen sizes at the prize use banked `s*` values.
The counting frame in §3 restates the open problem; it does not solve it. **The safe half of the
prize remains open — now as a single count: rank-one catches of a `2s`-dimensional shadow of the
torsion cloud.** HANDOFF untouched per instruction.
