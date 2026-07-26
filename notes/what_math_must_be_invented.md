# What mathematics must be invented to close Conj:SA — and whether it is worth inventing

*2026-07-26. Answers two questions the corpus never asked explicitly: (a) **does anything
downstream actually need the constant?** and (b) **what class of tool can produce a constant at
all?** The answers are sharp and they point in opposite directions, which is the finding.
Companions: `rotation_coincidence_picture.md` (Theorems R, T; the `ℤ`-vs-`F_p` log mechanism),
`FLAGSHIP_PROOF_LEDGER.md`, `fibre_max_sharpening.md`, `maxX_resolution.md`,
`c1_remaining_lemmas.md`, `BRAINSTORM_2026-07-26_postmerge.md` (D2).*

---

## 0. The tolerance verdict: the constant has **no downstream consumer** `[DERIV from corpus, cited]`

Traced forward from `Exc` along the whole chain. The corpus contains no note that asks this
question; the pieces are unambiguous and mutually consistent.

| consumer | survives `Exc = O(n³ log n)`? | evidence |
|---|---|---|
| `Exc → Λ_max` (the only stated route out) | **yes** — and irrelevantly so | `fibre_max_sharpening.md:12` gives only `Λ_max ≪ n^{3/2}` by Cauchy; `:167–169` "`R₃` does not, and cannot by Cauchy, give a competitive maximum"; `:179–180` the true separation is the **full `n^{3/2}`** |
| `Λ_max = Λ₀` at the prize box | **unaffected** — already `[THM]`, not gated on C1 | `FLAGSHIP_PROOF_LEDGER.md:159–163` |
| T4 high-degree sector, the sole open sub-claim | **yes — `poly(n)` is literally what is asked** | `FLAGSHIP_PROOF_LEDGER.md:115`; `:191` "`n≤64` cannot separate poly(n) from `O(1)`" |
| Lean bridge `ε_mca ≤ (N̄⌊n/(t+1)⌋+nL̄)/\|F\|` | **yes**, costs `< 5` bits of an **81–84 bit** margin | `Proxigap/LineDecoding.lean:259–267, 423–427`; `audit_norm_per_rung_PROMOTED.md:99–107` |
| past-Johnson MCA, `104 → 74` queries | **yes** — driven by the *radius* `δ* = 0.578 > δ_J = 0.5`, not by `C` | `ethstark_absolute_bits.md:34,147`; `fri_deployment_benchmark.md:235–236` |
| **Conj:SA as a new mathematical result** | **NO — it collapses to the classical theorem** | `ultrametric_lattice_harmonic.md:51`; `energy_shell_ellipse.md:92,105–112` |

> ### The verdict `[DERIV]`
> **CONSTANT REQUIRED for the mathematics; `poly(n)` FULLY TOLERATED by every engineering consumer
> the corpus names.** Worse for the constant: at `m=3` the Conj:SA `→ Λ_max` step is *dominated by
> a free elementary lemma* — `fibre_max_sharpening.md:19–24` proves `Λ_max(3) ≤ ⌊n/3⌋`
> unconditionally, "needs **no arithmetic and no conjecture**", and supersedes the conditional
> `n^{3/2}`.
>
> So the fight for the constant is a fight for **novelty**, not for soundness. That is a legitimate
> thing to fight for — but it should be *chosen*, not inherited.

`[CAUTION, load-bearing]` Do **not** conflate this with the corpus's recurring "the one factor
`log n`" (≈15 occurrences). That phrase means a log **in the exponent of the field size** —
`p` vs `p^{log n}` (`audit_norm_per_rung_PROMOTED.md:153–155`, `exponent_race.md:59–63`) — which is
exponentially larger and orthogonal to a multiplicative log on `Exc`. This note is only about the
latter.

---

## 1. Why every analytic route has lost exactly one log: a shape constraint `[DERIV]`

