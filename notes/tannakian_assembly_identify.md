# Identify \(\mathcal G_J\): Tannakian assembly, free vs not free

*2026-07-19. Step 1 of the residual A2 / A1 path after the digit-sum door
closed (`a2_door_digit_weights.md`). Companion primers:
`primer_monodromy_mellin_V.md` §§4.3–4.5; assembly identity in
`moment_assembly_w2.md`; kernel sheaves in `jacobi_kernel_w2.md`.*

## 0. Correction of packaging language

Earlier shorthand said “middle convolution of three kernels.” The correct
Parseval face for the **assembly** step is:

| side | object |
|---|---|
| \(t\)-line | \(T_J(t)=\prod_{i=1}^3 T_{j_i}(1,t)\) — **pointwise product** |
| sheaf | \(\mathcal G_J=\mathcal F_{j_1}\otimes\mathcal F_{j_2}\otimes\mathcal F_{j_3}\) — **tensor** of kernel sheaves on \(\mathbb G_m\) |
| Mellin | \(C3_J=\mathrm{Mellin}(T_J)=M_{j_1}\circledast M_{j_2}\circledast M_{j_3}\) — **convolution** of spectra |

**Middle convolution** is the dual operation (Mellin \(\mapsto\) product). It is
how each **individual** kernel / hypergeometric sheaf \(\mathcal F_j\) is built
from Artin–Schreier and Kummer data (Gauss-pair \(g(\rho^j\chi^2)g(\overline\chi)\)).
Assembly correlates **tensors** of those kernels, not a further mid-convolution
of three \(\mathcal F_j\).

## 1. Name the kernel sheaf \(\mathcal F_j\)

On \(\mathbb G_m\) with coordinate \(t\), the dense kernel
\[
T_j(1,t)=\sum_{a\in\mathbb F_p^\times}\rho^j(a)\,\psi\bigl(a+t a^2\bigr)
\]
is the trace function of an \(\ell\)-adic sheaf \(\mathcal F_j\) (Artin–Schreier
of the phase \(a+ta^2\), Kummer-twisted by \(\rho^j\), pushed forward in \(a\);
equivalently a rank-\(\le 2\) hypergeometric / Kloosterman-type object on
\(\mathbb G_m\)). Its Mellin transform is the verified identity
\[
M_j(\chi)=g(\rho^j\chi^2)\,g(\overline\chi).
\]

- Even \(j\) at \(d=4\): often degenerates to rank 1 after HD (first-class proof).
- Odd \(j\): generically **rank 2** (Salié / hypergeometric) — the rank obstruction.

## 2. Name the assembly sheaf \(\mathcal G_J\)

For \(J=(j_1,j_2,j_3)\),
\[
\mathcal G_J\;:=\;\mathcal F_{j_1}\otimes\mathcal F_{j_2}\otimes\mathcal F_{j_3}
\quad\text{on }\mathbb G_m.
\]
Trace function \(=T_J\). Mellin transform \(=C3_J\) (up to the standard
normalization constants already pinned in `moment_assembly_w2.md`).

