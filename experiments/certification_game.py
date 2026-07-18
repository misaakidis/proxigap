"""Certification-game probe (bridging_lemma.md, post-B10 certification form).

mcaBadFrac is translation-invariant (B10): the true bad fraction of a line
is a coset-pair property.  What varies across translates (f1-w, f2-v) is
whether the class-bound machinery CERTIFIES it: cluster count Nt (sporadic)
+ persistent count Lp.  Question: does every coset pair admit a translate
where (Nt + Lp) is small enough to certify the true |bad set|?

Setting: RS[F_17, mu_8, 3], a0 = 5 (delta = 3/8), t = 3.
  cluster class: {c : exists gamma, spor_gamma(c) >= t+1 = 4}
  persistent class: {c : P(c) >= a0 - t = 2}, P(c) = agr with f1 on Z(f2)
Certification succeeds at a translate if Nt + Lp <= (true |bad set|) i.e.
the machinery's bound (Nt*floor(n/(t+1)) + n*Lp + 1)/q does not exceed the
trivial 1 (always) AND, more meaningfully, if Nt + Lp is O(bad set), not
O(q).

PREDICTIONS (pre-registered; genuinely uncertain):
 P1 near-codeword generator (f2 = v0 + 2 errors): the LEADER translate
    (f2 - v0, small support, large Z) has huge persistent count Lp ~ q
    (aligned blowup) -> does NOT certify; but a GENERIC translate
    (f2 - random codeword, Z ~ empty) has Nt at the annealed scale and
    Lp = 0 -> certifies.  So min over translates is small.
 P2 the true bad set is itself small (<= a few challenges) for these
    non-adversarial lines - certification is about matching it.
 P3 report whether ANY sampled line has min-over-translates cost that
    stays large (would be a candidate uncertifiable coset pair).
"""
import itertools
import random
random.seed(71)

p, n, k, a0, t = 17, 8, 3, 5, 3
g = 3
xi = pow(g, (p - 1) // n, p)
X = [pow(xi, i, p) for i in range(n)]
CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x + c[2] * x * x) % p for x in X))

def agr(w1, w2):
    return sum(1 for i in range(n) if w1[i] == w2[i])

def component_agrees(word, S):
    return any(all(cw[i] == word[i] for i in S) for cw in CW)

def bad_set(f1, f2):
    B = set()
    for gam in range(p):
        cw_line = [(f1[i] + gam * f2[i]) % p for i in range(n)]
        for c in CW:
            S = frozenset(i for i in range(n) if c[i] == cw_line[i])
            if len(S) >= a0 and not (component_agrees(f1, S)
                                     and component_agrees(f2, S)):
                B.add(gam)
                break
    return B

def zero_set(f2):
    return [i for i in range(n) if f2[i] == 0]

def cluster_count(f1, f2):
    Z = set(zero_set(f2))
    cnt = 0
    for c in CW:
        for gam in range(p):
            spor = sum(1 for i in range(n)
                       if i not in Z and c[i] == (f1[i] + gam * f2[i]) % p)
            if spor >= t + 1:
                cnt += 1
                break
    return cnt

def persistent_count(f1, f2):
    Z = zero_set(f2)
    return sum(1 for c in CW
               if sum(1 for i in Z if c[i] == f1[i]) >= a0 - t)

def sub(f, v):
    return [(f[i] - v[i]) % p for i in range(n)]

def min_cost_over_translates(f1, f2, samples=40):
    # leader-ish: translate f2 by its nearest codeword (max agreement)
    v_lead = max(CW, key=lambda c: agr(c, f2))
    cands = [(list(CW[0]), list(v_lead))]                       # large-Z end
    cands.append(([0] * n, [0] * n))                            # identity
    for _ in range(samples):                                    # generic
        cands.append((list(random.choice(CW)), list(random.choice(CW))))
    best = None
    for w, v in cands:
        f1t, f2t = sub(f1, w), sub(f2, v)
        cost = cluster_count(f1t, f2t) + persistent_count(f1t, f2t)
        if best is None or cost < best[0]:
            best = (cost, len(zero_set(f2t)))
    return best

def trial(tag, f1, f2):
    B = bad_set(f1, f2)
    N0, L0 = cluster_count(f1, f2), persistent_count(f1, f2)
    mincost, zbest = min_cost_over_translates(f1, f2)
    print(f"{tag}: |bad|={len(B)}  identity(Nt+Lp)={N0+L0}  "
          f"min-over-translates={mincost} (|Z|={zbest})")
    return len(B), mincost

# near-codeword generator lines
worst = 0
for i in range(4):
    v0 = list(CW[random.randrange(len(CW))])
    f2 = v0[:]
    for j in random.sample(range(n), 2):
        f2[j] = (f2[j] + random.randrange(1, p)) % p
    f1 = [random.randrange(p) for _ in range(n)]
    b, mc = trial(f"near-code.{i}", f1, f2)
    worst = max(worst, mc)
# random lines
for i in range(4):
    f1 = [random.randrange(p) for _ in range(n)]
    f2 = [random.randrange(p) for _ in range(n)]
    b, mc = trial(f"random.{i}", f1, f2)
    worst = max(worst, mc)

print(f"\nworst min-over-translates cost across all lines: {worst}")
print("(small => every sampled coset pair had a certifying translate)")
