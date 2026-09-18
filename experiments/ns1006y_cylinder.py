"""Character decomposition on the cylinder of twists.  n = 64: the odd g are +-3^j, j in Z/16; |e_k(T^g)| is even in g, so
F_k(j) = log2 |e_k(T^{3^j})| is a function on Z/16 and its Fourier coefficients c_r = sum_j F_k(j) exp(-2 pi i r j/16) are its components
along the even Dirichlet characters of conductor dividing 64 (r = 0: log2 |N e_k|^(1/2); 'level' of r = 16 / gcd(r,16) = order of the character).
The 2-adic depth is constant on the cylinder (one prime above 2), so only the archimedean size is decomposed."""
import cmath, math, itertools
n = 64; J = 16
def rec(T, k, g):
    z = [cmath.exp(2j * math.pi * ((g * a) % n) / n) for a in T]
    e = [1] + [0] * len(T)
    for x in z:
        for i in range(len(T), 0, -1): e[i] += x * e[i - 1]
    return e[k]
def spectrum(T, k):
    F = [math.log2(abs(rec(T, k, pow(3, j, n)))) for j in range(J)]
    c = [sum(F[j] * cmath.exp(-2j * math.pi * r * j / J) for j in range(J)) / J for r in range(J)]
    by = {}
    for r in range(1, J):
        lvl = J // math.gcd(r, J); by.setdefault(lvl, []).append(abs(c[r]))
    return c[0].real, {lvl: (sum(v * v for v in vals)) ** .5 for lvl, vals in sorted(by.items())}, F
if __name__ == "__main__":
    ex = [("chord {0,5}: a cyclotomic unit times 1-zeta^d", (0, 5), 1),
          ("chord {0,16}: 1 + i", (0, 16), 1),
          ("triangle (1,4,11), e1 = orthocentre", (1, 4, 11), 1),
          ("triangle (1,4,11), e2", (1, 4, 11), 2),
          ("mirror-symmetric {0,3,61,10,54}, e2", (0, 3, 61, 10, 54), 2),
          ("progression {0,4,8,12}, e2 (deep record)", (0, 4, 8, 12), 2),
          ("generic {0,1,5,11,23,30}, e3", (0, 1, 5, 11, 23, 30), 3),
          ("generic {0,2,7,13,29,40,51}, e3", (0, 2, 7, 13, 29, 40, 51), 3)]
    print("mean = (1/16) log2|N|^(1/2) ... per-twist average of log2|e_k|;  then the l2 mass of the components by character order 2,4,8,16")
    for name, T, k in ex:
        m, by, F = spectrum(T, k)
        tot = sum(v * v for v in by.values()) ** .5
        print(f"  {name:48s} mean {m:6.2f}   by order: " + "  ".join(f"{l}:{v:5.2f}" for l, v in by.items()) + f"   total fluctuation {tot:5.2f}   range [{min(F):6.2f}, {max(F):5.2f}]")
