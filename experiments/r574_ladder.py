import itertools
from collections import Counter
from math import comb

# P(t,w) = prod_i (1 + t(1+w)^{x_i})  over F_2[t][w]/(w^h)
def Pcoeff(xs, j, h):
    # returns [t^j] P as list of F2 coeffs of w^0..w^{h-1}
    cur = {0: [1]+[0]*(h-1)}          # t-degree -> w-vector
    for x in xs:
        pw = [0]*h                     # (1+w)^x mod (2, w^h)
        for r in range(h):
            pw[r] = comb(x % h if False else x, r) % 2 if r <= x else 0
        # careful: (1+w)^x with w^h=0 ; x may exceed h, use full binomials
        pw = [ (comb(x,r)%2 if r<=x else 0) for r in range(h) ]
        new = {}
        for d, vec in cur.items():
            new[d] = new.get(d, [0]*h)
            new[d] = [(a+b)%2 for a,b in zip(new[d], vec)]
            conv = [0]*h
            for r in range(h):
                if vec[r]:
                    for s in range(h-r):
                        conv[r+s] ^= pw[s]
            new[d+1] = new.get(d+1, [0]*h)
            new[d+1] = [(a+b)%2 for a,b in zip(new[d+1], conv)]
        cur = new
    return cur.get(j, [0]*h)

def ejzero(xs, n, j):
    h = n//2
    c = Counter(sum(s) % n for s in itertools.combinations(xs, j))
    return all(c[v] == c[(v+h)%n] for v in range(n))

print("=== MAIN: e_j(U)=0  =>  [t^j] prod(1+t(1+w)^{x_i}) = 0 in F_2[w]/(w^h) ===")
bad = 0; seen = 0; nonvanish_nonzero = 0; nonvanish = 0
for n in [8,16]:
    h = n//2
    for m in range(2,7):
        for j in range(1,m+1):
            for xs in itertools.combinations(range(n), m):
                v = Pcoeff(xs, j, h)
                z = ejzero(xs,n,j)
                if z:
                    seen += 1
                    if any(v): bad += 1
                else:
                    nonvanish += 1
                    if any(v): nonvanish_nonzero += 1
print("  vanishing configs: %d, of which ladder NONZERO (failures): %d" % (seen, bad))
print("  non-vanishing configs: %d, of which ladder nonzero: %d  (=> ladder is a real filter)"
      % (nonvanish, nonvanish_nonzero))
