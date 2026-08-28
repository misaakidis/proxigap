// R648 -- j = 9: census at conductor 32 (exhaustive) + mod-4 kill, one program.
// Census: e9(S) = 0 mod 2, |S| >= 9.  Kill: E = e9 mod 4, target (E/2), rows
// D_s = sum_{i=1..9} x^{is} e_{9-i} (mod 2).  Prints mod-4 survivors; summary on stderr.
// Build: rustc -O r648_j9.rs   Run: ./r648_j9 > j9_fails.txt
use std::sync::Mutex;
use std::thread;

const H: usize = 32;
const J: usize = 9;

fn kill(f: u32) -> bool {
    let mut lev = [[0i32; H]; J + 1];
    lev[0][0] = 1;
    for s in 0..H {
        if (f >> s) & 1 == 1 {
            for j in (1..=J).rev() {
                let src = lev[j - 1];
                for i in 0..H {
                    let v = src[i];
                    if v != 0 {
                        let k = i + s;
                        if k < H { lev[j][k] = (lev[j][k] + v).rem_euclid(4); }
                        else { lev[j][k - H] = (lev[j][k - H] - v).rem_euclid(4); }
                    }
                }
            }
        }
    }
    let mut tgt: u32 = 0;
    for i in 0..H {
        assert!(lev[J][i] % 2 == 0);
        if (lev[J][i] / 2) % 2 == 1 { tgt |= 1 << i; }
    }
    let mut m = [0u32; J + 1];
    m[0] = 1;
    for j in 1..=J {
        for i in 0..H {
            if lev[j][i] % 2 == 1 { m[j] |= 1 << i; }
        }
    }
    let mut basis: Vec<u32> = Vec::new();
    for s in 0..H as u32 {
        if (f >> s) & 1 == 1 {
            let mut row = 0u32;
            for i in 1..=J as u32 {
                row ^= m[J - i as usize].rotate_left((i * s) % 32);
            }
            let mut r = row;
            for &b in &basis { r = r.min(r ^ b); }
            if r != 0 { basis.push(r); basis.sort_unstable_by(|a, b| b.cmp(a)); }
        }
    }
    let mut t = tgt;
    for &b in &basis { t = t.min(t ^ b); }
    t != 0
}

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
                    let mut e = [0u32; J + 1];
                    let mut fp = 0u32;
                    for u in 0..32 {
                        if (f >> u) & 1 == 1 {
                            for j in (3..=J).rev() { e[j] ^= e[j - 1].rotate_left(u); }
                            e[2] ^= fp.rotate_left(u);
                            fp ^= 1 << u;
                        }
                    }
                    for j in 0..per {
                        if e[J] == 0 && f.count_ones() >= J as u32 { local.push(f); }
                        let idx = i0 + j + 1;
                        if idx == total { break; }
                        let u = idx.trailing_zeros();
                        if (f >> u) & 1 == 0 {
                            for k in (3..=J).rev() { e[k] ^= e[k - 1].rotate_left(u); }
                            e[2] ^= f.rotate_left(u);
                            f ^= 1 << u;
                        } else {
                            f ^= 1 << u;
                            e[2] ^= f.rotate_left(u);
                            for k in 3..=J { e[k] ^= e[k - 1].rotate_left(u); }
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
    let mut fails = 0u64;
    for &f in &v {
        if !kill(f) { fails += 1; println!("{f:08x}"); }
    }
    eprintln!("j=9 census at h=32: {}; mod-4 survivors: {}", v.len(), fails);
}
