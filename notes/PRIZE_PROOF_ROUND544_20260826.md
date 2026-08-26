# PRIZE ROUND 544 — the offset-1 window is **forced-pinned** (the pay branch is empty); the free strata are **mixtures** at interior offsets; the horizon corner measures **totally rigid** — vanishing = descending

**2026-08-26. Horizon route (R483–R524 direction), resuming from
`notes/HANDOFF_THE_HORIZON_ROUTE_20260826.md`.** This round is the requested mechanism review of
`THE_PROOF.md` (§5 below), and it begins with a structural fact the review surfaced: the document's
telescope (§§4–7) is derived at the offset-1 window, where the antichain makes it **trivial** — the
pin-or-pay dichotomy has an empty pay branch there, and every open mechanism lives at **interior**
windows. Verification: `experiments/r544_offset1_forcing_and_odd_middle.py` (all blocks pass;
`n = 16` exhaustive, `n = 32` all pair-free `m ≤ 8`).

---

## 1. The offset-1 window is forced-pinned `[P; M exhaustive n = 16]`

**The lemma is one line, multiset-safe.** Any element of `ker(ℤ[x]/(x^n−1) ↠ ℤ[ζ_n]) = (x^h+1)`
with nonnegative coefficients is a nonnegative combination of antipodal pairs `x^c(x^h+1)` (its
coefficients satisfy `d_c = d_{c+h}`, and those are the combination). So for any configuration,
**`e_1(T) = 0 ⟺ T is pair-closed`** — no pair-free part survives, with or without multiplicity.
`[M]` 0 violations in 65,536.

**Iterating up the gap.** The rung-`a` window at offset 1 (`e_1 = ⋯ = e_{a−1} = 0`, cert
`e_a ≠ 0`): `e_1 = 0` pins level 0 (pairs of `μ_n` ↔ points of `μ_h`, bijectively — no
multiplicity is ever created); `e_2(T) = ±e_1(T_1) = 0` pins level 1; odd and non-`2^c` indices
inside the gap vanish automatically on the lift; after `s = ⌈\log_2 a⌉` pins `T` is a full
`2^s`-lift and `e_a(T) = 0` **automatically unless `2^s ∣ a`**. Hence:

> ### At offset 1, witnesses exist **only at rungs `a = 2^s`**; they are exactly the full lifts of `T_s ⊆ μ_{n/2^s}` with `e_1(T_s) ≠ 0`; the census is the pure staircase, with **zero dust**. Odd rungs are **empty**. Carries never appear: **the pay branch of §6's dichotomy is empty at offset 1** — pinning is forced, not chosen, and the slack law has no offset-1 domain.

`[M]` `n = 16`, all rungs pooled over all masses: rung 2 = **240** (= `#\{T_1 ⊆ μ_8 : e_1 ≠ 0\}`),
rung 3 = **0**, rung 4 = **12** (= `#\{T_2 ⊆ μ_4 : e_1 ≠ 0\}`), rung 5 = **0**, rung 6 = **0** —
predicted exactly, including the emptiness of rung 6 (`6` is even but not a 2-power).

**Four consequences.**

- **The answer rung is interior-only.** `a^* = 2^{s^*−1}+1` is **odd** — the offset-1 window
  cannot realize it at all. The attack (R524's two monomials, R523's spread numeral) does sit at an
  interior window, as it must. *The entire answer point is a statement about interior pencils.*
- **R527's retraction explained structurally.** The coordinate (offset-1) section is not just
  "not always maximal" — at odd rungs it is **empty** while interior pencils are populated: it is
  **anti-extremal** exactly where the answer sits. No route through "interior ≤ coordinate" was
  ever available; the section-free target (option B) was forced.
- **B138 sharpened at offset 1**: "pinned at every level ⟺ coset union" — at offset 1 the left
  side is *forced*; the free branch of the decomposition is interior-only.
- **R504 re-read**: its `j = 1`-type pencils are pure pinned families (rung-4 `j = 1`: family
  56 = the forced lifts, nothing else), and every `u ≥ 1` stratum in its tables sits at a deep
  pencil. The measured "quantization threshold" (exact from rung 4; `×2.8` boundary at rung 3's
  deep pencil) is a law about the **interior-window fold — which is derived nowhere**: `THE_PROOF`
  §§4–7 derive only offset 1.

## 2. The free strata are mixtures `[M]`

