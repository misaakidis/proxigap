"""NS1003 -- ALL ANTIPODES TO THE ROOT IN ONE FORMULA, AND WHY IT IS NOT A SHORT PROOF.

Runtime approximately 10 s.  Stdlib only.

THE ASKED-FOR OBJECT EXISTS.  "A polynomial that accounts for all antipodes till the root" is not a
hope -- it is one line, and P1 verifies it exactly.  Iterating the crystalline merge
f_{l+1}(X^2) = (f_l(X) + f_l(-X))/2  k times collapses the whole tower into a single ORBIT SUM over
the 2^k-th roots of unity:

        f_k(X^{2^k})  =  2^{-k} * SUM_{j=0}^{2^k - 1}  f_0(omega^j X),      omega = zeta_{2^k}.

Every antipodal pair at every depth is in there at once: level 1 is {+-1}, level 2 adds {+-i}, and
level l adds the 2^l-th roots.  Equivalently, and this is the same statement read on coefficients,
the root is the 2^k-DECIMATION of the leaf polynomial -- keep every 2^k-th coefficient, discard the
rest.  In Galois terms it is the trace to the fixed field of mu_{2^k}, divided by the degree.  The
tree is not a different object from this sum; it is this sum computed in k rounds instead of one.

AND THAT IS EXACTLY WHY IT IS NOT A SHORT PROOF.  Evaluating the identity at ONE point z needs all
2^k values f_0(omega^j z) -- the entire orbit.  The tree trades those 2^k evaluations for k
siblings, which are 2^l-fold AGGREGATES of the leaf level.  The conserved quantity is the work:
        one identity, 2^k queries      <->      a tree, k siblings but k levels of aggregates.
The whole authentication problem is the one sentence that survives the trade: DID THE PROVER
COMPUTE THE AGGREGATES HONESTLY?  Nothing in the identity answers that.

P2 MEASURES WHAT THE FOLD PINS, AND IT IS ALMOST NOTHING.  The level-0-to-root fold is a Z-linear
map Z^n -> Z of rank 1, so its kernel has dimension n - 1: every word with the right root passes.
A crystalline path check is ONE equation in the k+1 node slots it touches, so it pins a hyperplane
and leaves k dimensions free -- which is the compensating tamper of ns1003du, now counted.  A
Merkle path pins all k+1 slots, because each is hash-committed.  So:

        fold check     pins  1  of  k+1  slots        (linear, information-theoretic, free)
        Merkle path    pins  k+1 of k+1  slots        (non-linear, computational, 32 B each)

The hash is not decoration.  It is buying exactly the k dimensions the linear map cannot see, and
it has to be non-linear to do it, because what has to be pinned IS the kernel of a linear map.

P3 IS THE PART THAT CANNOT BE ARGUED AWAY, AND IT IS A PIGEONHOLE.  A commitment of c bits that is
binding for a message space of m > c bits has two messages with the same commitment; binding must
then be COMPUTATIONAL.  So:

        succinct  +  statistically binding   is impossible, for every scheme, forever.

Pedersen, KZG, IPA/Bulletproofs, Merkle, FRI, lattice/SIS commitments -- all of them are succinct,
all of them are computationally binding, and they differ only in WHICH assumption and whether it
survives a quantum adversary.  There is no fourth door, and crystalline's g = 1 (ns1003dt) is why
it cannot even manufacture the randomness to look for one internally.

The prize is not proved.
"""

# ---- exact arithmetic in Z[zeta_N], N = 2^k, on the power basis modulo the 2^(k-1)-th cyclotomic
def czero(d): return [0] * d

def cadd(A, B): return [x + y for x, y in zip(A, B)]

def cmul(A, B, d):
    """multiply in Z[x]/(x^d + 1), d = N/2 -- the ring of integers of Q(zeta_N), N = 2d."""
    out = [0] * d
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            k = i + j
            if k >= d: out[k - d] -= a * b
            else: out[k] += a * b
    return out

