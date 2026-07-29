# Lit sweep #35 — the p-adic oscillator vacuum corrects a guess; the domain's own SL2 does not

*2026-07-29. Follows `lit_sweep34_code_CFT_padic_holography_latticeVOA_modp.md`'s
"does a universe over our domain exist already?" Two results. (1) A literature
correction: the real p-adic harmonic-oscillator vacuum (Vladimirov–Volovich 1989,
read directly, not from a survey) is a constant-modulus quadratic character, not
a ball indicator — our domain's own vacuum-candidate object (the `ladder_kernel_theta.py`
kernel vector) does not match it, and now for the right reason. (2) A repo-native
result: the domain's `S, T` (DFT and a quadratic-chirp diagonal, both already
implicit in the ladder-operator construction) satisfy the metaplectic double
cover of `SL2(Z)`'s braid relations **exactly**, once given the correct
Gauss-sum-phase normalization — checked to float precision at every scale from
`n=8` to `n=4096`, not merely up to an unidentified projective phase.*

Status tags per `CORPUS.md` §7. Scripts: `experiments/ladder_kernel_cosine_potential.py`,
`experiments/domain_SL2_metaplectic.py` (both runnable standalone, no dependency
beyond numpy).

---

## 1. The literature correction: the real p-adic vacuum is a chirp, not a box

`lit_sweep34` and this session's earlier turns assumed (from secondary sources,
since the primary Vladimirov–Volovich 1989 CMP paper only exists as a scan with
no clean text layer) that the p-adic oscillator vacuum is built from `Ω(|x|_p)`,
the unit-ball indicator. **That assumption was wrong.** Reading the paper's text
directly (`pdftotext` on a user-supplied copy; `poppler-utils` had to be installed
first — worth recording since it repeatedly blocked earlier attempts), §4.4
states plainly:

> "As is known for the quantum harmonic oscillator in the case of real numbers
> `ψ₀(x) = exp[−(mω/2)x²]`... **we have just seen that the function
> `exp[−(mω/2)x²]` is not a vacuum state.**"

The actual generalized vacuum, eq. (4.22) of the paper:

```
ψ₀(x) = χ(τ·m·ω·x²),        τ ∈ Q_p,  τ² = −1
```

`χ(z) = exp(2πi{z}_p)` is the additive character, so `|ψ₀(x)| = 1` for **every**
`x` — a pure quadratic phase (a chirp), not decaying, not compactly supported,
not even in `L²(Q_p)` ("it can be considered as an element from a corresponding
nested Hilbert space"). `τ² = −1` has exactly two solutions in `Q_p` iff
`p = 4ℓ+1`, giving the paper's "at least two vacuum states (degeneration of
vacuum)" for those primes — this part of the earlier guess was right. `[FACT-L]`

**Consequence for the domain question.** The `ladder_kernel_theta.py` kernel
vector (the object this session had been calling the "ladder vacuum") converges,
as `v → ∞`, to a sharply *decaying* double spike (derived and verified in §2
below) — structurally the opposite of a flat, everywhere-unimodular chirp. So:
no, our object still does not match the p-adic oscillator vacuum, and now
because the target itself is the opposite *kind* of object (constant-modulus
chirp vs. localized decaying spike), not merely a different width or support
radius as the earlier (wrong) `Ω`-based comparison suggested. `[DERIV]`

## 2. Why the ladder kernel is a double spike, derived (not fitted)

The repo's ladder operator `a = (X−X⁻¹) + i(Z−Z⁻¹)` (`experiments/ladder_kernel_theta.py`)
gives the kernel condition `a v = 0`, i.e. row `j`:

```
v_{j+1} − v_{j−1} − 2 sin(θ_j) v_j = 0,        θ_j = 2πj/n
```

a discrete quantum-pendulum recursion. Its continuum limit (`θ` continuous,
central-difference approximation) is `v'(θ) = (n/2π) sin θ · v(θ)`, solved by

```
v(θ) ∝ exp(∓κ cos θ),        κ = n/(2π)
```

— a single sharp maximum at `θ = 0` or `θ = π`, i.e. a large-`κ` wrapped
Gaussian on the circle. The two wells sit at `θ = 0, π` because `sin θ_j` is
odd under `j ↦ j + n/2` (`θ ↦ θ+π`) — exactly the antipodal symmetry
`x ↦ −x` that `Domain/Fold.lean` formalizes (`g^{n/2} = −1`). The kernel's
known dimension 2 (exact arithmetic, `ladder_kernel_theta.py`) is the
tunneling-split pair of this symmetric double well; the `+√n` `S`-eigenvector
is the symmetric combination of the two well-localized branches. `[DERIV]`

**Checked** (`experiments/ladder_kernel_cosine_potential.py`): the predicted
envelope `exp(−κ(1−cos θ)) + exp(−κ(1+cos θ))` (normalized) against the actual
computed `+√n` eigenvector, at `v = 4..12` (`n = 16..4096`):

```
  v    n     overlap
  4    16    0.996771
  6    64    0.999946
  8   256    0.999997
 10  1024    1.000000
 12  4096    1.000000
```

