"""ALGORITHM F, direct form -- no expansion, no cross-term subtlety.
A ternary relation of weight w at an admissible prime p >= 2^254 needs
    log2|N(D)| = sum_{j odd} log2|D(zeta_256^j)|  >=  254.
AM-GM ceiling: 64*log2(w)... precisely 128*log2(sqrt(w)) = 64 log2 w  -> 256 at w=16.
So: MAXIMISE log2|N| over ternary weight-w vectors of length 128.  If max < 254, the
weight-w band is empty for EVERY admissible prime -- p never enters.
"""
import numpy as np, math
rng = np.random.default_rng(20260818)
N = 256; H = 128

def logN(eps):                      # eps: int8 array length 128
    v = np.zeros(N); v[:H] = eps
    F = np.fft.fft(v)
    return float(np.sum(np.log2(np.abs(F[1::2]))))

def random_vec(w):
    e = np.zeros(H); idx = rng.choice(H, w, replace=False)
    e[idx] = rng.choice([-1.0,1.0], w); return e

def anneal(w, iters=200000, restarts=8):
    best = -1e9; bestv=None
    for r in range(restarts):
        e = random_vec(w); cur = logN(e)
        T0, T1 = 1.5, 0.02
        for it in range(iters):
            T = T0*(T1/T0)**(it/iters)
            e2 = e.copy()
            if rng.random() < 0.5:                       # flip a sign
                nz = np.nonzero(e2)[0]; k = rng.choice(nz); e2[k] = -e2[k]
            else:                                        # move a support point
                nz = np.nonzero(e2)[0]; z = np.nonzero(e2==0)[0]
                k = rng.choice(nz); j = rng.choice(z); e2[j] = e2[k]; e2[k] = 0.0
            new = logN(e2)
            if new > cur or rng.random() < math.exp((new-cur)/T):
                e, cur = e2, new
            if cur > best: best, bestv = cur, e.copy()
    return best, bestv

print("calibration (weight 16): AM-GM ceiling = 64*log2(16) = %.1f ; need >= 254" % (64*4))
samp = [logN(random_vec(16)) for _ in range(2000)]
print("  random ternary weight-16: mean log2|N| = %.1f, sd = %.1f, max of 2000 = %.1f"
      % (np.mean(samp), np.std(samp), np.max(samp)))
print()
for w in (16,18,20,24):
    ceil = 64*math.log2(w)
    b,v = anneal(w, iters=120000, restarts=6)
    print(f"w={w:>3}: AM-GM ceiling {ceil:7.2f} | best found {b:8.2f} | defect {ceil-b:6.2f} bits"
          f" | need 254 -> {'REACHABLE?' if b>=254 else 'SHORT by %.1f bits'%(254-b)}")
