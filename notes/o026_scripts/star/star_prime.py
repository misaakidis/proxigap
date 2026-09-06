# (★′) certificate: the rank-84 lattice L = {(d,δ') : Σ_{a∈A_0} d_a g^a + δ1 g^127 + δ2 g^126 ≡ 0 mod r} has no nonzero vector in {-2..2}^82 x {-1,0,1}^2
import sys, time, json
from fpylll import IntegerMatrix, LLL, BKZ, GSO, Enumeration, EnumerationError, FPLLL
from fpylll.algorithms.bkz2 import BKZReduction
from fpylll import BKZ as BKZ_
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
# factor r-1 (known): verify
fac = {2:32, 3:1, 11:1, 19:1, 10177:1, 125527:1, 859267:1, 906349:2, 2508409:1, 2529403:1, 52437899:1, 254760293:2}
m=1
for q,e in fac.items(): m*=q**e
assert m == r-1, "factorization of r-1 wrong"
gen=7
assert all(pow(gen,(r-1)//q,r)!=1 for q in fac), "7 is not a generator"
zeta = pow(gen,(r-1)//256,r)
assert pow(zeta,128,r)==r-1 and pow(zeta,256,r)==1
G={0,1,2,4,8,16,32,64}; parity={126,127}; couples=set()
for a in range(65,83): couples|={a,128-a}
C0=G|parity|couples; assert len(C0)==46 and 63 in couples and 46 in couples
A0=[a for a in range(128) if a not in C0]; assert len(A0)==82
idx=A0+[127,126]   # 84 coordinates: last two are the parity gadget (bounded by 1)
w=[pow(zeta,a,r) for a in idx]
n=len(w)
inv0=pow(w[0],r-2,r)
B=IntegerMatrix(n,n)
B[0,0]=r
for i in range(1,n):
    B[i,0]=(-w[i]*inv0)%r; B[i,i]=1
def log(*a):
    print(time.strftime("%H:%M:%S"),*a); sys.stdout.flush()
log("lattice built; dim",n,"det=r, log2 r=254.857")
LLL.reduction(B)
log("LLL done")
def gs_report(B):
    M=GSO.Mat(B, float_type="ld"); M.update_gso()
    import math
    norms=[math.sqrt(M.get_r(i,i)) for i in range(n)]
    return norms
norms=gs_report(B); log("after LLL: b1 norm %.2f, min GS %.2f, max GS %.2f"%(norms[0],min(norms),max(norms)))
import math
gh = math.sqrt(n/(2*math.pi*math.e))*(2.0**(254.857/n))
log("Gaussian heuristic lambda_1 ~ %.2f ; box radius sqrt(330) = %.3f"%(gh, math.sqrt(330)))
for beta in (20,30,40,50):
    par=BKZ_.Param(block_size=beta, max_loops=8, flags=BKZ_.AUTO_ABORT|BKZ_.MAX_LOOPS)
    BKZReduction(B)(par)
    norms=gs_report(B); log("after BKZ-%d: b1 norm %.2f, min GS %.2f"%(beta,norms[0],min(norms)))
    B_rows=[[int(B[i,j]) for j in range(n)] for i in range(n)]
    json.dump(B_rows, open("basis_bkz%d.json"%beta,"w"))
    if beta>=40:
        # try a full enumeration at radius^2=330 with high precision GSO
        FPLLL.set_precision(300)
        M=GSO.Mat(B, float_type="mpfr"); M.update_gso()
        enum=Enumeration(M, nr_solutions=100000)
        try:
            t0=time.time()
            sols=enum.enumerate(0,n,330.0,0)
            log("enumeration found %d vectors of norm^2 <= 330 in %.1fs"%(len(sols),time.time()-t0))
            bad=[]
            for (nrm,coeffs) in sols:
                v=[0]*n
                for i,c in enumerate(coeffs):
                    c=int(round(c))
                    for j in range(n): v[j]+=c*B_rows[i][j]
                if any(x!=0 for x in v):
                    inbox = all(abs(v[j])<=2 for j in range(82)) and all(abs(v[j])<=1 for j in range(82,84))
                    if inbox: bad.append(v)
            log("vectors in the box: %d"%len(bad))
            json.dump({"solutions":[(float(nr),[int(round(c)) for c in cf]) for nr,cf in sols],"in_box":bad},open("enum_result.json","w"))
        except EnumerationError:
            log("ENUMERATION: no nonzero lattice vector of norm^2 <= 330 exists (certificate: lambda_1 > sqrt(330), so no vector in the box). elapsed %.1fs"%(time.time()-t0))
            json.dump({"certificate":"lambda_1 > sqrt(330)","beta":beta},open("enum_result.json","w"))
        break
log("done")
