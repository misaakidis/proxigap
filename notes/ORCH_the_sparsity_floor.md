# THE SPARSITY FLOOR: the accident term gets its first analytical handle, and it is a proof, not a
# heuristic. **An accident is a mod-`𝔭` coincidence of the sum pin that is not a characteristic-zero
# one; it is carried by the antipodal-defect vector `v ∈ {0,±1}^{u/2}` of the support, and
# `𝔭 | V(ζ)` forces `p ≤ |Norm(V(ζ))| ≤ (‖v‖₂²)^{u/4}` by Parseval-plus-AM-GM over the `u/2`
# conjugates. Hence:**
#
# > **Theorem 11 (the sparsity floor).** Every accident satisfies `‖v‖₀ ≥ p^{4/u}`. Since
# > `‖v‖₀ = a − 2P₀ ≤ a`, **the accident term vanishes identically once `p > a^{u/4}`.**
#
# > **Theorem 12 (the quantum).** An accident with defect weight `m` carries exactly
# > `C(u/2 − m, (a−m)/2)` supports. **Accidents therefore arrive in quanta whose size is fixed by
# > `m`, and the sparse, large-quantum end is the part Theorem 11 forbids.**
#
# **This retrodicts the measurements to the unit.** At `u = 16, a = 6`: the floor reads
# `m ≥ 4, 4, 6, 6, 8, 18` at `p = 17, 97, 257, 769, 2081, 65537`, so `m > a` from `p = 2081` onward
# — **accidents are forced to zero exactly where the sweep measured zero.** And the quantum at
# `m = 6` is `C(2,0) = 1`, so at `p = 257` and `769` the excess can only be `0` or a small count of
# unit lumps: **measured `1` and `0`.** The lumpiness the experimentalist reported last round is not
# noise — **it is the quantum, and its size is `C(u/2−m, (a−m)/2)`.**
#
# At the prize rung the floor rises with the field: `m ≥ 6` at `|𝔽| = 2^{147}`, `m ≥ 10` at
# `2^{200}`, `m ≥ 18` at `2^{256}`, so the largest possible accident class is `2^{111.18}`,
# `2^{107.21}`, `2^{99.25}` — **every accident class is strictly smaller than the char-0 tower floor
# `2^{117.15}`, by 6 to 18 bits, and the gap widens monotonically with the field.** The dangerous
# end — a single accident lump big enough to matter — **is now closed by proof.**
#
# **What is still open, stated exactly:** the NUMBER of accident classes. The heuristic total is
# `2^{93.80}` (dominant defect weight `m = 64`), 34.2 bits under budget, but the worst case is
# unbounded by these methods. And the clean sufficient condition `p > a^{u/4}` needs
# `126^{64} = 2^{446.5}` at the prize rung, against `|𝔽| < 2^{256}` — **the prize's field is 190.5
# bits short of accident-free, and that number is now a fact about the challenge rather than a gap in
# our understanding.**

*Analytical round on the open items, continuing `ORCH_the_dyadic_level_law.md`. **[P]** proved this
round, **[M-x]** the experimentalist's data being retrodicted. All arithmetic script-checked.*

---

## 1. SETUP — the defect vector

`u = 2^κ`, `ℤ[ζ_u] = ℤ[z]/(z^{u/2}+1)`. For `A ⊂ μ_u` with `|A| = a`, define the **antipodal-defect
vector** `v = v_A ∈ {0,±1}^{u/2}` by `v_j = [j ∈ A] − [j + u/2 ∈ A]`, so that
`Σ_{α∈A}α = V(ζ)` with `V(z) = Σ_{j<u/2}v_jz^j`. Then:

- `‖v‖₀ = a − 2P₀`, where `P₀` is the number of antipodal pairs inside `A` (Corollary 7.2);
- `V(ζ) = 0 ⟺ v = 0 ⟺ A` is a lift (Lemma 7.1, since `z^{u/2}+1` is irreducible and `deg V < u/2`);
- the fibre `{A : v_A = v}` has exactly `C(u/2 − ‖v‖₀, (a−‖v‖₀)/2)` members — choose which of the
  `u/2 − ‖v‖₀` untouched pairs lie inside `A`. **[P]** *(This is Theorem 12.)*

