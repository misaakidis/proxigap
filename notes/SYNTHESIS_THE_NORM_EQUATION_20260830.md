# SYNTHESIS — THE NORM EQUATION (S035–S038): the lattice-school arc

**2026-08-30, S lane.** Consolidates the four rounds of the approved plan "prove safety the
lattice-school way, then improve" (`notes/safety_plan.md`): S035 (Phase 0, the computed
backlog), S036 (Phase A, the Turyn setup), S037 (Phase A, the descent attempt), S038 (Phase B,
the improvement pass). Companion to `SYNTHESIS_THE_CARRY_CLASS` (S001–S015) and
`SYNTHESIS_THE_CONSUMED_HYPOTHESIS` (S016–S033). Everything below is link-indexed; statuses
are the house scale.

---

## 1. THE HEADLINE

> ### **The support hypothesis is now a norm equation.** Pair-freeness — the input the Turyn/Schmidt school's field descent cannot consume — is *equivalent* to the squarefreeness of the merge norm: split `g(z) = ∏(z − ζ^{t_i})` at the root merge as `g(z) = A(z²) + zB(z²)`; then `g(z)g(−z) = ±(A² − wB²) = ±ḡ(w)` (the fold polynomial is the norm form of the merge), and **(T) ⟺ `A² − wB²` squarefree ⟺ `Res(g(z), g(−z)) ≠ 0`** — with the resultant's `𝔮`-valuation pinned *exactly*: `v(Res) = mh + E`, `E = Σ_{i≠j} 2^{v₂(t_i−t_j)}` the ruler mass (S037). The school's missing input datum (`AĀ = n`) has a canonical substitute, and it is not an added hypothesis — it is (T) itself, restated.

Around it, the arc produced one small theorem of exactly the school's shape, one exact ledger,
one measured bridge candidate, and one honest null — and discharged the entire verification
backlog on the way in.

## 2. WHAT IS NOW PROVED OR VERIFIED

- **The backlog is clear (S035, `[M]`, zero failures).** Every owed assert of
  S023/S025/S026/S027/S031/S032/S033 and SAFETY §8.12–15, on the full censuses (4+40+656)
  plus ~3000 random states, one 8.4 s harness (`experiments/s035_asserts.py`). Three
  identities came back *sharper than banked*: the **digit lemma unconditional**
  (`A·b^{(d)} = K^{(d)} + s_d·c`, the boundary term = class digit × count parity, degenerating
  at `d = κ` to `K^{(κ)} = Q` — one-more-carry is the lemma running out of input bits; the
  parity syzygy `b^{(0)} ∈ ker A` becomes a theorem); the **turn anomaly unconditional**
  (`Q(S+1) = ρ₃(Q + col_{n−1} + β)`, `β = c|_{top-3 classes}` — §8.13's open ask closed); and
  **S033's `Φ` explicit** (all mirror cross terms in closed form; the pullback `t`-defect is
  0 **mod 4**; the pullback→mirror `D`-cross is identically 0; the assembled self-referential
  form `f·∂f ≡ Φ(πS)` machine-verified coefficient by coefficient).
- **The vocabulary is the school's (S036, `[T]`).** "Safety is TIV at the ramified prime"
  (S028) = "`t = 2` is self-conjugate mod `2^{κ+1}`" (Turyn 1965), automatic at 2-power
  conductor. The collision lattice is **orthogonal**: `𝔮^{2h} = (4) = 4ℤ^h` in the coefficient
  embedding of the SWIFFT/NTRU ring — kill-failure ⟺ `(M_s − M_{s+h})_s ∈ 4ℤ^h`, `λ₁ = 4`
  exact, every ideal-lattice invariant exact. Safety(3) is a pair-free-constrained SIS
  instance at modulus 4 whose answer must be a theorem (zero-entropy sampler).
- **The valuation ledger (S037 `[P/M]` → S038 `[M]` on all 700 members).**
  `v(g′(u_i)) = E_i = Σ_{j≠i} 2^{v₂(d_{ij})}` — the derivative at a configuration's own root
  carries the point's ruler mass; `v(disc g) = E`; `v(disc ḡ) = 2E` and `v(Res) = mh + E`,
  finite **iff** pair-free; pair-freeness caps every ruler term at `h/2`.
- **The shallow-point theorem (S037 `[P]`, verified S038).** On the mass sieve,
  `min_j[h·v₂(m−j) + v(e_j)] ≤ E_i` for every point (one ultrametric line), and the cap bites
  on the odd records: **a point with `E_i < h` forces `min_{j odd} v(e_j) ≤ E_i`.**
  Contrapositive: a whole-ladder criminal must be **ruler-deep at every point** — and hence
  clustered (S038 `[P]`): every point has a partner at `v₂(d) ≥ κ − ⌊log₂(m−1)⌋`; at mass 6,
  **≤ 3 residue classes mod `h/4`, each holding ≥ 2 points, at every conductor** — the first
  statement in the program where the ruler side of the support forces a record shallow.
- **`d((w^i)) = 2` for all `i ≤ 2^{κ−1}` (S038 `[T]`, two lines).** Hamming distance is blind
  to the lower half of the depth filtration — the quadratic verdict's external face, now a
  proof, not a citation.

## 3. WHAT WAS MEASURED AND WAITS FOR ITS THEOREM

