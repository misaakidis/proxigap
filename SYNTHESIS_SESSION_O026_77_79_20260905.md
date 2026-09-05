# SAFETY(3), PROVED — synthesis of O026 §§77–79 (2026-09-05)

**Statement.** Let `h = 2^m ≥ 4`, `ζ = ζ_{2h}`, and let `T ⊆ ℤ/2h` be **pair-free** (no two elements `h` apart) with
`|T| ≥ 3`. Then

> ### `e₃(T) = Σ_{\{t,t',t''\} ⊆ T} ζ^{t+t'+t''} ≠ 0.`

Equivalently (§60(d)): no antipode-free subset of a smooth domain `μ_{2h}` of size `≥ 3` is a Newton eigenvector of `ζ ↦ ζ³`;
equivalently, the number of 3-subsets of `T` summing to `u` is never equal to the number summing to `u + h` for **every** `u`.
This is the safety half of the EF Proximity Prize (ePrint 2026/680). The prize's other half is not addressed.

Harnesses: `experiments/o026bn_mass_bound.py` (§77), `o026bo_mass_ten.py` (§78), `o026bp_safety3.py` (§79). All pass.

---

## 1. The proof in one page

Suppose `e₃(T) = 0`, `|T| = n ≥ 3`, `h` minimal (if `T` sits in one coset of `2ℤ/2h` then `T = x + 2T'` and
`e₃(T) = ζ^{3x}e₃(T')` at conductor `h`, so descend). Minimality makes `T` **mixed**: in §60(b)'s split
`T = 2A ⊔ (2B+1)` with `A, B ⊆ ℤ/h` pair-free, both halves are non-empty, `a = e₁(A)`, `b = e₁(B)`, and `e₃(T) = 0` is
**exactly** the pair of identities in `ℤ[ζ_h]` (`y = ζ²`)

> `(i) e₃(A) = −y\,a\,e₂(B)`,  `(ii) e₂(A)\,b = −y\,e₃(B)`.

**Step 1 — the mass is at most 12 (§77).** Newton says `e₃(T) = 0 ⟺ 2σ₃(f) = f(3p₂ − f²)`, `f = e₁(T)`. Evaluated at `ω^c`
for odd `c` and read as an inequality, `F(c)³ ≤ 3F(c)|P(c)| + 2F(3c)` with `F(c) = |f(ω^c)|`, `P(c) = \hat S(c \bmod h)` on
the shadow `S = T \bmod h`. **Multiply by `F(c)` before summing** — this is the whole trick, and it is what §76(e) said was
missing — so that what has to be controlled is `Σ_cF(3c) = Σ_cF(c)` (the map `c ↦ 3c` permutes the `h` odd residues) and not
`Σ_cF(3c)/F(c)`. With Parseval twice (`Σ F² = hn`, `Σ|P|² = hδ`, `δ` = the number of shadow points whose antipode is missing),
power mean, and Cauchy–Schwarz,

> `h\,n^{3/2} ≤ 3h\sqrt{nδ} + 2h\sqrt n`,  i.e.  **`n ≤ 2 + 3\sqrt δ`**,  and since `δ ≤ n`,  **`n ≤ 12`**.

**Step 2 — the mass is 6 or 10, and the halves are ≥ 3.** Mod 2 the configuration is its shadow and the pair equations become
`c(a) = aẼ`, `y\,c(b) = bẼ` with `c(u) = u³+σ₃(u)`, `Ẽ = e₂(A)+y\,e₂(B)`. Since `v(c(u)) ≥ 1` on units and `= v(u)` on
non-units, a unit half and a non-unit half are incompatible: `|A| ≡ |B| \pmod 2`, so `n` is even. `n ≡ 3 \pmod 4` is excluded
because the constant digit of `e₃` is `C(n,3)`; `n ≡ 0 \pmod 4` is excluded because then `E = 1+e₂` is a unit and
`v(e₃) = v(e₁) < ∞`. So `n ≡ 2 \pmod 4`. §75(e) gives `|A|,|B| ≥ 3`, hence `n ≥ 6`. **`n ∈ \{6, 10\}`.**

**Step 3 — six splits, six kills.** `(3,3)` at mass 6; `(3,7), (4,6), (5,5), (6,4), (7,3)` at mass 10.

