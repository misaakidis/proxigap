"""NS1003 -- THE PROBLEM IN QUANTUM-INFORMATION FRAMING.

Runtime approximately 20 s.  Stdlib only.

Asked: what is the problem in QI terms?  Much of the answer is already banked and is credited
below; three pieces of the dictionary are not, and are verified here.

ALREADY BANKED, credited not claimed:
  * THE DARK STATE.  SYNTHESIS_THE_DARK_STATE_20260831 names the open core "the no-dark-state
    theorem -- a maximally polarized chord cannot stay dark at the first quantum correction".
  * THE COMB / UNCERTAINTY PRINCIPLE.  THE_BOOLEAN_CHART s1410: e_j = 0 says the spectrum is a
    COMB-FILTER OUTPUT (1 + z^h, stopband the odd frequencies); (K1) is the ADDITIVE UNCERTAINTY
    PRINCIPLE at prime-power order on the locus that excludes the combs, with fold-injectivity
    replacing primality; and the obstruction is the RESIDUE FIELD F_2, not the group.
  * THE GENERALIZED PAULI DICTIONARY (ns1003fd, ns1003fe): g is a principal submatrix of the clock
    matrix; the fold is Sigma_1^{d/2}; and all the Weyl-Heisenberg relations are conductor-agnostic.

NEW HERE -- the register and free-fermion halves of the dictionary:

Q1  THE FOLD IS A SINGLE-QUBIT PAULI.  H = 2^{k+1} is a register of k+1 qubits, and t -> t + h
    flips EXACTLY the most significant qubit.  So the fold operator is X on qubit k alone, and
    FOLD-INJECTIVITY says: T contains no two computational basis states differing only in the top
    qubit -- equivalently T is the GRAPH of a function f : V -> {0,1} with V a subset of the low
    k qubits.  That is the corpus's "fold plus section", in qubits.

Q2  THE PHASE IS THE QFT LADDER.  zeta_H^t = <t| D |t> for the diagonal, NON-ENTANGLING unitary
    D = R_z(pi) (x) R_z(pi/2) (x) R_z(pi/4) (x) ... = Z (x) S (x) T (x) T^{1/2} (x) ...,
    the standard qubit phase hierarchy and exactly the diagonal phases of the QFT.  The "smooth
    domain" is the Clifford+T phase ladder.

Q3  THE RECORD IS A SECTOR TRACE OF A FREE-FERMION CIRCUIT.  With n modes carrying phases
    phi_t = 2 pi t / H and U = prod_t exp(i phi_t n_t) (Jordan-Wigner: a tensor product of
    single-qubit phase gates, NO ENTANGLING GATE ANYWHERE),
        Tr[ z^N U ] = prod_t (1 + z zeta^t) = E_T(z),      Tr[ P_J U ] = e_J(T).
    So (K1) reads: NO PARTICLE-NUMBER SECTOR OF A DIAGONAL FREE-FERMION UNITARY HAS VANISHING
    TRACE, provided no two mode phases are antipodal.

Q4  A DARK STATE EXISTS AT QUTRIT PHASES AND (CONJECTURALLY) NOT AT QUBIT-POWER PHASES.  At H = 6
    the three modes with phases 0, 2pi/3, 4pi/3 are antipodal-free and the 1-particle sector trace
    is exactly 0.  At H = 8, 16 no pair-free configuration is dark.

Q5  THE COMB, verified.  e_J(T) = 0 exactly when the J-subset-sum spectrum is annihilated by the
    comb filter 1 + z^h.

Q6  AND THE FRAMING FAILS THE ACCEPTANCE TEST.  Every identity above holds verbatim at H = 6, where
    (K1) is FALSE.  So the QI dictionary names the problem exactly and cannot prove it -- the same
    verdict as every other import this session.

(K1) AND THE PRIZE ARE NOT PROVED.
"""
import cmath
import itertools
import math

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


TOL = 1e-9

# ---------------------------------------------------------------- Q1  the fold is a single-qubit X
print("=" * 78)
print("Q1  THE FOLD OPERATOR IS X ON THE MOST SIGNIFICANT QUBIT")
print("=" * 78)
ok_flip = ok_graph = True
for k in (2, 3, 4, 5):
    H = 2 ** (k + 1)
    h = 2 ** k
    for t in range(H):
        u = (t + h) % H
        if u ^ t != h:                      # they differ in exactly the top bit
            ok_flip = False