- **The ruler–census bridge (S038, `[M]`, count level).** Members ruler-deep at every point:
  4/4, **24**/40, **240**/656 — exactly the `2⁰`-stratum sizes of the census growth
  factorization (`40 = 24·2⁰ + 4·2²`, `656 = 240·2⁰ + 104·2²`). If the member-by-member
  identity holds (owed), the ledger stratification (differences) and the decode-tree fiber
  structure (sums) are one stratification seen from two sides — the arc's most suggestive
  find.
- **Ladder measurements (S035).** `dim L_j` histograms per conductor (`(32,4): {0:80,
  1:576}` — the 80 fully-collapsed = the 16+64 deep-exiting members); kernel window
  `dim ker A ∈ [2,7]` with `{1⃗, b^{(0)}}` always inside; spine `fold^j(Q)` value sets
  recorded for the Kummer hunt.

## 4. WHAT DIED, AND WHAT WAS NULL

- **S035's own overreach (owned in-round):** "pullback `t` = `D_H(E₀)` exactly as integers" —
  435 failures; distinct-cell triples lift in fours; correct strength is **mod 4** (still
  sharper than S033's mod-2 claim). Nothing previously written fell; the round's harness
  caught the round's own draft.
- **Turyn's corollary degenerates at the ramified prime (S036, the arc's pivotal negative):**
  with one Galois-fixed prime, `v(AĀ) = 2v(A)` automatically — the corollary is true and
  useless; the school's real input was always the *known rational value* of `AĀ`. New fence:
  **no argument that only shuffles `e₃`'s own valuation can close the exit.** This is what
  forced the arc to the norm equation and the ledger.
- **The global realization route is null at mass 6 (S038, `[M]`).** In all 12 tested members
  the `e₃`-free truncation of `R` carries the min (`v(R|_{e₃→0}) ≤ mh+E`; zeroing `e₃` can
  even *lower* the valuation). The one-equation descent is too coarse at small mass — exit
  strata, if any, sit elsewhere; consistent with the consistency theorem's standing warning.

## 5. THE OPEN CORE, AS THE ARC LEAVES IT

Safety(3) is still exactly one statement; the arc re-addressed it, twice:

1. **The realization lemma (S037 §5, the missing theorem localized):** which monomials of
   `R(e₁,…,e_m) = Res(g, g(−z))` realize the exact value `mh + E`, as a function of the ruler
   profile — and on which strata realization *requires* `e₃`. Kill-failure forces the min into
   the `e₃`-free truncation; a stratum where that truncation sits deeper than `mh + E` is an
   exit stratum. Known: not at small mass (§4).
2. **The row-realization refinement (S038 §3, the sharper instrument):** the per-point rows
   `v(g′(u_i)) = E_i` carry `e₃` with unit coefficient on the sieve; a point whose row minimum
   only `j = 3` can realize forces `v(e₃) = E_i` pointwise — `m` constraints per member
   instead of one. Owed first: the measured realization profile on the censuses.

The two-sided squeeze now available: whole-ladder criminals are confined to the ruler-deep,
mod-`h/4`-clustered strata (§2) — the quarter-turn territory where the census families and
closed-family theorems already live; kill(3)-criminals are hunted by realization from the
norm-equation side. Both instruments consume (T); neither is an identity-rearrangement.

## 6. LEDGER OF DELIVERABLES

| item | where |
|---|---|
| plan (approved, executed in order) | `notes/safety_plan.md` |
| Phase 0 harness + note | `experiments/s035_asserts.py`, `notes/PRIZE_PROOF_S035_20260830.md` |
| Turyn setup + school stubs | `notes/PRIZE_PROOF_S036_20260830.md`, `refs/lit/turyn1965_schmidt1999_school_stubs.txt` |
| descent attempt + ledger smoke | `notes/PRIZE_PROOF_S037_20260830.md`, `experiments/s037_ledger_smoke.py` |
| improvement pass + census ledger | `notes/PRIZE_PROOF_S038_20260830.md`, `experiments/s038_ledger_census.py` |
| SAFETY.md | §1½ gains the vocabulary, ledger/merge-norm, and S038 blocks; §8.12–15 discharged; §8 header carries the S035 sweep |
| paper actions | Witt→digit renames (SAFETY, THE_PROTOCOL); `d((w^i)) = 2` proof; citations checked/added |

**Owed forward** (the next rounds' backlog): the 24/240 membership-level identity; the
row-realization profile; the complement equation as the factorization's coefficient shadow;
§8.14's derivation half (Lucas `L_j`, Kummer `fold^j(Q)`); the realization lemma itself.
**Parked (optional, low priority per plan):** the skeptical skim of ePrint 2026/1463/1479 and
vendored `rs-mca/` — unrefereed, likely AI-generated, never citable as support.

## 7. METHOD NOTES

The arc paid the house discipline forward and it paid back: S035's harness caught its own
draft's overreach before it was written anywhere; S037's valuation formulas were smoke-tested
*before* the note was written (the "every shortcut formula dies at its written pass" rule,
applied preemptively for once); S038 promoted the smoke to the censuses the same day. The
degeneration observation (S036) is the arc's best example of the standing lesson that
importing a tool means running it honestly — the school's flagship corollary evaporated on
contact with our prime, and saying so out loud is what pointed at the actual missing object.

**Safety(3) is not proved; the prize is not proved. The support hypothesis is a norm equation;
the missing theorem is a realization statement; both faces of the squeeze consume (T).**
