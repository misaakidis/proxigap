# THE PRIZE — ROUND 144: the elementary-methods ledger — plurality moments are void at every order (a two-line lemma), and the involution-refined LP adds nothing (the domain bits live below all weight statistics)

**2026-08-16.** A brainstorm across elementary/elegant/generalized proof mechanisms for the two
residues, with each direction worked to a verdict, one small clean lemma, one built-and-tested
refinement, and one elegant reformulation.

> **A. LEMMA 144-B (why everything stops at Johnson — all orders at once).** Let `M` codewords of
> a distance-`d` code lie in one list at agreement `≥ τ`. The plurality function
> `plur(x) = max_v #{i : c_i(x) = v}` satisfies `Σ_x plur(x) ≥ τM` (each `c_i` contributes its
> agreements with `w`), while any `r` distinct codewords share values on `≤ n−d` coordinates, so
> `Σ_x C(plur(x), r) ≤ C(M,r)(n−d)`. Convexity gives `Σ_x C(plur,r) ≥ n·C(τM/n, r)`. For large
> `M` the two are contradictory iff `(τ/n)^r·n > n−d`, i.e. iff
> ### `τ > n·((n−d)/n)^{1/r}` — **weakest at `r = 2`, monotonically *more* void as `r` grows.**
> At `r = 2` this is exactly the Johnson radius. **So the entire unweighted collision-moment
> hierarchy — all orders `r` — is void above Johnson, and `r = 2` was always its best case.**
> At the prize (`τ = 131`, `n−d = 127`): `131²/256 = 67.0 < 127`, and `(131/256)^r·256` only
> shrinks. *Two-line proof; explains structurally why fifty years of pure combinatorics stops at
> Johnson: every collision-counting argument lives in this hierarchy.* (Its weighted completion is
> the R135 LP, which was measured to lose `(4/3)^n` — the hierarchy is not just void at the rung,
> it is quantitatively weak everywhere above Johnson.)

---

## 1. The pair-refined coset LP: built, solved, and a clean negative

R135's LP knows only the distance distribution; the first domain property beyond it is the
involution (R117: the only one that matters at the binding rungs). This round fed it to the LP
exactly: vectors classified per antipodal pair into types (0/1/2 nonzero coordinates), the code's
enumerator refined to pair-profiles `(n₀,n₁,n₂)`, positive-definiteness refined to the pair-group
`(𝔽_p²)^{n/2}` with the exact per-pair character kernel

| `τ′\τ` | 0 | 1 | 2 |
|---|---|---|---|
| 0 | 1 | `2(p−1)` | `(p−1)²` |
| 1 | 1 | `p−2` | `−(p−1)` |
| 2 | 1 | `−2` | `1` |

and profile-Krawtchouks by trivariate generating products. The LP bounds every coset of every
pair-symmetric distance-`d` code.

**Result (like-for-like at `p = 1153`; the script's printed comparator mixed in `p→∞` values —
corrected here):**

| `(n,t)` | plain LP at `p=1153` | pair-refined LP | gain |
|---|---|---|---|
| (16,3) | 78.008 | **78.008** | 0.000 bits |
| (16,4) | 26.003 | **26.003** | 0.000 bits |
| (32,3) | 3.89e8 | 9.10e7 | 2.1 bits (finite-`p` artifact recovery only) |

> **The involution, as weight-statistics, adds nothing.** The optimal dual solution never uses the
> profile refinement at small `n`, and at `n = 32` it recovers only finite-`p` slack. Combined
> with R135 (~100 bits needed from the domain) and R136 (2-adic purity of Vandermondes; the
> accidents live in Schur values): **the domain bits are not in any symmetry-refined weight
> enumerator — they are in the mod-`p` arithmetic of symmetric-function values, full stop.** Any
> successful all-words proof must manipulate algebraic identities, not refined statistics with
> positivity. This closes the "refine the LP" family of directions.

(The script's exact-certification repair loop is broken — its "certified" column is garbage; the
float optima are the meaningful values, cross-checked against R135's independently certified
plain-LP values where they coincide.)

## 2. The brainstorm ledger (each worked to a verdict)

| direction | idea | verdict |
|---|---|---|
| **A. de-randomize 143-A** | the bad set = prime divisors of explicit **shell resultants** `𝒩_m = ∏_{‖r‖²=m} N(β_r)` (each a canonical integer, μ₅₁₂-orbit-factored) | elegant reformulation: **the given-field residue ⟺ finitely many explicit non-divisibilities `p ∤ 𝒩_m`**; checkable for small `m` by lattice enumeration for a deployed prime, unreachable at the peak `m ≈ 92`. Kept as the cleanest statement of Gap 1. |
| **B. moment/plurality hierarchy** | all orders `r` | **void above Johnson at every `r`** — Lemma 144-B; `r=2` was always optimal |
| **C. tensoring/squaring** | map lists through `c ↦ c²` or `c_ic_j` | rate degrades to `255/256`; agreement lands far below the big code's distance; dead |
| **D. fold induction (all-words)** | R139's scheme | self-similar; boundary (half-pair) terms bypass the recursion; unchanged |
| **E. pair-refined LP** | §1 | **built, tested, negative with content** |
| **F. certify one field** | BKZ/enumeration for the deployed prime | certifies `λ₁` and small shells only; the theta needs shell counts to `m ≈ 126`, beyond enumeration; partial-verification path only |

## 3. Where this leaves the two residues

- **Given field**: cleanest form = the non-divisibility statement (A); provable forms = RSD
  (2.85 bits) or Open 140-A′ (`ρ_{0.707} ≤ 2^{63}`, gap 70.8). Nothing elementary reaches the
  frozen zone `[31,126]`; Theorem 143-A remains the strongest unconditional statement.
- **All words**: the space of *statistics-plus-positivity* proofs is now measured out (R135
  quantified, R144 closed the refinement family, 144-B closed the moment hierarchy at all
  orders). What remains as viable shapes: (i) algebraic-identity methods on the interpolation
  criterion itself (the `e_l(B)`/Schur arithmetic — R125's criterion is the entry point);
  (ii) the delta-profile lemma (R139 §6.3), which would collapse the tail functional to its first
  term and is a statement about *extremal* words only; (iii) the fold boundary lemma with an
  algebraic (not statistical) handle on half-pairs.

## 4. Fences

Lemma 144-B's proof is complete as stated (convexity + the `≤ n−d` common-agreement ceiling for
any `r ≥ 2` distinct codewords; the large-`M` asymptotic is where "void" is evaluated, and at the
prize's parameters the inequality fails numerically for every `r` at every `M`). §1's kernel and
generating construction are exact; the LP solutions are float (HiGHS) with row normalization;
the two `n=16` values coincide to 3 decimals with R135's certified plain values, which is the
strongest available cross-check; the broken certification loop is flagged, not used. §2.A's
resultant reformulation is a restatement of Step 3 of Theorem 143-A, not new mathematics. **No
bound on the prize moved this round; two families of candidate proofs are now closed with
measurements, which is the round's value. The prize is not proved.**
