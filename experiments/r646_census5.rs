// R646 -- THE j = 5 CENSUS AT CONDUCTOR 32 (exhaustive, Gray-code walk).
//
// Sweeps ALL 2^32 supports S of Z/32 and records every S with e5(S) = 0 in
// F2[x]/(x^32+1) and |S| >= 5 -- the Boolean phase of the j = 5 record.
// State (f, e2, e3, e4, e5) updated incrementally: adjoining u adds x^u e_{j-1} to e_j.
// Output: "f_hex" lines.  Build: rustc -O r646_census5.rs
use std::sync::Mutex;
use std::thread;

fn main() {
    let total: u64 = 1u64 << 32;
    let nchunks: u64 = 1024;
    let per: u64 = total / nchunks;
    let hits = Mutex::new(Vec::<u32>::new());
    thread::scope(|sc| {
        for th in 0..8u64 {
            let hits = &hits;
            sc.spawn(move || {
                let mut local = Vec::new();
                let mut ch = th;
                while ch < nchunks {
                    let i0 = ch * per;
                    let mut f = (i0 ^ (i0 >> 1)) as u32;
                    let (mut e2, mut e3, mut e4, mut e5, mut fp) = (0u32, 0u32, 0u32, 0u32, 0u32);
                    for u in 0..32 {
                        if (f >> u) & 1 == 1 {
                            e5 ^= e4.rotate_left(u);
                            e4 ^= e3.rotate_left(u);
                            e3 ^= e2.rotate_left(u);
                            e2 ^= fp.rotate_left(u);
                            fp ^= 1 << u;
                        }
                    }
                    for j in 0..per {
                        if e5 == 0 && f.count_ones() >= 5 { local.push(f); }
                        let idx = i0 + j + 1;
                        if idx == total { break; }
                        let u = idx.trailing_zeros();
                        if (f >> u) & 1 == 0 {
                            e5 ^= e4.rotate_left(u); e4 ^= e3.rotate_left(u);
                            e3 ^= e2.rotate_left(u); e2 ^= f.rotate_left(u); f ^= 1 << u;
                        } else {
                            f ^= 1 << u; e2 ^= f.rotate_left(u); e3 ^= e2.rotate_left(u);
                            e4 ^= e3.rotate_left(u); e5 ^= e4.rotate_left(u);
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
    for f in &v { println!("{f:08x}"); }
    eprintln!("j=5 collisions at h=32 (|S| >= 5): {}", v.len());
}
