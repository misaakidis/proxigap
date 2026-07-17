"""s=128 resonance / level-set pipeline.

Stages (resume-friendly via notes/data_s128/):
  1. orbits   — Gamma-orbit reps (~32768)
  2. norms    — Res(Phi_128, P_tau); write norms.txt
  3. factor   — batch PARI/GP factor() with time guards
  4. levelset — V(X), d(p) profiles, coincidence anatomy
  5. census   — equal-odd-part associate tests -> R_strict
  6. bass     — Bass coords of resonance units (||c||_inf)
  7. myerson  — min|alpha|_w vs 4 sin^2(pi/s)

Usage:
  python3 notes/verify_s128_pipeline.py [stage ...]
  stages default: all remaining incomplete stages.
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
import time
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
import sympy as sp
from sympy import QQ, Poly, gcdex

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data_s128"
S = 128
X_TZ = float(S) ** (12 / 5)  # ~113512
x = sp.symbols("x")


def odd_part(n: int) -> int:
    if n == 0:
        return 0
    return n >> ((n & -n).bit_length() - 1)


def is_forced(e, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (e[a] - e[b]) % s == s // 2 and (e[c] - e[d]) % s == s // 2:
            return True
    return False


# ---------------------------------------------------------------------------
# Stage 1: orbits (numpy-accelerated canonicalization)
# ---------------------------------------------------------------------------
def stage_orbits():
    t0 = time.time()
    out = DATA / "orbits.json"
    if out.exists():
        reps = json.loads(out.read_text())
        print(f"[orbits] cached {len(reps)}  [{time.time()-t0:.0f}s]")
        return [tuple(e) for e in reps]

    s = S
    units = np.arange(1, s, 2, dtype=np.int32)
    reps = set()
    n_cand = 0
    for a in range(s):
        for b in range(a, s):
            for c in range(b, s):
                e = (0, a, b, c)
                if is_forced(e, s):
                    continue
                n_cand += 1
                ev = np.array(e, dtype=np.int32)
                # all Galois images: units[:,None] * ev[None,:]
                sc = (units[:, None] * ev[None, :]) % s  # (phi, 4)
                # for each image, try translating each element to 0
                best = None
                for i in range(4):
                    shifted = (sc - sc[:, i : i + 1]) % s  # (phi, 4)
                    shifted.sort(axis=1)
                    # lexicographic min row
                    # pack to bytes for fast compare
                    rows = [tuple(int(x) for x in row) for row in shifted]
                    m = min(rows)
                    if best is None or m < best:
                        best = m
                reps.add(best)
        if (a + 1) % 16 == 0:
            print(f"  [orbits] a={a+1}/{s} reps={len(reps)} "
                  f"[{time.time()-t0:.0f}s]", flush=True)

    reps_l = sorted(reps)
    out.write_text(json.dumps(reps_l))
    print(f"[orbits] done: {len(reps_l)} orbits from {n_cand} candidates "
          f"[{time.time()-t0:.0f}s]", flush=True)
    return reps_l


# ---------------------------------------------------------------------------
# Stage 2: norms
# ---------------------------------------------------------------------------
def stage_norms(reps=None):
    t0 = time.time()
    list_path = DATA / "norms_list.json"
    if list_path.exists() and (DATA / "norms.txt").exists():
        payload = json.loads(list_path.read_text())
        print(f"[norms] cached {len(payload)}  [{time.time()-t0:.0f}s]")
        return {tuple(item["e"]): item["N"] for item in payload}

    if reps is None:
        reps = stage_orbits()
    phi = sp.cyclotomic_poly(S, x)
    by_orb = {}
    for i, e in enumerate(reps):
        N = abs(int(sp.resultant(phi, sum(x**k for k in e))))
        if N:
            by_orb[tuple(e)] = N
        if (i + 1) % 500 == 0 or i + 1 == len(reps):
            print(f"  [norms] {i+1}/{len(reps)} [{time.time()-t0:.0f}s]",
                  flush=True)

    payload = [{"e": list(e), "N": N} for e, N in sorted(by_orb.items())]
    list_path.write_text(json.dumps(payload))
    with (DATA / "norms.txt").open("w") as f:
        for i, item in enumerate(payload):
            f.write(f"{i} {item['N']}\n")
    print(f"[norms] wrote {len(payload)} norms "
          f"[{time.time()-t0:.0f}s]", flush=True)
    return {tuple(item["e"]): item["N"] for item in payload}


def load_norms():
    path = DATA / "norms_list.json"
    if not path.exists():
        return stage_norms()
    payload = json.loads(path.read_text())
    return {tuple(item["e"]): item["N"] for item in payload}


# ---------------------------------------------------------------------------
# Stage 3: PARI/GP factoring
# ---------------------------------------------------------------------------
def stage_factor(budget_s=60, retry_budget_s=600):
    t0 = time.time()
    facts_path = DATA / "factors.json"
    hard_path = DATA / "hard_norms.txt"
    norms_txt = DATA / "norms.txt"
    if not norms_txt.exists():
        stage_norms()

    # read index -> N
    entries = []
    with norms_txt.open() as f:
        for line in f:
            i, N = line.split()
            entries.append((int(i), int(N)))
    print(f"[factor] {len(entries)} norms to factor", flush=True)

    # resume: load partial
    factors = {}
    if facts_path.exists():
        factors = {int(k): v for k, v in json.loads(facts_path.read_text()).items()}
        print(f"[factor] resumed {len(factors)} already factored", flush=True)

    pending = [(i, N) for i, N in entries if i not in factors]
    if not pending:
        print(f"[factor] all done [{time.time()-t0:.0f}s]")
        return factors

    # Write pending file for gp
    pending_path = DATA / "pending_norms.txt"
    with pending_path.open("w") as f:
        for i, N in pending:
            f.write(f"{i} {N}\n")

    gp_script = DATA / "factor_batch.gp"
    out_path = DATA / "factor_out.txt"
    # GP: factor each with alarm; on timeout write HARD
    gp_script.write_text(f"""\