The dense correlation is then
\[
\sum_{t\neq 0}T_J(t)\,\overline{T_{J'}(t)}
\;=\;
\text{(Plancherel)}\;
\langle C3_J,C3_{J'}\rangle\big/\mathrm{const},
\]
i.e. the \(\ell^2\) overlap of two Mellin transforms — precisely the input to
Katz’s equidistribution / Tannakian orthogonality machine.

## 3. What is free (philosophy)

From Katz, *Convolution and Equidistribution* (AMS 180), for geometrically
irreducible perverse sheaves \(M,N\) on \(\mathbb G_m\) satisfying condition **P**:

- Mellin values \(S(M,\chi)\) equidistribute in a compact form of the geometric
  monodromy group as \(\chi\) varies;
- distinct irreps are orthogonal on average in that compact group
  (**Tannakian orthogonality**);
- hence \(\lvert\sum_\chi S(M,\chi)\overline{S(N,\chi)}\rvert\) is typically
  square-root size in \(\#\{\chi\}\) when \(M\not\simeq N\).

If non-paired \(\mathcal G_J,\mathcal G_{J'}\) are irreducible and non-isomorphic,
the assembly conjecture is the **expected** output of this machine.

## 4. What is not free (checklist)

| # | task | status |
|---|---|---|
| **I1** | Identify \(\mathcal F_j\) and \(\mathcal G_J\) with the explicit traces above | **DONE** (this note) — naming only; not a purity proof |
| **I2** | Prove \(\mathcal G_J\) is geometrically irreducible (or classify its irreducible summands) for generic \(J\), **uniformly in \(d\)** up to \(d\sim\sqrt p\) | **OPEN** |
| **I3** | Prove \(\mathcal G_J\not\simeq\mathcal G_{J'}\) geometrically whenever \(J\not\sim J'\) (and \(\sum j\equiv\sum j'\pmod d\)), uniform in \(d\) | **OPEN** — probe below |
| **I4** | Extract the sharp rate \(\lvert\langle C3_J,C3_{J'}\rangle\rvert\ll_\varepsilon p^{6+\varepsilon}(p-1)^{5/2}\) from Deligne RH + equidistribution discrepancy (including shared summands / Kummer contaminants) | **OPEN** |
| **I5** | Handle rank-1 degenerations and congruence cases (\(d=4\), \(p\bmod 8\)) as specializations of the same statement, not a separate zoo | **PARTIAL** — Thms in `first_class_theorem.md`, `rank2_cone_vanishing.md` |

**I2–I4 are the residual A2.** Digit sums cannot replace them
(`a2_door_digit_weights.md`). A1 (joint Larsen for \(\{T_j\}\)) is the
parallel door to the same cancellation, phrased at the \(\xi\)-plane rather
than at \(\mathcal G_J\).

## 5. Non-isomorphism probe [MEASURED]

If \(\mathcal G_J\simeq\mathcal G_{J'}\) as geometric local systems, their
trace functions agree for all extensions \(\mathbb F_{p^r}\) (up to
isomorphism), hence in particular the functions \(T_J,T_{J'}\) on
\(\mathbb F_p^\times\) are equal, and \(C3_J\equiv C3_{J'}\) as lists.

**Test** (`experiments/tannakian_identify_probe.py`): for sum-resonant
non-paired \((J,J')\), compare

1. \(\lVert C3_J-C3_{J'}\rVert_2\big/\lVert C3_J\rVert_2\) — relative \(\ell^2\) gap of spectra;
2. cosine \(\lvert\langle C3_J,C3_{J'}\rangle\rvert\big/(\lVert C3_J\rVert\lVert C3_{J'}\rVert)\) — the assembly cosine.

**Expectation.** Non-isomorphic ⇒ spectra not proportional ⇒ relative gap
\(\asymp 1\); cosine \(\asymp (p-1)^{-1/2}\) (near-orthogonal). Isomorphic ⇒
gap \(0\), cosine \(1\).

Outcome (`experiments/tannakian_identify_probe.py`, 2026-07-19):

| \(p,d\) | paired mean cos | nonpair min gap | nonpair mean cos / \(n^{-1/2}\) |
|---|---|---|---|
| \(61,4\) | \(1.000\) | \(1.09\) | \(0.54\) |
| \(61,5\) | \(1.000\) | \(1.08\) | \(0.70\) |
| \(73,8\) | \(1.000\) | \(1.07\) | \(0.41\) |
| \(101,10\) | \(1.000\) | \(1.07\) | \(0.62\) |

Non-paired spectra are **not equal** (gap \(\gtrsim 1\)); cosines sit at the
random-phase scale. **Consistent with I3**, not a proof.

## 6. Hand-off

- **For primers / undergrad path:** §§0–2 + primer §§4.3–4.5.
- **For A1 outreach:** circulate I2–I4 as the Mellin/\(\mathbb G_m\) form of
  the joint-independence problem (`monodromy_w2_problem.md`), with \(\mathcal G_J\)
  named.
- **For A2 proper:** compute Swan conductors / Euler characteristics of
  \(\mathcal G_J\) as functions of \(d\), or apply a Larsen alternative to
  \(\mathcal G_J\) itself when \(J\) is fixed and \(d\) grows.