`n = 16`, interior rung-2-style window with carry (`e_2 = 0`, `e_1 ≠ 0`, pair-free part `u ≥ 1`):
populated, with `(m, u)` profile `{(4,2): 48, (5,1): 48, (8,2): 64, (9,1): 48, (9,3): 32,
(12,2): 16, (13,1): 16}` — carries of **both parities** (the `u ≡ a (2)` law is offset-1-specific).
The pairs are load-bearing: the pair part's contribution cancels against the pair-free part's.
**A carry can only hide behind pairs** — because of §3, it cannot vanish on its own.

## 3. The horizon corner: vanishing = descending `[P criterion; M to the fence]`

**The criterion** `[P]`. Let `N_j : ℤ/n → ℤ_{≥0}` count `j`-subsets of `U`'s addresses by their
sum. Since `e_j(U) = Σ_A ζ^{\mathrm{sum}(A)}` and the kernel is `(x^h+1)`:

> ### `e_j(U) = 0 ⟺ N_j(c) = N_j(c+h)` for every `c` — the `j`-th subset-sum distribution is **antipode-invariant**.

In fold terms: `∏_u(1 + z\,x^u)` mod `x^n−1` splits into the folded component (mod `x^h−1`) and
the value component (mod `x^h+1 = Φ_n`); `e_j(U) = 0` says the `j`-slice lies entirely in the
folded component. **What vanishes is what descends.** Pair-freeness is exactly the `j = 1`
statement's failure.

**The Lucas kill** `[P]`: `Σ_c N_j(c) = \binom mj`; invariance forces it even. So `\binom mj` odd
⟹ `e_j ≠ 0` — the alive/`𝔮`-unit law re-derived in distribution form, no valuations needed.

**The matching mechanism.** Invariance = a perfect matching on the `j`-subset sums, each matched
pair differing by `h` (orientation is free: `h ≡ −h` mod `n`). A matched pair whose sets share all
but one element forces an antipodal pair in `U` — instant kill `[P]`. So only
small-intersection matchings survive, and each imposes a **linear system mod `2^k`** on the
addresses. **`(m,j) = (4,2)` proved at every 2-power `n`** `[P]`: sharing kills all but the
complement matching `\{ab{↔}cd,\ ac{↔}bd,\ ad{↔}bc\}`; subtracting two of its equations gives
`2(b−c) ≡ 0`, i.e. `b ≡ c` or `b ≡ c+h` — kill.

**Measured** `[M]`: `n = 16` exhaustive (all pair-free, `m ≤ 8`) and `n = 32` all pair-free
`m ≤ 8` (5,459,452 configurations): **no `e_j(U) = 0` at all, `j = 2,…,5`** — and by the
palindrome (`e_{m−j} = e_m σ_{−1}(e_j)`, `e_m` a unit) this covers **every** `1 ≤ j ≤ m−1` at
even `m`, and `m = 5,7` reduce likewise (`e_3 = e_5σ_{−1}(e_2)` at `m=5`, so `(5,3) ⟺ (5,2)`;
`m = 7` is fully alive by Lucas — `\binom 7j` all odd).

> ### The measured form is **stronger than the banked conjecture**: not just odd `j` — *no elementary symmetric function of a pair-free configuration vanishes* at these scales. The remaining open cells at `m ≤ 8` are exactly `(5,2)` (Petersen-graph matchings) and `(6,3)`, `(8,2),(8,3),(8,4)` (Kneser `K(6,3)`, `K(8,j)` with intersection-`≤ j−2` pairings).

**Fence.** The matching systems gain unknowns-per-equation as `m` grows; solvability at large mass
is **not** excluded — the all-`j` form may fail out of measured range, and `n ≤ 32` sits under
B137's calibration fence. The **odd-`j` form is what safety needs** (the telescope's terminal
conditions are odd — §6 of `THE_PROOF`: the odd half is consumed at each level, the even half
descends). The strong form is the right conjecture to *attack*, because its criterion is uniform.

## 4. What this does to the handoff's open list

1. **The seam** — unchanged, still the destination.
2. **The `t ≥ 2` carry tax** — unchanged, with sharpened context: its entire domain is
   interior-offset mixtures (§2); at offset 1 there is nothing to tax.
3. **The horizon corner** — mechanism now *named*: antipodal matchings of subset-sum
   distributions = shared-element kills + linear systems mod `2^k`. Next concrete step: solve the
   `(5,2)` and `(6,3)` systems symbolically, as `(4,2)` was solved. **No counting anywhere in
   this** — it is linear algebra over `ℤ/2^k` on the address simplex.
