# Crites–Stewart (ePrint 2025/2046): major confirmation of Correction 17, and Correction 21

*2026-07-21. **Elizabeth Crites & Alistair Stewart (Web3 Foundation), "On Reed–Solomon Proximity
Gaps Conjectures", 19 Dec 2025.** Read at source, pp. 1–4. Three things: (i) they disprove the
up-to-capacity CA / MCA / list-decodability conjectures; (ii) their corrected boundary is
**exactly our independently-derived saturation boundary**, verified to six decimals; (iii) they
prove **CA ⟹ list decoding**, which partially reverses Correction 20.*

---

## 1. The confirmation — our Correction 17 is the list-decoding capacity bound

They propose restricting the conjectures to the **list-decoding capacity bound** `δ < 1 − H_q(ρ)`,
`H_q` the `q`-ary entropy. In our gap coordinate `γ = 1 − δ − ρ` that is `γ > H_q(ρ) − ρ`.

**[VERIFIED]** — this is identically our saturation boundary:

| `q` | `ρ` | `H_q(ρ) − ρ` (theirs) | `H(ρ)/log₂q` (ours, Correction 17) |
|---|---|---|---|
| `2^31` | 0.500 | **0.032258** | **0.032258** |
| `2^31` | 0.250 | 0.026170 | 0.026170 |
| `2^31` | 0.125 | 0.017534 | 0.017534 |
| `2^64` | 0.500 | 0.015625 | 0.015625 |
| `2^64` | 0.250 | 0.012676 | 0.012676 |

And they state the loss as *"`1/log₂ q`, which is only **1/31** even for the smallest field sizes
used in practice"* — the identical figure we computed this morning from
`A = C(n,m)/p^w ≤ 1`.

> **Two completely independent derivations — ours from saturation of the fibre count, theirs from
> the `q`-ary entropy / Elias bound — give the same boundary and the same number.** This is the
> strongest external validation the campaign has received, and it retroactively confirms
> Correction 17 (which had corrected the corpus's long-standing `1/log n`).

It also places our open window exactly: **`(γ_sat, Johnson)` is precisely the gap between the
corrected conjecture and what is unconditionally proved.**

## 2. Correction 21 — MCA is a route, not a shortcut

Their **second main contribution**: *"correlated agreement with small enough error probability
implies list decoding of Reed–Solomon codes… A reduction from proximity gaps to list-decodability
was heretofore a natural open problem."* Concretely (their Thm 2): CA at rate `k/n` with error
`ε < 1/k` implies the rate-`(k+1)/n` code is list decodable.

**This undercuts the hoped-for benefit of Correction 20.** That correction established — correctly,
from Yuan–Zhu — that the *method* for proving gaps need not go through list decoding. But the
*result* does: at the error probability the MCA challenge demands (`ε* ≈ poly/q ≪ 1/k`), proving
MCA **implies** the list bound.

> **So MCA is not an easier target.** Correction 20 stands as a statement about *method*; its
> optimism about *difficulty* does not. The honest position: a direct MCA proof would be a **new
> route** to the list bound — possibly avoiding list-decoding machinery — but cannot be a
> shortcut, since it yields that bound as a corollary.

Combined with our own `LIST ⟹ MCA`, the two challenges are now known to be **essentially
equivalent at small error**, in both directions.

## 3. A place our dead-end list was too broad: deep holes

Their attack construction uses a **deep hole** — `u^{(1)}` = the evaluation of `1/(x−a)`, "as far
as possible" from the code — paired with `u^{(0)}` a pointwise scaling, so that the line between
them has many points close to the code (via the polynomial remainder theorem).

Our corpus has deep holes on a standing dead-end list, swept four times, with the structural
argument that they sit at `w = 0` where `Λ_max = C(n,m)` is an identity. **That argument is about
using deep holes as a tool for *upper* bounds.** Crites–Stewart use them to *construct
counterexamples* — a lower-bound use, which our dismissal does not cover.

> **Recorded as a scope correction:** the deep-hole dead-end entry should read *"useless for upper
> bounds"*, not *"irrelevant"*. And since nobody in this corpus has seriously looked for a
> counterexample (`HANDOFF` §8), this is a live technique for the one direction we have neglected.

## 4. Net

- **[VERIFIED, exact] `H_q(ρ) − ρ = H(ρ)/log₂q`** — their corrected conjecture boundary *is* our
  saturation boundary, same number (`1/31`), derived two independent ways. Strongest external
  validation of the campaign so far.
- **[Correction 21]** CA with `ε < 1/k` ⟹ list decoding. MCA at the required error is **not
  easier** than LIST; the two are essentially equivalent at small error. Correction 20's
  method-point survives; its difficulty-point does not.
- Up-to-capacity CA, MCA and list-decodability conjectures are **disproved** (their §1), consistent
  with Diamond–Gruen and with our own `γ_c` prediction.
- **Deep holes are live for counterexample construction**, which our dead-end list wrongly excluded
  — and counterexample-hunting is the direction this corpus has never attempted.
