# Frobenius closure versus cyclic CSS-T: equal-mass counterexample

*2026-07-24. Residual sequel from `magic_above_f_probe.md` §4 and
`dimension_above_magic.md` §5.  Exact checker:
`experiments/minkowski_css_t_defining_sets.py`.  Tags: [EXACT], [MEASURED],
[FENCE].*

## 0. Verdict — `f` is definitively insufficient [EXACT]

Yes: at the same binary residue degree `f=ord_15(2)=4`, with defining sets
that have identical Frobenius-orbit profile and identical closure mass, one
cyclic pair is CSS-T and the other is not.  The difference is the additive
placement of the selected orbit, detected by the Minkowski sum.

| pair | `I1` | `I2` | orbit profile in `(I1,I2)` | verdict |
|---|---|---|---|---|
| pass | `{0} ∪ {1,2,4,8}` | `{1,2,4,8}` | `(1+4, 4)` | CSS-T |
| fail | `{0} ∪ {3,6,9,12}` | `{3,6,9,12}` | `(1+4, 4)` | not CSS-T |

Thus both have `|Ū|=|I1|=5` (and nonzero closure mass `4`), the same `f=4`,
and the same cardinalities `(|I1|,|I2|)=(5,4)`.  They have opposite gate
verdicts.  The invariant that remains is defining-set geometry, specifically
whether a zero occurs in the relevant Minkowski sum.

## 1. Scope and criterion [LITERATURE]

For the binary cyclic family of Camps-Moreno *et al.*, Theorem 4.8 gives

```text
(C(I1), C(I2)) is CSS-T  iff  I2 ⊆ I1 and 0 ∉ I1 + I1 + I2  (mod n).
```

Here `I1,I2` must be unions of binary (`×2`) cyclotomic cosets.  This is the
cyclic form of the relevant star-product constraint, not an inference from
weight divisibility.

The preferred `n=2^v` cannot be used for this particular semisimple
binary-cyclic defining-set setup: it has `gcd(n,2)≠1`, whereas the
cyclotomic-coset/root-set description used by the theorem is for odd
(`gcd(n,2)=1`) length.  The smallest clean witness found by exhaustive
coset-union search is therefore `n=15`, not a power of two.

## 2. Exact equal-closure pair at `n=15` [EXACT]

The `×2` cyclotomic cosets modulo 15 are

```text
C0={0},  C1={1,2,4,8},  C3={3,6,12,9},
C5={5,10},  C7={7,14,13,11}.
```

Both `C1` and `C3` have length four, equal to
`ord_15(2)=4`.  Frobenius closure therefore imposes the same mass cost: one
cannot select one exponent from either orbit without selecting all four.
It does not impose their additive geometry:

```text
PASS: I1=C0∪C1, I2=C1.
      Exhaustively, no a,b∈I1 and c∈I2 have a+b+c=0 (mod 15).

FAIL: I1=C0∪C3, I2=C3.
      0 + 3 + 12 = 0 (mod 15), so 0∈I1+I1+I2.
```

The checker enumerates all triples, rather than relying only on the displayed
witness.  Its output is `CSS-T=True` for the first pair and `False` for the
second.  This is a physical binary cyclic CSS-T theorem application; it does
not require an extension-qudit interpretation.

## 3. What Frobenius closure constrains [EXACT]

For `F_2`-rational cyclic constraints, if a root exponent `j` belongs to a
defining set, then its Frobenius images `2^i j (mod n)` must also belong.
Consequently closure restricts the allowed input sets to unions of cosets and
sets a coarse cost such as `|Ū|`.  But the CSS-T test applies addition *after*
that closure:

```text
Frobenius data:  allowed unions and orbit sizes.
Gate data:       zero/nonzero in I1+I1+I2.
```

Two equal-length orbits can have different three-term additive relations, as
`C1` and `C3` do above.  No function of `f`, `|Ū|`, or the listed orbit
lengths can recover this distinction.

## 4. Odd-prime star-product atom [EXACT; bounded]

There is an analogous equal-mass algebraic witness over `F_31`, where
`15 | (31-1)`.  Evaluate monomial spaces on `μ_15` and write
`V_A=span{x^a:a∈A}`.  Root-of-unity orthogonality gives exactly

```text
V_A ⋆ V_A ⊆ V_A^⊥   iff   0 ∉ A+A+A (mod 15).
```

Take the same two degree sets, each of dimension/closure mass four:

```text
Apass=C1={1,2,4,8}:     V_Apass⋆V_Apass ⊆ V_Apass^⊥.
Afail=C3={3,6,9,12}:   not included; 9+9+12=0 (mod 15).
```

This is the precise Schur-inclusion ingredient used in
Krishna--Tillich-style monomial constructions.  Here `ord_15(31)=1`, so it
is an equal-`f=1` degree-space witness, not a nontrivial odd-prime subfield
CSS construction or an extension-field gate claim.  Constructing a complete
trace/subfield CSS family with a specified physical gate remains separate.

## 5. Ledger

- **[EXACT]** Frobenius closure forces cyclotomic-coset unions; it does not
  preserve or determine their Minkowski sums.
- **[MEASURED, all triples checked]** the two `n=15` pairs above have equal
  `f`, equal orbit profile, and equal `|Ū|`, yet opposite Camps-Moreno CSS-T
  verdicts.
- **[EXACT]** the `F_31` monomial spaces have equal degree mass and opposite
  star-product inclusion, by the same root-of-unity calculation.
- **[FENCE]** Do not fuse these `p`-Frobenius defining-set cosets with
  `μ_d0` condensate cosets.  This result makes no list-decoding transfer
  claim and no automatic trace/subfield gate claim.

## Reference

- E. Camps-Moreno, J. I. López, G. L. Matthews, D. Ruano, R. San-José, and
  I. Soprunov, *An algebraic characterization of binary CSS-T codes and
  cyclic CSS-T codes*, QIP (2024), arXiv:2312.17518, Theorem 4.8.
- A. Krishna and J.-P. Tillich, *Towards Low Overhead Magic State
  Distillation*, PRL 123, 070507 (2019), arXiv:1811.08461.
