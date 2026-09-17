# The representation dictionary: every classical instrument, and the one fact the domain supplies

*2026-09-17. Harness `experiments/ns1003fd_repdict.py` (`PASS D1 … D8`, 3 s, stdlib). Written in
answer to "`SU(n)`, spin group, representation theory — a fresh idea using the prize domain".
**The answer is that the import is not fresh: it is the corpus, renamed.** One genuine correction
and one genuine load-bearing fact fall out. **`(K1)`, `(KS)` and the prize are not proved.**

---

## 0. The verdict first

`SU(n)` / spin / representation theory is the **seventh** structure-theory import this session
(slopes, consimilarity, spinors, real structures, Jordan type, antilinear maps, now `SU(n)`). Like
the other six it does not degenerate — it *lands*, exactly, on objects the corpus already carries
**PROVED**, under different names. The table is the deliverable.

| classical instrument | what it becomes at our `g` | corpus name | status |
|---|---|---|---|
| `e_j(T) = \mathrm{tr}\,Λ^j(g)` — the `j`-th **fundamental character** of type `A_{n−1}` | the locator coefficient itself | R204, `notes/exterior_algebra_levels.md:57` | banked **as a naming** |
| **Weyl character formula** (bialternant) | `\det(z_a^{μ_b}) = e_j(T)·\mathrm{Vand}`, `μ = \{0..n\}∖\{n−j\}` — an `n×n` **minor of the `H`-point DFT matrix** | "DFT minor" (25 files), Chebotarev/Frenkel (123 files) | banked |
| **λ-ring / Adams `ψ²`** | the fold `V = T \bmod h`, and `(−1)^ie_i(T)^2 + 2Φ_i = (−1)^ie_i(V)` | `M.frobenius_identity_minimal_terms_always_tie` | **PROVED**, with its own failure rider |
| **half-spin characters** | `E_T(1)` and `E_T(−1)`; product `= ∏_{v∈V}(1−ζ_h^v)` | `M.fold_forgets_the_section` at `X = 1` | banked |
| **root-system regularity** | fold-injectivity `⟺` no root of `A_{n−1}` takes the value `−1` at `g` | *new wording*, same hypothesis | D4 below |
| **Brauer / `χ(g) ≡ χ(1) \bmod 𝔭`** | `e_j ≡ \binom nj \bmod 𝔭`, and its exact refinement `e_j = Σ_i(−1)^iN_i𝔭^i` | `M.binomial_form`, THE OCTAVE CHAIN | **PROVED** |
| **`SU` vs `U`** | `\det g = ζ^{σ(T)}`; the determinant condition is `σ(T) ≡ 0` | the Klein gate's `σ(U) = m − h` | banked |

Nothing in the list is new mathematics. What *is* worth keeping is §2 and §3.

**Fence.** D1, D2, D6 verify the first, second and fourth rows as exact identities. **The prize is
not proved.**

---

## 1. A correction: the fold is the **central twist**, not the Galois involution `[X]`

I asserted, mid-derivation, that `τ : ζ ↦ −ζ` generates `\mathrm{Gal}(K/ℚ(ζ_h))` and therefore that
`e_j(T)^2` is the relative norm and descends to `ℤ[ζ_h]`. **The harness refuted it at `h = 4` on the
second set it tried** (`412` witnesses in total, D5c).

The two maps are different:

- `t ↦ t + h` multiplies every eigenvalue by `−1`. That is the **central twist** `g ↦ −g` in
  `U(n)`. It gives `e_j(T+h) = (−1)^je_j(T)` (D5a `[P]`) and it is **not a field automorphism**.
- The Galois involution of `K/ℚ(ζ_h)` is `ζ ↦ ζ^{h+1}`, which on the index set shifts **only the odd
  elements** of `T` by `h` (D5b `[P]`).

Consequently `e_j(T)^2 ∉ ℤ[ζ_h]` in general (`1 + ζ` squares to `1 + 2ζ + ζ^2`), while the relative
norm `e_j(T)·τ(e_j(T))` does descend (D5d `[P]`).

This is the trap `corpus/graph/formulas/safety_chain.json:823` already names: *"corrects the reading
`σ_{n+1}` realizes `ζ → −ζ`, which is true only on the generator. The correct statement is a new
instrument: the position-parity splitting."* **Fourth trap for the briefing.**

**Fence.** D5a, D5b, D5d verified; D5c is the refutation, asserted. **The prize is not proved.**

---

## 2. Fold-injectivity is a root-system condition `[P]`

The roots of `\mathfrak{gl}_n` take the values `z_a/z_b` at `g`. So, with `z_a = ζ^{t_a}`:

> **`T` is fold-injective `⟺` no root takes the value `−1` at `g` `⟺` the anticommutator
> `X ↦ gX + Xg` is invertible on `M_n(ℂ)` `⟺` `\mathrm{Res}\bigl(P(X),P(−X)\bigr) ≠ 0`,**

where `P(X) = ∏_{t∈T}(X − ζ^t)`. Verified on `900` sets, `591` free / `309` not, all three conditions
agreeing every time (D4).

Why this is worth writing down and why it is **not** a route:

$$\mathrm{Res}\bigl(P(X),P(-X)\bigr)\;=\;2^n\Bigl(\textstyle\prod_a z_a\Bigr)\prod_{a<b}(z_a+z_b)^2 .$$

