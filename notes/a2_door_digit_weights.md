# A2 door attempt: digit sums / Jacobi weights toward uniform-in-\(d\)

*2026-07-19. First execution of the A2 door from the minimal uniform-in-\(d\)
path. Experiment: `experiments/jacobi_weights_w2.py` (probe inline below /
same logic). Companion: `brainstorm_diagonal_jacobi.md` II, `jacobi_kernel_w2.md` §3,
`lit_sweep14` Strand 3 (BFZ), `plan_V.md` A2.*

## Target

Show that non-paired \(k=3\) assembly correlations have twist-isotypic
**weight \(\le 5\)** (size \(p^{5/2}\)) with a bound **uniform in the twist
order \(d\)** up to \(d\sim\sqrt p\).

Hoped-for shortcut (brainstorm II): Stickelberger digit sums of the Gauss
factors in \(M_j=g(\rho^j\chi^2)g(\overline\chi)\) make the weight a
combinatorial computation in \(d\).

## What was computed

For each sum-resonant class pair \((J,J')\) and each character exponent \(k\),
count the number \(N(k)\) of nontrivial Gauss factors among the twelve in
\[
\prod_{i=1}^3 M_{j_i}(\chi_k)\,\overline{M_{j'_i}(\chi_k)}
\]
(the same-\(k\) / “fiberwise” slice). Also record Stickelberger digit sums
\(V=\sum s_p(e)\) at those \(k\) attaining \(\max N\).

Scan: fixed \(p=61\) with all \(d\mid 60\); and \(d\sim\sqrt p\) for
\(p\le 257\).

## Result — shortcut FAILS

| observable | paired | non-paired | depends on \(d\)? |
|---|---|---|---|
| \(\max_k N(k)\) | **12** | **12** | **no** |
| gap \(\max N_{\mathrm{paired}}-\max N_{\mathrm{nonpaired}}\) | — | **0** | — |
| frac of \(k\) at \(\max N\) | \(\sim 0.95\)–\(0.99\) | \(\sim 0.85\)–\(0.98\) | weak |

Both paired and non-paired terms are generically **full rank-12**
(\(|\mathrm{term}|\asymp p^6\)). The measured gap
\[
|\langle C3_J,C3_{J'}\rangle|\;\sim\;
\begin{cases}
p^6(p-1)^3 & \text{paired}\\
p^6(p-1)^{5/2} & \text{non-paired}
\end{cases}
\]
is **not** visible in per-term Gauss counts or Stickelberger valuations. It
lives entirely in **oscillatory cancellation across \(k\)** (or across the
convolution fiber), not in a \(d\)-dependent drop of individual term size.

## What BFZ does and does not give

Blache–Férard–Zhu (MRL 15 / arXiv:0706.2340): for a **single** exponential
sum \(S=\sum\psi\bigl(P(x^{s})\bigr)\) with \(\deg P=w\) fixed and
composition exponent \(s=d\), the \(q\)-adic Newton polygon is bounded below
by an explicit **Hodge–Stickelberger polygon** depending only on
\((w,d,p\bmod d)\). That **is** uniform-in-\(d\) combinatorics — for one
\(L\)-function.

It does **not** compute the \(k=w+1\) **moment** / twist-isotypic weights of
the matching variety or of the Mellin-convolution object \(C3_J\). Sweep #14
already marked this gap; the digit-sum probe confirms the moment layer does
not reduce to the same single-sum HS count.

## Verdict for the A2 door

| claim | status |
|---|---|
| Kernel Stickelberger (`jacobi_kernel` §3) | still valid — valuations of \(M_j\) |
| A2 = digit computation of assembly weights | **[REFUTED as shortcut]** |
| BFZ ⇒ uniform single-sum slopes in \(d\) | **[THM, classical]** — wrong object for (V) |
| A2 door still open via | cohomology / monodromy of the **convolution** object, with \(d\) tracked |

**Residual A2 path (no digit shortcut):**

1. Identify the sheaf whose traces are \(T_J=\prod_i T_{j_i}(1,t)\) —
   namely \(\mathcal G_J=\mathcal F_{j_1}\otimes\mathcal F_{j_2}\otimes\mathcal F_{j_3}\)
   on \(\mathbb G_m\) (done: `tannakian_assembly_identify.md`).
2. Bound its weights / prove Tannakian orthogonality for non-paired pairs
   **with \(d\)-dependence controlled** (irreducibility, non-isomorphism,
   Swan/Euler growth at most \(\mathrm{poly}(d)\)).
3. Read off \(|F_3|\ll p^{5/2}\mathrm{poly}(d)\).

That is A2 proper — finite but not a Sage digit script. The A1 joint-Larsen
outreach is the parallel door to the same object.

## Consequence for the minimal uniform-in-\(d\) path

The hoped-for “A2 = Stickelberger arithmetic” collapse is closed. Uniformity
must come from **geometry of the convolution / matching object**, not from
digit sums of the kernel Gauss factors alone. Fixed-\(d\) classical proofs
(first class, cone vanishing) remain orthogonal to this door.
