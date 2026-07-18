# Merge Lemma variants: CA and line ledgers

*2026-07-18. Step-1 companions to the list-ledger Merge Lemma in
`descent_certificate_roadmap.md` §1. Ledgers kept separate per Paper C
discipline (rs-mca `readme.md`). Status: [DERIV].*

The list-ledger form identifies Link A excess-collinearity with the v12
Hankel kernel. CA and line/MCA apply the **same** Prony/BM dictionary
**after** specializing the received word to a pencil. The Rung Theorem
(`rung_theorem.md`) then transports each specialized census one level
down. Evenness hypotheses differ by ledger — recorded explicitly.

## 0. Shared dictionary (from list ledger)

For a word \(w\) on \(\mu_n\), degree \(<k\), agreement threshold \(A\ge k\):

| object | symbol |
|---|---|
| excess / Hankel rows | \(t=A-k\) |
| co-agreement / cols\(-1\) | \(j=n-A\) |
| locator kernel | \(\lambda\in\ker H_{t,j}(\hat s(w))\) with \(\Lambda\mid X^n-1\) |

**Regime under one rung.** \(n\to n/2\), \(A\to\lceil A/2\rceil\) (even-word
Cor. 1), \(k\to\lceil k/2\rceil\) on the even sector: both Hankel dimensions
halve and \(t/j\) is preserved (roadmap §1).

## 1. CA ledger [DERIV]

**Object.** Correlated agreement of two words \(u,v:\mu_n\to\mathbb F_p\):
the set of slopes \(z\in\mathbb F_p\cup\{\infty\}\) such that the pencil
word \(w_z:=u+zv\) (affine; projective chart \(v+z'u\) at infinity) has
\[
\Lambda_A(n,k;w_z)\ne\emptyset
\]
(equivalently: \(w_z\) lies within agreement \(A\) of the RS code).

**Merge.** For each fixed finite slope \(z\), apply the list-ledger Merge
Lemma to \(w_z\):
\[
\bigl\{\text{CA-bad }z\text{ at agreement }A\bigr\}
\;=\;
\bigl\{z:\ker H_{t,j}(\hat s(u)+z\,\hat s(v))\text{ has a valid locator}\bigr\}.
\]
This is exactly the v12 regular/affine Hankel packet for the pencil
(Paper D / `towards-prize.md` §4), with `removed_ledgers` still to be
applied upstream.

**Descent.** For each \(z\), the Rung Theorem gives
\[
\Lambda_A(n,k;w_z)
=\#\{(q_0,q_1):2\,\mathrm{agr}^{(2)}_z+S_z\ge A\}
\]
with pair split of \(w_z\). **Evenness of \(w_z\)** holds for all \(z\) iff
both \(u\) and \(v\) are even (\(u(-x)=u(x)\), \(v(-x)=v(x)\)): then
\(w_z\) is even, Cor. 1 applies, and the CA census at level \(n\) equals
an interleaved/curve census at level \(n/2\) **uniformly in \(z\)**.

**What fails if only one of \(u,v\) is even.** Then \(w_z\) is even only
for the unique root of the odd part \(u_o+zv_o=0\) (at most one finite
\(z\)), so the even-word Cor. 1 cannot be applied slope-uniformly. The
two-word identity still holds for every \(z\) (no evenness needed), but
the descent target is a \(z\)-dependent interleaved census — the CA
packet must carry the odd parts explicitly. Fiber/prefix words used as
equality-case maximizers in Link A are even, so the even-pair hypothesis
is the one that matters for those rows.

## 2. Line / MCA ledger [DERIV]

**Object.** Support-wise MCA (line decoding): for a line
\(\ell=\{u+zv:z\in\mathbb F_p\}\) in the ambient function space (or its
projectivization), count bad slopes where the agreement set of \(w_z\)
with the code meets a fixed support constraint, or where two codewords
agree with \(w_z\) on a large common set. Paper C / D treat this as a
separate ledger from CA and from the pure list count.

**Merge.** Per slope, the same Hankel identification as §1 applies to
each relevant word on the line (the received restriction, or the
difference of two candidate codewords). The line ledger's extra
structure is the **simultaneous** control across \(z\) (common support,
tangent branch, quotient image) — paid by the `removed_ledgers` of the
v12 packet, not by the Merge Lemma itself.

**Descent.** Apply the rung **per slope** to each word on the pencil, under
the same evenness rule as §1: both generating words even \(\Rightarrow\)
uniform even-word Cor. 1; otherwise two-word identity with
\(z\)-dependent odd parts. The curve/S-sector of each rung is charged to
the **degree-2 power-curve ledger** (Paper B v4), matching the roadmap
dictionary row "curve sector of the rung".

**Evenness of both words.** Required for a slope-uniform even-word
descent; not required for the two-word identity. Line packets that
restrict to fiber/even maximizers inherit evenness; generic MCA over
arbitrary \(u,v\) must use the two-word form.

## 3. What each ledger may cite

| ledger | may cite | must not mix with |
|---|---|---|
| list | Merge Lemma §0; Rung Thm; Curve enumerator | CA numerators, line slopes |
| CA | §1 + list Merge per \(w_z\); Rung per slope | line-support constraints, list-size budgets |
| line/MCA | §2 + CA/list per slope; curve ledger for S-sector | treating CA error as list size |

Paper C rule: field-size credit is not shared across rows of this table.

## 4. Status

- List Merge: done (roadmap §1).
- CA / line Merge: this note [DERIV].
- Empirical CA/line descent instances: [OPEN] — not required for the
  list-side T1–T3 program; needed before any rs-mca packet cites descent
  on a CA or line row.
