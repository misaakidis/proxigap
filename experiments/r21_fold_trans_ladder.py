"""R21: the FOLD-TRANS ladder -- where does the content of the tower induction sit?

annealed_v = log2 C(2^v, delta*2^v) - q*log2|F|, with q FIXED (D = d0(q) is the
block size and the tower keeps D).  FOLD-TRANS_v is annealed-vacuous whenever
annealed_v < 0 by a wide margin.
"""
import math
lg = lambda x: math.lgamma(x + 1) / math.log(2)
lC = lambda n, k: lg(n) - lg(k) - lg(n - k)

def ladder(q=4096, L=256, delta=127/256, D=8192, vlo=13, vhi=20):
    print(f"  fixed q={q}, D=d0(q)={D}, delta={delta}, log2|F|={L}")
    print("   v      n_v      m_v     log2C(n_v,m_v)     annealed_v      B_v")
    rows = []
    for v in range(vlo, vhi + 1):
        n = 2 ** v; m = int(round(delta * n))
        a = lC(n, m) - q * L
        rows.append((v, a))
        print(f"  {v:2d} {n:8d} {m:8d} {lC(n,m):16.1f} {a:15.1f} {n//D:8d}")
    top = rows[-1][1]; prev = rows[-2][1]
    print(f"\n  gap between the last two levels: {top-prev:.0f} bits")
    print(f"  FOLD-TRANS_v vacuous for every v <= {vhi-1} (margin >= {-prev:.0f} bits);"
          f" 100% of the content at v = {vhi-1} -> {vhi}")

def groupoid_growth(B=64):
    print(f"\n  groupoid growth per level: [S_2B : S_B x S_B] = C(2B,B)"
          f" at B={B} -> 2^{lC(2*B,B):.2f}")

if __name__ == '__main__':
    ladder(); groupoid_growth()
