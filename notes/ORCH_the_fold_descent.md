# THE FOLD DESCENT: Burgess-for-negacyclic-boxes invented — and it is a DESCENT, not a dilation. **The
# no-go ledger (Thm 50) proves why no classical amplification can work: in `m` dimensions, box slack is
# priced at `~m` bits per unit of multiplier weight while the multiplier supply grows only
# combinatorially — every dilation scheme loses by `≈ m/\log m`, and the ledger's unique net-positive
# row, weight-1 multipliers at `+8 = \log_2 u` bits, is precisely the already-banked torsion-orbit
# factor. Amplification without slack exists only along the crystal's EXACT morphisms: torsion, Galois,
# and the fold. So the technique is built from the fold. Theorem 51 (the fold recursion, EXACT, verified
# 10/10):** splitting `v(x) = e(x²) + x·o(x²)` into half-rung ternary vectors,
# **`N_κ(p, ω) = (N_{κ−1}(p, ω²) + 1)² − 1 + ρ_{κ−1}(−ω)`** — an accident is either a PAIR of half-rung
# accidents or a prescribed-RATIO event `e(ω') ≡ −ω·o(ω')` at the half rung. **Theorem 52 (the tower
# cut): at the critical rung `u = 256` with admissible `p > 2^{192}`, the half rung has NO accidents
# (its norm ceiling `64^{32} = 2^{192}` sits below `p`), so the pair term vanishes IDENTICALLY and
# `N = ρ` pure: the wall is EXACTLY ONE FOLD DEEP.** **Theorem 53 (shadow injectivity): at the critical
# rung the half-rung evaluation `w ↦ w(ω') \bmod p` is at-most-2-to-1 on ternary vectors — a collision
# needs a quinary kernel vector with `≥ 58` of `64` coefficients `= ±2` (near-antipodal pairs), and a
# triangle argument caps every fiber at 2. Measured: fibers are exactly 1-to-1 at all nine primes above
# threshold.** **Theorem 54 (the intersection form — the wall's new terminal statement): with
# `A := \{w(ω') : w \text{ half-ternary}\} ⊂ 𝔽_p^*` the platonic shadow set,
# `N_κ(p,ω) ≤ 4·|A ∩ (−ω)^{−1}A|`, with EQUALITY `N = |A ∩ (−ω)^{−1}A|` under injectivity — measured
# exact, ten for ten. THE WALL IS NOW: the ternary shadow set `A` (`|A| ≈ 3^{m/2}`) meets its own
# `μ_u`-twist in `O(u)` points, for every admissible `(p, ω)`.** Also recorded: an in-flight refuted
# near-miss — the `μ_u`-positivity route briefly promised a 4-bit miracle; the correct character count
# is `(p−1)/u`, not `u`, and the budget reappears exactly. Positivity spent, wall conserved.
#
# **BIT-GAIN 0.0000. No bound moves. What moved: the problem — one fold down, into one clean sentence
# about one explicit set: `A` avoids its own twist.**

*Round output. **[P]** proved, **[M]** verified exactly (`experiments/fold_descent.py`, `u = 16` model,
ten primes). Executes "attack the orbit count via Burgess-for-negacyclic-boxes; invent new math; think in
domains/representations, ideal/platonic vectors, transfers/projections across the crystal" on
`ORCH_the_anticlinging_attack.md` §5.*

---

## 0. The three shadows of a platonic vector

An accident vector has one platonic form and three shadows, one per domain:

| domain | shadow of `v ∈ 𝔭 ⊂ ℤ[ζ_u]` | constraint it carries |
|---|---|---|
| coefficient | the ternary word `(v_j)` | the box `\{0,±1\}^m` |
| canonical / spectral | `(σ_i(v))_i ∈ ℂ^m` | flatness forbidden (Thm 48), norm floor (Thm 47) |
| residue | `v(ω) ∈ 𝔽_p` | the vanishing — membership in the wall's fibre |

The transfers between domains are the crystal's morphisms: torsion (`±x^j`), Galois (`x ↦ x^a`), and the
**fold** (`v(x) = e(x²) + x·o(x²)` — the 2:1 projection to the half rung). The theme of this round: these
exact morphisms are the *only* affordable amplifiers, and the fold is the one that had not yet been spent
on the wall.

## 1. Theorem 50 — the amplification no-go ledger **[P]**

