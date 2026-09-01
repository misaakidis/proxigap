"""
F002 -- THE FOLD AS ALIASING.

Filter-bank frame: the fold is a 2-channel perfect-reconstruction split
f -> (A,B); the protocol then projects 2->1 by keeping D_beta = A + beta*B.
Aliasing = that projection is many-to-one.  Question: what does aliasing
cost in DISTANCE?

  e = the error,  supp(e) subset mu_n.   pi(x) = x^2  is 2-to-1.
  A_e(y) = (e(x)+e(-x))/2 ,  B_e(y) = (e(x)-e(-x))/(2x) ,  y = x^2.
  folded error = A_e + beta*B_e.

  A1  support:  |pi(supp e)| / (n/2)  vs  |supp e| / n     -> can it shrink?
  A2  cancellation: at a folded position with BOTH preimages corrupted,
      how many beta kill it?
  A3  worst case over beta: how far below the generic folded distance can
      an adversary push by choosing beta?

Exact over F_p, p = 12289 (= 48*256 + 1), mu_256 < F_p^*.
"""
import random
random.seed(20260901)

P = 12289
N = 256
H = N // 2


def root_of_unity(p, order):
    for g in range(2, p):
        c = pow(g, (p - 1) // order, p)
        if pow(c, order // 2, p) != 1:
            return c
    raise RuntimeError


W = root_of_unity(P, N)
XS = [pow(W, j, P) for j in range(N)]
INV2 = pow(2, P - 2, P)


def polyphase(f):
    """f on mu_N  ->  (A, B) on mu_{N/2}."""
    A = [((f[j] + f[j + H]) * INV2) % P for j in range(H)]
    B = [((f[j] - f[j + H]) * INV2 % P) * pow(XS[j], P - 2, P) % P
         for j in range(H)]
    return A, B


def wt(v):
    return sum(1 for a in v if a % P)


def random_error(delta):
    m = int(delta * N)
    S = random.sample(range(N), m)
    e = [0] * N
    for i in S:
        e[i] = random.randrange(1, P)
    return e, set(S)


if __name__ == "__main__":
    print("=" * 74)
    print("A1  DOES FOLDING SHRINK RELATIVE DISTANCE?   (support only)")
    print("    pi(x)=x^2 is 2-to-1; antipodal error pairs collide.")
    print()
    print("    delta   |supp e|/n   |pi(supp e)|/(n/2)   min over 400 trials   2d-d^2")
    for delta in (0.05, 0.10, 0.20, 0.30, 0.50):
        vals = []
        for _ in range(400):
            _, S = random_error(delta)
            folded = {j % H for j in S}
            vals.append(len(folded) / H)
        m = int(delta * N) / N
        print(f"    {delta:5.2f}   {m:9.4f}   {sum(vals)/len(vals):17.4f}"
              f"   {min(vals):19.4f}   {2*delta-delta**2:.4f}")

    print()
    print("    adversarial support = fully antipodally paired (the aliasing-optimal error):")
    for delta in (0.05, 0.10, 0.20, 0.30):
        m = int(delta * N) // 2
        pairs = random.sample(range(H), m)
        S = set(pairs) | {j + H for j in pairs}
        folded = {j % H for j in S}
        print(f"    delta={delta:4.2f}: |supp e|/n = {len(S)/N:.4f}"
              f"   |pi(supp e)|/(n/2) = {len(folded)/H:.4f}   ratio = "
              f"{(len(folded)/H)/(len(S)/N):.4f}")

    print()
    print("A2  CANCELLATION: how many beta kill a doubly-corrupted position?")
    tot_pos, kill_counts = 0, {}
    for _ in range(200):
        e, S = random_error(0.20)
        A, B = polyphase(e)
        for y in range(H):
            if y in S and y + H in S:          # both preimages corrupted
                tot_pos += 1
                nb = sum(1 for b in range(P) if (A[y] + b * B[y]) % P == 0) \
                     if B[y] % P else ('all' if A[y] % P == 0 else 0)
                kill_counts[nb] = kill_counts.get(nb, 0) + 1
    print(f"    doubly-corrupted positions examined: {tot_pos}")
    print(f"    #beta in F_p that annihilate the folded value: {kill_counts}")
    print("    (1 = exactly one bad beta per aliased position, as predicted)")

    print()
    print("A3  WORST-CASE beta: how much distance can the adversary reclaim?")
    print("    delta  generic folded wt   min over all beta in F_p   loss")
    for delta in (0.05, 0.10, 0.20, 0.30):
        e, S = random_error(delta)
        A, B = polyphase(e)
        generic = len({j % H for j in S})
        best = min(wt([(A[y] + b * B[y]) % P for y in range(H)])
                   for b in range(P))
        print(f"    {delta:5.2f}  {generic:15d}   {best:24d}   {generic-best:4d}"
              f"   ({(generic-best)/max(generic,1):.3%})")
