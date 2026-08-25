# PRIZE ROUND 524 — the attack is two monomials: `(x^{k+m}, x^k)`, challenges = the numerals verbatim, CA-failure by a degree count — verified end-to-end

**2026-08-25. Analytical; one end-to-end toy verification (exact, all clauses).** Continuing the
remaining list: the attack assembly (the one-pair incidence) is not just solvable — it
collapses to the classical deep holes, and every clause is a degree count.

---

## 1. The attack theorem `[P — degree counts; verified end-to-end]`

Let `m = 2^{s^*−1} = a^*−1`, `k = ρn`. Take the pair of **monomials**

> `f_1 = x^k` (the classical deep hole), `f_0 = x^{k+m}`, so `g_γ = f_0 + γf_1 = x^k(x^m + γ)`.

**(i) Witnesses.** For a base disagreement set `B' ⊂ μ_{n/m}` (size `N−K−1`, pair-free), let `S`
= the `m`-fold preimage of the base agreement set. Then `V_S(X) = V_{S'}(X^m)` (the spread
identity): its coefficients between `x^k` and `x^{k+m}` vanish except the one at `x^k`, so
`u := g_γ − V_S` has `\deg u < k` — a codeword — **iff `γ = ±e_1` of the base complement = the
numeral**; and `g_γ − u = V_S` vanishes exactly on `S`: agreement `|S| = m(K+1) = k + m =
κ + (a^*−1)` — radius `δ = 1−ρ−(a^*−1)/n`, just above `δ^*`. *(Verified: every base point at
`(p,n,m,K) = (17,8,2,2)` — witness exact, degree `< k`, agreement/disagreement exact.)*

**(ii) One challenge per witness, distinct.** The challenge **is** the certificate: `γ = ` the
numeral `±(Σ_j ε_j r^j + \text{const})`. Distinct numerals ⟹ distinct challenges; on the radix
family (`\mathrm{ord}_p(r) = 256`, `r ≥ 5` small) these are distinct *integers* `< p`:
`≥ 3^{84} ≥ 2^A` bad challenges, elementary.

**(iii) CA fails, in one line.** Any codeword agrees with `f_1 = x^k` on at most `k` points (a
nonzero polynomial of degree `k` has `≤ k` roots), and `k = ρn < κ + a^*−1`: **no correlated
agreement at the radius** — unconditionally, by degree count. (Same for `f_0`.)

> **The attack half of the prize is now a three-paragraph construction**: two monomials, the
> numerals as challenges, the spread sets as witnesses. Its only prime-dependent input is
> numeral distinctness mod `p` (elementary on the radix family; ★ otherwise).

## 2. F1's clerical paragraphs `[P — stated]`

- **Budget dictionary**: a challenge is bad with probability `\#\text{bad}/|F|`; MCA at error
  `ε^*` compares censuses to `A := \log_2(ε^*|F|)`. Protocol-level composition (rounds,
  batching) adds `\log_2(\#\text{uses})` — same ledger, stated once.
- **Rung union**: `\#\text{bad}(δ ≤ δ^*) ≤ Σ_{s ≥ s^*} 2^{s−1}·2^{β_s}` with `β_s` halving per
  bracket — the first bracket dominates: `≤ 2^{β(a^*) + s^*}`; the shift `s^*` is absorbed off
  edges (F5) and enters the edge ledger at edges (as recorded).

## 3. What this changes

The two-sidedness argument is no longer census-existential anywhere: **safety = the staircase
(char-free), attack = §1 (explicit)**. The census structure (B118) remains as the *reason* the
answer sits at `a^*` — the attack shows tightness below, the staircase safety above.

## Fences

§1 is proved by the displayed degree counts and the spread identity, and verified end-to-end at
the toy size; the general-`(n,m,K)` write-out is the same four lines. §1(ii)'s distinctness off
the radix family is ★ (unchanged). **The prize is not proved** — see the round's companion
statement of the remaining list (chat + THE_PROOF.md §11).
