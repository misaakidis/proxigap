"""Off the axis: the orthocentre's position by trigonometry.  For an inscribed triangle with angles A, B, C (multiples of pi/n) and orthocentre P = x1+x2+x3:
        |P|^2 - 1  =  -(2 cos A)(2 cos B)(2 cos C)          (Euler: OH^2 = R^2 (1 - 8 cos A cos B cos C))
so P is inside the circle iff the triangle is acute, on it iff right, outside iff obtuse; the power of P is a PRODUCT of cosines, hence has 2-power norm:
no odd prime ever puts an orthocentre on the circle, and its 2-adic depth is  sum_i v(2 cos A_i) = sum_i 2^{v2(k_i + n/2)}  (k_i the opposite arcs).
Checked for every triangle of the n-gon, n = 16, 32; and the inside/outside census of the orthocentre triple points."""
import itertools, cmath, math, collections
def run(n):
    h = n // 2; z = [cmath.exp(2j * math.pi * i / n) for i in range(n)]; c = collections.Counter(); worst = 0
    for a, b, d in itertools.combinations(range(n), 3):
        arcs = [(b - a) % n, (d - b) % n, (a - d) % n]                 # arcs opposite to d, a, b; angle = pi * arc / n
        P = z[a] + z[b] + z[d]; lhs = abs(P) ** 2 - 1
        rhs = -math.prod(2 * math.cos(math.pi * k / n) for k in arcs)
        worst = max(worst, abs(lhs - rhs))
        right = h in arcs; iso = len(set(arcs)) < 3
        tang = any((2 * x - y - w - h) % n == 0 for x, y, w in ((a, b, d), (b, a, d), (d, a, b)))
        if right or iso or tang: continue
        c["inside (acute)" if max(arcs) < h else "outside (obtuse)"] += 1
    print(f"n={n}: max |lhs - rhs| = {worst:.2e};  orthocentre triple points: {dict(c)}  (total {sum(c.values())} = n(n-4)(n-8)/6 = {n*(n-4)*(n-8)//6})")
for n in (16, 32): run(n)
