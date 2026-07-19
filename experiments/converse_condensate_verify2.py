# Exercises the SECOND induction step of notes/converse_condensate_2power.md
# (w=4..7 -> d=8), which the first script never reached: with j <= 6 both sides
# are empty, so only the base case and first step were tested there.
#
# WARNING: `vanishes` below is the basis criterion for s a POWER OF TWO only.
# For general s it is sufficient but NOT necessary (a full mu_3-coset sums to
# zero without antipodal symmetry), so it undercounts and silently tests a
# stronger statement.  The s=24 rows this script prints are therefore VOID --
# they are not evidence about s=24.  Kept only to document the trap.
from itertools import combinations
def vanishes(c, s):
    h = s//2; return all(c[k] == c[k+h] for k in range(h))
def psum_zero(M, i, s):
    c = [0]*s
    for a in M: c[(i*a) % s] += 1
    return vanishes(c, s)
def lpg(w):
    d = 1
    while d <= w: d *= 2
    return d
def inv(M, d, s):
    st = s//d; S = set(M); return all(((a+st) % s) in S for a in S)
# exercise the SECOND induction step: w=4,5,6,7 -> d=8, needs 8 | j
print(f"{'s':>4}{'w':>3}{'j':>3}{'d':>4} {'#psum=0':>9} {'#inv':>6}  verdict")
bad=[]
for s,js in ((16,(8,)),(32,(8,)),(24,(8,)),(16,(4,8,12))):
    for w in (2,3,4,5,6,7):
        d = lpg(w)
        for j in js:
            A={M for M in combinations(range(s),j) if all(psum_zero(M,i,s) for i in range(1,w+1))}
            B={M for M in combinations(range(s),j) if inv(M,d,s)}
            ok = A==B
            if not ok: bad.append((s,w,j,d,len(A),len(B),sorted(A-B)[:2],sorted(B-A)[:2]))
            print(f"{s:>4}{w:>3}{j:>3}{d:>4} {len(A):>9} {len(B):>6}  {'OK' if ok else 'MISMATCH'}")
print()
print("MISMATCHES:", bad if bad else "none")