The target is an **absolute constant**, at the **critical scale** `n ≍ √p`, in the **worst case
over `p`**. Sort the tool families by what they *natively* produce:

| family | native loss | verdict |
|---|---|---|
| Weil / Deligne, pointwise | constants — but needs `n ≫ √p` | wrong scale; and the *truth* `√(n log p)` is itself log-above Ramanujan |
| Stepanov | `n^{2/3}`, density-blind | excluded, `targetE_stepanov_ceiling.md` |
| `ℓ²`-decoupling (Bourgain–Demeter) | `N^ε` **by construction** | structurally disqualified |
| efficient congruencing (Wooley) | `N^ε` | same |
| sum–product / BGK / Shkredov | `p^δ`, unspecified tiny `δ` | gives exponents, never constants |
| spin-glass concentration | — | foreclosed, `self_averaging_gate_after_two_tracks.md` |
| **Delsarte LP / SOS** | **constants** | admissible; only the *wrong scheme* has been tried |
| **classification theorems** (Mann, Manin–Mumford) | **constants** | admissible; char-0 done, mod-`p` missing |
| **exact contracting recursion** | **constants**, if `θ < 1` | admissible; Formula 11 is already exact |
| **hypercontractivity / log-Sobolev** | **constants** | admissible; **untried here** — see §3.IV |

> **We do not need a better estimate. Estimates cannot produce constants.** The corpus's own
> proof-of-concept is Formulas 7–8: the diagonal was closed with the absolute constant `48` because
> it was closed by *exact algebra* (Gauss periods), not by an inequality.

---

## 2. Where the last log actually sits: it is a union bound `[DERIV]`

Interpolating against the **exact** 4th moment `R₂ = 2n²−n` (`[THM]`, banked) rather than the
trivial `L²`:

```text
Σ_{u,v}|S|⁶  ≤  (max|S|)²·Σ_{u,v}|S|⁴  =  (max|S|)²·p²(2n²−n) ,
max|S|² ≈ n·ln(p²/n) ≈ 2n ln p        ⟹        Σ|S|⁶ ≲ 4 ln p · n³p² .
```

> **The Gaussian pointwise truth buys Conj:SA up to exactly ONE logarithm and not one iota more.**
> (Matches `c1_remaining_lemmas.md` P0-SA4 and `maxX_resolution.md:121–127`.)

Now dyadically: `Σ|S|⁶ ≈ Σ_λ (λ√n)⁶·#{|S| ≈ λ√n}`.

> ### The sharp finding `[DERIV]`
> If the D2 level-set target `#{|S| ≥ λ√n} ≪ p²/λ⁶` is proved **exactly as stated**, then *every
> dyadic band contributes equally* and the sum is `n³p²·#{bands} = n³p²·log(max λ)`.
> **D2, proved, still yields the log — not the constant.**
>
> The constant needs a **strictly sub-critical tail**:
> ```text
> #{ (u,v) : |S(u,v)| ≥ λ√n }  ≪  p² e^{−cλ²}          (sub-Gaussian, not λ^{-6}) ,
> ```
> for which `Σ_λ λ⁶e^{−cλ²}` converges to an absolute constant. And this is exactly what the
> measured bulk-domination already says is true (`BRAINSTORM` §0.3: half the moment below `2√n`,
> ~39% in `[2√n,4√n)`, largest single value `<1%` — an **`O(1)` number of effective bands**, not
> `log`-many).

**Two consequences.**
1. **D2 must be restated.** Its current target is exactly critical and cannot reach the constant.
   The correct target is the sub-Gaussian tail. This is a *strictly cheap fix to a live direction*
   and should be made before more effort goes into `λ^{-6}`.
2. **It explains the `[THM negative]` on bounded-order moments in one line.** A sub-Gaussian tail
   is a statement about **all** moments simultaneously; no finite family of moments encodes it.
   That is the same wall, seen from the tail side.