def cpow_zeta(e, d):
    """zeta_N^e as a ring element, N = 2d."""
    e %= 2 * d; o = [0] * d
    if e >= d: o[e - d] = -1
    else: o[e] = 1
    return o

fails = []

# =================================================================================================
print("P1  ALL ANTIPODES TO THE ROOT, IN ONE FORMULA")
print()
print("        f_k(X^{2^k})  =  2^-k  SUM_{j<2^k}  f_0(omega^j X),     omega = zeta_{2^k}")
print()
import random
random.seed(1003)

def fold_once(a):
    """the crystalline merge on COEFFICIENTS: f'(Y) with f'(Y^... ) = even part."""
    return a[0::2]

for k in (2, 3, 4, 5):
    N = 1 << k                    # the orbit size = 2^k
    d = N // 2                    # degree of Q(zeta_N)
    n = 4 * N                     # deg f_0 < n, comfortably past the decimation
    a = [random.randrange(-30, 31) for _ in range(n)]

    # LHS: fold k times on coefficients, then read as a polynomial in X^{2^k}
    r = a
    for _ in range(k): r = fold_once(r)
    lhs = [0] * n
    for m, c in enumerate(r):
        if m * N < n: lhs[m * N] = c

    # RHS: the orbit sum, computed with exact roots of unity.  Coefficient i of f_0(omega^j X)
    # is a_i * omega^{ji}; summing over j gives a_i * N when 2^k | i and 0 otherwise -- but we
    # compute the ring sum honestly rather than asserting it.
    rhs = []
    ok = True
    for i in range(n):
        acc = czero(d)
        for j in range(N):
            acc = cadd(acc, [a[i] * t for t in cpow_zeta(j * i, d)])
        # acc must be the RATIONAL integer N*a[i] or 0
        val = acc[0] if not any(acc[1:]) else None
        if val is None: ok = False; break
        if val % N: ok = False; break
        rhs.append(val // N)
    if not ok:
        fails.append("P1 orbit sum not rational at k=%d" % k); continue
    match = (rhs == lhs)
    dec = all(rhs[i] == (a[i] if i % N == 0 else 0) for i in range(n))
    print("   k = %-3d  orbit size 2^k = %-4d  deg f_0 < %-4d   fold^k == orbit sum : %-5s"
          "   == 2^k-decimation : %s" % (k, N, n, match, dec))
    if not match: fails.append("P1 mismatch at k=%d" % k)
    if not dec:   fails.append("P1 not the decimation at k=%d" % k)
print()
print("   => every antipodal pair at every depth is in the ONE sum: level 1 is {+-1}, level 2 adds")
print("      {+-i}, level l adds the 2^l-th roots.  On coefficients it is the 2^k-DECIMATION; in")
print("      Galois terms the trace to the fixed field of mu_{2^k}, over the degree.  The tree is")
print("      this sum computed in k rounds instead of one.")
print()
print("   AND THAT IS WHY IT IS NOT A SHORT PROOF.  Evaluating it at ONE point needs all 2^k values")
print("   f_0(omega^j z) -- the whole orbit.  The tree trades those for k siblings, which are")
print("   2^l-fold AGGREGATES.  The work is conserved; only the question changes, to: did the")
print("   prover compute the aggregates honestly?  The identity does not answer that.")
print()

# =================================================================================================
print("P2  WHAT THE FOLD PINS  --  rank 1, kernel n-1")
print()

def fold_matrix_rank_and_kernel(n, levels):
    """the level-0 -> level-`levels` fold, as a rational matrix; return (rank, kernel dim)."""
    # rows = output slots, cols = input slots.  fold: v'_c = (v_c + v_{c+m/2})/2
    rows = [[0] * n for _ in range(n)]
    for i in range(n): rows[i][i] = 1
    m = n
    for _ in range(levels):
        new = []
        for c in range(m // 2):
            new.append([(x + y) for x, y in zip(rows[c], rows[c + m // 2])])
        rows = new; m //= 2
    # rank over Q by fraction-free elimination
    M = [r[:] for r in rows]; rank = 0; R = len(M)
    for col in range(n):
        piv = next((r for r in range(rank, R) if M[r][col]), None)
        if piv is None: continue
        M[rank], M[piv] = M[piv], M[rank]
        for r in range(rank + 1, R):
            if M[r][col]:
                f1, f2 = M[rank][col], M[r][col]
                M[r] = [f1 * x - f2 * y for x, y in zip(M[r], M[rank])]
        rank += 1
    return rank, n - rank

print("   %-8s %-8s %-10s %-10s %s" % ("n", "levels", "rank", "kernel", "what passes the check"))
for n in (8, 16, 32):
    k = n.bit_length() - 1
    for lv in (1, k):
        rk, ker = fold_matrix_rank_and_kernel(n, lv)
        tag = ("to the ROOT: every word with the right root" if lv == k
               else "one level: every word with the right parent")
        print("   %-8d %-8d %-10d %-10d %s" % (n, lv, rk, ker, tag))
        if rk != n >> lv: fails.append("P2 rank != n/2^l at n=%d lv=%d" % (n, lv))
print()
print("   the level-0 -> root fold is Z-linear of RANK 1, so its kernel has dimension n-1.")
print()
print("   AND A PATH CHECK PINS ONE SLOT OF k+1.  The verifier receives the leaf and k siblings and")
print("   checks ONE equation, so the passing set is a hyperplane: k of the k+1 node slots are free.")
print("   That is ns1003du's compensating tamper, counted.")
print()
print("      %-16s %-16s %-16s %s" % ("n", "k+1 slots", "fold pins", "Merkle pins"))
for n in (16, 1024, 1 << 20):
    k = n.bit_length() - 1
    print("      %-16d %-16d %-16s %s" % (n, k + 1, "1", "%d  (32 B each)" % (k + 1)))
print()
print("   The hash is not decoration: it buys exactly the k dimensions the linear map cannot see,")
print("   and it MUST be non-linear, because what has to be pinned IS the kernel of a linear map.")
print()

# =================================================================================================
print("P3  THE PIGEONHOLE  --  succinct AND statistically binding is impossible")
print()
print("   A commitment of c bits binding a message space of m > c bits has two messages sharing a")
print("   commitment.  So binding is COMPUTATIONAL for every succinct scheme.  Not a gap in the")
print("   literature -- a counting argument, and the same one as the 33.4 MB figure.")
print()
print("   %-26s %-12s %-26s %-6s" % ("scheme", "proof", "binding rests on", "PQ?"))
print("   %-26s %-12s %-26s %-6s" % ("-" * 26, "-" * 12, "-" * 26, "-" * 6))
for row in (("KZG", "48 B", "pairing + trusted setup", "no"),
            ("IPA / Bulletproofs", "~1.9 KB", "discrete log (no setup)", "no"),
            ("Pedersen vector + IPA", "~1.9 KB", "discrete log", "no"),
            ("lattice / SIS", "~10s KB", "short integer solutions", "yes"),
            ("Merkle + FRI", "~40-200 KB", "collision-resistant hash", "yes"),
            ("crystalline digit path", "14.4 MB", "NOTHING -- but see below", "yes")):
    print("   %-26s %-12s %-26s %-6s" % row)
print()
print("   The last row is the honest one and it is why the question has the answer it has.")
print("   The digit path assumes nothing -- and it is 14.4 MB, AND it does not pin its own sibling")
print("   (ns1003du M5).  Every row above it is short because it is computationally binding.")
print("   Pedersen and KZG are the right engineering answers if discrete log is acceptable; they")
print("   are not post-quantum, and the prize setting is a STARK setting.  Merkle + FRI is the")
print("   post-quantum short answer, and its assumption is a hash.")
print()
print("   THERE IS NO FOURTH DOOR, and g = 1 (ns1003dt) is why crystalline cannot even manufacture")
print("   the randomness to go looking for one inside the 2-adic structure.")
print()
print("FAIL: %s" % sorted(set(fails))[:6] if fails else "PASS  (P1) (P2) (P3 is an argument, not a measurement)")
print("The prize is not proved.")
