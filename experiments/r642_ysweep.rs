// R642 -- THE DEFECT-EIGENSET SWEEP at conductor 32 (exhaustive).
//
// The V3-twisted elementary locus of the truncated unit group Lambda_3: sets Y with
//     e2(Y) = 0   and   e3(Y) = x^c f_Y   (some c in Z/32),
// equivalently D(f) := sig3(f) + f^3 = x^c f with vanishing pair-digest -- i.e.
//     F_Y(T) = (1 + fT) * V3([x^c](1 + fT))  in  (1 + T A[T])/T^4.
// These are the recursion base of the delta-odd pair-sibling family (R641): each solution
// lifts to A = 2Y+1 at conductor 64 solving (P1),(P2) with delta = 2c+1, hence to a
// both-proper collision at h = 128.
// Gray-code walk over all 2^32 subsets; when e2 == 0, scan all rotations of f.
// Output: "c f_hex" lines.  Build: rustc -O r642_ysweep.rs
use std::sync::Mutex;
use std::thread;

fn main() {
    let total: u64 = 1u64 << 32;
    let nchunks: u64 = 1024;
    let per: u64 = total / nchunks;
    let hits = Mutex::new(Vec::<(u32, u32)>::new());
    thread::scope(|sc| {
        for th in 0..8u64 {
            let hits = &hits;
            sc.spawn(move || {
                let mut local = Vec::new();
                let mut ch = th;
                while ch < nchunks {
                    let i0 = ch * per;
                    let mut f = (i0 ^ (i0 >> 1)) as u32;
                    let (mut e2, mut e3, mut fp) = (0u32, 0u32, 0u32);
                    for u in 0..32 {
                        if (f >> u) & 1 == 1 {
                            e3 ^= e2.rotate_left(u);
                            e2 ^= fp.rotate_left(u);
                            fp ^= 1 << u;
                        }
                    }
                    for j in 0..per {
                        if e2 == 0 && f != 0 {
                            for c in 0..32u32 {
                                if e3 == f.rotate_left(c) { local.push((c, f)); }
                            }
                        }
                        let idx = i0 + j + 1;
                        if idx == total { break; }
                        let u = idx.trailing_zeros();
                        if (f >> u) & 1 == 0 {
                            e3 ^= e2.rotate_left(u); e2 ^= f.rotate_left(u); f ^= 1 << u;
                        } else {
                            f ^= 1 << u; e2 ^= f.rotate_left(u); e3 ^= e2.rotate_left(u);
                        }
                    }
                    ch += 8;
                }
                hits.lock().unwrap().extend(local);
            });
        }
    });
    let mut v = hits.into_inner().unwrap();
    v.sort(); v.dedup();
    for (c, f) in &v { println!("{c} {f:08x}"); }
    eprintln!("hits: {}", v.len());
}
