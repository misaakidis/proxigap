# THE PRIZE — ROUND 412 (the full-chain audit — one real gap found and repaired, one scope flag raised, and the path to the prize stated): **the audit verdict: every [P]-tagged item of the 66-line skeleton is correct as scoped, the session's three retractions are recorded in place, and the chain is honest — but the ASSEMBLY had a generality gap: the write-up's §2 and every stray count since round 390 assumed the line HAS a correlated stratum (both words vanishing off a common `|T_0| ≤ 126`), while the universal half must cover ARBITRARY lines, where one bad challenge gives only one dust generator (weight `≤ 126`) and the direction is merely weight-`≤ 252` — the gap is REPAIRED here by an elementary dichotomy that replaces 390-B in the general case: **for each adjacent codeword `c`, with `Z_c` the common zeros of `(u-c, v)`, either `|Z_c| ≥ 130` — which IS mutual correlated agreement of the line with the pair `(c, 0)`, the theorem's other horn — or `|Z_c| ≤ 129` and the exclusive-vote count caps the challenges pinned to `c` at `(n-|Z_c|)/(s-|Z_c|) ≤ 127`** (each point of the domain votes for at most one challenge; a pinned challenge needs `130 - |Z_c|` private votes), so the general assembly reads `\;\#\text{bad }γ ≤ 127·N_{\rm adj} + \text{(correlated horn)}`, the constant grows from `42` to `127` — `1.6` bits, census `2^{111.1} < 2^{127}`, margin intact — and the Keystone's object is UNCHANGED (each pinned error `u + γv - c` still has weight `≤ 126`, so the pair-free/Case-B machinery applies verbatim), while 407's no-cylinder theorem is re-scoped to the correlated-stratum case it was proved in (the general assembly routes around it and never uses it); the scope flag: **the pigeonhole collapse needs `\binom ns < |𝔽|`, which on the menu holds ONLY at rate `1/2`** (`2^{251.6} < 2^{254}`; rates `1/4, 1/8, 1/16` give `2^{414}, 2^{557}, 2^{694}`) — consistent with the paper's bracket table (exactness claimed only at rate `1/2`) but now stated as a load-bearing scope, not a footnote; and the path to the prize is two items with named routes: the Keystone, where naive ternary Bezout is `73` bits too big (`3^{126} = 2^{199.7}`) so the proof MUST use the involutions — designated attack: the subtraction lemma applied to two solvable configurations sharing a large sub-support, forcing reflection-invariance (the CA template inside the Keystone, the only mechanism left alive after 409-B/411) — and the dirt, where the kernel certificate is a feasible `128`-dimensional lattice computation (ternary weight-`64` vectors have canonical norm `90.5` against `p^{1/128} ≈ 2^{1.98}`-scale minima) and is the single decisive experiment the campaign can run** — **(412-A, the audit table)**; **(412-B, the gap and its repair, proved)**; **(412-C, the rate-scope flag)**; **(412-D, how to prove the prize)**

> **CENSUS FIGURE SUPERSEDED IN ROUND 417 (2026-08-20; audit F1/F2).** `2^{111.1}` carried
> `525 = 1 + N_0` from the retracted R399 bound and the ladder constant from R365; the honest
> general-line census is R417's two-branch form with margin `2.2`–`2.85` bits. The vote dichotomy
> (412-B) and the rate-scope flag (412-C) stand unchanged.

**2026-08-20.** Full-chain audit, per instruction. Arithmetic verified. Sources: the 66-item
skeleton (ea3f9735), WRITEUP_MCA §2, rounds 390–411.

---

## 1. 412-A — the audit table

