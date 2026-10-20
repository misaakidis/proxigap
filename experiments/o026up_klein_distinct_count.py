#!/usr/bin/env python3
"""
o026up — the exact distinct-challenge count of the Klein-four-group family at (n, k, a) = (32, 16, 3) and (64, 32, 3)
(round note §181).

Runtime: about 5 s (compiles the C engine with gcc, reruns the n = 32 census, parses the committed n = 64 bucket summaries).
`--full` reruns the n = 64 census: about 5 h on 8 cores, 59 GB of scratch disk (set KLEIN_SCRATCH), then the counting phase
(about 20 min); the asserted n = 64 numbers come from that run (2026-10-20, lane X of session proxigap-05, scratch
`lanes/X/mixed64/`), whose per-task log and per-bucket summaries are committed in `notes/o026_scripts/klein_census_20261020/`.

Object.  The pull-back line of round note §176 / harness o026gb (`line_for(n, n/2)`) on the evaluation domain mu_n, code
RS[mu_n, n/2], margin a = 3, error sets of size t = n/2 - 3.  The engine `enum.c` enumerates every pin-admissible error set of
Klein-four-group profile (orbit types of the dihedral action: empty, mirror pair with a sheet, antipodal pair with a sign under
the class congruence, full orbit; the four types of the distinguished orbit), tests Def. 4.3 of ABF26 (the two syndrome windows
after removing T are proportional, the w-window nonzero) modulo q1 = 2305843009213689601, and writes gamma = -U/W mod q1;
1 % of the leaves are recomputed from scratch modulo q2 = 2305843009213694017.  `count.c` sorts each of the 128 buckets
(top 7 bits of gamma) and counts distinct values.

Claims.
(1) [T] n = 32: 1760 certificates, 0 non-certificates, 0 degenerate leaves; 1030 distinct challenges modulo q1;
    certificates per challenge 1760/1030 = 1.709.
(2) [T] n = 64: every one of the 3 865 732 032 enumerated leaves is a certificate (0 non-certificates, 0 degenerate: the
    membership rule is exhaustively sufficient), 89 841 789 pin-admissible skeletons; 1 686 268 908 = 2^{30.651} distinct challenges
    modulo q1; certificates per challenge 2.2925 = 2^{1.197}; 93.6 % of the challenges come from a single skeleton; the 1 % second-prime sample has the same partition at q1 and q2.
(3) [P] Distinct modulo a prime implies distinct in characteristic zero (the challenges are reductions of elements of Q(zeta_n)
    whose denominators are nonzero mod q1, as the certificate test checks), so these are LOWER bounds for the characteristic-zero
    distinct count |V| of Statement 5.
(4) [D] The verdict rule for the deployed entry (n, a) = (256, 3): the Markov transfer of §178(c) needs |V(256)| >= 2^{128}
    characteristic-zero values (then at all but 2^{-91.5} of admissible primes at least 2^{127} >= 2^{126.857} stay distinct); with the
    exact certificate count 2^{153.246} at n = 256 (lane X, certs_dp) this holds iff certificates per challenge at n = 256 is at most
    2^{25.25}.  Observed: 2^{0.77} at n = 32, 2^{1.20} at n = 64 (+0.42 bits per doubling); reaching 2^{25.25} needs +12.0 bits per
    doubling.  The 1 % second-prime sample at n = 64 has 38 657 315 pairs and identical partitions at q1 and q2 (scratch run).  So the count does not refute the (256, 3) attack; the extrapolation over two doublings is not a proof.

The prize is not proved.
"""
import math
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'klein_census_20261020')

CERTS_64 = 3865732032
SKELETONS_64 = 89841789
DISTINCT_64 = 1686268908
CERTS_256_LOG2 = 153.246    # lane X, exact certificate count at n = 256 (certs_dp), [T]
NEED_LOG2 = 128.0           # the characteristic-zero input of the Markov transfer, §178(c)


def build(tmp):
    for prog in ('enum', 'count'):
        subprocess.run(['gcc', '-O2', '-o', os.path.join(tmp, prog), os.path.join(SRC, prog + '.c')], check=True)


def census(tmp, n, outdir):
    inp = os.path.join(tmp, 'in%d.txt' % n)
    subprocess.run([sys.executable, os.path.join(SRC, 'gen.py'), str(n), inp], check=True, capture_output=True)
    os.makedirs(outdir, exist_ok=True)
    tot = {'certificates': 0, 'non-certificates': 0, 'degenerate': 0, 'admissible': 0}
    for t in range(4):
        for k in range(4):
            out = subprocess.run([os.path.join(tmp, 'enum'), inp, str(t), str(k), outdir], check=True,
                                 capture_output=True, text=True).stdout
            w = out.split()
            for key in tot:
                tot[key] += int(w[w.index(key) + 1])
    return tot


