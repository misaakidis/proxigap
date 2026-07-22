#!/usr/bin/env python3
"""
Trust metrology of crystalware networks: the quantitative theory of doubt
propagation, attenuation, and regeneration.

Companion to notes/crystalware_trust_metrology.md. Grounds four computable claims:

  MODEL A  THE ATTENUATION LAW (exact). Soundness error composes by the UNION BOUND:
           doubt (eps) adds LINEARLY across composition hops. The natural unit is the
           SOUNDNESS BIT lambda = -log2(eps). In the bit domain the composition of two
           certainties is a LOG-SUM-EXP / soft-min (exactly dB power addition):
               lambda(A||B) = -log2(2^-lambda_A + 2^-lambda_B).
           Two equal hops lose exactly 1 bit; k equal hops lose log2(k) bits. Computed
           exactly and checked against the closed form.

  MODEL B  THE REPEATER / OPTIMAL-RELAY-PLACEMENT optimization (fiber analogue). A chain
           of T composition hops. Forwarding accumulates doubt AND representation size
           (verification cost grows with un-recondensed segment length). Re-proving
           (recursion) resets size to O(1) but costs proving work W and adds its OWN
           soundness error eps_rec (the amplifier's noise figure). Minimize total system
           cost = proving + verification over the repeater spacing s, SUBJECT TO an
           end-to-end soundness floor lambda_target. Interior optimum s* = sqrt(2W/c_v)
           (the classic span-loss-vs-amplifier-count sqrt law); soundness is the SNR
           constraint that can move it. Numeric table, no plotting.

  MODEL C  DOUBT-DISTANCE ROUTING with reset stations (the gas-station reduction). Doubt
           is additive in the LINEAR (eps) coordinate -> shortest-path certainty routing
           is well-defined (Dijkstra on eps). Recursion nodes RESET the accumulated doubt
           to eps_rec at cost W -> the network is shortest-path WITH refuel stations,
           exactly Khuller-Malekian-Mestre "To Fill or not to Fill: The Gas Station
           Problem" (poly-time). We solve a small instance by DP: min re-proof count
           keeping accumulated doubt under the tank capacity eps_target.

  MODEL D  NETWORK-WIDE GRINDING. Per quench point the FS energy-barrier PROP
           (Block-Garreta): eps_FS(hop) <= B_hop * eps_RBR(hop). Across m independent
           transcripts the adversary's re-rolls ADD (union bound over all attempts):
           network barrier erosion = log2(sum_i B_i) bits, NOT sum_i log2(B_i). Splitting
           a fixed total budget across nodes buys nothing except concentrating it at the
           weakest (largest eps_RBR) node. Computed for a heterogeneous network.

python3, stdlib only. Deterministic; prints tables and writes JSON to scratchpad.
"""

import json
import math
import os
import time

OUT = os.path.join(
    "/tmp/claude-0/-home-user-proxigap/b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad",
    "trust_metrology.json",
)
R = {"meta": {"started": time.strftime("%Y-%m-%d %H:%M:%S")}}


def dump():
    with open(OUT, "w") as f:
        json.dump(R, f, indent=2)


def bits(eps):
    return float("inf") if eps <= 0 else -math.log2(eps)


def eps_of(lam):
    return 2.0 ** (-lam)


# ---------------------------------------------------------------------------
# MODEL A -- the attenuation law, exact.
# ---------------------------------------------------------------------------
def compose_bits(lams):
    """End-to-end soundness bits of a chain of hops with per-hop bits `lams`,
    composed by the union bound (eps adds). = -log2(sum 2^-lam_i)."""
    eps = sum(eps_of(l) for l in lams)
    return bits(eps)


