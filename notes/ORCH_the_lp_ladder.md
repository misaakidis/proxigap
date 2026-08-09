# The ℓ^p ladder: the FIFTH moment is the first that clears the prize budget, the second-moment
# (PTE-census) route is dead by 66.79 bits, and the max becomes a COUNT at k = 5

*My own adjudication of five links on duality and extremality. Script:
`experiments/orch_lp_ladder.py` — exact big-integer arithmetic throughout, floats only in the
printed logs. Coverage checked: `extreme point`/`extreme ray` and `Delsarte` are heavily banked;
`l^p`/`Lp space` as a named frame is not.*

---

## 1. The frame, made literal

`open_problem.md` calls the prize *"the ℓ∞ mass of power-sum fibers"*. Taken literally, with
`Λ(σ)` the fibre profile:

  `‖Λ‖₁ = C(s,m)` (the total, exact) `‖Λ‖_k^k = M_k = Σ_σ Λ(σ)^k` (the **k-replica count**)
  `‖Λ‖_∞ = Λ_max` (the prize)

and for **every** `k`, by the elementary norm inequality,

> **`Λ_max ≤ M_k^{1/k}`, decreasing in `k`, with limit `Λ_max`.**

So there is a **smallest `k` whose moment bound already clears `ε*|F| = 2^{128}`**, and that
number has never been computed. The comb reduction gives the entire characteristic-zero profile of
the prize's reduced instance `(s,m,w) = (256,129,1)` in closed form — for odd `t`,
`#{σ : |T| = t} = C(128,t)·2^t` and each such fibre has `Λ = C(128−t, (129−t)/2)` — so the whole
ladder is exactly computable.

## 2. The ladder, computed

| `k` | `log₂ M_k` | `log₂ M_k^{1/k}` | vs `2^{128}` | dominant `t` | |
|---|---|---|---|---|---|
| 1 | 251.66 | 251.66 | +123.66 | 65 | fails |
| **2** | 322.79 | 161.39 | **+33.39** | 43 | fails |
| 3 | 413.19 | 137.73 | +9.73 | 25 | fails |
| **4** | 517.75 | 129.44 | **+1.44** | 15 | fails |
| **5** | **631.24** | **126.25** | **−1.75** | 7 | **CLEARS** |
| 10 | 1239.73 | 123.97 | −4.03 | 1 | clears |
| 40 | 4934.86 | 123.37 | −4.63 | 1 | clears |

> ### `k* = 5`. The fifth moment is the first that suffices.
> In the prize's own currency: **`M_5 ≤ 2^{640}` implies `Λ_max ≤ 2^{128}`**, and the
> characteristic-zero value is `2^{631.24}` — **`8.76` bits of slack**, against the `4.83` bits of
> the direct route. `k = 4` misses by `1.44` bits; the ladder is sharp exactly there.

**Two things this settles.**

**(a) The second-moment route is dead, with a number.** `Λ_max ≤ √M_2` is Cauchy–Schwarz, and `M_2`
is precisely the corpus's banked **two-replica / PTE census**. It gives `2^{161.39}` against a
budget of `2^{128}` — **off by 33.39 bits**, or equivalently `M_2` exceeds `2^{256}` by `66.79`
bits. No refinement of the pair census can reach the prize: the object is 33 bits too coarse before
any mod-`p` effect is even considered. *(This does not close the PTE census as a tool — it closes
it as a route to `Λ_max` via Cauchy–Schwarz, which is the only way it was being used for the
bound.)*

**(b) Why the low moments fail is now visible, and it is not about the max.** The dominant `t`
migrates: `t = 65` at `k = 1`, `43` at `k = 2`, `25` at `k = 3`, `7` at `k = 5`, `1` from `k ≈ 10`.
At `k = 5` the extremal fibre `t = 1` contributes only `0.6 %` of `M_5`.

> **A low moment is a statement about the BULK of the fibre profile, not about its maximum.** The
> moment ladder does not "see" the extremal family until `k ≈ 10`; what makes `k = 5` work is not
> that it isolates the max but that by then the bulk has shrunk below the budget. That is a
> genuinely different mechanism from every route in the ledger, all of which try to isolate the
> extremal configuration.

## 3. What the reformulation buys, and what it does not

**Buys — the quantifier changes.** The ledger's standing meta-kill is that *"every method computes
a mean; the prize asks for a max; the conversion is the whole difficulty"* (Guerra, entropy,
transfer operator, Monte Carlo, all closed on this). The ladder says:

> **at `k = 5` the max IS a mean.** `M_5 = #{(A₁,…,A₅) : all five subsets share a power-sum
> window}` is a *count* — the same species of object as the annealed count, the circle-method sum,
> and the PTE census. The prize becomes a finite, explicitly-indexed enumeration problem.