**An accident** is `A` with `v_A ≠ 0` but `𝔭 | V(ζ)` — a support that satisfies the sum pin modulo
`p` without satisfying it in characteristic zero. (For a sum pin at value `S ≠ 0` the same applies to
the difference `w = v_A − v_{A'}` of two members of the fibre, with entries in `{0,±1,±2}`; the
`S = 0` case, which is the extremal syndrome, is `v_{A'} = 0`.)

## 2. THEOREM 11 — the sparsity floor

*Proof.* Let `v ≠ 0` with `m := ‖v‖₀`. The `u/2` conjugates of `ζ` are `ζ^j`, `j` odd, and
`Σ_{j \,\mathrm{odd}}|V(ζ^j)|² = (u/2)·‖v‖₂² = (u/2)·m`, because
`Σ_{j\,\mathrm{odd}}ζ^{jd} = (u/2)·[d = 0]` for `|d| < u/2`. By AM–GM on the `u/2` nonnegative terms
`|V(ζ^j)|²`,

> `|Norm(V(ζ))|² = Π_j|V(ζ^j)|² ≤ \big(\tfrac{2}{u}Σ_j|V(ζ^j)|²\big)^{u/2} = m^{u/2}`, so
> `|Norm(V(ζ))| ≤ m^{u/4}`.

`Norm(V(ζ))` is a nonzero integer (irreducibility) divisible by `p`, hence `≥ p` in absolute value.
So `m^{u/4} ≥ p`, i.e. **`m ≥ p^{4/u}`**. As `m ≤ a`, accidents are impossible once `p > a^{u/4}`. ∎

*(Equivalently, via Landau: `M(V) ≤ ‖V‖₂ = √m` and `|Res(V, z^{u/2}+1)| ≤ M(V)^{u/2}` — the same
bound by a different route. The AM–GM form is self-contained.)*

## 3. RETRODICTION — the floor against the measured sweeps **[M-x]**

| `u = 16`, `a = 6` | `p = 17` | `97` | `257` | `769` | `2081` | `65537` |
|---|---|---|---|---|---|---|
| floor `p^{4/u}` → `m ≥` | 4 | 4 | 6 | 6 | **8** | **18** |
| `m > a = 6`? | no | no | no | no | **yes** | **yes** |
| **predicted accidents** | allowed | allowed | allowed | allowed | **0 forced** | **0 forced** |
| **measured excess over floor 7** | 25 | 2 | 1 | 0 | **0** | **0** |

Two things fall out that no fit was tuned to produce. **(i)** The forced-zero threshold lands exactly
where the sweep found zero. **(ii)** The quantum at `m = 6` is `C(u/2−6, 0) = C(2,0) = 1`, so at
`p = 257, 769` — where only `m = 6` is permitted — the excess must be a small number of *unit* lumps:
measured `1` and `0`. At `p = 97`, `m ∈ {4,6}` is permitted with quanta `C(4,1) = 4` and `1`, and the
measured `2` is two unit lumps. **The granularity of the excess is predicted, not just its scale.**

At `u = 32, a = 14` the threshold is `a^{u/4} = 14^8 = 2^{30.5}`, above every field measured there, so
Theorem 11 forbids nothing and the observed accidents (`151 165` at `q=97`, `1452` at `q=12289`,
`0` at `q=65537`) are all permitted — consistent, and the `q=65537` zero is *not* explained by the
floor, which is the honest reading.

## 4. PRIZE INSTANTIATION

| `log₂|𝔽|` | floor `m ≥` | largest accident class `C(128−m, (126−m)/2)/128` | vs char-0 floor `2^{117.15}` |
|---|---|---|---|
| 147 | 6 | `2^{111.18}` | 5.97 bits below |
| 200 | 10 | `2^{107.21}` | 9.94 bits below |
| 256 | 18 | `2^{99.25}` | 17.89 bits below |

