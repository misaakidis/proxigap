# THE PRIZE, RIGOROUSLY — ROUND 6: the book and the cloud — the prize in canonical form
**2026-08-14.** Round 6, same discipline: derive the chains end-to-end on paper, then test the
survivors. Three chains were derived; two became theorems, one died an instructive death, and the
registered measurement (the projected torsion cloud) found — and then fully explained — a
resonance mechanism in the wild:

> **Theorem P-F1 (the book).** In the screen `𝔽^{2s}`, the rank-one locus is the union of the
> `q+1` **pages** `W_γ = {(u,v): u+γv=0}` (`γ ∈ 𝔽_q`, plus the page at infinity `{v=0}`), meeting
> pairwise only at the **spine** `0`; every page is **Lagrangian** for `ω = u·v′ − u′·v`; and under
> `𝔽^s ≅ 𝔽_{q^s}` the book is exactly the set of **𝔽_q-rational directions** `ℙ¹(𝔽_q)` inside the
> Desarguesian spread `ℙ¹(𝔽_{q^s})` of the plane `(𝔽_{q^s})²`.
> **Theorem P-F2 (canonical form).** The safe half of the prize is equivalent to: *for every pair
> of `s×(t+1)` Hankel matrices `(H_A,H_B)`, the projection `D ↦ (H_A D, H_B D)` of the fixed
> torsion cloud occupies at most `2^{127}` affine pages off the spine.* **No functions remain**:
> a fixed cloud, a fixed book, an adversarial Hankel pair.
> **Theorem P-F3 (coset fusion / quotient descent).** Monomial lines whose exponents reduce below
> `k` mod `h` (`μ_h ≤ μ_n`) are per-coset codewords; their occupied pages are the coordinate-ratio
> slopes of the **descended line on the quotient circle** — resonant slopes are short sums of
> roots of unity, `γ = −(ε^a−ε′^a)/(ε^b−ε′^b)`.

All verified (`experiments/prize_round6_20260814.py` → `data_prize_round6.txt`): exhaustive over
the full 8008-point cloud at `n=16` and sampled+planted at `n=32`; the fusion law matched **to the
element** (pages, occupancies, spine). **The prize is not proved.** HANDOFF untouched.

---

## 1. Theorem P-F1 — the book

Pages meet pairwise at the spine only: `u=−γv=−γ′v ⟹ (γ−γ′)v=0 ⟹ v=0 ⟹ u=0`. So **the two-point
principle is now literal geometry**: a cloud point off the spine lies on at most one page — one
slope per divisor. Each page is Lagrangian: `ω((−γv,v),(−γv′,v′)) = −γv·v′+γv′·v = 0`; across
pages, `ω = (γ′−γ)(v·v′)` (verified, 200/200 catch pairs). Identifying `𝔽^s` with the field
`𝔽_{q^s}`, scalar multiplication by `γ ∈ 𝔽_q` is `𝔽_{q^s}`-linear, so each page is a *line* of the
affine plane `(𝔽_{q^s})²` through the origin — and the book is the sub-pencil of the `q^s+1`-member
Desarguesian spread with slope in `ℙ¹(𝔽_q) ⊂ ℙ¹(𝔽_{q^s})`. **The adversary can only catch cloud
points sitting in rational directions: `q+1` of the `q^s+1`.** The season's contact/Legendrian
front is this book, linearized: pages = Legendrian fibers, occupancy = witness multiplicity.

## 2. Theorem P-F2 — canonical form

(⇒) Every window pair arises from a line: `f ↦` high band is onto `𝔽^L` (Vandermonde
triangularity) with fibers = code cosets, and length-`L` windows ↔ `s×(t+1)` Hankels bijectively.
The adversary's entire freedom *is* a Hankel pair. (⇐) By the divisor identity (Round 4 D1,
Round 5 E4, re-verified **exhaustively** here — all 8008 divisors on one family plus 2000 random
`(T,γ)` pairs, no exceptions): `γ` close via `T` ⟺ `u_T+γv_T = 0`. Bad further requires a
non-mutual witness = an **off-spine** catch (P-E2). Hence `B ≤` occupied affine pages. ∎

**The dictionary** (each entry measured): spine = mutual witnesses, and *spine occupied ⟹ all `q`
slopes close* (a mutual `T` explains every combination); page at infinity = `f₂`'s one-sided
witnesses; page `0` = `f₁`'s. When the spine is empty, `B_book` = the closeness set exactly —
verified `5/5` families at `n=16` by an independent exhaustive codeword scan.

## 3. The measurements (registered Round-6 target (i))

Exhaustive cloud, `n=16, k=2, t=10, s=4` (8008 divisors, screen `𝔽^8`, cone density `q^{−3}`):

| family | spine | ∞ | catches | B | notes |
|---|---|---|---|---|---|
| random | 0 | 0 | 0 | 0 | cone density is real; 30/30 random lines have `B=0` |
| planted `t+1` | 0 | 462 | 11 | 11 | occupancy all `1`; `462 = C(11,5)` = `f₂`'s witnesses vs `𝟙` |
| monomial `(9,5)` | 0 | 0 | 168 | 5 | the fusion law, below |
| degenerate | 0 | 0 | 8008 | 1 | `H_B=2H_A` exact; whole cloud folds onto page `48=−1/2` |
| one-sided | 0 | 0 | 1 | 1 | corrupted codeword: one catch on page `0` |

