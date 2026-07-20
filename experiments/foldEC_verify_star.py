import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
import math, itertools
import experiments.foldEC_census as F

def isp(m):
    d=2
    while d*d<=m:
        if m%d==0:return False
        d+=1
    return m>=2

# (star): excess(mu_m) <= 8(1+2^-theta) excess(mu_{m/2}) + Cond(m).
# Measure per-rung theta from ratio; Cond=char-0 excess (=0 for n>N0). Verify ill-cond excess is NOT char-0.
print("Verify sibling (star): per-rung efficiency theta = 3 - log2(excess(2s)/excess(s)); theta>0 = efficient")
for p in [65537, 40961, 12289, 274177]:
    if not isp(p): continue
    vmax = 1
    while (p-1) % (1<<(vmax+1)) == 0 and (1<<(vmax+1)) <= 256:
        vmax += 1
    z,mu=F.subgroup(1<<vmax,p)
    prev=None; row=[]
    for m in range(4, vmax+1):
        s=1<<m
        sub=[pow(z,(1<<(vmax-m))*i,p) for i in range(s)]
        R3=F.R3_of_subgroup(sub,p); ex=R3-(6*s**3-9*s**2+4*s)
        th = (3-math.log2(ex/prev)) if (prev and prev>0 and ex>0) else None
        row.append((s,ex,th)); prev=ex
    print(f"  p={p} (vmax={vmax}): "+"  ".join(
        f"s={s}:ex={ex}"+(f",theta={th:+.2f}" if th is not None else "") for s,ex,th in row))

# char-0 check: is the p=257 antipodal excess a char-0 relation in Z[zeta_16]?
import cmath
n=16; z16=cmath.exp(2j*cmath.pi/16)
def val0(exps): return sum(z16**e for e in exps)
sols=[((0,0,11),(3,8,8)),((0,5,5),(8,13,13))]  # p=257 antipodal excess reps
print("\nchar-0 check (p=257 antipodal excess): |Sum a - Sum b| in C (0 => char-0 condensate):")
for a,b in sols:
    d=abs(val0(a)-val0(b))
    print(f"  a={a} b={b}: |F1|_C = {d:.4f}  ({'CHAR-0' if d<1e-9 else 'mod-p ACCIDENT (not char-0)'})")
