# Target E's LO `≡` direction-(b)'s `δ_N` at `κ=3` — the two open cores are one object

*2026-07-20. Testing the conjecture (session idea 2) that the list-track's
"signed-root Littlewood–Offord" crux (`targetE_fold_LO_litcheck.md`) and the
fold-track's `δ_N` (`fold_moment_recursion.md` §14–16, `delta_N_vs_sweeps_10_11.md`)
are the same statement. **Outcome: CONFIRMED, exactly and non-coincidentally.
At `κ=3` the two counts are literally equal, atom-for-atom, verified across three
prize primes. The list track and the fold track were never attacking two
problems — the whole smooth-domain prize has a single analytic core, and
direction (b)'s `δ_N` machinery (FJLS/Halász reduction, unconditioned case
published, one conditioned additive-energy lemma) transfers to Target E
verbatim.** Scratch: `scratchpad/unify.py`.*

## The two objects

- **Target E LO** (`targetE_fold_LO_litcheck.md`): for `(A,B) ∈ μ_h³ × μ_h³` with
  `ΣA = ΣB`, count `(ε,δ) ∈ {±1}³ × {±1}³` with `Σ ε_i √A_i = Σ δ_j √B_j (mod p)`,
  beyond the antipodal diagonal. `√A_i ∈ μ_s = μ_{2^v}`, `h = s/2`.
- **`δ_N`** (`delta_N_vs_sweeps_10_11.md` §1): `S(c,c') = #{δ ∈ {±1}^{2κ} : Σ δ_j ρ_j = 0}`,
  `ρ = (rep(c_1),…,rep(c_κ), rep(c'_1),…,rep(c'_κ))`, averaged over
  `(c,c') ∈ μ_h^κ × μ_h^κ` with `Σ c = Σ c'`.

## Why they coincide at `κ=3` (forced, not coincidental)

Two identifications, both exact:

1. **Sign bijection.** `Σ ε_i √A_i = Σ δ_j √B_j` `⟺` `Σ ε_i √A_i − Σ δ_j √B_j = 0`,
   a signed sum of the `6` reps with signs `(ε_1,ε_2,ε_3,−δ_1,−δ_2,−δ_3)`. As `δ`
   ranges over `{±1}³`, so does `−δ`; so the `(ε,δ)`-count equals the count of
   **all `6` free signs on the reps summing to `0`** — which is `S(c,c')` with
   `κ=3`.
2. **Constraint identity.** `rep(c_i)² = c_i`, so `Σ c_i = Σ rep(c_i)²` and
   `Σ c'_i = Σ rep(c'_i)²`. Hence `δ_N`'s constraint `Σc = Σc'` is exactly Target
   E's `ΣA = ΣB` (equal sum of the **squares** of the atoms). Same atom set
   `{rep(c_i)} ⊂ μ_s`, same constraint.

So Target E's LO **is** `δ_N` at `κ=3`, with `A=c`, `B=c'`, `√A_i = rep(c_i)`.

## Numerical confirmation (exact equality)

`scratchpad/unify.py` computes both counts independently (Target E via the `(ε,δ)`
split; `δ_N` via all `2κ` free signs), shared rep dictionary:

| `p` | `s` | `h` | Target E LO | `δ_N` | constraint pairs | equal |
|---|---|---|---|---|---|---|
| 257 | 16 | 8 | 22480 | 22480 | 5120 | **✓** |
| 97 | 8 | 4 | 2528 | 2528 | 400 | **✓** |
| 193 | 16 | 8 | 22336 | 22336 | 5120 | **✓** |

The equality is definitional once unpacked; the check confirms both notes'
paraphrases denote the identical count (no off-by-one in the constraint or the
sign bijection).

## What transfers (the payoff)

The list track (`targetE_irreducible_core.md`) treated the LO bound `LO ≤ Cs^{-1}`
as **fully open**, proved only to `R_3 ≤ Cs^{11/3}` (a factor `s^{2/3}` loose).
The fold track has taken the *same object* much further:

1. **Reduction to one citable lemma** (`delta_N_vs_sweeps_10_11.md` §4). Via
   Ferber–Jain–Luh–Samotij (Halász over `𝔽_p`, JLMS **103** (2021), Thm 1.4),
   `δ_N ≤ o(1)` follows **provided** the *conditioned* signed additive energy
   `R_k(ρ)` of the atom vector is near its random value. The whole gap is one
   inequality.
2. **The unconditioned case is published** — `E⁺(μ_s)` near-annealed at `s ∼ √p`
   (Murphy–Rudnev–Shkredov–Shteinikov 2019; Heath-Brown–Konyagin 2000). **[FACT]**
3. **The only new question** is whether conditioning on `Σc = Σc'` inflates the
   additive energy — measured `δ_N^cond ≤ 0` at 10/10 points, `δ_N ≤ +0.095`
   across 13 `(n,p,κ)` points, negative in 12/13 (`fold_moment_recursion.md`
   §14.5). Lit status: `lit_sweep18_conditioned_R_k.md` **[NOT FOUND]** as a
   published lemma, route = Fourier + subgroup exp sums.

So the honest list-track status upgrades from "open, `s^{11/3}`" to **"reduces to
one conditioned additive-energy lemma, unconditioned case published, measured
favourable."** Same object, much smaller stated gap.

## Consistency with the Lean base (idea 1)

`Proxigap/ConverseBase.lean` (`vanishing_iff`, 0 sorry, standard axioms) is the
**char-0 baseline** of this LO: `Σ_{k<s} c_k ζ^k = 0 ⟺ c_k = c_{k+s/2}` for
`s = 2^v`. That is the exact coefficient characterization — stronger than "only
by pairing" — so over `ℂ` the LO matches are *exactly* the antipodal diagonal,
computable for any arity/multiplicity. The crux is therefore precisely the `δ_N`
shape: **exact baseline known, bound the mod-`p` residue.** Idea 1 and idea 2 are
the same reduction from two sides.

