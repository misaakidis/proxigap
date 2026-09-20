"""(star') preparation: verify a reduced basis of the rank-84 lattice of O026 section 157 and export it in fplll text format.
Checks, in exact integer arithmetic: every row satisfies sum_j v_j g^{a_j} = 0 mod r; |det| = r (so the rows span the whole lattice,
not a sublattice).  Usage: python3 star_prepare.py basis.json out.txt     Runtime: a few seconds.
"""
import sys, json
from fractions import Fraction
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
zeta = pow(7, (r-1)//256, r)
assert pow(zeta, 128, r) == r-1
G={0,1,2,4,8,16,32,64}; parity={126,127}; couples=set()
for a in range(65,83): couples |= {a, 128-a}
C0 = G|parity|couples; A0=[a for a in range(128) if a not in C0]; assert len(A0)==82
idx = A0+[127,126]; w=[pow(zeta,a,r) for a in idx]; n=84
def load(path):
    t=open(path).read().strip()
    if t.startswith('[[') and ',' not in t:          # fplll text format
        rows=[[int(x) for x in line.strip(' []').split()] for line in t.splitlines() if line.strip(' []')]
    else: rows=json.loads(t)
    return rows
def det_bareiss(M):
    M=[row[:] for row in M]; n=len(M); sign=1; prev=1
    for k in range(n-1):
        if M[k][k]==0:
            for i in range(k+1,n):
                if M[i][k]!=0: M[k],M[i]=M[i],M[k]; sign=-sign; break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n):
                M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev=M[k][k]
    return sign*M[n-1][n-1]
rows=load(sys.argv[1]); assert len(rows)==n and all(len(x)==n for x in rows)
for v in rows: assert sum(a*b for a,b in zip(v,w))%r==0, "row not in the lattice"
d=det_bareiss(rows); assert abs(d)==r, "rows span a proper sublattice (or wrong lattice)"
open(sys.argv[2],'w').write('['+'\n'.join('['+' '.join(str(x) for x in v)+']' for v in rows)+']\n')
print("ok: %d rows in the lattice, |det| = r exactly; max |entry| = %d; wrote %s"%(n,max(abs(x) for v in rows for x in v),sys.argv[2]))
