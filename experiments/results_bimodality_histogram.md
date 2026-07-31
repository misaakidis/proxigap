# Task #172 item 1 -- the bimodality histogram (R103.4 Duty 3)

R103.4 Duty 3 registered this decisive test and explicitly left it OPEN: at fixed k,
6 seeds showed apparent clustering into levels ~0.94*m for small integer m, but "with six
seeds and roughly five achievable levels, apparent clustering is exactly what an
unstructured discrete observable produces." The registered test: run ~200 seeds at
k=3,4,5 and histogram the integer numerator m directly (m = lambda_max - second_max,
confirmed against the banked 6-seed data before this run started). Genuine two-branch
structure shows a depleted middle at an *achievable* level; mere discreteness shows a
unimodal quantised histogram.

Cell: n=32, q=3, t=8, p=449 (same as #163/R103.4).

## Memory bug found and fixed mid-run

Running all 200 seeds sequentially in one long-lived process per k leaked memory fast:
RSS reached 4.2/4.2/3.9GB after only ~15 seeds each (three parallel workers combined
approached 12.3GB of the container's 15GB, headroom dropped to 1.9GB before this was
caught and the workers killed). Root cause not fully isolated (candidate:
`census_histogram`'s recursive closure forms a reference cycle needing the cyclic garbage
collector, not simple refcounting, to reclaim each ~1.5GB histogram dict, and GC passes
were not keeping up with the allocation rate). **Fixed** by running each seed's census in
its own OS subprocess -- guarantees OS-level memory reclaim regardless of the leak's actual
cause. Equivalence-tested against the already-checkpointed in-process results for seeds 1-2
(exact match on `m`) before trusting it for the remaining ~590 seeds. Memory stayed flat
(1-4GB total across all three workers) for the rest of the run.

## The histograms (200 seeds each)

```
k=3:  m=0:1  m=1:3  m=2:28  m=3:95  m=4:7  m=5:3  m=6:6  m=7:38  m=8:18  m=12:1
k=4:  m=0:66  m=1:30  m=2:18  m=3:65  m=4:11  m=6:4  m=7:4  m=8:2
k=5:  m=0:112  m=1:44  m=2:13  m=3:26  m=4:5
```

## Verdict, per k

**k=3 -- CLEAR BIMODAL.** Two comparable-mass modes: 123 total at m={2,3} and 56 total at
m={7,8}, separated by a genuinely depleted, *achievable* middle (16 total at m={4,5,6} --
all three levels are populated, just 3.5-8x below the flanking peaks). This meets the
pre-registered criterion exactly ("mass at m=0 and m=4 with a hole at m=2"-shaped pattern,
here at m=2-3 / m=4-6 / m=7-8).

**k=4 -- MODERATE BIMODAL.** Two comparable-height peaks (66 at m=0, 65 at m=3) with a
partial dip (48 at m=1-2 combined) -- a shallower valley than k=3 (valley/min-peak ratio
0.74 vs 0.29) but still two distinguishable modes, not a single quantised decay.

**k=5 -- WEAK / AMBIGUOUS, should NOT be read as confirming bimodality.** Dominated by a
single mode at m=0 (112/200 = 56%), with a local minimum at m=2 (13) and a minor secondary
bump at m=3 (26 -- only 23% of the dominant mode's mass). Technically has "a depleted
middle at an achievable level" in the narrowest reading, but the second population is far
smaller than a comparable second branch -- this looks like a fading shoulder on a
collapsing unimodal distribution, not clean two-branch structure.

## Headline

**The bimodality is partially earned -- clearly at k=3, moderately at k=4, not clearly at
k=5.** This is a graded result, not a single yes/no. R103.4 Duty 3 explicitly parked the
intermittency reading pending this exact test; it is now **discharged at k=3** (clear
two-branch, criterion met exactly as specified) and **k=4** (moderate), while **k=5's
result is genuinely ambiguous** and should not be over-read.

This lines up with #172 item 3's independent p-sweep and #163's own eps-sweep: k=3-4 sits
*inside* the transition band (where #163 found its sharpest single-step collapse, k=3->4),
while k=5 is already past the band's midpoint, closer to the noisy floor. The two-branch
structure looks like a property of the transition region specifically, not a generic
feature of the whole eps-biased domain -- worth stating precisely rather than as a blanket
"the crystal is bimodal" claim.

## Files

- `experiments/r103_bimodality_histogram.py` -- the (subprocess-isolated) sweep script
- `experiments/results_bimodality_histogram.json` -- full histograms, diagnostics, all 600 raw (k,seed,m) triples recoverable from the per-k checkpoint files referenced in the script
