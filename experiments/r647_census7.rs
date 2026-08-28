// R647 -- THE j = 7 CENSUS AT CONDUCTOR 32 (exhaustive Gray-code walk).
// Records every S with e7(S) = 0 in F2[x]/(x^32+1) and |S| >= 7.
// State (f, e2..e7); adjoining u adds x^u e_{j-1} to e_j.
// Build: rustc -O r647_census7.rs   Run: ./r647_census7 > census7_hits.txt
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
                    let mut e = [0u32; 8]; // e[2..=7]
                    let mut fp = 0u32;
                    for u in 0..32 {
                        if (f >> u) & 1 == 1 {
                            for j in (3..=7).rev() { e[j] ^= e[j-1].rotate_left(u); }
                            e[2] ^= fp.rotate_left(u);
                            fp ^= 1 << u;
                        }
                    }
                    for j in 0..per {
                        if e[7] == 0 && f.count_ones() >= 7 { local.push(f); }
                        let idx = i0 + j + 1;
                        if idx == total { break; }
                        let u = idx.trailing_zeros();
                        if (f >> u) & 1 == 0 {
                            for k in (3..=7).rev() { e[k] ^= e[k-1].rotate_left(u); }
                            e[2] ^= f.rotate_left(u);
                            f ^= 1 << u;
                        } else {
                            f ^= 1 << u;
                            e[2] ^= f.rotate_left(u);
                            for k in 3..=7 { e[k] ^= e[k-1].rotate_left(u); }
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
    eprintln!("j=7 collisions at h=32 (|S| >= 7): {}", v.len());
}
