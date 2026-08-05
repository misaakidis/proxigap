# Dirac / Slater / Wick / NCG / grand canonical — the fermionic
# determinant thread, the relocated archimedean debt, and two
# runnable measurements

Orchestrator note (2026-08-05, user seeds: Dirac equation /
Dirac fields / holomorphic Fock space (oscillator rep) / Slater
determinant / Wick's theorem / noncommutative geometry / grand
canonical ensemble). Orchestrator's brainstorm; reasoner #11
(opus) adjudicates as R271. A parallel opus builder runs the two
measurements (§3/§5) into experiments/ncg_wick_comb.* — consume
if landed, else note pending. Consult duties: R197 (Dirac/
spinors — OWNS the spinor ground; odd sector = antiperiodic;
do not re-litigate), R123 (fermions disassembled), R145 (π₁ —
no exchange loops; statistics UNDEFINED; R270's boundary on
NAME THE FIELD), R270 (t-conservation law, no ladder operators,
hard-core sector, the sixth costume — this round composes onto
it), Stabilizer.lean + R119 (comb = stabilizer = Gaussian
ground state), the finite Stone–von Neumann bank (#53; S/T
operator identity), R100 (Maslov = mod-8 anomaly), R59/R67
(symplectic/polarization), R116 (bulk ultrametricity /
holography), R267 (the archimedean-datum closure), R264b+R270b
(NAME THE FIELD with its new scope boundary), R69 + the
sepRes lemmas in the Lean spine (pow_dvd_sepRes_twistPoly_
dyadic — the ACTUAL banked definition of sepRes, verify before
§1 claims anything), #79 (pending generating-function check),
R138 (UHF/powder-trace), R247 (norm-ledger FORM line). Not
banked. [OK] = own-knowledge.

## §1. SLATER = VANDERMONDE = sepRes? (identity candidate,
##    matrix level ONLY)

The Slater determinant of configuration S through the DFT
matrix is det of the Vandermonde submatrix on S — up to row
scaling, Π_{i<j in S}(ω_i − ω_j) [OK]. The spine owns a
product-of-differences/resultant family (sepRes; R69's global
evaluation; the dyadic divisibility lemmas). ADJUDICATE: is
"Slater determinant of S" identical (up to banked
normalization) to a sepRes-family object, or merely of the same
species? Check the Lean definition, not my description. All
fermionic VOCABULARY fenced by R123/R145 — the claim is about
matrices; "antisymmetry" enters only as det's alternating
property, which is field-side (two-row).

## §2. THE SECOND LEDGER (the round's sharpest candidate —
##    counting law loudest here)

The Vandermonde over DISTINCT points never vanishes in char 0;
mod p it vanishes iff p DIVIDES a product of differences —
a fixed finite list of nonzero algebraic integers per cell.
That is the finite-ledger MECHANISM verbatim (R247: N(p) via
prime-above-p dividing a fixed finite list of nonzero norms).
Candidate: the LEDGER PATTERN has a second instance — the
census ledger (differences BETWEEN configurations) and the
Slater/discriminant ledger (differences WITHIN one) — same
theorem shape (finite list ⟹ hard cutoff), different objects.
If it types: bank the pattern-instance row with both cutoffs
explicitly distinct; a "Slater P_max" is then computable at
small cells (do NOT commission — register). COUNTING LAW AT
FULL STRENGTH: shape-sharing is family B, zero bits; any
"therefore the discriminant ledger informs harith" dies at the
gate. Also check: does the char ≥ n+1 one-liner (R270d) make
the Slater ledger VACUOUS at admissible instances (all
differences of n-th roots have norms with only small prime
factors? — the discriminant of x^n − 1 is n^n-ish [OK]; if its
prime support is exactly {p | n·(small)}, then at admissible p
the Slater determinant NEVER vanishes — a clean theorem
candidate: fermionic amplitudes are nonvanishing wherever the
crystal exists, the exact inverse of the bosonic suppression
zeros). That inversion, if it holds, is the round's keeper:
bosonic amplitudes have symmetry zeros; fermionic ones are
UNIT-like at every admissible instance.

## §3. NCG — THE SPECTRAL TRIPLE RELOCATES THE ARCHIMEDEAN
##    DEBT (adjudication + the builder's measurement A)

