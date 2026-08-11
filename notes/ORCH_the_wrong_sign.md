# THE WRONG SIGN: NEXT-2 and NEXT-1 attempted analytically — and the attempt PROVES that the route
# they were built on cannot work, redirecting the prize's endgame to the one correctly-signed tool.
# **Theorem 157 (the separation lemma, [P+M]): distinct accidents `v ≠ v'` satisfy
# `\|v-v'\|_2^2 ≥ p^{2/m}` — because `v-v' ∈ 𝔭∖0` (both in the ideal), so `p \mid \mathrm{Norm}(V-V')`,
# `\mathrm{Norm} ≥ p`, and AM–GM with the Parseval identity `\tfrac1mΣ_ζ|V-V'|^2 = \|v-v'\|_2^2` gives
# the floor. The accident set is a CODE with minimum squared-`ℓ^2`-distance `≥ p^{2/m}` (`= 16` at the
# prize). Verified at `u=32`: floor `≈3.5`, min observed `5–6`, holds at every prime.**
# **Theorem 158 (THE NO-GO — magnitude floors cannot cap the count, [P]): let `S(ζ) = Σ_{v∈A}|V(ζ)|^2`
# be the total accident profile. The `k`-point hierarchy (Thm 144) gives
# `\tfrac1mΣ_ζ S(ζ)^k = Σ_{v_1..v_k}\tfrac1mΣ_ζ∏|V_i|^2 ≥ N^k p^{2k/m}` — a LOWER bound growing as
# `N^k`. To upper-bound `N` one needs an UPPER bound on the profile concentration `Σ_ζ S^k`; but the
# floors only bound it below, and the bound is SATISFIABLE for arbitrarily large `N` (e.g. flat
# profiles `|V(ζ)|^2 ≡ w` give `\tfrac1mΣ S^2 = (Nw)^2 ≥ N^2p^{4/m}` iff `w ≥ p^{2/m}`, true for every
# `w ≥ 16`). THEREFORE:**
# > **no second moment, no `k`-point floor, and no combination of them can bound `N` — they are
# > LOWER bounds on non-negative moments, consistent with any `N`. NEXT-2 (the second-moment cap) is
# > dead, and NEXT-1 CANNOT use the `k`-point hierarchy as its "constraint skeleton": those
# > constraints point the wrong way.**
# **Theorem 159 (WHY — the wall is angular, the tools are radial, [P]): the count `N` is capped only
# by an UPPER bound, and the exact quantity that is upper-bounded is the SIGNED trace `\mathrm{Tr}(η) =
# Σ_cσ_c` (Thm 73: `p(N+1) = 3^m + u\mathrm{Tr}(η)`), not any sum of magnitudes `|σ_c|^2`. The
# `k`-point floors live in the RADIAL factor (`|σ|`); the wall lives in the ANGULAR factor (the signs
# of `σ`) — the tensor split of `DEEP.md` §2, now shown to be the exact reason NEXT-1/2 fail: every
# proved tool is a radial lower bound, and radial lower bounds are provably blind to an angular upper
# cap. To cap `N = \#(𝔭∩\text{box})` one needs a genuinely upper-bound counting tool — the dual/theta
# (banked, `200` bits short) or short-vector control of `𝔭` (needs min weight `≳400`, only `16`
# proved) — or the signed-cancellation route itself. This is not a new obstruction; it is P2 and the
# radial/angular split, now proven to obstruct the specific NEXT-1/2 plan.**
#
# **BIT-GAIN 0.0000. A proved no-go that saves the program from a provably-insufficient route: the
# `k`-point hierarchy caps nothing, NEXT-2 is dead, and NEXT-1 is re-pointed from "assemble the floors"
# to "find an upper-bound tool" — with the separation lemma banked as the strongest true statement the
# magnitude side can make, and the reason (radial vs angular) made exact.**

*Round output. **[P]** proved, **[M]** measured (`experiments/sep_lemma.py`: the separation floor at
`u=32`). Executes NEXT-1/NEXT-2 of `ORCH_the_two_primes_and_the_next_step.md` and answers the
8-bit/4-orbit/`a^6` question (in the reply, and §0 below). No subagents used.*

---

## 0. Why 8 bits, 4 orbits, `a^6` (the anatomy of the ledger)

- **4-orbit:** the wall is `N ≤ 1023`; orbit quantization `u \mid N` (`u=256`) makes `N ∈
  \{0,256,512,768,1024,…\}`, so `N ≤ 1023 ⟺ N ≤ 768 =` **three orbits**, and the first violation is
  `N = 1024 =` a **fourth orbit**. A wall failure is the appearance of a 4-orbit coincidence.
