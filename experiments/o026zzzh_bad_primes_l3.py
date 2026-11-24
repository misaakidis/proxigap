"""Bad primes at fibre size 3 are predicted by minor norms: second confirmed prediction.

Three disjoint 3-subsets of mu_16 lie in one pencil iff the four 3x3 minors alpha_1..4 in Z[zeta_16] of their locator
matrix vanish. An accident at a split prime needs all four in one prime ideal, hence p | gcd_i N(alpha_i). The scratch
run notes/o026_scripts/foldkernel_20261123/badprimes/triple_norms.py (all 1 801 800 rotation-representative triples;
over an hour of wall time) finds 36 characteristic-0 rank-deficient triples, 30 candidate split primes dividing some gcd, and, by an
exact check over the 8 embeddings, the confirmed bad split primes {17, 97, 113, 193, 337, 353, 449}. For p >= 97 all
accident integers lie in Q(zeta_16) itself (top of the tower).

This harness checks the census side: the exhaustive pencil census (e = 3, t = 0, fibre size 3) has accidental pencils
exactly at {97, 113, 193, 337, 353, 449} among the 15 split primes tested below. 113 and 337 were predicted by the norm run
before being tested (§45 had found 97, 193, 353, 449).
Runtime: about a second.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'notes', 'o026_scripts', 'foldkernel_20261123', 'pencil'))
from pencils import run

ref = run(16, 3, 998244353)
assert ref == run(16, 3, 2013265921)
tested = (97, 113, 193, 241, 257, 337, 353, 401, 433, 449, 577, 641, 769, 1153, 65537)
bad = []
for p in tested:
    out = run(16, 3, p)
    if out[0] != ref[0]:
        bad.append(p)
assert bad == [97, 113, 193, 337, 353, 449], bad
print("fibre-size-3 accidental primes (census):", bad, "| predicted by minor norms: [17, 97, 113, 193, 337, 353, 449]")
print("all claims hold")