def modelA():
    rows = []
    # (1) k equal hops of lambda0 bits: exact loss = log2(k).
    lam0 = 30.0
    for k in (1, 2, 3, 4, 8, 16, 100, 1024):
        lam_end = compose_bits([lam0] * k)
        rows.append(
            {
                "case": f"{k} equal hops @ {lam0:.0f} bits",
                "k": k,
                "lambda_end": round(lam_end, 4),
                "loss_bits": round(lam0 - lam_end, 4),
                "predicted_loss_log2k": round(math.log2(k), 4),
            }
        )
    # (2) the marginal ("dB addition") law: adding a hop of lambda_new to an
    #     accumulated lambda_acc costs  log2(1 + 2^{lambda_acc - lambda_new}).
    marginal = []
    for lam_acc, lam_new in [(30, 30), (30, 33), (30, 40), (30, 20), (30, 10)]:
        lam_after = compose_bits([lam_acc, lam_new])
        marginal.append(
            {
                "lambda_acc": lam_acc,
                "lambda_new_hop": lam_new,
                "lambda_after": round(lam_after, 4),
                "marginal_loss_bits": round(lam_acc - lam_after, 4),
                "closed_form": round(math.log2(1 + 2 ** (lam_acc - lam_new)), 4),
            }
        )
    R["modelA_attenuation_law"] = {
        "law": "union bound: eps_total = sum eps_i; soundness bits lambda=-log2(eps); "
        "chain compose = -log2(sum 2^-lambda_i) (log-sum-exp = dB power addition)",
        "equal_hops": rows,
        "marginal_dB_addition": marginal,
        "reading": "k equal hops lose EXACTLY log2(k) bits (mild, logarithmic). Two equal "
        "hops = +1 bit of doubt (the doubt-channel's +3dB). A hop much stronger than the "
        "accumulator adds ~0 (2^{acc-new}->0).",
    }
    dump()


# ---------------------------------------------------------------------------
# MODEL B -- optimal relay (recursion) placement. Fiber amplifier-spacing law.
# ---------------------------------------------------------------------------
def modelB0_size_not_soundness():
    """HONEST HEADLINE, made computable. Recursion is a SIZE repeater, not a SOUNDNESS
    repeater. Whether an upstream chain of T hops is FORWARDED whole or RE-PROVEN r times,
    the end-to-end soundness carries the SAME union-bounded base error T*eps0 -- re-proving
    only ADDS its own r*eps_rec and never scrubs inherited doubt (a recursive proof
    re-ATTESTS 'a valid-looking proof existed', it does not re-EXAMINE the original witness,
    so it cannot remove the inner soundness error). What recursion DOES reset is the
    representation/verification size, from O(segment length) to O(1). This is where the
    optical-repeater metaphor of crystalware_transfer.md must be fenced: an optical/digital
    repeater re-decides each bit against a threshold and genuinely removes noise; a proof
    repeater cannot. Table: forward-only vs recurse-every-s, same T, showing (lambda_end,
    max un-condensed size)."""
    T, lam0, eps_rec_bits = 1024, 40.0, 30.0
    eps0, eps_rec = eps_of(lam0), eps_of(eps_rec_bits)
    rows = []
    for s in (T, 256, 64, 16, 4, 1):  # s=T is forward-only (no repeater); s=1 recurse every hop
        r = T / s
        eps_end = T * eps0 + (r if s < T else 0) * eps_rec  # forward-only adds no eps_rec
        rows.append({
            "spacing_s": s,
            "mode": "forward-only" if s == T else f"recurse every {s}",
            "n_repeaters": int(r) if s < T else 0,
            "lambda_end": round(bits(eps_end), 4),
            "base_error_term_lambda": round(bits(T * eps0), 4),
            "max_uncondensed_size": s,  # O(1) root after each repeater; segment grows to s
        })
    R["modelB0_size_not_soundness"] = {
        "claim": "recursion resets SIZE (O(1) root) but not SOUNDNESS (inherited T*eps0 is "
        "carried, never scrubbed); re-proving only adds its own r*eps_rec.",
        "T": T, "lambda0": lam0, "eps_rec_bits": eps_rec_bits,
        "rows": rows,
        "reading": "Every row carries the identical base-error term -log2(T*eps0)="
        f"{round(bits(T*eps0),3)} bits. Forward-only achieves it with NO added recursion "
        "noise but max size T; recursing adds r*eps_rec noise and buys only size = s. So "
        "soundness is monotone non-improving along a chain regardless of re-proving -- the "
        "repeater regenerates the packet's SIZE, not its certainty. The transfer note's "
        "'recursion regenerates certainty' is precise only for representation, not soundness.",
    }
    dump()