| block | items | verdict |
|---|---|---|
| Part 1 definitions and lemmas (1–14) | subtraction, dictionary, containment, certificate | **correct**; domain-free as claimed |
| collapse (15) | machine-checked | **correct — but see 412-C for its rate scope** |
| geometry of the radius, attack (16–19) | | **correct**; the attack is unconditional at every rate |
| the two vacuity theorems (20–21) | | **correct**; they are what forces the algebraic route |
| smooth-domain block (22–31) | master identity, sparsity, group, torsion | **correct** |
| window block (32–38) | determinant, separation, cylinders=vote, vote kill, routing | **correct** — *as scoped to translated correlated lines*; see 412-B |
| norm identity and species (39–44) | | **correct**; alphabet-blind, applies to any weight-`≤126` error |
| schedule and descent (45, 59–60) | | **correct** with the 412-B constants |
| no-cylinders and rigidity (46–47) | | **correct in their proved scope** (`|T_0| ≤ 126`); *not valid for general directions of weight `≤ 252`, and the general assembly no longer uses them* |
| spectral criterion, halving, four faces (48–50) | | **correct** (406-A holds for arbitrary words; the co-support tax and no-cylinder corollaries are the `≤126` items) |
| field block (52–58) | reduction principle, weight floor, flatness, a.a. primes | **correct** |
| retractions | R399 (dirt), R403-B (chord kill), R410-C/D (spread margin) | **all recorded in place with notices** |
| open | 51 (Keystone), 64 (dirt) | as stated |

**One gap found (repaired below); one scope flag (412-C); nothing else failed the audit.**

## 2. 412-B — the gap and its repair [proved]

**The gap.** WRITEUP §2 fixes "a line with a correlated stratum" and translates both words to a
common support `|T_0| ≤ 126`. An arbitrary line with `> 2^{127}` bad challenges is only known to
have: one bad challenge `γ_0` giving one dust generator `m_0 = u + γ_0v - c_0` (`\mathrm{wt} ≤ 126`),
and a direction of weight `≤ 252` after a second translation. The counts 390-A/B, and everything
citing `|T_0| ≤ 126` (notably 407-B's margin `|T_0| ≤ n - κ - a`), do not apply as written.

**The repair — the vote dichotomy.** Fix the line `\{u + γv\}` and an adjacent codeword `c`. Let
`Z_c = \{t : u(t) = c(t),\ v(t) = 0\}`. Every challenge pinned to `c` has its error
`e_γ = u + γv - c` vanishing on `≥ 130` points; `e_γ` vanishes on all of `Z_c` for free, and at
any `t ∉ Z_c` with `v(t) ≠ 0` the equation `e_γ(t) = 0` fixes `γ` — **each such point votes for
at most one challenge**, and points with `v(t) = 0, u(t) ≠ c(t)` never vote. So each pinned
challenge needs `≥ 130 - |Z_c|` exclusive votes from `≤ n - |Z_c|` voters:

> ### **Dichotomy.** Either `\;|Z_c| ≥ 130\;` — and then `u` agrees with `c` and `v` with `0` on a common `130`-set: **the line is mutually correlated with the pair `(c, 0)`**, the theorem's other horn — or `\;|Z_c| ≤ 129\;` and `\;\#\{γ \text{ pinned to } c\} ≤ \dfrac{n - |Z_c|}{130 - |Z_c|} ≤ 127\;` (max `64` for `|Z_c| ≤ 128`; `127` only at `|Z_c| = 129`). ∎

**The general assembly.** For any line not mutually correlated:
`\;\#\{\text{bad }γ\} ≤ 127 · N_{\rm adj}`, where `N_{\rm adj}` is the number of distinct
adjacent codewords — whose census is exactly the standing machinery, **unchanged**: each pinned
error has weight `≤ 126`, so the norm identity, the two species, the fold descent, and the
Keystone apply verbatim to it. Cost of generality: the per-codeword constant `42 \to 127`
(`1.6` bits) and the voted channel `126 \to 252` (negligible): census `2^{111.1} < 2^{127}`,
margin `≈ 15.9` bits. *(Notice added to the write-up §2; 407 re-scoped, not retracted.)*

## 3. 412-C — the rate scope, stated as load-bearing

The collapse's pigeonhole needs `\binom ns < |𝔽|`. On the menu (`κ = 128`, `s = 130`):
`n = 256: 2^{251.6} < 2^{254}` ✓; `n = 512: 2^{413.9}` ✗; `n = 1024: 2^{557.5}` ✗;
`n = 2048: 2^{693.8}` ✗. **The chain proves exactness only at rate `1/2`**; at the lower rates
the paper's bracket table is the honest statement (capacity inside a dyadic bracket, attack side
unconditional). This matches what the paper already claims, but it is a scope, not a footnote:
any future claim of exactness at rate `≤ 1/4` needs a different collapse mechanism.

