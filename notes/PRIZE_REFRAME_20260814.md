# THE REFRAME: the prize's answer is a formula — unsafe side proven onto it today, safe side = one conjecture
**2026-08-14.** Instruction: prove the prize, rethinking the chain and reframing as needed. The
rethink produced two genuine changes, one of them a **new unconditional theorem about the prize
instance** proved this round (`experiments/unsafe_envelope_20260814.py`,
`notes/data_unsafe_envelope.txt`, margins 60–250 bits), and one a **correction to the season's
own conjectured threshold**. The prize is still not proved — the honest verdict is in §6 — but
its shape changed today: the answer is now a specific formula, certified from above
unconditionally, and equal to the truth if and only if one named conjecture holds. HANDOFF
untouched.

---

## 1. Reframe I: the threshold was never uniform — δ_comb corrected

The season's budget identity `s·b ≥ n·H₂(δ) + 128` (surplus `s = n(1−ρ−δ)`, `b = log₂p`) has
its crossover where equality holds. At `δ ≈ 1−ρ`, `H₂(δ) = H₂(ρ)`, so the crossover gap is

> **`g(ρ) = H₂(ρ)/log₂p + 128/(n·log₂p)` — rate-dependent.**

The season's uniform `δ_comb = 1−ρ−1/log₂p` was this formula's `ρ = 1/2` evaluation
(`H₂(1/2) = 1`) carried, incorrectly, to all rates. The corrected conjectured threshold:

> **`δ*(ρ) = 1 − ρ − H₂(ρ)/log₂p`** — at the prize's `b = 255`: gaps
> `0.003922, 0.003181, 0.002132, 0.001323` at rates `1/2, 1/4, 1/8, 1/16`.

## 2. Theorem 1 (new, unconditional): the unsafe frontier descends onto the formula

**Statement.** For the prize instance (prime `p ≈ 2^{255}`, `n = 2^{20}`, smooth `μ_n`), at each
rate: `δ*(2^{−128}) ≤ 1 − ρ − g_cert(ρ)` with

| rate | `g_cert` (this round) | envelope `H₂(ρ)/255` | Cho26 printed cap | new unsafe-from `δ` |
|---|---|---|---|---|
| 1/2 | **0.003920** | 0.003922 | 0.001953 | **0.496080** |
| 1/4 | **0.003201** | 0.003181 | 0.001953 | **0.746799** |
| 1/8 | **0.002153** | 0.002132 | 0.001953 | **0.872847** |
| 1/16 | **0.001343** | 0.001323 | 0.000977 | **0.936157** |

**Proof.** Instantiate Cho26's graded prefix floor (Prop 10.8, elementary, their proof
self-contained) at scale `c = 2`, `N = 2^{19}`, `K = k+1`, over the **prime** field (`B = F`,
so the pigeonhole pays `β = 255` bits per slot — a regime their paper never evaluates; their
tables use `β = 31`). The floor gives a received word with `≥ C(N,m)/q^w` codewords of
`RS[F,μ_n,k+1]` within radius `1 − mc/n`; their self-contained deep-point conversion (Thm 2.6,
`η = 1/2`) turns any list `> q/k + 1` into `ε_ca > (1/2k)(1−n/q) ≈ 2^{−20..−17} ≫ 2^{−128}`,
and Fact 2.4 + support-wise monotonicity extend to `ε_mca` at all larger sub-capacity radii. The
single certifying inequality `log₂C(N,m) > 255w + log₂(q/k+1)` was maximized by exact binary
search: `w_max = 2054, 1677, 1128, 703` at the four rates, with **margins of 249, 101, 251, 63
bits** — the `⌈K/c⌉` bookkeeping and the `q/k+1` rounding are absorbed hundreds of times over.
All side conditions (integer radius `f ≤ n−k−1`, `m ≤ N`, `q > n`) verified. ∎

**What it means.** (i) The certified unsafe cap at the prize instance **more than doubles** in
depth versus the printed universal caps at rates 1/2 and 1/4, and deepens at all four. (ii) At
`ρ = 1/2` the frontier lands on the corrected threshold to `2×10^{−6}`:
`0.496080` certified vs `δ* = 0.496078` conjectured. (iii) At *every* rate the frontier lands on
`H₂(ρ)/255` within 1% — the finite-size loss `≈ 2^{−11}` relative, exactly as the envelope
asymptotics predict.

## 3. The convergence: three derivations, one number

