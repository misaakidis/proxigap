r"""What the fold does to sets and cosets, and where the butterfly inequality breaks.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 96.
A ball x mu_M folds to the ball x^2 mu_{M/2}; an antipodal pair folds to a point; a point folds to a point - but two pair-free points that are QUARTER-TURN partners (x, +-i x)
fold to an ANTIPODAL PAIR: the fold can create pairs.  T stays a set of |T| points through j folds iff it has at most one point in every coset of mu_{2^j}.
  G1  fold profile (|T|, |T^2|, |T^4|, ...) against the number of points per coset, on random sets            (exact bookkeeping)
  G2  n = 64, nodes T = S u U with |U| = 2, |S| = 8: the excess D(T) - [D(S) + D(U) + |S||U|] against q(S) = number of quarter-turn pairs in S (pairs that the next fold turns into antipodal pairs)"""
import sys, random, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006bp_bf_refuted import D
n = 64; h = 32
def qpairs(S, n):
    """pairs {x, y} in S with y = +- i x, i.e. exponents differing by n/4 mod n/2"""
    return sum(1 for a, b in itertools.combinations(S, 2) if (a - b) % (n // 2) == n // 4)
if __name__ == "__main__":
    rng = random.Random(5)
    # G1
    ok = True
    for _ in range(2000):
        T = rng.sample(range(n), rng.randrange(1, 20)); cur = set(T); mod = n; j = 0
        while mod > 1:
            j += 1; mod //= 2; cur = {e % mod for e in cur}                          # exponents of T^(2^j) live mod n / 2^j
            ok &= (len(cur) == len(T)) == all(sum(1 for e in T if e % mod == r) <= 1 for r in range(mod))
    print(f"G1  PASS {ok}: T survives j folds as a set of |T| points  <=>  at most one point of T in every coset of mu_(2^j)")
    # G2
    res = collections.defaultdict(list)
    for q_target in (0, 1, 2, 3):
        tries = 0
        while len(res[q_target]) < 250 and tries < 200000:
            tries += 1
            S = [2 * (a + 16 * rng.randrange(2)) for a in rng.sample(range(16), 8)]
            if qpairs(S, n) != q_target: continue
            U = [2 * (a + 16 * rng.randrange(2)) + 1 for a in rng.sample(range(16), 2)]
            res[q_target].append(D(n, S + U) - (D(n, S) + D(n, U) + 16))
    print("G2  n = 64, |S| = 8, |U| = 2:  quarter-turn pairs in S -> (nodes, violations of (BF), max excess, mean excess)")
    for q in sorted(res):
        v = res[q]; print(f"       q = {q}: {len(v):4d} nodes, {sum(1 for x in v if x > 0):3d} violations, max {max(v):4d}, mean {sum(v) / len(v):7.2f}")