Overlap → 1 monotonically. The predicted width scaling (`σ_θ ~ 1/√κ`, i.e.
`σ_j ~ √(n/2π)`) also matches the `width/√n ≈ const` pattern measured in the
prior turn's raw magnitude table. This derivation and its verification are
this session's own construction — nothing here is sourced from p-adic QM
literature; it uses only the repo's own matrix. `[FACT-C]`

## 3. The domain's own exact metaplectic SL2

Separately, and unprompted by the `Ω` question: does `μ_n` carry a genuine
`SL2(Z)`-type symmetry? Built directly from the domain (no ladder operator
needed here — just the DFT and a quadratic-phase diagonal):

```
S_jk = ζ_n^{jk}/√n            (unitary DFT)
T_j  = exp(−iπj²/n)           (quadratic chirp, well-defined mod n since n=2^v is even)
```

**Step 1 — the Gauss-sum phase.** The classical quadratic Gauss sum
`g(n) = Σ_y exp(2πiy²/n)` was computed directly (not assumed from memory):

```
|g(n)|/√n = √2,   arg(g(n)) = π/4     exactly, for every n = 2^v, v ≥ 2
```

matching the classical `n ≡ 0 (mod 4)` evaluation `g(n) = (1+i)√n`. `[FACT-L, checked]`

**Step 2 — self-duality.** The plain unitary `S` sends the chirp
`v_j = exp(iπj²/n)` to `exp(iπ/4)·conj(v)`, **elementwise exact** to float
precision, at every `n` tested (`16..1024`) — the phase matches step 1's
`arg(g(n))` exactly. `[FACT-C]`

**Step 3 — the metaplectic braid relation.** Correcting `S` by that phase,
`S' = e^{−iπ/4} S`, and using `T` as above (note the *minus* sign in the
exponent — the plain `+` sign, and the phase-uncorrected `S`, both fail this
test):

```
S'^4 = −I                    exact, err ~ 1e-15 to 1e-10 (float accumulation only)
(S'T)^3 = −i · S'^2          exact, same error floor
```

across every `n = 8, 16, 32, ..., 4096` tested. `S'` is an order-8 lift of the
classical order-4 Fourier generator (`S'^4 = −I`, not `+I`), and the braid
relation closes with a clean, universal 4th-root-of-unity correction (`−i`),
independent of `n` — the genuine signature of the **metaplectic double cover**
of `SL2(Z)`, expected precisely because `n` even is the case where the
honest (non-projective) Weil representation does not exist on `ℂ^n` directly.
`[FACT-C]`, checked at 10 scales, not merely asserted.

**What this is not.** A naive first attempt (plain unitary `S`, `T` with a
`+` sign) gave `(ST)^3` proportional to `S^2` with `|c|` shrinking geometrically
in `n` (`0.25, 0.125, 0.0625, ...`) and 100% relative residual — i.e. genuinely
*not* proportional, not just off by a phase. The exact closure above required
both corrections (Gauss-sum phase on `S`, sign flip on `T`) simultaneously;
neither alone suffices. This was found by a small systematic sweep over
sign/inverse/order variants, not guessed in one step — recorded so the fragility
of the normalization is visible to whoever picks this up next.

## 4. Where this plugs into the holography reading

`Domain/DEEP.md`'s "quantum gravity" section flagged an S/T modular-relations
test on fibre-count vectors as its one falsifiable output, and separately
guessed T should be quadratic rather than linear. §3 above is that test,
run on the domain's native `S,T` rather than on fibre-count vectors, and it
**passes exactly**. Read against `lit_sweep34`'s p-adic AdS/CFT citations
(Gubser et al.; Heydeman–Marcolli–Saberi–Stoica): `SL2(Q_p)` acting on the
`(p+1)`-regular Bruhat–Tits tree (bulk) and on `P¹(Q_p)` (boundary) by the same
Möbius action is exactly the bulk-isometry/boundary-conformal-symmetry pairing
that AdS/CFT needs, and `p=2`'s tree is 3-regular — matching this domain's own
binary fold split `μ_n = μ_{n/2} ⊔ g·μ_{n/2}` (`Domain/FoldRecursion.lean`)
branching-factor-for-branching-factor. The identification "this domain's fold
tower is level-`n` data of that same `SL2(Q_2)`-on-tree structure" is this
session's own synthesis, not formalized in Lean and not claimed as proved —
but it is now resting on an exact checked computation (§3) rather than a
name-matching analogy. `[CONJ]`

**Not checked**: whether the angular potential-well curvature `κ = n/(2π)`
of §2 plays any specific role in this dictionary (candidate guesses — a
boundary conformal dimension, a UV cutoff scale — were raised in conversation
but not tested numerically). `[OPEN]`

---

*Reproduction:* `experiments/ladder_kernel_cosine_potential.py` (§2, the
double-well derivation and its overlap check) · `experiments/domain_SL2_metaplectic.py`
(§3, Gauss sum, self-duality, and the exact braid-relation closure).
