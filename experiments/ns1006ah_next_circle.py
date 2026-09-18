"""How the circle of the next dimension sits in the 2-adic picture of the current one.  For a pair-free T in mu_32 and every admissible new point
x (x and -x not in T):   dD = D(T u x) - D(T) = sum_j v(x - x*_j(T))   (2-adic proximity of x to the t-1 phantom/dangerous points of T),
                         dOm = Omega(T u x) - Omega(T) = sum_{y in T} v(x + y)   (proximity of x to the antipodes of T),
and the new horizon e_{t+1} = -x e_t (an isometric copy of the circle of x, for the arc metric and for the tree metric).  (TD) is dD-sums <= dOm-sums."""
import sys, itertools
sys.path.insert(0, 'experiments')
from ns1006i_td_lib import es
from ns1006g_two_metrics import val
n = 32; h = 16
def v2(k): return (k & -k).bit_length() - 1
def D(T):
    e = es(n, T); return sum(val(n, e[j]) for j in range(1, len(T)))
def Om(T): return sum(2 ** v2(b - a) for a, b in itertools.combinations(T, 2))
if __name__ == "__main__":
    for T in ((0, 1, 5, 11), (0, 4, 8, 12), (1, 3, 9, 27 % n)):
        T = tuple(sorted(set(T))); d0, o0 = D(T), Om(T); H = (sum(T) + len(T) * h) % n
        print(f"T = {T}: D = {d0}, Omega = {o0}, slack {o0 - d0}; horizon exponent {H} (tree node mod 8: {H % 8})")
        rows = []
        for x in range(n):
            if x in T or (x + h) % n in T: continue
            U = tuple(sorted(T + (x,))); rows.append((x, D(U) - d0, Om(U) - o0, (H + x + h) % n))
        print("   x  : " + " ".join(f"{r[0]:3d}" for r in rows))
        print("   dD : " + " ".join(f"{r[1]:3d}" for r in rows))
        print("   dOm: " + " ".join(f"{r[2]:3d}" for r in rows))
        print("   new horizon exponent: " + " ".join(f"{r[3]:3d}" for r in rows))
        print(f"   sums over the circle: dD {sum(r[1] for r in rows)}  <=  dOm {sum(r[2] for r in rows)};  new slack ranges over {sorted(set(o0 - d0 + r[2] - r[1] for r in rows))}")
