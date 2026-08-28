// R641 -- THE PAIR-SIBLING SWEEP at conductor 32 (exhaustive, Gray-code walk).
//
// A both-proper collision with a 2-element class B = {0, delta} at conductor m reduces to
// two conditions on A alone (R641 note, sec. 1):
//     (P1)  e3(A) = x^{delta+1} f_A          (A an eigenset of the triple-digest)
//     (P2)  (1 + x^delta) e2(A) = 0          (pair-digest annihilated)
// This program sweeps ALL 2^32 subsets A of Z/32 for delta in {1, 2, 4, 8, 16} and also
// probes the simplest both-odd branch |B| = 1:  e2(A) = 0 and e3(A) = 0.
// Same incremental Gray-code state as r638_census32.rs.
// Output: "delta f_hex" lines (delta = 0 marks the e2 = e3 = 0 probe) on stdout.
//
// Build: rustc -O r641_pairsweep.rs   Run: ./r641_pairsweep > pair_hits.txt

use std::sync::Mutex;
use std::thread;

const H: u32 = 32;
const DELTAS: [u32; 5] = [1, 2, 4, 8, 16];

fn main() {
    let total: u64 = 1u64 << H;
    let nchunks: u64 = 1024;
    let per: u64 = total / nchunks;
    let hits = Mutex::new(Vec::<(u32, u32)>::new());
    let nthreads = 8u64;
    thread::scope(|sc| {
        for th in 0..nthreads {
            let hits = &hits;
            sc.spawn(move || {
                let mut local = Vec::new();
                let mut c = th;
                while c < nchunks {
                    let i0 = c * per;
                    let mut f = (i0 ^ (i0 >> 1)) as u32;
                    // e2, e3 from scratch
                    let (mut e2, mut e3, mut fp) = (0u32, 0u32, 0u32);
                    for u in 0..H {
                        if (f >> u) & 1 == 1 {
                            e3 ^= e2.rotate_left(u);
                            e2 ^= fp.rotate_left(u);
                            fp ^= 1 << u;
                        }
                    }
                    for j in 0..per {
                        if e2 == 0 && e3 == 0 && f.count_ones() >= 3 {
                            local.push((0u32, f));
                        }
                        for &d in DELTAS.iter() {
                            if e3 == f.rotate_left((d + 1) % H) && (e2 ^ e2.rotate_left(d)) == 0 {
                                local.push((d, f));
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
                    c += nthreads;
                }
                hits.lock().unwrap().extend(local);
            });
        }
    });
    let mut v = hits.into_inner().unwrap();
    v.sort(); v.dedup();
    for (d, f) in &v { println!("{d} {f:08x}"); }
    eprintln!("hits: {}", v.len());
}