Connes: geometry = (A, H, D); distance d(x,y) = sup{|f(x)−f(y)|
: ||[D,f]|| ≤ 1} [OK]. The sup and the operator norm are
archimedean structure. Candidate row: NCG is the strongest
points-free geometry and it still fails the crystal at the SAME
absence R267 named — the debt is relocated (space → operator
norm), not discharged. On the RENDERED side (ℂ supplies the
norm; NAME THE FIELD applies within its R270 boundary — this
is a continuous quantity from a coefficient field, the rule's
home turf), finite spectral triples exist and the distances are
computable. MEASUREMENT A (builder): n = 16, A = diagonal
(functions on rendered μ_n), H = ℂ^n; D1 = the standard cycle
difference operator (CONTROL — expected [OK]: Connes distance
= path/arc-type metric); D2 = the shell operator (diagonal in
the FREQUENCY basis, eigenvalue 2^{−v₂(r)} or v₂(r) — state
choice and stick to it). Compute d(x,y) exactly where a closed
form/reduction exists; else rigorous upper+lower bounds via
feasible test functions and duality. PRE-REGISTERED ordinal
question: does the D2 distance sort pairs by the 2-adic/tree
structure (count ultrametric-inequality violations: 0 = tree-
compatible) or by arc distance? Tree-compatible → the rendered
operator algebra can see the bulk's ultrametric (a holography-
echo FACT, R116-adjacent, dictionary grade); arc-sorted → the
rendering's metric is archimedean all the way down (equally
banked). Bounds that fail to separate → INCONCLUSIVE, said so.

## §4. THE OSCILLATOR REPRESENTATION — THE CRYSTAL HAS IT IN
##    WEIL COSTUME, NOT HOLOMORPHIC (naming)

The holomorphic/Bargmann Fock model is BUILT from ladder
operators (z, d/dz) [OK]; R270f measured zero t-violations —
no ladder operators exist in-model. So the holomorphic model
is ABSENT-WITH-REASON (R270's conservation law is the reason).
What the crystal owns instead is banked: the S/T algebra =
finite Stone–von Neumann (#53) = the finite Weil/oscillator
representation [OK], with R100's Maslov-as-mod-8 as its
anomaly. Naming candidate at R211's fence: "the crystal's
oscillator representation is the Weil representation; the
holomorphic polarization is un-instantiable." Check the
polarization thread (R59) for prior claims; independence from
R100 (cite, don't re-derive).

## §5. WICK = THE STABILIZER FORMALISM'S CORRELATOR FACE
##    (adjudication + builder's measurement B)

Wick: Gaussian states ⟺ all correlators factor into pair sums
[OK]. Comb = stabilizer (Lean) = Gaussian ground state (R119);
discrete Hudson [OK: Gross — odd-d stabilizer states = states
with nonnegative discrete Wigner function = finite Gaussians;
flag the odd-d hypothesis vs our even n honestly — this may be
where it dies]. MEASUREMENT B (builder): comb states at
(16, t=4) and (64, t=8): compute 2-, 4-, 6-point correlators
of the rendered state exactly; test Wick factorization on the
nose. PRE-REGISTERED: exact ⟹ "Wick's crystal home is the
stabilizer formalism" (naming with a measured fact); violation
⟹ report magnitude, and the even-n/odd-d boundary of discrete
Hudson is the suspected reason — either is content.

## §6. GRAND CANONICAL ≡ CANONICAL, EXACTLY (absence-with-
##    reason + a naming for #79)

Chemical potential couples to number EXCHANGE; R270f: nothing
in-model changes t. So: fugacity = bookkeeping variable; number
variance ≡ 0; the grand partition function = the generating
function over cells — which is EXACTLY pending item #79's
object, now with its ensemble name. Bank: grand canonical
reduces to canonical in-model with the conservation law as
reason; any rendered account requiring number fluctuation is
out-of-model (state which established phenomena that touches —
two-row, no cosmology claims).

## For R271 (reasoner #11)

(a) §1 identity vs species — against the Lean sepRes
definition. (b) §2 the second-ledger typing + the
nonvanishing-at-admissible-instances theorem candidate (the
keeper if it holds; counting law at full strength; register,
don't commission, any Slater-P_max computation). (c) §3 the
relocation row + consume builder A if landed. (d) §4 the Weil
naming at its fence. (e) §5 consume builder B if landed; the
odd-d flag adjudicated honestly. (f) §6 the collapse row +
name #79. Fences: two-row on ALL physics vocabulary [OK];
R197/R123/R145 own their ground — compose, don't reopen;
nothing feeds BIT-GAIN; gates derived; the standing ~one-half
brief-error prior (verify every R-citation); append-only §R271;
corpus tools only, lint 0 count-gated; explicit pathspecs;
sync-guard; standard trailer; push and VERIFY; pause and
report.