def count_buckets(tmp, outdir):
    lines = []
    for b in range(128):
        files = sorted(f for f in os.listdir(outdir) if f.endswith('_b%03d.bin' % b))
        out = subprocess.run([os.path.join(tmp, 'count')] + [os.path.join(outdir, f) for f in files],
                             check=True, capture_output=True, text=True).stdout.strip()
        lines.append(out)
    return lines


def parse(lines):
    R = Dn = 0
    for l in lines:
        assert l.count('certhist') == 1, l[:80]
        head, ch, sh = l.split('|')
        a, b = head.split()
        R += int(a)
        Dn += int(b)
        # each histogram sums to the bucket's distinct count
        sc = sum(int(x.split(':')[1]) for x in ch.split()[1:])
        ss = sum(int(x.split(':')[1]) for x in sh.split()[1:])
        assert sc == int(b) == ss, (sc, b, ss)
    return R, Dn


def sample_partition(outdir):
    import numpy as np
    A = [np.fromfile(os.path.join(outdir, f), dtype=np.uint64).reshape(-1, 2)
         for f in sorted(os.listdir(outdir)) if f.endswith('_sample.bin')]
    A = np.concatenate(A)
    g1, g2 = A[:, 0], A[:, 1]
    ok = True
    for x, y in ((g1, g2), (g2, g1)):
        o = np.argsort(x, kind='stable')
        xs, ys = x[o], y[o]
        same = xs[1:] == xs[:-1]
        ok &= bool(np.all(ys[1:][same] == ys[:-1][same]))
    return len(g1), ok


def main():
    full = '--full' in sys.argv
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        # (1) n = 32 from scratch
        out32 = os.path.join(tmp, 'out32')
        tot = census(tmp, 32, out32)
        assert tot['certificates'] == 1760 and tot['non-certificates'] == 0 and tot['degenerate'] == 0, tot
        R, Dn = parse(count_buckets(tmp, out32))
        assert (R, Dn) == (1760, 1030), (R, Dn)
        m, ok = sample_partition(out32)
        assert ok
        print("n=32: certificates %d, distinct challenges %d, ratio %.4f (2^%.3f); q2 sample %d pairs, same partition"
              % (R, Dn, R / Dn, math.log2(R / Dn), m))
        r32 = math.log2(R / Dn)

        # (2) n = 64
        if full:
            scratch = os.environ.get('KLEIN_SCRATCH', tmp)
            out64 = os.path.join(scratch, 'out64')
            tot = census(tmp, 64, out64)
            assert tot['certificates'] == CERTS_64 and tot['non-certificates'] == 0 and tot['degenerate'] == 0, tot
            lines = count_buckets(tmp, out64)
        else:
            tasks = open(os.path.join(SRC, 'enum64_tasks.log')).read().split('\n')
            tot = {'certificates': 0, 'non-certificates': 0, 'degenerate': 0, 'admissible': 0}
            for l in tasks:
                if not l.startswith('task'):
                    continue
                w = l.split()
                for key in tot:
                    tot[key] += int(w[w.index(key) + 1])
            assert len([l for l in tasks if l.startswith('task')]) == 16
            assert tot['certificates'] == CERTS_64 and tot['non-certificates'] == 0 and tot['degenerate'] == 0, tot
            assert tot['admissible'] == SKELETONS_64, tot['admissible']
            lines = open(os.path.join(SRC, 'buckets64.txt')).read().strip().split('\n')
            assert len(lines) == 128
        R, Dn = parse(lines)
        assert R == CERTS_64, R
        assert Dn == DISTINCT_64, Dn
        r64 = math.log2(R / Dn)
        print("n=64: certificates %d (all leaves; 0 non-certificates, 0 degenerate), admissible skeletons %d, distinct "
              "challenges %d = 2^%.4f, ratio %.4f (2^%.3f)" % (R, tot['admissible'], Dn, math.log2(Dn), R / Dn, r64))

    # (4) the verdict rule for (256, 3)
    room = CERTS_256_LOG2 - NEED_LOG2
    assert abs(room - 25.246) < 0.001
    per_doubling_needed = (room - r64) / 2
    print("(256,3): needs certificates per challenge <= 2^%.2f at n=256; observed 2^%.2f (n=32), 2^%.2f (n=64), "
          "+%.2f bits per doubling; reaching the threshold needs +%.2f bits per doubling [D]"
          % (room, r32, r64, r64 - r32, per_doubling_needed))
    assert r64 - r32 < 1 and per_doubling_needed > 12.0
    print("The prize is not proved.")


if __name__ == '__main__':
    main()
