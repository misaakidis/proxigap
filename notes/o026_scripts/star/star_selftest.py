"""Self-test of star_count.c on toy lattices of the same shape (dimension 10, small prime modulus), against brute force.
For each trial: random weights w mod q, lattice {v : sum v_j w_j = 0 mod q}, LLL by the fplll command-line tool, enumeration by
star_count (compiled with -DN=10), and an exhaustive scan of the box {-2..2}^8 x {-1,0,1}^2.  The two lists of box vectors
(up to sign) must coincide.  Usage: python3 star_selftest.py [trials]      Runtime: about 10 s per trial.
"""
import subprocess, sys, random, itertools, os, shutil, tempfile
FPLLL="/nix/store/xxxrfv3339lxi0dysnfrm3fhdy1xr5hd-fplll-5.5.0/bin/fplll"
n=10; trials=int(sys.argv[1]) if len(sys.argv)>1 else 3
here=os.path.dirname(os.path.abspath(__file__))
subprocess.check_call(["gcc","-O2","-fopenmp","-DN=%d"%n,"-o","/tmp/star_count_t",os.path.join(here,"star_count.c"),"-lm"],stderr=subprocess.DEVNULL)
random.seed(12345); ok=True
for t in range(trials):
    q=[150001,175003,131071,199999][t%4]; w=[random.randrange(1,q) for _ in range(n)]
    inv=pow(w[0],-1,q); rows=[[q]+[0]*(n-1)]+[[(-w[i]*inv)%q]+[1 if j==i else 0 for j in range(1,n)] for i in range(1,n)]
    d=tempfile.mkdtemp(); open(d+"/b.txt","w").write('['+'\n'.join('['+' '.join(map(str,v))+']' for v in rows)+']\n')
    red=subprocess.check_output([FPLLL,"-a","lll",d+"/b.txt"]).decode(); open(d+"/r.txt","w").write(red)
    subprocess.check_call(["/tmp/star_count_t","run",d+"/r.txt",d+"/out","2","50"],stdout=subprocess.DEVNULL)
    found=set()
    for line in open(d+"/out/findings.log"):
        if "VECTOR IN THE BOX" in line:
            v=tuple(int(x) for x in line.split(":")[1].split()); found.add(max(v,tuple(-x for x in v)))
    brute=set()
    for head in itertools.product(range(-2,3),repeat=n-2):
        s0=sum(a*b for a,b in zip(head,w))
        for tail in itertools.product(range(-1,2),repeat=2):
            if (s0+tail[0]*w[n-2]+tail[1]*w[n-1])%q==0 and any(head+tail):
                v=head+tail; brute.add(max(v,tuple(-x for x in v)))
    complete="COMPLETE" in open(d+"/out/progress.log").read()
    print("trial %d: q=%d  brute force %d box vectors, enumeration %d, complete=%s  %s"%(t,q,len(brute),len(found),complete,"OK" if (brute==found and complete) else "MISMATCH"))
    ok &= (brute==found and complete); shutil.rmtree(d)
print("SELFTEST", "PASSED" if ok else "FAILED")
