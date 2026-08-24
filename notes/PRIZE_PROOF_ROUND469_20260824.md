# PRIZE ROUND 469 — the horizon end proved for half its configurations, at every pencil

**2026-08-24. Analytical + confirming checks.** Executes R468's target: fold the horizon end into
the proved region. Result — a complete elementary proof of the horizon-end nonvanishing whenever the
two missing cells lie at **odd distance**, for *every* alive pencil including the equator. This
strictly strengthens R467 (which had only `j ≡ 1 mod 4`), and isolates the residue exactly.

---

## 1. Three identities `[P + M]`

**(i) Frobenius on the Pell equation.** Reducing `D_e² − y·D_o² = G_{fold}` mod 2 and using
`(Σa_iy^i)² = Σa_i²y^{2i}`, the parities separate and coefficientwise

> ### `e_j(T)² ≡ e_j(\bar T) \pmod 2` for odd `j`

(`T` fully pair-free, `\bar T = π(T)` its folded image). `[M]` confirmed exactly at `n = 32`.

**(ii) Complement inversion, exactly.** Since `\bar T` misses exactly `a` points of `μ_h`
(R467's sixth face of the rung),
`E_{\bar T}(y) = (1−y^h)/∏_{i≤a}(1−b_iy)`, so for `l < h`

> ### `e_l(\bar T) = (−1)^l·h_l(b_1,…,b_a)` — the **complete homogeneous** symmetric function of the **missing** cells.

`[M]` confirmed exactly. *The horizon end's data is the `a` missing cells, and it enters through
`h_l`, not `e_l`.*

**(iii) The depth, in closed form.** At `a = 2` with `b_2/b_1 = ζ_h^c`,
`h_j(b_1,b_2) = b_1^j(w^{j+1}−1)/(w−1)`, so the lowbit law gives

> ### `v_{𝔮_1}(h_j) = 2^{v₂(c)}·(2^{v₂(j+1)} − 1)`.

`[M]` confirmed (measured in level-0 units, i.e. `2×` this, since `v_{𝔮_0} = 2v_{𝔮_1}`), with
saturation exactly where the value reaches `v_{𝔮_1}(2) = h/2`.

## 2. The theorem `[P]`

> ### **Horizon end, odd case.** Let `T` be fully pair-free at rung `a = 2`, with missing cells at **odd distance** (`c` odd — equivalently `σ(T)` odd). Then `e_j(T) ≠ 0` for **every** alive pencil `j`, including the equator.

*Proof.* By (iii) with `v₂(c) = 0`: `v_{𝔮_1}(h_j) = 2^{v₂(j+1)} − 1 < 2^{k−2} = h/2 = v_{𝔮_1}(2)`,
since `v₂(j+1) ≤ k−2` for `j ≤ m`. So `h_j ∉ 2·ℤ[ζ_h]`, hence by (ii) `e_j(\bar T) ≢ 0 (mod 2)`,
hence by (i) `e_j(T)² ≢ 0 (mod 2)`, so `e_j(T) ≠ 0`. ∎

Four lines, from three identities, each elementary. **It covers half of all horizon-end
configurations (odd distance) at all pencils** — where R467's cascade covered `j ≡ 1 mod 4` only —
and the two results agree on their overlap because odd distance ⟺ `σ(T)` odd.

## 3. The residue, exactly `[O]`

> missing cells at **even** distance (equivalently `σ(T)` even).

Then `v_{𝔮_1}(h_j) ≥ h/2`, so `e_j(T)² ≡ 0 (mod 2)`: the condition is **deep** (`v_{𝔮_0}(e_j(T)) ≥ h/2`)
but not thereby zero, and the product formula's cap (`≤ h·log₂C(m,j)`) leaves room. So the residue
is a *depth* question at a specific locus, on an explicit two-parameter object — the smallest open
statement in the chain, and the same shape as the equator's difficulty everywhere else.

Note the mechanism at the boundary: `2^{v₂(j+1)} − 1 < h/2` **always** holds, so it is *only* the
factor `2^{v₂(c)}` that can push the depth over — i.e. **the obstruction is entirely the 2-adic
closeness of the two missing cells.** Deep-in-the-tree missing pairs are the hard case, which is the
same "ties are tree coincidences" phenomenon as items 42–43.

## 4. Owed

(i) The even-distance case: iterate the argument, using that `h_j` for even `c` is `2 ×` (a
level-down `h`-value) — the recursion should terminate since `π(\bar T) = μ_{h/2}` entirely (nothing
missing two levels up); (ii) then rung `a > 2` (the `a`-parameter `h_l`); (iii) then the middle
strata, whose two boundary conditions are now both proved-or-transportable.

## Fences

§1's three identities are proved and machine-confirmed. §2 is a complete proof of the stated case.
§3 is the honest residue. **The prize is not proved.**
