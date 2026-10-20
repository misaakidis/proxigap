"""T12_sample.py -- samples for T1 (height per degree) and T2 (coefficient spread) at N = 16 (exhaustive), 32, 64, 128, 256.
Saves T12_N{N}.npz: log2|N(D)|, v2(N(D)), L (log2|sigma_k|, k = 1,3,..,N/2-1), sumsq and maxabs of the power-basis coefficients.
Seeded (random.Random(20261020 + N)). Runtime: ~15-25 min in total (N = 256 dominates)."""
import sys, time, random, itertools, math
import numpy as np
import minor_core as M
sizes = {16: None, 32: 2000, 64: 2000, 128: 1000, 256: 500}
for N in [int(a) for a in sys.argv[1:]] or sizes:
    n = N // 2; t = N // 2 - 2; rng = random.Random(20261020 + N)
    sets = [list(T) for T in itertools.combinations(range(N), t)] if sizes[N] is None else [M.random_T(N, t, rng) for _ in range(sizes[N])]
    t0 = time.time(); rows = []; zeros = 0; refined = 0
    logN = []; V2 = []; Ls = []; SS = []; MX = []
    for i, T in enumerate(sets):
        c = M.minor(N, T)
        if not any(c): zeros += 1; continue
        nm = M.norm(c); lg = M.log2abs_int(nm)
        L = M.embeddings_log2(c, N, lg)
        logN.append(lg); V2.append(M.v2(nm)); Ls.append(L)
        SS.append(float(sum(x * x for x in c))); MX.append(max(abs(x) for x in c))
        if (i + 1) % 200 == 0: print(f"N={N}: {i+1}/{len(sets)} {time.time()-t0:.0f}s", flush=True)
    np.savez(f"T12_N{N}.npz", logN=np.array(logN), v2=np.array(V2), L=np.array(Ls), sumsq=np.array(SS),
             maxabs_bits=np.array([m.bit_length() for m in MX]), maxabs=np.array([float(m) for m in MX]),
             zeros=zeros, nsets=len(sets))
    print(f"N={N}: done, {len(sets)} sets, {zeros} exact zeros, {time.time()-t0:.0f}s", flush=True)
