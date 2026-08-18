# THE PRIZE — ROUND 306 (analytic): the qubit factorisation, explored — **the code is a one-qubit projector** (`ρ = 2^{-r}` ⟺ "the top `r` frequency qubits are `|0⟩`", so the prize's four rates `1/2,1/4,1/8,1/16` are exactly the qubit ladder `r = 1,2,3,4`, and `ρ = 1/2` is the unique rate at which **both the code and its dual are single-qubit projectors**); **the factorisation is the FFT's, not the group's** (`ℤ/2^v` is cyclic — the tensor structure comes from the radix-2 circuit), whose entangling gates are precisely the **twiddle factors**, giving the sharpest statement yet of what FRI is: **the QFT circuit with every controlled-phase replaced by a random product phase, followed by a projective measurement of that qubit** — de-entangle, randomise, measure, once per round — and R154's law becomes *the bad challenges are exactly those that restore the entangling gate*; **only one of the `1+n` crystals is qubit-local** (the fold's is `X` on the top qubit; the `n` inversions are negations, which mix all bits through carries) — the qubit explanation of R186's bit-reversal finding; **the one-loop margin is a symmetry-sector density of states**, `\binom{128}{64}/2^{128} = 1/\sqrt{64π} = 2^{-3.826}` exactly, so `ε^*` is set at the full-space value while every attack lives in the zero-magnetisation sector; and the **complexity dichotomy**: the two free structures are the two low-bond-dimension families, in the two orderings that bit-reversal exchanges

**2026-08-18.** Analytic. Exploring INSIGHTS §I.5 — "the subgroup flag is the qubit factorisation."

---

## 1. What the factorisation is, and what it is not

`ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}` by writing the index in binary, `i = \sum_j i_j2^j`. Three cautions kept
throughout:

- **It is not a group factorisation.** `ℤ/2^v` is *cyclic*; it does not split as a product. The
  tensor structure is imported from the **radix-2 FFT**, i.e. it is a choice of circuit, not of
  group. Consequences must survive a change of ordering (bit reversal), and §6 shows they do —
  informatively.
- **The metric is wrong for Hilbert arguments.** Hamming distance is `ℓ^0/ℓ^1`; every conclusion
  below is about *operators, locality and complexity*, never about norms (R276 §7).
- **The dyadic filtration is the qubit filtration**: `μ_{2^j}` = "the low `v-j` position qubits are
  `|0⟩`", the ultrametric `v_𝔮(ζ^a-ζ^b) = 2^{v_2(a-b)}` reads the **lowest differing bit**, and the
  antipodal map is `X` on the **top** position qubit.

## 2. The code is a one-qubit projector — and the rate ladder is the qubit ladder

`𝒞 = RS[𝔽,μ_n,k]` is, in the frequency (Fourier) basis, the span of frequencies `0,\dots,k-1`. At
`ρ = k/n = 2^{-r}`:

> ### `\;Π_𝒞 \;=\; \big(|0\rangle\!\langle0|\big)^{\otimes r}_{\text{top }r\text{ frequency qubits}} \otimes I\;` — **the code is the `r`-qubit condition "the top `r` frequency qubits are zero."** The prize's four rates `\{1/2,1/4,1/8,1/16\}` are exactly `r = 1,2,3,4`: **the rate ladder is the qubit ladder.**

Two immediate readings:

- **`ρ = 1/2` is distinguished**: it is the unique prize rate at which the code *and its dual* are
  each single-qubit projectors (`j_{v-1} = 0` and `j_{v-1} = 1`). At `ρ = 1/4` the code is a
  two-qubit product condition but its complement is not a product at all. *This is the qubit-level
  reason `ρ = 1/2` has been the campaign's cleanest case* — and it is consistent with R183's finding
  that `ρ = 1/2` is what centres Sperner's layer.
