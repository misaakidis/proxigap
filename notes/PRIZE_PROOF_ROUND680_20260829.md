# THE PRIZE — ROUND 680 (2026-08-29): **THE KERNEL, AND A REFUTED IDENTIFICATION** — the frozen tower does not bound the pole cost; what it does bound, and what the kernel actually is

**Symbolic round — no computations run.** Tests the identification proposed last turn ("cost of one
pole = `dim ker Ψ`, bounded by the frozen-tower theorem"). **It fails**, and the failure is
informative. Reported before the positive content, per the corrections discipline.

---

## 1. THE IDENTIFICATION, REFUTED `[X]`

The determinant route's own open item is *the cost of one pole* — the poles are the census, and no
bound loose by a constant per pole survives. The proposal was that this is `dim ker Ψ`, bounded by
the banked **frozen-tower theorem** (at most `j−1` movable points).

**It does not follow.** Writing each `d ∈ V_S` as `e₁(T)` for a unique `T ⊆ S`:

> ### `ker Ψ = { T ⊆ S : e₃(T) = e₁(T)·e₂(S∖T) }` — the **balanced splittings**.

A **movable point** (`e₂(S∖p) = 0`) is exactly a **weight-1** kernel element, so the frozen tower
bounds the weight-1 part of the kernel — **not its dimension**. And the banked measurement is
`dim ker Ψ ≥ 3`, always odd (R660). So the kernel is strictly larger than its movable part, and
**no banked theorem currently bounds the pole cost.** The identification is withdrawn.

*Method note:* the temptation was to let a long-banked theorem answer a long-open question by name
matching. The frozen tower and the pole cost are about different strata of the same object — the
weight-1 elements versus the whole space.

## 2. WHAT THE KERNEL IS `[P]`

- **A subspace of splittings.** `Ψ` is `𝔽₂`-linear, so the balanced splittings form a subspace
  under symmetric difference.
- **Closed under complementation.** `e₁(S) ∈ ker Ψ` on the phase (`Ψ(e₁) = e₃(S) = 0`), so
  `T ∈ ker ⟺ S∖T ∈ ker`. The kernel pairs up.
- **New lemma** `[P]`, from that pairing at weight 1:
  > ### a point is **movable** iff deleting it leaves a **collision**: `e₂(S∖p) = 0 ⟺ e₃(S∖p) = 0`.
  Two conditions that look unrelated — a vanishing pair-count and a vanishing triple-count — are
  the same condition on the phase.
- **Fingerprint form** `[P]`: `Ψ(d) = 0` ⟺ `σ₃(d) = d(e₁d + e₂)` ⟺
  > ### `Λ(d) ≡ e₁d + e₂  (mod w^{h − v(d)})`, `Λ(d) = σ₃(d)/d` a unit.
  On the phase `ε(e₁) = 0`, `ε(e₂) = 1`, so the right side is a unit too — the equation is of the
  same species as the node's own fingerprint equation, one level in.

## 3. WHAT THE POLE COST ACTUALLY IS `[C]`

Restated precisely, so it is not confused with §1 again:

> **Open.** Is `dim ker Ψ` equal to (or bounded by) the pole budget `Σ_b (t_b − 1)` of the carry
> tree? The pole budget is linear in the mass; `dim ker Ψ` is measured `≥ 3` and odd. Neither
> direction is proved.

This is the determinant route's open item and the lifting route's branching factor **stated in one
place for the first time** — that much the turn does buy, even though the shortcut failed.

## 4. STATUS

`[X]` §1 (identification withdrawn); `[P]` §2; `[C]` §3. Asserts owed: the balanced-splitting
characterization; the movable ⟺ deletable lemma; `dim ker Ψ` against the pole budget on the h=32
census (the one measurement that would decide §3).

**Safety(3) is not proved; the prize is not proved.**
