"""The ladder list <-> mca, followed in both directions on the adjacent-monomial line (n = 32, split p, one sheet).
UP   (add a point):  (T, gamma) pierces at rung a  <=>  L_T(X) (X - x) has a window of a zero coefficients, x = -e_k/e_{k-1} the PHANTOM point:
                     the a dangerous points x*_k(T), k = j0 .. j0+a-1, coincide.  If the phantom lands on mu_n \\ T, then T u {x} is a (t+1)-set
                     with a window of a vanishing records: a LIST-level event one dimension up.
DOWN (delete a point): every (t+1)-set U with a vanishing window gives t+1 certificates (U \\ x, phantom x), one per deleted point.
Checked: the two counts agree exactly; phantoms are uniform on F_p (landing rate n/p); the reflection discount reappears at a = 3
(two conditions -> one) for mirror-symmetric T on the centred window, and not off-centre."""
import itertools, sys, collections
n = 32; h = 16
def setup(p):
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p); return [pow(w, i, p) for i in range(n)]
def esym(T, X, p, t):
    e = [1] + [0] * t
    for i in T:
        x = X[i]
        for k in range(t, 0, -1): e[k] = (e[k] + x * e[k - 1]) % p
    return e
def is_mirror(T):
    S = set(T); return any({(c - x) % n for x in T} == S for c in range(n))
def run(p, t, a, j0, pair_free=True):
    X = setup(p); inv = {X[i]: i for i in range(n)}
    cert = collections.Counter(); land = 0; up = set()
    tot = collections.Counter()
    for T in itertools.combinations(range(n), t):
        if pair_free and any((x + h) % n in T for x in T): continue
        m = is_mirror(T); tot[m] += 1
        e = esym(T, X, p, t)
        if any(e[k] == 0 for k in range(j0 - 1, j0 + a)): continue
        xs = {(-e[k] * pow(e[k - 1], p - 2, p)) % p for k in range(j0, j0 + a)}
        if len(xs) == 1:
            x = xs.pop(); cert[m] += 1
            if x in inv and inv[x] not in T: land += 1; up.add((tuple(sorted(T + (inv[x],))), inv[x]))
    # DOWN: (t+1)-sets with the window vanishing, each deleted point gives a certificate whose phantom is that point
    down = set()
    for U in itertools.combinations(range(n), t + 1):
        e = esym(U, X, p, t + 1)
        if all(e[k] == 0 for k in range(j0, j0 + a)):
            for x in U:
                T = tuple(y for y in U if y != x)
                if pair_free and any((y + h) % n in T for y in T): continue
                eT = esym(T, X, p, t)
                if any(eT[k] == 0 for k in range(j0 - 1, j0 + a)): continue
                down.add((U, x))
    assert up == down, "ladder"
    c = sum(cert.values()); N = sum(tot.values())
    print(f"p={p} t={t} a={a} window {j0}..{j0+a-1} (centred: {2*j0 + a - 1 == t + 1}):  certificates {c} (guess N/p^(a-1) = {N / p**(a-1):.1f});"
          f" mirror-symmetric T: {cert[True]} of {tot[True]} (1/p^(a-1): {tot[True]/p**(a-1):.2f}; discounted 1/p^((a-1)/2): {tot[True]/p**((a-1)/2):.1f});"
          f" phantom on the polygon: {land} (guess c*(n-t)/p = {c*(n-t)/p:.1f});  UP = DOWN: {len(up)} pairs  PASS")
if __name__ == "__main__":
    run(97, 5, 2, 2); run(97, 5, 3, 2); run(97, 5, 3, 1)
    run(97, 6, 2, 3); run(193, 5, 3, 2); run(193, 5, 3, 1)
