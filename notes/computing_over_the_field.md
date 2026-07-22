# How the crystallic machine computes over primes / fields

*2026-07-22, orchestrator. Foundations for the final paper. Standard finite-field/
arithmetization theory (cited as such) + where OUR theorems enter (the sampling soundness).
Honest scope tags.*

## Why a PRIME (not just any modulus)
F_p = integers mod p. Prime p makes F_p a FIELD: every nonzero element has an inverse, so
you can DIVIDE. Three consequences, each load-bearing:
- Division => polynomials behave: a degree-d polynomial has <= d roots (fails over a
  non-field with zero-divisors). This root bound is the soundness backbone (Schwartz-Zippel).
- F_p^x (nonzero elements under x) is CYCLIC of order p-1 => has a generator => roots of
  unity => the smooth domain mu_n whenever n | p-1. The 2-adicity of p-1 (BabyBear: 2^27 |
  p-1) is exactly how many FFT-friendly roots exist. This is why the prime is 2-power-smooth.
- Composite modulus would have zero-divisors: no division, root bound fails, FFT breaks,
  soundness collapses. Prime is not a convenience; it is a requirement.

## The THREE faces of F_p the machine uses (each does one job)
1. ADDITIVE (F_p, +): the VALUES and linear algebra. Trace entries, linear combinations,
   the syndrome map E_w (linear). Cheap ops live here.
2. MULTIPLICATIVE (F_p^x, x): the cyclic group => roots of unity => the DOMAIN mu_n =>
   the NTT/FFT. This is the "inverter": it converts between COEFFICIENT form (a polynomial's
   coefficients) and EVALUATION form (its values on mu_n) in O(n log n). Time = multiplication
   by the generator g (the AIR clock). The fold = the norm map on this group.
3. POLYNOMIAL (F_p[X]): the trace is ENCODED as a polynomial; low-degree = the code;
   constraints = polynomial identities; the fold = a map on polynomials. The CERTIFY lives here.

## The mechanism, end to end
1. ENCODE: program values -> field elements (a bit = x with x^2=x; an integer < p = itself;
   a big integer = several limbs). Everything becomes elements of F_p.
2. TRACE: the run is a T x w table of field elements (the time-crystal); each step's
   transition is expressed as field arithmetic (the transition polynomial C(s_t,s_{t+1})=0).
3. LOW-DEGREE EXTENSION: interpolate each trace column to a polynomial over the trace
   subgroup <g>, then EVALUATE it on the larger domain mu_n (the "blowup", rate = |<g>|/n).
   Result: a Reed-Solomon codeword. (This is the NTT, face 2.)
4. CONSTRAINTS AS VANISHING: a valid trace makes every constraint polynomial VANISH on the
   trace domain => it is DIVISIBLE by the vanishing polynomial Z(X)=X^T-1 => the quotient
   is a low-degree polynomial. Committing to the quotient proves divisibility, i.e.
   correctness. (Face 3.)
5. COMMIT: Merkle/Diamantane over the codeword evaluations (a vector commitment).
6. RANDOM-POINT CHECK: SCHWARTZ-ZIPPEL — a nonzero degree-d polynomial is nonzero at a
   random point with probability >= 1 - d/p. So SAMPLE a few points of the committed
   codeword; if the identities hold there, they hold everywhere w.h.p. Soundness error
   ~ degree / |F|. THIS is why the field must be finite (a domain to sample) and why bigger
   |F| = better soundness.

## The prime's SIZE = soundness; extension fields = amplification
- Per-query soundness error ~ degree / p. A bigger prime buys soundness bits per query
  (the ledger / base-vs-extension lever).
- EXTENSION FIELD F_{p^k} = F_p[X]/(irreducible degree-k poly): an element is a k-tuple over
  F_p; arithmetic is polynomial arithmetic mod the irreducible. Challenges are drawn from
  F_{p^k} to get ~k*log p soundness bits per query while keeping DATA in the cheap base F_p
  (the split design; x^5-2 over BabyBear).

## Where OUR theorems enter (honest scope)
- Field arithmetic, the NTT, low-degree extension, Schwartz-Zippel, arithmetization: ALL
  STANDARD. We claim none of it.
- What we contribute: the sampling in step 6 is checked against a COMMITTED code, and the
  real soundness question is "how many words are CLOSE to the code but encode a BAD trace"
  = LIST DECODING / PROXIMITY GAPS. Lambda_max, the melting curve, proximity gaps past
  Johnson, and C1 are the theory of exactly that — how tightly the random-point check can be
  trusted on the smooth domain mu_n. The field mechanics are the setting; our theorems are
  the soundness law of checking over that field.

One line: the machine computes over F_p by using its three faces at once — additive for
values, multiplicative (roots of unity => NTT) for the transform, polynomial for the
certify — and the prime is what makes division, the FFT domain, and the Schwartz-Zippel root
bound all exist together; our theorems govern how much the random-point check can be trusted.
