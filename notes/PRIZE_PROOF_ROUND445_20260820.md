# PRIZE ROUND 445 — half-window rigidity: anchored builds are exact up to rate-cell surgery, and the zipper becomes a finite transfer count

**2026-08-20. Analytical.** Develops R444's zipper. One new theorem with a two-line elementary
mechanism, and the zipper's transfer structure made concrete.

---

## 1. The half-window rigidity theorem `[P₀]`

Let `T, T′` (size `m`) share the anchored window `e_i(T) = e_i(T′)`, `i ≤ d`. By tie telescoping
(B28 — shell rigidity, audited sound in R440), `v = 1_T − 1_{T′}` is constant on
`μ_{2^{L+1}}`-cosets, `L = ⌊log₂ d⌋`. Ternary + `|T| = m`: a nonzero coset-constant forces a
**full coset inside `T`**, so:

> **Anchored windows are rigid up to rate-cell surgery**: depth-`d` agreement determines `T` up
> to swaps of full `μ_{2^{L+1}}`-cosets; once `2^{⌊log₂d⌋+1} > m` (i.e. `d ≳ m/2` at rate ½) the
> window determines `T` **uniquely**. At `d = j* = m/2` the only ambiguity is quarter-coset
> swaps.

By reciprocity (B8/B48) the same holds for the top window (the horizon build of `T` is the
origin build of `T^{−1}`, twisted by the unit `e_m`).

## 2. The elementary mechanism: one sparse factor `[P, any characteristic for the forward
direction]`

A full `μ_{2^b}`-coset with base `u` contributes the factor `1 − (uz)^{2^b}` to `E_T` (the
rate-cell computation, C18/R435 §4b). Swapping the cell base `u → u′` multiplies `E_T` by a
ratio of two such sparse binomials — **changing no `e_i` with `i < 2^b`, exactly**. So:

- *forward (blindness)*: cell surgery is invisible to the anchored window — two lines, no
  shells, any characteristic;
- *converse (completeness)*: nothing else is invisible — that is shell rigidity (B27/28), char 0.

The listed ambiguities of the anchored builds are **exactly the rate-cell moves** — a closed
list with both directions proved. (Note the resonance: the ambiguity of the *anchored* reading
is a *cell* move, just as the ambiguity of the *digit* reading was the sign/ε-move — every
reading's blind spot is a move.)

## 3. The zipper as a finite transfer count `[route, now concrete]`

Both zipper sides are rigid up to finite surgery groups, so the census sum factors:

> `#Bad = Σ_{(bottom class, top class) mod surgeries} [e_j = 0]·[e_{j+1} = γ]` on the spliced
> stream — a **transfer count indexed by the surgery groups**, not by configuration space.

Anchor transport restated: the two rigid half-streams overdetermine the middle window; the
splice conditions select the matches. What remains to make this a proof device: (i) the
compatibility bookkeeping — bottom and top classes must co-realize one `T` (the two half-streams
are not independent; their joint realizability is itself windowed — expected to be another
finite condition via §2's factor calculus); (ii) the middle conditions evaluated on spliced
data in closed form. Both finite; neither done.

## 4. Placement

- §1 sharpens the zipper's sides from "anchored ⟹ classified ties" to "anchored ⟹ unique up to
  a named finite group" — the strongest rigidity statement in the chain so far at char 0.
- It also bounds list-side objects: any *word* whose agreement structure pins an anchored
  depth-`≳ m/2` window has a unique witness configuration up to quarter-cell swaps — feeds O4.
- The digit (root) and window (origin/horizon) readings now have parallel form: **reading ↦
  blind-spot move ↦ finite ambiguity group** — digits: ε/sign moves; windows: cell moves. M4's
  remaining content is the *middle* window, where the two reading systems overlap.

## 5. Owed

(i) The co-realizability condition of §3(i); (ii) the spliced middle conditions in closed form;
(iii) machine checks queued (R443/R444's two tests, plus: verify §1's uniqueness threshold at
`n = 32` — windows of depth `≥ m/2 + 2` should have singleton fibres, depth `m/2` fibres only
quarter-swaps).

## Fences

§1 is `[P₀]` (uses shells — characteristic zero); §2's forward direction is any-characteristic.
§3 is a route with two named finite gaps. **The prize is not proved.**
