# External literature search prompt (2026-07-21)

*Self-contained. Hand this to an online research agent verbatim. Targets are ordered by value to
us; Target A is the one whose resolution would close a central open problem.*

---

## Copy from here

**Context.** Let `p` be a prime, `n = 2^v` with `n | p − 1`, and let `μ_n ≤ 𝔽_p^×` be the
multiplicative subgroup of order `n` (a "smooth" / FFT-friendly evaluation domain, as used in
FRI/STARK proof systems). For a subset `M ⊆ μ_n` of size `m`, let

```
    E_w(M) = ( p_1(M), p_2(M), …, p_w(M) ) ∈ 𝔽_p^w ,       p_j(M) = Σ_{a∈M} a^j
```

be its first `w` power sums. Define the **worst-case fibre count**

```
    Λ_max(m, w)  =  max_{z ∈ 𝔽_p^w}  #{ M ⊆ μ_n : |M| = m,  E_w(M) = z } .
```

This equals the worst-case Reed–Solomon list size on the evaluation domain `μ_n`. The open
problem is whether `Λ_max(m,w) ≤ poly(n)` **uniformly in `m`**, in the regime `w = γn` with `γ`
a constant in roughly `(1/log n, 1/8)` and `p` of size around `n²` or larger.

Equivalently, in algebraic-geometry form: normalising one root to 1, sporadic solutions are the
points of the affine variety

```
    V_{m,w} = { x ∈ 𝔸^{m−1} : e_j(x) = (−1)^j , j = 1..w }
```

(`e_j` = elementary symmetric polynomials), which is a **complete intersection of dimension
`m − 1 − w` and degree `w!`**, and one wants to bound `#( V_{m,w} ∩ μ_n^{m−1} )` — the number of
points of a variety lying on a **multiplicative-subgroup grid**.

Please answer the following, each with precise bibliographic references (author, title, venue,
year, theorem number), and state clearly when the answer is "not found in the literature".

---

### TARGET A (highest value) — point counts on subgroup grids in dimension ≥ 2

Is there **any** theorem bounding `#( V ∩ H^r )` where `V ⊆ 𝔸^r` is an absolutely irreducible
variety over `𝔽_p` of dimension `d ≥ 2` and small degree, and `H ≤ 𝔽_p^×` is a multiplicative
subgroup of order `n` with `n | p − 1` and `n ≈ p^{1/2}` (or more generally `n ≈ p^{1/d'}` for
small `d'`)?

Specifically sought: a bound of the form `#(V ∩ H^r) ≪ n^{d−δ}` for some `δ > 0`, **uniform in
the coefficients of `V`**; or `≪ n^r/p^{codim} + (error better than p^{d−1/2})`.

The **curve case (`d = 1`) is known** to us — Corvaja–Zannier (JEMS 15, 2013, Cor. 2),
García–Voloch (JNT 30, 1988), Makarychev–Vyugin (*Solutions of polynomial equations in subgroups
of `𝔽_p^*`*, Arnold Math. J. 2019). **We want the higher-dimensional analogue**, which we have
been unable to locate.

Relevant names to check: Corvaja–Zannier; Shparlinski; Kerr–Mérai–Shparlinski; Chang;
Bourgain–Chang; Makarychev–Vyugin; Cilleruelo; Heath-Brown–Konyagin; Shkredov; Rudnev;
Stevens–de Zeeuw. Also: any "Manin–Mumford mod `p`" *counting* result (as opposed to Zariski-closure
statements), and any extension of **Stepanov's method to systems of equations in `k ≥ 2`
subgroup variables**.

**Secondary, related:** for multiplicative character sums `Σ_{x ∈ V(𝔽_p)} ∏ χ_i(x_i)` over a
smooth quadric `V` of dimension `d ≥ 2` intersected with `𝔾_m^r`, is full square-root cancellation
`O(p^{d/2})` available? Do the nondegeneracy hypotheses of Katz (IMRN 2007, Thms 1.1–1.2),
Adolphson–Sperber, Fu–Wan, or Rojas-León hold for a quadric of the specific shape
`Σ x_i² + Σ_{i<j} x_i x_j + Σ x_i + 1` restricted to the torus, for *all* nontrivial character
tuples?

### TARGET B (most achievable) — removing a hypothesis from Makarychev–Vyugin

Makarychev–Vyugin (Arnold Math. J. 2019), Theorem 2, bounds the number of solutions of a
polynomial equation in a multiplicative subgroup, giving roughly `|G|^{2/3}` for plane curves.
Its hypothesis includes `P(0,0) = 0`.

**Question:** is there a version, extension, or successor result **without** the `P(0,0) = 0`
hypothesis — i.e. applying to curves with non-zero constant term, such as
`b² + bc + c² + b + c + 1 = 0`? Note that translating to fix the constant term does **not**
preserve a multiplicative-subgroup grid, so the hypothesis cannot be removed by a change of
variables. Has anyone published such an extension, or explicitly noted the obstruction?

### TARGET C (potentially decisive) — is there an impossibility for Reed–Solomon?

Guruswami–Umans–Vadhan (*Extractors and condensers from univariate polynomials*, ECCC TR06-134,
2006) construct a **lossless** condenser from Parvaresh–Vardy codes, and separately show that
plain **Reed–Solomon** codes yield a condenser retaining a `(1 − α)` fraction of min-entropy —
i.e. a **lossy** one. Lossless condensers are equivalent to unbalanced bipartite expanders with
vertex expansion greater than half the left degree.