default(parisize, "1G");
budget = {budget_s};
{{
  ifile = fileopen("{pending_path}", "r");
  ofile = fileopen("{out_path}", "w");
  while(1,
    line = filereadstr(ifile);
    if(line == -1, break);
    if(line == "", next);
    v = strsplit(line, " ");
    idx = eval(v[1]);
    N = eval(v[2]);
    alarm(budget);
    F = factor(N);
    if(alarm(),
      filewrite(ofile, Str(idx, " HARD"));
      print(Str("[gp] HARD idx=", idx, " bits=", #binary(N)));
    ,
      /* success: write idx p1^e1 p2^e2 ... */
      s = Str(idx);
      for(j=1, matsize(F)[1],
        s = Str(s, " ", F[j,1], "^", F[j,2])
      );
      filewrite(ofile, s);
    );
    if(idx % 200 == 0, print(Str("[gp] idx=", idx)););
  );
  fileclose(ifile);
  fileclose(ofile);
}}
print("[gp] batch done");
quit;
""")

    print(f"[factor] launching gp on {len(pending)} norms "
          f"(budget={budget_s}s)...", flush=True)
    # Run gp non-interactively
    cmd = ["nix", "develop", str(ROOT.parent), "-c", "gp", "-q", str(gp_script)]
    # Stream to log
    log = (DATA / "factor_gp.log").open("w")
    proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
    # Poll while writing progress
    while proc.poll() is None:
        time.sleep(30)
        n_done = 0
        if out_path.exists():
            with out_path.open() as f:
                n_done = sum(1 for _ in f)
        print(f"  [factor] gp running... out_lines={n_done} "
              f"[{time.time()-t0:.0f}s]", flush=True)
    log.close()
    print(f"[factor] gp exit={proc.returncode}", flush=True)

    hard = []
    if out_path.exists():
        with out_path.open() as f:
            for line in f:
                parts = line.split()
                if not parts:
                    continue
                idx = int(parts[0])
                if len(parts) >= 2 and parts[1] == "HARD":
                    hard.append(idx)
                    continue
                fac = {}
                for tok in parts[1:]:
                    p, e = tok.split("^")
                    fac[int(p)] = int(e)
                factors[idx] = fac

    facts_path.write_text(json.dumps({str(k): v for k, v in factors.items()}))
    if hard:
        # map idx -> N
        nmap = dict(entries)
        with hard_path.open("w") as f:
            for idx in hard:
                f.write(f"{idx} {nmap[idx]}\n")
        print(f"[factor] HARD ({len(hard)}) logged; retrying with "
              f"budget={retry_budget_s}s", flush=True)
        # retry hard ones one-by-one with larger budget
        still_hard = []
        for idx in hard:
            N = nmap[idx]
            one = DATA / f"one_{idx}.gp"
            one_out = DATA / f"one_{idx}.out"
            one.write_text(f"""\
default(parisize, "2G");
alarm({retry_budget_s});
F = factor({N});
if(alarm(),
  write("{one_out}", "HARD");
,
  s = "";
  for(j=1, matsize(F)[1], s = Str(s, F[j,1], "^", F[j,2], " "));
  write("{one_out}", s);
);
quit;
""")
            r = subprocess.run(
                ["nix", "develop", str(ROOT.parent), "-c", "gp", "-q", str(one)],
                capture_output=True, text=True, timeout=retry_budget_s + 120,
            )
            if one_out.exists():
                txt = one_out.read_text().strip()
                if txt == "HARD" or not txt:
                    still_hard.append((idx, N))
                    print(f"  STILL HARD idx={idx} bits={N.bit_length()}",
                          flush=True)
                else:
                    fac = {}
                    for tok in txt.split():
                        p, e = tok.split("^")
                        fac[int(p)] = int(e)
                    factors[idx] = fac
                    print(f"  recovered idx={idx}", flush=True)
            else:
                still_hard.append((idx, N))
                print(f"  no output idx={idx} rc={r.returncode}", flush=True)
        facts_path.write_text(json.dumps({str(k): v for k, v in factors.items()}))
        if still_hard:
            (DATA / "unfactored.json").write_text(
                json.dumps([{"idx": i, "N": N, "bits": N.bit_length()}
                            for i, N in still_hard], indent=2)
            )
            print(f"[factor] WARNING: {len(still_hard)} remain unfactored "
                  f"— voids P2 if ignored", flush=True)
        else:
            if (DATA / "unfactored.json").exists():
                (DATA / "unfactored.json").unlink()
            print("[factor] all hard norms recovered", flush=True)
    else:
        print("[factor] no hard norms", flush=True)

    print(f"[factor] factored {len(factors)}/{len(entries)} "
          f"[{time.time()-t0:.0f}s]", flush=True)
    return factors


def load_factors():
    path = DATA / "factors.json"
    if not path.exists():
        return stage_factor()
    return {int(k): {int(p): int(e) for p, e in v.items()}
            for k, v in json.loads(path.read_text()).items()}


# ---------------------------------------------------------------------------
# Stage 4: level-set / V(X)
# ---------------------------------------------------------------------------
def stage_levelset():
    t0 = time.time()
    norms = load_norms()
    factors = load_factors()
    payload = json.loads((DATA / "norms_list.json").read_text())
    # idx -> (e, N)
    by_idx = {i: (tuple(item["e"]), item["N"]) for i, item in enumerate(payload)}

    unfact = DATA / "unfactored.json"
    if unfact.exists():
        uf = json.loads(unfact.read_text())
        print(f"[levelset] UNFACTORED {len(uf)} — P2 VOID if ignored",
              flush=True)

    inc = defaultdict(dict)  # p -> {e: v}
    missing = 0
    for i, (e, N) in by_idx.items():
        fac = factors.get(i)
        if fac is None:
            missing += 1
            continue
        for p, v in fac.items():
            if p % S == 1:
                inc[p][e] = v
    if missing:
        print(f"[levelset] WARNING missing factors for {missing} norms",
              flush=True)

    results = {}
    for label, sel in (("p<=X", lambda p: p <= X_TZ),
                       ("p>X", lambda p: p > X_TZ)):
        ps = {p: o for p, o in inc.items() if sel(p)}
        ds = sorted((len(o) for o in ps.values()), reverse=True)
        S1 = sum(ds)
        S2 = sum(d * d for d in ds)
        V = sum(d - 1 for d in ds if d >= 2)
        Off = sum(d * (d - 1) for d in ds)
        dmax = ds[0] if ds else 0
        prof = {j: sum(1 for d in ds if d >= j) for j in range(1, 10)}
        triv_V = 2 * math.log(2) * S**3 / math.log(X_TZ)
        mass = 0.0
        coinc = []
        if label == "p>X":
            for p, o in sorted(ps.items()):
                if len(o) < 2:
                    continue
                for (e1, v1), (e2, v2) in combinations(o.items(), 2):
                    mass += min(v1, v2) * math.log(p)
                coinc.append({
                    "p": p, "d": len(o),
                    "orbits": [[list(e), norms[e]] for e in o],
                })
        block = {
            "n_primes": len(ds), "sum_d": S1, "sum_d2": S2,
            "dmax": dmax, "V": V, "Off_orb": Off, "N_D": prof,
            "triv_V": triv_V, "V_over_triv": (V / triv_V) if triv_V else None,
            "mass_logD": mass if label == "p>X" else None,
            "coincidences": coinc if label == "p>X" else None,
            "top_d": ds[:15],
        }
        results[label] = block
        print(f"[levelset] [{label}] #p={len(ds)} sum_d={S1} sum_d2={S2} "
              f"dmax={dmax} V={V} Off={Off}", flush=True)
        print(f"           N(D)={prof} triv_V={triv_V:.0f} "
              f"V/triv={V/triv_V:.2e}" if ds else
              f"           empty", flush=True)
        if label == "p>X":
            print(f"           sum log D_(>X) = {mass:.1f}  "
                  f"coincidences={len(coinc)}", flush=True)

    (DATA / "levelset.json").write_text(json.dumps(results, indent=2))
    print(f"[levelset] orbits={len(norms)} X_TZ={X_TZ:.0f} "
          f"[{time.time()-t0:.0f}s]", flush=True)
    return results


# ---------------------------------------------------------------------------
# Stage 5: resonance census
# ---------------------------------------------------------------------------
class Ring:
    def __init__(self, s):
        self.s = s
        self.Phi = Poly(sp.cyclotomic_poly(s, x), x, domain=QQ)
        self.pi = Poly(1 - x, x, domain=QQ)
        self.pi_inv = self.inv(self.pi)

    def of(self, exps):
        return Poly(sum(x**k for k in exps), x, domain=QQ) % self.Phi

    def mul(self, a, b):
        return (a * b) % self.Phi

    def inv(self, a):
        g, h, d = gcdex(a, self.Phi)
        return Poly(g / d.LC(), x, domain=QQ) % self.Phi

    @staticmethod
    def integral(a):
        return all(c.q == 1 for c in a.all_coeffs())

    def associate_twist(self, e1, e2, k):
        a2 = self.of(e2)
        for t in range(1, self.s, 2):
            target = self.of(tuple((v * t) % self.s for v in e1))
            piw = self.pi if k >= 0 else self.pi_inv
            for _ in range(abs(k)):
                target = self.mul(target, piw)
            beta = self.mul(a2, self.inv(target))
            if self.integral(beta) and self.integral(self.inv(beta)):
                return t
        return None


def stage_census():
    t0 = time.time()
    norms = load_norms()
    factors = load_factors()
    payload = json.loads((DATA / "norms_list.json").read_text())

    classes = defaultdict(list)
    n_smooth = 0
    for e, N in norms.items():
        o = odd_part(N)
        if o == 1:
            n_smooth += 1
        classes[o].append(e)

    sizes = sorted((len(v) for v in classes.values() if len(v) >= 2),
                   reverse=True)
    cands = [(o, e1, e2) for o, v in classes.items() if len(v) >= 2 and o > 1
             for e1, e2 in combinations(sorted(v), 2)]
    print(f"[census] orbits={len(norms)} 2-smooth={n_smooth} "
          f"odd-classes(>=2)={len(sizes)} sizes={sizes[:12]} "
          f"cands={len(cands)}", flush=True)

    R = Ring(S)
    res_pairs = []
    for j, (odd, e1, e2) in enumerate(cands):
        N1, N2 = norms[e1], norms[e2]
        k = ((N2 & -N2).bit_length()) - ((N1 & -N1).bit_length())
        t = R.associate_twist(e1, e2, k)
        if t is not None:
            res_pairs.append({
                "e1": list(e1), "e2": list(e2), "k": k, "t": t, "odd": odd,
            })
        if (j + 1) % 50 == 0 or j + 1 == len(cands):
            print(f"  [census] tested {j+1}/{len(cands)} "
                  f"R={len(res_pairs)} [{time.time()-t0:.0f}s]", flush=True)

    # components
    parent = {}

    def find(a):
        a = tuple(a) if isinstance(a, list) else a
        while parent.get(a, a) != a:
            parent[a] = parent.get(parent[a], parent[a])
            a = parent[a]
        return a

    members = defaultdict(set)
    for rp in res_pairs:
        e1, e2 = tuple(rp["e1"]), tuple(rp["e2"])
        parent.setdefault(e1, e1)
        parent.setdefault(e2, e2)
        ra, rb = find(e1), find(e2)
        if ra != rb:
            parent[ra] = rb
    for rp in res_pairs:
        e1, e2 = tuple(rp["e1"]), tuple(rp["e2"])
        members[find(e1)].update([e1, e2])
    csizes = sorted((len(v) for v in members.values()), reverse=True)

    # tail anatomy using factors
    # build idx map
    e_to_idx = {tuple(item["e"]): i for i, item in enumerate(payload)}
    inc = defaultdict(dict)
    for e, N in norms.items():
        i = e_to_idx[e]
        fac = factors.get(i, {})
        for p, v in fac.items():
            if p % S == 1 and p > X_TZ:
                inc[p][e] = v

    resset = {frozenset((tuple(rp["e1"]), tuple(rp["e2"]))) for rp in res_pairs}
    n_res = n_cof = n_acc = 0
    anatomy = []
    for p, o in sorted(inc.items()):
        if len(o) < 2:
            continue
        for e1, e2 in combinations(sorted(o), 2):
            if frozenset((e1, e2)) in resset:
                n_res += 1
                kind = "strict"
            else:
                N1, N2 = norms[e1], norms[e2]
                g = math.gcd(N1, N2)
                r1, r2 = N1 // g, N2 // g
                cof = odd_part(r1 * r2)
                if cof > 1:
                    n_cof += 1
                    kind = "partial"
                else:
                    n_acc += 1
                    kind = "collision"  # equal-odd non-associate or accident
            anatomy.append({
                "p": p, "e1": list(e1), "e2": list(e2),
                "N1": norms[e1], "N2": norms[e2], "kind": kind,
            })

    r_tail = 0
    for rp in res_pairs:
        odd = rp["odd"]
        # factor odd via sympy if small factors known from orbit factors
        # use any factorizations of the two norms
        i1 = e_to_idx[tuple(rp["e1"])]
        fac = factors.get(i1, {})
        if any(p > X_TZ and p % S == 1 for p in fac if odd % p == 0):
            r_tail += 1
            continue
        # fallback: factor odd with sympy (odd part may be large)
        try:
            for p in sp.factorint(odd):
                if p > X_TZ and p % S == 1:
                    r_tail += 1
                    break
        except Exception:
            pass

    summary = {
        "s": S,
        "orbits": len(norms),
        "n_smooth": n_smooth,
        "odd_classes_ge2": len(sizes),
        "equal_odd_pairs": len(cands),
        "R_strict": len(res_pairs),
        "n_classes": len(members),
        "class_sizes": csizes,
        "R_tail": r_tail,
        "tail_pairs": {"strict": n_res, "partial": n_cof, "collision": n_acc},
        "log_s_R": math.log(len(res_pairs)) / math.log(S) if res_pairs else None,
    }
    (DATA / "census.json").write_text(json.dumps({
        "summary": summary,
        "res_pairs": res_pairs,
        "anatomy": anatomy,
    }, indent=2))
    print(f"[census] R_strict={len(res_pairs)} classes={len(members)} "
          f"sizes={csizes[:10]} R_tail={r_tail}", flush=True)
    print(f"[census] tail pairs: strict={n_res} partial={n_cof} "
          f"collision/acc={n_acc}  [{time.time()-t0:.0f}s]", flush=True)
    print(f"[census] log_s R = {summary['log_s_R']}", flush=True)
    return summary


# ---------------------------------------------------------------------------
# Stage 6: Bass coordinates
# ---------------------------------------------------------------------------
def log_embed(coeffs, s):
    out = []
    for a in range(1, s // 2, 2):
        z = np.exp(2j * np.pi * a / s)
        val = sum(c * z**e for e, c in coeffs)
        out.append(np.log(abs(val) + 1e-300))
    return np.array(out)


def poly_coeffs(p):
    return [(e[0], int(c)) for e, c in p.terms()]


def stage_bass():
    t0 = time.time()
    census = json.loads((DATA / "census.json").read_text())
    res_pairs = census["res_pairs"]
    R = Ring(S)
    gens = list(range(3, S // 2, 2))
    one_minus = {a: (Poly(1 - x**a, x, domain=QQ) % R.Phi) for a in [1] + gens}
    inv_1mz = R.inv(one_minus[1])
    etas = {a: R.mul(one_minus[a], inv_1mz) for a in gens}
    M = np.array([log_embed(poly_coeffs(etas[a]), S) for a in gens]).T
    Mpinv = np.linalg.pinv(M)

    hist_inf = defaultdict(int)
    hist_l1 = defaultdict(int)
    fails = 0
    maxc = 0
    for j, rp in enumerate(res_pairs):
        e1, e2 = tuple(rp["e1"]), tuple(rp["e2"])
        k, t = rp["k"], rp["t"]
        target = R.of(tuple((vv * t) % S for vv in e1))
        piw = R.pi if k >= 0 else R.pi_inv
        for _ in range(abs(k)):
            target = R.mul(target, piw)
        u = R.mul(R.of(e2), R.inv(target))
        w = u
        ctot = np.zeros(len(gens), dtype=int)
        is_torsion = False
        for _ in range(16):
            wc = {ee[0]: cc for ee, cc in w.terms()}
            if len(wc) == 1 and abs(list(wc.values())[0]) == 1:
                is_torsion = True
                break
            lu = log_embed(poly_coeffs(w), S)
            c = np.rint(Mpinv @ lu).astype(int)
            if not c.any():
                break
            # clip extreme steps
            if np.max(np.abs(c)) > 8:
                c = np.clip(c, -2, 2)
            ctot += c
            for a, ca in zip(gens, c):
                g = etas[a] if ca < 0 else R.inv(etas[a])
                for _ in range(abs(int(ca))):
                    w = R.mul(w, g)
        if is_torsion:
            m = int(np.max(np.abs(ctot))) if ctot.any() else 0
            hist_inf[m] += 1
            hist_l1[int(np.sum(np.abs(ctot)))] += 1
            maxc = max(maxc, m)
        else:
            fails += 1
        if (j + 1) % 50 == 0 or j + 1 == len(res_pairs):
            print(f"  [bass] {j+1}/{len(res_pairs)} fails={fails} "
                  f"max||c||inf={maxc} [{time.time()-t0:.0f}s]", flush=True)

    summary = {
        "npairs": len(res_pairs),
        "verified": len(res_pairs) - fails,
        "fails": fails,
        "max_c_inf": maxc,
        "hist_inf": dict(sorted(hist_inf.items())),
        "hist_l1": dict(sorted(hist_l1.items())),
        "P3_pass": fails == 0 and maxc <= 2,
    }
    (DATA / "bass.json").write_text(json.dumps(summary, indent=2))
    print(f"[bass] verified={summary['verified']}/{summary['npairs']} "
          f"fails={fails} ||c||_inf hist={summary['hist_inf']} "
          f"P3={'PASS' if summary['P3_pass'] else 'FAIL'} "
          f"[{time.time()-t0:.0f}s]", flush=True)
    return summary


# ---------------------------------------------------------------------------
# Stage 7: Myerson/Barber check at s=128
# ---------------------------------------------------------------------------
def stage_myerson():
    """Exact Myerson/Barber check: min |alpha|_w == 4 sin^2(pi/s).

    Exhaustive over translation-normalized non-forced 4-tuples (0,a,b,c).
    """
    t0 = time.time()
    s = S
    target = 4.0 * math.sin(math.pi / s) ** 2
    z = np.exp(2j * np.pi * np.arange(s) / s)
    places = np.arange(1, s // 2, 2)
    best = 9e9
    arg = None
    n = 0
    for a in range(s):
        for b in range(a, s):
            for c in range(b, s):
                e = (0, a, b, c)
                if is_forced(e, s):
                    continue
                n += 1
                idxs = np.array(e)
                for p in places:
                    v = abs(z[(idxs * int(p)) % s].sum())
                    if 1e-15 < v < best:
                        best, arg = float(v), (e, int(p))
        if (a + 1) % 16 == 0:
            print(f"  [myerson] a={a+1}/{s} scanned={n} best={best:.6e} "
                  f"[{time.time()-t0:.0f}s]", flush=True)
    rel = abs(best - target) / target if target else 9e9
    summary = {
        "s": s,
        "target": target,
        "min_abs": best,
        "min_s2": best * s * s,
        "4pi2": 4 * math.pi ** 2,
        "rel_err": rel,
        "arg": [list(arg[0]), arg[1]] if arg else None,
        "scanned": n,
        "P5_pass": bool(rel < 1e-8),
    }
    (DATA / "myerson.json").write_text(json.dumps(summary, indent=2))
    print(f"[myerson] min={best:.12e} target={target:.12e} "
          f"rel={rel:.3e} min*s^2={best*s*s:.6f} "
          f"P5={'PASS' if summary['P5_pass'] else 'FAIL'} "
          f"[{time.time()-t0:.0f}s]", flush=True)
    return summary


# ---------------------------------------------------------------------------
# Verdicts
# ---------------------------------------------------------------------------
def stage_verdicts():
    level = json.loads((DATA / "levelset.json").read_text())
    census = json.loads((DATA / "census.json").read_text())["summary"]
    bass = json.loads((DATA / "bass.json").read_text())
    myer = json.loads((DATA / "myerson.json").read_text())
    R = census["R_strict"]
    V = level["p>X"]["V"]
    triv = level["p>X"]["triv_V"]
    n_acc = census["tail_pairs"]["collision"]  # may include equal-odd non-assoc
    # V_acc: from anatomy, unexplained with unrelated norms
    anatomy = json.loads((DATA / "census.json").read_text())["anatomy"]
    # True accidents: kind would need finer split; collision with equal odd
    # that aren't associates are "norm-collision" not V_acc.
    # V_acc = pairs sharing a large prime with unrelated (odd) norms.
    # In the census script, "collision" = equal-odd non-associate OR
    # ratio-odd=1 but not in resset. The verify_resonance_census treats
    # cof>1 as partial and else as "accident?". At s=64 the 1 unexplained
    # was equal-odd non-associate (norm-collision). Track separately.
    V_acc_unrelated = 0
    for a in anatomy:
        if a["kind"] == "collision":
            # check if odd parts equal
            o1, o2 = odd_part(a["N1"]), odd_part(a["N2"])
            if o1 != o2:
                V_acc_unrelated += 1

    unfact = []
    if (DATA / "unfactored.json").exists():
        unfact = json.loads((DATA / "unfactored.json").read_text())

    # P1: R ~ 380-420 if s^1.2; fail if s^2-like (~16000)
    pred_12 = S ** 1.2
    pred_sq = (166 / 64 ** 2) * S ** 2  # extrapolate s=64 ratio
    p1_pass = 300 <= R <= 500  # generous around 380-420
    p1_note = f"R={R}, s^1.2={pred_12:.0f}, naive s^2-extrap≈{pred_sq:.0f}"

    p2_pass = (V_acc_unrelated == 0) and (len(unfact) == 0)
    p2_note = (f"V_acc_unrelated={V_acc_unrelated} unfactored={len(unfact)} "
               f"tail={census['tail_pairs']}")

    p3_pass = bass["P3_pass"]
    p3_note = f"max||c||inf={bass['max_c_inf']} fails={bass['fails']}"

    p4_pass = V < triv  # always true if computed; report ratio
    p4_note = f"V={V} triv={triv:.0f} V/triv={V/triv:.2e}"

    p5_pass = myer["P5_pass"]
    p5_note = f"min={myer['min_abs']:.6e} target={myer['target']:.6e}"

    verdicts = {
        "P1": {"pass": p1_pass, "note": p1_note, "R_strict": R},
        "P2": {"pass": p2_pass, "note": p2_note, "V": V},
        "P3": {"pass": p3_pass, "note": p3_note},
        "P4": {"pass": p4_pass, "note": p4_note, "V": V, "triv": triv},
        "P5": {"pass": p5_pass, "note": p5_note},
        "orbits": census["orbits"],
        "X_TZ": X_TZ,
        "levelset_tail": level["p>X"],
        "census": census,
        "unfactored": unfact,
    }
    (DATA / "verdicts.json").write_text(json.dumps(verdicts, indent=2))
    print("\n=== VERDICTS ===", flush=True)
    for k in ("P1", "P2", "P3", "P4", "P5"):
        v = verdicts[k]
        print(f"  {k}: {'PASS' if v['pass'] else 'FAIL'} — {v['note']}",
              flush=True)
    return verdicts


def main(argv):
    DATA.mkdir(parents=True, exist_ok=True)
    stages = argv or ["orbits", "norms", "factor", "levelset",
                      "census", "bass", "myerson", "verdicts"]
    # myerson can run early / parallel — but keep sequential for simplicity
    dispatch = {
        "orbits": stage_orbits,
        "norms": lambda: stage_norms(),
        "factor": stage_factor,
        "levelset": stage_levelset,
        "census": stage_census,
        "bass": stage_bass,
        "myerson": stage_myerson,
        "verdicts": stage_verdicts,
    }
    for st in stages:
        print(f"\n######## STAGE {st} ########", flush=True)
        dispatch[st]()


if __name__ == "__main__":
    main(sys.argv[1:])
