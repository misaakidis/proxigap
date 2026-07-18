"""Verify A2.a (Nt_attack.md): for t > m2, no t-set T admits >1 challenge γ
with some codeword agreeing on all of T with f1+γ f2.
Equivalently |{γ}| ∈ {0,1} (never q), since the syndrome pencil is affine in γ.
"""
import itertools
import random

random.seed(0)
p, n, k = 17, 8, 2
# mu_8 in F_17
g = 2  # generator of μ_8 ⊂ F_17^×
X = [pow(g, i, p) for i in range(n)]
assert len(set(X)) == n and all(pow(x, n, p) == 1 for x in X)

CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x) % p for x in X))

def agr_set(w1, w2):
    return frozenset(i for i in range(n) if w1[i] == w2[i])

def m2_of(f2):
    return max(len(agr_set(cw, f2)) for cw in CW)

def gammas_for_T(f1, f2, T):
    """Challenges γ where some c agrees with f1+γ f2 on all of T."""
    found = []
    for gam in range(p):
        gw = [(f1[i] + gam * f2[i]) % p for i in range(n)]
        for cw in CW:
            if all(cw[i] == gw[i] for i in T):
                found.append(gam)
                break
    return found

def check_line(tag, f1, f2):
    m2 = m2_of(f2)
    e2 = m2 - k
    bad = []
    for t in range(m2 + 1, n + 1):
        for T in itertools.combinations(range(n), t):
            gs = gammas_for_T(f1, f2, T)
            # A2.a: cannot be all γ; with affine pencil, |gs| ∈ {0,1,p}
            if len(gs) > 1:
                bad.append((t, T, gs))
    print(f"{tag}: e2={e2} m2={m2} bad={len(bad)}")
    if bad:
        print("  first bad:", bad[0][0], "n_gamma=", len(bad[0][2]))
    return len(bad) == 0

def rw():
    return [random.randrange(p) for _ in range(n)]

ok = True
print("=== random lines ===")
for i in range(5):
    ok &= check_line(f"rand.{i}", rw(), rw())

print("=== planted e2 (codeword + 2 errors) ===")
for i in range(5):
    u = list(CW[random.randrange(len(CW))])
    f2 = u[:]
    for j in random.sample(range(n), 2):
        f2[j] = (f2[j] + random.randrange(1, p)) % p
    ok &= check_line(f"plant.{i}", rw(), f2)

print("=== pure codeword f2 (max e2) ===")
for i in range(3):
    f2 = list(CW[random.randrange(len(CW))])
    ok &= check_line(f"code.{i}", rw(), f2)

print("ALL A2.a CHECKS PASS" if ok else "A2.a FAILED")
raise SystemExit(0 if ok else 1)
