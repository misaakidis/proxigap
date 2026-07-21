# Correctness review of the paper draft (`tex/`) against the corpus

*2026-07-21. Every mathematical assertion in `tex/main.tex` + `tex/sections/*.tex` checked against
what the notes/Lean actually establish. Report only — no edits made. Severity: **blocker** (claims
something the corpus has not established, or states it wrongly) / **should-fix** (misattribution,
mis-hedge, or imprecision that a careful reader would catch) / **minor** (wording, negligible-term
bookkeeping). Verified-correct items listed at the end so they are not re-litigated.*

---

## BLOCKERS

### B1. §22 (dense-zone theorem) — the proof outline overstates the rigor of the two-constraint Shkredov adaptation; the corpus does not back it, and one note contradicts it.

**Location.** `sections/22-dense-zone-theorem.tex`, proof outline of `thm:dense-zone`
(`R₃(μ_n)=(1+o(1))n^6/p²` for `p^{2/3+ε₀}<n<p^{3/4}`); echoed by `prop:annealed-anchor` (§12) and the
abstract ("we prove one unconditional instance").

**Problem.** The outline says the argument "follows the spectral treatment of Shkredov, adapted from
the single power-sum constraint to the two constraints defining `R₃`." Our own notes **disagree on
whether this adaptation works**:
- `annulus_R3_extension.md`, Verdict 2: the operator method "transfers **structurally** … the single
  missing ingredient is a uniform pointwise bound on `M₂`" — i.e. only the OSV input was open.
- `fetch_OSV_Shkredov_2003.md`, §3 (Shkredov transfer): "**Does not extend cleanly.** Prop 18 controls
  a single additive matching … the programme's `R₃` needs the joint diagonal system for exponents
  `(1,2)` … **a different argument**."

Neither note **writes out** the two-constraint operator bootstrap; the optimistic note calls it
"structural," the pessimistic note calls it "a different argument." The paper adopts the optimistic
reading and presents `thm:dense-zone` — the flagship unconditional result of Part II — as **proved**.
Additionally, the claim is the **sharp asymptotic** `(1+o(1))N₃`, not merely `R₃≪N₃`; the sharp
constant requires the operator bootstrap to yield an asymptotic (exactly the unverified step), and the
easy upper bounds (e.g. Mansfield–Mudgal Prop 1.2 gives `≪n^5/p`, which **exceeds** `N₃=n^6/p²` for
`n<p`) do **not** reach `(1+o(1))N₃`.

**Recommended fix.** Reconcile the two notes and then either (i) write out the two-constraint spectral
bootstrap rigorously (the paper currently only cites Shkredov + OSV and asserts the composition), or
(ii) downgrade: state it as a conditional/expected result, or claim only the upper bound `R₃≪N₃` if
that is what is actually rigorous. As written, the corpus does not establish the claimed unconditional
rigor. (The OSV input itself is fine — B-side `osv_missing_input_II.md` §5 verified uniformity in the
coefficients; the gap is the Shkredov side, not OSV.)

---

## SHOULD-FIX

### S1. Abstract + §01 — the averaged statement is presented as established but is only measured.

