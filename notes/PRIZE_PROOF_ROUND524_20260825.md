# PRIZE ROUND 524 — the attack is two monomials: `(x^{k+m}, x^k)`, challenge = certificate verbatim, CA-failure by one degree count; F1 written; ★ classified; the edge route set

**2026-08-25. Analytical; the full attack loop verified end-to-end on a toy instance (exact:
witnesses, agreement sizes, disagreement, degrees).** Continuing the remaining list. The attack
assembly — the one load-bearing write-out on the attack side — turned out to collapse into a
**fully explicit, self-contained, four-line construction**: the pair is two monomials just above
the degree bound (the classical deep holes), the bad challenges are the numerals themselves, the
witnesses are closed-form, and correlated-agreement failure is a degree count. R408
("hyperplanes always met") and B6 ("certificate = the next coefficient") are re-derived
constructively inside it.

---

## 1. The monomial attack `[P — self-contained]`

Let `m = a^*−1 = 2^{s^*−1}`, `k = ρn = Km` (base rate `K/N^*`). **The pair**:

> `f_1 = x^{k}`, `f_0 = x^{k+m}` — the pullbacks of the base deep holes `x^{K}, x^{K+1}`.

For `γ ∈ F`: `g_γ = f_0 + γf_1 = x^k(x^m + γ)`.

**(i) Witnesses, in closed form.** For a base set `S′ ⊆ μ_{N^*}`, `|S′| = K+1`, let `S` = its
preimage under `x ↦ x^m` (`|S| = (K+1)m = k+m`). Then `V_S(X) = V_{S′}(X^m) =
X^{k+m} − e_1(S′)X^{k} + (\text{degree} ≤ (K−1)m < k)` — the spread gap. So with
`γ = −e_1(S′)`:

> `u := g_γ − V_S` has degree `< k` (a codeword), and `g_γ − u = V_S` vanishes exactly on `S`:
> **agreement `k+m` exactly, disagreement exactly off `S`.** *(Verified exact on the toy: every
> witness, every agreement, every degree.)*

**(ii) Distinct challenges.** `γ` ranges over `\{−e_1(S′)\}` — the base certificate family
**verbatim**. With the radix family (`S′_ε`