def modelB(label, T=4096, lam0=40.0, W=1.0, c_v=1e-4, eps_rec_bits=30.0, lam_target=27.0):
    """
    Chain of T composition hops, per-hop base error eps0 = 2^-lam0.
    Repeaters every s hops -> r = T/s recursion proofs.

    End-to-end doubt (honest union bound; recursion CARRIES inner error and ADDS its own):
        eps_end(s) = T*eps0            (every base error is carried, always)
                   + (T/s)*eps_rec     (each repeater adds its own soundness error)
    -> re-proving NEVER improves soundness; it only spends eps_rec. Soundness prefers
       LARGE s. Size/verification prefers SMALL s. That tension is the whole optimization.

    Cost model (fiber-faithful):
        proving cost      = W * (T/s)                (one recursion proof per repeater)
        verification cost = c_v * T * s / 2          (aggregate size ramps 1..s per segment,
                                                       averaged over T hops)
        total(s) = W*T/s + c_v*T*s/2   -> interior optimum s* = sqrt(2W/c_v).

    Constraint: eps_end(s) <= 2^-lam_target  (the SNR / soundness floor).

    We run two regimes: (i) soundness-SLACK, where the base attenuation leaves head-room and
    the unconstrained sqrt-law optimum s* is FEASIBLE (interior optimum realized); (ii)
    soundness-BINDING, where base attenuation nearly exhausts the budget and the floor pushes
    the optimum to the largest-spacing (fewest-amplifiers) corner.
    """
    eps0 = eps_of(lam0)
    eps_rec = eps_of(eps_rec_bits)
    eps_target = eps_of(lam_target)

    def eps_end(s):
        r = T / s
        return T * eps0 + r * eps_rec

    def cost(s):
        return W * (T / s) + c_v * T * s / 2.0

    s_star_cost = math.sqrt(2 * W / c_v)  # unconstrained cost optimum

    # soundness floor: eps_end(s) <= eps_target.
    # T*eps0 + (T/s)*eps_rec <= eps_target  ->  s >= T*eps_rec / (eps_target - T*eps0)
    base_floor = T * eps0  # attenuation from forwarding alone
    feasible_base = base_floor < eps_target
    if feasible_base:
        s_min_sound = T * eps_rec / (eps_target - base_floor)
    else:
        s_min_sound = float("inf")  # base attenuation alone already blows the budget

    rows = []
    for s in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
        if s > T:
            continue
        r = T / s
        ee = eps_end(s)
        rows.append(
            {
                "spacing_s": s,
                "n_repeaters": round(r, 2),
                "proving_cost": round(W * r, 4),
                "verify_cost": round(c_v * T * s / 2.0, 4),
                "total_cost": round(cost(s), 4),
                "lambda_end": round(bits(ee), 3),
                "meets_floor": bits(ee) >= lam_target,
            }
        )

    # Optimal feasible spacing: minimize cost subject to soundness floor.
    # cost is convex in s (min at s_star_cost). soundness gives s >= s_min_sound.
    # feasible s in [s_min_sound, T]. pick the feasible s minimizing cost.
    best = None
    for row in rows:
        s = row["spacing_s"]
        if row["meets_floor"]:
            if best is None or row["total_cost"] < best["total_cost"]:
                best = row

    R.setdefault("modelB_optimal_relay", {})[label] = {
        "params": {"T": T, "lambda0": lam0, "W": W, "c_v": c_v,
                   "eps_rec_bits": eps_rec_bits, "lambda_target": lam_target},
        "s_star_cost_unconstrained_sqrt2W_over_cv": round(s_star_cost, 3),
        "base_attenuation_lambda_no_repeaters": round(bits(base_floor), 3),
        "soundness_feasible_at_all": feasible_base,
        "s_min_from_soundness": (round(s_min_sound, 3) if math.isfinite(s_min_sound) else None),
        "sweep": rows,
        "optimal_feasible_spacing": best,
        "regime": ("SLACK: s* feasible, interior sqrt-law optimum realized"
                   if (feasible_base and s_min_sound <= s_star_cost)
                   else "BINDING: soundness floor overrides the cost optimum, pushed to corner"),
        "reading": "Cost optimum s*=sqrt(2W/c_v) balances proving vs verification (the fiber "
        "amplifier-spacing sqrt law). Soundness is a FLOOR: re-proving only adds eps_rec, so "
        "the floor bounds spacing from BELOW (too many noisy amplifiers break the SNR). "
        "Optimal = cheapest spacing that still meets the floor. If s_min_sound <= s*, the "
        "interior optimum is realized; else the floor pushes to the largest-spacing corner.",
    }
    dump()


