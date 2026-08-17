"""ROUND 186 -- Boolean lattice, cellular automata, Sierpinski curve: one object, measured.

(1) CHAIN RING.  Over F_2, x^{2^v} - 1 = (1+x)^{2^v}, so F_2[Z/2^v] = F_2[u]/(u^{2^v}) with
    u = 1+x: a LOCAL CHAIN RING whose ideals form one totally ordered flag
    (u) > (u^2) > ... > (u^{2^v}) = 0.  The fold kernels sit at the DYADIC positions:
    x^{2^j} - 1 = u^{2^j}.  The additive CA step (rule 102) is multiplication by u; its
    space-time diagram u^t = sum_j C(t,j) x^j mod 2 is Pascal mod 2 = the Sierpinski gasket,
    and Lucas reads it as the containment order = the Boolean lattice.
(2) GOULD/GLAISHER LAW.  |supp(u^t)| = 2^{s2(t)}; per step the CA "emits one bit, drops the
    ruler": s2(t+1) = s2(t) + 1 - v2(t+1).  Nilpotency index exactly 2^v.
(3) SIERPINSKI COORDINATE.  rev(i + n/2) = rev(i) + 1, so antipodal pairs become consecutive
    aligned 2-blocks and mu_{2^t}-cosets become aligned 2^t-blocks; and NO pair of any
    inversion involution i -> c - i is rev-adjacent (adjacency would force c = 2i + n/2, even,
    while fixed-point-free inversions have c odd).
"""
import math

V = 8
N = 1 << V
MASK = (1 << N) - 1


def s2(t):
    return bin(t).count("1")


def v2(t):
    return (t & -t).bit_length() - 1 if t else 0


def rev(i, v=V):
    return int(bin(i)[2:].zfill(v)[::-1], 2)


if __name__ == "__main__":
    # ---- (1)+(2): the CA u = 1+x on F_2[Z/N]
    state, t = 1, 0
    supp_ok, spikes_ok, nil_index = True, True, None
    while t <= N:
        if state == 0:
            nil_index = t
            break
        if bin(state).count("1") != 1 << s2(t):
            supp_ok = False
        if t and (t & (t - 1)) == 0:                      # t = 2^j: freshman's dream
            if state != (1 | (1 << t)):
                spikes_ok = False
        state ^= ((state << 1) | (state >> (N - 1))) & MASK   # multiply by x, add
        t += 1
    emit_ok = all(s2(t + 1) == s2(t) + 1 - v2(t + 1) for t in range(4096))
    print(f"(1) chain ring F_2[u]/(u^{N}):  nilpotency index = {nil_index} (= n = {N}): "
          f"{'OK' if nil_index == N else 'FAIL'}")
    print(f"    u^(2^j) = 1 + x^(2^j) (fold kernels at the dyadic flag positions): "
          f"{'OK' if spikes_ok else 'FAIL'}")
    print(f"(2) Gould law |supp(u^t)| = 2^s2(t) for all t < {N}: "
          f"{'OK' if supp_ok else 'FAIL'}")
    print(f"    emit-one-drop-the-ruler  s2(t+1) = s2(t) + 1 - v2(t+1), t < 4096: "
          f"{'OK' if emit_ok else 'FAIL'}")

    # ---- (3): the bit-reversal (Sierpinski) coordinate
    lem = all(rev(i + N // 2) == rev(i) + 1 for i in range(N // 2))
    print(f"(3) rev(i + n/2) = rev(i) + 1 for all i < n/2: {'OK' if lem else 'FAIL'}")
    cosets_ok = True
    for tt in range(1, V + 1):
        block, step = 1 << tt, 1 << (V - tt)
        for r in range(step):
            img = sorted(rev(r + m * step) for m in range(block))
            if img != list(range(img[0], img[0] + block)) or img[0] % block:
                cosets_ok = False
    print(f"    mu_(2^t)-cosets -> aligned 2^t-blocks, all t, all cosets: "
          f"{'OK' if cosets_ok else 'FAIL'}")
    anti = sum(1 for i in range(N // 2)
               if {rev(i), rev(i + N // 2)} == {2 * (rev(i) // 2), 2 * (rev(i) // 2) + 1})
    print(f"    antipodal pairs that are aligned 2-blocks: {anti}/{N//2}")
    worst = 0
    for c in range(1, N, 2):                              # fixed-point-free inversions
        cnt = 0
        for i in range(N):
            j = (c - i) % N
            if i < j:
                a, b = rev(i), rev(j)
                if abs(a - b) == 1 and min(a, b) % 2 == 0:
                    cnt += 1
        worst = max(worst, cnt)
    print(f"    inversion pairs (i, c-i) that are aligned 2-blocks, worst over all odd c: "
          f"{worst}  (predicted 0)")

    # ---- Kummer remark
    m = math.comb(128, 64)
    v = v2(m)
    print(f"\nKummer: v2(C(128,64)) = {v} (one carry in 64+64), so the exact list margin "
          f"C(128,64)/2 = {m//2} is {'ODD' if (m//2) % 2 else 'even'}")
