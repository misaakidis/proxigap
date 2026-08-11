# THE DESCENT: the tower is descended, and it excludes an entire defect class from every remaining
# cell at once. **Theorem 28 factors the problem: `P(t) = Π(t²)·C(t)`, where `Π` carries the
# antipodally-paired part of `A` and lives one rung down, and `C` carries the antipodal-free defect set
# `Q`. Hence `E = Π·C_e` and `O = Π·C_o`, and `A` is a lift exactly when the defect `d = |Q|` is zero.**
# **Theorem 29: for `d = 2` the `i−k=2` minor factors as `(unit) × (Hankel minor of Π)` — and that
# Hankel minor is an `i−k=1` cell at rung `u/2`, which the parity law kills. So no defect-2 subset lies
# in ANY `i−k=2` cell, at every rung.** The two attacks now slice the problem transversally: Theorem 25
# closes 3 cells for all defects, Theorem 29 closes 2 defect classes for all cells. Also banked: the
# bilinear frame for general `d`, in which **Theorem 25 recurses** — at `d = 4` the leading coefficient
# is `−W_{2,0}(Q)`, nonzero by Theorem 25 applied to the defect set itself — and a proof that the mod-2
# map at rung `u` is *identically* uninformative for even `d`, which is exactly why the descent was
# necessary.
#
# **BIT-GAIN 0.0000.** No bound moves. The open region shrinks from a family to a product:
# `(cells k ∉ {0, a−3, a−2}) × (defects d ≥ 4)`.

*Round output. **[P]** proved, **[M]** machine-verified this round (`experiments/tower_descent.py`).
§5 lists what is not claimed.*

---

## 1. Theorem 28 — the factorization **[P] [M]**

Write `A = P ⊔ Q` where `P` is the union of the antipodal pairs contained in `A` (`|P| = 2p`) and `Q`
is the antipodal-free remainder, `d := |Q|`, so `a = 2p + d`. Let `B` be one representative from each
pair. Then

> `∏_{α∈A}(1+αt) = Π(t²)·C(t)`, `Π(s) = ∏_{b∈B}(1 − ζ^{2b}s)`, `C(t) = ∏_{q∈Q}(1 + ζ^q t)`,

because `(1+ζ^bt)(1+ζ^{b+u/2}t) = (1+ζ^bt)(1−ζ^bt) = 1 − ζ^{2b}t²`. Splitting into even and odd parts
`P(t) = E(t²) + tO(t²)` and `C(t) = C_e(t²) + tC_o(t²)`:

> **`E = Π·C_e`, `O = Π·C_o`.**

Verified on all 8008 subsets at `u = 16, a = 6` **[M]**.

**`Π` lives one rung down.** `ζ^{2b} = ζ_{u/2}^b`, so `Π` is the elementary-symmetric generating
function of a subset of `μ_{u/2}` of size `p`. That is the descent: the paired part of `A` at rung `u`
*is* a plain subset at rung `u/2`, and the defect set `Q` is what obstructs the descent.

**Corollary 28.1 (a third explanation of the parity hypothesis).** `d ≡ a (mod 2)`. So `a` even forces
`d` even, and `d = 1` is impossible. This matters: at `d = 1`, `C = 1 + ζ^q t` gives `C_e = 1`,
`C_o = ζ^q`, hence `O = ζ^q E`, and then **every** even-even minor `E_bO_c − E_cO_b` vanishes
identically. So `a` odd is not a technicality — it is where the locus genuinely fills up, and this is
the third independent derivation of that fact (after Theorem 19's submask structure and Theorem 25's
`μ_u` branch).

## 2. Theorem 29 — defect 2 is excluded from every `i−k=2` cell **[P] [M]**

