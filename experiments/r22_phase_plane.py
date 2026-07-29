"""R22: the (L, delta) phase plane -- the R15-firing curve vs the capacity curve.

L_R15(delta) = [1 + 0.5*log2(delta*n)] / (1/2 - delta)     (worst-case move half-size t = delta*n)
capacity    : H2(delta) = (1/2 - delta) * L
Gap in the coordinate (1/2 - delta) is the ratio (1 + 0.5 log2(delta n)) / H2(delta).
"""
import math

def H2(d):
    return -d*math.log2(d) - (1-d)*math.log2(1-d) if 0 < d < 1 else 0.0

def bisect(f, a, b, it=200):
    for _ in range(it):
        m = (a+b)/2
        if f(a)*f(m) <= 0: b = m
        else: a = m
    return (a+b)/2

def L_r15(d, n):  return (1 + 0.5*math.log2(d*n)) / (0.5 - d)

def curves(n=2**20, Ls=(64,128,256,512,1024,2560,5120)):
    J = 1 - math.sqrt(0.5)
    print(f"  n=2^{int(math.log2(n))}, rho=1/2, Johnson J={J:.6f}")
    print("   L      d_R15      xJ      d_cap      xJ     ratio (1/2-d)")
    for L in Ls:
        a = bisect(lambda d: L_r15(d, n) - L, 0.02, 0.4999)
        b = bisect(lambda d: H2(d) - (0.5-d)*L, 0.02, 0.4999)
        print(f"  {L:5d}  {a:.6f}  {a/J:5.2f}  {b:.6f}  {b/J:5.2f}   {(0.5-a)/(0.5-b):7.3f}")

def zones(n=2**20, L=256):
    J = 1 - math.sqrt(0.5)
    a = bisect(lambda d: L_r15(d, n) - L, 0.02, 0.4999)
    r13 = bisect(lambda d: math.log2(3)/(0.5-d) - L, 0.02, 0.4999)   # pi*_global = log2(3)/(1/2-d)
    b = bisect(lambda d: H2(d) - (0.5-d)*L, 0.02, 0.4999)
    print(f"\n  zones at L={L}:")
    print(f"    PROVED    (R15)  delta <= {a:.6f}  = {a/J:.3f} x J")
    print(f"    PREDICTED (R13)  delta <= {r13:.6f}  = {r13/J:.3f} x J")
    print(f"    heuristic fails  delta <= {b:.6f}  = {b/J:.3f} x J   (prize delta* = 0.496094)")

def n_dependence():
    print("\n  gap constant 1 + 0.5 log2(0.46 n):")
    for v in (8, 12, 16, 20, 24):
        print(f"    n=2^{v:2d} : {1 + 0.5*math.log2(0.46*2**v):.2f}")

if __name__ == '__main__':
    curves(); zones(); n_dependence()
