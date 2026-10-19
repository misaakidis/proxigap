"""Exact ideal norms of the rung-3 minors at the conductor-32 model.  Holes T of size 13 (a = 3), line (x^20, x^18): syndrome matrix
rows (e_1, e_2, e_3) and (e_3, e_4, e_5); minors m01 = e1 e4 - e2 e3, m02 = e1 e5 - e3^2, m12 = e2 e5 - e3 e4 in Z[zeta_32].
The accident at a prime P above the horizon is P | (m01, m02, m12).  N(I) for I = (m01, m02, m12) and for the pairs, via the HNF of the
Z-module spanned by the m_i zeta^j (exact).  If N(I) is a bounded power of 2 for all T, (F) is an identity A m01 + B m02 + C m12 = 2^k."""
import random, sys
sys.path.insert(0, '.')
from ideal_mass_c32 import mul, sub, esym, norm
from flint import fmpz_mat
from collections import Counter
def ideal_norm(gens):
    rows = []
    for g in gens:
        for j in range(16):
            z = [0]*16; z[j] = 1; rows.append(mul(g, z))
    H = fmpz_mat(rows).hnf()
    d = 1
    for i in range(16): d *= int(H[i, i])
    return abs(d)
random.seed(2); S = int(sys.argv[1]) if len(sys.argv) > 1 else 400
cI = Counter(); c01 = Counter(); c02 = Counter(); c12 = Counter(); pairs = Counter()
for _ in range(S):
    T = sorted(random.sample(range(32), 13)); E = esym(T)
    m01 = sub(mul(E[1], E[4]), mul(E[2], E[3])); m02 = sub(mul(E[1], E[5] if len(E) > 5 else [0]*16), mul(E[3], E[3])); m12 = sub(mul(E[2], E[5] if len(E) > 5 else [0]*16), mul(E[3], E[4]))
    nI = ideal_norm([m01, m02, m12]); cI[nI] += 1
    pairs[(ideal_norm([m01, m02]), ideal_norm([m01, m12]), ideal_norm([m02, m12]))] += 1
    c01[abs(norm(m01)).bit_length()] += 1
print("N(I_T) for I = (m01, m02, m12), %d samples:" % S, dict(sorted(cI.items())))
print("pairwise ideal norms (N(m01,m02), N(m01,m12), N(m02,m12)) most common:", pairs.most_common(6))
print("single minor m01 norm bits:", dict(sorted(c01.items())))
