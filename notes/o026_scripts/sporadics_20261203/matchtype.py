# For each sporadic involution class (3 concurrent chords in mu_L), find all perfect matchings of the 12 signed monomials of
# det[x_i+y_i, x_i y_i, 1] into cancelling pairs (equal exponent & opposite sign, or exponents differing by L/2 & same sign),
# canonicalize matching types under S3 (chords) x (Z/2)^3 (x_i <-> y_i), and compare the set of types across levels.
import pickle, itertools
data=pickle.load(open('invclasses.pkl','rb'))
# monomials: (sign, chord i of s-factor, which of x_i/y_i, chord j of q-factor)
TERMS=[(+1,0,1),(-1,0,2),(-1,1,0),(+1,1,2),(+1,2,0),(-1,2,1)]
MONS=[(sg,i,w,j) for sg,i,j in TERMS for w in (0,1)]       # exponent = e[i][w] + e[j][0] + e[j][1]
def matchings(idx):
    if not idx: yield []; return
    a=idx[0]
    for k in range(1,len(idx)):
        for m in matchings(idx[1:k]+idx[k+1:]): yield [(a,idx[k])]+m
ALL=list(matchings(list(range(12))))
def relabel(mon,perm,flip):
    sg,i,w,j=mon; return (sg*sgn(perm), perm[i], w^flip[i], perm[j])
def sgn(p): return 1 if sum(1 for a,b in itertools.combinations(range(3),2) if p[a]>p[b])%2==0 else -1
def mtype(M):
    best=None
    for perm in itertools.permutations(range(3)):
        for flip in itertools.product((0,1),repeat=3):
            pairs=[]
            for a,b,kind in M:
                A=relabel(MONS[a],perm,flip); B=relabel(MONS[b],perm,flip)
                pairs.append(tuple(sorted([A[1:],B[1:]]))+(kind,))
            key=tuple(sorted(pairs))
            if best is None or key<best: best=key
    return best
def types_of(cls,L):
    e=[sorted(p) for p in cls]                      # chords as (x_i, y_i) exponent pairs
    ex=[ (e[i][w]+e[j][0]+e[j][1])%L for sg,i,w,j in MONS]
    sg=[m[0] for m in MONS]; T=set()
    for M in ALL:
        out=[]
        for a,b in M:
            if sg[a]==-sg[b] and ex[a]==ex[b]: out.append((a,b,'eq'))
            elif sg[a]==sg[b] and (ex[a]-ex[b])%L==L//2: out.append((a,b,'anti'))
            else: break
        else: T.add(mtype(out))
    return T
seen={}
for L in sorted(data):
    used=set(); nomatch=0
    for c in data[L]:
        T=types_of(c,L)
        if not T: nomatch+=1
        used|=T
    new=used-set().union(*seen.values()) if seen else used
    seen[L]=used
    print(f"L={L}: classes {len(data[L])}, without a matching {nomatch}, matching types used {len(used)}, new types at this level {len(new)}")
