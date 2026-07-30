# R38.6 descended-category falsifier — K=1 only, 9/12 cells (n=128 lost to a container restart)

`experiments/r38_descended_falsifier.py`. K=1 reduces exactly to this
session's established PTE-pair census (c = 1_A − 1_B for disjoint A,B
is precisely a ‖c‖_∞=1, Σc=0 integer vector; the syndrome condition is
exactly σ(A)=σ(B)). Full K>1 curve (the spec's actual ask, via LLL on
the constraint lattice) is **not implemented** here — no LLL library was
available and a from-scratch implementation was out of scope for this
pass; this delivers only the cheapest, most informative single
checkpoint per R38.6's own framing.

**8/9 completed cells have K\*=1** (a sporadic, non-D'-periodic pair
exists): n16_q1, n16_q2, n32_q1, n32_q2, n32_q3, n64_q1, n64_q2, n64_q3.

**Only n16_q3 shows K\*>1** (no sporadic pair found for any tested t).

**A genuine refinement, not previously isolated**: n16_q3 and n32_q3 are
*both* at the q=D−1 (Newton-forced) boundary (D=4 for both), but they
disagree — n16_q3 stays K\*>1 through t=12, while n32_q3 is clean at
t=4 (0 sporadic pairs) but finds K\*=1 at t=8 (85,152 sporadic pairs).
The exact-zero-sporadics property at q=D−1 holds cleanly at t=D (a
single block) but does **not** automatically persist at t=2D (a union
of two blocks) in the same q=D−1 regime — new information.

**Honest scope**: the three n=128 cells were lost to a container restart
mid-run (this session saw several); not re-attempted given the queue
backlog. A design flaw was also caught and fixed mid-run: the original
script kept sweeping t even after K\*=1 was already established for a
cell, risking unbounded runtime as sporadic-pair counts explode with t
at weak q — fixed to stop at the first hit (no information lost, just
wasted compute avoided).

Results: `experiments/results_r38_descended_falsifier.json`.