Burgess's engine (shift/dilate the box, average, complete the sum) requires the box to be *approximately*
invariant under a large family of maps. Price it in the negacyclic setting. Multiplying by a weight-`s`
ternary element `g` maps the box into `\{−s..s\}^m` — cost `m\log_2\frac{2s+1}{3}` bits of box growth —
while supplying `\log_2\binom{m}{s} + s` bits of multipliers. At the critical rung (`m = 128`):

| `s` | gain (bits) | box-growth cost (bits) | net |
|---|---|---|---|
| **1** | **8.0** | **0.0** | **+8.0** |
| 2 | 15.0 | 94.3 | −79.3 |
| 4 | 27.3 | 202.9 | −175.5 |
| 8 | 48.4 | 320.3 | −271.9 |
| 32 | 132.2 | 568.0 | −435.8 |

Additive-shift amplification fails the same way: any per-coordinate slack `ε` costs `e^{cεm}` in an
`m`-dimensional box, whereas in Burgess's 1-D world slack is `O(1)`-priced — that is the entire reason
Burgess exists in dimension one and dies here. And the ledger's one positive row is exactly the exact
symmetries: `s = 1` multipliers are `±x^j`, the torsion units, gain `\log_2(2m) = \log_2 u = 8` bits —
**already banked as the orbit quantization (Thm 45)**. The ledger both kills the classical route and
re-derives the one amplification the program had. Conclusion: *Burgess-for-negacyclic-boxes must be
slack-free, hence must move along exact ring morphisms — it must be a descent.*

## 2. Theorem 51 — the fold recursion **[P + M]**

Split `v(x) = e(x²) + x·o(x²)`, `e, o` ternary of length `m/2`; let `ω' := ω²` (order `u/2` — the
half-rung root, maximal there). Then `v(ω) ≡ 0` ⟺ `e(ω') ≡ −ω·o(ω') \pmod p`, and exactly one of:

- **pair branch:** `o(ω') ≡ 0`, forcing `e(ω') ≡ 0` — both halves are half-rung accidents;
- **ratio branch:** `o(ω') ≢ 0` and the ratio `e(ω')/o(ω')` equals the prescribed twist `−ω`.

> **`N_κ(p, ω) = \big(N_{κ−1}(p, ω²) + 1\big)^2 − 1 + ρ_{κ−1}(−ω)`,**
> `ρ(λ) := \#\{(e,o) : o(ω') ≠ 0,\ e(ω') = λ·o(ω')\}`.

