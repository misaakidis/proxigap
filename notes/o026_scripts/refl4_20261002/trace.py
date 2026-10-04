# The trace of the horizon value: Tr_{L/Q}(Z) = N z_0 = (N/2) sum_r D_r = (N/2) sum_{e>0} g_e (-1)^floor(e/n)  (N = n/8),
# the alternating band sum of the certificate's coefficients (bands of length n).  Tr(Z) != 0 is sufficient for (Core_2).
# Sample random admissible configurations at horizons 64, 128, 256 (and all n_1 = 7 at 32) and count how often the trace vanishes.
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build
from periods import integer_part, v2

def trace_data(ks, n):
    Q1, Q2, G = build(ks)
    f = integer_part(G)
    band = sum(c * (1 if (e // n) % 2 == 0 else -1) for e, c in f.items() if e > 0)
    return band                                   # = sum_r D_r = 2 z_0 ;  Tr(Z) = (n/16) * band

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for n, n1, M in [(32, 7, 'all'), (64, 7, 150), (64, 9, 60), (128, 7, 60), (128, 9, 30), (256, 7, 20)]:
        labels = [1 + 4 * j for j in range(n // 4)]
        zeros = 0; total = 0; vals = []; t0 = time.time()
        if M == 'all':
            import itertools
            cfgs = [list(c) for c in itertools.combinations(labels, n1)]
            # one lift each (balanced reps), plus all lifts for the first
            cfgs = [[((k + n) % (2 * n)) - n for k in c] for c in cfgs]
        else:
            cfgs = []
            for _ in range(M):
                cfgs.append(sorted(((l + n * rng.randint(0, 1) + n) % (2 * n)) - n for l in rng.sample(labels, n1)))
        for ks in cfgs:
            b = trace_data(ks, n); total += 1; vals.append(b)
            if b == 0: zeros += 1; print("   TRACE ZERO:", n, ks, flush=True)
        v2s = [v2(abs(b)) if b else None for b in vals]
        print(f"n={n} n1={n1}: {total} configurations, trace zero in {zeros}; |band| min {min(abs(b) for b in vals)} max {max(abs(b) for b in vals)}; "
              f"v2(band) distribution {sorted(set(v2s))} ; sample {vals[:6]} ({time.time()-t0:.0f}s)", flush=True)
