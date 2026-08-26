# PRIZE ROUND 548 — the descent's algebra **closes without the rank lemma**; the terminal spectrum derived: everything still open in char 0 lives at **conductor 256, mass ≤ 128** — the same arena as the TIV

**2026-08-27. Horizon route, symbolic. The elegant adjustment.** The open "rank lemma"
(maximal column rank of the interleaved band — only `u ≤ 3` proved) is **retired from the critical
path**: the free branch has a two-line row-rank proof, and copy + Bezout-pinch + row-rank —
all priced by the one determinant, all valid in every characteristic except 2 — are everything
the telescope needs. Working the consequence through the tower then pins down *exactly which*
horizon-corner cells the census consults, and they collapse to the same finite arena as the TIV.
Symbolic check of the degree bookkeeping (all cases, both parities, `u ≤ 8`): scratchpad
`r548_rowrank.py` — no hypothesis-satisfying case fails.

---

## 1. The free-branch row-rank theorem `[P — two lines]`

Window functionals `φ^e_κ(B) = [y^κ](A_eB)` (`κ ∈ W_e`, `|W_e| = ℓ_e`) and
`φ^o_κ(B) = [y^κ](A_oB)` (`κ ∈ W_o`, `|W_o| = ℓ_o`), on interior coefficient ranges.

> ### **If `ℓ_e ≤ d_o` and `ℓ_o ≤ d_e`** (`d_• = \deg A_•`) **the `a−1` functionals are linearly independent — over the fraction field and modulo every odd `𝔭`.**

*Proof.* A vanishing combination with generating polynomials `C, D` (`\deg C < ℓ_e`,
`\deg D < ℓ_o`) gives the Laurent identity `A_e(1/z)C(z) + A_o(1/z)D(z) = 0`, i.e.
`A_e^{*}C = −z^{δ}A_o^{*}D` for the reversals, which are degree-honest (`A_e(0) = 1`;
`A_o(0) = −e_1(U) ≠ 0` by the antichain; `A_o^{*}(0)` = top coefficient = unit). Coprimality of
the reversals (= pair-freeness, `Res` up to a unit monomial) forces `A_o^{*} ∣ C` with
`\deg C < d_o`, so `C = D = 0`. Modulo `𝔭 ∤ 2`: multiply by the Bezout pair; `Res` is invertible
(B150(i–ii)). ∎

The hypothesis holds throughout the free branch `u ≥ a` — at the parity edge (`u = a`, `a` even)
one of the two `j`-parities satisfies it and the other misses by one, resolved by which parity
the longer half-window lands on (checked exhaustively `u ≤ 8`, both parities: every
hypothesis-satisfying case has full rank).

## 2. The load-bearing descent is now complete `[P]`

| branch | statement | proof | characteristic |
|---|---|---|---|
| `u = 0` | copy: gap `⌈(a−1)/2⌉`, cert transported by a unit | direct | all `≠ 2` |
| `0 < u < a` | pinch: descendant gap `≥ ⌈(a−u)/2⌉` on the Bezout range | B150(iii) | all `≠ 2` |
| `u ≥ a` | free: exactly `a−1` independent conditions | §1 | all `≠ 2` |

All three clauses are priced by the **single determinant** `Res(A_e,A_o) = ±∏(t_i+t_j)`
(2-power norm). **The over-pinch (full column rank) is demoted to a true-but-optional
refinement** — it sharpens the `0 < u < a` gap from `⌈(a−u)/2⌉` to `⌈(a−1)/2⌉+⌊u/2⌋` where it
holds, but the telescope's upper bounds are safety-sound with the Bezout gap alone (dropping
conditions only enlarges a census). **M0's algebra is closed**; what remains of M0 is
bookkeeping: the boundary/value form and the assembly.

## 3. The terminal spectrum — where the telescope actually deposits `[P skeleton]`

Run the completed descent down the tower. Every stratum ends at one of:

- a **corner** (`σ = 0`): coset/torsor — counted exactly (banked);
- a **horizon-corner cell**: at some level `b` the remainder is pair-free with a residual
  window — a cell `(N_b, m_b, \text{window length } a_b − 1)` with `N_b = n/2^b`,
  `m_b ≤ N_b/2` (pair-free), `a_b = ⌈a/2^b⌉`, window inside `[1, m_b]`.

Two structural facts about the spectrum. **Shallow cells are massively overdetermined** —
window length `≈ a/2^b` simultaneous vanishings, and the gate (Lucas) prunes them: a long run of
even binomials already forces heavy `2`-alignment of `m_b`. **Deep cells are the load-bearing
ones**, and the deepest sit at `b = s^* − 1`, where the rung has fallen to 2 — a **single
vanishing** `e_j(U) = 0`:

> ### At the answer point (`n = 2^{20}`, `A = 128`, `s^* = 13`): the least-determined terminal cells are **pair-free `U ⊂ μ_{256}`, mass ≤ 128, one vanishing** — conductor `n/2^{s^*−1} ≈ 2A/c`, the *same* collapse scale as ★/TIV (conductor `2A/H = 256`, rank 128), for the same reason: **the budget sets the dimension.**

So the two remaining hard objects live in **one finite arena**:

| object | side | statement at conductor 256 |
|---|---|---|
| terminal cells | char 0, safety | no pair-free `U`, `m ≤ 128`, has `e_j(U) = 0` (single interior index) |
| TIV | mod `p`, dichotomy | no census difference vector vanishes at the order-256 point |

They are not the same statement — one is exact vanishing of pair-free symmetric functions, the
other modular vanishing of ternary vectors — but they are the char-0 and mod-`p` faces of the
same injectivity (`R499`'s ball count), at the same conductor, with the same rank/mass bound.
**M1's required scope is now finite-conductor, not unbounded-mass**: total rigidity is proved
through mass 7 (B148) and measured through mass 8 at `n = 64` (B149); what the prize needs is
the cells at conductor ≤ 256 — plus the pruned shallow tower, each level more overdetermined.

## 4. The adjusted open list

1. **Horizon-corner rigidity at conductor ≤ 256** — the real remaining char-0 mathematics
   (replaces "M1 at all masses"; the syzygy calculus decides cells but enumeration doesn't
   scale — a structural theorem or a smarter certificate is needed).
2. **The value/boundary form + assembly** — bookkeeping on the completed descent (which values
   each stratum contributes; the staircase with the Bezout accounting).
3. **TIV at the named prime** — quarantined, per-prime, unchanged (B150).

Retired this round: the rank lemma (critical-path), unbounded-mass M1.

## 5. Fences

§1 is proved as stated (interior windows; boundary windows are the value layer by design).
§2's optionality claim rests on the safety-soundness of dropping conditions in upper bounds —
correct for the census direction; the attack/two-sidedness direction uses the exact pinned chain,
not these bounds. §3 is the skeleton of the assembly, not the assembly: the level-by-level
bookkeeping (masses, offsets, Lucas pruning of shallow cells, and the value transport through
carry levels) is item 2 and is **not yet written**; the conductor-256 identification of the
deepest cells is exact arithmetic (`s^* = 13` at the menu row), and the spectrum's shape holds
at every rate with `s^*(ρ)` shifting the conductor by the banked `a^*(ρ)` bookkeeping.
**The prize is not proved.**

## 6. Next

**(a)** Conductor-256 rigidity: attack the single-vanishing cells with the strongest available
combination — the antipode-matching criterion + the Newton/Galois telescope (`(e_1)`
`σ_k`-stability with unit cofactors) + the `𝔮`-digit stream, now on a *fixed finite* ring;
**(b)** write the assembly on §2's table; **(c)** the value form (torsor transport through
carries).