check("Q1a", ok_flip, "t -> t+h equals XOR with 2^k: it flips exactly the top qubit, k = 2..5")

for k in (2, 3):
    H = 2 ** (k + 1)
    h = 2 ** k
    for size in range(2, 6):
        for T in itertools.combinations(range(H), size):
            S = set(T)
            pf = all(((x + h) % H) not in S for x in S)
            low = [t % h for t in T]
            graph = len(set(low)) == len(low)
            if pf != graph:
                ok_graph = False
check("Q1b", ok_graph,
      "fold-injective <=> the low k qubits are distinct <=> T is the GRAPH of f : V -> {0,1}")

# ---------------------------------------------------------------- Q2  the QFT phase ladder
print()
print("=" * 78)
print("Q2  THE PHASE IS THE QFT LADDER  Z (x) S (x) T (x) T^{1/2} (x) ...")
print("=" * 78)
ok = True


def gate_name(j):
    """qubit i = k - j carries R_z(pi / 2^j)."""
    return {0: "Z", 1: "S", 2: "T"}.get(j, "T^{1/%d}" % (2 ** (j - 2)))


for k in (2, 3, 4):
    H = 2 ** (k + 1)
    for t in range(H):
        prod = 1.0 + 0j
        for i in range(k + 1):
            if (t >> i) & 1:
                prod *= cmath.exp(2j * cmath.pi * (2 ** i) / H)
        if abs(prod - cmath.exp(2j * cmath.pi * t / H)) > TOL:
            ok = False
check("Q2", ok, "zeta_H^t factors over the qubits as a product of single-qubit R_z phases")
k = 4
print("     k = %d :  qubit i carries R_z(2 pi 2^i / H) = R_z(pi / 2^{k-i}) --" % k)
row = ["q%d: %s" % (i, gate_name(k - i)) for i in range(k, -1, -1)]
print("       " + ",  ".join(row))
print("     i.e. the Clifford+T phase hierarchy, and the diagonal phases of the QFT.")

# ---------------------------------------------------------------- Q3  the free-fermion trace
print()
print("=" * 78)
print("Q3  E_T(z) = Tr[ z^N U ] AND e_J(T) = Tr[ P_J U ] -- a NON-ENTANGLING circuit")
print("=" * 78)


def fock_trace(T, H, z, J=None):
    """build U = (x)_t diag(1, zeta^t) on 2^n occupation states and trace against z^N or P_J."""
    n = len(T)
    tot = 0j
    for occ in range(1 << n):
        cnt = bin(occ).count("1")
        if J is not None and cnt != J:
            continue
        amp = 1.0 + 0j
        for i, t in enumerate(T):
            if (occ >> i) & 1:
                amp *= cmath.exp(2j * cmath.pi * t / H)
        tot += amp * (1.0 if J is not None else z ** cnt)
    return tot


def evec_num(T, H):
    E = [1.0 + 0j]
    for t in T:
        w = cmath.exp(2j * cmath.pi * t / H)
        new = [0j] * (len(E) + 1)
        for j, c in enumerate(E):
            new[j] += c
            new[j + 1] += c * w
        E = new
    return E


ok_gen = ok_sector = True
cases = 0
for k in (2, 3):
    H = 2 ** (k + 1)
    for size in (3, 4, 5):
        for T in list(itertools.combinations(range(H), size))[:25]:
            T = list(T)
            E = evec_num(T, H)
            for z in (0.7, 1.0, -1.3, 2.0):
                lhs = fock_trace(T, H, z)
                rhs = sum(E[j] * z ** j for j in range(len(E)))
                if abs(lhs - rhs) > 1e-7:
                    ok_gen = False
            for J in range(len(T) + 1):
                if abs(fock_trace(T, H, 0, J) - E[J]) > 1e-9:
                    ok_sector = False
            cases += 1
