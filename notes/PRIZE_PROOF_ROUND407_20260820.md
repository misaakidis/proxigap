# THE PRIZE — ROUND 407 (analytic; the substitution attack, executed — half the completeness falls, and the other half is re-identified): **the attack succeeds where it was aimed and, in succeeding, corrects the target: (i) the window conditions are **never** dependent — the map `v \mapsto (\widehat g(1),\dots,\widehat g(f^\ast))` has rank exactly `\min(f^\ast, |T_0∖S|)` for EVERY support, symmetric or not, because its matrix is `\;[\,L_S(x)\,x^k\,] = \mathrm{Vandermonde} × \mathrm{diag}(L_S)\;` and the diagonal kills precisely the columns of `T_0 ∩ S` (so 406-E's phrasing "dependent only for symmetric supports" is withdrawn: dependence happens on the symmetric *directions*, never on the supports); and (ii) the substitution attack proves the theorem it was designed for — **there are NO CYLINDERS at the support level**: deleting a free point shifts the window up by one (`Φ_k(B) = Φ_{k+1}(B∖b) - b\,Φ_k(B∖b)`, an exact identity), so a configuration solvable identically in its free points would satisfy `\sum_{y∈A}c_y y^{k} = 0` for `k = 1,\dots,f^\ast+t`, which by Vandermonde needs `|A| > f^\ast + t`; but the two sides telescope to the SAME quantity minus `|S∩T_0|`, giving the clean criterion `\;|T_0| > n - κ\;` — **contradicted by dust exactly by the rung, `|T_0| ≤ n - κ - a`** — so the rung `a ≥ 1` is precisely what forbids cylinders, and every solvable support is **rigid**: move any single free point and solvability breaks, each free point being determined affinely by the others (one witness, one object, now at the level of supports, uniform in the direction, prime-free and domain-free); what remains of completeness is therefore not a degeneracy statement at all but an **incidence bound** — for a fixed direction, how many of the codimension-`f^\ast` subspaces `V_S` contain it — with the symmetric directions the extremal ones, and this is the sharp form of the last open item** — **(407-A, exact rank, proved)**; **(407-B, no cylinders, proved — the rung is the margin)**; **(407-C, rigidity, proved)**; **(407-D, completeness re-identified as incidence, with the honest verdict that rigidity alone does not give the ladder)**

**2026-08-20.** Analytic; arithmetic verified. Executes 406-E's designated attack. Sources:
406-A (the criterion), 396-B/398-A (the technique), 390-A (dust), R365 (the ladder).

---

## 1. 407-A — the conditions are never dependent [proved]

Fix a pair-free support `S` and view the window conditions as linear functionals of the
direction `v` (supported on `T_0`):

> `\;\widehat g(k) \;=\; \sum_{x ∈ T_0} v(x)\,L_S(x)\,x^{k},\qquad k = 1,\dots,f^\ast.`

The matrix is `M_S = V·D` with `V = [x^k]_{k=1..f^\ast,\;x∈T_0}` and `D = \mathrm{diag}(L_S(x))`.
`D` annihilates exactly the columns `x ∈ T_0 ∩ S` and is invertible elsewhere, and a Vandermonde
with distinct nonzero nodes has full rank, so

> ### `\;\mathrm{rank}\,M_S \;=\; \min\bigl(f^\ast,\ |T_0 ∖ S|\bigr)\quad\text{for every } S.`

**Correction to 406-E** (notice added): the completeness statement must not be phrased as "the
conditions are dependent only for symmetric supports" — *they are never dependent*. 406-C's
halving is a statement about symmetric **directions** `v` (where the conditions become
redundant *on that direction*), not about the supports. The solvable set of directions is a
subspace of codimension exactly `\min(f^\ast, |T_0∖S|)`, uniformly.

## 2. 407-B — no cylinders at the support level [proved]

Write `A = T_0 ∖ S` (the co-support), `B = S ∖ T_0` (the free points, `t = |B|`), and
`c_y = v(y)\prod_{s ∈ S∩T_0}(y-s) ≠ 0` for `y ∈ A`. Then `g(y) = c_y\prod_{b∈B}(y-b)` and the
conditions read

> `\;Φ_k(B) := \sum_{y∈A} c_y\,y^{k}\prod_{b∈B}(y-b) \;=\; 0,\qquad k = 1,\dots,f^\ast.`

**Deletion identity (exact).** `\;Φ_k(B') = Φ_{k+1}(B'∖b) - b\,Φ_k(B'∖b)\;` for any `b ∈ B'`.
Hence if `Φ_k(B')` vanishes identically in `b`, both `Φ_{k+1}(B'∖b)` and `Φ_k(B'∖b)` vanish:
**deleting a free point shifts the window up by one.**

