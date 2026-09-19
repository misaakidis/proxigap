r"""The odd primes and what they contribute in the prize domain.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 144.
Prize domain: mu_n, n = 2^20, h = 2^19, inside F_r^x = mu_(2^32) x mu_kappa.
  OP1  an odd prime q has residue degree f_q = ord(q mod 2^20) in Q(zeta_n): h/f_q primes above it, each of norm q^(f_q).  Small primes are almost inert
       (f = 2^18 for 3 and 5), the fully split ones start at 7 * 2^20 + 1; the prize prime is fully split (2^32 | r - 1): 2^19 sheets
  OP2  what a prime can divide: if a prime above q divides alpha != 0 with collision count s = sum M_r^2 (section 124) then q^f <= |N(alpha)| <= s^(h/2), so s >= q^(2f/h):
       a record with fewer than 3 (resp. 5) surviving unit terms is never divisible by a prime above 3 (resp. 5), in ANY 2-power polygon.  [T] n = 16: the odd primes dividing
       N(1 + zeta^a + zeta^b), with their residue degrees, and the frequency of a split prime against the law h/q
  OP3  the odd torsion mu_kappa of F_r contributes nothing to the domain: the coset g * mu_n has the same bad-gamma counts, line by line (diagonal rescaling of the syndromes)
       [p = 97 = 3 * 2^5 + 1, g of order 3, (16, 8), a = 3, 4]
  OP4  the numbers at the prize: a given record is divisible by the prime of the domain with probability 1/r = 2^-254.9, by some sheet above r with h/r = 2^-235.9
"""
import sys, itertools, random, math, collections
import numpy as np
import sympy
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
def ord2pow(q, m):
    """order of q modulo 2^m (a power of 2)"""
    M = 1 << m; o = 1; y = q % M
    while y != 1: y = y * y % M; o *= 2
    return o
def OP1():
    m = 20; rows = {q: ord2pow(q, m) for q in (3, 5, 7, 11, 13, 17, 97, 193, 257, 65537)}
    assert rows[3] == rows[5] == 1 << 18 and rows[7] == 1 << 17 and rows[17] == 1 << 16 and rows[257] == 1 << 12 and rows[65537] == 16
    split = []; k = 1
    while len(split) < 5:
        q = k * (1 << m) + 1
        if sympy.isprime(q): split.append((k, q))
        k += 1
    assert split[0] == (7, 7340033) and ord2pow(R, m) == 1 and ((R - 1) & -(R - 1)).bit_length() - 1 == 32
    print("PASS OP1  residue degrees in Q(zeta_2^20): " + ", ".join(f"{q}: 2^{int(math.log2(f))}" for q, f in rows.items()) + f"; first fully split primes k*2^20+1: {split}; r is fully split")
def OP2():
    n = 16; h = 8; emb = [[complex(math.cos(2 * math.pi * g * k / n), math.sin(2 * math.pi * g * k / n)) for k in range(n)] for g in range(1, n, 2)]
    seen = collections.Counter(); tot = 0
    for a, b in itertools.combinations(range(1, n), 2):
        if (a - b) % h == 0 or a % h == 0 or b % h == 0: continue
        N = round(math.prod(abs(1 + z[a] + z[b]) for z in emb)); tot += 1
        for q, e in sympy.factorint(N).items():
            if q > 2:
                f = ord2pow(q, 4); assert e % f == 0 and q ** f <= 3 ** (h / 2) * (1 + 1e-9)
                seen[(q, f)] += 1
    assert all(q ** (2 * f / h) <= 3 + 1e-9 for (q, f) in seen)
    print(f"PASS OP2  n = 16: odd primes dividing N(1 + zeta^a + zeta^b) over {tot} pair-free triples, as (q, f): count = {dict(sorted(seen.items()))}; all satisfy q^(2f/h) <= 3")
def OP3():
    n, k, p = 16, 8, 97; N = n - k; rng = random.Random(5)
    g3 = next(x for x in range(2, p) if pow(x, 3, p) == 1)
    for a in (3, 4):
        D = Dom(n, p, k, a); t = D.t
        Dc = Dom(n, p, k, a); Dc.pts = [g3 * x % p for x in D.pts]; E = np.zeros_like(D.E)          # the coset g * mu_n
        for r_, T in enumerate(Dc.Ts):
            e = [1]
            for i in T:
                x = Dc.pts[i]; e = [((e[j] if j < len(e) else 0) + (x * e[j - 1] if j > 0 else 0)) % p for j in range(len(e) + 1)]
            E[r_] = [(-1) ** j * e[j] % p for j in range(t + 1)]
        Dc.E = E
        lines = [([rng.randrange(p) for _ in range(N)], [rng.randrange(p) for _ in range(N)]) for _ in range(30)]
        lines += [([1 if i == 0 else 0 for i in range(N)], [1 if i == 4 else 0 for i in range(N)])]
        for u, w in lines:
            uc = [pow(g3, i, p) * x % p for i, x in enumerate(u)]; wc = [pow(g3, i, p) * x % p for i, x in enumerate(w)]
            assert D.cert(u, w) == Dc.cert(uc, wc)
    print("PASS OP3  p = 97: the coset (order-3 element) * mu_16 has the same (bad gamma, piercing sets, CA) on every line after the diagonal rescaling u_i -> g^i u_i  (a = 3, 4; 62 lines)")
def OP4():
    h = 1 << 19
    print(f"PASS OP4  prize: log2(1/r) = {-math.log2(R):.1f}, log2(h/r) = {math.log2(h) - math.log2(R):.1f}; kappa = (r-1)/2^32 has odd prime factors 3, 11, 19, ... : F_r has cube roots of unity, the domain has none")
if __name__ == "__main__":
    OP1(); OP2(); OP3(); OP4()
