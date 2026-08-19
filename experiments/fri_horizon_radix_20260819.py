from math import comb, log2
# K_6(x) = 1 + 3x^2 + 2x^3 + 3x^4 + x^6   (proved, R351/R353)
K6 = [1,0,3,2,3,0,1]
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: c[i+j]+=x*y
    return c
def polypow(a,k):
    r=[1]
    for _ in range(k): r=polymul(r,a)
    return r

print("crystal exponent rate (1/n)log2(max coefficient of K_n)")
print(f"{'n':>5} {'2-power: C(n/2,n/4)':>22} {'rate':>8}   {'3-smooth: K_6^(n/6)':>22} {'rate':>8}")
for n in [12,24,48,96,192,384]:
    two = comb(n//2, n//4) if n % 4 == 0 else None
    r2 = log2(two)/n
    ks = max(polypow(K6, n//6))
    r3 = log2(ks)/n
    print(f"{n:>5} {two:>22} {r2:>8.4f}   {ks:>22} {r3:>8.4f}")
print()
print(f"asymptotic rates:  2-power 1/2 = 0.5000     3-smooth log2(10)/6 = {log2(10)/6:.4f}")
print(f"gap per coordinate: {log2(10)/6 - 0.5:.4f}   at n = 256: {256*(log2(10)/6 - 0.5):.2f} bits")
print(f"the prize's total margin (R111/THE_LOOP): 2.85 bits")
print()
# certificate horizon: h log2 h = 2 log2 p
def hcrit(logp):
    lo, hi = 2.0, 1e6
    for _ in range(200):
        mid = (lo+hi)/2
        if mid*log2(mid) < 2*logp: lo = mid
        else: hi = mid
    return lo
print("certificate horizon  h_crit:  h log2 h = 2 log2 p   (337-B / R347)")
print(f"{'field':>34} {'log2 p':>8} {'h_crit':>8} {'k':>10} {'risky rounds log2(k/h_crit)':>28}")
for name, logp, k in [("prize instance (p ~ 2^255)", 255, 128),
                      ("BLS12-381 scalar (2^255)", 255, 128),
                      ("Goldilocks (2^64)", 64, 2**20),
                      ("BabyBear (2^31)", 31, 2**20),
                      ("KoalaBear (2^31), k = 2^20", 31, 2**20)]:
    h = hcrit(logp)
    rr = max(0.0, log2(k/h))
    print(f"{name:>34} {logp:>8} {h:>8.1f} {k:>10} {rr:>28.1f}")