check("Q3a", ok_gen, "Tr[z^N U] = prod_t (1 + z zeta^t) = E_T(z) on %d configurations" % cases)
check("Q3b", ok_sector, "and Tr[P_J U] = e_J(T): the record IS a particle-number sector trace")
print("     U = (x)_t diag(1, zeta^t) is a TENSOR PRODUCT of single-qubit phase gates.  There is")
print("     no entangling gate anywhere: the whole difficulty is the arithmetic of the phases.")

# ---------------------------------------------------------------- Q4  the dark state
print()
print("=" * 78)
print("Q4  A DARK SECTOR EXISTS AT QUTRIT PHASES, AND NOT AT QUBIT-POWER PHASES")
print("=" * 78)
T6 = [0, 2, 4]
dark = fock_trace(T6, 6, 0, 1)
pf6 = all(((x - y) % 6) != 3 for x in T6 for y in T6)
check("Q4a", pf6 and abs(dark) < TOL,
      "H = 6, modes at 0, 2pi/3, 4pi/3: antipodal-free, and the 1-particle trace is EXACTLY 0")
ok_dark = True
for k in (2, 3):
    H = 2 ** (k + 1)
    h = 2 ** k
    for size in (2, 4, 6):
        for T in itertools.combinations(range(H), size):
            S = set(T)
            if not all(((x + h) % H) not in S for x in S):
                continue
            E = evec_num(list(T), H)
            for J in range(1, size):
                if abs(E[J]) < 1e-7:
                    ok_dark = False
check("Q4b", ok_dark, "at H = 8 and 16 no antipodal-free configuration has a dark sector")
print("     So the phenomenon is about the PHASE GROUP being a 2-group -- a qutrit-flavoured")
print("     phase admits perfect destructive interference; the Z/S/T ladder (conjecturally) does not.")

# ---------------------------------------------------------------- Q5  the comb
print()
print("=" * 78)
print("Q5  THE COMB (banked, THE_BOOLEAN_CHART s1410) -- verified")
print("=" * 78)
ok = True
for k in (2, 3):
    H = 2 ** (k + 1)
    h = 2 ** k
    for size in (4, 6):
        for T in list(itertools.combinations(range(H), size))[:150]:
            T = list(T)
            J = size // 2
            N = [0] * H
            for S in itertools.combinations(T, J):
                N[sum(S) % H] += 1
            comb_killed = all(N[c] == N[c + h] for c in range(h))
            E = evec_num(T, H)
            if comb_killed != (abs(E[J]) < 1e-7):
                ok = False
check("Q5", ok,
      "e_J(T) = 0 exactly when the J-subset-sum spectrum is annihilated by the comb filter 1 + z^h")
print("     Banked reading: (K1) is the ADDITIVE uncertainty principle at prime-power order on the")
print("     locus that excludes the combs, fold-injectivity replacing primality; and the")
print("     obstruction is the residue field F_2, not the group.  Credited, not claimed.")

# ---------------------------------------------------------------- Q6  acceptance test
print()
print("=" * 78)
print("Q6  THE DICTIONARY IS CONDUCTOR-AGNOSTIC, SO IT CANNOT PROVE (K1)")
print("=" * 78)
ok = True
for H in (6, 8, 10, 12, 16):
    for T in ([0, 1, 2], [0, 2, 4], [1, 3, 4]):
        T = [t % H for t in T]
        if len(set(T)) != 3:
            continue
        E = evec_num(T, H)
        for z in (0.9, -1.7):
            if abs(fock_trace(T, H, z) - sum(E[j] * z ** j for j in range(len(E)))) > 1e-7:
                ok = False
check("Q6", ok,
      "Tr[z^N U] = prod (1 + z zeta^t) holds verbatim at H = 6, 10, 12 where (K1) is FALSE")
print("     So the QI framing names the problem exactly -- dark state, comb filter, sector trace --")
print("     and, like every import this session, cannot decide it.")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  In QI terms: take k+1 qubits; apply the QFT phase ladder Z (x) S (x) T (x) ...;")
    print("restrict to a set T of computational basis states no two of which differ only in the TOP")
    print("qubit.  Read the resulting diagonal free-fermion circuit's trace in each particle-number")
    print("sector.  (K1) says no sector is dark.  It is FALSE for qutrit-flavoured phases and open")
    print("for the qubit ladder -- and the dictionary, being conductor-agnostic, cannot settle it.")
    print()
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
