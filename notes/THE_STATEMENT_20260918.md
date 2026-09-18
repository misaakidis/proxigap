# The statement — what the open problem is, in one page

*2026-09-18. A handover page for whoever takes the proof next. It says the open problem once, in
its most fundamental form; says why that statement is publishable on its own; says honestly what it
does and does not buy for the prize; and — the part that took a session to learn — says what shape a
proof cannot have. Read `notes/BRIEFING_FOR_A_NEW_AGENT_20260917.md` §0 first for the ten traps;
this page is the statement, not the landscape.*

---

## 1. The statement

> ### (K1) — the parametric form
> Let `G` be a finite abelian **`p`-group**, and let `T ⊆ G` with `|T| ≥ 3` be **fold-injective at
> `p`**: `x ↦ px` is injective on `T`, equivalently `T` is a partial section of `G → G/G[p]`.
> Then for every `0 < j < |T|` the level-`j` subset-sum count
> `M_j(u) = #\{X ⊆ T : |X| = j,\ ΣX = u\}` has **no nontrivial period**.

Banked at `PRIZE_PROOF_O026_20260902.md:3916-3921` §83(a). It is stated **without cyclotomy** — no
field, no valuation, no representation theory — and it is the right level of generality, because the
specialisation table is what makes it a theorem rather than an observation:

| `G` | behaviour | why |
|---|---|---|
| `ℤ/p`, `p` prime | **PROVED** | Chebotarev's minor theorem |
| any finite abelian `p`-group | no counterexample found, exhaustive in several groups | — |
| `ℤ/2^m` | **THE OPEN CASE** — this is `(K1)` | — |
| `G` of exponent `p` | **vacuous** — `G[p] = G`, so `|T| ≤ 1` | — |
| **not** a `p`-group | **FALSE** | `T = \{2,5,7,8,9,16\} ⊂ ℤ/20` is pair-free with `e_3 = 0` and contains **no coset at all** — §83(b)'s `(3,3)` Pell split |

**Two other dresses of the same statement**, all equivalent (`M.vanishing_equivalence_chain`):

**The elementary one — hand this to a combinatorialist.** `h = 2^k`; `T ⊂ ℤ/2h` with no two elements
differing by `h`; `0 < J < |T|`. Then

> `A_J^T(y) = Σ_{|S| = J} y^{σ(S)} \in ℕ[y]` is **not divisible by `y^h + 1`.`

No apparatus at all: a polynomial with non-negative integer coefficients, and a divisibility.

**The one-line one — this is the elegant form.** Fold-injectivity says `T` is *independent* in the
perfect matching `t ∼ t+h` on `ℤ/2h`. Vanishing says the graph on `J`-subsets joining `σ(S')= σ(S)+h`
*has* a perfect matching. So:

> ### **Independent below ⟹ unmatchable above.**

## 2. Why it is publishable on its own

**It is Chebotarev's theorem moved to prime-power order.** Chebotarev's minor theorem — every minor
of the DFT matrix of prime order is nonzero — is classical, with several proofs. At prime-power order
it is *false in general*, and true exactly under the section hypothesis. A theorem that says which
hypothesis replaces primality is a clean, self-contained contribution.

**It is the quantitative upgrade of Lam–Leung.** Lam–Leung at `p = 2` settles `v = ∞` completely: the
only relations among `2`-power roots of unity are antipodal, so `Σ N_c ζ^c = 0` iff `N_c = N_{c+h}`.
**Every finite threshold is open** — there is no combinatorial criterion for `v ≥ m` for *any* `m`.
A verified literature review (`40be5304`) found the exact question — an upper bound on the `2`-adic
valuation of a cyclotomic integer indexed by an **antipodal transversal** — is not in the literature,
and that the entire standard toolkit (Stickelberger, Ax–Katz, McEliece, Adolphson–Sperber, Newton
polygons) bounds valuations **from below**, the wrong direction.

**And it is one theorem covering both halves of this campaign**: `(K1)` is the `r = ∞` rung of
`v(e_j(T)) < r·h`, and Crystalline's depth statement was the `r = 3` rung. *(`[X]` The `r = 3` rung
is **false** — `notes/DEPTH2_IS_FALSE_20260917.md`. The ladder framing survives; the constant `3`
does not.)*

## 3. What it buys for the prize — the honest scope

> **`(K1)` is necessary and NOT sufficient. Proving it does not win the prize.**