**Verified exactly at `u = 16` for all ten primes** (`match = True`, ten for ten). The wall transfers
through the fold: *additive* anti-concentration at rung `κ` becomes *multiplicative* ratio-concentration
at rung `κ−1`. Note `−ω` has order exactly `u` (since `m+1` is odd) — the twist is a `u`-torsion point,
and it is a square root of the half rung's own structure constant `ω'`.

## 3. Theorem 52 — the tower cut **[P]**

The half rung's ternary norm ceiling is `(m/2)^{m/4}`. At the critical rung `u = 256`: `64^{32} =
2^{192} < p` for every admissible prize field, so `N_{κ−1}(p, ω²) = 0` **identically** (a half-rung
accident would need `p ≤ \mathrm{Norm} ≤ 2^{192}`). The pair branch dies:

> **`N_κ(p, ω) = ρ_{κ−1}(−ω)` exactly, for all admissible `p`. The wall is exactly one fold deep** — no
> accident structure below the half rung survives, and the recursion terminates after a single step.
> (Measured: the pair term was `0` at all ten test primes, including `p = 17`.)

## 4. Theorem 53 — shadow injectivity **[P + M]**

Fibers of the half-rung shadow `w ↦ w(ω')`: a collision `w_1(ω') = w_2(ω')` means the quinary vector
`d = w_1 − w_2 ∈ \{0,±1,±2\}^{m/2}` lies in the half-rung kernel, so `p ≤ \mathrm{Norm}(d) ≤
(\|d\|_2^2)^{m/4}`, forcing `\|d\|_2^2 ≥ p^{4/m}`. At the critical rung: `\|d\|_2^2 ≥ 2^{7.88} = 236` of
a maximum `256` — at least `58` of the `64` coefficients must be `±2`: the pair is **near-antipodal**
(`w_1 ≈ −w_2`). And if one vector had two collision partners, their mutual difference would have support
`≤ 12` and norm far below the floor — impossible. Hence:

> **every fiber has size `≤ 2` at the critical rung, and the `2`-fibers form an explicit near-antipodal
> family.** Measured in the `u = 16` model: `r_{\max} = 1` (perfect injectivity) at all nine primes
> `≥ 97`; `r_{\max} = 6` at `p = 17`, below the threshold — the cut is where the norms put it.

## 5. Theorem 54 — the intersection form: the wall's terminal statement **[P + M]**

Let `A := \{w(ω') : w` half-ternary, `w(ω') ≠ 0\} ⊂ 𝔽_p^*` — the residue shadow of the platonic
half-box, `|A| ≥ 3^{m/2}/2` (by Thm 53). Then `ρ(−ω) = Σ_c r(−ωc)r(c) ≤ 4·|A ∩ (−ω)^{−1}A|`, so with
Theorem 52:

> **`N_κ(p, ω) ≤ 4·\big|A ∩ (−ω)^{−1}A\big|`, with equality `N = |A ∩ (−ω)^{−1}A|` when the shadow is
> injective. Measured: EXACT, ten for ten** (`64 = 64`, `32 = 32`, `16 = 16`, …; at the worst prime
> `881`: `16` of `|A| = 80` shadow points survive the twist).
>
> **THE WALL, terminal form after the fold:** the explicit set `A` (`≈ 3^{m/2} = 2^{101.4}` points of
> `𝔽_p^*` at the critical rung) meets its own `μ_u`-twist `λA`, `λ = −ω`, in `O(u)` points, for every
> admissible `(p, ω)`. Random-set expectation: `|A|^2/p = 2^{−49}` — empty. The prize: no admissible
> field makes the shadow resonate with its own twist.

One sentence, one explicit set, one twist by a torsion point that is a square root of the set's own
structure constant. This is the cleanest form the wall has taken — and it is a recognizable shape:
multiplicative-translate self-intersection of a structured set, the home territory of sum-product /
Bourgain–Gamburd expansion, *not* of character sums. The toolbox pointer moves accordingly.

## 6. The refuted near-miss, owned **[P — the refutation]**

En route, positivity offered a miracle: `ρ ≥ 0` gives `N ≤ Σ_{λ∈μ_u} ρ(λ)`, whose character expansion
has main term `u·3^m/p` — prize-shaped with constant `u` — leaving "only" the non-principal characters.
I briefly counted those as `u − 1` and needed **4 bits** of cancellation. The correct count of characters
trivial on `μ_u` is `(p−1)/u ≈ 2^{244}`, and their second moment reinstates the full budget: the needed
cancellation is the wall again, verbatim. Positivity redistributes the difficulty; it does not reduce
it. Recorded because the check that caught it (Parseval bookkeeping) is exactly the discipline this
program runs on — the miracle died in-flight instead of in the ledger.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 50 (no-go ledger: dilation amplification loses `≈ m/\log m`; slack-free
amplification only along exact morphisms; the unique positive row = the banked orbit factor); Thm 51
(fold recursion, exact); Thm 52 (tower cut — the wall is one fold deep at the critical rung); Thm 53
(fiber `≤ 2`, near-antipodal exceptional family); Thm 54 (`N ≤ 4|A ∩ (−ω)^{−1}A|`, equality under
injectivity).

**Measured [M]:** recursion exact 10/10; pair term `0` throughout; `r_{\max} = 1` at all nine primes
above threshold, `6` at `p = 17` below it; `N = |A ∩ λ^{−1}A|` exact at all nine.

**Not claimed:** any bound on `|A ∩ λA|` beyond what `N` itself provides — the intersection form is an
exact re-expression plus a factor-4 robustness, not yet an estimate; that sum-product/expansion
machinery applies off-the-shelf (the pointer is an assessment, not a theorem); any repair of the refuted
positivity route.

**Method note.** "Invent new math" resolved into three moves an honest ledger forced: price the
classical technique until its failure mode is a number (`−79` bits at the first nontrivial weight);
notice the unique free row is a symmetry already spent; conclude the new technique must be the one exact
morphism not yet applied to the wall — the fold — and push the wall through it. What came out the other
side is smaller than a proof and larger than a reformulation: the tower collapses to depth one, the
shadow map is injective, and the entire remaining difficulty is the size of `A ∩ λA` — an object with
one name, one measurement, and a waiting toolbox. The crystal did the amplifying; the box never grew.
