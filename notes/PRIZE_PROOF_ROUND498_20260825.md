# PRIZE ROUND 498 — odd δ was a shadow: the common-factor identity, the u-chart, and one mechanism for every parity in the program

**2026-08-25. Analytical only.** The question: *why are odd `δ` special, if at all?* Answer: they
are not. The odd/even split is an artifact of the node-count coordinates; at the leaf level every
difference is `±1`, and there is a generalized identity — two trivial lines — that replaces the
four-branch induction with **one object and one law**, and explains every parity phenomenon in the
program as a single mechanism: *the residue field forgets signs, and remembering a sign costs
exactly `h` digits.*

---

## 1. The generalized identity `[P — two trivial lines]`

For any two `m`-subsets, factor out the common part (`A = T∖T′`, `B = T′∖T`, disjoint, `|A| = |B| = w`):

> ### `V_T − V_{T′} = V_{T∩T′}·\big(V_A − V_B\big)`.

And write the difference in the **`u`-chart** — the basis `u = X − 1`, i.e. the shifted roots
`s_x := x − 1` (`v(s_x) = 2^{v_2(\mathrm{pos})}` — the shells): since
`V_A = ∏\big((X−1) − s_a\big) = Σ_k(−1)^k e_k(s_A)\,u^{\,w−k}`:

> ### `V_A − V_B = Σ_k (−1)^k\,\big[e_k(s_A) − e_k(s_B)\big]\,u^{\,w−k}` — the difference of two commitments **is** the moment-difference vector of the shifted roots, displayed on the `u`-digit line.

The readout `[X^d]` is the **binomial transform** of the `u`-coefficients (`X = 1+u`,
unitriangular Pascal matrix), so one readout = one valuated linear combination of the
`Δe_k := e_k(s_A) − e_k(s_B)`, with weights `e_j(s_{T∩T′})` of known shell valuations.

## 2. Why "odd" appeared, and what it really is `[P]`

- **At the leaves there are no even `δ`**: `A` and `B` are disjoint, every leaf difference is
  `±1`. The even-`δ` branch of R497 was the node-count aggregation of `±1`'s cancelling in pairs —
  a coordinate artifact.
- **Mod 2 the signs vanish**: `Δe_1 = Σ_As − Σ_Bs ≡ Σ_{A∪B}s \pmod 2` — the first digit sees only
  the **union** `A∪B` (size `2w`, always even), and its depth is computed by the exact recursion
  (B97) with coset extremals (B96). *Parity phenomena are the `𝔽_2` shadow of the union.*
- **The `A/B` attribution is the sign layer**: which side a leaf is on is a sign, `−1 ≡ 1 \pmod
  {𝔮^h}` but not deeper (`v(2) = h`), so **attribution writes exactly `h` digits below the union's
  structure**. This is the sign stage, the count digits' `h`-ladder, and the `2Δ`-invisibility —
  every two-scale phenomenon in the program — as one statement:

> ### the residue field forgets signs; remembering one costs `h` digits. (`v(−1−1) = h`.)

- **And the Lucas bits are the change of basis**: `\mathrm{bit}_0 = \binom{m−1}d` and the Pascal
  column `\binom{m−1−t}{d−1}` are — of course — **entries of the unitriangular binomial transform**
  between the `X`-basis (where the protocol reads) and the `u`-chart (where the digits live). An
  "alive readout" is a readout whose transform row meets the `u`-leading term oddly. The bits were
  never a separate mechanism; they are the matrix.

## 3. The simplified chain

R497's four branches collapse to:

> **(1)** the common-factor identity + the `u`-chart expansion `[P — §1]`;
> **(2)** the **moment-difference law**: the vector `(Δe_k)_k` cannot be uniformly deep — its depth
> profile is governed by the trie of the union `A∪B` (first digit: the exact recursion, coset
> extremals) with attribution `h`-deep; ties/coincidences are coset-structured and re-book to the
> fold's strata `[P at k = 1 — it *is* the depth–weight law; general `k` via the move calculus:
> `Δe_k` telescopes over a transposition chain as `Σ(s_a − s_b)e_{k−1}(\cdot)` — B33's move
> identity is the tool; route]`;
> **(3)** the readout inherits separation through the unitriangular transform, modulo the explicit
> valuated weights (the old "delays" = the transform's parity pattern) `[P — bookkeeping of §1's
> combination]`.

No stages, no node coordinates, no per-stage bit families, no odd/even case split: **one identity,
one law, one transform.** The telescope (R497 branch 4) is the sub-case "the union is
cell-structured"; the masking branch is "the union's depth is extremal"; both are the same coset
statement inside the law.

## 4. What this reorganizes

- The engine's entire staged apparatus (R487–R492) becomes the *computational form* of §1's
  identity — correct, verified, and now derivable from two lines plus the transform. The paper can
  present §1–§3 first and cite the staged machinery as the algorithmic/verified realization.
- **P1 (delay ledger)** becomes: the parity pattern of one Pascal matrix — already closed-form.
- **P2 (the quantitative base)** becomes: the **moment-difference law at general `k`** — a single
  statement about two disjoint sets, in one chart, with the move calculus as the route. This is
  now the only mathematical item, and it is the kind of statement (an identity-driven depth law)
  the program has repeatedly proved.
- The failure groupoid (R497) is unchanged — grain × strata — but its generators now sit inside
  one equation instead of an induction.

## 5. Owed

1. **The moment-difference law, general `k`** (P2's final form): run the move calculus on `Δe_k`
   over a transposition chain aligned with the union's trie; the expected statement — *the depth
   profile of `(Δe_k)` is the union's trie profile, shifted `h` per attribution digit, with coset
   extremals* — with `k = 1` proved and the recursion supplying each step.
2. Restate the unique-decoding theorem (B99) through §1–§3 (a shorter proof of the same theorem).
3. P3 write-outs; capstone v2 now opens with the identity and the chart.

## Fences

§1 is proved (two lines). §2's assertions are proved where marked (`k = 1`; the `h`-cost of signs;
the transform reading of the bits is an identification, immediate from `X = 1+u`). §3's step (2)
at general `k` is a **route**, not a theorem — it is the surviving mathematical item, renamed from
P2 into a single equation's law. **The prize is not proved.**
