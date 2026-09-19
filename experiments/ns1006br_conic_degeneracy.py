r"""Do the troubling lines 'fail to become a circle'?   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 94.   (The conic is O026 section 111.)
Under one fold (the norm s(Y) -> s(Y) s(-Y)) a pencil u + gamma w becomes the CONIC   N(u) + gamma M(u,w) + gamma^2 N(w),   M = u(Y) w(-Y) + w(Y) u(-Y):
the Veronese curve (1, gamma, gamma^2) in the span of three folded words.  rank = dim span{N(u), M, N(w)}:   3 = a genuine conic (the line has become a circle);
<= 2 = degenerate (a double line, e.g. N(1 + gamma Y^M) = (1 + gamma Y^M)^2 for M even; or a line in gamma^2 when M = 0): the line stays a line under the fold.
Test (exact regime, n = 16, k = 8, p = 1179649): all 2- and 3-term lines, rungs a = 2, 3, 4:  bad gammas against the rank of the folded conic, and against the free budget (2N-2)//a."""
import sys, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
from ns1006bi_duality import rank
n, k, p = 16, 8, 1179649; N = n - k
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): out[i + j] = (out[i + j] + x * y) % p
    return out
def neg(a): return [(-x if i % 2 else x) % p for i, x in enumerate(a)]            # s(-Y)
def conic_rank(u, w):
    """type of the folded conic N(u) + gamma M + gamma^2 N(w); its discriminant is M^2 - 4 N(u) N(w) = (u(Y) w(-Y) - u(-Y) w(Y))^2.
    'even'  : u/w is an even function of Y   <=> discriminant 0 <=> DOUBLE LINE: the pencil is the pullback of a pencil one level down
    'odd'   : u/w is an odd function of Y    <=> M = 0          <=> a line in gamma^2: the pencil is anti-invariant under the deck transformation Y -> -Y
    'conic' : neither: the folded pencil is a genuine conic"""
    a = pmul(u, neg(w)); b = pmul(w, neg(u))
    if all((x - y) % p == 0 for x, y in zip(a, b)): return "even (double line)", None
    if all((x + y) % p == 0 for x, y in zip(a, b)): return "odd (line in gamma^2)", None
    return "conic", None
if __name__ == "__main__":
    lines = []
    for i, j in itertools.combinations(range(N), 2):
        u = [0] * N; w = [0] * N; u[i] = 1; w[j] = 1; lines.append((f"e{i}|e{j}", u, w))
        for l in range(N):
            if l in (i, j): continue
            for s in (1, p - 1):
                w2 = list(w); w2[l] = s; lines.append((f"e{i}|e{j}{'+' if s == 1 else '-'}e{l}", u, w2))
    info = {name: conic_rank(u, w) for name, u, w in lines}
    print(f"{len(lines)} sparse lines; type of the folded conic: {dict(collections.Counter(r for r, _ in info.values()))}")
    for a in (4, 3, 2):
        D = Dom(n, p, k, a); free = (2 * N - 2) // a; tab = collections.defaultdict(list)
        for name, u, w in lines:
            g, idx, ca = D.cert(u, w, detail=True); G = len(set(g.tolist())); tab[info[name][0]].append((G, name))
        print(f"a = {a} (free budget {free}):")
        for r in sorted(tab):
            Gs = [g for g, _ in tab[r]]; over = [(g, nm) for g, nm in tab[r] if g > free]
            print(f"     {r:22s}: {len(Gs):4d} lines, max bad gamma {max(Gs):4d}, lines beyond the free budget: {len(over)}" + (f"   e.g. {sorted(over, reverse=True)[:3]}" if over else ""))
    # ---- the 4 580 integer lines at (t, a) = (3, 2): bad gammas at n = 32 against the type of the folded conic ----
    from ns1006w_integer_lines import lines as intlines
    import ns1006br_conic_degeneracy as me
    me.N = 5
    n2, N2 = 32, 5; D = Dom(n2, p, n2 - N2, 2); free = (2 * N2 - 2) // 2; tab = collections.defaultdict(list)
    for P, (u, w) in intlines().items():
        uu = [x % p for x in u]; ww = [x % p for x in w]
        g, idx, ca = D.cert(uu, ww, detail=True); G = len(set(g.tolist())); tab[conic_rank(uu, ww)[0]].append((G, (u, w)))
    print(f"\ninteger lines, (t, a) = (3, 2), n = {n2} (free budget {free}):")
    for r in sorted(tab):
        Gs = [g for g, _ in tab[r]]; over = [(g, l) for g, l in tab[r] if g > free]
        print(f"     {r:22s}: {len(Gs):5d} lines, max bad gamma {max(Gs):4d}, lines beyond the free budget: {len(over)}" + (f"   e.g. {sorted(over, reverse=True)[:2]}" if over else ""))
