# Dvornicich–Zannier (2002), obtained: what "vanishing modulo a prime" means, and what it does for (K)

*2026-10-04. Literature only; nothing computed. Closes the action recorded twice before — `notes/LITSEARCH_TERNARY_CRITERION_20260816.md`
§3 item 1 ("Obtain Dvornicich–Zannier 2002 … paywalled") and `notes/HANDOFF_20260920_RANKCORE.md` §3 ("the single highest-value
unresolved item in the safety half … a MathSciNet review or a library copy settles it in one line"). The paper itself is still not in
hand; the statement below is taken from two independent secondary sources, quoted. **The prize is not proved.***

## 1. The statement

**R. Dvornicich, U. Zannier, *Sums of roots of unity vanishing modulo a prime*, Arch. Math. 79 (2002), no. 2, 104–108,
doi:10.1007/s00013-002-8291-4; Zbl 1007.11062; MR1925376.**

zbMATH review (G. Lettl), verbatim:

> Let ζ_0 = 1, ζ_1, …, ζ_{k−1} be k pairwise different roots of unity and 0 ≠ a_i ∈ ℚ such that Σ_{i=0}^{k−1} a_iζ_i = 0 but no
> proper subsum of this sum vanishes. J. H. Conway and A. J. Jones [Acta Arith. 30, 229–240 (1976)] proved that in this situation
> Q = lcm{ord(ζ_i)} must be squarefree and Σ_{p∣Q}(p − 2) ≤ k − 2. In the present paper it is shown that the same result holds
> true when instead of being 0 one supposes that the above sum, but no proper subsum, is congruent to 0 modulo some rational
> prime l.

How it is used (Kedlaya–Kolpakov–Poonen–Rubinstein, *Space vectors forming rational angles*, arXiv:2011.14232, §1 and §6):
they work "first in the quotient ℤ[µ]/(2) … building upon work of Dvornicich and Zannier [DZ02]", define a *mod 2 relation* as a
sum `≡ 0 (mod 2ℤ[µ])`, and cite [DZ02] as "a direct analogue of [Conway–Jones, Theorem 5], working modulo any prime"; their
Remark 6.11 cites [DZ02, p. 105] for a weight-35 relation from Φ₁₀₅ reducing to a weight-31 mod-2 relation.

So **"congruent to 0 modulo l" means in `ℤ[µ]/(l)`** — divisibility by the *rational* prime l, i.e. vanishing modulo **every**
prime of `ℤ[µ]` above l at once — and the conclusion is **the Conway–Jones inequality itself, with l not adjoined**.

## 2. The two questions of 2026-09-20, answered

The RANKCORE handoff asked whether the modular inequality is
*(decisive)* length versus `{p ∣ N} ∪ {l}` — giving `k ≥ l` at `N = 2^m`, so that no bounded-length relation among `2`-power roots
of unity lies in a prime above `r`, every bounded-length (Match) instance transfers, and the mass gate is unnecessary — or
*(vacuous)* length versus `{p ∣ N}` only.

1. **It is the second form.** At `N = 2^m`, `Q` squarefree forces `Q ∈ {1, 2}`, so a minimal relation `≡ 0 mod l` among `2`-power roots
   of unity is a single antipodal pair, exactly as in characteristic zero: the Lam–Leung/Conway–Jones picture *survives* reduction
   modulo the rational prime. Nothing involving `l` appears in the bound.
2. **It is also the wrong modulus for (K).** (K) and (GR_r) ask about a certificate lying in **one** prime `𝔓` above the named prime
   `r`, with `r ≡ 1 (mod n)` completely split. Modulo one such `𝔓` every `2n`-th root of unity is an element of `𝔽_r`, any two are
   `𝔽_r`-proportional, and a two-term "relation" `ζ^a − c·ζ^b ≡ 0 (mod 𝔓)` exists for a suitable integer `c` — so no
   Conway–Jones-type classification can hold modulo a single split prime. Dvornicich–Zannier's hypothesis (vanishing modulo `l`
   itself) is the all-conjugates condition, which a certificate of one line does not satisfy.

**Verdict.** The paper does not make the mass gate unnecessary and does not give a `k ≥ r` lower bound. What it gives is a
characteristic-free *form* of the vanishing-sum principle for Galois-stable data (a relation vanishing modulo every prime above
`l`); that is the setting of `ℤ[µ]/(2)` arguments (Kedlaya et al.), not of the prize's single-prime accidents. The mass floor
`μ(α) ≥ r^{2|J|/φ(N)}` of orthocentre §253 — whose `|J|` is the number of primes above `r` containing `α` — remains the operative
tool, and it is exactly where `|J| = φ(N)` (all primes) would recover a statement of Dvornicich–Zannier's strength.

## Sources

- zbMATH Open, document 1837272 (Zbl 1007.11062), review by Günter Lettl — retrieved through the zbMATH Open API, 2026-10-04.
- K. S. Kedlaya, A. Kolpakov, B. Poonen, M. Rubinstein, *Space vectors forming rational angles*, arXiv:2011.14232 (§1, Lemma 6.4
  and Remark 6.11, citing [DZ02, p. 105]).
