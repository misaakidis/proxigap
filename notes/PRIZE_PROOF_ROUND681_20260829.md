# THE PRIZE — ROUND 681 (2026-08-29): **THE KERNEL AT THE SMALLEST OBJECT** — an explicit computation, a structural pattern, and a flagged conflict with a banked measurement

**Symbolic round — no computations run** (the kernel below is computed by hand, in full, so it can
be checked line by line). Continues R680: `dim ker Ψ` is the pole cost, so compute it where it is
smallest.

---

## 1. THE COMPUTATION `[hand-derived, shown in full]`

`h = 8`, `S = {1,2,3,5,6,7}` — a census member (all eight triple-counts even). Complement `{0,4}`,
so `e₁(S) = w⁴+w⁷`, `e₂(S) = 1+w⁴+w⁶` (a unit, as `|S| ≡ 2 mod 4` requires).

Criterion (R680): `T ∈ ker Ψ ⟺ e₃(T) = e₁(T)·e₂(S∖T)`.

- **weight 1** — `e₂(S∖p) = e₂ + e₁x^p + x^{2p}`: `p=1 → w²+w⁵+w⁶+w⁷`, `p=2 → w⁴+w⁷`,
  `p=3 → w²+w⁴+w⁵+w⁶`, and the rest by symmetry. **No movable points.**
- **weight 2** — `e₃(T) = 0`, so `T ∈ ker ⟺ v(e₁T) + v(e₂(S∖T)) ≥ 8`. Antipodal pairs give
  `v(e₁T) = 4`: `{2,6}` has `e₂(odds) = x²w⁴` (`v = 4`) ⟹ **in**; `{1,5}` and `{3,7}` give
  `v(e₂) = 2` ⟹ out. Shorter gaps need `v(e₂) ≥ 6`: none.
- **weight 4** — complements of weight-2, so only `{1,3,5,7}`: `e₃ = xw⁶`, `e₁(T)e₂({2,6}) = xw⁶·1`
  ⟹ **in**.
- **weight 3** — `{1,2,3} → w⁴`, `{1,2,5} → w⁴`, `{1,2,7} → 1+x+x³+x⁴+x⁵+x⁷`, all nonzero.
- **weight 6** — `e₁(S) ∈ ker` by the phase (`Ψ(e₁) = e₃(S) = 0`).

> ### `ker Ψ = { 0, e₁({2,6}), e₁({1,3,5,7}), e₁(S) }` — **dimension 2**.

## 2. TWO STRUCTURAL OBSERVATIONS `[P for this instance]`

**(i) The kernel is orbit-structured.** `{2,6}` is a ⟨3⟩-orbit; `{1,3,5,7} = {1,3} ⊔ {5,7}` is two
orbits; `S` is three. Every kernel element is an **orbit union** — but not conversely: `{1,3}`
alone gives `Ψ = xw⁶ ≠ 0`. So `ker Ψ` is a proper subspace of the orbit span, and the orbit lattice
is the right ambient coordinate for it.

**(ii) The phase lives in the kernel.** On the invariant stratum the criterion reads
`d·(1 + e₁d + e₂) = 0`, and `d = e₁` is a solution **precisely because that is the phase equation**
`c(e₁) = e₁(1+e₁²+e₂) = 0`. So:

> ### `S` is a collision ⟺ `e₁(S) ∈ ker Ψ_S`. The kernel is not an auxiliary object — it is where the phase condition lives.

## 3. A FLAGGED CONFLICT `[open — neither asserted]`

R660 banked: *"`dim ker Ψ|_{V_S}` is always odd and ≥ 3."* §1 gives **2** for an explicit census
member at the smallest conductor. One of the following holds and I am not asserting which:

1. the hand computation errs (it is written out above precisely so it can be checked);
2. R660 measured a different object — e.g. the affine solution space of `Ψ(d) = F`, or `V_S`
   normalised with an extra direction;
3. the banked measurement is wrong.

**Nothing downstream should assume `dim ker ≥ 3` or `dim ker = 2` until this is run.** The check is
one script over the `h = 8, 16` censuses: report `dim ker Ψ` per member.

## 4. WHAT THIS MEANS FOR THE POLE COST `[C]`

If `dim ker Ψ = 2` here while the carry-tree pole budget for `|S| = 6` is `Σ_b(t_b−1)` — small and
linear — the two are at least in the same range, which keeps R680's question open rather than
settling it. The measurement in §3 is now the same measurement that would test the pole-cost
identification, so one script answers both.

**Safety(3) is not proved; the prize is not proved.**