# ---------------------------------------------------------------------------
# MODEL C -- doubt-distance routing with reset (recursion) stations.
# The gas-station problem: min re-proofs s.t. accumulated doubt stays under the tank.
# ---------------------------------------------------------------------------
def modelC():
    """
    Path v0 -> v1 -> ... -> v_n. Traversing edge i ADDS doubt delta_i (eps units)
    to the tank. Tank capacity U = eps_target (running out = certificate no longer
    meets the soundness floor). At a node you MAY re-prove: reset accumulated doubt
    to eps_rec (the recursion floor), paying cost W. Goal: reach the sink with min
    total re-proofs (min proving work) without the tank ever exceeding U.

    This is EXACTLY Khuller-Malekian-Mestre's gas station problem (refuel = re-prove,
    fuel consumed on an edge = doubt added, tank = doubt budget). Poly-time.
    DP over nodes tracking (min_reproofs, resulting accumulated doubt) frontier.
    """
    lam_edge = [25, 25, 26, 25, 27, 25, 26, 25, 25, 26]  # per-edge soundness bits
    deltas = [eps_of(l) for l in lam_edge]
    lam_target = 24.0
    U = eps_of(lam_target)         # tank capacity (max tolerated accumulated doubt)
    eps_rec = eps_of(32.0)         # re-proof resets doubt to this floor
    n = len(deltas)

    INF = float("inf")
    # state after node i: dict mapping (rounded) accumulated-doubt -> min reproofs.
    # start at node 0 with doubt 0, 0 reproofs.
    frontier = [(0.0, 0)]  # (accumulated eps, reproofs)
    reproof_positions = []
    for i in range(n):
        d = deltas[i]
        nxt = []
        for acc, rp in frontier:
            new_acc = acc + d
            if new_acc <= U:                       # forward without re-proving
                nxt.append((new_acc, rp, False))
            # re-prove AT node i (before traversing? after?). Model: re-prove at the
            # node then traverse the edge. Re-proof resets to eps_rec, then add edge.
            reproofed = eps_rec + d
            if reproofed <= U:
                nxt.append((reproofed, rp + 1, True))
        # keep Pareto frontier: for each doubt level, min reproofs (and vice versa).
        # prune dominated: lower doubt AND lower/equal reproofs dominates.
        nxt_sorted = sorted(set((round(a, 15), r) for a, r, _ in nxt))
        pruned = []
        best_rp = INF
        for a, r in nxt_sorted:  # ascending doubt; keep only strictly-improving reproofs
            if r < best_rp:
                pruned.append((a, r))
                best_rp = r
        frontier = pruned

    if not frontier:
        result = {"feasible": False}
    else:
        min_reproofs = min(r for _, r in frontier)
        final_doubt = min(a for a, r in frontier if r == min_reproofs)
        result = {
            "feasible": True,
            "min_reproofs": min_reproofs,
            "final_lambda": round(bits(final_doubt), 3),
            "proving_work_units": min_reproofs,  # W=1 each
        }
    # for intuition: how far could you go with ZERO reproofs?
    acc = 0.0
    reach = 0
    for i in range(n):
        if acc + deltas[i] <= U:
            acc += deltas[i]
            reach += 1
        else:
            break

    R["modelC_doubt_routing_gas_station"] = {
        "edges_lambda": lam_edge,
        "lambda_target_tank": lam_target,
        "reproof_floor_bits": 32.0,
        "reduction": "Khuller-Malekian-Mestre gas station: refuel=re-prove, fuel=doubt, "
        "tank=doubt budget. Doubt is additive in eps -> Dijkstra/DP well-defined; "
        "recursion nodes are refuel stations (reset to eps_rec). Poly-time.",
        "hops_before_forced_reproof_no_recursion": reach,
        "result": result,
        "reading": "Additive-in-eps means max-certainty routing is shortest-path; reset "
        "stations turn it into the gas-station problem (poly-time). Doubt-distance in the "
        "eps coordinate is a genuine metric (nonneg, additive along paths).",
    }
    dump()


