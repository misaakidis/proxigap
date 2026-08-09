"""Does the odd-mode freezing survive mod p?  NO -- it breaks the instant a sporadic exists.

Let n' be a power of 2, h = n'/2 = phi(n'), zeta a primitive n'-th root mod p.
For d in {-1,0,1}^{n'} put e_j = d_j - d_{j+h}.  Since zeta^{k(j+h)} = -zeta^{kj}
for k ODD, the odd modes are

    dhat(k) = sum_{j<h} e_j zeta^{kj} = E(zeta^k),   E(X) = sum_{j<h} e_j X^j.

d is a CHARACTERISTIC-ZERO relation iff e = 0 (a union of antipodal pairs).

THEOREM.  If e != 0 and dhat(1) = 0 mod p, then dhat(k) != 0 mod p for some odd k.
Proof: the odd k are exactly the gcd(k,n')=1, so {zeta^k : k odd} are all phi(n')
primitive n'-th roots.  If every odd mode vanished, E would vanish at all of them,
so Phi_{n'} | E in F_p[X].  But deg E < h = deg Phi_{n'}, forcing E = 0 mod p, and
|e_j| <= 2 < p gives e = 0.  Contradiction. []

So the parity split is a PURELY characteristic-zero phenomenon with no mod-p
residue: every sporadic necessarily moves an odd mode.  Verified below.
"""
from itertools import product

def isprime(k):
    if k < 2: return False
    if k % 2 == 0: return k == 2
    d = 3
    while d*d <= k:
        if k % d == 0: return False
        d += 2
    return True

def prim_root(N, p):
    for x in range(2, p):
        if pow(x, N, p) == 1 and all(pow(x, d, p) != 1 for d in range(1, N)):
            return x

nn = 16
h = nn // 2
print(f"n' = {nn},  e in {{-2..2}}^{h} nonzero,  E(X) = sum e_j X^j")
print(f"{'p':>5} {'#e with E(zeta)=0':>18} {'of those, ALL odd modes 0':>26}  verdict")
for p in range(17, 700):
    if not isprime(p) or (p - 1) % nn: continue
    z = prim_root(nn, p)
    pw = [[pow(z, (k*j) % nn, p) for j in range(h)] for k in range(nn)]
    hit = froze = 0
    for e in product(range(-2, 3), repeat=h):
        if not any(e): continue
        if sum(e[j]*pw[1][j] for j in range(h)) % p: continue
        hit += 1
        if all(sum(e[j]*pw[k][j] for j in range(h)) % p == 0 for k in range(1, nn, 2)):
            froze += 1
    print(f"{p:>5} {hit:>18} {froze:>26}  "
          f"{'freezing BREAKS always' if froze == 0 else '*** SURVIVES -- theorem false ***'}")