**Question:** has anyone proved an **impossibility / lower bound** showing that plain
Reed–Solomon (as opposed to Parvaresh–Vardy or folded RS) **cannot** yield a lossless condenser,
or cannot achieve near-optimal vertex expansion, in some parameter regime? We are trying to
distinguish "not known how" from "provably impossible" — the latter would bear on whether our
open problem is even true.

Check: follow-ups and citations of GUV (TR06-134 / JACM 2009); Ta-Shma–Umans; Ta-Shma–Umans–
Zuckerman; Capalbo–Reingold–Vadhan–Wigderson; Kahale (*Eigenvalues and expansion of regular
graphs*, JACM 1995) and any successor addressing whether the spectral `d/2` barrier is
circumventable; and any lower-bound literature on RS-based extractors/condensers specifically.

### TARGET D — `B_h[g]` constants of the moment curve over a multiplicative subgroup

Let `P_w = { (x, x², …, x^w) : x ∈ μ_n } ⊆ 𝔽_p^w`. Is there **any** literature bounding
`max_z #{ m-subsets of P_w summing to z }` — equivalently, the number of `m`-subsets of `μ_n` with
prescribed first `w` power sums — for `w` growing linearly in `n`?

Adjacent phrasings worth searching: *Vandermonde varieties over finite fields* (Vaccarino, Riener)
intersected with subgroup grids; *fibres of the symmetric-function / Chow map restricted to a
multiplicative subgroup*; *number of monic divisors of `X^n − 1` in a prescribed affine flat of
coefficient space*; *sparse/lacunary root counting over `𝔽_p` with roots constrained to a
subgroup*.

Also, for background: is the following known and to whom is it attributed? *For `S` a Sidon
(`B_2[1]`) set of size `k` in an abelian group, the maximum number of `m`-subsets with a common
sum is at most `C(k, m−2)/C(m,2)`, and this is attained up to a factor 2 by Singer/Bose–Chowla
perfect difference sets and by the full parabola `{(x,x²) : x ∈ 𝔽_q} ⊆ 𝔽_q²`.* (Check O'Bryant's
dynamic survey on Sidon sequences; Cilleruelo; Ruzsa; Trujillo; Vinuesa; Erdős–Freud on
"`B_2` sets that are not `B_3`".)

### TARGET E — coset weight distributions of *split* BCH codes at *intermediate* weight

Equivalent face of the same problem: bound the number of ternary (`{−1,0,+1}`) balanced vectors
of weight `2m` whose mod-`p` DFT vanishes on `w+1` consecutive frequencies, where the defining
roots lie in the **base field** `𝔽_p` (a *split* BCH code, since `n | p − 1`), with rate `→ 1` and
designed distance `Θ(n)`.

Search Charpin's coset-weight-distribution work (and Charpin–Helleseth–Zinoviev), Assmus–Mattson,
Helleseth, and any literature on **non-primitive, base-field-rooted** BCH codes.

**Crucial qualifier:** we need the coset distribution at an **intermediate** weight, strictly
inside the covering radius, maximised over cosets. We do **not** want coset leader weights, the
covering radius itself, or results of the form "which cosets achieve covering radius" — those are
provably useless for us.

---

## DO NOT SEARCH — already swept, repeatedly, and closed

Please do not spend effort on these; we have covered them and they are dead ends for our regime:

- **Reed–Solomon deep holes** (Cheng–Murray; Wu–Hong; Li–Wan; Liao; Zhuang–Cheng–Li; Kaipa;
  Zhang–Wan–Kaipa; Guruswami–Vardy; Cohen–Honkala–Litsyn–Lobstein). Swept four times. Structural
  reason it cannot apply: deep holes sit at the covering radius, which corresponds to `w = 0`,
  where our count is trivially maximal.
- **Guruswami–Sudan / Johnson-radius list-decoding bounds** — capped at `1 − √ρ` by construction.
- **Weil/Deligne character-sum bounds over `μ_n`** — the relevant phase has degree `Θ(n)` at our
  parameters, making completed estimates vacuous.
- **Random or generic Reed–Solomon codes achieving list-decoding capacity** (Brakensiek–Gopi–Makam;
  Guo–Zhang; Alrabiah–Guruswami–Li). Wrong quantifier: our evaluation set is a specific
  deterministic subgroup, and these results are blind to the evaluation set.
- **Energy / Cauchy–Schwarz / second-moment bounds** on `Σ_z r(z)²` — known to give only `n^{3/2}`
  here, and provably insufficient (the informative moment order grows like `log n`).
- **MacWilliams / MDS weight enumerators** — depend only on `(n, k, q)` and are therefore blind
  to the evaluation set, while the answer demonstrably depends on it.

## Output format requested

For each target: (1) the best matching results with full citations and theorem numbers;
(2) whether the exact question is answered, partially answered, or **not found**; (3) if partially,
precisely which hypothesis or parameter range fails to match; (4) any survey or reference work
that would be the right place to look next. Please distinguish clearly between "I found a paper
stating this" and "I am inferring this" — and prefer explicit "not found" over a loose match.