# ---------------------------------------------------------------------------
# MODEL D -- network-wide grinding budget (energy-barrier PROP per quench point).
# ---------------------------------------------------------------------------
def modelD():
    """
    m nodes, each an FS quench point with round-by-round error eps_RBR[i]. Node i grinds
    with budget B[i] (re-rolls). Block-Garreta per hop: eps_FS(i) <= B[i]*eps_RBR[i].
    For a single false statement to reach the sink, the adversary defeats SOME hop's
    soundness -> union bound over hops:
        eps_network <= sum_i B[i]*eps_RBR[i].
    Homogeneous case (eps_RBR[i]=eps, B[i]=B): eps_net <= m*B*eps -> erosion = log2(m*B)
        = log2(sum_i B_i) bits. NOT sum_i log2(B_i).
    So grinding attempts ADD (in bits: log2 of the SUMMED budget); splitting a fixed total
    budget across nodes gains nothing except CONCENTRATION at the weakest (largest eps_RBR).
    """
    eps_rbr_bits = [40, 40, 40, 40]        # homogeneous
    B = [1024, 1024, 1024, 1024]
    eps_net = sum(b * eps_of(l) for b, l in zip(B, eps_rbr_bits))
    homo = {
        "eps_rbr_bits": eps_rbr_bits,
        "B_per_node": B,
        "sum_B": sum(B),
        "erosion_bits_network": round(math.log2(sum(B)), 3),
        "sum_of_per_node_log2B (the WRONG additive-in-bits answer)":
            round(sum(math.log2(b) for b in B), 3),
        "lambda_network": round(bits(eps_net), 3),
        "single_node_same_total_budget_lambda":
            round(bits(sum(B) * eps_of(40)), 3),
        "note": "network erosion = log2(sum B) = 12 bits (=log2(4096)), identical to "
        "spending the whole 4*1024 budget at ONE node. Per-node-log2 summed (40) OVER-counts "
        "-- grinding does NOT compound per node; only total re-rolls matter.",
    }

    # heterogeneous: adversary should concentrate budget at the weakest node.
    eps_rbr_bits_h = [30, 40, 45, 50]      # node 0 is weakest (largest eps_RBR)
    total_budget = 4096
    # spread evenly
    Be = [total_budget // 4] * 4
    eps_even = sum(b * eps_of(l) for b, l in zip(Be, eps_rbr_bits_h))
    # concentrate all at weakest
    Bc = [total_budget, 0, 0, 0]
    eps_conc = sum((b if b else 1) * eps_of(l) if b else 0.0
                   for b, l in zip(Bc, eps_rbr_bits_h))
    eps_conc = total_budget * eps_of(30)
    hetero = {
        "eps_rbr_bits": eps_rbr_bits_h,
        "total_budget": total_budget,
        "spread_even_lambda": round(bits(eps_even), 3),
        "concentrate_at_weakest_lambda": round(bits(eps_conc), 3),
        "reading": "with heterogeneous eps_RBR the adversary concentrates its whole budget "
        "at the WEAKEST quench point (largest eps_RBR). Defense: the network soundness floor "
        "is set by min_i (lambda_RBR(i)) minus log2(total grinding budget). Harden the "
        "weakest hop, or raise its grinding PoW zeta.",
    }
    R["modelD_network_grinding"] = {
        "prop": "per quench point eps_FS<=B*eps_RBR (Block-Garreta energy barrier). "
        "Network union bound: eps_net <= sum_i B_i*eps_RBR_i.",
        "homogeneous": homo,
        "heterogeneous": hetero,
        "budget_law": "network-wide grinding budget: erosion = log2(sum_i B_i) bits "
        "(total re-rolls), concentrated at the weakest eps_RBR node.",
    }
    dump()


if __name__ == "__main__":
    t0 = time.time()
    print("MODEL A: the attenuation law (union bound = dB doubt addition)")
    modelA()
    for r in R["modelA_attenuation_law"]["equal_hops"]:
        print(f"  {r['k']:5d} hops: loss={r['loss_bits']:.3f} bits  "
              f"(predicted log2(k)={r['predicted_loss_log2k']:.3f})")

    print("\nMODEL B0: recursion is a SIZE repeater, not a SOUNDNESS repeater")
    modelB0_size_not_soundness()
    for r in R["modelB0_size_not_soundness"]["rows"]:
        print(f"  {r['mode']:>18s}: lambda_end={r['lambda_end']:.3f}  "
              f"max_size={r['max_uncondensed_size']:5d}  (base term "
              f"{r['base_error_term_lambda']:.3f} bits, identical everywhere)")

    print("\nMODEL B: optimal relay/recursion placement (fiber amplifier spacing)")
    # regime (i): soundness-SLACK -> interior sqrt-law optimum realized
    modelB("slack", T=1024, lam0=45.0, W=1.0, c_v=1e-4, eps_rec_bits=40.0, lam_target=30.0)
    # regime (ii): soundness-BINDING -> floor overrides, pushed to fewest-amplifiers corner
    modelB("binding", T=4096, lam0=40.0, W=1.0, c_v=1e-4, eps_rec_bits=30.0, lam_target=27.0)
    for lab in ("slack", "binding"):
        b = R["modelB_optimal_relay"][lab]
        print(f"  [{lab}] {b['regime']}")
        print(f"    s*_cost=sqrt(2W/c_v)={b['s_star_cost_unconstrained_sqrt2W_over_cv']}  "
              f"s_min_sound={b['s_min_from_soundness']}  "
              f"optimal spacing s={b['optimal_feasible_spacing']['spacing_s']} "
              f"(cost={b['optimal_feasible_spacing']['total_cost']}, "
              f"lambda_end={b['optimal_feasible_spacing']['lambda_end']})")

    print("\nMODEL C: doubt-distance routing with reset stations (gas station)")
    modelC()
    c = R["modelC_doubt_routing_gas_station"]
    print(f"  hops before forced re-proof (no recursion): "
          f"{c['hops_before_forced_reproof_no_recursion']}")
    print(f"  gas-station optimum: {c['result']}")

    print("\nMODEL D: network-wide grinding budget")
    modelD()
    d = R["modelD_network_grinding"]
    print(f"  homogeneous: erosion = {d['homogeneous']['erosion_bits_network']} bits "
          f"= log2(sum B); per-node-log2 summed would (wrongly) say "
          f"{d['homogeneous']['sum_of_per_node_log2B (the WRONG additive-in-bits answer)']}")
    print(f"  heterogeneous: even={d['heterogeneous']['spread_even_lambda']} vs "
          f"concentrate-at-weakest={d['heterogeneous']['concentrate_at_weakest_lambda']} bits")

    R["meta"]["elapsed_sec"] = round(time.time() - t0, 3)
    dump()
    print(f"\ndone in {R['meta']['elapsed_sec']}s -> {OUT}")
