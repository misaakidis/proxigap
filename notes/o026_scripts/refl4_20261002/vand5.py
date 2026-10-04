import sys, random
sys_dir = "/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002"
import sys as _s; _s.path.insert(0, sys_dir)
sys.argv = ['x', sys.argv[1] if len(sys.argv) > 1 else '32']
from lucas_ladder import *
def v2(x):
    return (x & -x).bit_length() - 1
def vand(zs):
    r = ONE
    for i in range(len(zs)):
        for l in range(i+1, len(zs)):
            r = mul(r, zs[l] - zs[i])
    return r
rng = random.Random(3)
ks_all = [k for k in range(1, 2*n, 4)]
seen = 0
while seen < 6:
    kk = rng.sample(ks_all, 5)
    if len({k % n for k in kk}) < 5: continue
    seen += 1
    y = [T(k) + T(-k) for k in kk]; w = [mul(I, T(k) - T(-k)) for k in kk]
    g = G(kk); g2 = mul(g, g)
    Vy, Vw = vand(y), vand(w); VV = mul(Vy, Vw)
    P = sum(2**v2(kk[l]-kk[i]) for i in range(5) for l in range(i+1, 5))
    print(kk, "v(G)=", val(g), "P+20=", P+20, "v(Vy)=", val(Vy), "v(Vw)=", val(Vw),
          "v(G^2)=", val(g2), "v(VyVw)=", val(VV), "v(G^2-VV)=", val(g2 - VV), "v(G^2+VV)=", val(g2 + VV),
          "v(G^2-4VV)=", val(g2-4*VV), "v(G^2+4VV)=", val(g2+4*VV))
# collisions
kk = [1, 1, 5, 9, 13]; print("collision s2=s1:", iszero(G(kk)), val(G(kk)))
kk = [1, -1, 5, 9, 13]; print("collision s2=1/s1:", iszero(G(kk)), val(G(kk)))
kk = [1, 1+n, 5, 9, 13]; print("antipodal s2=-s1:", iszero(G(kk)), val(G(kk)))