**Location.** `sections/00-abstract.tex` ("Averaged over the primes … the excess is of the order of
its random prediction … consequently `R₃=(1+o(1))D₃` on average"); `sections/01-introduction.tex`
(§Results, "The averaged statement").

**Problem.** The abstract states the critical-density averaged statement declaratively, as a result.
But it is **numerical/measured**: the only attempted proof (norm-GCD, `avg_over_p_gcd_attempt.md`) is
**circular** ("the RHS equals `φ(n)·Σ_p excess`"), and nothing else proves it. Only the *dense-range*
instance (`thm:dense-zone`, and even that is B1) is proved. §12 does hedge correctly ("consistent
with," "we do not reproduce the numerical data"), so the abstract is out of calibration with §12.

**Recommended fix.** Hedge the abstract/intro: "numerically, the excess is of its random order on
average" — reserve "we prove" for the dense-range instance.

### S2. §13 (spectral form) — the direction of Theorem 1 is stated backwards.

**Location.** `sections/13-self-averaging-conjecture.tex`, "the unrestricted second moment is not
near-diagonal at critical density, as **the diagonal slice already exceeds it** by a factor growing
with `n`."

**Problem.** Our Theorem 1 (`layer2_agent_report_2026-07-20.md` §1) says the **unrestricted** frame
potential `FP=Σ_{J,J'}|⟨C_J,C_{J'}⟩|²` **exceeds** the paired diagonal: `FP/diagonal ≥ c·d³/p → ∞` at
critical density. So "not near-diagonal" because **FP ≫ diagonal**, i.e. FP is too big. The sentence
as written ("the diagonal slice exceeds it [= the unrestricted second moment]") asserts the reverse.

**Recommended fix.** Reword: "…as the unrestricted second moment exceeds the diagonal by a factor
growing with `n`" (equivalently: the `t=t'` slice of `Σ_{t,t'}|k(t,t')|^6` alone already exceeds the
paired value it would need to match). Conclusion ("not near-diagonal," admissibility restriction
necessary) is correct; only the stated reason is reversed. Also: unmatched parenthesis in
"`$\sum_i j_i\equiv\sum_i j_i'$)`" (stray `)`).

### S3. §10 (cor:modp / thm:char0 discussion) — misattributes the *emptiness* of isolated torsion to Aliev–Smyth.

**Location.** `sections/10-system-and-decomposition.tex`, after `thm:char0`: "effective forms of that
principle~\cite{AlievSmyth2012} show there are **no isolated non-diagonal torsion solutions of any
order**, and the only positive-dimensional family … is present when `3∣n`."

**Problem.** Aliev–Smyth gives an **effective (astronomical) finiteness bound** on the number of
torsion cosets (`N_tor(6,2) ≤ 6^{187500}·2^{1912}`, `lit_sweep23_Laurent_GCD.md` §1.4), **not** the
statement that there are none. The *emptiness* of isolated torsion points for this specific `V`, and
the identification of the ζ₃-coset (present iff `3∣n`) as the only positive-dimensional family, is
**our exhaustive computation** (`thmL_N0_computation.md`: certified `N≤144` + Conway–Jones structural
cap). As written, the citation is credited with a conclusion it does not deliver.

**Recommended fix.** "an effective form guarantees finitely many torsion cosets \cite{AlievSmyth2012};
a direct computation (described in [note/appendix]) shows there are no isolated ones and that the only
positive-dimensional family requires `3∣n`, hence is absent for `n=2^v`."

### S4. §20 (fiber correspondence) — "pair count is `R₃` for `w=2`, `m` small" needs the identification `m=κ=3`.

**Location.** `sections/20-list-and-fiber.tex`: "for the first non-trivial parameters `w=2` and `m`
small, the pair count is `R₃(μ_n)`."

**Problem.** `R₃=R_{κ=3,w=2}` counts pairs of **3-element** tuples. The fiber pair count is the number
of pairs of **`m`-element** sets sharing `E_w`; this equals `R₃` only when the set size `m=3` (so that
tuple size `κ=m=3`), not for arbitrary "small `m`." The moment order `κ` (= number of entries) must be
identified with `m`; "`m` small" alone is imprecise and conflates set-size with moment-order.

**Recommended fix.** State "`w=2` and `m=3` (so `κ=m`), the pair count is exactly `R₃`," and note that
general `m` gives `R_{m,2}`; the passage to worst-case `m=Θ(n)` is the interleaving reduction of §20.3.

### S5. §13 — "Reduction to bounded order" is listed under "what is known unconditionally," but its per-rung boundary control is open.

**Location.** `sections/13-self-averaging-conjecture.tex`, §"What is known unconditionally," third
bullet ("Reduction to bounded order … `conj:SA` is the base case").

**Problem.** The interleaving/fold skeleton exists, but the reduction from `m=Θ(n)` to bounded order
is **not unconditional**: it needs the self-averaging phenomenon at **every** rung (not only the base)
**and** control of the per-rung boundary term — the `δ_N` / connected key inequality of
`foldEC_connected_calculus.md`, which is **open** (`res(n)=7E(n)+O(E/log p)` is the single open
residual). Listing "reduction to bounded order" flatly under *unconditional* overstates it.

**Recommended fix.** Move it out of "unconditional," or reword: "the interleaving structure *relates*
the worst-case problem to the bounded-order count at successive domain sizes; making this a reduction
requires self-averaging at every rung together with control of the per-rung boundary term, which is
open." (The paper's own §30 Discussion states this correctly — "requires … the analogous control at
the higher levels, which we have not established" — so §13 should match §30.)

### S6. §90 (appendix) — the "no unproved steps" claim does not hold for the §12 char-0-count item.

**Location.** `sections/90-lean-artifacts.tex`, opening ("All items below are complete, with no
unproved steps") + fourth bullet ("recurrences and closed forms used in §12 … the characteristic-zero
solution count, including the factorization of their common characteristic polynomial").

**Problem.** The char-0 count in Lean (`Char0Count.lean`) is proved only **conditionally**:
`E_closed_form_of_split` derives the closed form **given** a combinatorial split hypothesis `hsplit`,
which encodes the `Balanced`-set enumeration that is itself "far too large to `decide`" and is **not**
formalized. So this item is *not* "complete with no unproved steps." (The "characteristic polynomial
factorization" claim also needs checking against an actual Lean lemma — I did not find one.)

**Recommended fix.** Either drop the fourth bullet or state it accurately: "the closed form for the
char-0 count is verified in Lean *conditional on* the combinatorial split, which is checked
numerically." Note that items 1–3 (D₃, R₂, `diag-below-w`, `thm:char0` for 2-power, antipodal lemma)
**are** genuinely complete (see verified list) — only the fourth bullet overstates.

---

## MINOR

### M1. §11 (eq:interp) — dropped `+n^6/p²` term.
`sections/11-boundary.tex`, eq. (interp): `R₃ ≤ (2n²−n)·max_{≠0}|P|²` omits the `(0,0)` contribution
`n^6/p²`. The text says it is "separated … and negligible," but the displayed inequality is then not
literally exact. Write `R₃ ≤ n^6/p² + (2n²−n)max_{≠0}|P|²` or use `≲`. (Matches
`levelset_tail_attack.md` §1: `R₃ ≤ 6s²·max|P|²` there is the same interpolation.)

### M2. §23 — "whole usable range covered" vs. "from a moderate exponent."
`sections/23-consequences-and-field-design.tex`, §"Fields whose whole usable range is covered." The
unconditional range is `v∈((2/3)log₂p, v_max]`; domains with `v ≤ (2/3)log₂p` are **not** covered, yet
FRI folds through all domain sizes down to small. "Every domain a system would use lies in the
unconditional range" needs qualification (either "the large domains, from `(2/3)log₂p` up" — as the
body already says — or an argument that only the top-level evaluation domain matters for list size).
The three candidate primes and all criterion arithmetic are **correct** (verified below); only the
"whole range" phrasing overreaches.

### M3. §12 — soft/near-vacuous growth claim.
`sections/12-annealed-theorems.tex`: "the growth of `Ēᵥ` is single-exponential in `v`, consistent
with a rational generating function and inconsistent with any faster growth." Both `n²=4^v` and
`n³=8^v` are single-exponential, so "inconsistent with faster growth" rules out only super-exponential
behaviour (which nothing here threatens); the "rational generating function" is not established in the
corpus. Soften or drop.

### M4. §12 — "vanishes for a positive proportion of the admissible primes."
`sections/12-annealed-theorems.tex`. Measured proportion of critical primes with `Exc=0` is
**decreasing**: `9/12, 7/12, 3/12, 2/12` for `s=16,32,64,128` (`excess_exponent_scan.py`), plausibly
`→0`. Hedge: "for a substantial proportion of the admissible primes at accessible sizes."

### M5. §90 / thm:char0 — Lean scope is `n≥4`.
`CharZeroVacuity.char0_excess_vanishes` is stated for `ζ` of order `2^{v+2}` (i.e. `n≥4`), matching the
two applications of `vanishing_iff`. The paper states `thm:char0` for all `n=2^v`. Note `n≥4` (the
`n=2` case is trivial). Faithful otherwise: the appendix's "antipodal vanishing-sum lemma applied at
the two levels `ζ` and `ζ²`" **accurately** describes the two `ConverseBase.vanishing_iff` applications
(order `2^{v+2}` then, via `ζ²`, order `2^{v+1}`).

---

## VERIFIED CORRECT (do not re-litigate)

- **`D₃(n)=6n³−9n²+4n`** (`prop:D3`): paper's counting proof correct; **fully formalized** and general
  in `D3Assembly.D₃_closed_form` (0 `sorry`, no bound on `s`; `DiagonalCount`'s `decide`-for-`s≤4` is a
  redundant sanity check, and the "sorry" occurrences there are in comments, not tactics).
- **`R₂(μ_n)=2n²−n`**: correct; `DiagonalEnergy.card_momentPairs` (0 `sorry`).
- **Spectral identity** `R₃=p^{-2}Σ_{t,u}|P(t,u)|^6 = ` the pair count (`prop:spectral`): proof correct.
- **`prop:diag-below-w`** (`κ≤w ⟹ diagonal`, Newton/Vieta): correct; `PowerSumRigidity`.
- **`thm:char0` conclusion** (`A=B` as multisets for 2-power `n`): correct; backed by
  `CharZeroVacuity.char0_excess_vanishes` (0 `sorry`, standard 3 axioms) — the abstract's "no
  non-diagonal solution lifts to characteristic zero" is accurate. The proof-sketch mechanism
  (antipodal decomposition at `ζ`, then the squared relation at `ζ²` forcing the antipodal `η` to be
  `±1`) is morally faithful; the one terse step ("balancing … forces unmatched entries to zero") is the
  compressed form of the Lean argument and is acceptable as a sketch.
- **`N₃=n^6/p²` dominates `D₃` iff `n>p^{2/3}`** (§12, §22): correct (`n^6/p²>6n³ ⟺ n≳p^{2/3}`).
- **OSV threshold `p^{3/7+ε}`, uniform in coefficients** (§22): correct (`osv_missing_input_II.md` §5).
- **`prop:no-crossing`** (§22): correct — below `p^{2/3}`, `D₃≫N₃` so `R₃=(1+o(1))N₃` is false; the
  excess bound needs `max|P|≪√n` (exponent `≥1/4`), and OSV gives a smaller power (`η₂=1/54<1/4`,
  `osv_missing_input_II.md` §1b). Well stated.
- **Criterion `v>(2/3)log₂p`** and **all §23 field arithmetic** (verified numerically):
  BabyBear `15·2^{27}+1` (prime; 2-part `2^{27}`; `(2/3)log₂p≈20.6`, unconditional `v∈(20.6,27]`);
  Goldilocks `2^{64}-2^{32}+1` (prime; 2-part `2^{32}=(1/2)log₂p`, so *no* domain unconditional — least
  favourable ✓); candidates `3·2^{30}+1`, `9·2^{33}+1`, `3·2^{36}+1` **all prime**, with unconditional
  ranges `v∈(21.1,30], (24.1,33], (25.1,36]` respectively. All correct.
- **§21 (capacity map)**: Johnson `1-√ρ`, capacity `1-ρ`, KKH failure at `1-ρ-Θ(1/log n)`, and the
  list-size vs correlated-agreement separation — all consistent with the corpus
  (`layer2_discussion_log` §3, `core_object.md` §A5).

---

## Summary

One blocker (B1: the dense-zone proof outline claims rigor the corpus has not established, with an
internal note contradicting it). Six should-fixes, all about **calibration** — the *mathematics* the
paper proves elementarily (D₃, R₂, spectral identity, char-0 rigidity, no-crossing) is correct and
Lean-backed; the divergences are (a) the averaged statement stated as proved rather than measured
(S1), (b) a reversed inequality direction (S2), (c) a misattributed citation (S3), (d) an imprecise
`m`-vs-`κ` identification (S4), (e) an open reduction listed as unconditional (S5), (f) an
over-broad "no unproved steps" appendix claim (S6). Five minor wording/bookkeeping items. The field
arithmetic and the elementary/char-0 core are sound.
