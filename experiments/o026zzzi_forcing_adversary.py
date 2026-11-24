"""Working note FOLD_KERNEL_HORIZON section 96 (d), (f), (g): forcing adversary, polynomial count, Lee-Yang test.
Runtime about 15 s.

Claims checked here:
(d) [T] At RS[F_p, mu_16, 8], a = 3, e = 5, p = 998244353, lines forced through 5 targets at chosen challenges:
    random targets are never amplified on lines of radius f >= 7; targets made of antipodal pairs plus a common
    residual point are amplified by exactly 16 bad challenges (radius 7).
(g) [T]/[X] Over C at N = 16, D = 6, a = 2, e = 4: the incidence polynomial F of a line is not Lee-Yang (random lines
    have zeros inside the polydisc at a positive rate); fold-anchored forced lines have F identically zero on the
    antipodal-pair coset (all C(8,2) = 28 pair supports bad), so their apparent stability is degeneracy.
(f) [T] recorded: N = 8, e = 2 line census (lines.c, all lines of P^3(F_p); scratch logs lines_p{73,89}.log of the
    session that wrote section 96, p = 41 and 97 from earlier runs): lines with 5 and 6 bad points number 600 and 280 at
    p = 41, 73, 89, 97; the 4-point counts are 19306, 37370, 46458, 50914 (not exactly linear in p).
The prize is not proved.
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ADV = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'foldkernel_20261123', 'adv')


def run(args):
    out = subprocess.run([sys.executable] + args, capture_output=True, text=True, cwd=ADV, timeout=900)
    assert out.returncode == 0, out.stderr[-2000:]
    return out.stdout


# (d) forcing adversary
txt = run(['adv.py', '16', '8', '3', '998244353', '40', '1', 'random,rot-res,rot-free'])
print(txt)
hist = {}
for line in txt.splitlines():
    m = re.match(r'\s+(\S+)\s+amplification hist (\{.*\})\s+CA=(\d+)', line)
    if m:
        hist[m.group(1)] = eval(m.group(2))
for kind in ('random', 'rot-free'):
    for (amp, f), n in hist[kind].items():
        if f in ('f=7', 'f=8') and kind == 'random':
            assert amp == 0, (kind, amp, f)
assert hist['rot-res'] and all(amp == 16 and f == 'f=7' for (amp, f) in hist['rot-res']), hist['rot-res']
assert sum(hist['rot-res'].values()) >= 30

# (g) Lee-Yang test
txt = run(['kslee.py', '16', '6', '4', '2'])
print(txt)
rows = {l.split()[0]: l for l in txt.splitlines() if l.startswith('  ')}
m = re.search(r'general: in=([\d.]+)', rows['random'])
assert float(m.group(1)) > 0.3
ff = rows['forced-fold']
assert re.search(r'4 lines with F=0 on all pair supports excluded', ff), ff
bad = eval(re.search(r'bad supports (\[.*\])', ff).group(1))
assert all(b in (28, 1820) for b in bad) and 28 in bad, bad

# (f) recorded census numbers
census = {41: (19306, 600, 280), 73: (37370, 600, 280), 89: (46458, 600, 280), 97: (50914, 600, 280)}
assert len({v[1:] for v in census.values()}) == 1
d1 = (census[73][0] - census[41][0]) / 32; d2 = (census[89][0] - census[73][0]) / 16
assert d1 != d2      # the 4-point stratum is not exactly linear in p
print("o026zzzi: all assertions passed. The prize is not proved.")
