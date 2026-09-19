r"""Sparse points as poles of the sphere.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 95.
The syndrome space is Sym^{N-1}: tones = points of the moment curve, and the coordinate vectors are its osculating flags at the two poles:
e_0 = tone at 0, <e_0..e_j> = j-th osculating space at 0;  e_{N-1} = tone at infinity, <e_{N-1-j}..e_{N-1}> = j-th osculating space at infinity.
The rotation torus x -> lambda x acts by diag(1, lambda, .., lambda^{N-1}); its fixed points on the space of lines are the coordinate planes <e_i, e_j> = the two-term lines.
Test on the 593 integer lines at (3,2), n = 32, that exceed the free budget although their folded conic is genuine (section 94): position of the line relative to the moment curve -
  contains a tone (1-sparse point) at a pole / at a polygon vertex;  meets the tangent line of the curve at a pole / at a vertex;  meets an osculating plane at a pole."""
import sys, itertools, collections
sys.path.insert(0, 'experiments')
import ns1006br_conic_degeneracy as cd
from ns1006a_section_free_frame import Dom
from ns1006w_integer_lines import lines as intlines
from ns1006bi_duality import rank
p = cd.p; N = 5; n = 32
def tone(x, inf=False): return [0, 0, 0, 0, 1] if inf else [pow(x, j, p) for j in range(N)]
def dtone(x, inf=False): return [0, 0, 0, 1, 0] if inf else [j * pow(x, j - 1, p) % p if j else 0 for j in range(N)]
def ddtone(x, inf=False): return [0, 0, 1, 0, 0] if inf else [j * (j - 1) * pow(x, j - 2, p) % p if j > 1 else 0 for j in range(N)]
if __name__ == "__main__":
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p - 1) // 3, p) != 1); om = pow(g, (p - 1) // 64, p); poly = [pow(om, i, p) for i in range(64)]
    D = Dom(n, p, n - N, 2); stat = collections.Counter(); leftovers = []
    for P, (u, w) in intlines().items():
        uu = [x % p for x in u]; ww = [x % p for x in w]
        if cd.conic_rank(uu, ww)[0] != "conic": continue
        gam, ix, ca = D.cert(uu, ww, detail=True)
        if len(set(gam.tolist())) <= 4: continue
        tags = []
        for name, pts in (("pole", [(0, False), (0, True)]), ("vertex", [(x, False) for x in poly])):
            if any(rank([uu, ww, tone(x, i)]) <= 2 for x, i in pts): tags.append(f"tone at a {name}")
            elif any(rank([uu, ww, tone(x, i), dtone(x, i)]) <= 3 for x, i in pts): tags.append(f"meets tangent at a {name}")
            elif name == "pole" and any(rank([uu, ww, tone(x, i), dtone(x, i), ddtone(x, i)]) <= 4 for x, i in pts): tags.append("meets osculating plane at a pole")
        stat[tuple(tags) if tags else ("none",)] += 1
        if not tags and len(leftovers) < 4: leftovers.append((len(set(gam.tolist())), u, w))
    print("593 lines beyond the free budget with a genuine folded conic, by position relative to the moment curve:")
    for kset, v in sorted(stat.items(), key=lambda kv: -kv[1]): print(f"   {v:4d}  {kset}")
    for l in leftovers: print("   unexplained:", l)
