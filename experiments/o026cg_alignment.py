"""O026 §97 — the energy constant is rigid at 12; the pointwise (one-dilation) form is the alignment conjecture.

(a) Rigidity [P, asserted]: the relaxed profile |f_c| = |p2(c)| = |p3(c)| = sqrt(n) at every odd c satisfies the
    pointwise triangle inequality |f|^3 <= 3|f||p2| + 2|p3| iff n <= 12.  Every summed argument that uses only the
    pointwise inequality and the three Parseval sums admits this profile, so no weighting can beat n = 12.
(b) Alignment conjecture [M]: for every pair-free T in Z/2h, h = 2^m, |T| >= 6, some odd c has
    |f_c|^3 > 3|f_c||f_{2c}| + 2|f_{3c}|.  Exhaustive at h = 8 (n = 6..8) and h = 16 (n = 6, 7); sampled at h = 32, 64.
    For n >= 13 it is a theorem (it is the mass bound read pointwise).
(c) The extremal set: {3,5,8,16,26,30} on the 32-gon has margin 0.734 (at c = 7), the least found at any h.
"""
import numpy as np, itertools, math, sys
rng = np.random.default_rng(2026)

def check(h, n, sets):
    N = 2*h; cs = np.arange(1, N, 2); w = np.exp(2j*np.pi/N)
    Z1 = w**np.outer(np.arange(N), cs); Z2 = w**np.outer((2*np.arange(N)) % N, cs); Z3 = w**np.outer((3*np.arange(N)) % N, cs)
    worst = (1e9, None); feasible = 0; total = 0
    for chunk in sets:
        X = np.zeros((len(chunk), N)); np.put_along_axis(X, chunk, 1.0, axis=1)
        af, a2, a3 = abs(X@Z1), abs(X@Z2), abs(X@Z3)
        marg = (af**3 - 3*af*a2 - 2*a3).max(1)
        feasible += int((marg <= 1e-9).sum()); total += len(chunk)
        i = marg.argmin()
        if marg[i] < worst[0]: worst = (float(marg[i]), tuple(sorted(int(x) for x in chunk[i])))
    return total, feasible, worst

def exhaustive(h, n, B=20000):
    buf = []
    for S in itertools.combinations(range(h), n):
        for eps in itertools.product((0, 1), repeat=n):
            buf.append([s + h*e for s, e in zip(S, eps)])
            if len(buf) == B: yield np.array(buf); buf = []
    if buf: yield np.array(buf)

def sampled(h, n, total, B=20000):
    for _ in range(total // B):
        S = np.array([rng.choice(h, n, replace=False) for _ in range(B)])
        yield S + h*rng.integers(0, 2, size=(B, n))

# (a) rigidity
for n in range(3, 20):
    ok = n**1.5 <= 3*n + 2*math.sqrt(n)
    assert ok == (n <= 12), n
print("(a) the flat aligned profile satisfies the pointwise inequality exactly for n <= 12: rigid [P]")

# (b) alignment conjecture
glob = (1e9, None)
for h, ns, mode in ((8, (6, 7, 8), 'ex'), (16, (6, 7), 'ex'), (32, (8, 9, 10, 11, 12), 'sm'), (64, (6, 8, 10, 12), 'sm')):
    for n in ns:
        gen = exhaustive(h, n) if mode == 'ex' else sampled(h, n, 100000)
        total, feasible, worst = check(h, n, gen)
        print(f"(b) h={h} n={n} {mode}: {total} sets, pointwise-feasible {feasible}, least margin {worst[0]:.3f} at {worst[1]}")
        assert feasible == 0
        if worst[0] < glob[0]: glob = worst
# (c) extremal set
N = 32; T = np.array([3, 5, 8, 16, 26, 30]); w = np.exp(2j*np.pi/N)
m = max(abs((w**(c*T)).sum())**3 - 3*abs((w**(c*T)).sum())*abs((w**(2*c*T % N)).sum()) - 2*abs((w**(3*c*T % N)).sum()) for c in range(1, N, 2))
assert abs(m - 0.734) < 1e-2 and abs(glob[0] - m) < 1e-6, (m, glob)
print(f"(c) extremal margin {m:.3f} on the 32-gon at {tuple(T)}; least over all runs {glob[0]:.3f} at {glob[1]}")

# (d) correction: exactly flat pair-free sets (D(k) = D(k+h) for all k != 0 mod h) exist for n = 2, 3, 7; none for n = 4, 5, 6, 8 at h <= 16
def flat(T, h):
    N = 2*h; D = [0]*N
    for a in T:
        for b in T:
            if a != b: D[(a-b) % N] += 1
    return all(D[k] == D[(k+h) % N] for k in range(1, h))
for h in (8, 16):
    have = {n: any(flat([s + h*e for s, e in zip(S, eps)], h) for S in itertools.combinations(range(h), n) for eps in itertools.product((0, 1), repeat=n)) for n in range(2, 9)}
    assert have == {2: True, 3: True, 4: False, 5: False, 6: False, 7: True, 8: False}, have
print("(d) flat pair-free sets exist exactly for n = 2, 3, 7 among n <= 8 at h = 8, 16; none at the surviving mass 6 [finite]")
print("OK")