- **The two-projector problem, sharpened** (R276): the code projector is **factor-local** (a
  product operator supported on `r` frequency qubits); the error-support projector `Π_T` is
  diagonal in the position basis and **generically entangled**. The prize is therefore an incidence
  between *the most local possible projector in one basis* and *a generic projector in the
  conjugate basis*.

## 3. FRI is the QFT circuit, de-entangled

The quantum Fourier transform on `v` qubits is `H`-gates interleaved with **controlled-phase**
gates `R_k = \mathrm{diag}(1, e^{2πi/2^k})` — and those controlled phases are precisely the
**twiddle factors** of the radix-2 FFT. Strip them and the circuit collapses to `H^{\otimes v}`, a
product transform with no entanglement. So:

> ### **The twiddle factors are exactly the entangling gates of the FFT.**

Now read FRI. One fold is `c(x) = a(x^2) + x\,b(x^2) \mapsto a(y) + β\,b(y)`: a butterfly stage in
which the index-dependent twiddle `ω^i` is replaced by a **single global `β`**, and one of the two
outputs is kept.

> ### **FRI is the QFT circuit with every controlled-phase replaced by a random *product* phase, followed by a projective measurement of that qubit.** Each round: **de-entangle, randomise, measure.** This is why the fold is exactly lossless as a map (the replaced gate is still unitary) and why FRI's soundness is a *measurement* statement rather than an algebraic one.
>
> And R154's law becomes one sentence: **the bad challenges are exactly the `β` that restore the entangling gate** — the adversary wins precisely when the random product phase coincides with the true controlled phase on the relevant support. ("The twiddle alphabet is the torsion" is the statement that the honest controlled phases are `μ_n`-valued.)

## 4. Only one crystal is qubit-local — the bit-reversal finding, explained

- The **fold crystal** (`T = -T`) is invariance under `i \mapsto i + n/2`, i.e. **`X` on the top
  position qubit** — a single-qubit symmetry, the most local operator available.
- The **`n` inversion crystals** (`T = c/T`) are `i \mapsto \text{const} - i`: negation on `ℤ/2^v`,
  which propagates **carries** through every bit. Negation is not a product operator; it is
  maximally non-local in this factorisation.

> ### **Exactly one of the `1+n` free structures is qubit-local.** This is the qubit-factorisation explanation of R186's measured fact that *only the fold's crystal is the bit-reversal/FFT one* and that inversion pairs are never rev-adjacent (0 out of 128). The dihedral group of R177-B splits, under the factorisation, into one local generator and `n` non-local ones.

## 5. The one-loop margin is a symmetry-sector density of states

The crystal counts choices of antipodal pairs — the **zero-magnetisation sector** of `128` spins:

> `\dfrac{\binom{128}{64}}{2^{128}} \;=\; \dfrac{1}{\sqrt{64π}} \;=\; 2^{-3.826}` **exactly** (to the stated precision), and `\sqrt{πn/4} = 2^{3.826}`.

> ### `ε^*|𝔽| = 2^{127}` is the **full-space** value; every known attack lives in a **symmetry sector**, whose dimension is smaller by exactly the sector's density of states. **The prize's margin is the entropy deficit of a symmetry sector relative to the space it sits in** — one loop, four bits, and the same `1/\sqrt{πm}` that the campaign has met as a Gaussian prefactor, a fluctuation determinant, a central binomial and a vacuum energy. Five names, one local central limit theorem.

## 6. The complexity dichotomy — and the two orderings bit-reversal exchanges

View a *family* of subsets as a language over the `n` positions and ask for its automaton width
(equivalently, the bond dimension of its indicator as a tensor network):

| family | recognising automaton | width |
|---|---|---|
| **phase class** `\{T : \sum_{i∈T}i ≡ c\}` | carry the running sum mod `n`, scanning positions in **natural order** | `n = 256` |
| **crystal** `\{T : T = -T\}` | compare `i` with `i+n/2`, scanning in **paired (bit-reversal) order** | `2` |
| a generic interpolation family | — | exponential |

