# Monodromy and coding theory: what the prize problem is, and why they are the same subject

*A conceptual note placing the ℓ-adic monodromy frontier (`monodromy_setup.md`,
`monodromy_w2_problem.md`) inside the classical circle of ideas connecting
exponential sums, curves over finite fields, and codes. 2026-07-19.*

## ℓ-adic monodromy in one page

Grothendieck: an exponential sum `S(ξ) = Σ_x ψ(f_ξ(x))` over `𝔽_p` is a **trace of
Frobenius**, `S(ξ) = −Tr(Frob_p ∣ H^\bullet_c(X_ξ))`. Varying `ξ` glues the
cohomologies into a **lisse ℓ-adic sheaf** `𝓕`, with `S(ξ) = Tr(Frob_ξ ∣ 𝓕_ξ)`.
The **geometric monodromy group** `G_{geom}` is the Zariski closure of the
π₁-action on `𝓕` — how much the local system twists. **Deligne's equidistribution
theorem** (Weil II): `S(ξ)/p^{w/2}` equidistributes, as `p → ∞`, like traces of
random matrices in a maximal compact of `G_{geom}`. So the monodromy group **is**
the statistical law of the family:

- small `G_{geom}` ⇒ rigid / structured values;
- large `G_{geom}` (`GL_n`, `Sp_n`, `SO_n`) ⇒ random-matrix (Sato–Tate) scatter.

Computing `G_{geom}` for a given family is the central problem; Katz's apparatus
(GKM, ESDE) is built to do it (Kloosterman → `Sp_2`, hypergeometric, Airy, …).

**Our family.** `P(ξ) = Σ_{a∈μ_s} ψ(ξ_1 a + ⋯ + ξ_w a^w)`. The measured Gaussian
law (`P/√s` complex Gaussian, `R_k = k!s^k + N_k`) is the maximal-monodromy
outcome — precisely, joint independence of the twisted family `{T_j}` (a CLT over
the `s` subgroup terms). Proving it is a monodromy / FKM-independence computation.

## Codes and exponential sums are one subject

1. **Codes from varieties.** Algebraic-geometry (Goppa) codes read codewords off
   functions on a curve `X/𝔽_q`; length, dimension, minimum distance are governed
   by `#X(𝔽_q)` — Weil's Riemann Hypothesis for curves, the `√q` bound.
   Tsfasman–Vladut–Zink beat Gilbert–Varshamov using modular curves with many
   points. Our recurring "`√q` wall" **is** this Weil bound.

2. **Weight distributions are exponential-sum laws — computed by monodromy.** The
   weights of certain cyclic codes (dual Melas / Zetterberg) are **Kloosterman
   sums** `K(a)` (Lachaud–Wolfmann); their distribution is the distribution of
   `{K(a)}`, which Katz proved is Sato–Tate (semicircle) *because the Kloosterman
   sheaf has monodromy `Sp_2`*. The dictionary is literal:
   `\text{monodromy group of a sheaf} \longleftrightarrow \text{weight distribution of a code family}.`
   Further: the **weight enumerator ↔ the zeta / L-function**, and **MacWilliams
   duality ↔ the functional equation / Poincaré duality**. (This is why
   MacWilliams was "exponentially lossy on the ±1 restriction" in
   `coding_reframe.md` — it is the archimedean side of the wrong duality for a
   bounded-height count.)

3. **Our instance.** The list challenge is the **coset weight distribution of a
   Reed–Solomon code** on the smooth domain `μ_s`. Counting weight-`m` codewords
   in a coset is a syndrome equation, and `X_z` is assembled from `P(ξ)` by Fourier
   inversion. The **maximum** coset weight (the list size) is the `ℓ^\infty` norm of
   `{X_z}` — which is exactly why the second moment is not enough and the full
   equidistribution is needed. The monodromy of `P(ξ)` decides whether the RS coset
   weights are **uniform** (list small, capacity-decodable) or **spiky** (list
   large).

## The thesis

> A random code list-decodes to capacity. Asking whether a *structured* (algebraic,
> FFT-native) Reed–Solomon code also does is asking whether a structured object
> behaves like a random one — which is exactly asking whether its ℓ-adic monodromy
> is as large as its symmetry allows.

That is the central theme of Katz's program: algebraic families are as
equidistributed as they are permitted to be. The numerics say the monodromy here
is maximal (the code is random-like, list-decodes to capacity); proving it is the
kind of monodromy computation the machinery was built for, in a subgroup
moment-curve case that has not been done uniformly in `w`.

For STARKs: **FRI/STIR/WHIR soundness at rates approaching capacity ⟺ the
FFT-domain Reed–Solomon code behaves like a random code ⟺ maximal monodromy.** The
prover's rate is gated by a Sato–Tate law.

## Pointers

- Katz, *GKM*; *ESDE*; *Twisted L-Functions and Monodromy*; *Sommes exponentielles*.
- Deligne, *Weil II*; the equidistribution theorem.
- Lachaud–Wolfmann, *The weights of the orthogonals of the extended quadratic
  binary Goppa codes* (Kloosterman-sum weight distribution).
- Tsfasman–Vladut–Zink (AG codes beating Gilbert–Varshamov).
- Fouvry–Kowalski–Michel, *Algebraic trace functions over the primes* / *A study
  in sums of products* (joint independence of trace-function families — the
  precise shape of our `{T_j}` question).
