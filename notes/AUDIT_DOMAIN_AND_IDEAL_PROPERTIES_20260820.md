# AUDIT — every property of the smooth domain and of the prime ideal that the chain uses

**2026-08-20.** Read-only audit, executing the agent prompt written verbatim in
`PRIZE_PROOF_ROUND413_20260820.md` §5. Sources read: `LANDING.md`,
`notes/PAPER_SKELETON_20260820.md`, `notes/PAPER_DOMAIN_AXIOMS_20260820.md`,
`notes/PAPER_PART3_CHAINS_20260820.md`, `WRITEUP_MCA_20260820.md`,
`notes/PRIZE_PROOF_ROUND{390..413}*.md`, the quoted upstream rounds
(R363–R372, R386–R388), `RETRACTIONS.log`, `notes/difference_set_nonexistence.md`,
`notes/ORCH_the_flatness_barrier.md`, and the Lean (`terminal-lean/`, `Proxigap/`).
**No experiments run; no files modified other than this one.**

---

## 0. Headline verdict

The architecture the prompt describes — *domain axioms + one domain-only Keystone ⟹ a dichotomy
whose only field-dependent content is one NP lattice problem* — is **structurally achieved**, and
on the ideal side it is honest: `TIV` really is the whole field-dependence, and the weight floor,
the char-`0` anchor and the a.a.-primes theorem are proved and prime-free in form.

But three load-bearing numbers in the assembly are not what the ledger's own evidence says they
are, and the largest of them is a

> ### **~24-bit gap between the census constant the chain carries (`2^{100.44}`, the *antipodal* ladder) and the campaign's own six-order measurement of the extremal line (`≈ 2^{124.15}`, the crystal).**

The prize theorem may still be true. The **margin is `2.2`–`2.85` bits, not `17.5`**, and a *lossy*
Keystone therefore does **not** suffice — contrary to 409-D.

**The combinatorial residue has not been eliminated; it has been renamed "the Keystone".**

---

## 1. The property table

### 1a. Smooth-domain properties

