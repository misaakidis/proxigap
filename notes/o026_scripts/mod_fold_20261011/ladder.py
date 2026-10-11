import sys, random, itertools
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kj_rotation_pencil import energy
v2 = lambda x: (x & -x).bit_length() - 1
n = int(sys.argv[1]); C = Cyc(n); N2 = 2 * n; M = n.bit_length() - 1
rng = random.Random(int(sys.argv[2]))
def eta(k): return C.add(C.mono(k), C.mono(-k))
# identity checks: pair split formula
for _ in range(20):
    ka, kb = rng.sample(range(1, N2, 4), 2)
    # centre and half-angle at level 4n: use exponents of zeta_2n: phi = (ka+kb)/2, alpha = (kb-ka)/2 (both integers since ka = kb mod 4)
    c, a = (ka + kb) // 2, (kb - ka) // 2
    Cc, ca, c2a = eta(c), eta(a), eta(2 * a)
    e1 = C.add(eta(ka), eta(kb)); e2 = C.mul(eta(ka), eta(kb))
    assert e1 == C.mul(Cc, ca) and e2 == C.add(C.sub(C.mul(Cc, Cc), C.scal(2, C.mono(0))), c2a)
    assert C.val(ca) == 2 ** v2((kb - ka) % N2) or (kb - ka) % N2 == n
    assert C.val(Cc) == 2
print('pair split: e1 = C * 2cos(alpha), e2 = C^2 - 2 + 2cos(2 alpha); v(2cos alpha) = pair energy, v(C) = 2')
# binary ladder: centre y (chiral), rest r (5 chiral points), split delta = n/2^(j-1)
for trial in range(int(sys.argv[3])):
    while True:
        ky = rng.randrange(1, N2, 4); rest = rng.sample(range(1, N2, 4), 5)
        cls = [k % n for k in rest]
        if len(set(cls)) == 5 and ky % n not in cls: break
    Gr = C.val(C.G(rest)); Er = min(energy(S, n) for S in itertools.combinations(rest, 5))
    row = []
    for j in range(1, M - 1):
        d = n >> (j - 1)                 # split = d clicks, half-angle d/2 clicks
        if (d // 2) % 4: break
        pts = [(ky - d // 2) % N2, (ky + d // 2) % N2]
        if len({p % n for p in pts + rest}) < 7:
            row.append((j, 'clash')); continue
        ks = pts + rest
        vG = C.val(C.G(ks)); E = min(energy(S, n) for S in itertools.combinations(ks, 5))
        row.append((j, vG, vG - (28 + n + E) if vG is not None else None))
    print('y', ky, 'rest', rest, 'v(G5(rest))', Gr, 'floor5', 20 + n + Er, '| (j, v(G), excess):', row, flush=True)
