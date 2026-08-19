import sys
sys.setrecursionlimit(100000)
src = open('experiments/odd_exotic_105_20260819.py').read()
exec(src[:src.index('random.seed')])
from collections import defaultdict

T = [0, 13, 15, 30, 34, 41, 45, 60, 62, 75, 76, 83, 97, 104]
mask = 0
for j in T: mask |= 1 << j
print(f"T (size {len(T)}) = {T}")
print(f"  CRT: {sorted((j%P, j%Q, j%S) for j in T)}")
print(f"  in K (exact cyclotomic): {in_K(mask)}   line-free: {line_free(mask)}   decomposable: {decomposable(mask, {})}")

# minimality: any proper nonempty vanishing subset?
def vanishing_subsets(sup):
    h = len(sup)//2; L, Rr = sup[:h], sup[h:]
    left = defaultdict(list)
    for m in range(1 << len(L)):
        v = [0]*DEG; mm, i = m, 0
        while mm:
            if mm & 1:
                pj = POW[L[i]]
                for t in range(DEG): v[t] += pj[t]
            mm >>= 1; i += 1
        left[tuple(v)].append(m)
    out = []
    for m in range(1 << len(Rr)):
        v = [0]*DEG; mm, i = m, 0
        while mm:
            if mm & 1:
                pj = POW[Rr[i]]
                for t in range(DEG): v[t] -= pj[t]
            mm >>= 1; i += 1
        for lm in left.get(tuple(v), []):
            sel = [L[i] for i in range(len(L)) if (lm>>i)&1] + [Rr[i] for i in range(len(Rr)) if (m>>i)&1]
            if sel: out.append(sel)
    return out
subs = vanishing_subsets(T)
print(f"  vanishing subsets (nonempty): {len(subs)}  sizes {sorted(set(len(s) for s in subs))}"
      f"  -> MINIMAL vanishing set: {len(subs)==1}")

# the signed-line certificate:  L_c + L_b + L_b' - L_a
def line(direction, fixed):
    """direction in {P,Q,S}; fixed = the two other coords"""
    out = []
    for t in range(direction):
        if direction == P: a,b,c = t, fixed[0], fixed[1]
        elif direction == Q: a,b,c = fixed[0], t, fixed[1]
        else: a,b,c = fixed[0], fixed[1], t
        out.append(idx[(a,b,c)])
    return sorted(out)
Lc  = line(S, (0,0))     # c-line at a=0,b=0   (7 points)
Lb1 = line(Q, (1,6))     # b-line at a=1,c=6   (5 points)
Lb2 = line(Q, (2,6))     # b-line at a=2,c=6   (5 points)
La  = line(P, (0,6))     # a-line at b=0,c=6   (3 points)
v = [0]*R
for j in Lc: v[j]+=1
for j in Lb1: v[j]+=1
for j in Lb2: v[j]+=1
for j in La: v[j]-=1
sup = sorted(j for j in range(R) if v[j])
print()
print("SIGNED-LINE CERTIFICATE")
print(f"  L_c(7)@ (a=0,b=0) + L_b(5)@ (a=1,c=6) + L_b(5)@ (a=2,c=6) - L_a(3)@ (b=0,c=6)")
print(f"  values all in {{0,1}}: {set(v) <= {0,1}}   support == T: {sup == sorted(T)}   size {7+5+5-3}")
print(f"  the three punctures {sorted(set(Lc)&set(La) | (set(Lb1)&set(La)) | (set(Lb2)&set(La)))} = the a-line {La}")
