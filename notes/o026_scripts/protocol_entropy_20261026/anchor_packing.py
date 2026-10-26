"""Weighted agreement-support packing and pinned-anchor tail bounds.

Companion to section 24 of RSB_SIMPLE_GLASSES_STARK_20261026.md.
Checks the horizon exhaustively over F_5 at n=4,k=2, including every
binary erasure mask; checks larger conditional states over F_17 exactly
for a deterministic sample. General claims rest on the written proofs.
Computes upward-rounded ideal interactive protocol certificates, not
Fiat-Shamir soundness or the prize threshold. Runtime: a few minutes.
No longer scratch computation is used.
"""

from itertools import combinations, product
from functools import lru_cache
from math import comb, log2

import numpy as np

from parametric_tail import ceil_div, transition_data


@lru_cache(maxsize=4)
def pinned_counts(m):
    """Certified cardinal-support bounds, indexed by intersection c and size b.

    Try selected pin sizes; no claim that these optimize the packing bound.
    Monotone envelopes below only tighten valid upper bounds.
    """
    binoms = [[comb(v,l) for l in range(v+1)] for v in range(m+1)]
    table = [[0]*(m+1) for _ in range(m+1)]
    for b in range(1,m+1):
        for c in range(b):
            base = b*b-c*m
            slope = m+c-2*b
            first = 0 if base > 0 else (-base)//slope+1
            candidates = {c+1}
            candidates.update(first+d for d in (0,1,2,4,8,16))
            best = binoms[m][b]
            for ell in candidates:
                if not 0 <= ell <= min(b,c+1):
                    continue
                if ell > c:
                    local = 1
                else:
                    d = base+ell*slope
                    if d <= 0:
                        continue
                    local = (m-ell)*(b-c)//d
                best = min(best, local*binoms[m][ell]//binoms[b][ell])
            table[c][b] = best
        # Smaller permitted intersections describe a subclass. A bound at
        # a larger c is therefore also valid at every smaller c.
        for c in range(b-2,-1,-1):
            table[c][b] = min(table[c][b],table[c+1][b])
    for c in range(m):
        # Supports of size >=b form a subclass of supports of size >=b-1.
        for b in range(c+2,m+1):
            table[c][b] = min(table[c][b],table[c][b-1])
    return table


def count_bound(n, ni, ki, a, j, q):
    """Integer upper bound on fresh challenges raising agreement to j/n."""
    assert 0 <= a < j <= n
    m, h = ni // 2, ki // 2
    cap = n // m
    whole, rem = divmod(j, cap)
    def choose(top, bottom):
        return comb(top, bottom) if 0 <= bottom <= top else 0
    denom = cap * choose(whole, h) + rem * choose(whole, h - 1)
    result = min(q, comb(m, h + 1))
    if denom:
        old = (h + 1) * comb(m, h + 1) * cap**2 // ((j-a) * denom)
        anchored = ((n-a) // (j-a)) * comb(m, h) * cap // denom
        result = min(result, old, anchored)
    if j*j > a*n:
        packed = n * (j-a) // (j*j-a*n)
        result = min(result, packed)
    return result


def bound_curve(n, k, q, t, precision=256, pin_initial=True):
    """Return upper bounds at every initial agreement, without a distance promise.

    The returned integer array is indexed by the number of agreeing entries;
    divide by scale for the upper bound. The field/domain hypotheses of the
    theorem must be checked by the caller; arbitrary integers q are not a
    field-construction certificate.
    """
    assert n & (n-1) == 0 and k & (k-1) == 0
    assert 2 <= k <= n//2 and q > 1 and t >= 1 and precision >= 1
    scale = 1 << precision
    values = [ceil_div(a**t * scale, n**t) for a in range(n+1)]
    rounds = []
    ni, ki = n, k
    while ki > 1:
        rounds.append((ni, ki))
        ni //= 2
        ki //= 2
    for ni, ki in reversed(rounds):
        # Precompute the two multiplicity numerators once per round.
        total, numerator, denom = transition_data(n, ni, ki)
        m, h = ni//2, ki//2
        anchor_numerator = comb(m, h) * (n//m)
        pins = pinned_counts(m) if pin_initial and ni == n else None
        increments = [0] + [values[j]-values[j-1] for j in range(1,n+1)]
        out = []
        for a in range(n+1):
            acc = 0
            for j in range(a+1,n+1):
                if not increments[j]:
                    continue
                count = min(q, total)
                if denom[j]:
                    count = min(count, numerator//((j-a)*denom[j]),
                                ((n-a)//(j-a))*anchor_numerator//denom[j])
                if j*j > a*n:
                    count = min(count, n*(j-a)//(j*j-a*n))
                if pins is not None:
                    # The initial query masses are exactly one per position;
                    # each antipodal pair consequently has mass 2/n.
                    c, b = a//2, (j+1)//2
                    count = min(count,pins[c][b])
                probability = ceil_div(count*scale, q)
                acc += increments[j]*probability
            out.append(min(scale, values[a]+ceil_div(acc,scale)))
        assert all(out[a] <= out[a+1] for a in range(n))
        values = out
    return values, scale


def bound(n, k, q, t, agreement, precision=256, pin_initial=True):
    assert 0 <= agreement <= n
    values, scale = bound_curve(n,k,q,t,precision,pin_initial)
    return values[agreement], scale


def distance_bound(n, k, q, t, distance, precision=256, pin_initial=True):
    """Uniform bound for all words at relative distance >=distance.

    Pass an exact rational distance, for example Fraction(497,1024).
    This is a parameter of the guarantee, not a claim about an AIR output.
    """
    from fractions import Fraction
    distance = Fraction(distance)
    assert 0 <= distance <= 1
    errors = ceil_div(distance.numerator*n,distance.denominator)
    return bound(n,k,q,t,n-errors,precision,pin_initial)


def check_states(q, n, k, root, exhaustive=False, cases=48):
    m, h = n//2, k//2
    x = [pow(root,j,q) for j in range(n)]
    y = x[:m]  # folded evaluation points are x_j^2
    y = [z*z % q for z in y]
    code = np.array(list(product(range(q), repeat=k)), dtype=np.int64)
    code = code @ np.array([[pow(z,j,q) for z in x] for j in range(k)]) % q
    fc = np.array(list(product(range(q), repeat=h)), dtype=np.int64)
    fc = fc @ np.array([[pow(z,j,q) for z in y] for j in range(h)]) % q
    rng = np.random.default_rng(24026)
    if exhaustive:
        states = ((np.array(v), np.array(mu), n)
                  for v in product(range(q), repeat=n)
                  for mu in product(range(2), repeat=n))
    else:
        states = ((rng.integers(0,q,size=n),
                   np.full(n,cap) if case == 0 else rng.integers(0,cap+1,size=n),
                   cap*n)
                  for cap in (1,4) for case in range(cases))
    inv2 = pow(2,-1,q)
    state_count = threshold_count = 0
    for v, mu, initial_n in states:
        w = mu[:m]+mu[m:]
        a = int(np.max((code==v) @ mu))
        e = (v[:m]+v[m:])*inv2 % q
        o = np.array([(int(v[j])-int(v[j+m]))*inv2*pow(x[j],-1,q)%q
                      for j in range(m)])
        supports = []
        scores = []
        for gamma in range(q):
            matches = fc == (e+gamma*o)%q
            idx = int(np.argmax(matches @ w))
            supports.append(matches[idx])
            scores.append(int(matches[idx] @ w))
        # Pair packing uses the original weighted agreement budget.
        for g in range(q):
            for g2 in range(g):
                assert int((supports[g] & supports[g2]) @ w) <= a
        # Pinning h anchors gives disjoint residual challenge classes.
        for B in combinations(range(m),h):
            inds = list(B)
            eb = next(p for p in fc if np.array_equal(p[inds],e[inds]))
            ob = next(p for p in fc if np.array_equal(p[inds],o[inds]))
            joint = (eb==e) & (ob==o)
            joint_mass = int(joint @ w)
            assert joint_mass <= a
            for j in range(a+1, initial_n+1):
                selected = sum(scores[g]>=j and all(supports[g][b] for b in B)
                               for g in range(q))
                assert selected <= (int(sum(w))-joint_mass)//(j-joint_mass)
        for j in range(a+1,initial_n+1):
            actual = sum(z>=j for z in scores)
            upper = count_bound(initial_n,n,k,a,j,q)
            assert actual <= upper, (q,n,k,v,mu,a,j,actual,upper)
            # Replicate each surviving path as a separate atom. This gives
            # an ordinary initial_n-point support family even after erasures.
            atom_pin = pinned_counts(initial_n)[a][j]
            assert actual <= atom_pin
            if initial_n == n and np.all(mu == 1):
                pinned = pinned_counts(m)[a//2][(j+1)//2]
                assert actual <= pinned
            threshold_count += 1
        state_count += 1
    print(f'F_{q}, n={n}, k={k}: {state_count} states, '
          f'{threshold_count} tail thresholds pass.', flush=True)


def run_examples():
    q = int('73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001',16)
    for n, k, ts in ((256,128,(132,133)), (512,256,(133,134)),
                     (1024,512,(189,190)), (2048,1024,(230,231))):
        agreement = k+n//64-1
        for t in ts:
            units, scale = bound(n,k,q,t,agreement)
            passed = units*(1<<128) <= scale
            assert passed == (t >= {256:133,512:134,1024:190,2048:231}[n])
            print(f'n={n}, k={k}, t={t}, agreement={agreement}/{n}: '
                  f'{-log2(units/scale):.6f} bits, pass128={passed}', flush=True)
    # A fixed high-entropy threshold: compare exact integer upper counts.
    total, numerator, denom = transition_data(1024,1024,512)
    old = min(total,numerator//((666-527)*denom[666]))
    pinned = pinned_counts(512)[263][333]
    assert old == 20976306960996538443544317182112309429821140499595379236506612843243870661135
    assert pinned == 11227529534508604129639450703608776423788514338486941971874587
    assert old > pinned*(1<<50)
    print(f'At agreement 666/1024: count bits {log2(old):.6f} -> '
          f'{log2(pinned):.6f}.',flush=True)


if __name__ == '__main__':
    check_states(5,4,2,2,exhaustive=True)
    check_states(17,8,4,9)
    run_examples()