- **8-bit ledger:** under the orbit-Poisson null (Thm 133), per-field failure `= λ^4/4! = 2^{-233.7}`
  (`λ = 3^m/up = 2^{-57.3}`); admissible flagship fields `= 2^{244.5}·2^{-19} = 2^{225.5}`; expected
  violators `= 2^{225.5-233.7} = 2^{-8.2}` — the wall clears its null by **8.2 bits**, paid entirely
  by the level-`≥20` occupancy `2^{-19}`.
- **`a^6`:** a 4-orbit event has `\binom42 = 6` pairs; in a cluster expansion its probability scales
  as `a^6` in the pair-correlation `a`, so violator counts `∝ a^6`, erased at `a = 2^{8.2/6} = 2.6`
  (Thm 134). This is why the pair correlation (measured `a≈0.16`, repulsion) is decisive — but only
  as one input to a 4th-order event.

## 1. Theorem 157 — the separation lemma **[P + M]**

For accidents `v ≠ v'`: `V - V' ∈ 𝔭` (both `V, V' ≡ 0 \bmod \mathfrak p`), nonzero, so
`p \mid \mathrm{Norm}(V-V')` and `\mathrm{Norm}(V-V') ≥ p`. By AM–GM over the `m` conjugates and the
Ramanujan–Parseval identity (`\tfrac1mΣ_ζ|V-V'|^2 = Σ_j(v_j-v'_j)^2 = \|v-v'\|_2^2`):

> **`\|v-v'\|_2^2 ≥ \mathrm{Norm}(V-V')^{2/m} ≥ p^{2/m}`** — the accident set is a code of minimum
> squared `ℓ^2`-distance `≥ p^{2/m}` (`=16` at the prize). **[M]** at `u=32`: floor `3.45–3.60`, min
> observed `5–6`, holds at all eight primes.

Clean, exact, new — and, as §2 shows, insufficient.

## 2. Theorem 158 — the no-go **[P]**

Write `S(ζ) := Σ_{v∈A}|V(ζ)|^2 ≥ 0`, the total accident profile. The `k`-point hierarchy expands as a
moment of `S`:

> `\tfrac1mΣ_ζ S(ζ)^k = Σ_{v_1,…,v_k∈A}\ \tfrac1mΣ_ζ∏_{i}|V_i(ζ)|^2 \;≥\; N^k\,p^{2k/m}`

(every one of the `N^k` tuples is `≥ p^{2k/m}` by Thm 144). **This is a lower bound growing like
`N^k`.** To upper-bound `N` from moment data one needs an *upper* bound on `Σ_ζ S^k`; the floors give
none, and the lower bound is **satisfiable for every `N`**: take all profiles flat, `|V(ζ)|^2 ≡ w`;
then `\tfrac1mΣ_ζ S^2 = (Nw)^2`, and `(Nw)^2 ≥ N^2p^{4/m} ⟺ w ≥ p^{2/m} = 16`, true for every
admissible weight. No contradiction arises at any `N`.

> **Corollary (dead route).** No second moment, no `k`-point floor, and no positive combination of
> them can bound `N`: they are lower bounds on non-negative moments, and lower bounds never cap a
> count. **NEXT-2 (the second-moment cap) is dead. NEXT-1 cannot use the `k`-point hierarchy as its
> "constraint skeleton"** — I proposed exactly that two rounds ago (`ORCH_the_proof_tree` Thm 144
> note, `ORCH_the_two_primes` NEXT-1), and it is wrong-signed. Owned.

## 3. Theorem 159 — why: radial floors cannot cap an angular count **[P]**

The quantity that IS bounded above by the wall is the **signed** trace `\mathrm{Tr}(η) = Σ_cσ_c`
(`σ_c = ∏_{j<m}(1+2\cosθ_{cj})`, real, of either sign), via `p(N+1) = 3^m + u\mathrm{Tr}(η)`
(Thm 73). Capping the count `N` is exactly capping this signed sum from above.

- The `k`-point floors constrain the **magnitudes** `|σ_c|^2` — the **radial** factor of the tensor
  split (`DEEP.md` §2).
- The wall constrains the **signs** — the **angular** factor.
- **A radial lower bound is blind to an angular upper cap.** This is the tensor split, now shown to be
  the *precise* reason NEXT-1/2 fail: the program's entire stock of exact inequalities (sparsity,
  polarized, `k`-point, flatness, separation) is radial and lower-bounded, while `N` is capped only
  through the signs.

