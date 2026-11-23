"""Find alpha(I^(m)) for several (N, D, kind), scanning down from m*alpha(I) (or up for m = 1)."""
import subprocess, sys, re

import os
HERE = os.path.dirname(os.path.abspath(__file__))


def nullity(N, D, kind, m, d):
    out = subprocess.run(['python3', f'{HERE}/symb.py', str(N), str(D), kind, str(m), str(d)],
                         capture_output=True, text=True)
    line = out.stdout.strip().splitlines()[-1] if out.stdout.strip() else ''
    if not line:
        print(f"ERROR N={N} D={D} {kind} m={m} d={d}: {out.stderr[-300:]}", flush=True)
        return None
    print(line, flush=True)
    return int(re.search(r'nullity=(\d+)', line).group(1))


def alpha1(N, D, kind, start=2, stop=60):
    for d in range(start, stop):
        n = nullity(N, D, kind, 1, d)
        if n is None:
            return None
        if n > 0:
            return d
    return None


def alpha_m(N, D, kind, m, hi):
    d = hi; last_pos = None
    while d > 0:
        n = nullity(N, D, kind, m, d)
        if n is None:
            return None
        if n == 0:
            break
        last_pos = d; d -= 1
    return last_pos


CONFIGS = [
    (16, 4, 'smooth', 4), (16, 4, 'rand1', 3), (8, 5, 'smooth', 4), (8, 5, 'rand1', 3),
    (16, 5, 'smooth', 3), (16, 5, 'rand1', 2),
]
for N, D, kind, mmax in CONFIGS:
    a1 = alpha1(N, D, kind, start=D)
    print(f"RESULT N={N} D={D} {kind} m=1 alpha={a1} ratio={a1}", flush=True)
    if a1 is None:
        continue
    for m in range(2, mmax + 1):
        am = alpha_m(N, D, kind, m, m * a1)
        print(f"RESULT N={N} D={D} {kind} m={m} alpha={am} ratio={(am / m) if am else None}", flush=True)
print("DONE", flush=True)
