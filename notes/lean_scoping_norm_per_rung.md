# Lean formalization scoping: NormPerRung.lean statements landed; the bridge is ~2–4 months with one named riskiest gap

*2026-07-22, Lean scoping agent. Deliverable: `Proxigap/NormPerRung.lean` (3 defs + 7
proof_wanted, 0 sorry, not root-wired, thresholds in 4th-power-cleared integer form so no
real-analysis import). Build NOT run (no toolchain/cache in env — a from-scratch mathlib build
is disallowed; branch CI is the verifier). [VERIFIED]/[RECALLED] per row.*

## 1. Mathlib inventory

| need | status | finding |
|---|---|---|
| cyclotomic polys, irreducibility /ℚ, root products | [VERIFIED, present] | repo already imports `Cyclotomic.Roots`; `IsPrimitiveRoot`, `cyclotomic.irreducible_rat` available |
| `Polynomial.resultant` with product-over-roots | [VERIFIED present / API-thin] | Sylvester-determinant def exists at mathlib HEAD (pinned-rev presence uncertain); **no `Res = ∏ g(roots)` lemma**. Workaround: `Algebra.norm` on `CyclotomicField n ℚ` via `Algebra.norm_eq_prod_embeddings`. The .lean file avoids resultants entirely (norm enters as abstract `N : ℤ`) |
| p-adic valuation at totally split primes (e=f=1) | [RECALLED] | `HeightOneSpectrum` valuations, `Ideal.{ramificationIdx, inertiaDeg}`, `IsCyclotomicExtension` present; **no packaged "totally split ⟹ v_𝔭 = v_p on ℤ"** — must be assembled. **The riskiest gap.** |
| archimedean embedding bounds | [RECALLED] | `NumberField.Embeddings`; the `\|N\| ≤ (2k)^{n/4}` chain is custom |
| finite AM–GM | [RECALLED, present] | `Real.geom_mean_le_arith_mean_weighted`, `Finset.prod_le_pow_card` |

## 2. Proof-to-Lean map

| block | effort | notes |
|---|---|---|
| (i) odd-class dichotomy (Res=0 ⟺ Φ_n∣f; harvest v_p(N) ≥ ⌈w/2⌉; cap (2k)^{n/4}) | **L (dominant)** | `ConverseBase.vanishing_iff` gives divisibility direction; riskiest = the split-prime harvest assembly + norm-as-product |
| (ii) rung step | S–M | **Rung.lean reuse NEGATIVE** — `rung_agr` folds agreement counts, not power sums; the descent engine is `CharZeroGeneral.{twisted_fold, period_halve, tower}` (char-0-proven); Rung contributes only the antipodal pairing lemmas for the Parseval split |
| (iii) threshold accounting | S | pure ℕ/ℝ; the two engine cruxes are a few `pow_le_pow`/`nlinarith` lines in integer form |
| (iv) endgame C(t+u,t) | M | **already formalized in char 0** (`CharZeroGeneral.{main, coset_closed, eq_of_collide_of_card_lt}`); lift = attach the norm harvest |

## 3. Verdict

- **Total: ~2–4 months** for one formalizer to discharge all 7 proof_wanted; the genuinely new
  work is the number-theoretic bridge, dominated by block (i).
- **Riskiest gap:** the totally-split-prime p-adic harvest — composing `IsCyclotomicExtension`
  ring-of-integers, `HeightOneSpectrum` valuations, e=f=1 splitting of p ≡ 1 mod n, and
  `Algebra.norm_eq_prod_embeddings` (since resultants lack the product API).
- **Value of the statement file (the repo's founding rationale):** the two [THM]s now have one
  unambiguous machine-checked form that cannot silently mutate as the conjecture literature
  moves (the BCIKS 8.4 / DEEP-FRI 2.3 / WHIR 4.12 drift is the cautionary precedent). The file
  also fixes the interface — wiring the finished char-0 classification to the char-p rigidity
  as the explicit lift target — and records the load-bearing scoping correction that Rung.lean
  is NOT the descent engine for this proof.
