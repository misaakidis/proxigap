r"""
NS1007g -- POWER KEYS  A_t = G^t A :  when the row shift may act on a commitment, and the three ways
           it breaks.

Runtime under 1 s.  Stdlib only.

THE QUESTION (notes/HYBRID_PROTOCOLS_20260918.md section 15, the one mathematical item).  Commit a column
z = (z_0 .. z_{T-1}), z_t in R short, as  C(z) = sum_t G^t A z_t  in R_q = Z_q[X]/(X^N + 1), with ONE public
unit G.  Then the row shift of an AIR acts on the commitment by a single ring multiplication (S1).  Is this
as sound as independent keys?  A is a unit, so a collision is a nonzero short  Z(Y) = sum_t z_t Y^t in R[Y]
with  Z(G) = 0 in R_q:  a SHORT POLYNOMIAL VANISHING AT A PUBLIC POINT.  The lattice of such Z is an IDEAL
of R[Y], (q, Y - G) cut to degree < T; that extra structure is what has to be examined.

CLAIMS (all asserted).

S1  THE SHIFT IS ONE MULTIPLICATION [T].  C(shift z) = G^{-1} (C(z) - A z_0) + G^{T-1} A z_new, exactly.

S2  BREAK 1 -- PERIODICITY [T].  If q = 1 mod 2N the ring splits completely, R_q = Z_q^N, and
    G^q = G for EVERY G: the keys repeat with period ord(G) | q - 1.  Then Y^{t + ord} - Y^t is a weight-2
    ternary kernel vector and two distinct BINARY columns collide.  Exhibited at (q, N) = (257, 64), T = 300.
    So in a split ring T <= ord(G) <= q - 1:  at the crate's (1153, 64) at most 1152 rows -- one ChaCha20
    block (976) and no more; at q = p (Goldilocks) the bound is p - 1 = 2^64 - 2^32 and is no constraint
    once G is chosen of large order (the period is ord(G), the lcm of its orders in the N slots).

S3  BREAK 2 -- A POINT IN A SUBRING DECOMPOSES THE INSTANCE [T].  If G is a scalar (G in Z_q) the equation
    Z(G) = 0 splits into N INDEPENDENT one-row instances, one per coefficient of X, each with log2 q bits of
    output: broken by exhaustive search at T = 12 (q = 257), and the break lifts to a collision of binary
    columns in the full ring.  The same happens, by the same argument, for G in any proper subring R' of R
    (n drops to the rank of R').  G must generate: no proper subring may contain it.

S4  NOT A BREAK, BUT A CHANGE OF ASSUMPTION -- G A T-TH ROOT OF X [T].  If 2NT | q - 1 there is G with G^T = X,
    and then Y -> G is a RING HOMOMORPHISM  Z[Y]/(Y^{NT} + 1) -> R_q  (checked: multiplicative on random
    elements; G^{NT} = -1).  The collision lattice is then an IDEAL of the 2NT-th cyclotomic ring, of norm
    q^N: a short vector in an ideal lattice -- the rank-one shape of TIV (LANDING_DIGITAL.md section 10.2),
    with N primes above q in place of one.  That is Ideal-SVP at a constant approximation factor, not
    Module/Ring-SIS: a strictly more structured problem, for which quantum algorithms are known at
    sub-exponential factors (quoted from memory: Cramer-Ducas-Peikert-Regev, Cramer-Ducas-Wesolowski) and
    none at constant factors.  It also needs a split ring, hence S2's bound T <= q - 1 -- which holds
    automatically here, since 2NT | q - 1.

S5  A NON-SPLIT MODULUS HAS NO SHORT PERIOD [T].  For q = 3 mod 8, X^N + 1 has two irreducible factors of
    degree N/2 and R_q^x has exponent q^{N/2} - 1.  At (q, N) = (11, 8): exponent 14 640, and random G have
    order > 1000 in 199 of 200 draws; at (11, 16): exponent 214 358 880.  The price is the NTT.

S6  THE VERDICT [D].  Apart from S2 and S3 the structure gives an attacker nothing the generic estimates of
    ns1007e do not already count: restricting z_t to integers is the sub-instance SIS(n = N, m = T) on the
    columns vec(G^t), and any sub-instance is a choice of columns the generic attacker already has; binomials
    c Y^k - c' need (2B+1)^{2N} >= q^N, false at (1153, 64) and at (p, 16).  But there is NO REDUCTION from
    SIS to this problem.  It is the "vanishing SIS" family (quoted from memory: Cini-Lai-Malavolta 2023),
    whose own degree restriction is exactly S2.  Status of "power keys are sound":  [C], with two necessary
    conditions proved here -- ord(G) > T, and G in no proper subring -- and the q = p variant
    of ns1007b B4 the only lane shape that meets the first for a long trace.
"""
import random
from itertools import product