## 4. 412-D — how to prove the prize

Two items, in the order they should be attacked:

1. **The dirt — run the kernel certificate.** The question is finite: does `𝔭 ⊂ ℤ[ζ_{256}]`
   contain a ternary vector of weight `≤ 64`? Canonical norm of such a vector is
   `\sqrt{128·w} ≤ 90.5`; the ideal is a `128`-dimensional lattice with `p^{1/128}`-scale
   minima — a feasible reduction/enumeration computation, and it **decides the dirt for the
   prize's own prime** (the only regime norms cannot reach, by the `128`-bit barrier). One
   sanctioned computation closes item 64 or refutes the instance.
2. **The Keystone — the subtraction route, the only one left alive.** Counting is dead twice
   over (409-B, 411), and naive ternary Bezout is `73` bits too big (`3^{126} = 2^{199.7}` vs
   the `2^{127}` demand): the proof must use the involutions. The designated attack is the CA
   template *inside* the scheduled family: **two solvable pair-free configurations sharing a
   sufficiently large sub-support force a reflection identity** (subtract the two spectral-gap
   conditions (406-A); the difference is supported on the symmetric difference; the gap forces
   the Vandermonde tax (406-B) on that difference; conclude the configurations are related by an
   involution or coincide). If that lemma holds with "sufficiently large" = all but `O(f^\ast)`
   cells, the family is covered by fixed loci with polynomial overhead — a *lossy* Keystone,
   which by the `26.6`-bit slack (409-D) suffices.
3. Then: the clerical items (compose the general assembly of 412-B level-uniformly; O2-Lean;
   fold rounds 390–412 into the paper).

## 5. Status

```
412-A  AUDIT: all proved items correct as scoped; three retractions recorded; one gap, one flag.
412-B  PROVED (the repair): the vote dichotomy -- |Z_c| >= 130 => mutually correlated, else
       <= 127 challenges per adjacent codeword; general census 127*N_adj = 2^111.1 < 2^127.
       The Keystone object is unchanged (pinned errors are weight <= 126).
412-C  SCOPE: collapse pigeonhole holds only at rate 1/2 on the menu; exactness claims are
       rate-1/2 only, matching the paper's brackets.
412-D  PATH: (1) kernel certificate -- one feasible lattice computation decides the dirt at
       the named prime; (2) Keystone by subtraction-inside-the-family (two solvable neighbours
       force an involution) -- lossy version suffices by the slack; (3) clerical.
```

## Fences

The audit is against the ledger as written; it does not re-verify machine-checked items beyond
their statements, and "correct as scoped" means the proof proves its stated hypothesis — the
gap was in an *assembly* that quoted lemmas outside their scope, not in any lemma. 412-B's
dichotomy is complete as proved; its `N_{\rm adj}` census still rests on the Keystone
(scheduled stratum) and the dirt (accidents), exactly as before — the repair changes constants,
not dependencies. 412-D's Keystone attack is a designated plan with a named mechanism, not a
proof; the certificate computation is sanctionable but not run. No experiments run.

**The prize is not proved.** The chain is correct where it claims to be proved, and now honest
about where it is general: one elementary dichotomy extends the census to every line at a cost
of `1.6` bits, the exactness claim is pinned to rate `1/2` where the collapse lives, and what
stands between the ledger and the theorem is one feasible lattice computation and one
subtraction lemma inside the scheduled family.
