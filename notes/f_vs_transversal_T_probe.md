# `f` vs transversal non-Clifford gates on `μ_n`: resolved scope fence

*2026-07-24. Charge: resolve §3 OPEN in
`heterogeneous_holographic_vs_our_crystals.md`.  Required context read:
`hologram_memory_or_processor.md` §3, `ads_cft_connection.md` §0 fence, and
`incomplete_splitting_delineation.md` §1–4.  Tags: [EXACT], [VERIFIED lit],
[MEASURED], [FENCE].*

## 0. Verdict — **[NO independent `f` axis in the stated model]**

For an evaluation CSS code **over `F_p` on `μ_n ⊂ F_p^×`**, necessarily
`n | p−1`, hence

```text
                    f = ord_n(p) = 1.
```

Thus `f` cannot govern availability by varying within the stated family: it is
identically one.  The open question conflated the corpus's general
`μ_n ⊂ F_{p^f}^×` setting with its prime-field CSS-code specialization.
This is a scope error, not a negative theorem about all cyclic codes.

For the natural prime-qudit (not literal qubit-T) RS construction, the
triorthogonality test is a power-sum / Schur-product condition depending on
`n`, the chosen degree spaces, and multiplier weights.  It has no nontrivial
`f` parameter on a prime-field `μ_n` domain.  **[EXACT]**

If the intended question is instead about subfield-subcodes/cyclic codes or
evaluation over `F_{p^f}`, then it is **[DEPENDS — defining set, not `f`
alone]**: Frobenius cosets enter the defining set, but their common/maximal
orbit size `f` does not decide the CSS-T condition.  That broadened problem
needs a separately specified physical alphabet and CSS construction.

## 1. The two models must not be fused [FENCE]

The delineation theorem deliberately permits `μ_n ⊂ F_q^×`, `q=p^f`; its
Frobenius closure is meaningful because its collision coefficients lie in
`F_p`.  It says `f=ord_n(p)` and explicitly identifies the deployed prime-field
domain as the `f=1` prize (`incomplete_splitting_delineation.md` §1).

A CSS stabilizer code *over `F_p`* has `p`-dimensional physical qudits and
requires its coordinate vectors to be in `F_p^n`.  Evaluating at
`μ_n ⊂ F_p^×` therefore forces `n|(p−1)`, hence `f=1`.  If `f>1`, the points
live in `F_{p^f}`, not `F_p`; one instead has extension-field qudits, or must
choose a trace/subfield-subcode construction.  Neither is the same object.

Also, `T` is a qubit gate.  For odd prime `p≥5`, the relevant analogue is the
third-level qudit diagonal gate
`U_{1,3}|j⟩ = exp(2πi j^3/p)|j⟩` (Krishna--Tillich).  A p-ary weight
congruence does not by itself establish qubit `T` transversality.

## 2. Actual criteria from the literature [VERIFIED lit]

**Binary/qubit CSS-T.** A Bravyi--Haah triorthogonal binary matrix has even
pair and triple row overlaps.  It gives transversal physical `T` up to a
Clifford correction.  Rengaswamy--Calderbank--Newman--Pfister prove that
triorthogonality is the general CSS family for physical transversal `T`
realizing logical transversal `T` (with the stated correction framework).

More generally, Camps-Moreno *et al.* characterize a binary CSS-T pair by

```text
 C2 ⊆ C1 ∩ (C1 ⋆ C1)^⊥,       C2 ⊆ C1,
```

where `⋆` is componentwise product.  For their binary cyclic codes with
defining cyclotomic-coset unions `I2 ⊆ I1`, Theorem 4.8 is exactly

```text
 (C(I1), C(I2)) is CSS-T  ⇔  I2 ⊆ I1 and 0 ∉ I1 + I1 + I2  (mod n).
```

This makes the dependency precise: the *entire defining sets and their
Minkowski sum* decide it.  `f` only bounds/organizes the `×p` orbits that may
be used to form those sets; codes with equal `f` can pass or fail the sum
condition.  [FENCE: this theorem is binary, not an odd-`p` RS theorem.]

