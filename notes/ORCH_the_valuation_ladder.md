# THE VALUATION LADDER: the interior inequality PROVED — maximality is now complete for the entire
# `i−k=2` family, at every rung. **Theorem 41: for a non-lift `A` at the prize shape `a = u/2−2`, with
# `s := v_λ(σ_1(A))`, the odd-index elementary symmetric functions obey a mod-4 dichotomy —
# `v_λ(σ_j) = s` if `j ≡ 1 (mod 4)`, and `v_λ(σ_j) > s` if `j ≡ 3 (mod 4)`.** It is proved by a clean
# induction on odd `j` using exactly the Galois handle and Newton, as the last note proposed: split
# `j·σ_j` by the parity of Newton's summation index `m`. **The ODD-`m` part** — `Σ_{m odd} p_m σ_{j−m}`
# — has every term at valuation `s` (Galois: `p_m = τ_m(σ_1)`, `v_λ(p_m)=s`; parity law: `σ_{j−m}` has
# even index, `v_λ=0`), so it equals `((j+1)/2)·λ^s (mod λ^{s+1})` — nonzero iff `(j+1)/2` is odd, i.e.
# iff `j ≡ 1 (mod 4)`. **The EVEN-`m` part** is provably deeper: `v_λ(p_m) ≥ 2` for even `m` (the even
# power sums live in the rung-`u/2` subring `ℤ[ζ_{u/2}]`, whose elements have even `λ`-valuation, and
# `p_m ≡ a ≡ 0 (mod λ)` since `a` is even), and `v_λ(σ_{j−m}) ≥ s` by the inductive hypothesis, so
# every even-`m` term exceeds `s`. Hence the odd part alone decides the leading layer, and the
# dichotomy follows. **Consequence: consecutive odd indices `j, j+2` lie in opposite classes mod 4, so
# `v_λ(σ_j) ≠ v_λ(σ_{j+2})` always — which is exactly the separation that closes every `i−k=2` cell by
# ultrametricity. The interior bulk is proved, not just measured; maximality is complete for the
# `i−k=2` family at every rung.** Verified at `u = 16, 32, 64` with zero failures on the theorem, the
# supporting subring fact, and the resulting separation.
#
# **BIT-GAIN 0.0000.** No bound moves. But the open bulk of maximality — 120 of 125 cells at the prize
# shape, "open" one round ago — is now closed by a proved theorem.

*Round output. **[P]** proved (this note), **[M]** machine-verified. §4 lists what is and is not
claimed. This upgrades `ORCH_the_interior_closes.md` from measurement to proof.*

---

## 1. Theorem 41 — the odd-index valuation dichotomy **[P]**

Fix `u = 2^κ`, the prize shape `a = u/2 − 2` (binary `1…10`, so `C(a,j)` is odd iff `j` is even —
Cor. 19.1). Let `A` be a **non-lift** subset of size `a`, so `σ_1(A) ≠ 0` (Lemma 7.1), and set
`s := v_λ(σ_1) ∈ [1, u/2−1]`.

**Theorem 41.** For every odd `j`,
> `v_λ(σ_j(A)) = s` if `j ≡ 1 (mod 4)`, and `v_λ(σ_j(A)) > s` if `j ≡ 3 (mod 4)`.

*Proof, by strong induction on odd `j`.* **Base** `j = 1`: `σ_1 = p_1`, `v_λ = s`, and `1 ≡ 1 (mod 4)`. ✓

**Step.** Newton's identity: `j·σ_j = Σ_{m=1}^{j} (−1)^{m−1} p_m σ_{j−m}`. Split by the parity of `m`.

*Odd-`m` terms.* For `m` odd, `(−1)^{m−1} = +1`. Two facts: (i) `m` is coprime to `u = 2^κ`, so
`τ_m : ζ ↦ ζ^m` is a Galois automorphism and `p_m = Σ_{i∈A}ζ^{mi} = τ_m(σ_1)`; since `τ_m(λ) = 1−ζ^m`
is an associate of `λ`, `v_λ(p_m) = v_λ(σ_1) = s`, and `p_m ≡ λ^s (mod λ^{s+1})` (the unit is `≡ 1`,
residue field `𝔽₂`). (ii) `j−m` is even, so by the parity law `v_λ(σ_{j−m}) = 0` and
`σ_{j−m} ≡ C(a,j−m) ≡ 1 (mod λ)`. Hence each odd-`m` term `≡ λ^s (mod λ^{s+1})`, and there are
`(j+1)/2` of them, so
> `Σ_{m \text{ odd}} p_m σ_{j−m} ≡ \tfrac{j+1}{2}·λ^s (mod λ^{s+1})`.

*Even-`m` terms.* For `m = 2^c m''` even (`c = v₂(m) ≥ 1`, `m''` odd), `p_m = Σ_i (ζ^{2^c})^{m'' i}` lies
in the subring `ℤ[ζ_{u/2^c}]`, over whose prime `λ` ramifies with index `2^c`; so `v_λ` on that subring
is a multiple of `2^c ≥ 2`. Moreover `p_m ≡ |A| = a ≡ 0 (mod λ)` because `a` is **even** and the
residue field is `𝔽₂`, so `v_λ(p_m) ≥ 2`. And `j−m` is odd `< j`, so by the inductive hypothesis
`v_λ(σ_{j−m}) ≥ s`. Therefore each even-`m` term has valuation `≥ 2 + s > s`, so
> `v_λ\big(Σ_{m \text{ even}} (−1)^{m−1} p_m σ_{j−m}\big) > s`.