So the **hypothesis** of `(K1)` is one polynomial non-vanishing in the `e`-vector, and the
**conclusion** is another polynomial non-vanishing in the *same* `e`-vector. `(K1)` is therefore a
Nullstellensatz statement — `V(e_j) ⊆ V(\mathrm{Res})` inside `μ_H^n` — and the root system supplies
the geometry but no certificate. It says what the problem is; it does not move it.

**Fence.** D4 verified; the resultant identity is classical. **The prize is not proved.**

---

## 3. What the prize domain actually supplies `[P]` — and it is everything

The question behind the session — *"there must exist a structural ideal property provided by the
prize domain"* — now has a sharp answer, and the harness makes it a theorem rather than a slogan.

> **`(K1)` is FALSE at every conductor with an odd prime factor.**
> For odd `p ∣ H`, the set `T = \{0, H/p, 2H/p, …, (p−1)H/p\}` is **fold-injective** (an antipodal
> pair needs a difference `H/2`, and `H/2` is never a multiple of `H/p` for odd `p`) and has
> `e_1(T) = Σ_{i<p} ζ_p^{\,i} = 0`.

Witnessed at `H = 3, 6, 12, 24, 48, 5, 10, 20, 40, 80, 7, 14, 28, 56, …` — every `H = p·2^a`
tested (D7a). Against which:

| conductor | pair-free sets | vanishing `e_j` |
|---|---|---|
| `H = 8` | `72` (full census) | **0** |
| `H = 16` | `6\,544` (full census) | **0** |
| `H = 32` | `4\,000` (sample) | **0** |

So the two-power hypothesis is not a convenience of the setting — **it is the entire content of
`(K1)`**, and its name in the corpus is already **Lam–Leung at `p = 2`**: a vanishing sum of
`2`-power roots of unity is an `ℕ`-combination of antipodal pairs, i.e. `N_c = N_{c+h}`.

This closes the "ideal property" question in the honest direction. The domain property is *exactly*
Lam–Leung; there is no second, unexploited one hiding behind `SU(n)`. Every instrument in §0's table
is conductor-agnostic, which is precisely why each one stops before the finish line: **an instrument
that would prove `(K1)` must fail at `H = 6`, and none of them can tell `H = 6` from `H = 8`.**

**That is the acceptance test for any future import.** Ask of any proposed tool: *does it know the
conductor is a power of two?* If not, it cannot close `(K1)`, whatever else it does.

**Fence.** D7a, D7b, D7c verified. The `H = 32` row is a sample, not a census. **The prize is not
proved.**

---

## 4. The single failure mode: in `𝔽_2` a tie is always a cancellation `[P]`

Every instrument in §0 reduces `(K1)` to a valuation comparison, and every one of them is defeated
at the same step. D8 isolates it:

> **A sum of `r` terms of equal valuation `μ` in `𝒪_K` has `v > μ` if and only if `r` is even.**
> Verified on `2\,160` odd-`r` and `2\,160` even-`r` trials at `h = 4, 8, 16`, no exceptions.

The reason is one line: the residue field of `𝔭 = (1−ζ)` is `𝔽_2`, whose only unit is `1`, so every
term of minimal valuation contributes residue `1` and the residue of the sum is `r \bmod 2`. **There
is no genericity to appeal to.** This is `THE_OCTAVE_CHAIN` L11 (*"the tropical step is never
faithful at a tie"*, `300/300`), and it is the shared failure point of:

- **the binomial form** — `v(e_j) = \min_i(h\,v_2(N_i)+i)` holds *when the minimum is unique*; the
  `17` counterexamples at `h = 32, 64` are ties (`M.binomial_form`'s `why_closed`);
- **the Frobenius/Adams descent** — `M.frobenius_identity`'s own rider is *"the minimal-valuation
  terms of `Φ_j` **always** tie"*;
- **the decimation merge** (§80) — *"an odd number of minimal terms decides exactly"*, deciding only
  `62.5\% → 33.6\%` of windows from `h = 8` to `128`;
- **the Merkle recursion** — L12's parity gate, which L13 shows **never fires**, because palindromy
  forces `t(β) = t(γ)` at every tie.

So the ties are not bad luck: **L13 proves they are structurally imposed.** Three independent exact
identities, one obstruction, and a proof that the obstruction is not removable by a better choice of
identity.

**Fence.** D8 verified; L11/L12/L13 and §80 are cited from `THE_OCTAVE_CHAIN` and `STATE.md:105`, not
re-proved here. **The prize is not proved.**

---

## 5. What this leaves

Unchanged and still open: `(D)` (ledger #33), `(DEPTH2)` (ledger #36), `(DAP)` on the non-reflective
self-conjugate locus, and `(KS)`'s `j`-indexed monovariant. `(K2)` remains ordinary work.

What is new for the next agent is a **negative filter that is cheap to apply**: §3's acceptance test.
Seven imports have now been tried and seven have failed, and §3 explains why in one sentence — they
are all conductor-agnostic. A tool that does not distinguish `H = 6` from `H = 8` cannot close
`(K1)`. The surviving candidates are therefore the ones that are *about* `2`-power structure:
Lam–Leung itself, the binomial form's `N_i \bmod 2`, and the corner's `𝔽_2[w]/(w^h)` chain ring —
all three of which are already inside the corpus, and all three of which stop at §4's tie.

**Fence.** §5 is orientation, not a result. **The prize is not proved.**
