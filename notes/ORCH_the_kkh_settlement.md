# The KKH size requirement, settled from the source — and what the divisor lattice
# is actually worth for the prize

*The open question from `ACC.DIVLATTICE` §4 is closed. **My `2^128` bar was wrong in
form**, and the correct bar is sharper, differently shaped, and — the payoff — makes the
whole KKH attack a **divisor-lattice** condition, which is exactly what the brainstorm
needed.*

Source read verbatim: **A. Kambiré, *Proximity Gaps Conjecture Fails Near Capacity over
Prime Fields*, arXiv:2604.09724** (`refs/kambire_2604.09724.pdf`), which by its own abstract
"flesh[es] out a sketch by Krachun and Kazanin … making all bounds and parameter choices
explicit". **KKH proper (ePrint 2026/782) is not in the repo**; Kambiré is the explicit
companion and is what is cited here. Script `experiments/kkh_size_requirement.py`, data
`notes/data_kkh_size_requirement.txt`.

---

## 1. The requirement, verbatim

The construction: `ξ` a primitive `s`-th root of unity, `H = ⟨ξ⟩ ⊆ D`, so **`s | n`**;
`m = n/s` cosets; `r` of them used; `f = X^{rm}`, `g = X^{(r−1)m}`. For each
`λ ∈ H^{(+r)}` (sums of `r` **distinct** elements of `H`), `X^{rm} − λX^{(r−1)m}` agrees
with a degree-`≤(r−2)m` polynomial on `H_1 ∪ … ∪ H_r`, a set of size `rm = (1−δ)n`.
Parameters: `k = (r−2)m`, `ρ = (r−2)/s`, `δ = 1 − r/s`, hence

> **`η := (1−ρ) − δ = 2/s`** — the radius is exactly `2/s` below capacity, and the count is
> **`a := |H^{(+r)}| = C(s/2, r)`**, required by Theorem 1 to be **`≥ n^C`**.

> **SETTLED: the stated requirement is a count of SCALARS `z`, polynomial in `n`** (`n^C`
> for an arbitrary constant `C`) — **not a codeword family, and not `2^128`.**
> **`ACC.DIVLATTICE` §4's bar was wrong in form and that section is void** as an argument
> about `ACC.PHASE`. The crystal branch is the corpus's own comb construction and never
> inherited a KKH family bar.

## 2. But the *prize's* bar is real, and sharper

The prize demands `ε ≤ ε* = 2^{−128}`. `a` bad scalars out of `p` on the line force
`ε_ca ≥ a/p`, so **to break the prize one needs `a > p·2^{−128} = 2^{124.15}`.** That is a
bar on the scalar count — my instinct that a `2^128`-shaped bar exists was right in spirit
and wrong in object.

**Two structural limits, both read off the source:**

**(L1) `ρ = 1/2` is structurally exempt.** `C(s/2, r)` needs `r ≤ s/2`, and `r = ρs + 2`,
so **`ρ ≤ 1/2 − 2/s`**. Kambiré states `ρ ∈ (0, ½)` **open** for exactly this reason.
Checked: at `s = 64/256/1024/4096`, `r = 34/130/514/2050` against `s/2 = 32/128/512/2048` —
`C(s/2,r) = 0` every time. **The flagship rate is out of KKH's scope, and `ACC.PHASE`'s
`ρ = 1/2` row is untouched.**

**(L2) `s | n`** — the admissible subgroup orders are exactly the divisors of `n`.

## 3. Instantiated at the prize

`n = 2^20`, `log₂p = 252.15`. Gap `b = 2n/s` wants `s` small; the bar wants `s` large.

| `ρ` | best admissible `s` | KKH gap | `log₂ε_ca` | banked crystal | banked gas |
|---|---|---|---|---|---|
| **1/2** | — | — | — | 4096 | 4157 | **KKH unavailable (L1)** |
| 1/4 | 512 | **4096** | −0.52 | 4096 | 3394 | ties crystal |
| 1/8 | 512 | **4096** | −45.49 | 4096 | 2285 | ties crystal |
| **1/16** | 512 | **4096** | −111.25 | **2048** | 1424 | **exceeds crystal 2×** |

