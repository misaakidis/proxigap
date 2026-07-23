#!/usr/bin/env python3
"""
Driver for THE decisive SDP-3 read-out (parked <SDP-3>). Runs the degree-6 character
Lasserre COUNT SDP (sos6_character_sdp.build_and_solve) at levels 1,2,3 for p in {97,17},
CHECKPOINTING each (p,level) result to JSON immediately so a container restart cannot lose it.

Decisive signal (sos6_character_sdp.py READ-OUT):
  levels t=1,2 VACUOUS (value ~ ceiling C(16,6)=8008), predicted by non-localisation [THM];
  a DROP only at t=3 (p=97 death: value -> true-count scale ~3, while p=17 gas-alive stays high)
  = first sighting of a positivity-based arithmetic bound = the SOS route CAN see gas-death.
  No drop at t=3 = the last unexcluded collective class is quiet on this channel.

anchor_psd=True (the full U-L PSD tightening) is the load-bearing constraint for the drop.
p=97 (the death case) is run FIRST at each level.
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sos6_character_sdp as S

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sdp3_decisive_results.json")
N, M, W = 16, 6, 3
CEIL = 8008  # C(16,6)

def load():
    if os.path.exists(OUT):
        try: return json.load(open(OUT))
        except Exception: return {}
    return {}

def save(d):
    tmp = OUT + ".tmp"; json.dump(d, open(tmp, "w"), indent=1); os.replace(tmp, OUT)

def main():
    results = load()
    # ground truth per prime (fast; C(16,6)=8008 subsets)
    gt = {}
    for p in (97, 17):
        g = S.ground_truth(p, N, M, W)
        gt[p] = g
        print(f"[gt] p={p}: Lambda_max={g['Lmax']} at z in {g['zmax'][:3]}", flush=True)

    # run p=97 (death) first, then p=17 (alive); levels ascending
    for level in (1, 2, 3):
        for p in (97, 17):
            key = f"p{p}_L{level}"
            if key in results and results[key].get("value") is not None:
                print(f"[skip] {key} already done: {results[key]['value']}", flush=True)
                continue
            g = gt[p]; pts = g["pts"]
            z = g["zmax"][0]  # the argmax syndrome
            coeffs = S.reduced_coeffs(pts, p, W)
            # solver params: looser for the heavy level-3 cone; tight for cheap 1,2
            eps = 1e-4 if level <= 2 else 1e-3
            mi = 50000 if level <= 2 else 12000
            print(f"[run] {key}: level={level} p={p} z={z} (Nb will be "
                  f"{[17,137,697][level-1]}); solving...", flush=True)
            t0 = time.time()
            try:
                r = S.build_and_solve(p, N, M, W, z, level, pts, coeffs,
                                      use_syndrome=True, anchor_psd=True,
                                      solver="SCS", eps=eps, max_iters=mi, verbose=False)
            except Exception as ex:
                r = dict(value=None, status=f"EXC:{ex}")
            r.update(p=p, level=level, z=list(z), Lambda_max=g["Lmax"], ceiling=CEIL,
                     wall_time=round(time.time() - t0, 1))
            # the interpretable ratios
            if r.get("value") is not None:
                r["value"] = round(r["value"], 3)
                r["frac_of_ceiling"] = round(r["value"] / CEIL, 4)
                r["dropped"] = bool(r["value"] < 0.5 * CEIL)  # crude drop flag
            results[key] = r
            save(results)  # CHECKPOINT
            print(f"[done] {key}: value={r.get('value')} status={r.get('status')} "
                  f"frac_ceil={r.get('frac_of_ceiling')} time={r.get('wall_time')}s", flush=True)

    # summary
    print("\n=== SDP-3 DECISIVE SUMMARY ===", flush=True)
    print(f"{'cell':<10}{'value':>10}{'ceiling':>9}{'true':>6}{'frac_ceil':>11}{'status':>14}", flush=True)
    for level in (1, 2, 3):
        for p in (97, 17):
            r = results.get(f"p{p}_L{level}", {})
            print(f"p{p} L{level:<5}{str(r.get('value')):>10}{CEIL:>9}"
                  f"{str(r.get('Lambda_max')):>6}{str(r.get('frac_of_ceiling')):>11}"
                  f"{str(r.get('status'))[:13]:>14}", flush=True)
    # verdict heuristic
    v3_97 = results.get("p97_L3", {}).get("value")
    v3_17 = results.get("p17_L3", {}).get("value")
    v2_97 = results.get("p97_L2", {}).get("value")
    print("\nVERDICT HEURISTIC:", flush=True)
    print(f"  level-2 vacuous? p97_L2={v2_97} (expect ~{CEIL})", flush=True)
    print(f"  level-3 drop at death? p97_L3={v3_97} vs p17_L3={v3_17} "
          f"(positive signal: p97_L3 << p17_L3 and << ceiling)", flush=True)
    print("wrote", OUT, flush=True)

if __name__ == "__main__":
    main()
