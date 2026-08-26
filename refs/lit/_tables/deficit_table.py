from math import log2, ceil
def Hq(x,lq):                       # q-ary entropy, q=2^lq; log_q(q-1) = 1 - O(2^-lq) ~ 1
    if x<=0: return 0.0
    if x>=1-1e-15: return 1.0
    return x - x*log2(x)/lq - (1-x)*log2(1-x)/lq
def bis(f,lo,hi,tgt):
    for _ in range(400):
        m=(lo+hi)/2
        if f(m)<tgt: lo=m
        else: hi=m
    return (lo+hi)/2
def elias(n,rho,d,lq): return n*(rho-1+Hq(d,lq))*lq - 0.5*log2(8*n*d*(1-d))
KB=log2(2**31-2**24+1); H=log2(3)/2
# sanity: reproduce ABF26 Table 9 (n=2^21, rho=1/2, base B=KoalaBear, alphabet B^s)
print("sanity — ABF26 Table 9 (base-field Elias, alphabet B^s):")
for s,t9 in ((1,0.468),(2,0.484),(4,0.492),(8,0.496),(16,0.498),(32,0.499)):
    d=bis(lambda d: elias(2**21//s,0.5,d,KB*s), 1e-12, 0.4999999, 6*KB-128)
    print(f"   s={s:<3} computed {d:.4f}   Table 9 {t9}")
print()
n=2**20
for lbl,lqF,lqB in [("PRIZE MAX  — prime field, log2|F| = 255  (base field = F itself)",255.0,255.0),
                    ("DEPLOYED   — F = KoalaBear^6, log2|F| = 185.93; BASE B = KoalaBear, log2|B| = 30.99",6*KB,KB)]:
    A=lqF-128.0; s=ceil(log2(H*n/A)); a=2**(s-1)+1; cap=1-1/n
    print("="*110); print(lbl)
    print(f"  A = log2(eps*|F|) = {A:.2f}  ->  THE_PROOF §9: s* = {s}, a* = 2^{s-1}+1 = {a}\n")
    print(f"  {'rho':>6} | {'Johnson':>8} | {'PROOF §9':>10} | {'CS25 Conj3':>12} | {'Elias ceil':>12} | {'DG25 eq(3)':>11} | {'capacity':>9}")
    print("  "+"-"*98)
    rows=[]
    for rho in (0.5,0.25,0.125,0.0625):
        cs = bis(lambda d: Hq(d,lqB), 1e-14, 1-1e-13, 1-rho-1/n)
        el = bis(lambda d: elias(n,rho,d,lqB), 1e-12, 1-rho-1e-9, lqF-128)
        dg = 1-rho-(rho*log2(2.718281828459045/rho)/lqF)
        pr = 1-rho-a/n; capr=1-rho+1/n
        f=lambda x: f"{x:.6f}" + ("*" if x>=capr-1e-9 else "")
        print(f"  {rho:>6} | {1-rho**0.5:>8.4f} | {pr:>10.6f} | {f(cs):>12} | {f(el):>12} | {dg:>11.6f} | {capr:>9.6f}")
        rows.append((rho,pr,cs,el,dg,capr))
    print(f"\n  shortfall coordinate  h = n(1-rho-delta)  [ h = THE_PROOF's a* ];  '--' = no constraint below capacity")
    print(f"  {'rho':>6} | {'PROOF a*':>10} | {'CS25 Conj3':>12} | {'Elias ceil':>12} | {'DG25 eq(3)':>12}")
    print("  "+"-"*64)
    for rho,pr,cs,el,dg,capr in rows:
        g=lambda d: "--" if d>=capr-1e-9 else str(round((1-rho-d)*n))
        print(f"  {rho:>6} | {a:>10} | {g(cs):>12} | {g(el):>12} | {g(dg):>12}")
    print()