4. **Re-derive the staircase** — **REFRAMED**: at offset 1 there is no slack law and no dust —
   the staircase is exact and proved (§1). The slack law's real domain is the interior-window
   telescope, where it should be derived once, correctly (`σ′ = σ/2 − t`), as part of item M0
   below — not patched in `THE_PROOF` §7 as if offset-1 needed it.

## 5. The review of `THE_PROOF.md` — the mechanism map

Status of each step through this route's lens (`[✓]` mechanism understood, `[◐]` partially,
`[✗]` open):

| step | mechanism | status |
|---|---|---|
| §2¾ bridge | census **is** the error (rank algebra, every pair) | ✓ |
| §3 chart | `𝔮`-ultrametric, antichain, signs cost `h` | ✓ |
| §4 normal form | lie = gapped locator — **but written at offset 1 only**; the operative window sits at pencil offset `j` (B6, R504) | ◐ |
| §5 fold rank | one determinant, rigidity at every rung | ✓ |
| §6 pin-or-pay | at offset 1: pay branch **empty** (§1 — stronger than the dichotomy); at interior offsets: **not derived** | ◐ |
| §7 slack law | wrong rate (`σ/2 − u` vs `σ/2 − t`) **and** wrong domain (offset 1 needs none) | ✗ → M0 |
| §8 gate | Lucas/alive laws — identities, fine | ✓ |
| §9 base census | `3^{N/2}` exact, ternary coordinates | ✓ |
| §9 staircase | exact and dust-free at offset 1 (§1); at interior offsets rests on R504's **measured** law | ◐ |
| §11 item 3 | safety's uniform bound = the interior-window census | ✗ → M0–M3 |

**The mechanisms still to be understood — the honest list, in this route's terms:**

- **M0 · The interior-window fold** *(subsumes the slack-law redo)*. Derive the descent equation
  for a window at offset `j` — the analogue of §6's `A ≡ B(z²)^{−1} \bmod z^a` — from the
  two-band convolution, and from it R504's quantization law (exact from rung 4, boundary at
  rung 3). The pieces exist on this route: the move law (B144), the palindrome and its
  fold-stability (B146(i,iv)), the centre map and drift (B146(v,vi)). *This is where every
  carry, every slack payment, and the whole answer point live.*
- **M1 · The horizon corner's rigidity** — now with its mechanism named (§3): antipodal
  matchings / linear systems mod `2^k`. Open cells `(5,2)`, `(6,3)`, `(8,2..4)`, then general.
  Everything the interior telescope does not kill terminates here.
- **M2 · The carry tax as a census bound** — `t ≥ 2` costs `φ(n_b)/2` permanently (drift
  identity); convert dimension-at-every-level into a bound on the mixture strata's values. The
  one counting-shaped question item 15 permits, because it is a **dimension** count.
- **M3 · The seam** — the transport sheet and the `h`-shifted attribution sheet composing
  without loss (R499 §4/§5). B146(vi) is its centre-coordinate case; the ball-structure case is
  owed.
- **Fenced, not this route's**: the mod-`p` residue (dirty side), ★ at the named prime, menu
  bookkeeping. The route owns the char-0 census; the prize's final form remains the dichotomy
  unless the named-prime lattice question is separately closed.

Dependency order: **M0 → M2 → M3**, with **M1 independent** (and the only one that is a bare
identity about pair-free configurations). M0 is mechanical-first; M1 is where the new criterion
gives immediate traction.

## 6. Corrections and fences

- **A prediction of mine was wrong before measuring**: I expected pair-free configurations with
  vanishing *even* `e_j` ("interior freedom") — there are **none** at `n ≤ 32, m ≤ 8`. The
  freedom I predicted exists only in mixtures (§2). The corrected picture: *a carry can never
  vanish alone; it can only hide behind pairs.*
- §1's lemma and iteration are proved in general; the census identities are exhaustive at
  `n = 16` only. §3's criterion and Lucas kill are proved in general; `(4,2)` is proved at every
  2-power `n`; all other emptiness is measured to the stated fence.
- This round is consistent with R504/R512/R517's tables — it *re-reads* them (their strata live
  at deep pencils), it does not correct them. B136's dichotomy is not contradicted: its pay
  branch is simply empty in the one chart where `THE_PROOF` derived it.

**The prize is not proved.**

## 7. Next

Two live moves, in order: **(a)** solve the `(5,2)` and `(6,3)` matching systems symbolically
(M1 — the smallest open cells, pure linear algebra mod `2^k`); **(b)** write the interior-window
descent equation (M0) with R541–R543's machinery, then re-derive the staircase exponent on its
true domain. The carry-tax dimension count (M2) follows M0.