`[FLAG — may reopen a foreclosed family]` `self_averaging_gate_after_two_tracks.md` forecloses
concentration routes because `Λ_max = max_z G(z)` is an **extremal / order-parameter** functional.
The sub-Gaussian tail of `|S|` over the `(u,v)`-plane is a **distributional** statement about a
smooth functional, not an extremal one — so the foreclosure does not obviously transfer. **This
needs checking against that note before being relied on**, but if it holds, the concentration
family is live again on this object.

---

## 2b. Where the field actually stands on *this exact sum* `[VERIFIED lit sweep, 2026-07-26]`

Our target is `J₃(H) = O(n³)` for `H ≤ F_p^×`, `|H| = n ≍ √p`, where
`J_s(A) = #{x ∈ A^{2s} : Σ(x_i−x_{i+s}) = Σ(x_i²−x_{i+s}²) = 0}` and
`Σ_{u,v}|S|⁶ = p²J₃(H)`.

| bound | source | exponent |
|---|---|---|
| trivial (Cauchy–Schwarz) | — | `n⁴` |
| general `A`, `\|A\| ≪ p^{1/2}` | **Mansfield–Mudgal**, *A quadratic Vinogradov MVT in finite fields*, arXiv:2310.02950, Quart. J. Math. **75** (2024) 1007–1029, Thm 1.3 / Cor 1.7 | `n^{35/9} = n^{3.889}` |
| `A = H` a subgroup | Corvaja–Zannier + Heath-Brown–Konyagin, assembled (**not in the literature**) | `n^{11/3} = n^{3.667}` |
| **Mansfield–Mudgal's own stated open problem** | ibid. | `n^{3+ε}` |
| **Conj:SA** | — | `n³` |

Three consequences, all load-bearing:

1. **Conj:SA is strictly stronger than a published open problem.** Mansfield–Mudgal write: "It would
   be desirable to show that `J_s(A) ≪_{s,ε} |A|^{2s−3+ε}`", which at `s=3` is `n^{3+ε}`. Conj:SA
   asks for `n³` *with no `ε` and no log*. Cor 1.7 is verbatim our sum:
   `‖F_a‖_{L⁶} ≪ (log|A|+1)^{1/2}|A|^{4/27}‖a‖₂`.
2. **The `n^{11/3}` assembly uses exactly the conic picture of `rotation_coincidence_picture.md`.**
   `J₃(H) = Σ_{(s,q)}R(s,q)²`; the fibre is a conic; Corvaja–Zannier (JEMS **15** (2013) 1927–1942,
   Cor. 2) gives `R ≪ n^{2/3}` on irreducible fibres, Heath-Brown–Konyagin (Q. J. Math **51** (2000)
   221–235) the degenerate ones; `ΣR = n³` then gives `ΣR² ≤ (max R)(ΣR) ≪ n^{11/3}`. **Worth
   writing up and banking — it beats the published general-set bound on our object.**
3. **Even the one-equation relaxation is open.** `E₃(H) ≍ n⁴` is not proved: only
   `n⁴ ≤ E₃(H) ≪ n^{247/60} = n^{4.117}` (Shkredov FFA **30** (2014) Thm 1 × Murphy–Rudnev–
   Shkredov–Shteinikov JTNB **31** (2019) Thm 3, `E(Γ) ≪ |Γ|^{49/20}`). `[CAUTION]` "`E₃`" in
   Shkredov's papers means *third-order* energy, not the 3-fold energy; ours is `T₃`.

`[MEASURED, and it cuts against a corpus claim]` `PROOF_PATH_conj_SA.md` §0 asserts
"**`Exc = Θ(n³)`, not `o(n³)`**". The corpus's own full-window maxima do not support it:

| `n` | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| `max Exc` | 578 | 4 620 | 73 662 | 83 047 | 473 117 |
| log-log slope to next | 3.00 | 3.99 | **0.17** | 2.51 | — |

