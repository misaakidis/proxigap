# PRIZE ROUND 550 — `j = 3` reduced to a **char-0 TIV**: the mass sieve kills `m ≡ 0 (4)` (closing `(8,3)`), the monomial branch dies on the `⟨3⟩`-octave tower (mass ≤ 3), and the residue is one ambiguous-ideal unit equation over `ℚ(√−2)`

**2026-08-27. Horizon route, symbolic — closing `j = 3` by the family closure.** The user's three
signals were exact: the closure runs on the **two towers** — the fold (`⟨2⟩`, the octaves) and the
Galois `⟨3⟩`-tower over `ℚ(√−2)` (the octave's companion) — the residue is **TIV-shaped** (a unit
multiplying one ternary encoding to another), and both the sieve and the final object are
syzygy-calculus food. Checks: scratchpad `r550_checks.py` (all four pass; the Newton form 200/200
exact in `ℤ[ζ_{32}]`).

---

## 1. The Newton descent: `j = 3` is a unit equation `[P]`

Newton's identity `p_3 = e_1p_2 − e_2p_1 + 3e_3` with `p_3 = σ_3(e_1)` (cubing is Galois) and
`p_2 = e_1(πU)` (squaring is the fold) gives, **identically**,

> `σ_3(e_1(U)) = e_1(U)·\big(e_1(πU) − e_2(U)\big) + 3e_3(U)`,

so `e_3(U) = 0 ⟺ σ_3(e_1) = e_1·ε` with `ε := e_1(πU) − e_2(U)`. Since `σ_3` preserves norms,
`N(ε) = ±1` with `ε` integral: **`ε` is a global unit**, and `∏_{l<d}σ_3^l(ε) = 1`
(`d = 2^{k−2} = \mathrm{ord}\,σ_3`). In encoding terms: **a unit multiplies the weight-`m`
ternary vector `e_1(U)` to the weight-`m` ternary vector `e_1(3U)`** — the TIV shape, in
characteristic zero, at the unit level.

## 2. The mass sieve `[P]` — `(8,3)` closes

`σ_3` preserves `v_𝔮`, so `v(ε) = 0`: the leading digit of `ε = e_1(πU) − e_2(U)` must be 1.
Leading digits are Lucas: `ε ≡ m − \binom m2 \pmod 𝔮`, and `(m − \binom m2) \bmod 2` by
`m \bmod 4` is `0, 1, 1, 0`:

> ### `e_3(U) = 0` forces **`m ≡ 1` or `2 (mod 4)`**. The case `m ≡ 3` is consistent (Lucas already makes `e_3` a unit there); the new kill is **`m ≡ 0 (mod 4)` — every such cell at every conductor, including `(8,3)`, is closed.**

## 3. The monomial branch dies on the `⟨3⟩`-tower `[P]` — torsion is conductor-8, mass ≤ 3

If `ε = ±ζ^a`, then `e_1(3U) = e_1(U + a)` or `e_1(U + a + h)`, and **`e_1`-injectivity on
pair-free configurations (B135)** upgrades the value equation to a set equation: `3U = U + a`.
Then: pair-free sets have **trivial stabilizer** (every nontrivial subgroup of `ℤ/2^k` contains
`h`, and `U + s = U` would force antipodes), so iterating `d` times gives `a` even; translating
by the fixed point `a/2` gives `3V = V`: `V` is `⟨3⟩`-invariant. For `k ≥ 4` **every odd
`⟨3⟩`-orbit contains its antipode** (`v_2(3^{2^{k−3}} − 1) = k−1`, so `3^{2^{k−3}}x = x + h`;
verified `k = 4..7`), so `V` has no odd addresses and descends; the descent bottoms at
conductor 8, whose `⟨3⟩`-invariant pair-free sets have mass ≤ 3 (enumerated; max mass **3 at
every conductor**, e.g. scaled copies of `{0,1,3}`):

> ### The affine/torsion stratum has mass ≤ 3 — dead for every open cell. This is R405's "sporadics = torsion" as a theorem for `j = 3`: the only configurations whose encodings are `σ_3`-eigenvectors with **monomial** eigenvalue are the conductor-8 octave residues.

## 4. The residue: one ambiguous ideal over `ℚ(√−2)` `[P]`

What remains of `j = 3`: `m ≡ 1, 2 \pmod 4` with `ε` a **non-monomial** unit. Then `(e_1)` is a
`σ_3`-stable (ambiguous) ideal of the cyclic extension `ℚ(ζ_n)/ℚ(√−2)` (the fixed field of `σ_3`
— R545). Invariant ideals factor as (ideal from below) × (ramified part), the ramified part is
`𝔮^{e}` — and **both class numbers are 1** (`h(ℚ(√−2)) = 1`; `𝔮 = (w)` principal), so exactly:

> ### `e_1(U) = g·w^{e}·μ` with `g ∈ ℤ[\sqrt{−2}]`, `μ ∈ ℤ[ζ]^×` — whence the **odd part of `N(e_1(U))` is a perfect `2^{k−2}`-th power** (`= |A² + 2B²|_{odd}^{2^{k−2}}`).

At the terminal conductor 256 that is a perfect **64th power** — an exact arithmetic certificate
against a weight-`m` ternary vector, decidable per cell by the syzygy calculus and screaming
implausibility structurally (the constraint is `2^{k−2}` multiplicative digits deep). The two
towers meet here: the fold supplies the ternary encoding (`⟨2⟩`, injectivity), the `⟨3⟩`-tower
supplies the descent to `ℚ(√−2)`; `3` and `2` generate everything (`(ℤ/2^k)^× = ⟨−1⟩×⟨3⟩`).

## 5. Status of `j = 3` after this round

| masses | status |
|---|---|
| `m ≡ 3 (4)` | alive by Lucas (`e_3` a unit) — never vanishes `[P]` |
| `m ≡ 0 (4)` | **closed this round** (§2) `[P]` |
| `m ≤ 7` | closed (B148) `[P]`; `(6,3)`'s certificate stands within `m ≡ 2` |
| `m ≡ 1, 2 (4), m ≥ 9` | reduced to §4's ambiguous-ideal equation: `e_1(U) = gw^eμ` with non-monomial `μ`-twist and perfect-power norm |

## 6. Fences

§1–§3 are proved (with the four machine checks as confirmation); §3 uses B135's injectivity,
which is proved-and-banked. §4's factorization is standard ambiguous-ideal theory correctly
instantiated (cyclic extension, both class numbers 1, unique ramified prime); its **use** —
killing the residual branch — is open. The palindrome adds `e_{m−3}(U) = 0` for free but no new
constraint (it is `e_mσ_{−1}(e_3)`). Higher odd `j` should follow the same pattern with
`σ_j`-towers (fixed fields vary with `j mod 8`); not done here. **The prize is not proved.**

## 7. Next

**(a)** Kill §4's residue: the perfect-power norm constraint vs the ternary encoding — likely via
the `w`-adic digit stream of `g·w^eμ` against the weight-`m` support (the syzygy calculus at the
unit level), or via Ennola-type relations bounding which cyclotomic units can twist ternary to
ternary; **(b)** replicate the round for `j = 5, 7` (the `σ_5, σ_7`-towers — fixed fields
`ℚ(i)`-adjacent by `j mod 8`) to see the general odd-`j` machine; **(c)** then the general
even-`j` cells via `O_j`-factoring plus these odd results.