| # | property | first proved | scope | status | NP-certifiable? |
|---|---|---|---|---|---|
| D1 | **A1** `Z_D = X^n − c` (a coset of a multiplicative subgroup) | axiom (DOMAIN_AXIOMS §3) | domain-only, prime-free | axiom | n/a |
| D2 | **A2** `n = 2^k` | axiom | domain-only | axiom | n/a |
| D3 | **A3** `κ = n/2^t` | axiom | domain-only | axiom | n/a |
| D4 | **U1** master identity `Σ_S t^{|S|}L_S = t^n Z_D(x+1/t)` | 409-A | **universal** (every domain) | **proved**, verified `n=4,8` | identity |
| D5 | U1′ `Σ_{|S|=r} μ_h(L_S) = C(n,r)·ĥ(r)` — smoothness = sparsity ⟹ monomial moments | 409-A, axioms §2 | domain-only | **proved** | identity |
| D6 | U1″ second moments are resultants `(α^n−1)(β^n−1)` | 409-A | domain-only | **displayed; coefficient extraction not carried out** (409 fence) | — |
| D7 | **U2** dyadic factorisation ⟹ the fold `RS[μ_n,κ] → RS[μ_{n/2},κ/2]` | 405-B | needs A1+A2+A3 | **proved** | — |
| D8 | U2′ norm identity `e(x)e(−x) = P(x²)`; multiplicativity commutes with the fold | 402-A, 408-D | domain-only, char-free | **proved** | identity |
| D9 | **U3** group ⟹ equivariance of the certificate map; bad set = union of `D_n`-orbits | R364, 405-A | domain-only | **proved**; fence: the "cyclic stabiliser of order > 2" case is quoted, not written | — |
| D10 | U3′ short orbit ⟺ fixed by one of the `1+n` involutions ("sporadics are torsion") | 405-A | domain-only | **proved** (a statement about stabilisers) | — |
| D11 | **U4** 2-adic tower; ternary alphabet `{0,±}` per cell | R387, 402-A | domain-only | **proved** | — |
| D12 | `v_𝔮(1−ζ_{2^k}) = 2^{8−k}`; certificate map is a morphism of filtrations | 387-A | domain-only | **proved**; the **cell-local / per-cell-additive** form is **not** established (R399 retraction) | — |
| D13 | Flip Lemma: same cell-set ⟹ flat `v_𝔮(D_T − D_{T′}) ≥ v_𝔮(2) = 128` | write-up §9 | domain-only | **proved** | — |
| D14 | answer point `δ* = (n−κ−2)/n` = the first codimension a line can miss | 408-B (also 405, 406-D) | **domain-free** | **proved**, three independent derivations | — |
| D15 | subtraction lemma / one witness ⟹ one object | 331-A1 | domain-free, alphabet-free | **proved + machine-checked** | — |
| D16 | pigeonhole collapse `ε_pg = ε_ca` | R370 | domain-free, **rate 1/2 only** on the menu (412-C) | **machine-checked** (`decide` on `C(256,128) < 2^254`) | decidable ✔ |
| D17 | attack at every rate (existential half) | R372 | domain-free | **proved** (list side machine-checked; MCA side paper-grade via 372-A) | — |
| D18 | window determinant = Plücker sum; separation into Cauchy kernels | 396-A/B | dust lines | **proved** | — |
| D19 | cylinders = vote classes, exactly | 398-A | every grade, char-free | **proved** | — |
| D20 | vote kill (`c = 0`) | 397-C | dust lines | **proved** | — |
| D21 | spectral criterion: solvable ⟺ gap of length `f*` in `v·L_S` | 406-A | **dust direction** (support `T_0`) | **proved**, verified 400/400 | — |
| D22 | `rank M_S = min(f*, |T_0∖S|)` — the conditions are never dependent | 407-A | every support | **proved** (corrects 406-E) | — |
| D23 | no support-level cylinders; the margin **is** the rung | 407-B | **requires `|T_0| ≤ n−κ−a`** | **proved in that scope only** | — |
| D24 | rigidity (solvable supports isolated) | 407-C | same scope as D23 | **proved in that scope** | — |
| D25 | rung halving with ceiling `a′ = ⌈(a−g*)/2⌉` | 396-C + R400 | domain-only | **proved** | — |
| D26 | squared alphabet / one window one **pair**; coupling constant `1` | 395-A/B | coset objects | **proved** | — |
| D27 | Vandermonde = the unfold (scheduled coupling exactly `1`) | 395-C | domain-only | **proved** | — |
| D28 | intersection counting is vacuous at every rate | 409-B | domain-free | **proved (negative)** | — |
| D29 | the second moment is blind at capacity (Johnson = a crossing) | 411-A/B | domain-free | **proved (negative)**; withdraws 410-C/D | — |
| **D30** | **Keystone** | — | domain-only, prime-free | **OPEN**, and stated three inequivalent ways (F4) | **no** |

### 1b. Prime / ideal properties