Overall slope `16 → 256` is **2.42**, and window sizes *grow* (15→133 primes), which biases the max
*upward* — so the true exponent is at most this. `n = 64` (`p = 7937`) is a violent outlier in both
directions. **Five points with one outlier settles nothing**, but the claim `Θ(n³)` is currently
unsupported and it matters: if the truth is `n^{8/3}` or `n^{5/2}`, then Conj:SA has slack and the
`Θ(n³)` framing has been mis-setting every target. **Cheap decisive test: recompute full-window
`max Exc` at `n = 16…512` and fit.** This should be run before anything else in §3.

---

## 2c. The one route with a computed margin: **averaged Stepanov** `[DERIV — the main finding]`

Vyugin–Makarychev (arXiv:1504.01354, *Solutions of polynomial equations over `F_p` and new bounds
of additive energy*) prove a **Stepanov bound averaged over cosets** — Theorem 3: for homogeneous
`P` of degree `n` and `h` values in distinct cosets, the *total* count is `≤ 32h^{3/4}n⁵|G|^{2/3}`,
i.e. a saving of `h^{1/4}` over applying the pointwise bound `h` times.

**That saving is exactly the shape our second moment needs.** Suppose an averaged bound of the form

```text
Σ_{i ∈ S} R_i  ≪  |S|^{1−δ} · n^{α}          for every set S of fibres.
```
Dyadic decomposition: on the level set `R ≈ 2^j` with `h_j` fibres, `h_j2^j ≪ h_j^{1−δ}n^α` gives
`h_j ≪ n^{α/δ}2^{−j/δ}`, hence

```text
Σ_j (level-j contribution to ΣR²)  ≈  Σ_j h_j 2^{2j}  ≪  n^{α/δ} Σ_j 2^{j(2 − 1/δ)} .
```
The sum converges iff `δ < 1/2`, and is then dominated by the smallest `j`, giving

> ```text
> J₃(H)  ≪  n³  +  n^{α/δ} ,     so   Conj:SA follows as soon as   α ≤ 3δ .
> ```
> With the Corvaja–Zannier normalisation `α = 2/3`, the requirement is **`δ ≥ 2/9 = 0.2222`.**
> **Vyugin–Makarychev's saving is `δ = 1/4 = 0.25`.** It clears the threshold, and the second-moment
> total lands at `n^{8/3}` — *below* the target, with the unavoidable diagonal `n³` (`= D₃ = 6n³`)
> as the dominant term. The arithmetic is self-consistent in a way that is hard to arrange by
> accident.

> ### So the invention has a name and a margin
> **Invent: an averaged (large-sieve-type) Stepanov bound for the two-parameter family of conics
> `C_{s,q}`, with any power saving `δ ≥ 2/9` in the number of fibres, valid up to `h ≈ n⁴`.**

**The gap, stated honestly — this is not a proof sketch, it is a target.** Vyugin–Makarychev's
Theorem 3 does **not** apply as written: (i) it needs `P` *homogeneous* in one value `l_i`, whereas
our fibres are indexed by the **pair** `(s,q)`; (ii) it needs `h < (1/81)|G|^{4/3} ≈ n^{4/3}`,
whereas we need `h ≈ n⁴` — a gap of `n^{8/3}` in the admissible range, and the binding one;
(iii) the dyadic argument above needs the bound for *arbitrary* fibre sets `S`, which is stronger
than "values in distinct cosets". Their degree factor `n⁵` is harmless here (a conic has `m=n=2`).

**Why this is nonetheless the best lead on the list.** It is the only candidate where (a) the tool
exists and is published, (b) the required saving is *computed* rather than hoped for, (c) the margin
is positive (`1/4 > 2/9`), and (d) the failure mode is a **hypothesis range**, not a missing idea.
Extending an existing Stepanov argument's range is normal mathematics; inventing hypercontractivity
for a non-product measure is not.

---

## 3. Four things that could be invented, ranked

### I. An exact contracting renormalisation on the fold tower `[best odds]`