> **A conditional correction to `ACC.PHASE`, registered and NOT applied.** At `ρ = 1/16`
> the KKH template would break at gap **4096** against the banked crystal's **2048**.
> **Two fences make it conditional, and the second is fatal-looking:**
> (i) this is an `ε_ca` statement; the `ε_ca ⟹ ε_mca` step is the same Fact 4.5 transfer
> `ACC.PHASE` already fences.
> (ii) **the count `C(s/2,r)` assumes the `r`-subset sums of `μ_s` stay DISTINCT mod `p`.**
> The source guarantees that via `p > s^s`; at every `s` clearing the bar (`s ≥ 512`) that
> is `2^{4608}` against `p = 2^{252}` — **false by 4356 bits.** And the corpus has
> independently *measured* those sums colliding — that is exactly the banked condensation
> (R85, R112, R149, R284's 11.64 bits of pair-to-value multiplicity). **The KKH template's
> Achilles heel at the flagship is precisely the phenomenon this corpus already banked.**

## 4. What the divisor lattice is worth — the brainstorm, grounded

**B1 — Smoothness is a *quantified defence* against KKH.** The attacker's optimum is a
continuum `s*`; a smooth domain offers only powers of two, forcing a round-up:

| `ρ` | `s*` (continuum) | ideal gap | dyadic `s` | actual gap | **penalty** | miss at the rung below |
|---|---|---|---|---|---|---|
| 1/4 | 260 | 8065 | 512 | 4096 | **1.97×** | **+0.07 bits at `s = 256`** |
| 1/8 | 312 | 6721 | 512 | 4096 | 1.64× | +20.91 bits |
| 1/16 | 464 | 4519 | 512 | 4096 | 1.10× | +52.47 bits |

> **At `ρ = 1/4` the flagship escapes by 0.07 bits of field size.** `s = 256` would give
> gap **8065** — double the crystal — and misses the `ε*` bar by `2^{−0.07}`. The dyadic
> ladder's next rung, `s = 512`, clears the bar but halves the gap. **This reverses the
> natural worry: smooth domains are not weaker against KKH, they are the *sparsest possible*
> divisor ladder and therefore the *hardest* to tune an attack to.**

**B2 — An actionable field-design rule.** Choose `log₂p` so that `s*` sits just **above** a
power of two, maximising the round-up penalty. `log₂p = 252.15` does exactly this at
`ρ = 1/4`, by 0.07 bits. **That is a non-trivial retrodiction: the flagship's field size is
near-optimal against this attack**, and it is checkable for any proposed STARK field.

**B3 — The 1.5% margin at `ρ = 1/2` is QUANTIZATION, not a bound.** The crystal's gap is
`n/u*` with `u* | n`, hence **a power of two**; the gas gap `4157.8` is continuous. The gas
wins because `4157.8` sits just above `2^{12} = 4096` — **with a dense divisor lattice the
crystal would pick 4158 and win.** So at the flagship rate the prize is safe *because the
crystal cannot fine-tune*, which is a different and sharper statement than "the gas bound is
better".

**B4 — A lower-side route (registered, not run).** For `n = 2^v` the subgroup lattice is a
**chain**, so comb families are **nested** — a filtration, not an arbitrary family. A
lower-bound proof would have to handle one totally ordered tower rather than a lattice of
incomparable directions. In a sphenic domain the 3-cube would give products of cosets from
independent directions with no nesting. **Smoothness makes the attack surface totally
ordered**, and that is the structural fact a lower-bound argument could exploit.

## 5. Standing

**Settled [S]:** the KKH requirement is `a ≥ n^C` distinct **scalars** (Kambiré Thm 1,
read verbatim); the prize-relevant bar is `a > p·2^{−128} = 2^{124.15}`; `ρ = 1/2` is
structurally exempt (`ρ ≤ 1/2 − 2/s`); `s | n`.

**Measured [M]:** the full `(ρ, s)` table; best admissible gaps 4096 at `ρ = 1/4, 1/8,
1/16`; the ladder penalties 1.97× / 1.64× / 1.10×; the **0.07-bit** miss at `ρ = 1/4`,
`s = 256`; `p > s^s` false at every `s` clearing the bar.

**CORRECTED — my own:** `ACC.DIVLATTICE` §4's `2^128` codeword-family bar. Wrong in form;
that section is void as an argument about `ACC.PHASE`. The refutation recorded there stands
and now has a sourced reason.

**Registered, NOT applied:** the `ρ = 1/16` gap correction (4096 vs banked 2048), doubly
fenced by the `ε_ca ⟹ ε_mca` transfer and by the distinctness assumption that the corpus's
own condensation rows say fails.

**Not claimed:** that Kambiré's *theorem* applies at `n = 2^20`. His parameter chain forces
`log₂n = 2^α/K`, a power of two, and `20` is not one — **§3 instantiates his construction
template concretely, which is my instantiation and not his theorem.** Bit-gain on the
prize: **zero**.