> ### **The two free structures are the two low-width families, and they are low-width in the two orderings that bit reversal exchanges.** The crystal is width-2 in bit-reversal order and exponential in natural order; the phase class is width-`n` in natural order. R186's "the spectral tries and the domain-side crystal tower are bit-reversal duals" is exactly this — and it explains, at the level of *complexity* rather than algebra, why the campaign's two mechanisms never merge: they are cheap in different circuits.
>
> **Conjectural form of the classification, in this language:** *a large list forces a small-width family.* This is the Gottesman–Knill/tensor-network shadow of "free = enumerable" (R276), now stated as a property of the family rather than of the operations — and it comes with its own toolbox (automaton counting, communication complexity across a cut) that the campaign has never used.

## 7. What the factorisation cannot do

Stated so no later round mistakes the lens for a method:

- **No norms.** Hamming is not Hilbert; entanglement/bond-dimension arguments bound *simulability
  and description length*, not *counts*. A small-width family can be small; nothing here forbids a
  large family of large width — that implication is precisely the conjecture in §6, not a theorem.
- **Basis dependence.** Every locality statement is relative to a circuit; §6 turns this from a
  weakness into information, but a claim that survives only one ordering is a claim about that
  ordering.
- **It classifies, it does not select.** The dichotomy is another statement about *which structures
  are free* — and by R300 the wall is *which instance is exceptional*. The qubit lens is on the
  classified side of the campaign's divide and cannot cross it.

## 8. New items

```
306-A  rate = qubits: rho = 2^-r  <=>  the code is the r-qubit projector "top r frequency
       qubits are |0>"; the prize's four rates are r = 1..4; rho = 1/2 is the unique rate at
       which BOTH the code and its dual are single-qubit projectors.
306-B  FRI = the QFT circuit with each controlled-phase (twiddle) replaced by a random product
       phase, then that qubit measured. De-entangle, randomise, measure. Bad challenges = the
       challenges that restore the entangling gate.
306-C  exactly one of the 1+n crystals is qubit-local (the fold's = X on the top qubit); the n
       inversions are negations, non-local through carries. Explains R186's bit-reversal fact.
306-D  the margin is a symmetry-sector density of states: C(128,64)/2^128 = 1/sqrt(64 pi) =
       2^-3.826. eps* is the full-space value; the attacks live in the zero-magnetisation sector.
306-E  complexity dichotomy: phase class = width-n automaton in natural order; crystal = width-2
       in bit-reversal order; generic = exponential. Conjecture: large list => small width.
       New toolbox (automaton counting / communication complexity across a cut), never used here.
rank   306-E is the only one with a method attached; 306-B is the best statement of FRI the
       campaign has produced and belongs in the protocol write-up; 306-A/C/D are explanations of
       facts already proved, and belong in the frame documents.
```

## Fences

§2 is exact (the code is a frequency interval whose endpoints are powers of two at these rates);
the "dual is also one-qubit at `ρ = 1/2`" remark uses `k = n/2` only. §3's identification of
twiddles with controlled-phase gates is the standard QFT circuit; the FRI reading is a
correspondence of formulas (butterfly with index-dependent twiddle vs global `β`, one output kept),
**not** a claim that FRI is a quantum algorithm — no quantum resource is invoked anywhere. §4 is
exact arithmetic on `ℤ/2^v` (negation carries). §5's identity is the standard central-binomial
asymptotic, matching the campaign's measured `2^{-3.826}`. §6's widths are displayed constructions;
the *conjecture* is labelled as such, and no bound follows from it as stated. §7 is the honest
scope. No computation was run.

**The prize is not proved.** But the lens paid for itself in explanations: the rate ladder is a
qubit ladder, `ρ = 1/2` is distinguished for a structural reason, the margin is the density of
states of a symmetry sector, only one crystal is local — and FRI, stated in this language, is the
Fourier transform with its entanglement replaced by chance.
