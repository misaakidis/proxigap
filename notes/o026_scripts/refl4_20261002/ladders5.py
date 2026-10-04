import sys
sys.path.insert(0, "/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002")
sys.argv = ['x', sys.argv[1] if len(sys.argv) > 1 else '32']
from lucas_ladder import *
import random
def v2(x): return (x & -x).bit_length() - 1
def vand(zs):
    r = ONE
    for i in range(len(zs)):
        for l in range(i+1, len(zs)): r = mul(r, zs[l] - zs[i])
    return r
rng = random.Random(5); ks_all = [k for k in range(1, 2*n, 4)]; seen = 0
while seen < 6:
    kk = rng.sample(ks_all, 5)
    if len({k % n for k in kk}) < 5: continue
    seen += 1
    y = [T(k) + T(-k) for k in kk]; w = [mul(I, T(k) - T(-k)) for k in kk]
    Q1, Q2 = Qs(y); Q1w, Q2w = Qs(w); F = Q2 + 4*Q1; Fw = Q2w + 4*Q1w
    P = sum(2**v2(kk[l]-kk[i]) for i in range(5) for l in range(i+1, 5))
    Go = mul(F, Q1w) - mul(Q1, Fw); Gpp_2 = mul(F, Q1w) + mul(Q1, Fw)   # = 2 G''
    B = mul(F, Q1); Bw = mul(Fw, Q1w)
    Vy = vand(y)
    print(kk, "P=", P, "| v(Q1)=", val(Q1), "v(F)=", val(F), "v(FQ1)=", val(B), "| v(tQ1)=", val(Q1w), "v(tF)=", val(Fw), "v(tFtQ1)=", val(Bw),
          "| v(G'')=", val(Gpp_2)-n, "v(Go/2)=", val(Go)-n, "v(Vy)=", val(Vy), "v(FQ1-Vy)=", val(B-Vy), "v(FQ1+Vy)=", val(B+Vy))
