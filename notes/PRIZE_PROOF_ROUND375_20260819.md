# THE PRIZE — ROUND 375 (analytic; the Merkle reading fused with the tower): **the fold has no collisions, so all char-`p` excess lives in the address values; on the answer family the swept coordinate is Newton-LINEAR, so R335's quadratic fence lifts at exactly the point that matters; the mod-`p` excess of T4 decomposes coordinate-by-coordinate with no double service inside two explicit ℓ²-windows — and the second window ends at `61`, three units below the `w = 64` shell where the theta mass sits: the un-walked arm of 335-D begins exactly where the arithmetic window closes** — **(375-A, the Merkle vacuity, assembled)** the parent of two cells is their even/odd fold, a linear isomorphism at every admissible prime (Maschke: `2` invertible; 136-B: consecutive Vandermonde minors have `2`-power norm, hence never vanish at odd `p`), so the tree has **unique path and unique lift — no Merkle collisions at any prime**; the domain-side boundary tower (374-A) is pure combinatorics of `ℤ/n` and is char-free outright; therefore **every char-`p` accident lives in the Schur/address values `e_ℓ(B)`, never in the grading** — GRAPH_PRIZE's regularity partition is exact because ultrametric kissing is vacuous, and cleanliness was never about the tree; **(375-B, new lemma — the quadratic fence lifts on the family)** R335 fenced `e_2` as "quadratic in the indicator, not a lattice membership"; but on T4's answer family `\{e_1(S) = 0\}` Newton gives `\;e_2 = -\tfrac12 p_2\;`, **linear in the indicator of the squares** — so at the answer point the swept coordinate *is* a power-sum coordinate, its char-`p` collisions *are* ideal memberships, and 335-C applies to them; **(375-C, the coordinate decomposition of T4's mod-`p` excess)** an excess event of the rung-2 binomial line is a defect of the unswept coordinate (`e_1(S) ≡ 0 \bmod 𝔭`, `≠ 0` upstairs — folded vector ternary, `‖D‖_2^2 ≤ 128 ≤ 245`: **always in-window**) or a collision of the swept coordinate on the family (`p_2(S) ≡ p_2(S')`; on the crystal `p_2 = 2\sum B`, `D = 2v`, in-window iff `\;‖v‖_2^2 ≤ 61\;`); inside the windows 335-C forbids one vector serving two coordinates, so **the in-window excess is additive across the two coordinates — no conspiracies, no cross terms**; **(375-D, the location of the last arithmetic object)** the out-of-window regime of the swept coordinate is even-weight ternary mass at `‖·‖^2 ≥ 62`, and the theta mass of `𝔮𝔭` sits at `w = 64` (R326): **335-D's un-walked mass arm is exactly the swept coordinate's heavy tail, beginning three units past the window's end** — one object under three names (287-B's cross term; T4-b's arithmetic half; the swept heavy tail); **(375-E)** the assembled safety residue, final form: `\;[\text{char-0 self-similar image bound per stratum (combinatorial arm)}]\;+\;[\text{rank-1 even-weight shell mass of } 𝔮𝔭 \text{ at } w ≈ 64 \text{ (arithmetic arm)}]`

**2026-08-19.** Analytic; the only computation is two window constants. Fuses the user's
Merkle/335 reading with R374's antichain grading. Sources: 136-B, R287/288-A, 335-B/C/D,
R326, R374, the paper §§14–15.

---

## 1. 375-A — no Merkle collisions, so the accidents have one home

Three char-free facts assemble into the vacuity:

1. *(Domain side.)* The boundary tower `T ↔ (F_1, F_2, …)` is combinatorics of the abstract
   group `ℤ/n` — identical at every prime with `μ_n ⊂ 𝔽_p^×`. Char-free trivially.
2. *(Code side.)* Per cell, the fold `f \mapsto (f_e, f_o)` is a linear isomorphism whenever
   `2 ∈ 𝔽_p^\times` (Maschke), and the tower's transition minors have `2`-power norm (136-B), so
   they vanish at no odd prime: folded RS is RS at every level, at every admissible `p`.
3. *(No collisions.)* A Merkle collision is two preimages of one node; the fold, being an
   isomorphism, has none: **unique path, unique lift**, at every prime.

> ### Hence the ledger of R374 does not merely hold in char `0` — the *grading* is char-free, and the only place a char-`p` accident can live is in the **values** of the address coordinates `e_ℓ(B)` on a stratum. Exactness of the regularity partition is the vacuity of ultrametric kissing (335-B); cleanliness is, and always was, a statement about the address values at one prime.

## 2. 375-B — the quadratic fence lifts at the answer point [new]

R335 §1's fence: "`e_2` is quadratic in the indicator; a collision of `e_2` not
Newton-equivalent to a power-sum collision is not a lattice-membership statement." At a general
point, true. But T4's rung-2 binomial line sweeps `e_2` **on the family `\{e_1(S) = 0\}`**, and
Newton's identity `p_2 = e_1p_1 - 2e_2` restricts there to

