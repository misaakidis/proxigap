# THE DESCENT: `RS[μ_{2^{20}}, 2^{19}]` **is** the twisted `4096`-fold interleaving of
# `RS[μ_{256}, 128]` — exactly, by the substitution `g = x^{4096}`. That derives the coset
# construction from scratch (any `128` of the `256` cosets is an information set, so the family is
# "the extra zeros form a 129th coset"), puts `δ* = 1/2 − 1/256` at **both** scales with the same
# `4.82`-bit slack — and, honestly, does **not** make the problem self-equivalent, because the
# annealed floors differ by `52` bits. Plus: three natural attacks on the upper bound, eliminated
# with numbers.

*Attacking obligation (A). No bound is proved; what is produced is the exact algebraic structure
behind the construction, and the elimination of the three methods one would try first.
**[verify]** marks hand arithmetic.*

---

## 1. THE DESCENT THEOREM

Every `c` of degree `< k = 2^{19}` writes uniquely as `c(x) = Σ_{t<4096} x^t · c_t(g(x))`,
`g := x^{4096}`, `deg c_t < 128` — the top exponent is `4096·127 + 4095 = 524287 = k−1` and the
coefficient count is `128 × 4096 = k`. Since `g` maps `μ_{2^{20}}` onto `μ_{256}` with fibres the
`256` cosets of `H = μ_{4096}`, parametrising the `i`-th coset by `x = ζ^{i+256s}` and writing
`ω = ζ^{256}` (a primitive `4096`-th root) gives `c(ζ^{i+256s}) = Σ_t ω^{st}·[ζ^{it}c_t(y_i)]`:

> **`c|_{C_i}` is the length-`4096` inverse DFT of `(ζ^{it}c_t(y_i))_t`. Hence `e ∈ C` iff, for every
> frequency `t < 4096`, the length-`256` vector `v_t := (ζ^{−it}ê_i(t))_{i<256}` lies in
> `C' := RS[μ_{256}, 128]`.**
>
> **`RS[μ_{2^{20}}, 2^{19}]` is the `4096`-fold interleaving of `RS[μ_{256}, 128]`, twisted by
> `ζ^{−it}`** — same rate `½`, dimensions matching (`4096 × 128 = 524288`).

This is the corpus's "fold" apparatus, exact and in one line. It is why the fold frame keeps being
the right one.

## 2. The construction, derived rather than quoted

**Information-set lemma.** A nonzero codeword vanishing on `128` full cosets would have
`128 × 4096 = k` zeros with degree `< k` — impossible. **So any `128` of the `256` cosets form an
information set**, and for each `128`-subset `J` there is **exactly one** `e_J ∈ f + C` vanishing on
all of `J` (interpolate `f` on those `k` points; degree `< k` makes it unique).

Automatically `wt(e_J) ≤ 128 × 4096 = 524288`. The prize radius is `j = 520192 = 127 × 4096`, i.e.
`4096` less. So:

> **The list at `j = 520192` contains exactly those `e_J` carrying `4096` zeros beyond `J`, and the
> coset construction is the case where those extra zeros form one more full coset** — `e` vanishing
> on `129` cosets, nonzero on `127`, weight `≤ 127 × 4096 = j` exactly. The family is counted by the
> valid `129`-subsets, giving the banked `C(127,64) = 2^{123.18}`.

> **VERIFIED and REFINED at toy scale (`EXPT_the_two_sided_lp_collapses.md` §12b, §9).** The
> identification is **exact**: at `n=16, k=8, q=17, u=8, d=6` the staircase coset has `26` elements
> of weight `≤ d`, and **exactly `4`** have a zero set that is a union of full cosets — precisely the
> counted family, no more and no fewer. The descent's structural claims all pass (`300/300` on each
> of three tests; `0/6` information-set violations).
> **But `Λ_u` is a lower bound on `Λ`, not the value** — `22` of the `26` have scattered extra zeros.
> *Adjudication:* those `22` are the **annealed background**, not a failure of the construction. At
> that cell `annealed = |𝒞|·|B|/q^n = 17^8·(Σ_{w≤6}C(16,w)16^w)/17^{16} ≈ 19.9`, against the
> observed `26 − 4 = 22`. **[verify]** So `Λ ≈ construction + annealed` — a **confirmation of the
> master conjecture's shape at a testable cell**, and an argument that the `max` in
> `ORCH_the_analytic_skeleton.md` §3 should be a `+`. At the prize the two terms are `2^{123.17}` and
> `2^{−56.5}`, so the distinction costs nothing there and the construction is the entire list.
> **Separately:** the char-0 count `C(u/2−1,ρu/2)` is the wrong benchmark below `q ≈ 2^{u/2+1}`,
> where the pigeonhole term `C(u,ρu+1)/q` dominates. At the prize `u = 256` needs `q ≫ 2^{129}` and
> `q = 2^{256}` is comfortably past it, so **`C(127,64)` stands at the prize** — but no small-`n`
> experiment may compare against it.

