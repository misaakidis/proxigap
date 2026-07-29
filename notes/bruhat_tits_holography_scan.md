# p-adic AdS/CFT literature scan — Bruhat–Tits tree vs. our 2-adic fold tower

Scanner report (task #80, 2026-07-29), transcribed by the orchestrator from the
scanner's delivered text (the scanner holds a read-only role and does not
commit). Sources read in full via arXiv fetch + pdftotext, pointers into the
extracted text. Status: NOTE for the reasoner to adjudicate (R43 and the
solenoid/holography items) — nothing here is banked.

**Sources actually read, in full:**
- Gubser–Knaute–Parikh–Samberg–Witaszczyk, *"p-adic AdS/CFT"*,
  arXiv:1605.01061v2 (**GKPSW**)
- Heydeman–Marcolli–Saberi–Stoica, *"Tensor networks, p-adic fields, and
  algebraic curves: arithmetic and the AdS₃/CFT₂ correspondence"*,
  arXiv:1605.07639v2 (**HMSS**)
- Melzer, *"Nonarchimedean conformal field theory"* — **not fetched this
  round**; flagged as not reached, not silently skipped.

## (1) Bulk vs boundary setup, and the exact match to our fold tower

GKPSW §2.1: the Bruhat–Tits tree `T_p` is a **regular tree with coordination
number `p+1`** (Figure 1 draws `p=2`: `T_2` is 3-regular); its boundary is
`P¹(Q_p)`. Bulk vertex = residue ball on the boundary; boundary point =
end of the tree ("vertex = ball, end = point" dictionary; lines ~451).

GKPSW §2.2 (unramified extensions): `T_{p^n} = PGL(2,Q_{p^n})/PGL(2,Z_{p^n})`,
coordination number `p^f+1`, residue field `F_{p^f}`; `Q_{p^n}` is built by
adjoining a primitive `(p^n−1)`-th root of unity (lines 536, 558, 565, 573).

**The exact relationship to our fold tower, stated precisely.** Our tower
`μ_n → μ_{n/2} → ⋯ → μ_1` via `x ↦ x²` read by preimages is a genuine binary
branching (2-to-1 per level). It is NOT the 3-regular `T_2`: it is a **finite
rooted binary subtree of `T_2`** — root at `μ_1` (the distinguished "center"),
only the 2 outward/child directions ever used, the third (coarser, toward ∞)
direction never taken, truncated at depth `v = log₂ n`. **A truncated
half-tree / ball rooted at a point — not a group quotient `T_p/Γ` in GKPSW's
sense** (their quotients remain infinite graphs). The genuinely finite
quotients in this literature are HMSS's Schottky constructions: `T_k/Γ` =
finite core graph `T_Γ/Γ` **with infinite trees appended** at its vertices,
boundary = Mumford curve (HMSS lines ~880–893) — a fundamentally different
finite-truncation mechanism than ours. Neither paper develops "a ball of the
tree rooted at a point" as its primary finite object. (GKPSW's truncated
equivalence-relation balls `B_m(z₀,z)`, lines ~3480–3532, belong to a
different higher-dimensional construction — worth a closer read only if this
becomes load-bearing.)

## (2) Bulk propagator/Laplacian vs BulkHamiltonian / fold isometry

GKPSW eq. (36)–(37): bulk-to-boundary propagator
`K(z₀,z;x) = [ζ_p(2Δ)/ζ_p(2Δ−n)] · |z₀|_p^Δ / |(z₀,z−x)|_s^{2Δ}`,
bulk-to-bulk `G(a,b) ∝ p^{−Δ d(a,b)}` (exponential in tree distance),
mass-shell `(□+m²_p)K = 0` (eq. 34), local zeta `ζ_p(s) = 1/(1−p^{−s})`.

HMSS §4.2 (eqs. 4.27–4.29): Dirichlet action `S[φ] = Σ_e |dφ(e)|²`;
eigenfunctions `ε_{κ,x}(v) = p^{−κ d(x,v)}` with **Laplacian eigenvalue
`m²_κ = (p^κ + p^{1−κ}) − (p+1)`**, symmetric under `κ → 1−κ`; harmonic at
`κ = 0` (constants) and `κ = 1` (nontrivial zero mode).

**Verdict: real but shallow structural analogy, not a match.** Both are
distance-weighted propagators on a tree — the same *family* as
`BulkHamiltonian` (capacity − agreement) — but their operator is the honest
graph Laplacian on the infinite `(p+1)`-regular tree with a continuous
parameter `κ`; ours are finite exact integer objects from the specific fold
map. **No equation in either paper specializes to, or derives,
`T*T = 2·P_even` or the capacity-minus-agreement functional.**

## (3) Radial-shell / equipartition analogue

**Genuine negative finding: nothing matching our 13-shell radial energy
column exists in either paper.** GKPSW's radial structure is a continuum /
infinite-tree radial integral over depth `z₀ = p^ω`, `ω ∈ ℤ` unbounded
(§3, lines ~3043–3135). HMSS's closest analogue is the RG-scale reading of
the vertical direction with an exact cutoff height ("renormalization-group
methods become exact in the context of hierarchical models", line ~207) —
qualitatively the right shape, but stated for continuum mode decompositions,
not a discrete enumerated-shell counting.

## (4) Boundary as μ_{p^∞} torsion vs our μ_{2^20} ⊂ F_p*; finite-field versions

Roots of unity appear **to build the base field, not as the boundary
object**: `μ_{p^n−1}` constructs `Q_{p^n}`; the boundary remains
`P¹(Q_{p^n})`; the residue field `F_{p^f}` sits as a quotient of the ring of
integers, one digit per tree level.

**The single most relevant find of the scan — HMSS §3.1**: they build
`(q+1)`-index perfect tensors, for `q = p^m` odd, **directly from
Reed–Solomon-type polynomial evaluation codes** — the `[[q,1,(q+1)/2]]_q`
code, degree `d = (q−1)/2` (essentially verbatim an MDS RS code) — as the
natural finite-field data at each tree vertex. **BUT footnote 3 (line 1152)
excludes exactly our case:** *"Recall that codes with `p=2` are **not** a
part of this family. Rather, a `p=2` code can be realized e.g. as
`[[5,1,3]]_2`."* And the authors' own self-assessment of the RS-to-tree
dictionary, even for the primes they do cover: *"the exact way to combine
these ingredients remains a little unclear"* (lines 1147–1150) —
explicitly unresolved, not a finished theorem.

## (5) What does NOT transfer — explicit list

1. **The `p=2` finite-field perfect-tensor family is explicitly excluded**
   (HMSS footnote 3) — the literature's closest analogue to our object does
   not cover our characteristic.
2. **Basepoint structure**: our tower is a finite rooted half-subtree with a
   genuine basepoint and boundary; `T_p` is infinite, homogeneous, no
   distinguished basepoint; neither paper's finite construction is ours.
3. **No radial-shell/equipartition analogue** — our 13-shell enumerated
   column has no counterpart in this literature.
4. **No Laplacian identification**: `(p^κ+p^{1−κ})−(p+1)` does not derive
   `T*T = 2·P_even` or capacity−agreement; family resemblance only.
5. **Melzer not reached** this round (honest gap).
6. **Their physics content** (correlators, Wilson loops, BTZ, Ryu–Takayanagi)
   is Archimedean AdS/CFT transported to the tree — **none of it engages
   finite characteristic-p arithmetic (power-sum vanishing, PTE rigidity)**;
   the tree machinery is geometric vocabulary and supplies no counting or
   algebraic technique transferable to harith.
