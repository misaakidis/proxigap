# BRAINSTORM — where the angular/radial rigidity pattern appears
**2026-08-16.** A *different* pattern from `BRAINSTORM_THE_BAND_ACROSS_SCIENCE`: that one matched
the band's six-feature signature. This one matches R96–R97's structure, which is sharper and more
specific:

> **A symmetry group `G` decomposes the state space into modes carrying an *angular* index (which
> irrep) and a *radial* index (which shell of a tower). Rigidity holds only when **all** angular
> modes are constrained. The dynamics available moves **purely radially** — it changes shells and
> never adds an angular mode. And the parameter regime sits at **maximal splitting**: every irrep
> is one-dimensional, which is exactly where rigidity is weakest.**

Here: `G = (ℤ/n)^×` (Galois), angular `= u` (odd part of the moment index) `=` the conjugate
`σ_u`, radial `= v₂(r) =` the fold level, and `p ≡ 1 mod n` forces `Φ_n` to split into `φ(n)`
linear factors — total splitting.

---

## 1. Partial waves and inverse scattering — the closest match

A central potential decomposes scattering into **partial waves** indexed by `ℓ` (angular) with a
radial equation for each. A purely radial probe returns one channel; **reconstructing the potential
requires the phase shifts of *all* `ℓ`** (Gel'fand–Levitan, Marchenko).

- **What is exact.** "Rigidity needs every angular channel; a radial operation supplies none" is the
  same statement in both settings. Our band width `q` supplies `⌈q/2⌉` of `φ(n)` channels; the
  fold supplies zero.
- **What transfers.** Inverse scattering *from partial data* is a studied problem with a known
  ambiguity theory — the set of potentials consistent with a subset of phase shifts. **That is the
  right shape for "what can `⌈q/2⌉` conjugates determine?"**, which is R96's open trade curve.

## 2. Zeeman splitting — why the *split* prime is the hard case

An unperturbed degenerate multiplet transforms in a single high-dimensional irrep. Turn on a field
and it splits into `2ℓ+1` singlets, each alone in its symmetry class.

> **Inert prime ↔ intact multiplet; totally split prime ↔ fully Zeeman-split.**
> Dvornicich–Zannier's engine is that multiplication by `ξ` has minimal polynomial `Φ_Q` of degree
> `φ(Q)` — **the multiplet is intact**. At `p ≡ 1 mod n` it has split into 128 singlets and the
> minimal polynomial has degree 1. **Nothing is protected because nothing is degenerate.**

And the prize forces the splitting: `μ_n ⊆ 𝔽_p^×` *is* `n ∣ p−1`. The corpus's own phrase for the
same fact — *"maximal angular degeneracy and `n = 2^b` (maximal radial tower)"* — says the deployed
instance is the worst case on both axes at once.

## 3. Symmetry-extended Maxwell rigidity — the session's first theorem is its last

Maxwell–Calladine counts mechanisms and states of self-stress; **Fowler–Guest's symmetry extension
counts them per irrep**, and a framework is rigid iff it is rigid **in every irrep** — a framework
can be globally over-braced and still have a mechanism living in one representation.

> That is *literally* "rigidity requires all angular modes". **R-M — the symmetry-extended Maxwell
> rule, proved in this programme's first round, 81 cells — and R96's Galois obstruction are the
> same theorem in two languages.**

**What transfers, concretely:** R-M's per-irrep counting can be run on the *band* problem — decompose
the `q` band conditions into isotypic components of `(ℤ/n)^×` and count constraints against freedoms
irrep by irrep. That is an executable calculation and it would say **which** angular modes the
attack leaves unconstrained, not just how many.

## 4. FFT: Cooley–Tukey is radial, Good–Thomas is angular — and for `n = 2^a` the angular one does not exist

The radix-2 butterfly **is** our fold (`x ↦ x²` on `μ_n`): it halves the group, mapping character
index `k ↦ 2k`, i.e. `a ↦ a+1` with the odd part `u` fixed — **purely radial**. The
**Good–Thomas / prime-factor** FFT splits along *coprime* factors of `n` — **angular**, mixing
different odd parts.

> **For `n = 2^a` there is only one prime, so the Good–Thomas decomposition does not exist.** That
> is R96's Reason 1 (`Σ_{p|Q}(p−2) = 0` for 2-power orders) restated as a fact about algorithms:
> the smooth domain admits *only* the radial factorisation.

*Speculative but cheap:* embedding `μ_n ⊂ μ_{3n}` introduces an odd prime and hence a Good–Thomas
axis. Whether any of the resulting angular room is usable — the prize fixes `n = 2^a`, but auxiliary
constructions need not — is untested.

## 5. FPUT and mode non-mixing — energy that stays in its channel

Fermi–Pasta–Ulam–Tsingou: energy placed in one normal mode fails to equipartition; the modes do not
mix, and the system recurs. The whole phenomenon *is* the absence of angular mixing.

> The fold is exactly such a dynamics: it transports structure up and down the radial tower forever
> without ever coupling `u` to `u'`. **R83's filtration is lossless precisely because it is
> non-mixing — and non-mixing is why it cannot reach rigidity.** Losslessness and uselessness have
> the same cause.

## 6. Spectral rigidity: Poisson versus GOE

Integrable systems have many commuting symmetries, hence one-dimensional irreps, hence **no level
repulsion and Poisson statistics**; chaotic systems have GOE statistics and strong **spectral
rigidity** (the Dyson–Mehta `Δ₃` statistic).

> **Total splitting puts us in the integrable/Poisson regime**, where levels do not repel and
> coincidences are *not* suppressed. Our "exceptional primes" are exactly unsuppressed coincidences.
> The literature's rigidity theorems all live on the GOE side.

## 7. Energy versus amplitude — the `ℓ₂`/`ℓ∞` mismatch (R97 §C)

A ternary vector of full weight has `ℓ₂` norm `11.31` against a Gaussian `λ₁` of `10.89`: **it is
invisible to an energy norm and visible only to an amplitude bound.** Physically this is the
difference between a localized spike and a low-amplitude excitation spread over the whole system —
same energy, different physics (saturation, nonlinearity, condensation). The crossover is exact at
`b = 118.6`, and R97 §D showed the rows that matter sit on the visible side.

## 8. And one identification worth recording

The Galois action **is the monodromy** of the cover `x ↦ x^n`. So "angular index = monodromy
representation" and "the fold is a radial deformation that does not change the monodromy" — which
connects to the corpus's existing `monodromy_coding.md` / `monodromy_setup.md` line of work, and
says what those notes were measuring: the angular data.

---

## What actually transfers, ranked

1. **§3 — run R-M's per-irrep counting on the band problem.** Executable now, and it answers a
   sharper question than R96 posed: *which* angular modes are unconstrained.
2. **§1 — the inverse-problem-from-partial-data framing.** The right shape for "what do `⌈q/2⌉` of
   `φ(n)` conjugates determine?", with an existing ambiguity theory.
3. **§4 — the Good–Thomas observation**, plus the cheap speculative test of enlarging to `μ_{3n}`.
4. §§2, 5, 6, 7 are **explanatory**: they say why the regime is hard and why the programme's own
   tools behave as they do. They carry no technique.

**Fences.** §§1–8 are analogies selected to match R96–R97's structure, and I have marked which
carry technique and which are explanatory. §3's claim that R-M and R96 are "the same theorem in two
languages" is an interpretation — they are the same *shape* (rigidity is per-irrep), not the same
statement, and R-M concerns a real framework while R96 concerns a Galois module. §4's `μ_{3n}`
suggestion is untested and may be empty, since the prize fixes `n = 2^a`. **Nothing here is
evidence about the prize's answer. The prize is not proved.**
