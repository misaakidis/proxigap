import sys, time, json, math
from fpylll import IntegerMatrix, LLL, GSO, Enumeration, EnumerationError, FPLLL, BKZ as BKZ_
from fpylll.algorithms.bkz2 import BKZReduction
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
zeta = pow(7,(r-1)//256,r)
G={0,1,2,4,8,16,32,64}; parity={126,127}; couples=set()
for a in list(range(83,96))+list(range(97,102)): couples|={a,128-a}
C0=G|parity|couples; A0=[a for a in range(128) if a not in C0]; idx=A0+[127,126]; w=[pow(zeta,a,r) for a in idx]; n=84
def log(*a):
    print(time.strftime("%H:%M:%S"),*a); sys.stdout.flush()
rows=json.load(open("variantB_lll.json"))
B=IntegerMatrix.from_matrix(rows)
def check_lattice(B):
    for i in range(n):
        assert sum(int(B[i,j])*w[j] for j in range(n))%r==0
check_lattice(B); log("loaded BKZ-40 basis, lattice membership verified")
def gs(B):
    M=GSO.Mat(B, float_type="ld"); M.update_gso(); return [math.sqrt(M.get_r(i,i)) for i in range(n)]
for beta in (50,56,62):
    t0=time.time(); par=BKZ_.Param(block_size=beta, max_loops=4, flags=BKZ_.AUTO_ABORT|BKZ_.MAX_LOOPS); BKZReduction(B)(par)
    nr=gs(B); log("BKZ-%d in %.0fs: b1 %.2f, min GS %.2f"%(beta,time.time()-t0,nr[0],min(nr)))
    json.dump([[int(B[i,j]) for j in range(n)] for i in range(n)], open("variantB_bkz%d.json"%beta,"w"))
check_lattice(B)
B_rows=[[int(B[i,j]) for j in range(n)] for i in range(n)]
R2=335.0
M=GSO.Mat(B, float_type="ld"); M.update_gso()
enum=Enumeration(M, nr_solutions=200000)
t0=time.time(); log("enumeration start, radius^2=%.0f"%R2)
try:
    sols=enum.enumerate(0,n,R2,0)
    log("enumeration: %d vectors with norm^2 <= %.0f, %.0fs"%(len(sols),R2,time.time()-t0))
    inbox=[]; exact=[]
    for nrm,cf in sols:
        v=[0]*n
        for i,c in enumerate(cf):
            c=int(round(c))
            if c:
                for j in range(n): v[j]+=c*B_rows[i][j]
        assert sum(v[j]*w[j] for j in range(n))%r==0
        nn=sum(x*x for x in v); exact.append(nn)
        if any(v) and all(abs(v[j])<=2 for j in range(82)) and all(abs(v[j])<=1 for j in range(82,84)): inbox.append(v)
    log("exact norms^2 found:",sorted(exact)[:10]," ... vectors in the box: %d"%len(inbox))
    json.dump({"radius2":R2,"num":len(sols),"norms2":sorted(exact),"in_box":inbox},open("variantB_result.json","w"))
except EnumerationError:
    log("enumeration: NO nonzero vector with norm^2 <= %.0f (lambda_1^2 > %.0f > 330): certificate. %.0fs"%(R2,R2,time.time()-t0))
    json.dump({"radius2":R2,"num":0,"certificate":"lambda_1^2 > 335"},open("variantB_result.json","w"))
log("done")