## The descent's "loss-free at the diagonal", stress-tested (idea's load-bearing claim)

`fold_moment_recursion.md` is the audit. What is **[THEOREM]**:

- the fold split `R_κ(w,μ_n) = Σ_{Sol} S(c,c')` is exact (verified 48/48);
- the `2^κ` normalization reproduces the diagonal exactly (`diag`-ratio `= 2^κ`),
  i.e. **"loss-free at the diagonal" is literally true, and proved.**

What is **[OPEN]**, and what the descent's tower-closure actually rests on:

- the *off-diagonal* content is `δ_N` — **the same object as Target E's LO**;
- per-rung slack `≤ 1.13` is **[MEASURED, envelope-robust]** (round 10), giving
  tower loss `n^{0.176}` — poly, inside (V)'s slack, but **not zero**;
- the max-based boundary suppression is **contingent on the classical open
  subgroup-sum problem** (§16.2, retracted-in-place); only the *average*-based
  route (needing `w=1` energy, §16.3) is live.

**Honest net on the descent.** "Loss-free at the diagonal" is a theorem and is
sound. But the descent gives no free lunch: it establishes that the tower's
*only* non-bookkeeping content is `δ_N`, which is Target E's LO. The tower does
not *close* — it *reduces* smooth-domain `w=Θ(n)` to `δ_N` holding per rung. And
because higher-`w` rungs are more overdetermined (more odd conditions ⟹ smaller
sign layer, the F2 mechanism), **`w=2` is the hardest/binding rung** — vindicating
"`w=2` is the base of the tower, not a slice," now with the mechanism: the tower's
sole loss *is* the base-case bottleneck.

## The fence (idea's consequence): relocated, not removed — and it flips the right way

`condensate` §5's fence ("`(K)` can't be settled by measurement because at
`w=Θ(s)` the condensate is O(1) / all gas") assumed `w=Θ(s)` must be attacked
directly. The descent contradicts that premise: **at `w=2` the object is not
degenerate and measurement IS informative** (this is why `δ_N` could be measured
at all — 13 points, favourable). So the fence's premise is genuinely wrong, and
§5 needs the rewrite the idea calls for.

But be precise about what replaces it. The `§12.3` barrier ("the informative
band needs `w=Θ(n)`, unreachable") is a barrier to **measurement**, not to
**proof**: the target — the conditioned additive-energy lemma — is
**parameter-uniform**, so proving it holds at *all* rungs including the
unreachable ones. The fence therefore does not vanish; it **relocates** from "the
base object is unmeasurable" to "the tower composition is unmeasurable" — and the
route around it is to make the target a uniform lemma (provable) rather than a
measured constant. The honest reading flips exactly as hoped: *measurement was
fenced out of the wrong regime*, and the proof obligation (conditioned additive
energy) does not care about `§12.3` at all.

## Idea 3 (the aggregate cancellation) — a targeted-sweep candidate

The tier-2 aggregate `Σ_{λ∈μ_n} G(η(1−λ²))` is a sum of Gauss periods along the
**shifted subgroup** `1 − μ_n`. This is the Konyagin–Shparlinski / Bourgain–Chang
"character sums over shifted subgroups" setting (`|Σ_{x∈H} χ(x+a)|`), which has
real literature (Karatsuba; Bourgain–Glibichuk–Konyagin; Shkredov–Shparlinski).
The needed `√`-cancellation may be **citable** rather than derived from scratch.
Worth a dedicated sweep before deriving — flagged, not done here.
**Caveat**: this is the *tier-2* / conditioned-`W` route, which the corpus
separated from the twist route (which has no tier-2); the aggregate-cancellation
target must be stated against the correct face.

## Status

| item | status |
|---|---|
| Target E LO `= δ_N(κ=3)`, exact | **[THEOREM/VERIFIED]** — 3 primes, atom-for-atom |
| the two identifications (sign bijection, `Σc=Σc'=ΣA=ΣB`) | **[THEOREM]** — forced |
| `δ_N` reduces to one conditioned additive-energy lemma (FJLS) | **[DERIV]** — `delta_N_vs_sweeps` §4 |
| unconditioned subgroup energy near-annealed | **[CITED]** — MRSS, HBK |
| conditioned energy not inflated | **[MEASURED]** ≤0 at 10/10; **[OPEN]** as theorem |
| char-0 baseline `vanishing_iff` | **[THEOREM, Lean]** — `ConverseBase.lean`, 0 sorry |
| fold split + `2^κ` diagonal-free ("loss-free at diagonal") | **[THEOREM]** — verified 48/48 |
| descent tower loss | **[MEASURED]** `n^{0.176}` (poly), off-diagonal `= δ_N` **[OPEN]** |
| `§5` fence premise (`w=Θ(s)` attacked directly) | **REFUTED** by the descent; fence relocates to composition |
| idea 3 (shifted-subgroup Gauss periods) citable | **[UNCHECKED]** — targeted sweep candidate |

## Net

The list track and the fold track have a **single** open core: the mod-`p`
vanishing count of signed sums of `2`-power roots of unity, over an exact char-0
(antipodal) baseline that is now Lean-checked — equivalently, one conditioned
subgroup additive-energy estimate whose unconditioned case is published and whose
conditioned case is measured favourable. Proving it closes Target E (`w=2` base)
and, via the loss-free-at-diagonal descent, the whole smooth-domain tower to
within poly. That is the sharpest, most unified, and most nearly-citable form of
the prize's analytic core the program has reached.
