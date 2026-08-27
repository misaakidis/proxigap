# PRIZE ROUND 590 — THE BOOLEAN FAMILY IN CLOSED FORM, at every conductor: `𝔅_{j=3} ⊇` {full parity class + one 4-congruent pair of the other class}, proved by TWO FLAT LAYERS cancelling (the horizon's per-cell oddness against the singleton completion); in merge coordinates it is (horizon child) ⊔ (mass-2 child) — the silent class `(0,2)` exactly; and THE SIGN PHASE OPENS LINEARLY: its first layer is an affine `𝔽₂`-linear system on the sign word at EVERY index, computed here in closed form on the family up to the CARRY VECTOR — the staircase enters precisely there

**2026-08-27. Symbolic round, R589 §8(a) — no experiments, by request.** Two theorems and one
reduction. First: the measured Boolean survivors at `(m,j) = (10,3), h = 16` (R584 §5's 24
supports; classified in R579's working as "full parity class + two points of the other class
congruent mod 4") are not a small-scale accident — the family solves the Boolean pair **at every
conductor**, by a three-line counting-free mechanism. Second: the sign phase's first layer is
`𝔽₂`-**linear** in the sign word, at every index — the "eigenline" is literally an affine line.
Third: on the family, every coefficient of that linear system is computed in closed form; the one
uncomputed object is the **carry vector**, which is where the campaign's staircase (B147/B151)
enters the endgame. Consistency checks throughout against R588's pins and R584's counts.

---

## 1. THE FAMILY THEOREM `[P]`

Fix `h ≥ 8`, `H := h/2`. Let `S = P ⊔ \{u, v\}` where `P` is a **full parity class** of `ℤ/h`
(all evens, say) and `u ≢ v` are two elements of the other class with **`u ≡ v (mod 4)`**. Mass
`m = H + 2 ≡ 2 (mod 4)` — the residue mass.

> ### **Every 3-subset-sum cell count of `S` is even** — `S` solves the Boolean pair at every conductor.

**Proof.** Triples sort into three types. *(a) three from `P`*: sums land on even cells;
translation by `1` on `ℤ/H` shifts the sum by `3`, a unit, so the count is the **same odd number
`T = (H−1)(H−2)/6` in every even cell** (per-cell flatness; `T` odd is R583's horizon oddness).
*(c) one from `P` plus `\{u,v\}`*: for each even cell exactly **one** completion
`p = r−u−v` — a second flat layer, count `1`. The two flat layers cancel mod 2. *(b) two from `P`
plus one of `u, v`*: lands on odd cells; the pair-count of `ℤ/H` at target `t` is `H/2−1` (`t`
even) or `H/2` (`t` odd), so its parity is `[t even] = [r ≡ w (mod 4)]` — and since
**`u ≡ v (mod 4)`** the two contributions have equal parity and cancel each other. ∎

The mechanism, in one line: **a full class is parity-flat, one extra pair buys a second flat
layer, and flat + flat ≡ 0; the 4-congruence is exactly what pairs off the mixed type.** Both
parity orientations work (the argument is symmetric), giving `4·C(H/2, 2)` members at mass `H+2` —
at `h = 16` that is `24`, matching R584's census exactly (and the count `4` at `h = 8` matches
R584's total there). **Conjecture (converse):** `𝔅_{j=3}` equals this family at every conductor —
complete at `h = 16` by measurement; containment `⊇` is the theorem above; `⊆` is open.

## 2. The merge reading `[P]`

Splitting `S` by address parity: `S₀ =` the **full** support (the horizon of the child domain),
`S₁ =` two addresses of equal parity — masses `(H, 2) ≡ (0, 2) (mod 4)`: **the silent class of
R588 §3, exactly**, and R588 §4's digit-2 pin (`o_{S₀}` even) holds automatically (`S₀` full has
`H/2` odd addresses, even). So the whole digit analysis and the closed-form family agree:

> ### the residue's Boolean survivor is the coupling of a HORIZON child with a MINIMAL (mass-2) child — maximal rigidity below, minimal freedom beside it, and the failure lives in the seam.

## 3. THE SIGN PHASE OPENS LINEARLY — at every index `[P]`

Exact vanishing is `N_r^− = N_r/2` per cell (R585 §1: each cell's signed triples split exactly in
half). The first 2-adic layer of this is `N_r^− ≡ N_r/2 (mod 2)`, and the sign-dependence of
`N_r^−` mod 2 is **linear**: `[s_A = −1] = ⌊S_A/h⌋ + |A∩E| (mod 2)` and `|A∩E| ≡ Σ_{a∈A}[a∈E]`,
so summing over the cell,

> ### `Σ_{a∈E} deg_r(a) ≡ N_r/2 + K_r (mod 2)` for every `r` — **an affine `𝔽₂`-linear system `[LIN]` in the sign set `E ⊆ S`**, with `deg_r(a) = #\{A ∋ a : ΣA ≡ r\}` and the **carry vector** `K_r = Σ_{A: r} ⌊ΣA/h⌋ (mod 2)`.

This holds for every odd index (the parity of `|A∩E|` is always linear), and the subsequent
layers are polynomial conditions of increasing degree in `E` (the quadratic layer is B165's
signed additive energies). **The eigenline is literally an affine line, and it is the decode's
first sign digit.**

## 4. `[LIN]` on the family, in closed form `[P except the carry]`

With `S = P ⊔ \{u,v\}` as in §1 (evens + odd pair), `E ⊆ S` the sign set, all mod 2:

**Degree matrix** (derived by the type sort; `3⁻¹` exists mod `h`):
- odd `r`: `deg_r(u) ≡ deg_r(v) ≡ [r ≡ u (4)]`; `deg_r(p) ≡ [2p ≡ r−u] + [2p ≡ r−v]` (each
  condition has two solutions `p`, so each odd-`r` equation touches `≤ 6` unknowns);
- even `r`: `deg_r(u) = deg_r(v) = 1`; `deg_r(p) ≡ 1 + [p ≡ r (4)] + [p = 3⁻¹r] + [p = r−u−v]`.

**Right-hand constants**: for odd `r`, `N_r/2 ≡ [r ≡ u (4)]` (from `N_r ∈ \{H−2, H\}`); for even
`r`, `N_r/2 = (T+1)/2 ≡ 0` — by the lemma **`T ≡ 3 (mod 4)` for all `H ≥ 8`** (proof: with
`H = 8L`, `(H−1)(H−2)/6·3 ≡ 1+4L (mod 8)`, so `T ≡ 3+4L ≡ 3 (mod 4)`). Hence:

> ### odd `r`: `[r≡u(4)]·([u∈E]+[v∈E]) + Σ_{2p≡r−u \text{ or } r−v}[p∈E] ≡ [r≡u(4)] + K_r`
> ### even `r`: `|E| + #\{p ∈ E∩P : p ≡ r (4)\} + [3⁻¹r ∈ E] + [r−u−v ∈ E] ≡ K_r`

Everything on the left, and both constant structures, are **explicit**. The single uncomputed
object is `K_r` — the parity of the number of triples in cell `r` whose integer sum wraps past
`h`. Type (c)'s contribution to `K_r` is elementary (`⌊(p+u+v)/h⌋` for the unique completion);
types (a), (b) are lattice-point/staircase counts — **exactly the staircase bookkeeping the
ledger has carried since B147/B151**, now appearing as the inhomogeneous term of the residue's
first sign layer.

## 5. What decides, and what it would close `[frame]`

`[LIN]` is `h` equations in `H+2` unknowns over `𝔽₂`, highly structured (block circulant-like in
`P`, rank governed by the mod-4 classes). Three outcomes are possible per family member:
**insoluble** — the member dies at the first sign digit; **soluble** — the affine solution space
descends to the quadratic layer; or mixed across members. If insolubility holds parametrically
(for all `h`, all members), then — modulo §1's converse conjecture — **the cell
`(m, j) = (H+2, 3)` closes at every conductor by a rank computation**, replacing B166/B167's
per-conductor certificates with one theorem. B166/B167 already guarantee the answer at
`h ≤ 32`-scale conductors is "the family dies"; the open question is only *at which layer* and
*uniformly in `h`*.

## 6. Fences

§1's containment and §2 are proved; the **converse** (family = all of `𝔅_{j=3}`) is measured
complete only at `h = 16` (and consistent at `h = 8` by count). §3 is proved in general; §4's
degree matrix and constants are hand-derived closed forms (type-sorted, cross-checked against
§1's counts and the `Σ_r N_r = C(m,3)` identity, which was verified symbolically); **the carry
vector `K` is defined but not computed** — nothing about `[LIN]`'s solvability is claimed. No
experiments were run, per instruction; §4 should be verified numerically when experiments
resume. Deeper sign layers are untouched. Nothing here touches the per-prime side or the
assembly.

**The prize is not proved.**

## 7. Next

**(a)** Compute `K_r` in closed form on the family (type (c) is one line; types (a), (b) are
staircase counts with the full-class symmetry available — translation by 2 relates `K_r` across
cells, which should reduce the computation to a single boundary count); **(b)** decide `[LIN]`'s
rank and consistency parametrically; **(c)** the converse of §1 (is the family all of `𝔅`?) —
attack via R589 §4's descent closure: a Boolean solution's children must solve the inhomogeneous
system, and the `(0,2)` class pins should force `S₀` full; **(d)** on resumption of experiments:
verify §4, census `𝔅` at `h = 32`, and test `[LIN]`'s solvability numerically first.