Nothing about the construction is mysterious once the descent is written down.

## 3. Self-similar radius, but NOT a self-equivalent problem

At the small scale `n' = 256, k' = 128`, the induced radius is `j' = 127`, so

> **`δ = 127/256 = 1/2 − 1/256 = δ*` at both scales**, and the construction count `C(127,64)` and the
> slack to budget (`4.82` bits) are **identical** at both.

**But the problem does not descend.** The annealed floors differ:

| | `log₂ C(n,j)` | `q` | **annealed** | construction | budget |
|---|---|---|---|---|---|
| `n = 2^{20}` | `1048519.5` | `4096` | **`2^{−56.5}`** | `2^{123.18}` | `2^{128}` |
| `n' = 256` | `251.66` | `1` | **`2^{−4.34}`** | `2^{123.18}` | `2^{128}` |

**[verify]** The big instance sits `52` bits further below its annealed background than the small
one — with `q' = 1` there is only a single condition, so far more small-scale words are special.
**The descent carries the construction exactly and the difficulty not at all**, and I will not claim
a reduction of the prize to `n = 256`. What it does give is the exact origin of the family and the
`128`-coset free parametrisation of the coset.

## 4. Three attacks on the upper bound, eliminated with numbers

The obligation restated cleanly: **`Λ(C,δ,f) = #{e ∈ f + C : wt(e) ≤ j}`** — the maximum number of
low-weight vectors in a coset. Max-over-average is `2^{123.18}/2^{−56.5} = 2^{179.7}`, the corpus's
banked concentration statement; the budget permits `2^{184.5}`. **So the whole prize is: no coset
beats the coset construction by more than `4.82` bits.**

- **Second moment / Johnson.** With `γ = 0.50390625`, the pair inequality collapses to
  `|L|(γ² − ρ) ≤ 1 − ρ` and `γ² − ρ = −0.246 < 0` — the inequality is vacuous, **no bound at all**.
  Already known to fail; now located precisely as a sign change.
- **MacWilliams on the coset.** `A(f,z) = (|C|/q^n)Σ_{y∈C^⊥}χ(y·f)(1+(q−1)z)^{n−wt(y)}(1−z)^{wt(y)}`
  is exact, and `C^⊥` is MDS with minimum weight `k+1 = 524289` — promising. But taking absolute
  values discards every cancellation and sums `|C^⊥| = q^{524288}` terms; optimising `z` still leaves
  `log₂ ≈ 1.3 × 10^{8}`. **[verify]** **The character sum needs its cancellation, which is the whole
  difficulty** — the method restates the problem rather than solving it.
- **Combinatorial packing.** Distinct coset elements have zero sets meeting in `≤ k−1`, so every
  `k`-subset lies in at most one, giving `Λ ≤ C(n,k)/C(528384,4096) = 2^{1048565.7 − 34596} =
  2^{1013970}`. At coset level (every nonzero codeword is nonzero on `≥ 129` of the `256` cosets)
  the analogous bound is `C(256,128)/129 = 2^{244.7}`. **[verify]** Both astronomically weak.

> **All three are *shape* arguments — they use distances, weights, and set intersections. Every one
> of them is off by hundreds of thousands of bits, or gives nothing.** The constraint that actually
> binds at `2^{123.18}` is **algebraic** — which syndromes vanish — and the only machinery that has
> ever produced the right order of magnitude for this object is the corpus's fibre/relation
> architecture. That is now an argued conclusion rather than a working assumption.

## 5. Standing

**BIT-GAIN 0.0000.** No bound. One structure theorem, one derivation, three eliminations.

Owned this round: the **descent theorem** — `RS[μ_{2^{20}},2^{19}]` is the `ζ^{−it}`-twisted
`4096`-fold interleaving of `RS[μ_{256},128]`, with the per-coset DFT criterion; the
**information-set lemma** (no nonzero codeword vanishes on `128` full cosets, so each `128`-subset
carries exactly one coset element) and the consequent **derivation of the coset construction** as
"the extra `4096` zeros form a `129`th coset"; the **self-similar radius** `1/2 − 1/256` with equal
construction counts and slack at both scales, together with the **honest refusal to call it a
reduction** because the annealed floors differ by `52` bits; the restatement of the obligation as
*"no coset beats the construction by `4.82` bits"*; and the **elimination of second-moment,
MacWilliams-with-absolute-values, and combinatorial packing**, each with its failure quantified.

**Not claimed:** any upper bound; that the small-scale problem is equivalent; the `[verify]`
arithmetic, in particular §4's MacWilliams magnitude, which I computed roughly and which only needs
to be "astronomical" for the conclusion to stand.

**Queued for the experimentalist (its batch is live; not interrupted):** verify the descent
numerically at toy scale — check that `e ∈ C` iff every frequency vector lies in `C'`, and that the
coset construction's members are exactly the `e_J` whose extra zeros form a full coset. That is a
direct structural check of §1–§2 and cheap.