* **`(3,3)`, `(3,7)`, `(7,3)` — the prime 2.** For a set `X` of size `m` with `x_o` odd elements,
  `\mathrm{digit}_0(e_k(X)) = C(m,k)` and `\mathrm{digit}_1(e_k(X)) = C(m−1,k−1)x_o`. Digit 0 of `(E)` is
  `[p≡3] + [q≡3]`, so both halves are `≡ 3` or both `≡ 1 \pmod 4`; and when both are `≡ 3 \pmod 4`, digit 1 of `(E)` is
  `x_o(A) + 1 + x_o(A) = 1 ≠ 0`. (This is §22's law, re-derived in two lines.)
* **`(4,6)`, `(6,4)` — a symmetric half (§78).** The duality `e_k(X) = y^{ΣX}e_{m−k}(X)^*` turns `(i)` into
  `e₂(B) = −y^{ΣA−1}a^*/a`, an algebraic integer of absolute value 1 everywhere, hence a **root of unity**; and `(ii)` with its
  conjugate into `b = y^m b^*`, i.e. **`B = m − B`**. A symmetric pair-free `B` of size `2ρ` has no fixed point, so
  `e₂(B)y^{−m} = ρ + Σ_{i<j}(y^{±g_{ij}} + y^{±d_{ij}})` with **no** exponent equal to `0` or `h/2` — its constant
  coefficient, which is its mean over the embeddings, is `ρ = 3`, while a real root of unity has `±1`.
* **`(5,5)` — the field (§79).** The same duality collapses `(i)`,`(ii)` to the single relation **`a\,b^* = y^{k}`**,
  `k = ΣA − ΣB − 2`. Newton in each half is `σ₃(a) = a\,u_A`, `u_A = a²−3Ẽ`, and `σ₃(b) = b\,u_B`, `u_B = b²−3y^{−1}Ẽ`.
  Applying `σ₃` to `a b^* = y^k` gives `u_A u_B^* = y^{2k}`; substituting `b^* = y^k/a` and clearing denominators,

  > `Ẽ^*·a·σ₃(a) = −Ẽ·y^{2k−1}`,  hence  **`|a_c|·|a_{3c}| = 1` at every embedding.**

  So `N = a\,a^*` (whose conjugates are the `|a_c|²`) satisfies `N σ₃(N) = 1`, hence `σ_9(N) = N`; it is also real. Since
  `\mathrm{ord}_h(3) = h/4` and `−1 ∉ ⟨3⟩`, the group `⟨9,−1⟩` has **index 2** in `(ℤ/h)^×`, and its fixed field is the unique
  real quadratic subfield **`ℚ(\sqrt2)`**. The mean identity gives `N + N' = 2|A| = 10` and the relation gives `N N' = 1`, so
  `N = x + v\sqrt2` with `x = 5` and `25 − 2v² = 1`: `v² = 12`. No rational solution. ∎

---

## 2. Why this is not a lucky accident

The `(5,5)` argument is **mass-specific and known to be so**. At `|A| = m` it asks for an `N ∈ ℤ[\sqrt2]` with trace `2m` and
norm 1, i.e. `v² = (m²−1)/2`. For `m = 3` that is `v = 2`, `N = 3 + 2\sqrt2 = (1+\sqrt2)²`, which **exists** — and the harness
finds exactly **six** pair-free 3-sets (up to translation) realising `|a_c||a_{3c}| = 1` at each of `h = 16, 32, 64`, against
**zero** 5-sets. So the argument does not prove too much: `(3,3)` genuinely needs the prime 2, and gets it.

The three instruments are independent of each other and none is a census:

| instrument | what it is | what it kills |
|---|---|---|
| archimedean | the `⟨3⟩`-orbit of embeddings closes, so the eigenvector equation is a growth statement; summed against `F(c)` | the mass, down to `≤ 12` |
| duality | `e_k(X) = y^{ΣX}e_{m−k}(X)^*` | turns `(4,6)` and `(5,5)` into root-of-unity statements |
| Galois / prime 2 | fixed fields, and two digits of the pair equations | the six surviving splits |

## 3. What this does to the old chain

G1 (the shallow carry) and G2 (odd–odd at a common exceptional depth) are **not solved**. They are **bypassed**: §77 leaves them
only finitely many masses to defend, and they have none. The same is true of the completeness link of `SAFETY.md` §7 and of
(MK) on mixed members in `SAFETY_CHAIN.md` §9 — both now carry closure blocks. The 3-adic route of §§61–72 stays closed
(§72's counterexample stands); §73–§76 stand as written, with §77 strictly superseding §76's bound (`9δ` against `(9h/4)δ`).
Nothing earlier is retracted by this arc; §§71–72's two refutations stand.

## 4. Reading order for a referee

1. `notes/PRIZE_PROOF_O026_20260902.md` §60(a),(b) — the exact zero, the split, the pair equations.
2. §75(a),(b),(e) — the mean identity, `e₂ ≠ 0`, `|A|,|B| ≥ 3`.
3. §76(a),(b) — `F`, `P`, `δ`, the two Parseval identities, the two `⟨3⟩`-orbits. §76(e) is the obstruction §77 removes.
4. **§77** — the mass bound and the case reduction.
5. **§78** — the duality, and the even splits.
6. **§79** — the `(5,5)` theorem, the self-contained mod-2 inputs, and the assembled proof.

Then run `python3 experiments/o026bn_mass_bound.py`, `o026bo_mass_ten.py`, `o026bp_safety3.py` (about 15 minutes in total).

*One expected oddity.* Every harness written before §77 — `o026b_spine_defect.py` through `o026bm_fourier_density.py`, and
`o026_radial_escape.py`, fifteen in all — still ends by printing **"Safety(3) is not proved; the prize is not proved."**
That line was accurate for the arc each of them records and has been left in place rather than rewritten, in keeping with the
corpus rule that a later statement wins and nothing is deleted. It is superseded by §79. The three harnesses of this arc print
the current status.

**Safety(3) is proved. The prize's other half is not addressed here.**
