"""Three plain drawings for notes/THE_ORTHOCENTRE_THEOREM_20260918.md (stdlib only) -> notes/fig_orthocentre_16gon.svg
  A  the 16-gon: the 8 vertex axes, one inscribed triangle, its three altitudes (chords) meeting at the orthocentre x1+x2+x3
  B  the (S, D) chart: chords are lattice points, the chords through P are the lattice points on one sinusoid
  C  the tree as a tower of circles under x -> x^2: a node at angle t joins its square roots at t/2 and t/2 + pi (antipodes are siblings)
"""
import math, cmath
n=16; R=150; W=400
out=[]
def L(x1,y1,x2,y2,c="#888",w=1,d=""): out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {("stroke-dasharray=\"%s\""%d) if d else ""}/>')
def C(x,y,r,c="#000",f="none",w=1): out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{c}" fill="{f}" stroke-width="{w}"/>')
def T(x,y,s,c="#000",sz=12): out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" fill="{c}" font-family="monospace" text-anchor="middle">{s}</text>')
def pt(i,cx,cy,r=R,m=n): a=2*math.pi*i/m; return cx+r*math.cos(a), cy-r*math.sin(a)
# ---- A
cx,cy=200,210
T(cx,25,"A. 16-gon: axes, triangle (1,4,11), altitudes")
C(cx,cy,R)
for i in range(n//2): L(*pt(i,cx,cy,R+12),*pt(i+n//2,cx,cy,R+12),"#ccc",1,"3 3")
for i in range(n):
    C(*pt(i,cx,cy),2.5,"#000","#000"); T(*pt(i,cx,cy,R+24),str(i),"#555",11)
tri=[1,4,11]; feet={1:6,4:0,11:2}
for a,b in ((1,4),(4,11),(11,1)): L(*pt(a,cx,cy),*pt(b,cx,cy),"#000",2)
for a,b in feet.items(): L(*pt(a,cx,cy),*pt(b,cx,cy),"#c00",1.5)
H=sum(cmath.exp(2j*math.pi*i/n) for i in tri); hx,hy=cx+R*H.real,cy-R*H.imag
C(hx,hy,4,"#c00","#c00"); T(hx+14,hy-8,"P","#c00",13)
C(cx,cy,2,"#000","#000")
T(cx,400,"P = x1+x2+x3 (orthocentre)","#c00",11)
# ---- B
ox,oy=440,60; bw,bh=340,300
T(ox+bw/2,25,"B. chart: S = midpoint direction, D = half-width")
out.append(f'<rect x="{ox}" y="{oy}" width="{bw}" height="{bh}" fill="none" stroke="#000"/>')
def ch(s,d): return ox+bw*(s%(2*n))/(2*n), oy+bh-bh*d/n      # S in [0,2pi), D in (0,pi)
for s in range(2*n):
    for d in range(1,n):
        if (s+d)%2==0: C(*ch(s,d),1.3,"#999","#999")
L(ox,oy+bh/2,ox+bw,oy+bh/2,"#06c",1.5); T(ox+bw-52,oy+bh/2-6,"centre: D=pi/2","#06c",11)
sx=ch(10,0)[0]; L(sx,oy,sx,oy+bh,"#090",1.5); T(sx+48,oy+14,"infinity: S=const","#090",11)
r,psi=abs(H),cmath.phase(H); prev=None
for k in range(0,601):
    S=2*math.pi*k/600; c=r*math.cos(S-psi)
    if abs(c)<=1:
        D=math.acos(c); p=(ox+bw*S/(2*math.pi), oy+bh-bh*D/math.pi)
        if prev: L(*prev,*p,"#c00",1.5)
        prev=p
    else: prev=None
for a,b in feet.items():
    s,d=a+b,abs(a-b)
    for (ss,dd) in ((s,d),(s+n,n-d)): C(*ch(ss,dd),4,"#c00","none",2)
T(ox+bw/2,oy+bh+20,"S  (0 .. 2pi)","#000",11); T(ox-14,oy+bh/2,"D","#000",11)
T(ox+bw/2,400,"red wave = chords through P (each chord twice)","#c00",11)
# ---- C
cx,cy=1000,210
T(cx,25,"C. tree = tower of circles under x -> x^2")
lev=4; rad=[0,40,80,115,150]
for k in range(1,lev+1): C(cx,cy,rad[k],"#bbb")
C(cx,cy,3,"#000","#000")
for k in range(0,lev):
    m=2**k
    for i in range(m):
        p=(cx,cy) if k==0 else pt(i,cx,cy,rad[k],m)
        for j in (i,i+m):                      # the two square roots of zeta_m^i in mu_2m
            q=pt(j,cx,cy,rad[k+1],2*m); L(*p,*q,"#06c" if j==i else "#c60",1)
for k in range(1,lev+1):
    for i in range(2**k): C(*pt(i,cx,cy,rad[k],2**k),2.2,"#000","#000")
T(cx,400,"leaves = 16-gon; siblings = antipodes","#06c",11)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420"><rect width="1200" height="420" fill="#fff"/>'+"".join(out)+"</svg>"
open("notes/fig_orthocentre_16gon.svg","w").write(svg); print("wrote notes/fig_orthocentre_16gon.svg")