`n = 2^k`, and Formula 11 is already an **exact** recursion (level-`n` collisions = level-`(n/2)`
collisions × surviving sign lifts), with the lift factor `≤ 16` (Theorem S₁₆) and partners bounded
(Theorem P). Put `a(k) = Exc(2^k)/2^{3k}`. The chain gives

```text
a(k)  ≤  576·|W⁺(2^{k−1})| / 2^{3k}  +  O(2^{−k}) .
```

> **Invent:** a contraction estimate `|W⁺(2^{k−1})| ≤ θ·2^{3k}·a(k−1) + B` with **`θ < 1`**.
> Geometric summation then gives bounded `a` — a constant, produced by a recursion, which is how
> constants get produced.

Physically: an RG flow whose fixed point is the Poisson value. Native to `n = 2^k`.
`[CHECK FIRST]` that this is not `fold_as_shortening.md` / `stepanov_cube.md` in disguise — those
foreclose the fold acting on **degree / the condensate**; this is the fold acting on the **moment**,
which I believe is a different object, but *believe* is not *verified*.

### II. Delsarte LP on the **rotation** scheme, not the Hamming scheme `[cheapest deliverable]`

`collision_code_MDS.md` killed Delsarte because the collision code is MDS and the weight-`≤6` ball
overcounts by `10¹²–10²⁰`. **Hamming is the wrong metric.** Theorem T
(`rotation_coincidence_picture.md` §2) supplies a different scheme for free: on a conic `C` — a
`T`-torsor — the relations `R_λ = {(P,Q) : Q = M_λP}` form the translation scheme of `T`, and
`μ_n³ ∩ C` is a code in *that* scheme. `R₃ = Σ_λ N(λ) − n(|T|−1)` is literally its inner
distribution summed over the family, and LP duality produces **constants**.

> **Invent:** an LP/SOS whose admissible dual functions are the **multiplicative** characters of
> `F_p^×` restricted to `T`, with Gauss-sum positivity as the constraint set.
> **The deliverable is finite: exhibit ONE explicit dual-feasible function with value `O(n³)`.**

This is the natural re-target of the parked `⟨SDP-3⟩` — same machinery, right scheme.

### III. A mod-`p` Mann theorem `[forked: one fork works, one does not]`

Over `ℂ`, Mann's theorem bounds vanishing sums of roots of unity by an **absolute constant**, and
its proof is a *classification*, not an estimate. `collision_code_MDS.md` §180–256 redirects to a
house / norm lower bound for sparse cyclotomic integers `α = Σ_{j∈S}c_jζ^j`, `|S| ≤ 6`, `|c_j| ≤ n`.

> `[CORRECTION to my earlier one-line prediction]` I said this route "imports the log because it is
> archimedean". Too strong. The correct fork:
> - proved by **counting** (lattice points, averaging over embeddings) → imports the divisor log →
>   lands at `n³ log n`;
> - proved by **classifying** vanishing-subsum structure (Mann-style) → constant.
>
> The route is not disqualified; it is *forked*, and only one fork can reach the constant.

### IV. Hypercontractivity adapted to the 2-adic tower `[most speculative, best shape]`

§2 says the whole problem is a **sub-Gaussian tail**. The canonical constant-producing tool for
sub-Gaussian tails is **hypercontractivity / log-Sobolev** (Bonami–Beckner): degree-`d` functions
satisfy `‖f‖_q ≤ (q−1)^{d/2}‖f‖_2`, hence Gaussian tails, with *absolute* constants and no `ε`.

> **Invent:** a hypercontractive inequality for the pair `(μ_n, F_p)` at `n = 2^k` — i.e. exhibit
> `S` as a bounded-degree function on the `𝔽₂`-cube that the fold tower already supplies (Formula
> 11 writes level `n` as level `n/2` plus `𝔽₂⁶` sign data; iterating `k` times is a full cube
> description), and read off the tail.