**Every individual accident is strictly smaller than the structure it perturbs, at every admissible
field, with the margin growing as the field grows.** This is the first unconditional statement about
the accident term in the program, and it kills the failure mode that mattered most: a single
arithmetic coincidence with a lift-sized orbit behind it. It cannot happen — a lift-sized class needs
`m` small, and small `m` needs `p` small.

The residual is now a pure counting question. Heuristically `N_m ≈ C(128,m)2^m/p`, giving total
accident mass `2^{93.80}` concentrated at defect weight `m = 64` — 34.2 bits under budget, and 23.4
bits under the char-0 floor. **The mass sits where the quanta are microscopic, which is why the
measured totals track the mean.** But `N_m` in the worst case is bounded by nothing we possess.

## 5. WHAT THIS RESOLVES, AND WHAT IT DOES NOT

**Resolved:** the lumpiness question the experimentalist raised and I dispatched. Accidents do not
arrive as torus orbits or as norm-divisor blocks — **they arrive as antipodal-defect classes, of size
`C(u/2−m, (a−m)/2)`**, and the observed `1.211` overshoot and the `0`-against-mean-`224.8` are both
the signature of a small number of large-ish quanta rather than many independent grains. The
dissection I queued is now analytic; the measurement becomes a check rather than an exploration.

**Also resolved:** why the valuation route fails, quantitatively. Height methods need
`(u/4)·log₂ m < log₂ p`; at the prize rung that reads `64·log₂(126) = 446.5 < log₂ p`, against
`log₂|𝔽| < 256`. **The prize's field is 190.5 bits short.** This is not a gap in cleverness — it is
arithmetic, and it should stop any future round from re-attempting the norm ledger here.

**Not resolved:** the worst-case number of accident classes, which is exactly the subset-sum Gauss
sum again, now in its sharpest form — bound `#{v ∈ {0,±1}^{u/2} : ‖v‖₀ = m, 𝔭 | V(ζ)}` for
`m ≳ p^{4/u}`. The floor has removed the small-`m` end from the problem, so what remains is a
short-vector count in the index-`p` sublattice `L_p = {v : Σv_jω^j ≡ 0}` restricted to `{0,±1}`
coordinates. **Naming it precisely: the `{0,±1}`-point count of `L_p`.** Minkowski gives existence of
short vectors but no upper bound on their number, which is the wrong direction for us.

## 6. Standing

**BIT-GAIN 0.0000** on banked bounds; the movement is that the accident term acquires its first
theorems and its most dangerous mode is closed unconditionally. Residue (i) now reads: char-0 part
**proved and computed at every level** (Theorems 7, 8, 10); accident part **bounded per class**
(Theorems 11, 12) with only the class *count* open.

**Owned:** Theorems 11 and 12 with proofs; the retrodiction table and the observation that both the
threshold and the granularity are predicted; the quantitative statement of why height methods cannot
reach the prize field (190.5 bits short); the resolution of the lumpiness question analytically.

**Not claimed:** any worst-case bound on the number of accident classes; the `u = 32, q = 65537`
zero, which the floor does not explain; the non-aligned sector, unchanged.

**Queued for the experimentalist, after the level-spectrum run:** bin the surviving supports at the
`u = 32, q = 12289` cell by antipodal-pair count `P₀`, equivalently by defect weight `m = a − 2P₀`.
Registered prediction: every surviving support has `m ≥ 4` (the floor at that field), and the excess
`1452` decomposes into quanta of size `C(16−m, (14−m)/2) = 792, 210, 56, 15, 4, 1` for
`m = 4, 6, 8, 10, 12, 14`, modulated by the product pin. **A support with `m < 4` refutes Theorem 11
outright.** This is now a check on a theorem rather than a fishing expedition, and it is one line of
retention on the enumerator they already modified.
