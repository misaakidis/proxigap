"""R16 -- is band-killing visible archimedeanly?  Spectral GM/QM of killers vs random pairs.

GM := (prod_{m odd} |c(zeta^m)|)^{1/phi(n)} = |N(x_1)|^{1/phi(n)};  QM := sqrt(sum/phi(n)).
R15 closes iff GM < p^{(q/2)/phi(n)} = 2 at the prize.  Generic GM/QM -> e^{-gamma/2}.
"""
import json, math, cmath, random, statistics as st, collections

GAMMA = 0.5772156649015329

def spectrum(n, A, B):
    c = [0]*n
    for a in A: c[a] += 1
    for b in B: c[b] -= 1
    return [abs(sum(c[i]*cmath.exp(2j*cmath.pi*i*m/n) for i in range(n))) for m in range(1, n, 2)]

def gm_qm(v):
    gm = math.exp(sum(math.log(x) for x in v)/len(v))
    qm = math.sqrt(sum(x*x for x in v)/len(v))
    return gm, qm

def killers_vs_random(path='experiments/results_pairsep_sweep.json', draws=200, seed=11):
    d = json.load(open(path)); rng = random.Random(seed)
    by = collections.defaultdict(list)
    for r in d:
        if r.get('extra_primes'): by[(r['cell'], r['n'], r['q'], len(r['A']))].append(r)
    print(" cell        n   q  t | killers GM/QM | random GM/QM | killer/random | #killers")
    for (cell, n, q, t), rows in sorted(by.items()):
        kr = [gm_qm(spectrum(n, r['A'], r['B'])) for r in rows[:80]]
        kg = [g/Q for g, Q in kr]
        rg = []
        for _ in range(draws):
            A = rng.sample(range(n), t); B = rng.sample([i for i in range(n) if i not in A], t)
            g, Q = gm_qm(spectrum(n, A, B)); rg.append(g/Q)
        print(" %-11s %3d %3d %2d |    %.4f     |    %.4f    |    %.3f      | %3d"
              % (cell, n, q, t, st.mean(kg), st.mean(rg), st.mean(kg)/st.mean(rg), len(rows)))

def baseline(seed=3):
    rng = random.Random(seed)
    print(" random disjoint pairs, t = n/8 :  GM/QM  ->  e^{-gamma/2} = %.5f" % math.exp(-GAMMA/2))
    for n in [32, 64, 128, 256, 512]:
        t = n//8
        rs = []
        for _ in range(60 if n <= 256 else 20):
            A = rng.sample(range(n), t); B = rng.sample([i for i in range(n) if i not in A], t)
            g, Q = gm_qm(spectrum(n, A, B)); rs.append(g/Q)
        print("   n=%4d t=%3d : GM/QM = %.5f" % (n, t, st.mean(rs)))

def deficit(t=262128):
    qm = 1 + 0.5*math.log2(t); gm = qm + math.log2(math.exp(-GAMMA/2))
    print(" prize deficit bookkeeping (t* = %d):" % t)
    print("   AM-GM/Parseval bound  1 + 0.5 log2 t = %.4f" % qm)
    print("   true GM (e^{-gamma/2} correction)    = %.4f" % gm)
    print("   SLACK = gamma/(2 ln 2)               = %.4f  (%.1f%% of the deficit)" % (qm-gm, 100*(qm-gm)/qm))
    print("   required                             = 1")

def relative_norm_ratio(t=262128, k=1):
    """ratio = 1 + 0.5 log2 t + 0.5 log2 k -- relative norms strictly lose."""
    return 1 + 0.5*math.log2(t) + 0.5*math.log2(k)

if __name__ == '__main__':
    print("=== angle 4: killers vs random ===");  killers_vs_random(); print()
    print("=== baseline ===");                    baseline();          print()
    print("=== angle 3/4: deficit ===");          deficit();           print()
    print("=== angle 2: relative norms (index k) ===")
    for k in [1,2,4,16,256]:
        print("   k=%3d : ratio = %.4f" % (k, relative_norm_ratio(k=k)))
