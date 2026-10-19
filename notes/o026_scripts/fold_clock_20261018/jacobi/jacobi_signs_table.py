"""Pin the diagonal J(chi_N, chi_N) at every level of the r-table by the congruence of 30.1: the unique associate closest to -1
(1-zeta)-adically is J(chi_N, psi) = chi_N(4) J(chi_N, chi_N); output the exponents and the valuations per level."""
import json
from flint import fmpz_mat
from jacobi_tower import ring_mul, zeta_pow, exp_of
d = json.load(open('jacobi_table_r.json')); r = d['r']; w0 = d['w0']
e2 = exp_of(2, r, w0, 256)
for N in (4, 8, 16, 32, 64, 128, 256):
    phi = N//2; J0 = d['rows'][str(N)]['1']; one = [1] + [0]*(phi-1)
    def v2(x):
        rows = []
        for m in range(phi):
            e = [0]*phi; e[m] = 1; rows.append(ring_mul(x, e, phi))
        dd = int(fmpz_mat(rows).det()); v = 0
        while dd % 2 == 0: dd //= 2; v += 1
        return v
    res = {}
    for s in (1, -1):
        for e in range(N):
            u = [s*c for c in zeta_pow(e, phi)]
            res[(s, e)] = v2([c + o for c, o in zip(ring_mul(u, J0, phi), one)])
    top = max(res.values()); win = sorted(set((s, e) for (s, e), v in res.items() if v == top))
    chi4 = (2*e2) % N          # chi_N(4) = zeta_N^{2 ind(2) mod N}
    print("N %3d: max v(uJ0+1) = %3d at %s ; runner-up %3d ; chi_N(4) = zeta_N^%d ; so J(chi,chi) = zeta_N^(e_win - %d) J0" % (N, top, win, sorted(res.values())[-len(win)-1], chi4, chi4), flush=True)