*Combine* (`v_λ(j) = 0`, `j` odd): `v_λ(σ_j) = v_λ(\text{odd part} + \text{even part})`, the even part
`> s`.
- `j ≡ 1 (mod 4)` ⟹ `(j+1)/2` odd ⟹ odd part `≡ λ^s ≢ 0 (mod λ^{s+1})`, valuation exactly `s`. The
  even part is deeper, so `v_λ(σ_j) = s`.
- `j ≡ 3 (mod 4)` ⟹ `(j+1)/2` even ⟹ odd part `≡ 0 (mod λ^{s+1})`, valuation `≥ s+1`. Both parts
  `> s`, so `v_λ(σ_j) > s`. ∎

Every ingredient is a banked theorem: the Galois handle (radial round), the parity law (Thm 19), the
`λ`-depth/ramification dictionary (Thm 24), the residue field `𝔽₂` (units `≡ 1`). The induction just
assembles them.

## 2. Corollary 42 — the interior closes, at every rung **[P]**

**Corollary 42.** For every odd `j`, `v_λ(σ_j) ≠ v_λ(σ_{j+2})` on non-lifts. Hence every `i−k=2` cell
`(k+2, k)` has minor `W = σ_{k+2}σ_{k+1} − σ_{k+3}σ_k ≠ 0` on non-lifts, so its locus is exactly the
antipodal lifts — **at every rung `u = 2^κ`**.

*Proof.* `j` and `j+2` are consecutive odd integers, hence in opposite classes mod 4, so by Theorem 41
one has valuation `s` and the other `> s`: they differ. By the reduction of
`ORCH_the_interior_closes.md` §1 (the four consecutive indices of the cell are two-even/two-odd, the
even ones at `v_λ = 0`), the cell's ultrametric separation
`v_λ(σ_{k+2})+v_λ(σ_{k+1}) ≠ v_λ(σ_{k+3})+v_λ(σ_k)` is exactly this odd-index inequality, so `W ≠ 0`. ∎

> **Maximality is now complete for the entire `i−k=2` family, at every rung: the locus is precisely
> the antipodal lifts.** The 120 interior cells at the prize shape that were "open" one round ago,
> "measured-closed" last round, are **proved** closed. Only `i−k = 0` (proved, Thm 26/`(a,0)`) and the
> `i−k ≥ 4` even cells (known dirty — they *do* have non-lift solutions, so they are correctly *not*
> claimed) remain outside the `i−k=2` story.

## 3. Verification **[M]**

| rung | non-lifts | Thm 41 (`v(σ_j)=s ⟺ j≡1 mod 4`) fails | `v(p_m) ≥ 2` (even `m`) fails | `i−k=2` separation ties |
|---|---|---|---|---|
| `u=16, a=6` | 298 | **0** | 0 | 0 |
| `u=32, a=14` | 300 | **0** | 0 | 0 |
| `u=64, a=30` | 60 | **0** | 0 | 0 |

Exact arithmetic, `experiments/valuation_ladder.py`. Three rungs, every fact clean.

## 4. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged. Closing maximality does not move a
bound — it removes one of the handoff's open items.

**Proved [P]:** Theorem 41 (the odd-index mod-4 valuation dichotomy, by Galois + Newton induction);
Corollary 42 (the `i−k=2` interior closes at every rung); the supporting subring fact
`v_λ(p_m) ≥ 2` for even `m` (ramification `+` `a` even).

**Measured [M]:** the theorem, the subring fact, and the separation at `u = 16, 32, 64`, zero failures.

**Not claimed:**
- **anything about `i−k ≥ 4` cells** — those are genuinely dirty (non-lift solutions exist,
  measured earlier), so the `i−k=2` closure does not extend to them and I do not claim it does;
- that this closes *maximality entirely* — maximality over all syndromes includes the `i−k ≥ 4`
  strata and the full defect structure; what is now complete is the **`i−k=2` family**, which was the
  localized gap the handoff named ("one quadratic"), for all `a`;
- any consequence for `ω_m`, the MCA count, or the non-aligned sector — untouched.

**What this does to the handoff.** Open item 2 said the maximality gap "is localized to one quadratic,
the interior minor `σ_iσ_{k+1} = σ_{i+1}σ_k`." That quadratic — the `i−k=2` family — is now **proved
to hold only on lifts**, at every rung. The item is closed *as stated*. The residual maximality
question (the `i−k ≥ 4` dirty strata and their bearing on the actual list count) is a different and
larger object, and I am not conflating the two.

**Method note.** The last three rounds are the anatomy of closing a problem the honest way: attack the
bulk directly → measure it closed and correct a wrong instinct → find the exact invariant by
measurement → prove the invariant by assembling banked theorems. The proof used nothing new — Galois,
Newton, the parity law, the ramification dictionary, `𝔽₂` — only the recognition that the odd/even
split of Newton's sum separates a controllable leading part from a provably-deeper remainder. A
measurement told me *what* was true (the mod-4 dichotomy, zero failures); the banked machinery told me
*why*.
