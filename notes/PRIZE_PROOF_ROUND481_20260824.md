# PRIZE ROUND 481 — group actions on the tree: the rotations are the **odometer**, the automaton is a **contracting self-similar group**, and abundance is the gap between two symmetry groups

**2026-08-24. Analytical/symbolic only.** Reading the tower as a group acting on a rooted tree. Three
identifications, one of which sharpens what "abundance" is into a statement about two explicit
groups, and one of which gives R480's owed bookkeeping a standard name and algorithm.

---

## 0. The right theory (and the wrong one)

Bass–Serre theory is about groups acting on **unrooted** trees, and its output is amalgams and HNN
extensions. Our tree is **rooted** (the fold tower has a root — the last FRI layer), and the
relevant theory is that of **self-similar / automata groups** (Grigorchuk, Nekrashevych): groups
`G ≤ \mathrm{Aut}(T)` closed under taking sections, described by a wreath recursion
`G → G ≀ \mathrm{Sym}(2)`. Recording this to save the detour.

## 1. `\mathrm{Aut}(T)` is the isometry group of the ultrametric — and it is enormous `[P]`

An isometry of an ultrametric space permutes the balls of each radius preserving nesting, hence is a
tree automorphism, and conversely. So

> ### `\mathrm{Aut}(T_ν) = \mathrm{Isom}(\text{the ultrametric})`, the ν-fold iterated wreath product of `ℤ/2`, of order `2^{2^ν−1} = 2^{\,n−1}`.

That is the precise content of "the ultrametric is a strong antichain": *the metric admits the
largest symmetry group a space of `n` points can have* — order `2^{n−1}` against a configuration
space of size `2^n`. Symmetry here is not a happy accident; it is the maximum compatible with the
laminar structure.

## 2. The rotations are the binary odometer, and its recursion **is** the carry `[P]`

`μ_n ≅ ℤ/2^ν` acts on itself by translation, and that action on the tree is the classical **adding
machine**: *swap the two subtrees, act trivially on one and by the automorphism itself on the other*
— the wreath recursion `a = (1, a)σ`. Adding 1 flips the low bit; if it was already 1 the change
propagates upward.

> ### The rotation action on the fold tower is the **odometer**, and its wreath recursion is literally carry propagation.

This is B45's "the tree is a ripple-carry adder" identified as a group-theoretic fact rather than an
analogy, and it is why the carry grading is the natural invariant: it is the odometer's own
coordinate.

## 3. Abundance, sharply: the gap between two symmetry groups `[reformulation]`

Two groups act, and they are wildly different in size:

| group | order | what respects it |
|---|---|---|
| rotations `μ_n` (the odometer) | `n` | the certificate — **equivariance/grain**, item 27 |
| `\mathrm{Aut}(T)` = isometries of the ultrametric | `2^{\,n−1}` | the *metric*, and the fold tower |

The certificate is equivariant for the small group and **not** for the large one. Its actual
invariance group `G_{\mathrm{cert}} := \{g : \mathrm{cert}(g·T) = \mathrm{cert}(T)\ ∀T\}` sits
somewhere between:

> ### `μ_n ≤ G_{\mathrm{cert}} ≤ \mathrm{Aut}(T)`, and **abundance is exactly `G_{\mathrm{cert}}/μ_n`** — the part of the tree's symmetry that the certificate happens not to see. **Binding is `G_{\mathrm{cert}} = μ_n`.**

This is the cleanest statement of R470's dichotomy the program has had, and it locates the search:
abundance is not a numerical accident to be estimated but a **subgroup to be identified**, inside a
group of order `2^{n−1}`. It also matches the measurement exactly — at `t = 0` the certificate
factors through the fold, i.e. the **rigid stabiliser of the bottom level** acts trivially on it, so
`G_{\mathrm{cert}}` contains that stabiliser; at deep `t` the measured fibre is `g = \gcd(j+a−1,n)`
precisely, i.e. `G_{\mathrm{cert}}` has collapsed back to the rotations.

*(Rigid stabilisers are the standard tool here: `\mathrm{RiSt}(v)` is the subgroup acting trivially
off the subtree at `v`. "The certificate cannot see a cell" (B62/R462) says exactly that a rigid
stabiliser lies in `G_{\mathrm{cert}}`.)*

## 4. R480's automaton is a **contracting** self-similar group `[identification]`

R480 found the census to be a weighted walk in a finite graph, the finiteness coming from the width
law. In this language:

> ### Finitely many states = the self-similar action is **contracting**, with a finite **nucleus** `𝒩` — the finite set of sections that recur under iterated restriction.

Three things follow, and they are exactly the items R480 listed as owed:

1. **"Write the matrices" is the nucleus computation.** Finding `𝒩` is a standard, terminating
   algorithm for a contracting action (iterate sections until the set stabilises). The owed step has
   a name and a method rather than being ad-hoc bookkeeping.
2. **R480's joint spectral radius is the contraction coefficient.** For a contracting self-similar
   group the contraction coefficient is defined exactly as a joint spectral radius of the section
   matrices — so the census drift (`+1.11` bits per doubling) is a standard invariant of the action,
   not a fitted slope.
3. **A common norm is the standard certificate.** Proving contraction means exhibiting one norm in
   which every section map contracts — which is R480's owed safety proof, in the standard form the
   theory already uses.

## 5. What this does and does not give

**Does.** It replaces two vague objects with named ones: *abundance* becomes a subgroup
`G_{\mathrm{cert}}/μ_n` of a group of order `2^{n−1}`, and the *census drift* becomes the
contraction coefficient of a contracting self-similar action, computable by a standard route. It
also explains the abundance of symmetry structurally (§1) rather than treating it as luck.

**Does not.** No new bound. In particular `G_{\mathrm{cert}}` is not identified here beyond the two
endpoints already measured, and no nucleus is computed. And one caution: the *problem's* symmetry is
only `μ_n`, so the enormous `\mathrm{Aut}(T)` is not a symmetry of the census — it is the ambient
group inside which `G_{\mathrm{cert}}` must be located, nothing more.

## 6. Owed

1. Identify `G_{\mathrm{cert}}` — at minimum, which rigid stabilisers lie in it as a function of the
   carry grading. The two endpoints are known; the middle is the open region, again.
2. Compute the nucleus of the section action (the standard algorithm), which is R480's owed matrices.
3. Exhibit the contraction certificate (a common norm) — the lossy safety bound.

## Fences

§1 and §2 are proofs (classical facts, plus the identification of our rotation action with the
adding machine). §3 and §4 are **reformulations**: they rename existing measured facts in the
language of self-similar group actions, which supplies standard tools, but establish nothing new
about the census. **The prize is not proved.**