| # | property | first proved | scope | status | NP-certifiable? |
|---|---|---|---|---|---|
| P1 | admissible: `p ≡ 1 mod 256`, `2^{254} < p < 2^{256}` | instance | per-prime | definition | — |
| P2 | admissible ⟹ `p` splits completely ⟹ trivial decomposition group | `difference_set_nonexistence.md` §0 | **all** admissible primes | **proved** — and it *kills* self-conjugacy, multipliers, Turyn, field descent (and 403-D's wall) | — |
| P3 | reduction principle `Bad_𝔭 = red_𝔭(Bad_0) ⊔ Accidents(𝔭)` | 405-C | prime-free statement | **proved**; the converse inclusion rests on 402-B + 404-B, flagged in both rounds' fences | — |
| P4 | accident ⟺ a nonzero ternary vector of weight `≤ n/4` in `𝔭` (**TIV**) | 405-C, 413-A | per-prime | **proved** (modulo P3's fence) | **TIV ∈ NP ✔** |
| P5 | char-`0` anchor: pair-free ⟹ nonzero (kernel `= (x^{n/2}+1)`) | 413-B (classical) | domain-only | **classical** | — |
| P6 | canonical embedding orthogonal on the power basis (2-power cyclotomic) | 404-D | universal | **standard** | — |
| P7 | **weight floor** `w ≥ p^{2/d}` (orthogonality + AM–GM) | 404-D | all primes | **proved** | — |
| P8 | `N_0(p) = 0` for `p > (n/4)^{n/4} = 2^{384}` | 404-D | above the floor | **proved, unconditional** | — |
| P9 | one-vector-one-prime `|N(D_ε)| ≤ w^{d/2} < p·p′` | 386-B, 404-B | **sparse** species only | **proved** (the dense `e_j` box is **refuted**, 404-B) | — |
| P10 | `N_0(p) ≤ 2^{26.5}` outside `≤ 2^{182.5}` primes | 386-D | a.a. primes | **proved — by a Markov count over primes** ⇒ FINDING; says nothing about a named `p` | no |
| P11 | accidents must be spectrally **flat** | 405-D | all primes | **proved** (cubic term fenced) | — |
| P12 | no *exactly* flat ternary vector at weight `2^k`, `k ≥ 2` | `ORCH_the_flatness_barrier` Thm 110 | 2-power weights | **proved** | — |
| P13 | archimedean reweighting cannot beat AM–GM (no-go) | ibid. Thm 112 | all | **proved (negative)** | — |
| P14 | tie uniqueness; the dirty class is a line mod `p` | 401-M2, 403-A | per-prime | **proved modulo the box**, whose numbers must be re-run on the sparse species (404-B) | — |
| P15 | 136-B chord kill ⟹ `N_0 ≤ 2^9` | 403-B | — | **REFUTED** (404-A) | — |
| P16 | `N_0(p) ≤ 524` at every admissible prime | 399-C | — | **RETRACTED** (write-up §9) | — |
| P17 | Galois fairness: each dirty core is dirty at exactly one of the 128 ideals | 401-M4 | per-prime | **proved-grade**, but rests on *unverified* naturality of `T ↦ D_T` | — |
| **P18** | **cleanness of the named `𝔭`** (`λ₁^{(0,±1)}(𝔭) > n/4`) | — | **instance-specific** | **OPEN**; `p < 2^{256}` is 128 bits below P8's reach | **coNP**; only the *failure* has a witness |
| **P19** | an admissible prime exists (`PrizeFieldInhabited`) | 372-D | instance | **probable prime only** (64 Miller–Rabin); Pratt/Pocklington certificate open | **NP ✔** (easy) |

---

## 2. Lemmas quoted outside their proved scope — the FINDINGS

### F1 — CRITICAL. `2^{100.44}` is the *antipodal* ladder, quoted as the census for every line; the ledger's own measurement of the extremal is `≈ 2^{124.15}`

* **R365-A** proves `#bad γ = (3^{n/4}−1)/2 = 2^{100.44}` **for the antipodal pencil** (`j = 1`), and
  **R365-C** says so in as many words: *"therefore **the antipodal pencil's** MCA error at the answer
  point … safe by `26.6` bits, not `2.85`: the campaign has been pricing the MCA side with the
  crystal count `2^{124.15}`, which overstates it by exactly `D = 2^{23.7}`."*
* **R365-F** states the improvement **does not transfer**: *"the middle pencil's degeneracy is a
  different animal … its `D` stays small (`2.5`–`4.8`)."*
* **R364-E**, exhaustive at five orders (plus `n = 32` in the log), measured the **maximum over all
  rung-2 monomial pencils** against the crystal: `−0.21, −0.49, −0.18, +0.61, +0.13, +0.46` bits —
  *"no rung-2 monomial pencil's `γ`-image exceeds the crystal count by more than `0.61` bits.
  **The prize's margin is `2.85`.**"* Measured against the **ladder** instead, the same data grows
  like `log₂ D`: `−0.49` (`n=16`) → **`+2.27`** (`n=32`, R368 via `RETRACTIONS.log`).
* **R386-C** is scoped — *"for the **dyadic pencil** at rung `2`"* — and R386's own status line reads
  *"open: the same program for **general forms (the middle pencils)**"*; **R388-D** repeats
  *"the prime-free open half that remains is the combinatorial one (the char-`0` sporadic census of
  the **general-`j` forms (the middle pencils)**)."*
* Rounds **390 → 413** nevertheless carry `2^{100.44}` as "the scheduled ladder" for arbitrary lines
  (398-C, 400-C, write-up §7/§8, PAPER_PART3 P10, skeleton item 51).

**Consequences.** R400's `2^{109.47}`, R412-B's `2^{111.1}`, the write-up's *"margin `17.5` bits"*,
skeleton item 60 (*"[P] the assembled census sits comfortably below the allowance, with margin"*),
and above all **409-D's *"`26.6` bits of headroom … a *lossy* classification is enough; any argument
giving `2^{126}` … suffices"*** are all `15`–`24` bits optimistic. On the ledger's own evidence the
true margin is **`2.2`–`2.85` bits** and the Keystone must be **essentially exact**. (This also
removes the slack 410-D wanted to spend on its `2^{12}` covering factor — moot, since 411-C withdrew
410-D — and the slack 413-C's witness extraction implicitly assumes.)

*Not a refutation of the theorem*: `2^{124.4} < 2^{127}`, and for monomial pencils R364-B's
equivariance bound already proves T4. What fails is the **chain's** bound.

### F2 — CRITICAL. R412-B's headline census `2^{111.1}` silently re-imports the retracted R399 dirt bound

`2^{111.1} = 2^{109.47} × 2^{1.6}`, and `2^{109.47} = 525 · 2^{100.44}` where `525 = 1 + N_0` with
`N_0 ≤ 524` from **R399-C, retracted** (write-up §9: *"`N_0(p) ≤ 524` is withdrawn"*; notice added to
R400). R400 carries the qualification — *"downgrades to: at every admissible prime with
`N_0(p) ≤ 2^{26.5}`"* — but **R412 does not propagate it**: the string `N_0` does not occur anywhere
in R412. 413-C inherits the same number through 412-B.

### F3 — MAJOR. Currency mismatch in the descent: `I_k` is a *coset* multiplicity, the object descended is a *line*

395-A defines `I_k` as the low-weight coset multiplicity of the interleaved code relative to **one
fixed folded word**. But the member `w_γ = u + γv` varies with `γ`, so what descends is a *line* —
as 393-C/394-A state explicitly (*"the tower **alternates** word-CA and line-CA, one lemma per
level"*). 400-B's two drops are written in coset currency: *"the fold sends `c ↦ (c_e, c_o)`
injectively into the level-1 coupled coset of the folded pair: `A_0 ≤ I_1`."* The arithmetic betrays
the mismatch — `I_2 ≤ C(64,33)` uses `s_2 = κ_2 + 1`, the **line** (rung-1 certificate) shape, not
the coset shape `C(64,32)`. The conversion between the two currencies is never stated.

### F4 — MAJOR. The Keystone has three inequivalent live statements; one of them is measured false

| form | source | status |
|---|---|---|
| (a) **census bound** `≤ (1+N_0^{(k)})·(3^{n_k/4}+1)/2` | write-up §8, skeleton 51, PART3 P8 | open; target contradicted by F1 |
| (b) **classification** — "char-`0` bad sets are unions of orbits of the `1+n` involutions" / "the solvable locus has no component off the fixed loci" | **405-E(i)**, 406-E, DOMAIN_AXIOMS U3 | 406-E already corrected by 407-A, and **(b) is measured false**: R369-D at `n=16, m=6, j=3` — *"the dihedral group explains only `51 %` (… family `392`, **residual `192`, of which `160` have trivial dihedral stabiliser**) — so the sporadics carry no symmetry"* |
| (c) **incidence bound** `#{S pair-free : v ∈ V_S} ≲ (3^{n/4}+1)/2`, symmetric directions extremal | 407-D | the live form; open |

405-E still ships form (b) as its hypothesis (i); 413-C says "modulo the Keystone" without naming
which. These must be reconciled before the dichotomy theorem has a determinate meaning.

### F5 — MAJOR. The Keystone's own inputs are dust-scoped; the general assembly needs them for weight-`≤252` directions

412-B correctly re-scopes 407-B/C and says the general assembly *"routes around it and never uses
it"*. But the machinery that must then bound `N_adj` is itself dust-scoped: 406-A fixes *"the
translated **dust** direction `v` (support `T_0`)"*, and 407-B's contradiction is literally
`|T_0| > n − κ` against `|T_0| ≤ n − κ − a`. For a general line 412-B itself notes *"the direction is
merely weight-`≤ 252`"* — i.e. `|T_0| = 252 > 128 = n − κ`, exactly where the no-cylinder inequality
**is satisfied rather than contradicted**, so support-level cylinders are not excluded and rigidity
fails. 413-C nonetheless quantifies over *every* line of *every* smooth domain, and no replacement
is supplied.

### F6 — MODERATE. Level-uniformity: flagged four times, discharged zero times, and there is a concrete slip

Verbatim fences: **R395** — *"the `s′ ≥ κ_k` dust shape under folding is **asserted** from the
rate-1/2 schedule, not yet re-derived per level"*; **R396** — *"does not re-derive the `B`-caps
level-uniformly below the rate horizon"*; **R400** — *"the **level-uniform bookkeeping** (the
`B`-caps compose without double counting across branches — elementary, to be written once)"*;
**skeleton item 65**, tagged `[C]` (clerical).

Concrete slip: R400 sets `B_1 = 21·127` = *"(level-1 vote cap `⌊63/3⌋`, norm-form roots)"*. The `3`
is the **level-0** vote quorum (`130 − z_out ≥ 130 − 127 = 3`); at level 1 it is
`s_1 − z_out ≥ 65 − 63 = 2`, giving `⌊63/2⌋ = 31`, not `21`. Conversely `127` is the **level-0**
norm-form degree; at level 1 it should be `≤ 63`. The two errors roughly cancel
(`21·127 = 2^{11.4}` vs `31·63 = 2^{10.9}`) — but this *is* the owed bookkeeping, and one direction
is an **under**-count.

### F7 — MODERATE. Double counting between the routing branches, asserted rather than proved

**R392** fence: *"its hypothesis partitions the lines, and the routed case … must be **counted**, not
just named … double-counting between the two branches should be handled once in the write-up."*
**R398** fence repeats it. The write-up's Lemma 2.3 parenthetical — *"the two branches are counted
disjointly by whether `Λ(v) = {0}`"* — establishes disjointness of the **line classes**, not of the
counted `γ`-sets, and the two branches are bounded by different machinery (window census vs. word
rung).

### F8 — MODERATE. The dirt heuristic is internally inconsistent by ~88 bits

**R404-E**: *"at the prize the ratio is `3^{64}/p = 2^{−153.6}`: `N_0(p) = 0` expected with **`153`
bits of room**."* But the same round's experiments use `d = n/2` cells (`n=16 → d=8`, heuristic
`3^8/113 = 58` ✓), and the object defined in 413-A lives on the `d = n/2 = 128` power-basis
coordinates. The correct first-moment count is 413-B's:
`Σ_{w≤64} C(128,w)2^w = 2^{189.1}` against `p > 2^{254}` ⟹ **`65` bits**, not `153`. Both are
heuristics, but *"prize margin `153` bits"* is R404's headline and is carried in the project memory.

### F9 — MODERATE. R413 §6 nominates a literature route the repo already proved vacuous

413 §6.3: *"at 2-power lengths the exact-flat objects are circulant-Hadamard-type … (Turyn-style
nonexistence covers many orders) … the one worth a literature scan."* But
`notes/difference_set_nonexistence.md` (2026-07-21) proves the whole toolkit sits at its **worst
case** here: *"`p` is self-conjugate mod `n` iff `p^f ≡ −1 (mod n)`. But our problem **requires**
`n | p−1` … So for `n = 2^v`, `v ≥ 2`, `p` is **NEVER** self-conjugate mod `n`"*, and the multiplier
group was measured *"exactly `{1}`"*. Independently, `ORCH_the_flatness_barrier` **Thm 110** already
proves no perfect ternary negacyclic sequence exists at `w = 2^k`, `k ≥ 2`, and **Thm 112** is a
no-go: no archimedean reweighting beats plain AM–GM. The exact-flatness case is closed and the
quantitative case is proved immune to the method in use; the open item is a lower bound on the
off-peak autocorrelation energy `Δ`, nothing else.

### F10 — SCOPE. 413-C is over-quantified relative to 412-C

413-C: *"Let `𝒟` be a smooth domain (axioms A1–A3) over any field carrying it … either MCA holds at
the answer point `(n/2−2)/n` …"*. A3 permits `κ = n/2^t` for every `t ≥ 1`, but (i) the displayed
radius is the `κ = n/2` radius, and (ii) 412-C proves the collapse `C(n,s) < |𝔽|` **holds only at
rate `1/2`** on the menu. The dichotomy should read "rate `1/2`", or carry the collapse hypothesis
explicitly.

---

## 3. Every remaining per-prime or combinatorial step, with the carrying sentence

| # | step | the exact sentence | class |
|---|---|---|---|
| S1 | **Keystone** | write-up §8: *"the de-cohering stratum … **is ladder-classified**: its census is at most `(1 + N_0^{(k)})·(3^{n_k/4}+1)/2`."* Fence: *"What is missing is the single level-uniform statement and proof that **every** de-cohering configuration is reached by that classification."* | combinatorial classification; domain-only, prime-free |
| S2 | **Named-prime dirt** | skeleton 64: *"the instance's own prime admits no short sign-vector in its ideal."* 412-D: *"does `𝔭 ⊂ ℤ[ζ_{256}]` contain a ternary vector of weight `≤ 64`? … a feasible reduction/enumeration computation, and it **decides the dirt for the prize's own prime**."* | **named-prime computation** |
| S3 | **a.a.-primes Markov** | 386-D: *"allocating per-size budgets … the primes with `N_f > B_f` for some `f` number at most `63·3^{128}/2^{26.4} = 2^{182.5}`."* | **counting over primes**; gives nothing about a named `p` |
| S4 | sporadic-window Markov (dormant) | 397-D: *"outside an explicit set of `≤ 2^{153.5}` admissible primes … the sporadic window census of the line is `≤ 2^{106}`."* 398 notes it *"is no longer needed for this family"* | counting over primes; unused |
| S5 | raw closure at level 2 | 400-B: *"`I_2 ≤ C(64,33) = 2^{60.6}` — **raw**."* | pigeonhole (legitimate at that scale — but it is counting) |
| S6 | level-1 raw window space | 400-B: *"the level-1 raw window census is `C(128,65) = 2^{124.15}` … raw counting misses by `2.5` bits."* | counting; the `2.5`-bit miss is what forces Drop 2 (F1/F3) |
| S7 | ladder identification | 400 fence: *"the **ladder identification** (that every non-vote, non-sporadic stray/pair at each level is ladder-classified with R365's counts … it is **quoted here, not re-proved**)."* | the F1 gap, in the ledger's own words |
| S8 | level-uniform bookkeeping | 400 fence: *"the `B`-caps compose without double counting across branches — elementary, to be written once."* | combinatorial bookkeeping |
| S9 | reduction-principle converse | 405 fence: *"405-C's converse inclusion identifies mod-`𝔭` solutions with ternary vectors via 402-B and 404-B; **that identification is exactly the write-up item flagged in R404's fences**."* | mixed — the hinge that makes the field-dependence *exactly* TIV |
| S10 | Galois naturality | 401 fence: *"M4 needs Galois-naturality of `T ↦ D_T` (**expected, unverified**)"* — quoted again as a structural discount in 413-D | per-prime structural input |
| S11 | box re-run on the sparse species | 404-B: *"Rounds 401 and 403 manipulated `(D_e, D_o)` … while quoting the sparse box: their algebra survives, their **arithmetic must be re-run on the sparse species**."* | per-prime arithmetic, owed |
| S12 | `PrizeFieldInhabited` | 372-D: *"`p = 2^{255} + 64001` … passes `64` Miller–Rabin rounds (**probable prime**; a Pratt/Pocklington certificate for the kernel is the remaining `PrizeFieldInhabited` work)"*; `terminal-lean/README`: *"an admissible prime exists — **open**"* | named-prime computation; easily certifiable |
| S13 | O2 formalisation | 372-B: the MCA attack side is *"paper-grade in exactly one step (372-A)"* — a finite averaging argument, not yet in Lean | clerical |

**Lean status, for the record.** `terminal-lean`: **0 sorries**, axioms `[propext,
Classical.choice, Quot.sound]` only. *Proved*: 331-A1, the pg/ca/mca dichotomy, the **pigeonhole
collapse** (`certified_collapse`; `C(256,128) < 2^254` kernel-checked by `decide`), O1
(`r125FamilyCount`), T1 (`t1`), `T2_of_Separation`, `mcaResolved_exclusive`. *Stated but unproved*:
`T3`, `T4`, `T5 m`, `Separation` (O2), `PrizeFieldInhabited`. The exploratory `Proxigap/` library
carries **117 `sorry`s** and is not part of the terminal chain.

---

## 4. Where each open property meets known mathematics

| open property | named literature to search |
|---|---|
| **P5** char-`0` anchor "pair-free ⟹ nonzero" | **Vanishing sums of roots of unity**: Conway–Jones (*Acta Arith.* 30, 1976); **Lam–Leung**, *On vanishing sums of roots of unity*, J. Algebra 224 (2000) — the general-`n` structure theorem; Mann (1965). For `n = 2^k` the statement is the kernel `(Φ_n) = (x^{n/2}+1)`: elementary — cite, do not re-prove (413-B is right). |
| **P18 / TIV** ternary short vector in a 2-power cyclotomic ideal | **NTRU key recovery / Ideal-SVP with ternary secrets**: Hoffstein–Pipher–Silverman; Howgrave-Graham's hybrid lattice-reduction/MITM; May–Silverman. **Critically** the *overstretched NTRU* line — Albrecht–Bai–Ducas (CRYPTO'16), Cheon–Jeong–Lee, **Kirchner–Fouque** (EUROCRYPT'17) — which shows structured regimes can be *easier* than the Gaussian heuristic predicts. At gap factor `1.35` that is the literature which decides whether "cleanness" is a safe hypothesis. |
| same, as subset-sum | **Modular / sparse subset-sum.** Density here is `d/log₂p ≈ 128/254 ≈ 0.50` — **not** low-density, so Lagarias–Odlyzko and CJLOSS low-density attacks do **not** apply. Worth stating in the paper: it is why the instance sits where it does. |
| **P11 / P12** flatness of accidents | **Circulant Hadamard conjecture (Ryser)** — *this*, not the hypergraph-covering Ryser conjecture, is the "Ryser" the prompt means; **Turyn** self-conjugacy/exponent bounds; **B. Schmidt** field descent (JAMS 1999); **Leung–Schmidt** on Barker sequences; **perfect ternary / Ipatov sequences**, Høholdt–Justesen; **negacyclic perfect sequences**. Analytic analogue: the **flat Littlewood problem**, Balister–Bollobás–Morris–Sahasrabudhe–Tiba (*Annals*, 2020). ⚠ F9: the group-ring toolkit is provably vacuous at completely split `p`; only the analytic (energy/flatness) side is live. |
| **S1** de-cohering census / low-weight coset multiplicity | **Coset weight distribution and covering radius of Reed–Solomon codes**; **deep holes of RS codes** (Cheng–Murray; Wu–Hong; Zhu–Wan); **list-decoding RS at capacity** — Guruswami–Rudra, Shangguan–Tamo, **Brakensiek–Gopi–Makam** (generic / randomly-punctured RS achieve list-decoding capacity). 393-D already names the object: *"the maximum low-weight coset multiplicity of `RS[𝔽_p, μ_{256}, 128]` at radius `n−s`."* |
| Keystone as an incidence bound | **Plücker quadrics / subset-product in a torus** (408-C/D); Bezout on a tower. The Fisher / Frankl–Wilson / design family is **provably dead** (409-B) and the second moment **provably blind** (411-A/B) — do not re-search it. |
| 410-B's ternary metric | constant-weight ternary codes; Plotkin/Johnson over ternary alphabets — **dead** (411-C withdraws 410-D). |
| answer point / capacity context | [ABF26] Table 1 and its references: BCIKS20, BCHKS25, Hab25, BCGM25, KKH26, CGHLL26, Kam26 (`LANDING.md` §1.3). |

---

## 5. Verdict — the minimal set that makes 413-C unconditional

413-C reads: *domain axioms A1–A3 + Keystone ⟹ (MCA at `δ*`) ∨ (`TIV(n,𝔭)` is true)*. For that to
be a theorem, these are the additional properties needed — and nothing else.

| # | required property | domain-only / ideal-only / mixed | certifiable? |
|---|---|---|---|
| **V1** | **Keystone at the true target.** A census bound for the de-cohering strata valid for **all** lines, at or below the crystal scale `C(n/2, κ/2+1)`, with real margin. The existence half is proved and *exact* only for the antipodal pencil (R365); the general-`j` / middle case is open (R386, R388), and F1 shows the currently-quoted target is ~24 bits too small. | **domain-only** | **no** (universally quantified over an exponential family) |
| **V2** | **General-line versions of D21/D23/D24.** The spectral criterion, no-cylinder theorem and rigidity for directions of weight up to `n−κ+…`, not only dust directions of weight `≤ n/2−2`. Without these the general assembly has no replacement for what 412-B re-scoped away (F5). | **domain-only** | no |
| **V3** | **Level-uniform descent + branch bookkeeping.** Re-derive the vote cap, the norm-form root cap, the dust shape `s′ ≥ κ_k` and the `B`-caps at every level; compose the two routing branches with *proved* disjointness of the counted `γ`-sets. Currently tagged clerical (skeleton 65) on the strength of four unfulfilled fences, and it contains at least one concrete slip (F6). | **domain-only** | mechanically yes (finite bookkeeping) |
| **V4** | **Rate scope made explicit.** Either restrict 413-C to `κ = n/2`, or supply a collapse mechanism valid when `C(n,s) ≥ |𝔽|` (412-C, F10). | **domain-only** | decidable per instance (already `decide`d at rate 1/2) |
| **V5** | **The reduction-principle converse (S9).** The identification of every mod-`𝔭` non-lift with a ternary vector of weight `≤ n/4` — the step that makes the field-dependence *exactly* TIV rather than merely *implying* it. | **mixed** (domain classification × ideal) | no |
| **V6** | **Cleanness of the named `𝔭`** — needed only for Theorem C, *not* for the dichotomy. 413-C needs nothing here; that is the part of the architecture that fully works. | **ideal-only** | failure ⟹ NP witness ✔; success ⟹ coNP, no known poly certificate (413-D is a *scheme*) |
| **V7** | **`PrizeFieldInhabited`** — a Pratt/Pocklington certificate for a 255-bit `p ≡ 1 mod 256`. | **ideal-only** | **NP ✔**, trivially |

**Reading of the split.** V1–V4 are *all* domain-only and *all* combinatorial-classification in
character. The brief's target architecture is therefore **closer than the notes suggest on the
ideal side and further on the domain side**: `TIV` genuinely is the whole field-dependence (P4, P7,
P8 are clean, proved and prime-free in form; P18 is honestly a lattice hypothesis), while the
combinatorial residue survives intact under the name "Keystone", carrying a constant the
campaign's own measurements contradict.

**Two moves first, neither of which needs an experiment:**

1. **Re-price the Keystone against R364-E.** Recompute the assembly with the crystal `2^{124.15}` in
   place of the ladder `2^{100.44}`, and restate the margin as `2.2`–`2.85` bits. If the theorem
   survives at that margin, say so; if it does not, the **middle-pencil census — not the dirt — is
   the binding item**.
2. **Propagate the R399 retraction into R412/R413** so the headline census stops carrying `525`.

The single measurement that would settle F1 is the `n = 32` middle-pencil run R364 launched: the
retraction log records `+0.46` bits over the crystal at `n = 32`, i.e. `+2.27` over the ladder —
consistent with the crystal, not the ladder.

---

## Fences

This is an audit of the ledger **as written**; it re-verifies statements and their scopes, not
machine-checked proofs beyond their statements, and it re-derives only the arithmetic displayed
above (412-B's vote dichotomy, the census constants, the Gaussian-heuristic figures of 413-B, the
`B_1` level-1 caps). F1's conclusion rests on R364-E's measurements at `n ≤ 32` extrapolated to
`n = 256` — R364 itself labels them *"evidence, not a bound: five small orders, monomial pencils
only"* — so the honest statement is that **the chain's constant and the campaign's own data
disagree by `~24` bits and nothing in rounds 390–413 reconciles them**, not that the chain's
constant is proved false. F4's (b) is contradicted by a single measured order (`n = 16`), which
suffices for a universally quantified claim. No experiments were run and no other file was
modified.

**The prize is not proved**, and this audit does not move it — it re-prices what remains: one
classification whose target is `~24` bits below its own measured extremal, one lattice question at
one named prime, and a page of bookkeeping that has been called clerical for five rounds.