Let `d = 2`, `Q = {q₁, q₂}` with `q₂ ≠ q₁ + u/2`. Then `C(t) = 1 + ct + γt²` with
`c = ζ^{q₁}+ζ^{q₂}` and `γ = ζ^{q₁+q₂}`, so `C_e = (1, γ)`, `C_o = (c)`. Both are nonzero: `γ` is a
root of unity, and `c = 0` would mean `q₂ = q₁ + u/2`, which is excluded by antipodal-freeness.

**Theorem 29.** For `d = 2`, writing the cell index as `k = 2c` (even-even) or `k = 2c+1` (odd-odd):

> even-even `(2c+2, 2c)`: `W = γ·c·(Π_c² − Π_{c−1}Π_{c+1})`
> odd-odd `(2c+3, 2c+1)`: `W = c·(Π_{c+1}² − Π_cΠ_{c+2})`

*Proof.* Substitute `E_b = Π_b + γΠ_{b−1}`, `O_b = cΠ_b` and expand; the cross terms cancel. □
Verified on all 1680 defect-2 subsets at `u = 16, a = 6`, both families **[M]**.

**The right-hand factor is an `i−k=1` minor one rung down.** With `Π_j = (−1)^jσ_j(B²)`,
`Π_c² − Π_{c−1}Π_{c+1} = σ_c² − σ_{c−1}σ_{c+1} = W_{c,\,c−1}(B²)` at rung `u/2`, where `|B²| = p`.
Its index difference is **1 — odd** — which is exactly what the parity law was built to kill.

**Corollary 29.1.** At the level-2 shape `a = u/2 − 2` we have `p = a/2 − 1 = u/4 − 2 = 2^{κ−2} − 2`,
whose binary form is `1…10` and whose submasks are exactly the even integers. Theorem 19 then gives

`φ(W_{c,c−1}) = C(p,c)² + C(p,c+1)C(p,c−1) ≡ [c ⊆ p] + [c+1 ⊆ p][c−1 ⊆ p] (mod 2)`,

which equals `1` for **every** `c`: if `c` is even the first term is `1` and the second `0`; if `c` is
odd the first is `0` and the second `1`. Hence the Hankel minor never vanishes, and

> **no subset of antipodal defect `d = 2` lies in any `i−k=2` cell, at any rung.** □

(Index range: `c` runs `0 … p`, so `c ≤ p` throughout; at `c = 0` the minor is `Π_0² = 1 ≠ 0`
directly, and at `c = p` it is `Π_p² ≠ 0` since `Π_p` is the leading coefficient.)

**The hypothesis is sharp, not cosmetic.** Verified `p = 2^t − 2` for `t = 2…9`: all cells
nonvanishing. For `p` of other shapes the kill fails — `p = 5` leaves cells `c ∈ {2,3}` with no parity
information, `p = 9` leaves six, `p = 11` leaves eight **[M]**. So Corollary 29.1 is powered by the
**self-similarity of the level-2 shape down the tower** (`a = u/2−2` at rung `u` descends to
`p = u′/2−2` at rung `u′ = u/2`), which is the tower theorem's own content, not a generic binomial fact.

## 3. The general-`d` frame, and why the descent was necessary **[P] [M]**

Expanding `E_b = Σ_j Π_{b−j}C_{e,j}`, `O_b = Σ_j Π_{b−j}C_{o,j}` into the minor gives a bilinear pairing

> `W = Σ_{j<l} κ_{j,l}·D_{j,l}`, `κ_{j,l} = C_{e,j}C_{o,l} − C_{e,l}C_{o,j}`,
> `D_{j,l} = Π_{c+1−j}Π_{c−l} − Π_{c−j}Π_{c+1−l}`

— **the defect set's own minors against the paired part's Hankel minors.** At `d = 2` there is a single
term, which is why Theorem 29 is decisive. At `d = 4` there are three.

