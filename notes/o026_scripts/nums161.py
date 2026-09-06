from math import comb, log2, lgamma, pi, log, exp
r=0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
budget=r/2**128
C=comb
base=C(128,62); l1=C(128,61)
print("log2 r=%.3f budget=2^%.3f C(128,62)=2^%.3f C(128,61)=2^%.3f"%(log2(r),log2(budget),log2(base),log2(l1)))
room=budget-base-l1
print("room after layers 0,1: 2^%.3f = %.3f*C(128,62)"%(log2(room),room/base))
w=[C(128-2*j,62-j)/base for j in range(0,63)]
print("weights w_j=C(128-2j,62-j)/C(128,62): j=2..6:",["%.4g"%w[j] for j in range(2,7)])
S=sum(4**(j-2)*w[j] for j in range(2,63))
print("sum_j 4^(j-2) w_j = %.3f ; allowance A_2 with A_j=A_2*4^(j-2): %.2f"%(S,(room/base)/S))
Sd=sum(2*(j-1)*w[j] for j in range(2,63))
print("design sum_j 2(j-1) w_j = %.4f ; with 4 at j=2 : %.4f"%(Sd, Sd+2*w[2]))
# twist counts per layer and heuristic max incidence
for j in (2,3,4,5,10,20,40,62):
    nc=C(128,2*j)*2**(2*j)
    print("j=%2d twists=2^%.1f  allowance 75*4^(j-2)=2^%.1f  Gr dim=%d Catalan deg=%d"%(j,log2(nc),log2(75*4**(j-2)),2*(j-1),C(2*j-2,j-1)//j))
# pigeonhole
print("5^128=2^%.1f, 5^82*9=2^%.1f, 3^256=2^%.1f, 2^256 vs r: %.1f"%(128*log2(5),82*log2(5)+log2(9),256*log2(3),256-log2(r)))
print("GH(128-dim ideal lattice, det r): %.2f ; r^(1/128)=%.3f"%((128/(2*pi*exp(1)))**0.5*r**(1/128), r**(1/128)))
# enumeration cost estimate from BKZ-40 basis (GNR full-enumeration node count)
import json
try:
    from fpylll import IntegerMatrix, GSO
    B=json.load(open('star/basis_bkz40.json'))
    n=len(B); A=IntegerMatrix.from_matrix(B); M=GSO.Mat(A,float_type='ld'); M.update_gso()
    import math
    bstar=[math.sqrt(M.get_r(i,i)) for i in range(n)]
    R=math.sqrt(335.0)
    def logVk(k,R): return k*log(R)+ (k/2)*log(pi)-lgamma(k/2+1)
    tot=0.0
    for k in range(1,n+1):
        lv=logVk(k,R)-sum(log(bstar[i]) for i in range(n-k,n))
        tot+=exp(lv)
    print("BKZ-40 basis: b1*=%.2f, min b*=%.2f, GNR full-enum node estimate at R^2=335: 2^%.1f"%(bstar[0],min(bstar),log2(tot)))
except Exception as e: print("fpylll est failed",e)
