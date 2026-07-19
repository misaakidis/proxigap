# Does Makarychev–Vyugin Theorem 3 (polynomial energy) apply to `R_3`? — No, with reason

*2026-07-20. Checking whether the `Ê_P^q(G)` bounds of `refs/019-0112.pdf`
(Makarychev–Vyugin 2019, Thm 3 — near-diagonal `|G|^3\ln|G|` at `q=3`, which would
be Target E up to a log) can be applied to `R_3`. **Answer: no — different energy.
Theorem 2 / Corvaja–Zannier is the applicable result (already used, `s^{11/3}`).
The *method* behind Thm 3 is the right one to adapt, but that is a research task,
not an application of the stated theorem.***

## The two objects

**Theorem 3's polynomial energy.** For a single homogeneous `P(x,y)∈\overline{𝔽_p}[x,y]`,
`\deg P(x,0)≠0`, `\deg_y P≥1`, `P−1` irreducible, and `G⊂𝔽_p^×`, `10^3<|G|<\tfrac12 p^{1/2}`:

  `E_P^q(G) = \#\{(x_1,y_1,\dots,x_q,y_q)∈G^{2q} : P(x_1,y_1)=\dots=P(x_q,y_q)\}`,

i.e. **`q` pairs** `(x_i,y_i)∈G^2`, all on **one common level set** of the **single**
bivariate `P`. Thm 3 gives `Ê_P^3(G) ≤ 17^3 n^{12}|G|^3\ln|G|` (the `≠0` part) and
`E_P^q ≤ Ê_P^q + |G|^q n^q`.

**Our moment energy.**
  `R_3 = \#\{(a_1,a_2,a_3,b_1,b_2,b_3)∈μ_s^6 : \sum a_i=\sum b_i,\ \sum a_i^2=\sum b_i^2\}`
— **6 single elements** of `μ_s` constrained by **two different symmetric functions**
(`p_1` and `p_2`) matched across **two triples**.

## Why Theorem 3 does not apply

1. **Arity/grouping mismatch.** `E_P^q` reads its `2q` arguments as `q` **pairs**
   `(x_i,y_i)∈G^2`. `R_3` has `6` **single** arguments in `μ_s`, with no natural
   pairing into `μ_s^2`.
2. **One polynomial vs. two moments.** `E_P^q`'s constraints are "`P` equal on the
   `q` pairs" — one bivariate `P`, a level-set/richness condition. `R_3`'s
   constraints are "`p_1` matches **and** `p_2` matches" between the two triples —
   two *distinct* power sums. There is no `P` and pairing casting
   "`\sum a=\sum b ∧ \sum a^2=\sum b^2`" as "`P(x_1,y_1)=\dots=P(x_q,y_q)`".
3. **Even the arity `q=3, 2q=6` coincidence is superficial.** `E_P^3` has two
   equalities `P_1=P_2=P_3` (all the *same* `P` on pairs); `R_3` has two equalities
   (`p_1`, `p_2`) of *different* functions across triples. Same count of scalar
   conditions, different objects.

**Sanity check on the additive-energy reading.** Writing `R_3 = E_3(S)`,
`S=\{(r,r^2)\}`, is the *third additive energy* of a 2-D point set (`\sum_{(c,c')}
T(c,c')^2`, `T=\#` triples with a given `(\sum,\sum^2)`). Theorem 3's `E_P^q` with
`P(x,y)=x+y` is instead `\sum_c r(c)^q` (the `q`-th moment of the *pair*-sum
representation of the 1-D set `G`). Different moments of different representation
functions. So `R_3` is not `E_P^q` under the additive reading either.

## What *does* apply, and the constructive takeaway

- **Theorem 2 / Corvaja–Zannier Cor. 2 is the applicable result.** It bounds
  subgroup points on the fixed *curve* (our collision conic), giving `N(u,v)≤C
  s^{2/3}`, hence `R_3 ≤ C s^{11/3}` (`targetE_corvaja_zannier.md`). That is the
  correct import; Thm 3 offers nothing on top of it for `R_3`.
- **The method behind Thm 3 is the right machinery to *adapt*.** §3 of the paper
  (Stepanov with two-variable polynomials, Lemmas 1–4) is exactly the auxiliary-
  polynomial construction that beats Weil for subgroup counts. As executed there
  it outputs the `|G|^{2/3}` curve bound (= our `s^{2/3}`). Reaching the sharp
  `O(1)`-per-conic (hence `R_3≤Cs^3`) endpoint would require adapting this
  construction to the collision conic's density-tight regime — a genuine research
  task (the auxiliary `Ψ` vanishing to high order on the `≈ s^2/p` subgroup points),
  **not** an application of Thm 3's stated `Ê_P^q` bounds.
- Why the near-diagonal `|G|^3\ln|G|` of Thm 3 (`q=3`) is *suggestive but not
  transferable*: it shows the two-variable Stepanov method **can** reach diagonal
  scale for a 3-fold subgroup energy — encouragement that an adapted argument for
  `R_3`'s energy could reach `s^3` — but the transfer is not automatic because the
  energies differ (level-set of one `P` vs. two-moment matching of triples).

## Status

| question | answer |
|---|---|
| does Thm 3 (`E_P^q`) apply to `R_3`? | **No** — different energy (level-set of one `P` on `q` pairs vs. two-moment matching of two triples) |
| best importable bound for `R_3` from this paper | **`R_3 ≤ C s^{11/3}`** via Thm 2 / Corvaja–Zannier (`targetE_corvaja_zannier.md`) |
| path to the `s^3` endpoint | **adapt** the §3 two-variable Stepanov method to the collision conic — research, not citation |
