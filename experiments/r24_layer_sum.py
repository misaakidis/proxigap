"""R24: the exact-agreement layer sum, its d0-run closed form, and the KKH check.

Layer u = error weight; q_u = n/2 - u (rho=1/2); D = d0(q_u); B = n/D;
j_u = floor((n-u)/D); per-layer anchored ceiling C(B-1, j_u) + 1.
D jumps only at u = n/2 - 2^s, so the sum splits into runs of constant D.
"""
import math

def comb(n, k): return math.comb(n, k) if 0 <= k <= n else 0
def d0(q): return 2 ** (int(math.floor(math.log2(q))) + 1) if q > 0 else 1

def layer_sum(n=2**20, k=2**19, dmax=0.459224, show=True):
    jmax = int(dmax * n); tot = 0; rows = []
    for s in range(1, int(math.log2(n)) + 1):
        D = 2**s; B = n // D
        lo = max(1, n//2 - D); hi = min(jmax, n//2 - D//2 - 1)
        if hi < lo or B < 1: continue
        ssum = 0
        for j in range((n-hi)//D, (n-lo)//D + 1):
            a = max(lo, n - (j+1)*D + 1); b = min(hi, n - j*D)
            if b >= a: ssum += (b - a + 1) * (comb(B-1, j) + 1)
        rows.append((D, B, lo, hi, hi-lo+1, ssum)); tot += ssum
    if show:
        print("   D          B     u-range                #layers      run total")
        for D, B, lo, hi, cnt, ss in rows:
            print(f"  {D:9d} {B:6d} [{lo:7d},{hi:7d}] {cnt:11d}    2^{math.log2(ss):.2f}")
        print(f"\n  TOTAL = {tot} = 2^{math.log2(tot):.2f}   vs 2^128  ->  slack {128-math.log2(tot):.1f} bits")
    return tot

def kkh_check(n=2**20, k=2**19, dmax=0.459224):
    J = 1 - math.sqrt(0.5); jmax = int(dmax * n)
    print("\n  KKH/antiFamily (list >= C(n/(2m)-1,t) at j = n-m(2t+1), needs (2t-1)m < k):")
    print("       m      t   radius j     j/n      xJ    KKH list   ceiling+1   verdict")
    for a in range(12, int(math.log2(n))):
        m = 2**a; t = 1
        while (2*(t+1) - 1) * m < k: t += 1
        j = n - m*(2*t + 1)
        if j < 0 or j > jmax: continue
        L = comb(n//(2*m) - 1, t); q = n//2 - j
        D = d0(q); B = n // D; ju = (n - j)//D; ce = comb(B-1, ju) + 1
        print(f"  {m:7d} {t:6d} {j:10d}  {j/n:.4f}  {(j/n)/J:5.2f}  2^{math.log2(L) if L else -99:7.2f}"
              f"   2^{math.log2(ce):7.2f}    {'ok' if L <= ce else 'VIOLATION'}")

if __name__ == '__main__':
    layer_sum(); kkh_check()
