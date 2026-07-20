import numpy as np, sys
sys.path.insert(0,'experiments')
from uline_energy import subgroup, is_prime
from itertools import combinations_with_replacement as cwr
from collections import defaultdict

def classes(p, s):
    """count excess multiset-pairs and orbit-classes (scaling by mu_s) for mu_s."""
    mu = np.array(subgroup(p,s)[0], dtype=np.int64)
    g = int(mu[1]) if len(mu)>1 else 1  # a generator element of mu_s (mu sorted; use exps)
    # index elements
    # enumerate multiset triples of mu, key (sum, sumsq)
    sq = (mu*mu)%p
    buckets=defaultdict(list)
    for t in cwr(range(s),3):
        u=(int(mu[t[0]])+int(mu[t[1]])+int(mu[t[2]]))%p
        w=(int(sq[t[0]])+int(sq[t[1]])+int(sq[t[2]]))%p
        buckets[(u,w)].append(t)
    # excess buckets: >=2 distinct multiset triples
    exc_ms_pairs=0; exc_tuples=0; carrying=0
    for k,v in buckets.items():
        if len(v)>=2:
            carrying+=1
            exc_ms_pairs += len(v)*(len(v)-1)   # ordered distinct multiset pairs
    # scaling orbit: multiplying all coords by c in mu_s scales (u,w)->(cu,c^2 w); orbit size ~ s
    # #classes ~ (# carrying buckets)/ (orbit size under scaling). Estimate via dividing carrying by s/gcd
    return carrying, exc_ms_pairs

print(f"{'s':>5} {'p':>7} {'excess>0?':>10} {'#carrying-buckets':>18} {'/s (≈#classes)':>15}")
for v in [4,5,6,7]:
    s=2**v
    # find a prime with nonzero excess
    found=None
    for off in range(0,60*s):
        for m in (s+off, s-off):
            p=m*s+1
            if m>=2 and is_prime(p):
                cb,emp = classes(p,s)
                if cb>0: found=(p,cb,emp); break
        if found: break
    if found:
        p,cb,emp=found
        print(f"{s:>5} {p:>7} {'yes':>10} {cb:>18} {cb/s:>15.2f}")
    else:
        print(f"{s:>5} {'--':>7} {'none<60s':>10}")
