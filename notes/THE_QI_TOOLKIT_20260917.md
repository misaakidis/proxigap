# Which QI tools apply, and which are blind before they are tried

*2026-09-17. Harness `experiments/ns1003fn_qi_tools.py` (`PASS W1 … W5`, 10 s, stdlib). Follow-up to
`ns1003fm`: given the QI framing — a **dark sector of a diagonal free-fermion circuit** on `k+1`
qubits carrying the QFT phase ladder — what would a quantum information theorist reach for? **Six of
nine tools fail the acceptance test; the three that pass are already in the corpus.** `(K1)` and the
prize are not proved.*

---

## The scorecard

Acceptance test (`THE_REPRESENTATION_DICTIONARY` §3): *does the tool know the conductor is a power of
two?* `(K1)` is true at `H = 8` and false at `H = 6`, so a tool that cannot tell them apart cannot
prove it.

| tool | passes? | why |
|---|---|---|
| stabilizer / Gottesman–Knill | **no** | the circuit is Clifford+`T` by construction; simulability is not non-vanishing |
| magic monotones, stabilizer rank | **no** | they bound simulation cost, not whether a trace is zero |
| discrete Wigner / contextuality | **n/a** | the tool *does not exist* at `d = 2^k` (W2) |
| entanglement measures | **no** | there is no entanglement — `U` is a tensor product (`ns1003fm` Q3) |
| matchgate / free-fermion simulation | **no** | says the quantity is computable, not that it is nonzero |
| Lee–Yang / zero location | **no** | the zeros fill the circle, and `CM_BLINDNESS` already kills the class (W3) |
| **uncertainty principles** | `[X]` **NO** | *corrected 2026-09-17.* This row asserted the **refuted** restoration clause. `UP_LOCUS_REFUTED_20260915:56`: the fold-injective locus does **not** exclude the combs — half-combs (`\{0,2,4,6\} ⊂ ℤ/16`) are fold-injective and violate the bound by `3`, exhaustive at `n = 8, 16`. What stands is *"the obstruction is the residue field, not the group"*. See `THE_PARAMETRIC_CONDITION_20260917` §5(a). |
| **Clifford-cyclotomic exact synthesis** | **YES** | its denominator exponent *is* our `𝔭`-adic ladder (W4) |
| **CRT register factorisation** | **YES** | 2-power `=` one tensor factor `=` Lam–Leung (W1) |

---

## W1 — the domain property is a tensor factorisation `[P]`

By CRT a `d`-dimensional qudit factorises into prime-power qudits: `ℂ^6 = ℂ^2 \otimes ℂ^3`,
`ℂ^{12} = ℂ^4 \otimes ℂ^3`, while `ℂ^8, ℂ^{16}, ℂ^{32}` have **one** factor. And the `H = 6` dark
state `\{0,2,4\}` is **exactly** `\{0\}\times ℤ/3` under CRT — the **qutrit factor with the qubit
factor held fixed** (verified).

At `H = 2^k` the smallest nontrivial subgroup is `\{0,h\}` — the antipodal pair (verified for
`k = 2…5`). So:

> **"The conductor is a two-power" reads, as a register statement: there is only one tensor factor,
> and the only sub-register a dark state could hide in is the one the hypothesis removes.**

That is Lam–Leung at `p = 2`, in QI language.

## W2 — the one QI classification tool does not exist here `[P]`

The discrete Wigner function needs `2^{-1} \bmod d`, and `2` is invertible mod `d` iff `d` is **odd**
(verified `d = 3…39`). Gross's theorem — *Wigner-positive `⟺` stabilizer* — is an odd-dimension
theorem; at `d = 2^k` the construction needs `d \to 2d` and the classification is lost.

> The QI tool that would separate "classical" from "magic" states is unavailable in **precisely** our
> regime, and for the same reason everything else fails: **2 is not a unit.**

## W3 — zero-location tools have nothing to grip `[P]`

`E_T(z) = \prod_t(1+zζ^t)` has all its zeros at `z = -ζ^{-t}`, **on** the unit circle (verified).
Lee–Yang, Hurwitz and sector theorems need the zeros confined to a sector or half-plane;
fold-injectivity forbids only **antipodal** pairs, which is not a sector condition — e.g. the
pair-free `H = 8`, `T = [0,1,3,6]` has zeros in no open half-plane.

And the general form is already a theorem here: `CM_BLINDNESS_20260917` — *"every instrument that
factors through the absolute values `|·|_w` is constant on conjugation-symmetric data. Valuations,
Newton polygons, energies, Mahler measure, house bounds, **Lee–Yang** — all blind, and blind before
they are tried."* Credited, not claimed.

## W4 — the one toolkit whose primitives match `[P]`

FGKM15's denominator base for the Clifford-cyclotomic group at 2-power conductor is
`β = 2\cos(π/2^k) = ζ + ζ^{-1}`, and in our normalisation

$$v(β) = 2 \ \text{ exactly},\qquad v(2) = h,$$

verified at `k = 2,3,4,5`. **So one FGKM denominator step is two `𝔭`-steps, and `h/2` of them make
exactly one octave** — the QI synthesis literature's *denominator exponent* and the campaign's
`𝔭`-adic ladder are the same ruler at scale 2.

`notes/litreview_20260908/item7a` already flags FGKM15 Thm 4.1 as *"the closest published external
analogue of a `v`-ladder — an EXACT `𝔭`-adic-valuation formula at 2-power conductor"*. What this adds
is the conversion factor. **It is a dictionary entry, not a theorem:** that framework bookkeeps the
valuation of a *fixed matrix*; it proves nothing nonzero.

---

## Reading

The QI toolkit is mostly conductor-agnostic and therefore cannot decide `(K1)` — the same verdict as
every import this session. Two things are worth keeping:

1. **W2 is a pattern, not a coincidence.** The discrete Wigner function, the ghost map (`R306`), the
   Frenkel/Chebotarev proof, and route 1's positivity all fail at `d = 2^k` for one reason. The
   campaign's own summary of it is `CM_BLINDNESS`'s *"the obstruction is the residue field, not the
   group"*. QI reproduces it independently: **the classical-vs-magic classification is an
   odd-dimension theorem.**
2. **W4 is the one open lead with matching primitives.** Nothing in FGKM proves non-vanishing, but it
   is the only external body of work that runs a `𝔭`-adic valuation ladder at 2-power conductor for
   its own reasons — and `item7a` already shortlisted it. The conversion `v(β) = 2` is what a next
   agent needs to read their bounds in our units.

**Fence.** W1–W4 verified at the stated ranges; the Wigner and Gross statements are cited, not
re-proved; `CM_BLINDNESS` and `item7a` are credited. **`(K1)`, `(KS)` and the prize are not proved.**
