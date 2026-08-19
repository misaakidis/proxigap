"""ROUND 404: measure the DIRT directly.  Ternary cores over d = n/2 antipodal cells are
vectors eps in {0,+1,-1}^d; the obstruction is D(eps) = sum_c eps_c g^c mod p, where g has
order n in F_p^* (p = 1 mod n).  N_0(p) = #{eps != 0 : D(eps) = 0}/2 (mod global sign).
Questions: (1) how does N_0(p) compare with the heuristic 3^d/p?  (2) is the dirty set
structured (a lattice/code) or scattered?  (3) minimum Hamming weight of a dirty vector."""
import itertools, sys
from sympy import isprime, primitive_root

def dirt(n, plo, phi, report_struct=False):
    d = n // 2
    out = []
    for p in range(plo, phi):
        if p % n != 1 or not isprime(p): continue
        gr = primitive_root(p)
        g = pow(gr, (p - 1)//n, p)                      # order n
        pw = [pow(g, c, p) for c in range(d)]
        half = d // 2
        # meet in the middle: sums of first half vs -sums of second half
        A = {}
        for e in itertools.product((0, 1, -1), repeat=half):
            s = sum(x*y for x, y in zip(e, pw[:half])) % p
            A.setdefault(s, []).append(e)
        cnt = 0; wits = []
        for e in itertools.product((0, 1, -1), repeat=d-half):
            s = (-sum(x*y for x, y in zip(e, pw[half:]))) % p
            if s in A:
                for e1 in A[s]:
                    v = e1 + e
                    if any(v):
                        cnt += 1
                        if len(wits) < 6: wits.append(v)
        out.append((p, cnt//2, wits))
    return out

for n, plo, phi in ((16, 100, 40000), (24, 100, 30000)):
    d = n//2
    res = dirt(n, plo, phi)
    tot = 3**d
    print(f"\nn={n} (d={d} cells, 3^d = {tot}):  {len(res)} admissible primes in [{plo},{phi})")
    mx = max(res, key=lambda r: r[1])
    zero = sum(1 for p, c, w in res if c == 0)
    print(f"  N_0 = 0 for {zero}/{len(res)} primes;  max N_0 = {mx[1]} at p = {mx[0]}"
          f"  (heuristic 3^d/p = {tot/mx[0]:.2f})")
    big = [(p, c) for p, c, w in res if c > 0][:8]
    print(f"  first nonzero: {big}")
    print(f"  min Hamming weight among witnesses at p={mx[0]}: "
          f"{min((sum(1 for x in w if x) for w in mx[2]), default=None)};  sample {mx[2][:3]}")
    sys.stdout.flush()