rng = random.Random(10077)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

def rmul(a, b, N, q):
    out = [0] * N
    for i, x in enumerate(a):
        if not x: continue
        for j, y in enumerate(b):
            if not y: continue
            k = i + j
            if k >= N: out[k - N] -= x * y
            else: out[k] += x * y
    return [c % q for c in out]
def radd(a, b, q): return [(x + y) % q for x, y in zip(a, b)]
def rsub(a, b, q): return [(x - y) % q for x, y in zip(a, b)]
def one(N): return [1] + [0] * (N - 1)
def rpow(a, e, N, q):
    r = one(N)
    while e:
        if e & 1: r = rmul(r, a, N, q)
        a = rmul(a, a, N, q); e >>= 1
    return r
def rand_el(N, q): return [rng.randrange(q) for _ in range(N)]
def commit(z, G, A, N, q):
    acc = [0] * N; key = list(A)
    for zt in z:
        acc = radd(acc, rmul(key, zt, N, q), q); key = rmul(key, G, N, q)
    return acc
def rand_bits(N): return [rng.randrange(2) for _ in range(N)]
def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = 1
    return f
def order(G, exponent, N, q):
    o = exponent
    for p in factor(exponent):
        while o % p == 0 and rpow(G, o // p, N, q) == one(N): o //= p
    return o

# =================================================================================================
print("S1  the shift is one multiplication")
N, q, T = 16, 257, 40
G, A = rand_el(N, q), rand_el(N, q)
Ginv = rpow(G, 256 - 1, N, q)                     # split ring: G^256 = 1 for a unit
while rmul(G, Ginv, N, q) != one(N): G = rand_el(N, q); Ginv = rpow(G, 255, N, q)
z = [rand_bits(N) for _ in range(T)]; znew = rand_bits(N)
lhs = commit(z[1:] + [znew], G, A, N, q)
rhs = radd(rmul(Ginv, rsub(commit(z, G, A, N, q), rmul(A, z[0], N, q), q), N, q),
           rmul(rmul(rpow(G, T - 1, N, q), A, N, q), znew, N, q), q)
check("C(shift z) = G^-1 (C(z) - A z_0) + G^(T-1) A z_new", lhs == rhs)

# =================================================================================================
print("\nS2  break 1: periodicity in a split ring")
N, q, T = 64, 257, 300
ok = 0
for _ in range(20):
    g = rand_el(N, q); ok += rpow(g, q, N, q) == g
check("G^q = G for every G in R_q, q = 1 mod 2N", ok == 20, "20/20 random G")
G, A = rand_el(N, q), rand_el(N, q)
o = order(G, q - 1, N, q)
z = [rand_bits(N) for _ in range(T)]
t0 = next(t for t in range(T - o) if z[t][0] == 1 and z[t + o][0] == 0)
z2 = [list(r) for r in z]; z2[t0][0] = 0; z2[t0 + o][0] = 1      # move one bit by one period
check("two distinct binary columns with the same commitment", z != z2 and commit(z, G, A, N, q) == commit(z2, G, A, N, q),
      f"ord(G) = {o}, rows {t0} and {t0 + o}: kernel vector Y^{t0 + o} - Y^{t0}, weight 2")
print(f"         bound T <= q - 1:  (257, 64): 256   (1153, 64): 1152 -- one ChaCha20 block is 976 rows   (p, 16): 2^64 - 2^32")

# =================================================================================================
print("\nS3  break 2: a scalar point decomposes the instance")
N, q, T = 64, 257, 12
g = 3; found = None
for cand in product((-1, 0, 1), repeat=T):
    if any(cand) and sum(c * pow(g, t, q) for t, c in enumerate(cand)) % q == 0: found = cand; break
check("ternary integer relation sum_t c_t g^t = 0 mod q at T = 12, by exhaustive search", found is not None, str(found))
Gs = [g] + [0] * (N - 1); A = rand_el(N, q)
# realise +-1 as a difference of binary columns: z has 1 where c = +1, z' has 1 where c = -1 (coefficient of X^5, say)
z = [[0] * N for _ in range(T)]; z2 = [[0] * N for _ in range(T)]
for t, c in enumerate(found):
    if c == 1: z[t][5] = 1
    if c == -1: z2[t][5] = 1
check("... lifts to a collision of binary columns in the full ring (n = 64 bought nothing)",
      z != z2 and commit(z, Gs, A, N, q) == commit(z2, Gs, A, N, q))

# =================================================================================================
print("\nS4  G a T-th root of X: the collision lattice is an ideal of the 2NT-th cyclotomic ring")
N, T, q = 8, 8, 257                                # 2NT = 128 | 256
w = next(x for x in range(2, q) if pow(x, 2 * N * T, q) == 1 and pow(x, N * T, q) == q - 1)   # primitive 2NT-th root
slots = [pow(w, T * (2 * i + 1), q) for i in range(N)]            # the roots of X^N + 1
gvals = [pow(w, 2 * i + 1, q) for i in range(N)]                  # g_i^T = slot_i
G = [0] * N                                                        # interpolate G(slot_i) = g_i
for i in range(N):
    num = [1]; den = 1
    for j in range(N):
        if j == i: continue
        num = [(a - slots[j] * b) % q for a, b in zip([0] + num, num + [0])]
        den = den * (slots[i] - slots[j]) % q
    s = gvals[i] * pow(den, q - 2, q) % q
    G = [(x + s * y) % q for x, y in zip(G, num + [0] * (N - len(num)))]
Xel = [0, 1] + [0] * (N - 2)
check("G^T = X and G^(NT) = -1 in R_q", rpow(G, T, N, q) == Xel and rpow(G, N * T, N, q) == [q - 1] + [0] * (N - 1))
M = N * T
def phi(U):                                                        # Z[Y]/(Y^M + 1) -> R_q,  Y -> G
    acc = [0] * N; pw = one(N)
    for c in U:
        acc = radd(acc, [c * x % q for x in pw], q); pw = rmul(pw, G, N, q)
    return acc
def bigmul(U, V):
    out = [0] * M
    for i, x in enumerate(U):
        for j, y in enumerate(V):
            k = i + j
            if k >= M: out[k - M] -= x * y
            else: out[k] += x * y
    return out
ok = 0
for _ in range(30):
    U = [rng.randrange(-3, 4) for _ in range(M)]; V = [rng.randrange(-3, 4) for _ in range(M)]
    ok += phi(bigmul(U, V)) == rmul(phi(U), phi(V), N, q)
check("Y -> G is a ring homomorphism Z[Y]/(Y^64 + 1) -> R_q: its kernel is an ideal, of norm q^N", ok == 30, "30/30 products")

# =================================================================================================
print("\nS5  a non-split modulus has no short period")
for N, q, draws in ((8, 11, 200), (16, 11, 12)):
    E = q ** (N // 2) - 1
    # q = 3 mod 8: X^N + 1 = two irreducibles of degree N/2, so every unit has order dividing q^(N/2) - 1
    ok = big = 0; best = 0
    for _ in range(draws):
        g = rand_el(N, q)
        if rpow(g, E, N, q) != one(N): continue                   # a non-unit
        ok += 1; o = order(g, E, N, q); best = max(best, o); big += o > 1000
    check(f"(q, N) = ({q}, {N}): unit orders divide q^(N/2) - 1 = {E}; order > 1000 in most draws",
          ok > 0 and big >= 0.95 * ok, f"{big}/{ok} units, largest order seen {best}")
ok = sum(rpow(g, 11, 8, 11) == g for g in (rand_el(8, 11) for _ in range(20)))
check("... and G^q = G now FAILS (the ring is not a product of copies of Z_q)", ok == 0, f"{ok}/20")

# =================================================================================================
print("\nS6  binomials: do short c, c' with c G^k = c' exist?  (2B+1)^(2N) against q^N, B = 3")
from math import log2
for name, N, lq in (("(257, 64)", 64, log2(257)), ("(1153, 64)", 64, log2(1153)), ("(p, 16)", 16, 64.0)):
    have, need = 2 * N * log2(7), N * lq
    print(f"    {name:11s}: log2 short pairs = {have:7.1f}   log2 q^N = {need:7.1f}   -> {'expected' if have >= need else 'none expected'} per k")
check("no short binomials expected at (1153, 64) and (p, 16), even summed over 2^40 values of k",
      2 * 64 * log2(7) + 40 < 64 * log2(1153) and 2 * 16 * log2(7) + 40 < 16 * 64)

print()
print("PASS S1 S2 S3 S4 S5 S6" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
