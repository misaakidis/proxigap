# The corpus `ask` tool missed nine banked results in one session

**2026-09-16.** `[M]` — a tooling finding, recorded so the next session does not repeat the
session that produced it.

**What happened.** Over one working session, `mcp__proxigap-corpus__ask` was queried seven times
on topics squarely inside the banked corpus. **Every call returned `{"hits": [], "closed_nearby":
[], "literature": [], "open_in_quarantine": []}`.** Each answer was in the repo and was found by a
single `grep` immediately afterwards. The tool reports its own coverage as *"36.6% of 402 commits
cited."*

**The nine rediscoveries.** Each was derived from scratch during the session, then found already
banked during the audit that closed it:

| rediscovered | already at |
|---|---|
| `v(e_j) = v₂(N(e_j))` via total ramification | `CHAIN_PAPER.md:1148` |
| the fold is Frobenius, `e_i(T̄) = e_i(T)²` | `CHAIN_PAPER.md:175` §19 `[P]` |
| `v(e_j(T)) = min_i(i + h·v₂(r_i))`, no ties | PROVED/LIVE 2026-09-08; `LOG.md:4250`, `THE_BOOLEAN_CHART.md:1331`, ROUND478 |
| phase `⟺ σ₃(f) = f·H`, `H = e₂+f²` | `SAFETY.md:87` (R697–R699) |
| depth ceiling `30 = 2h−2` at `h=16`, layer `(10,5)` | `THE_BOOLEAN_CHART.md:1404`; exhaustive at commit `97a1a507`, N8 |
| Pell `A²−yB² = ±V_Ū` and `Res(A,B) = ±∏(u_i+u_j)` | `THE_PROOF.md` §3, R521 Lemma A |
| the tiling/descent fails at the second octave | `M.dichotomy_conjecture` REFUTED — *"one octave short"* |
| `e_j` = Schur function of the column shape `(1^j)` = DFT minor | O026 §77 |
| narrow-band Schur-shape nonvanishing scans | terrain where (ZOS)/(THRESH) are already refuted — N1, N2 |

**Why this matters more than the session's mathematics.** The corpus's stated purpose is *"that
was tried, here is where it died."* A retrieval layer that misses `[P]` results published in the
same repository converts that purpose into its opposite: it makes rediscovery the default and
charges a full session for it. Eight of the nine above are `[P]` or `[T]`; one (`depth ceiling at
h=16`) had been made **exhaustive two commits earlier on a sibling branch** and was still
re-measured by sampling.

**Operational rule until the index is fixed `[D]`.** Do not treat an empty `ask` result as
evidence of novelty. Before claiming anything is new, `grep` the tracked `*.md` for the statement
and for two or three of its synonyms, and check `git log --oneline` for the current day. The audit
that produced this note cost four `grep` calls and overturned nine claims.

**Not diagnosed here:** whether the gap is indexing coverage (63.4% of commits uncited), query
translation, or a threshold. That is the fix worth making.
