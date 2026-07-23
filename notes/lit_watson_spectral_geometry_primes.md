# Pun-guard verdict: Watson, "Spectral Geometry of the Primes" (2604.03351 / MDPI Math 13(21):3554)

*2026-07-23. Read in full at source (MDPI). A "spectral geometry / arithmetic coherence of primes"
framework surfaced by the user; assessed against our object with the pun guard. Verdict: REAL
preprint, OBJECT-DISTINCT from ours, DOES NOT TRANSFER. Recorded to prevent re-chasing on the
strength of shared vocabulary ("coherence / rigidity / spectral compression / arithmetic").*

## What it is [VERIFIED source, MDPI full text]
A self-adjoint Laplacian `L_c = D − K` on the first `N` primes, kernel `K_ij = exp(−δ_ij/δ₀)` with
`δ_ij` an arithmetic divergence (e.g. `(log(p_i/p_j))²`); Hamiltonian `H = L_c²` (a **bi-Laplacian**).
Observables: heat trace `Θ(t)=Tr e^{−tH}`, spectral dimension `d_s(t) = −2 dlogΘ/dlogt`.

## Why the headline is built-in, not arithmetic [the load-bearing skepticism]
- **`d_s = 1/2` is an operator-choice artifact.** Continuum limit `L_c → c²(−∂²_u)`, so `H` is a 1D
  bi-Laplacian; Weyl's law (order-4 op ÷ dim-1) gives `Θ ~ t^{−1/4} ⇒ d_s = 1/2` for **any** 1D
  bi-Laplacian. Primes affect only numerical fine structure. "From first principles" = "from squaring
  a 1D Laplacian."
- **No number theory in the proofs (author admits).** Thm 2 needs only kernel regularity (even,
  integrable, finite variance) — no prime gaps / PNT / sieve. §10 open problem: derive results
  "directly from prime gap estimates … firmer analytic footing" ⇒ the arithmetic mechanism is not used.
- **Spectral compression / rigidity are NUMERICAL fits, no theorems** (`α≃4`, `S~log(1/t)^{0.2−0.25}`).
- **Explicitly NOT the RMT/monodromy picture.** Paper: prime kernel behavior "cannot be attributed to
  random-matrix-type level statistics alone"; RH/zeta link is speculative Conjecture 1 (KS `<0.03`,
  `N~10⁴`, small). NO L-functions, NO Frobenius, NO monodromy; Connes NCG only a "phenomenological
  analogue."

## Why it does not transfer to us [pun-guard]
- **Object-distinct.** His "coherence" = a decaying kernel on the *sequence* `{2,3,5,…}` (primes as
  nodes; geometry of prime spacing). OUR object = character-sum / Frobenius-eigenvalue equidistribution
  of an RS-code family over ONE `F_p`, with the prime a disorder LABEL (`f=ord_n(p)`, the exceptional
  primes are exceptional by PTE/resultant arithmetic, not by sequence position). Shared words ≠ shared
  mechanism.
- **Theme-rhyme is thin.** "Arithmetic ⇒ spectral rigidity / sub-extensive" is our self-averaging
  theme, but his instance is numerical-only and not actually derived from arithmetic (operator does the
  work). Our self-averaging + the monodromy route are MORE grounded than this paper, not less.
- **The diagnostic is general but gives no lever.** `d_s(t)` applies to any spectrum incl. our
  monodromy spectrum — but that would merely RE-ENCODE C1 numerically (our open question), not resolve
  it; and our "spectral coherence" (Katz–Sarnak/Deligne equidistribution) has actual theorems this
  paper lacks. Nothing to borrow.
- **Numerology fence.** His `1/2` = (order-4 op)/(dim-1); unrelated to our Johnson `√ρ`-half or the
  critical line. Do NOT match.

## Bottom line
`[VERIFIED source; PUN — object-distinct; DOES-NOT-TRANSFER]`. The genuine "arithmetic coherence"
bearing on C1 remains the **monodromy / L-function route** (Layer-2, `layer2_monodromy_attempt.md`),
grounded where this paper is speculative. Do not re-chase Watson's framework as a technique for C1.
