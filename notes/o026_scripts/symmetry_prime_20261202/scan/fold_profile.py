"""Per-line fold profile on RS[mu_16,8], a=3, t=5: decompose every bad (support, challenge) into its antipodal-pair bulk
(level N/2) and its pair-free defect S. Report per line: #bad challenges, #active defects, max challenges per defect."""
import sys, random, numpy as np
sys.path.insert(0, "/home/marios/source/proxigap/experiments")
import dyadic_line_residual_search as S
S.N = 16; N = 16
def profile(K, Ts, u, v, p):
    idx, z = S.bad(K, u, v, p)
    per = {}
    for n, zz in zip(idx, z):
        T = set(Ts[n]); pairs = {x for x in T if (x + N // 2) % N in T}
        d = frozenset(T - pairs)
        per.setdefault(d, set()).add(int(zz))
    chal = set(int(x) for x in z)
    sizes = sorted((len(v_) for v_ in per.values()), reverse=True)
    return len(chal), len(per), sizes[:3], {len(d) for d in per}
for p in (97, 1009, 12289):
    random.seed(p)
    D, t, Ts, K, free = S.setup(16, 8, 3, p); fidx = np.where(free)[0]
    rows = []
    for _ in range(300):
        pairs = [(int(random.choice(fidx)), random.randrange(p)) for _ in range(5)]
        L = S.line_through(K, pairs, p, D)
        if L is None: continue
        rows.append(profile(K, Ts, *L, p))
    # structured line: pull-back u = delta_7, w = delta_15 style (two spikes), as in lane L
    u = np.zeros(D, dtype=np.int64); v = np.zeros(D, dtype=np.int64); u[6] = 1; v[7] = 1
    sp = profile(K, Ts, u, v, p)
    ch = [r[0] for r in rows]; ad = [r[1] for r in rows]
    print(f"p={p}: random forced lines: challenges mean {np.mean(ch):.2f} max {max(ch)}; active defects mean {np.mean(ad):.2f} max {max(ad)}; "
          f"max per-defect {max(r[2][0] for r in rows if r[2])}")
    print(f"        two-spike line (syndrome e7, e8): challenges {sp[0]}, active defects {sp[1]}, top per-defect {sp[2]}, defect sizes {sorted(sp[3])}")