`UP_LOCUS_REFUTED_20260915` §3(c), quoting `THE_OCTAVE_CHAIN` Finding 1: the gap form is derived only
for **cyclotomic** lines, and the safety half additionally needs **S1c, S1e, S2 (general lines —
unowned), S3, S4**. The generalisation that would have carried S1c and S2 at once — `(ZOS)`, from
`Q = 1` to all DFT minors — is **refuted** (`a150d92b`: a nonzero pair-free minor divisible by 8).

So the right expectation to set: **a proof of the statement in §1 is a publishable theorem and one
input to the prize.** The prize additionally needs the unowned general-lines input, and the `δ*`
determination is a separate count.

## 4. What a proof cannot be

This is the part that is expensive to rediscover. Each exclusion is proved or exhaustively measured,
and each is a corpus node.

| ruled out | why | node |
|---|---|---|
| **any domination / leading-term argument** | the record is set by **cancellation**, not domination: term levels are dyadic, every level below the top has even multiplicity and cancels, and the residue cancels the top too — so the value is not a term level at all | `K.padic.the_record_is_set_by_cancellation_not_domination` |
| **any repair by re-splitting** | complementation acts under **every** bipartition and its fixed index is never minimal, so the parity engine never fires at the surviving layer; an independent decomposition (one-point deletions) shows the same | `K.padic.the_parity_engine_cannot_fire_at_the_self_dual_layer` |
| **any conductor-agnostic import** | the condition is false at every conductor with an odd prime factor and true at `H = 8, 16`; a tool that cannot separate `H = 6` from `H = 8` cannot close it. Twelve screened, all failed | `K.cyclotomic.the_conductor_acceptance_test_screens_every_import` |
| **any clique / colouring / LP invariant** | the matching graph is a disjoint union of complete bipartite graphs, so all such invariants are constant | `K.graph.the_matching_graph_carries_no_clique_or_colouring_invariant` |
| **any positive-kernel certificate** | isolating kernels return the flat-measure value (positivity is free and empty), and the zero count is blind to the hypothesis | `K.cyclotomic.no_positive_kernel_can_certify_the_middle_record` |
| **any `\|·\|`-based or 2-adic instrument at the surviving layer** | the two records are conjugate up to a unit, so the ratio is a unit at `2` *and* at `∞` — those invariants cannot separate them at all | `K.cyclotomic.the_peel_moves_the_problem_onto_reflection_symmetry` |
| **Tao's uncertainty-principle route** | the principle is *not* restored on the fold-injective locus — half-combs (`\{0,2,4,6\} ⊂ ℤ/16`) are fold-injective and violate it | `K.combinatorics.safety_is_chebotarev_at_prime_power_order` (`precise`) |
| **Chevalley–Warning / Ax–Katz** | they bound the *number* of zeros and are silent on an affine system with an empty solution set | `NS1005` §7 `[X]` |

Positively: what is missing is a **tie-breaker that survives an `𝔽_2` residue field**. Over `𝔽_q`,
`q > 2`, a sum of equal-valuation terms generically does not cancel, and Frenkel's proof of Chebotarev
runs on exactly that genericity. At `q = 2` there is none.

## 5. What is live

1. **The `g`-expansion route** — its ceiling is *uniqueness of the minimum*, which holds on 99.1 % of
   layers, and the whole remaining gap is one sub-problem: compute `v(e_r(g))` for
   `g = \{1 − ζ^c\}`, whose factors have explicitly graded valuations. Two guesses are already
   refuted and recorded. `Q.valuation_of_e_r_of_g`.
2. **The energy gate** reduces the problem to **one layer** — `|T|` even at `J = |T|/2` — by an
   archimedean argument independent of everything 2-adic.
   `K.cyclotomic.the_energy_gate_closes_every_layer_but_one`.
3. **The tower** gives an exact closed-form depth law on the extremal wall family at nine conductors,
   with one measured input owed. `M.antipodal_tower_depth_law`, `Q.cascade_residue_lands_one_eighth_above`.
4. **`(T)` transversality** — §106(c)'s named gap: rank exhaustion makes the ladder's termination
   generic but not a theorem.

## Fence

§1's statement is **quoted** from §83(a), not composed here; its `p`-group row is measured, not
proved, and the `ℤ/20` row is one exact witness. §2's literature verdict is a review with an `as_of`
of 2026-09-16 and is perishable. §3's scope is quoted from `UP_LOCUS_REFUTED` §3(c). §4's exclusions
are each proved or exhaustively measured in the stated range and no further — they are obstructions
to the *named* method, not impossibility theorems. §5 is ranked by my judgement, not by measurement.
Nothing here proves `(K1)`; nothing here touches `δ*`.

**The prize is not proved.**
