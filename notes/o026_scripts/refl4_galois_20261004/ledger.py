# Exact norm N_{L/Q}(Z) of the certificate value Z = G''(zeta)/(-2 sin(2 pi/n)) in the horizon field L = Q(cos 4pi/n), from the reduced
# imbalance vector D (G''(zeta) = i sum_r D_r zeta^r), for every orbit of a census file; factor the odd part: the ledger of accident primes.
import json, sys, time
from multiprocessing import Pool
import mpmath as mp
from sympy import factorint
fn, n0, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
mp.mp.dps = 80
H = set()
for s_ in (1, -1):
    for t_ in range(4): H.add((s_ * pow(1 + n0 // 2, t_, 2 * n0)) % (2 * n0))
reps = []; covered = set()
for j in range(1, 2 * n0, 2):
    if j in covered: continue
    reps.append(j); covered |= {(j * h) % (2 * n0) for h in H}
assert len(reps) == n0 // 8, (reps, len(H))
zeta = [mp.exp(mp.mpc(0, 1) * mp.pi * r / n0) for r in range(2 * n0)]
def norm_of(D):
    N = mp.mpf(1)
    for j in reps:
        s = mp.mpc(0)
        for r, d in enumerate(D):
            if d: s += d * zeta[(j * r) % (2 * n0)]
        Zj = s / (2j * mp.sin(2 * mp.pi * j / n0))
        assert abs(mp.im(Zj)) < mp.mpf(10) ** -40, Zj
        N *= mp.re(Zj)
    Ni = int(mp.nint(N)); assert abs(N - Ni) < mp.mpf(10) ** -25, (N, Ni)
    return Ni
def work(line):
    r = json.loads(line); N = norm_of(r['D'])
    if N == 0: return dict(ks=r['ks'], w0=r['w0'], steep=r['steep'], N=0)
    v2 = (abs(N) & -abs(N)).bit_length() - 1; odd = abs(N) >> v2
    fac = {int(p): int(e) for p, e in factorint(odd).items()}
    return dict(ks=r['ks'], w0=r['w0'], steep=r['steep'], d=r['d'], v2=v2, odd=odd, fac=fac, sign=1 if N > 0 else -1)
if __name__ == "__main__":
    t0 = time.time(); lines = open(fn).read().splitlines()
    with Pool(8) as pool, open(out, 'w') as fh:
        for i, res in enumerate(pool.imap(work, lines, chunksize=8)):
            fh.write(json.dumps(res) + "\n")
            if i % 5000 == 0: print(f"  {i} {time.time()-t0:.0f}s", flush=True)
    print(f"done {len(lines)} orbits {time.time()-t0:.0f}s", flush=True)
