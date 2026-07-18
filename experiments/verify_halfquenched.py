"""Verify the half-quenched first moment (bridging_lemma.md B8).

Claim: for EVERY base word f1 and uniformly random generator f2, the
expected number of codewords carrying a (t+1)-cluster at some NONZERO
challenge is at most A(t+1) := C(n, t+1) * q^(k-t).  The gamma = 0 term is
excluded because it is exactly the list of f1 at agreement >= t+1 (off Z)
- the unavoidable B7 part, quenched in f1.

Setting: RS[F_17, mu_8, 3], t+1 = 4, so A(4) = C(8,4) * 17^0 = 70.

PREDICTIONS (pre-registered):
 P1 with f1 = a 2-error corruption of a codeword (adversarial base word),
    the sample mean over random f2 of the off-zero cluster count is <= 70,
    and the gamma = 0 class equals the list of f1 at agreement >= 4
    regardless of f2 (up to Z-effects, absent for zero-free f2).
 P2 the bound is not grossly lossy: sample mean within a small factor
    of 70 (the union bound over S double-counts larger clusters only).
 P3 same holds for random f1.
"""
import itertools
import random
from math import comb
random.seed(31)

p, n, k, t1 = 17, 8, 3, 4   # t1 = t+1
g = 3
xi = pow(g, (p - 1) // n, p)
X = [pow(xi, i, p) for i in range(n)]
CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x + c[2] * x * x) % p for x in X))

A = comb(n, t1) * p ** (k - t1 + 1)   # C(n,t+1) q^{k-t}, t = t1-1
def offzero_count(f1, f2):
    Z = [i for i in range(n) if f2[i] == 0]
    cnt = 0
    for cw in CW:
        found = False
        for gam in range(1, p):
            spor = sum(1 for i in range(n)
                       if i not in Z and cw[i] == (f1[i] + gam * f2[i]) % p)
            if spor >= t1:
                found = True
                break
        if found:
            cnt += 1
    return cnt

def gamma0_class(f1, f2):
    Z = [i for i in range(n) if f2[i] == 0]
    return sum(1 for cw in CW
               if sum(1 for i in range(n)
                      if i not in Z and cw[i] == f1[i]) >= t1)

def listsize(f1):
    return sum(1 for cw in CW
               if sum(1 for i in range(n) if cw[i] == f1[i]) >= t1)

def trial(tag, f1, trials=25):
    tot, g0ok = 0, True
    for _ in range(trials):
        f2 = [random.randrange(1, p) for _ in range(n)]   # zero-free
        tot += offzero_count(f1, f2)
        g0ok &= (gamma0_class(f1, f2) == listsize(f1))
    mean = tot / trials
    print(f"{tag}: E_f2[offzero N] ~ {mean:.1f}  vs A(t+1) = {A}  "
          f"gamma0 = list(f1): {g0ok}")
    assert mean <= A, (tag, mean, A)
    assert g0ok

u = list(CW[random.randrange(len(CW))])
b = u[:]
b[0] = (b[0] + 3) % p
b[5] = (b[5] + 7) % p
trial("adversarial f1 (2-error word)", b)
trial("random f1", [random.randrange(p) for _ in range(n)])
print("B8 PASS")
