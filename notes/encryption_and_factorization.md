# Does Crystalline "run encryption"? How is factorization involved? — honest reconsider

*2026-07-22, orchestrator. User "think again". Two halves: the encryption premise is
CORRECTED; the factorization premise is CENTRAL but not the kind crypto suggests. Tags per
admissibility rule.*

## Half 1: Crystalline does NOT run encryption [CORRECTION of the premise]
Crystalline is a PROVER (a STARK). Encryption != proving. It provides:
- SOUNDNESS/integrity (proof a computation ran correctly), and optionally
- ZERO-KNOWLEDGE = concealment of the WITNESS while proving the statement (certainty
  without data).
It does NOT provide confidentiality-by-key: it is TRANSPARENT, public-coin, NO SECRET KEY
anywhere. What looks encryption-adjacent, disambiguated:
- HASHING (Poseidon, the glass phase) = commitment/binding — NOT encryption (one-way, no
  decryption key).
- COMMITMENT = bind+hide — NOT encryption (not decryptable by a key; opened by revealing).
- ZK concealment = hides the witness — NOT ciphertext.
Honest statement: Crystalline can CERTIFY that an encryption was performed correctly (prove
"I encrypted m under k to get c") like any other computation, and ZK can hide m while doing
so — but the encryption itself is a SEPARATE algorithm Crystalline certifies, not one it
runs. Proving/committing/concealing are three things; encrypting is a fourth it does not do.

## Half 2: factorization is CENTRAL — but POLYNOMIAL, not integer
POLYNOMIAL FACTORIZATION is not merely involved; it is THE SUBJECT [EXACT]:
- THE ROOT is a factorization statement: n | p-1  <=>  X^n - 1 splits completely into n
  distinct LINEAR factors over F_p  <=>  Frobenius trivial  <=>  f = ord_n(p) = 1. Our
  whole domain design is "make X^n-1 split completely" = "make the cyclotomic factorization
  maximal".
- THE FOLD IS FACTORIZATION: X^n - 1 = (X^{n/2}-1)(X^{n/2}+1); mu_{n/2} = the squares =
  roots of the first factor. Each decimation step is one factorization of the vanishing
  polynomial; the FRI tower is the RECURSIVE FACTORIZATION of X^n - 1 down to linears.
- DELINEATION = incomplete factorization: the missing log n in the exponent = f = the
  degree of the irreducible factors when X^n-1 does NOT split fully (Kyber's incomplete
  NTT = f=2 = the polynomial factors into quadratics, not linears).
- THE EXCEPTIONAL PRIMES = anomalous CYCLOTOMIC-RESULTANT factorization: they are primes
  dividing Res(Phi_32, ...) beyond their share = anomalous factorization behavior of
  cyclotomic pair-resultants.

INTEGER FACTORIZATION (RSA-style) is DELIBERATELY ABSENT [the PQ feature]:
- Crystalline's soundness rests on hashing + the code (information-theoretic counting), NOT
  on the hardness of factoring integers. There is no modulus to factor, no RSA, no secret.
- This ABSENCE is the point: Shor's algorithm FACTORS integers (and takes discrete logs);
  Crystalline gives Shor NOTHING TO FACTOR (opacity principle: the structure is public).
  Factorization-freedom = quantum immunity of the core.

THE TWO KINDS MEET at the VDF (squaring trinity, implications note): a VDF squares in a
group of UNKNOWN ORDER = a group whose order we cannot factor (RSA/class group). "Order
known & smooth (fully factored into 2s)" -> the FOLD (fast). "Order unknown (unfactorable)"
-> the VDF (slow, meters time). The order's FACTORIZATION STATUS toggles the same squaring
map between compression and delay. So integer factorization appears in the machine only if
you add a VDF for time; the certify core is factorization-free.

## One-liner
Crystalline proves and conceals; it does not encrypt. Factorization is central as
POLYNOMIAL factorization (X^n-1 splitting = THE ROOT; the fold = recursive factorization;
cyclotomic resultants = the exceptional primes) and deliberately ABSENT as INTEGER
factorization (which is exactly why the core is post-quantum). The two meet only at an
optional VDF, where "can you factor the group order?" toggles fold vs delay.