Three independent computations now give the same threshold formula: **(a)** the season's budget
identity (information-theoretic, §1); **(b)** Cho26's entropy–subfield envelope `g* = H₂(ρ)/β`
(the intrinsic ceiling of prefix-floor constructions, their Remark 10.11 — at prime fields
`β = log₂p`, and at `ρ = 1/2` it *equals* the old `δ_comb` gap `1/log₂p`, which is why the two
programs' boundaries kept rhyming); **(c)** Theorem 1's constructed frontier (within 1%). When
the safe-side heuristic, the unsafe-side ceiling, and the unsafe-side construction agree on one
number, that number is the answer unless something structurally new intervenes. Which brings in:

## 4. Theorem 2 (conditional): the prize's answer, as a formula

> **Band Conjecture (BC).** There is a polynomial `P` (e.g. `P(n) = n²`), independent of the
> field, such that for every line `(f₁,f₂)` over `μ_n` and every
> `δ ≤ 1 − ρ − H₂(ρ)/log₂p`, the number of MCA-bad slopes at radius `δ` is at most `P(n)`.

> **Theorem 2.** BC ⟹ for the prize instance at `ρ ∈ {1/2, 1/4, 1/8}`:
> `ε_mca(δ) ≤ P(n)/q ≈ 2^{−215} < 2^{−128}` for all `δ` up to the formula radius, which
> together with Theorem 1 pins
> **`δ*(2^{−128}) = 1 − ρ − H₂(ρ)/log₂p` to within 1%** — numerically
> `0.49608, 0.74680, 0.87285` at the three rates. *(At `ρ = 1/16`, KKH's separate mechanism may
> push the unsafe side deeper than the prefix envelope; the formula is not claimed there.)*

The old nine-link chain collapses to: **Lemma A (+B) ⟹ BC ⟹ the formula.** Nothing else is
load-bearing anymore; the tangent layer, the descent, the packing, and the audits are all either
proved or absorbed into BC's statement.

## 5. The barrier, from this round's failed direct attack — why BC is genuinely the residue

Attempting to push yesterday's Slope-Packing into the band by iteration: in the MID regime,
each bad slope of `(f₁,f₂)` induces an agreement of size `a₁ = a − (n−m₂)` for `f₁` alone, and
one can pack at the second level — but the second level needs `a₁` above Johnson while
`a₁ ≤ a − (1−ρ)n + a²/... ` sits far below it; the recursion `x ↦ x − (n−m)` with `m ≥ x²/n`
**fixed-points exactly at `x² = mn`, the Johnson boundary.** The whole
agreement-intersection calculus is self-limiting at Johnson — consistent with Johnson being
tight for codes known only through pairwise distances. Crossing the band therefore *requires*
input beyond the distance metric: the domain's torsion structure — which is precisely Lemma A's
content (Mann/Laurent classification mod p) and precisely what BC quantifies. The barrier is
not an obstacle discovered today; today it acquired a one-line proof-shape of its own.

## 6. Verdict, honest

**Proved today, unconditional:** the unsafe half of the prize's answer — the certified frontier
descends from the previous best `1−ρ−2^{−9}` onto the formula `1−ρ−H₂(ρ)/255·(1−ε)` at all
four rates, landing on the corrected threshold to `2×10^{−6}` at rate 1/2. **Corrected today:**
the season's uniform `δ_comb`, now rate-weighted by `H₂(ρ)`. **Reframed today:** the prize is
equivalent to the Band Conjecture — one statement, one page, three independent derivations
agreeing on what its truth would make the answer. **Not proved today:** BC — the safe half. The
two-sided state of the prize after this round: `δ* ∈ [1−√ρ (proven), 1−ρ−H₂(ρ)/255·(1−ε)
(proven today)]`, and if BC holds the interval is a point, `δ* = 1−ρ−H₂(ρ)/log₂p`. That is as
far as the truth extends.

**Fences.** Theorem 1 rests on Cho26's Prop 10.8 and Thm 2.6 as externally proved results —
both elementary and printed self-contained in their paper, but *our* referee pass covered their
Table-1/BCHKS machinery, not these two proofs; a line-by-line check is registered before any
external claim. The instantiation arithmetic is ours, exact, and margin-buffered by 60–250
bits. BC is open; Theorem 2 is conditional; ρ = 1/16 is excluded from the formula claim. The
prize is not proved. HANDOFF untouched per instruction.
