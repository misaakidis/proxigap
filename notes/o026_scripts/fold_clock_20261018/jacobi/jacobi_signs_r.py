"""Pin the root of unity of the order-256 diagonal Jacobi sum at r: among the 512 associates u*J0 (u = +-zeta^e) of the lattice vector
in jacobi_r_N256.txt, find those maximising v_{(1-zeta)}(u J0 + 1) = v_2(N(u J0 + 1)).  Output: the valuations and the winners."""
from flint import fmpz_mat
from jacobi_tower import ring_mul, zeta_pow
phi = 128; N = 256
J0 = list(map(int, open('jacobi_r_N256.txt').read().split('\n')[1].split()))
one = [1] + [0]*(phi-1)
def norm_v2(x):
    rows = []
    for m in range(phi):
        e = [0]*phi; e[m] = 1; rows.append(ring_mul(x, e, phi))
    d = int(fmpz_mat(rows).det()); v = 0
    while d % 2 == 0: d //= 2; v += 1
    return v
res = {}
for s in (1, -1):
    for e in range(N):
        u = [s*c for c in zeta_pow(e, phi)]
        x = [c + o for c, o in zip(ring_mul(u, J0, phi), one)]
        res[(s, e)] = norm_v2(x)
        print(s, e, res[(s, e)], flush=True)
top = max(res.values()); print("MAX", top, "winners", [k for k, v in res.items() if v == top])
