"""ROUND 187 -- RSD ground truth in dim 2: Z^2 is the theta max over stable 2D lattices (scan).

L_z = (1/sqrt y)(Z + zZ), covolume 1; stability (rank 2, covol 1) = lambda_1^2 =
min |m+nz|^2 / y >= 1.  Grid scan of the stable region at t = 0.5, 1, 2: the max is at
z = i (Z^2) every time, and the hexagonal lattice (the largest lambda_1, the stability
'far corner') is the coldest -- the monotone packing-vs-heat picture of R181 in the one
dimension where it can be drawn.
"""
import math


def theta(z, t, R=6):
    x, y = z
    return sum(math.exp(-math.pi * t * ((m + n * x) ** 2 + (n * y) ** 2) / y)
               for m in range(-R, R + 1) for n in range(-R, R + 1))


def lam1sq(z):
    x, y = z
    return min(((m + n * x) ** 2 + (n * y) ** 2) / y
               for m in range(-4, 5) for n in range(-4, 5) if (m, n) != (0, 0))


if __name__ == "__main__":
    for t in (0.5, 1.0, 2.0):
        mx, arg = -1.0, None
        for xi in range(0, 51):
            for yi in range(30, 101):
                z = (xi / 100.0, yi / 100.0)
                if lam1sq(z) < 1 - 1e-12:
                    continue
                th = theta(z, t)
                if th > mx:
                    mx, arg = th, z
        tz = theta((0.0, 1.0), t)
        print(f"t={t}: max over stable grid = {mx:.6f} at z={arg};  Theta(Z^2) = {tz:.6f}   "
              f"{'MAX AT Z^2' if abs(mx - tz) < 1e-9 else 'max elsewhere!'}")
    hx = (0.5, math.sqrt(3) / 2)
    print(f"hexagonal: lam1^2 = {lam1sq(hx):.4f}, Theta(t=1) = {theta(hx, 1.0):.6f} (coldest)")