And the replica connection is worth stating precisely, because it inverts a banked closure: the
replica method takes `k → 0` to reach the *quenched* average of `log Z`, which is where Parisi
symmetry-breaking and Guerra's sign conditions live and where the corpus closed the route.
**We need `k → ∞`, not `k → 0` — and we do not even need the limit, only `k = 5`.** Hölder at a
finite integer moment is rigorous with no interpolation, no sign condition, and no replica-symmetry
assumption. The hard part of the spin-glass machinery is exactly the part we can skip.

**Does not buy — L3 is reformulated, not dodged.** The annealed value of `M_5` is
`C(256,129)^5/p^4 = 2^{234.3}`, against the char-0 truth `2^{631.24}`: a structural excess of
`397` bits. Bounding `M_5` still requires the full structural input. And the honest caveat:

> **These `M_k` are characteristic-zero, hence LOWER bounds on the true moments.** Mod `p` can only
> add collisions. So `k* = 5` is the *best case for the method*: if mod-`p` sporadics inflate `M_5`
> by more than `8.76` bits, `k = 5` fails too, and that inflation is exactly the L3 question.
> The ladder relocates L3 from a max to a 5-fold count; it does not answer it.

**And it is a real target.** `M_5 ≤ 2^{640}` with `8.76` bits of slack is `1.8×` more forgiving in
bits than the direct `4.83`, which matters against the ledger's tenth failure mode (TIGHTNESS:
*"4.83 bits admits no approximate method"*). Nine bits still admits no approximate method, but it
admits a wider class of exact ones.

## 4. The other four links, priced

**Reciprocal lattice + dual module — one object, banked, and it is the corpus's own definition.**
The reciprocal lattice of the comb is the character group `Ĝ = Z/256`, and the band is a subset
`R ⊆ Ĝ`. That is verbatim the banked `code crystal = (G, R ⊆ Ĝ, H)` frame. On the module side, the
relation lattice `Rel₀ = span{e_i + e_{i+128}}` has Gram `2·I`, so `Rel₀* = ½Rel₀` and
`Rel₀*/Rel₀ ≅ (Z/2)^{128}` — computed last round. The one genuinely powerful duality here is
MacWilliams/Delsarte, and it is banked **and measured closed** (the LP push returned negative).
Re-entry, no new leverage.

**Dirac measure — exact, and it names the ladder's mechanism.** `Λ_max = sup_σ ⟨Λ, δ_σ⟩`, and the
`ℓ^k` bound is the standard smoothing of a Dirac functional. Separately the crystal comb *is* a
Dirac comb, banked as the Donoho–Stark equality case (`Uncertainty.lean`). Sharpened statement of
the falsifier: **a sporadic is a configuration that is not a comb but transforms like one** — a
failure of the uncertainty equality case that exists only mod `p`. Vocabulary, correctly attached.

**Extreme point — banked with a measured closure, and it explains why the ladder is different.**
Bauer's maximum principle puts the max of a convex function at an extreme point, which is the
Delsarte-LP route: banked as `P2.TENSOR.CLOSED.EXTREME.RAY`, and the LP push is measured negative.
The distinction worth recording:

> **The LP relaxes to a polytope whose extreme points include profiles no received word realizes;
> `M_k` is an exact count over realizable configurations only.** That is why the LP is loose and
> why the moment ladder is not yet dead — same extremality instinct, one relaxation apart.

## 5. Standing

**BIT-GAIN 0.0000.** No bound on `Λ_max` is proved: §2 computes what *would* suffice, in
characteristic zero, and §3 says plainly that the mod-`p` half is untouched.

Owned: the ℓ^p ladder computed exactly at the prize's reduced instance, giving **`k* = 5`** — the
first moment that clears the budget, with `8.76` bits of slack — and `k = 4` missing by `1.44`;
a **quantitative kill of the second-moment/PTE-census route** (off by 33.39 bits, before any mod-`p`
effect); the observation that **low moments describe the bulk, not the max** (dominant `t` migrating
`65 → 43 → 25 → 7 → 1`, with the extremal fibre at `0.6 %` of `M_5`), which is a different mechanism
from every route in the ledger; and the **inversion of the replica closure** — the corpus closed
`k → 0` (quenched, Parisi, Guerra's sign); the prize needs `k = 5`, where Hölder is rigorous with
none of that machinery.

**Not claimed:** anything mod `p`; the char-0 `M_k` are lower bounds, so `k* = 5` is the method's
best case. Also not computed: the same ladder for the **full** instance `(2^{20}, ·, 4096)`, which
needs the whole crystal profile rather than the reduced closed form — that is the natural next
computation and I have not run it.