> **What can cap `N = \#(𝔭 ∩ \{0,±1\}^m)`, correctly signed:**
> 1. **the dual/theta method** — `\#(𝔭∩K) ≤ Σ_{y∈𝔭^*}\hat{1_K}(y)`, an upper bound; banked and
>    priced `200` bits short (the sup-vs-RMS barrier in modular clothing, `ORCH_the_arsenal`);
> 2. **short-vector control of `𝔭`** — Minkowski's second theorem gives
>    `\#(𝔭∩\text{box}) ≤ ∏(1+2R/λ_i)`, but reaching `B` needs `λ_1 ≳ 36\sqrt m ≈ 400`, while the
>    sparsity floor proves only `λ_1 ≥ 4` (weight `≥16`); `396` short;
> 3. **the signed-cancellation route** — bound `Σ_cσ_c` by exploiting sign cancellation directly:
>    the program's oldest and hardest direction (`W(t)`, `F(z)`, the mean-square reduction), where
>    every attempt met the sup-vs-RMS / moment walls, which are now understood as the *same*
>    radial-vs-angular obstruction.

All three are hard; but the round's value is proving that the *easy-looking* route (assemble the
exact floors) is not merely unpromising — it is **provably incapable**, so the endgame must be one of
these three, and NEXT-1 is re-pointed at (1)/(2), NEXT-2 is retired.

## 4. The corrected endgame

The proof tree's (BULK)/(BOT) leaf — "count the ternary points of `𝔭`" — stands, but its *tool* is
corrected:

```
(BULK)/(BOT):  N = #(𝔭 ∩ ternary box) <= 1023
  |  crystallization (Thm 126): 𝔭 = (gamma), gamma ternary, weight >= 16
  |  separation (Thm 157): accidents pairwise ||.||^2 >= 16   [banked, insufficient alone]
  |
  X  NOT via k-point floors / second moment (Thm 158: wrong-signed, cap nothing)
  |
  +--> via dual/theta upper bound        [200 bits short, banked]
  +--> via short-vector count of 𝔭       [needs weight >~400, only 16 proved]
  +--> via signed cancellation of Tr(η)  [the angular route; the program's hard core]
```

The single most concrete next lemma that is *correctly signed*: **improve the sparsity floor from
`λ_1(𝔭) ≥ 4` toward the `λ_1 ≳ 400` that Minkowski's second theorem would need** — i.e. show accidents
have weight `≫ 16`, or that `𝔭` has few short vectors. This is the `w ≥ 16` → `w ≥ ?` push, now with
a sharp target (`400`) and a sharp payoff (it would close the count via Minkowski). The flatness round
(`ORCH_the_flatness_barrier`) proved `w ≥ 16` is Hadamard-sharp *in method*, so this needs a new,
non-Hadamard idea — but the target is now exact.

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 157 (separation `\|v-v'\|_2^2 ≥ p^{2/m}`); Thm 158 (the `k`-point/second-moment
floors are lower bounds and cannot cap `N`, with the flat-profile witness of consistency at all `N`);
Thm 159 (the cap is on the signed trace; radial floors are blind to it; the three correctly-signed
routes and their prices).

**Measured [M]:** the separation floor at `u=32` (min `5–6` vs floor `3.5`).

**Retired/owned:** NEXT-2 (second-moment cap) — dead by Thm 158; NEXT-1's "`k`-point skeleton"
framing — wrong-signed, my own proposal two rounds ago, corrected here. The floors are not a
constraint skeleton for an upper bound; they are lower bounds.

**Not claimed:** that the three surviving routes are close (theta 200 short, short-vector 396 short,
cancellation is the hard core); that the separation lemma helps the count (proven too weak for the
fat box); that `λ_1 ≳ 400` is attainable (it contradicts the measured min weight scaling unless the
prize regime differs — an open, sharp question).

**Method note.** Asked to prove, the round proved a no-go — the most useful thing available when a
route is actually dead. The `k`-point hierarchy looked like the natural engine for NEXT-1 because it
is exact and per-field; the analysis shows it is lower-bounded and therefore incapable of capping a
count, and the reason is the program's oldest structural fact — the wall is angular, the tools are
radial. That the two remaining counting routes (theta, short-vector) are each ~200–400 bits short,
and the third (cancellation) is the hard core, is the honest map of the endgame: the prize's last
lemma is a genuinely angular / upper-bound statement, and no assembly of the radial floors will
substitute for it. The separation lemma is the consolation — the sharpest true thing the magnitude
side can say — and the corrected target (`λ_1(𝔭) ≳ 400`, non-Hadamard) is the first correctly-signed
sub-goal the program has stated.
