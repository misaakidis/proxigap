# THE PRIZE — ROUND 682 (2026-08-29): **THE VISIBILITY LEMMA** — every orbit functional has a depth beyond which it is blind, and the table explains where certificates live

**Symbolic round — no computations run.** Continues R681. Purely ultrametric: a statement about
which functionals can see which depths.

---

## 0. A SLIP CAUGHT MID-DERIVATION (owned)

I began evaluating `λ_O(Ψ(d))` by treating `λ_O` as an augmentation — which would make it a ring
homomorphism and collapse the whole leverage to zero. **It is not.** `λ_O(g) = Σ_{t∈O} g_t` is the
**constant coefficient of `g·\hat{χ_O}`**, not `ε(g·χ_O)`; it is not multiplicative. The collapse
is void, and the correct computation is below.

## 1. THE LEMMA `[P]`

Under the pairing `⟨f,g⟩ = Σ_t f_t g_t` one has `Ann(w^d) = (w^{h−d})` (and `x ↦ x^{-1}` preserves
depth, since `ŵ = x^{-1}w`), so with `χ_O = e₁(O)`:

> ### `λ_O` annihilates `(w^d)` ⟺ `v(χ_O) ≥ h − d`.

Equivalently each orbit functional has a **visibility depth** `V(O) := h − v(e₁(O))`: it can be
nonzero only on elements of depth `< V(O)`, and is identically blind below that.

## 2. THE TABLE `[P — from the banked orbit ledger]`

| functional | `v(χ_O)` | visibility `V(O)` |
|---|---|---|
| fixed points `{0}`, `{h/2}` | `0` | **`h`** — sees everything, down to the socle |
| core `s` (`χ = x^{h/4}w^{h/2}`) | `h/2` | `h/2` |
| half-shell `A_j` (`χ = x^{2^j}w^{h−6·2^j}`) | `h − 6·2^j` | `6·2^j` — max `3h/4` at `j = κ−3`, and only `6` at `j = 0` |
| **all orbits summed = `ε`** | `h−1` | **`1`** — units only |

The last row is a free consistency check: the augmentation is the sum of all orbit functionals, and
`ε(g) ≠ 0 ⟺ v(g) = 0` exactly. ✓

## 3. CONSEQUENCES `[P]`

**(i) Deep carries can only be certified by the fixed points.** If `v(C) ≥ 3h/4`, every non-singleton
functional is blind and the only possible certificates are the coefficients `C_0` and `C_{h/2}`.
This retroactively explains two banked facts that looked like coincidences: R661's support
certificate reads **one specific coefficient**, and R680's singleton-orbit conditions were the only
informative ones.

**(ii) The depth spectrum is a visibility spectrum.** R670's measured fold profile
`{1:16, 2:64, 4:576}` — how far a member must be folded before its kill is detectable — is the
record of *which functional could first see its carry*. Folding raises an element relative to the
socle, so it is the operation that brings a deep obstruction into a functional's range.

**(iii) A hierarchy of certificates.** The shallowest orbits (`j = 0`, visibility `6`) are almost
blind; the deepest half-shell reaches `3h/4`; only the two fixed points reach the socle. Any
certificate search should therefore be ordered by visibility, not by orbit size.

## 4. WHAT IT DOES NOT GIVE

Visibility is necessary, not sufficient: a functional that *can* see a depth still has to be
nonzero there. The lemma prunes the certificate search and explains the observed pattern; it does
not by itself produce a kill.

## 5. STATUS

`[P]` §§1–3 (from the pairing and the banked orbit ledger). Asserts owed: `Ann(w^d) = (w^{h−d})`
and the visibility table at `h = 16, 32`; and the claim that R670's fold profile matches the
visibility class of each member's carry — the measurement that would turn §3(ii) from an
explanation into a theorem.

**Safety(3) is not proved; the prize is not proved.**