> **Theorem (no cylinders).** The conditions cannot hold identically in the free points.
>
> *Proof.* Full identical vanishing gives, after deleting all `t` free points,
> `\sum_{y∈A}c_y y^{k} = 0` for `k = 1,\dots,f^\ast+t`. The nodes of `A` are distinct and
> nonzero and `c ≠ 0`, so the Vandermonde `[y^k]` forces `|A| > f^\ast + t`. Now
> `f^\ast + t = (n-κ-w) + (w - |S∩T_0|) = n - κ - |S∩T_0|` and `|A| = |T_0| - |S∩T_0|`, so the
> inequality is exactly `\;|T_0| > n - κ`. But the line is dust: `|T_0| ≤ n - s = n - κ - a`.
> **Contradiction, with margin exactly the rung `a`.** ∎

> ### The rung is what forbids cylinders: `a ≥ 1 \iff` no support-level cylinder exists. (At the prize, `126 ≤ 128 - 2`.)

This is 398-A's theorem one level in — there, two substitutions killed the window cylinders and
left the vote stratum; here, `t` deletions kill the support cylinders and leave nothing at all.
The proof uses only distinct nodes and the dust bound: **prime-free, domain-free, uniform in the
direction.**

## 3. 407-C — rigidity [proved]

Since no cylinder exists, for each solvable configuration there are `b ∈ B` and `k ≤ f^\ast`
with `Φ_k(B∖b) ≠ 0`, and then the affine identity gives

> ### `\;b \;=\; \dfrac{Φ_{k+1}(B∖b)}{Φ_k(B∖b)}\;` — **each such free point is determined by the others.**

Equivalently: **solvable supports are rigid** — moving a single free point breaks solvability —
and the assignment (configuration) `\mapsto` (its data minus one free point) is at most
`f^\ast\,t`-to-one. This is the one-witness-one-object mechanism at the level of supports,
holding with no symmetry hypothesis and no exceptional set.

## 4. 407-D — what completeness actually is now

With 407-A and 407-B, the "degeneracy" content of the Keystone is settled: there is none. The
remaining content is purely an **incidence bound**:

> ### **Keystone (incidence form).** For every dust direction `v`, `\;\#\{S \text{ pair-free} : v ∈ V_S\} \;\lesssim\; (3^{n/4}+1)/2`, where `V_S ⊆ 𝔽^{T_0}` is the subspace of codimension `\min(f^\ast, |T_0∖S|)` cut by the window conditions of `S`. The extremal directions are the `D_n`-symmetric ones (406-C: on them the conditions become redundant, which is why the ladder is attained there).

**Honest verdict.** Rigidity does *not* by itself yield the ladder: it saves one free point per
configuration (a factor `≈ n`), while the gap between the raw support count and the ladder is
exponential. The bound must come from the incidence structure — from how the codimension-`f^\ast`
subspaces `V_S` can share a common point — and the natural extremal input is 406-C's redundancy
on symmetric directions. That is the sharp, and last, open statement of the universal half.

## 5. Status

```
407-A  PROVED: rank M_S = min(f*, |T_0 \ S|) for EVERY support -- conditions never
       dependent.  406-E's phrasing corrected (notice added).
407-B  PROVED: NO CYLINDERS at the support level; the deletion identity shifts the window,
       and the contradiction is |T_0| > n - kappa versus dust |T_0| <= n - kappa - a:
       the RUNG is exactly the margin.  Prime-free, domain-free, uniform in v.
407-C  PROVED: rigidity -- each solvable configuration has a free point determined
       affinely by the others; solvable supports are isolated.
407-D  OPEN, re-identified: the Keystone is an INCIDENCE bound (how many codim-f*
       subspaces V_S share a fixed direction), extremal on symmetric directions.
```

## Fences

407-A/B/C are complete proofs as displayed; 407-B's cylinder notion is identical vanishing as a
polynomial in the free points over the algebraic closure (the honest algebraic meaning), and the
theorem says nothing about *isolated* solutions — which are exactly what the incidence bound must
count. 407-C's saving is one point per configuration and is stated as such. 407-D is not proved;
the identification of the extremal directions with the symmetric ones rests on 406-C (redundancy)
plus R365 (the ladder count at the antipodal pencil), which is evidence and a mechanism, not a
proof of extremality. No experiments run.

**The prize is not proved.** But the substitution attack did its job and then some: it proved
that the support-level conditions never degenerate — the rung `a` being precisely the quantity
that forbids it — and in doing so it showed that the Keystone was never a degeneracy statement.
What is left is one incidence inequality about a family of subspaces indexed by supports, with
the symmetric directions as its extremal case.
