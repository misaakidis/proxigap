# Attempting `δ_N^cond ≤ 0` by characters: where it fails, and the sharper target

*2026-07-20. `fold_moment_recursion.md` §18.4 names the next step: prove
`δ_N^cond ≤ 0` via squares-vs-linear decoupling. **I did not prove it.** The
attempt does two useful things: it derives an **exact** Fourier identity for the
conditioned quantity (verified 4/4), and it shows the identity computes the wrong
object — the diagonal carries **89–100%** of it. That re-derives §17.3's
"the character route is circular" from a new direction, and sharpens the target.*

---

## 1. The exact Fourier identity

With `ρ = (r_1..r_κ, r'_1..r'_κ)`, `r_i = rep(c_i)` from the transversal
`R = {ζ^j : j < h}`, the sign-layer count is

    S(ρ) = #{δ ∈ {±1}^{2κ} : ∑_j δ_j ρ_j = 0}
         = (4^κ/p) ∑_{u ∈ 𝔽_p} ∏_{j=1}^{2κ} cos(2π u ρ_j / p),

the `u = 0` term giving the annealed `4^κ/p`. Writing the even system
`∑r_i² = ∑r'^2_i` with an additive character in `v`, and setting

    A(u,v) = E_{r∈R}[cos(2πur/p)·e_p(v r²)],     B(v) = A(0,v) = E_r[e_p(v r²)],

the primed factors contribute `conj(A(u,v))` (cos is real), so

> **`∑_{Sol} S = h^{2κ}·(4^κ/p²)·∑_u ∑_v |A(u,v)|^{2κ}`,
> `|Sol| = h^{2κ}·(1/p)·∑_v |B(v)|^{2κ}`.**

This is the squares-vs-linear decoupling in exact form: `v` couples to `r²`, `u`
to `r`, and they meet only inside `A`.

**Verified exactly, 4/4** (`experiments/delta_N_diagonal_split.py`): `∑_{Sol}S`
`= 496 / 23776 / 22336 / 212096` at `(p,n,κ) = (97,16,2), (97,16,3), (193,16,3),
(193,32,3)`, matching the character prediction to the digit; `|Sol|` likewise.
The free-side specialisation also reproduces `E[S | free]` exactly
(`0.26953` measured vs `(4^κ/p)(1+X_free) = 0.2695`).

## 2. Why it does not give `δ_N^cond`

`δ_N^cond` is defined on **non-diagonal** solutions. The identity computes the
Sol **total**, and:

| `p` | `n` | `κ` | `∑_{Sol}S` | **diag / total** | non-diag `S` |
|---|---|---|---|---|---|
| 97 | 16 | 2 | 496 | **1.000000** | 0 |
| 97 | 16 | 3 | 23776 | 0.939435 | 1440 |
| 193 | 16 | 3 | 22336 | **1.000000** | 0 |
| 193 | 32 | 3 | 212096 | 0.889559 | 23424 |

> **The diagonal carries 89–100% of the character-computable total.**

So my first estimate — that the conditioned average exceeds the free one by a
factor `≈ p` — was *correct about the total* and irrelevant to the question. At
`(97,16,2)` the formula gives `E[S|Sol] = 2.95` against a non-diagonal truth of
`0`.

**This is §17.3's verdict, reproduced from a different direction, and localised.**
The failure is not "characters say nothing" but the sharper *"characters say the
total, and the total is the diagonal."*

## 3. The sharper target

`∑_{diag}S` is **also** character-computable: for `c'` a permutation of `c` the
signed-sum distribution is unchanged, so it reduces to
`#{(c,δ) : ∑δ_i r_i = 0, δ ∈ {0,±2}^κ}` — a Littlewood–Offord count over the same
atoms with a ternary alphabet. Hence

> `∑_{Sol,nd} S = ∑_{Sol}S − ∑_{diag}S` is an **exact difference of two explicit
> exponential-sum expressions**, and `δ_N^cond ≤ 0` is the inequality
> `(∑_{Sol}S − ∑_{diag}S)/|Sol_nd| ≤ E[S|free]`.

That is a sharper statement of the open problem than "prove `δ_N^cond ≤ 0`". It
is *not* obviously circular — both sides are closed forms — but it requires the
difference of two near-equal quantities to relative precision **6–11%**, which is
finer than character bounds usually deliver. That is the honest reason the route
stalls, and it is consistent with §17's verdict without merely restating it.

## 4. Vacuity — and a correction to my own warning

Two of the four points **I** computed have non-diagonal `S = 0`: at
`(p,n,κ) = (97,16,2)` and `(193,16,3)` no off-diagonal even-solution admits *any*
sign completion, so `δ_N^cond = −1` holds vacuously.

> **CORRECTED 2026-07-20.** I originally wrote that this makes the corpus's
> evidence base suspect — *"the phenomenon is more widespread than that one
> row."* **That is wrong, and it is the same error I made three times today:**
> a correct fact about *my* parameters reported as a fact about *theirs*.
>
> My vacuous points are at **κ = 2, 3**. `fold_moment_recursion.md` §21.2's seven
> exactly-enumerated points are all at **κ = 4, 5**, and every one publishes a
> nonzero off-diagonal count — `off-diag pairs` from `1.8·10⁵` to `1.1·10¹⁰`,
> `E[S|off]` from `0.335` to `10.42`. **All seven are informative.**
> Moreover `experiments/delta_N_exact.py` already computes and reports
> `off_pairs` and `off_S` (lines 79–91) — the vacuity discriminator was in their
> script before I suggested adding it.

**What survives.** Vacuity in this quantity is a **low-κ** phenomenon: the
off-diagonal solution set is too sparse at `κ = 2,3` to admit completions, and
becomes populated by `κ = 4`. That is worth knowing when choosing parameters —
a cheap `κ = 2` run of this measurement tests nothing — but it does not touch
§21's conclusion.

---

*Reproduction:* `experiments/delta_N_char_attempt.py` (exact `δ_N^cond` vs the
character formula — this is where the mismatch shows) ·
`experiments/delta_N_diagonal_split.py` (§1's identity verified, §2's table).
