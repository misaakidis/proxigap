r"""Draws notes/fig_proof_chain.svg: the proof chain of notes/THE_PROOF_CHAIN_20260920.md as a Y.   Not an experiment: no mathematics is computed.
Boxes and arrows only (stdlib, hand-written SVG strings).  Border: solid = proved, dashed = open.  Fill: field tag -- any field / characteristic 0 / the prize field F_r.
Runtime < 1 s.
"""
FILL = {"any": "#e8f1fb", "0": "#eaf6e6", "r": "#fdeedd"}
W, H = 1180, 800
boxes = {}  # name -> (x, y, w, h)
out = []
def box(name, x, y, w, h, lines, field, proved=True):
    boxes[name] = (x, y, w, h)
    dash = "" if proved else ' stroke-dasharray="7,5"'
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{FILL[field]}" stroke="#222" stroke-width="1.6"{dash}/>')
    for i, t in enumerate(lines):
        wt = "bold" if i == 0 else "normal"
        out.append(f'<text x="{x + w / 2}" y="{y + 20 + 17 * i}" font-family="Helvetica,Arial,sans-serif" font-size="13" font-weight="{wt}" text-anchor="middle" fill="#111">{t}</text>')
def arrow(a, b, side="v"):
    ax, ay, aw, ah = boxes[a]; bx, by, bw, bh = boxes[b]
    if side == "v": x1, y1, x2, y2 = ax + aw / 2, ay + ah, bx + bw / 2, by
    else:           x1, y1, x2, y2 = ax + aw, ay + ah / 2, bx, by + bh / 2
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#444" stroke-width="1.4" marker-end="url(#ah)"/>')
# mechanisms
box("M1", 30, 40, 200, 62, ["M1  the diameter", "fold lemma"], "0")
box("M2", 250, 40, 200, 62, ["M2  the comb", "ruler = Poisson; defect"], "0")
box("M3", 470, 40, 200, 62, ["M3  twist + rigidity", "g = 3, Kronecker"], "0")
box("M4", 690, 40, 200, 62, ["M4  parity (Lucas)", "t = complement of a-1"], "0")
box("M5", 910, 40, 240, 62, ["M5  rung one is free", "gamma_J = -u[J]/w[J]"], "any")
# theorems
box("T1", 250, 170, 420, 62, ["T1  window theorem (and dual for holes)", "run after head d &lt; a/2: islands + cosets"], "0")
box("T2", 880, 170, 270, 62, ["T2  transport: carrier x envelope", "holes = roots of carrier; a &lt;= 2M-1"], "any")
box("C0", 30, 170, 200, 62, ["C0  Bad = Cert", "key equation; monotone in a"], "any")
box("T3", 30, 290, 400, 96, ["T3  the folded problem", "interleaving; bridge lemma; kernel scroll + holes;", "rank-one lemma; rich pencils / families / flats", "(R, R', R+, F, G); rung-period, packing"], "0")
box("T2b", 880, 300, 270, 62, ["T2b  rung two on the quotient", "ternary family at a = 2M"], "any")
# open links
box("F", 30, 440, 400, 78, ["(star)/(F)  the fold loses nothing", "proved: two-term (T1), contracted two-term (Thm A),", "pencils, families, small-span flats, full classes"], "0", proved=False)
box("A", 450, 440, 220, 78, ["proved cases of (F)", "T1: two-term, 2M/3 &lt; a &lt;= M", "Thm A: contracted, incl. a = 8193"], "0")
box("B", 30, 580, 400, 62, ["Step B  exact census with holes", "K_L C_1 + E_F &lt;= B = 13.28 C_1;  known 2.62 C_1"], "0", proved=False)
box("ST", 470, 580, 330, 62, ["staircase: three levels per octave", "a* = M+1  or  2M;  delta* = 1 - N/n - a*/n"], "0")
box("SP", 880, 440, 270, 62, ["(star')  distinctness mod r", "84-dim lattice, about 2^55 nodes"], "r", proved=False)
box("K", 880, 580, 270, 62, ["(K)  reduction mod r adds nothing", "gates r^(2/h); (K-a) weak transfer"], "r", proved=False)
box("P", 430, 690, 320, 50, ["the prize: a* = 8193 over F_r  --  NOT PROVED"], "r", proved=False)
for a, b in [("M1", "M2"), ("M2", "M3"), ("M3", "M4")]: arrow(a, b, "h")
for a, b in [("M2", "T1"), ("M3", "T1"), ("M4", "T1"), ("M5", "T2"), ("T2", "T2b"), ("C0", "T3"), ("T1", "A"), ("T3", "F"), ("F", "B"), ("T2b", "SP")]: arrow(a, b)
arrow("T2", "T3", "v")
out.append(f'<line x1="{boxes["A"][0]}" y1="{boxes["A"][1] + 39}" x2="{boxes["F"][0] + boxes["F"][2]}" y2="{boxes["F"][1] + 39}" stroke="#444" stroke-width="1.4" marker-end="url(#ah)"/>')
arrow("B", "ST", "h"); arrow("T2b", "ST"); arrow("ST", "P"); arrow("K", "P"); arrow("SP", "P")
legend = [("any field", "any"), ("characteristic 0", "0"), ("the prize field", "r")]
for i, (t, f) in enumerate(legend):
    out.append(f'<rect x="{30 + 170 * i}" y="758" width="18" height="14" fill="{FILL[f]}" stroke="#222"/><text x="{54 + 170 * i}" y="770" font-family="Helvetica,Arial,sans-serif" font-size="12" fill="#111">{t}</text>')
out.append('<text x="30" y="790" font-family="Helvetica,Arial,sans-serif" font-size="12" fill="#111">solid border = proved, dashed = open.  Attack branch on the right, safety branch on the left; they meet at the staircase.</text>')
defs = '<defs><marker id="ah" markerWidth="9" markerHeight="7" refX="8" refY="3.5" orient="auto"><polygon points="0 0, 9 3.5, 0 7" fill="#444"/></marker></defs>'
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>' + defs + "".join(out) + "</svg>"
open("notes/fig_proof_chain.svg", "w").write(svg); print("wrote notes/fig_proof_chain.svg")