> ### `\;e_2(S) \;=\; -\tfrac12\,p_2(S) \;=\; -\tfrac12\sum_{t∈S}t^2\qquad\text{on }\{e_1(S)=0\}` — **linear in the indicator of the squares** (char `≠ 2`).

So exactly where T4 needs it, the swept coordinate is a power-sum coordinate: its char-`p`
collisions are memberships of differences in the prime, i.e.\ lattice statements, and the
inward window applies. The fence was a fence around the wrong point.

## 3. 375-C — the coordinate decomposition, with its two windows

Fix the answer-point line (`s = 130`, family `\{e_1 = 0\}`, challenge `e_2`). A mod-`p` excess
event over the char-`0` census is one of:

| event | witnessing vector `D ∈ ℤ[ζ_{256}]`, `𝔭 \mid D` | window (`\|N(D)\| < p^2`) | status |
|---|---|---|---|
| unswept defect: `e_1(S) ≡ 0`, `≠ 0` upstairs | `D = \sum_{t∈S}t` — folded **ternary**, `‖D‖_2^2 ≤ 128` | `‖D‖_2^2 ≤ 245` | **always in-window** |
| swept collision on the crystal: `p_2(S) ≡ p_2(S')` | `D = 2v`, `v = \sum B - \sum B'` over `μ_{128}` (`p_2 = 2\sum B` on antipodal `S`) | `\|N(2v)\| = 2^{128}\|N(v)\| < p^2 \iff ‖v‖_2^2 ≤ 61` | in-window for **light** collisions |

Inside the windows, 335-C (rank-`≥2` address lattices are ternary-empty; R374-C's form) forbids
one vector from serving two coordinates or two levels:

> ### the in-window mod-`p` excess of T4's census is **additive over the two coordinates** — a defect of the unswept coordinate and a collision of the swept one can never be the same arithmetic accident, and neither can compound with a lower level of the tower. "T4's extra witnesses, if they come from ternary dirt, are overloads of the one coordinate the pencil already sweeps" — now with the unswept channel priced ternary-in-window in full.

## 4. 375-D — where the window ends, the un-walked arm begins

The swept coordinate's window closes at `‖v‖_2^2 ≤ 61`; the theta mass of the even-weight
ternary content of `𝔮𝔭` sits at `w = 64` (R326). So the out-of-window regime is not a new
object:

> ### **one object, three names**: 287-B's cross term (`𝔭`-language, theta-weighted); T4-b's arithmetic half (census language); and now *the swept coordinate's heavy tail* (the pencil language) — beginning at `‖·‖^2 ≥ 62`, three units past the provable window, exactly where R335-D's un-walked mass arm was already standing. The emptiness arm (walked since R288) and the mass arm (never walked) partition the residue precisely at the window's edge.

## 5. 375-E — the safety residue, final form

```
T4 (and by fibres T3, by columns T5) =
   [combinatorial arm]  the self-similar per-stratum IMAGE bound (374-D: family level is
                        dead by 112 bits; the image credit -- orbit size x degeneracy --
                        is the payer), char-0, one lemma at one level with room to telescope;
 + [arithmetic arm]     the rank-1 even-weight ternary shell mass of qp at w ~ 64 at the
                        named prime -- 335-D's mass arm, out-of-window by construction,
                        instruments: none yet (R326-E's packing-density shape is the
                        only named candidate); the emptiness arm is its stronger sibling
                        (53-bit demand distance), covered per-instance by certified
                        computation (301-A) or by the ternary-generic hypothesis.
```

No third term: no tree collisions (375-A), no two-coordinate conspiracies in-window (375-C),
no degenerate strata (374-B), no family-level escape (374-D).

## Fences

375-A assembles cited results (Maschke, 136-B, 335-B); the "no Merkle collisions" sentence is
their conjunction, not a new theorem. 375-B is new but one line deep; it lifts R335's fence
*only on the family `\{e_1 = 0\}`* — off the family, `e_2` remains quadratic and nothing is
claimed. 375-C's second window is computed for the **crystal (antipodal) stratum**, where
`p_2 = 2\sum B` with `B` a set; on sporadic strata the squares carry multiplicities and the
window shrinks (entries up to `±4`), which only moves more mass into the heavy tail — the
decomposition stays valid, the split point moves. The additivity claim is strictly in-window;
the heavy tail may in principle conspire, and pricing it *is* the mass arm. Nothing here
walks either arm. No experiments were run.

**The prize is not proved.** But the residue now has its final shape: one self-similar
image bound and one shell of one lattice — and the boundary between what arithmetic proves for
free and what must be paid for sits at `ℓ^2 = 61`, three units shy of where the mass lives.
