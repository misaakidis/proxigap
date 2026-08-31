# Agent prompt — literature review: the physics and mathematics behind a 2-adic "no-dark-state" program

*(Self-contained; paste into a research agent with web/library access. 2026-08-31, S lane.)*

---

You are doing a **literature review** for a mathematics research program. The
program's target statement (context only — do not review its own domain): for
every "pair-free" configuration `U ⊆ μ_{2h}` (`h = 2^κ`, roots of unity; no two
elements antipodal), the third elementary symmetric function `e₃(U) ∈ ℤ[ζ_{2h}]`
is nonzero mod 4 — equivalently, the triple-sum count function of a set
`T ⊆ ℤ/2h` with no two elements `h` apart is never `h`-periodic mod 4. **Do NOT
review the Reed–Solomon / proximity-gap / SNARK literature** (another workstream
owns it), and never cite the "rs-mca"/circulant-Hadamard genre.

We have reformulated the problem in a local-ring frame with a quantum-mechanics
dictionary. We want: **(a)** canonical citations for each tool we use; **(b)**
known theorems that subsume or shortcut our lemmas; **(c)** concrete proposals
for a more elegant proof chain, each citing its enabling theorem.

## Our framework (all you need)

Work in `M = 𝔽₂[y]/(y^h − 1) = 𝔽₂[z]/(z^h)`, `z = 1+y`, `h = 2^κ` — a chain
ring; depth = `z`-adic valuation. Key objects and home-grown results:

1. The **sampler** `σ₃: y ↦ y³` is a wild automorphism (`σ₃(z) = z(1+z+z²)`)
   with the **jump law** `depth((σ₃−1)z^n) = n + 2^{v₂(n)}`; "dispersion"
   `E(n) = 2^{v₂(n)} = 1/|n|₂`.
2. **Chain ideals are subgroup-norm ideals**: `z^{h−2^t} = Σ_{g ∈ 2^tℤ/h} y^g`
   exactly; elements of depth `≥ h−2^t` are unions of `2^t`-coset supports.
3. **Depth–weight bound**: for a set `A ⊆ ℤ/h` with indicator `m_A`,
   `v_z(m_A) ≤ h − h/|A|`, with **equality iff `A` is a coset of a 2-power
   subgroup**.
4. **Fredholm alternative**: `im(σ₃−1)` = elements whose `⟨3⟩`-orbit sums are
   even; `coker ≅ 𝔽₂[C₂]^{⊕(κ−2)} ⊕ 𝔽₂^{⊕3}` ("mass modes + charge doublets").
5. The **dark equation** `(K+V)g = drive` with `K = σ₃−1`,
   `V = mult(Ē₂+1) + mult(Ē₁)·Frob` (`Frob: z ↦ z²`); safety = no solution on a
   prescribed "occupied" span. The protected "charge" is the quadratic character
   `χ_{−2}` (conductor 8; `⟨3⟩ = \ker χ_{−2}`); detecting functionals carry a
   twist `−2/3` with `χ_{−2}(−2/3) = −1`.
6. **Block surgery**: solution-relevant configurations decompose into *lifts*
   (`t + 2S'`), *packets* (`B ⊕ \{0, h/2\}`), and *parity-coset blocks*, with
   exact transport lemmas per move (e.g. packets: the cubic layer is invisible
   mod 4 and the carry channel carries the one-octave descent).
7. **Uncertainty relation**: `|A|·(h − v_z(m_A)) ≥ h`; "coherent states" =
   the 2-power cosets.
8. On the integer line: the phase condition is `(1+q)^h \mid Ẽ₃(q)` over
   `𝔽₂[q]` for the triple-sum generating polynomial (an `h`-fold zero at
   `q = 1`); consequences: spread `≥ h`, a middle "solo window" with all counts
   even, forced odd "companion" counts at distance `h` below the extremes.

## Review targets

For each target: canonical references (full citations, theorem/page numbers
where possible), the sharpest known theorem, and an explicit verdict: does it
**subsume**, **match**, or is it **related-only** to our result?

1. **Repeated-root cyclic codes** of length `2^κ` over `𝔽₂` (= ideals of the
   chain ring): minimum weights and weight distributions of `(z^D)` — do
   Castagnoli–Massey–Schoeller–von Seemann (1991), Berman (1967, semisimple
   abelian codes), van Lint, or successors already contain our depth–weight
   bound (#3) and the coset classification of minimum-weight words?
2. **Modular group algebras / Jennings–radical filtration** of `𝔽₂[ℤ/2^κ]`:
   our depth = the radical filtration; known structure of socle series, units,
   and the filtration's combinatorics.
3. **p-adic quantum mechanics / ultrametric analysis**: the Vladimirov
   fractional operator and its spectrum; **Kozyrev's p-adic wavelets**
   (eigenfunctions of Vladimirov's operator); ultrametric diffusion
   (Avetisov et al.); Vladimirov–Volovich–Zelenov (book). Is our dispersion
   `E(n) = 1/|n|₂` the Vladimirov spectrum in disguise? Are our depth modes
   Kozyrev wavelets?
4. **Dark states / coherent population trapping / EIT**: existence and no-go
   conditions for dark states in Λ/three-level systems (Arimondo's review;
   Fleischhauer–Imamoğlu–Marangos RMP 2005): what are the *algebraic*
   conditions used to prove a dark state cannot exist?
5. **Superselection & protection**: Wick–Wightman–Wigner superselection;
   Wigner–Eckart; Kramers degeneracy; **topological protection of zero modes**
   (Kitaev chain / Majorana pairs; SSH; mod-2 index of Atiyah–Singer; spectral
   flow): the standard proof shapes for "a symmetric perturbation cannot lift a
   protected mode."
6. **'t Hooft anomaly matching and anomaly inflow** (Callan–Harvey; Witten's
   SU(2) mod-2 anomaly): the logical template "index invariant under symmetric
   deformation ⟹ evaluate on a reference configuration."
7. **Sum rules** (Thomas–Reiche–Kuhn / f-sum): the commutator-identity skeleton;
   any discrete, finite-field, or mod-2 analogs in the literature.
8. **Uncertainty principles in finite/local settings**: Donoho–Stark; Tao's
   uncertainty principle for `ℤ/p`; Meshulam (finite abelian groups); anything
   for group algebras of 2-groups: is our `|A|·(h−v) ≥ h` (#7) a known
   support-vs-radical-degree uncertainty principle?
9. **Additive combinatorics**: divisibility of sumset counting polynomials by
   `(1+q)^N`; zero-sum theory and **Davenport constants of 2-groups** (our
   moment-vanishing towers are zero-sum-flavored); the turnpike/beltway problem
   (recovering sets from sum multisets); Kneser's theorem and
   Erdős–Ko–Rado (we use both).
10. **The Nottingham group and wild ramification** (our `σ₃` is a depth-1
    Nottingham element); Artin–Schreier(–Witt) theory in characteristic 2.
11. **Equal-characteristic twins**: Carlitz module / `𝔽_q[t]`-arithmetic
    analogies for our line polynomial and its `(1+q)^h`-divisibility.

## Output format

(i) Annotated bibliography grouped by target. (ii) A **lemma-correspondence
table**: our result ↔ literature theorem ↔ verdict (subsumes / matches /
related-only). (iii) **Up to five proposals** for simplifying our chain, each
naming the enabling theorem and the step it would replace. (iv) Explicit
"likely already known" flags, with references, for: the depth–weight bound, the
coset classification, the jump law, the Fredholm alternative, the dispersion
relation. Mark every speculative connection as speculative. Prefer primary
sources.