**Theorem 25 recurses into this frame.** At `d = 4`, `C_e = (1, e_2, e_4)`, `C_o = (e_1, e_3)`, and
`κ_{0,1} = e_3 − e_1e_2 = −W_{2,0}(Q)`. Verified on all 4480 defect-4 subsets **[M]**. By Theorem 25,
`W_{2,0}(Q) = 0` iff `σ_1(Q) = 0` or `σ_1(Q) ∈ μ_u`; the first needs `Q` antipodally closed (it is
antipodal-free by construction) and the second is barred by `|Q| = 4` even. **So the leading
coefficient of the `d = 4` form is never zero.** What is missing is control of cancellation among the
three terms — that, and not the leading term, is the obstruction.

**Why the mod-2 map at rung `u` cannot do this.** For `d` even, no odd number is a binary submask of
`d`, so `C(d, 2l+1) ≡ 0 (mod 2)` for every `l`, hence `φ(C_{o,l}) = 0`, hence `φ(κ_{j,l}) = 0` for all
`j,l`, hence `φ(W) = 0` **identically**. The parity law is not merely weak at these cells — it carries
zero information there, for structural reasons. **The gain in Theorem 29 came from applying parity one
rung down, to `Π`, rather than at rung `u`.** That is precisely what "descend the tower" had to mean.

## 4. Where maximality stands now

The two attacks cut transversally, so it is worth stating the open region as a product.

| | `d = 0` (lifts) | `d = 2` | `d ≥ 4` even | `d` odd |
|---|---|---|---|---|
| cells `k ∈ {0, a−3, a−2}` | in the locus | **excluded** (Thm 25/26/27, and Thm 29) | **excluded** (Thm 25/26/27) | impossible (`a` even) |
| all other `k` | in the locus | **excluded** (Thm 29) | **OPEN** | impossible (`a` even) |

At the prize shape `a = 126`: 125 cells, of which 3 are closed for every defect; 64 even defect classes,
of which `d=0` is the answer and `d=2` is closed for every cell. **Open region: 122 cells × 62 defect
classes**, down from the whole family two rounds ago.

Measured consistency at `u = 16, a = 6`: every `i−k=2` cell has locus of size 56 and **antipodal
defects present = `{0}`** — only lifts, exactly as Theorems 25–29 require **[M]**.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*` unchanged, `Λ_max` unchanged, no ledger row moves. Maximality is still open,
and closing it removes one of the handoff's four residuals without moving a bound.

**Proved [P]:** Theorem 28 and Corollary 28.1; Theorem 29 and Corollary 29.1; the bilinear expansion of
§3; `κ_{0,1} = −W_{2,0}(Q)` at `d=4` and its nonvanishing via Theorem 25; the identical vanishing of
`φ(κ_{j,l})` for even `d`.

**Measured [M]:** the factorization on all 8008 subsets; the `d=2` identity on all 1680 defect-2
subsets in both cell families; the parity kill for `p = 2^t−2`, `t = 2…9`, and its failure for
`p = 5, 9, 11`; the `d=4` identity on all 4480 defect-4 subsets; the defect census of every `i−k=2`
locus.

**Not claimed:**
- **`d ≥ 4` — open, and it is the bulk.** 62 of the 64 defect classes at the prize shape. The `d=4`
  case reduces to showing three terms cannot cancel; I have the leading term's nonvanishing and
  nothing about the other two;
- that the `d=2` argument suggests `d ≥ 4` is close — it does not; the single-term structure is what
  made `d=2` work, and it is gone at `d=4`;
- that Corollary 29.1 extends off the level-2 shape — §2 shows explicitly that it fails for `p` of
  other binary forms;
- any consequence for `δ*`, `Λ_max`, `ω_m`, the MCA line count, or the non-aligned sector.

**Note on method.** The useful move was noticing that `φ(W) = 0` at these cells is not bad luck but an
identity (§3), which said the mod-2 map had to be applied somewhere other than rung `u`. The factorized
form then said where: to `Π`, one rung down. The obstruction naming the remedy is the pattern worth
keeping from this round.
