# Task #56 status: adversarial max-over-M search — PARTIAL, no verdict

**Process alive?** No. The container restarted (fresh boot at report time,
`uptime` ~3 min); the `n64_spotcheck.py` process building the n=64
syndrome arrays is gone, along with `experiments/adversarial_max_over_M.py`'s
own process (which had already finished n=32 and was about to attempt n=64
under the old, infeasible dict-based path before being killed and replaced
by the array-based `n64_spotcheck.py`).

**What survived:** `experiments/adversarial_max_over_M_CHECKPOINT.json`,
written incrementally per restart by the census-style script — n=32's
5-restart local search is complete and intact: max Λ_sp found = 4 (see
`results_adversarial_max_over_M.json` for full trajectories). This is the
checkpoint discipline working exactly as intended.

**What was lost:** the n=64 single-M spot check at t*=16. It had finished
building the 601,080,390-entry M-side syndrome array (1889.6s) but never
finished the M^c-side array or the match count when the container
restarted. `n64_spotcheck.py` only wrote its result at the very end (no
incremental checkpoint) — a real gap, now noted for any future long
single-shot (non-per-cell) job: it needs the same incremental-checkpoint
treatment as the census-style scripts, not just a final write.

**Verdict: none possible.** Distinguishing polynomial from exponential
excess needs at least two n values; only n=32 survived. The n=64 point —
which would have been the *first* actual trend test — is gone. Re-running
it (now with incremental checkpointing added) is the natural next step if
this task is revisited, but is not undertaken here given the reprioritized
queue below.

n=128 remains an honest skip (C(64,32) = 1.8e18 at the dominant t*, no
sound reduction identified).