**Honest assessment:** the obstruction is that the randomness lives in `(u,v)`, which has no
product structure, while the cube structure lives in `x`. Bridging that is the invention. But the
*shape* is the only one on the list that natively outputs `e^{−cλ²}`, which §2 shows is exactly
what is required.

### V. Quantitative additive–multiplicative rigidity with a constant `[correctly named, not tractable]`

`μ_n` is multiplicatively defined; the conic foliation is additively defined; Conj:SA says they are
in general position. This is the finite-field, quantitative, **constant-loss** analogue of
Furstenberg `×2×3` / measure rigidity. What exists is qualitative, or quantitative-with-`ε`
(Bourgain–Lindenstrauss–Michel–Venkatesh; Bourgain–Konyagin). The constant version exists for no
such pair. Naming it says which literature to raid and which to stop raiding; it is not a plan.

---

### VI. Averaged Stepanov for the conic family — **now ranked first**, see §2c

Supersedes I–V in priority: the tool exists, the required saving is computed (`δ ≥ 2/9`), the
published saving clears it (`δ = 1/4`), and the obstruction is a hypothesis *range* rather than a
missing idea.

---

## 4. Recommendation — a two-tier retarget

1. **Bank the log version as the theorem.** `Exc = O(n³ log n)` follows from the pointwise bound
   `max|S| ≪ √(n log p)` by the `R₂` interpolation of §2. That pointwise bound is *still open*
   (`maxX_resolution.md:121–127`: "This does not prove it") but it is a **standard-shaped target**
   with an existing literature, unlike the constant. **Every engineering claim in the corpus is
   already satisfied at this tier** (§0), so this tier de-risks the paper completely.
2. **Then attack the last log as the pure-mathematics prize**, with the target restated as the
   sub-Gaussian tail of §2 rather than D2's critical `λ^{-6}`, and with §3.I / §3.II as the two
   concrete vehicles.

The thing to stop doing is spending effort on tools from the top half of §1's table. They cannot
produce the only quantity that is actually at stake.

---

## 5. Status

| item | tag |
|---|---|
| constant has no downstream consumer; `poly(n)` suffices everywhere | **[DERIV from corpus, 6 citations]** |
| `Exc` log ≠ the corpus's "one factor `log n`" (field-size exponent) | **[CORRECTION]** |
| Gaussian pointwise ⟹ Conj:SA up to exactly one log (via exact `R₂`) | **[DERIV]** |
| D2 as currently stated (`λ^{-6}`) yields a log, not a constant | **[DERIV]** — restate D2 |
| required tail is sub-Gaussian `p²e^{−cλ²}`; consistent with measured bulk-domination | **[DERIV + MEASURED]** |
| concentration foreclosure may not transfer to a distributional functional | **[FLAG — unverified]** |
| §3.I contraction estimate `θ < 1` | **[OPEN]** — concrete target |
| §3.II one dual-feasible function on the rotation scheme | **[OPEN]** — finite deliverable |
| Conj:SA is **stronger than Mansfield–Mudgal's stated open problem** (`n^{3+ε}`) | **[VERIFIED lit]** |
| best known on our exact object: `n^{35/9}` published, `n^{11/3}` assemblable | **[VERIFIED lit + DERIV]** |
| `E₃(H) ≍ n⁴` (the one-equation relaxation) is itself **open** | **[VERIFIED lit]** |
| `PROOF_PATH` §0's "`Exc = Θ(n³)`" is **unsupported** by the corpus's own maxima (slope 2.42) | **[MEASURED — run the fit]** |
| **§2c averaged Stepanov: `δ ≥ 2/9` suffices, published `δ = 1/4`, lands at `n^{8/3}`** | **[DERIV]** — top lead |

**Order of work.** (0) Re-fit `max Exc` at `n ≤ 512` — it may move the target. (1) Bank the
`n^{11/3}` subgroup bound (short, and beats the published general-set exponent on our object).
(2) Attack §2c's range extension. (3) §3.II's single dual-feasible function. Everything in §1's
top half: stop.