**Injectivity**: zero collisions in *every* family — `π` is injective on the entire cloud, even
under the degenerate rank-`s` folding (image rank `4 = s`, others `8 = 2s`). (`n=32` sampled runs
show 16–18 repeats = birthday duplicates of the *sampling* over the 10.5M cloud, expected ≈19 —
not projection collisions.) The affine-collapse family in book coordinates is one picture: **the
whole cloud on one page.**

## 4. Theorem P-F3 — coset fusion, found in the wild and then proved

The monomial `(x⁹,x⁵)` at `n=16` occupied pages `{0,21,23,74,76}` with occupancies
`{56,28,28,28,28}`. Derivation: on each coset of `μ₄ ≤ μ₁₆` (`x⁴ = ε`), `x⁹ = ε²x` and `x⁵ = εx`
— **both codewords per coset**. So `g_γ = ε(ε+γ)·x` per coset; two cosets fuse onto one codeword
⟺ `ε(ε+γ) = ε′(ε′+γ)` ⟺ **`γ = −(ε+ε′)`**. Predicted pages `{−(ε+ε′)}` over pairs in
`μ₄ = {1,22,75,96}`: `{0,21,23,74,76}` — **exact match**; occupancy `C(8,2) = 28` per fused pair
(witness = any 10-set containing the 8-bead complement), doubled at page `0` (two antipodal
pairs): `56` — **exact**. All five pages non-mutual (`f₁` restricts to *different* codewords on
the fusing cosets), hence genuinely bad: `B = 5`.

At `n=32`, `(x¹⁷,x⁸)` with `μ₈`-cosets (`17≡1, 8≡0 mod 8`): `f₁ = ε²x`, `f₂ = ε` per coset — the
**pair** is per-coset explained, so the 4 coset-complement divisors (`|T| = 24 = t`) are **spine
points** (verified 4/4), and by the dictionary *every* slope is close — the independent scan
confirms `B_close = 97/97`, each slope at distance exactly `23–24` via one coset. The sampled
catches (50/20000, all on page `0`) are `f₁`'s one-sided witnesses. **The smooth domain is the
mechanism, at bead level**: subgroup structure converts monomials into piecewise codewords; the
line descends to a *localized pair on the quotient circle* `μ_m`, where Theorems I/II govern —
resonant pages are coordinate-ratio slopes of the descended line, i.e. **ratios of differences of
roots of unity: short vanishing sums**. Round-6 target (iii) is realized: the m-term law
(Rounds 2–3) prices exactly these pages, and the tower self-similarity ("the tower resonates with
itself") is now a *domain-side* statement.

## 5. The Weil route, derived to its death (registered target (ii))

Witnesses of page `γ` = points of `μ_n^t` on the determinantal slice `rank[u;v] ≤ 1`. Subgroup
character sums give main term `C(n,t)·q^{−(s−1)}`; at `s*` per rate this is `qμ`:
`2^{−30.6} / 2^{−67.2} / 2^{−15.9} / 2^{+115.9}` — **exactly Round 2's `E[B⁺]` ledger**, so the
random-projection model and the second-moment computation are one number (rate 1/16 keeps its
11.1-bit slack). The route dies at the error term: (a) over `𝔽̄_q` *every* torus point is torsion
— no Manin–Mumford/Laurent skeleton exists; only Frobenius distinguishes `μ_n`; (b) generic
Deligne bounds need the cohomology of a slice **singular along the spine preimage** with degree
growing in `n` — the constants swamp `2^{127}`; (c) the workable fragment is precisely the
unit-coefficient degeneration = the m-term law, where Round 3 already lives. **Closed as generic
machinery; the arithmetic door (heights, towers) remains the open one.**

## 6. Round 7 registration

(i) **The game is now linear algebra**: search directly over Hankel pairs (not functions) at small
instances to maximize occupied pages — is `t+1` the true adversarial max at radius `t` past the
cube-root regime? (ii) **The rationality tax**: a catch forces the direction of `(u,v)` into
`ℙ¹(𝔽_q) ⊂ ℙ¹(𝔽_{q^s})` — `q+1` of `q^s+1` directions; quantify the repulsion as the divisor
moves (the two-generator orbit machinery, now with exact coordinates). (iii) **Fusion beyond
monomials**: P-F3's descended-line picture suggests the general resonant sector is "lines that
descend along the subgroup tower" — classify which Hankel pairs descend, and price each floor of
the tower by the m-term law.

## 7. Fences

P-F1/P-F2 are complete proofs (linear algebra plus the divisor identity, itself re-verified
exhaustively at a second instance here); the spread identification is standard. P-F3 is proved for
monomial lines with exponents reducing below `k` mod `h` and verified to the element at two
instances; its "general descended sector" reading is a registered direction, not a theorem. The
Weil section is a method obituary, not a theorem; its rate table uses banked constants (`μ`, `s*`).
`n=32` non-planted rows are sampled (20000 of 10.5M); planted and coset rows are exact. **The safe
half of the prize remains open — the count of occupied pages for adversarial Hankel pairs.**
**The prize is not proved.** HANDOFF untouched per instruction.