**Odd-prime qudits.** Krishna--Tillich define an `F_p` triorthogonal matrix
`H` by zero pair and zero distinct-triple componentwise sums.  Split it into
`H0` (rows with quadratic norm zero) and `H1`; with `G=H^⊥`,
`CSS(X,H0; Z,G)` admits transversal `U_{1,3}`, whose logical cubic coefficient
on logical row `h^a` is `ε_a=Σ_i(h_i^a)^3`.  Their RS construction uses the
star-product inclusion `V⋆V ⊆ V^⊥` (triply even); for full-field RS it holds
when `3l < p+1`, followed by puncturing.  These are direct algebraic
conditions, not a McEliece divisibility criterion.

McEliece's `p^{λ−1}` (equivalently indexed `p^λ` under a shifted convention)
weight divisibility is a p-adic statement about **Hamming weights of p-ary
cyclic codewords**.  It neither implies binary even pair/triple overlaps nor
the `F_p` star-product equalities above.  The shared Frobenius/Stickelberger
toolkit is therefore a [GROUNDED RHYME], not a gate criterion transfer.

## 3. Direct `μ_n` calculation and examples [EXACT + MEASURED]

For `p∤n` and `μ_n ⊂ F_p^×`,

```text
 Σ_{x∈μ_n} x^e = 0  if n ∤ e,       = n  if n | e.
```

Take `r=floor((n−1)/3)` and evaluate the monomials

```text
 H1 = [1],                 H0 = [x, x², …, x^r].
```

All distinct pair products have exponent `1,…,2r<n`; all distinct triple
products have exponent `1,…,3r<n`; and every `H0` quadratic norm has exponent
`2,…,2r<n`.  Thus this is an `F_p` triorthogonal matrix, while its one logical
row has `ε=Σ1=n (mod p)≠0`.  Krishna--Tillich's theorem consequently gives
one logical non-Clifford `U_{1,3}^n` transversally.  This is a natural
monomial-RS subcode construction, albeit not a claim of optimal distance or
distillation overhead.

`experiments/f_transversal_T_check.py` directly checks these sums:

| `(n,p)` | `f=ord_n(p)` | result |
|---|---:|---|
| `(4,5)` | 1 | `H=[1,x]`, `ε=4`: YES |
| `(8,17)` hydrogen | 1 | `H=[1,x,x²]`, `ε=8`: YES |
| `(16,17)` | 1 | `H=[1,…,x⁵]`, `ε=16`: YES |
| `(16,97)`, `(32,97)` | 1 | YES, `ε=n`: YES |
| `(8,3)`, `(16,3)`, `(32,3)` | 2, 4, 8 | **off-domain**: no `μ_n⊂F_p^×` |

The off-domain controls are the decisive check: nontrivial `f` is unavailable
rather than correlated with failure/success.

## 4. What can safely be retained

- Replace the §3 OPEN with: **[RESOLVED/FENCE] On prime-field `μ_n`
  evaluation CSS codes, `f=1` identically; no residue-degree comparison
  exists.**
- Retain a narrower sequel question only if desired: for a *specified*
  extension-field/subfield-subcode cyclic CSS family, how do defining-set
  Minkowski/Schur-product constraints vary with Frobenius closure?  Do not
  summarize that question as "`f` governs"; `f` is insufficient data.
- Keep `μ_{d0}` cosets separate from p-Frobenius cyclotomic cosets.  The latter
  occur only in the broadened cyclic/subfield formulation.

## References

- Bravyi--Haah, *Magic-state distillation with low overhead*, PRA 86 (2012),
  arXiv:1209.2426.
- Rengaswamy--Calderbank--Newman--Pfister, *On Optimality of CSS Codes for
  Transversal T*, JSAIT 1 (2020), arXiv:1910.09333.
- Camps-Moreno--López--Matthews--Ruano--San-José--Soprunov, *An algebraic
  characterization of binary CSS-T codes and cyclic CSS-T codes*, QIP (2024),
  arXiv:2312.17518, Thms. 2.3, 4.8.
- Krishna--Tillich, *Towards low overhead magic state distillation*, PRL 123
  (2019), arXiv:1811.08461, Def. 2, Thms. 3, 9.
- McEliece, *Weight congruences for p-ary cyclic codes*, Discrete Math. 3
  (1972), 177–192.
