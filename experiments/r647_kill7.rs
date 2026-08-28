// R647 -- the j = 7 KILL at conductor 32, over the full census.
// For each S: E = e7(S) mod 4 in Z[x]/(x^32+1) (x^32 = -1 wraps), target = (E/2) mod 2;
// rows D_s = x^s e6 + x^{2s} e5 + ... + x^{6s} e1 + x^{7s} (mod 2); kill <=> target
// not in span{D_s}.  Reads hex masks on stdin; prints failures; summary on stderr.
// Build: rustc -O r647_kill7.rs   Run: ./r647_kill7 < census7_hits.txt
use std::io::{self, Read};

const H: usize = 32;

fn main() {
    let mut inp = String::new();
    io::stdin().read_to_string(&mut inp).unwrap();
    let (mut total, mut killed) = (0u64, 0u64);
    for line in inp.lines() {
        let f = u32::from_str_radix(line.trim(), 16).unwrap();
        // digests mod 4: lev[j][i], j = 0..=7
        let mut lev = [[0i32; H]; 8];
        lev[0][0] = 1;
        for s in 0..H {
            if (f >> s) & 1 == 1 {
                for j in (1..=7).rev() {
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
        let e7 = lev[7];
        let mut tgt: u32 = 0;
        let mut even = true;
        for i in 0..H {
            if e7[i] % 2 != 0 { even = false; }
            if (e7[i] / 2) % 2 == 1 { tgt |= 1 << i; }
        }
        assert!(even, "not a collision mod 2!");
        // mod-2 masks
        let mut m = [0u32; 8];
        for j in 1..=7 {
            for i in 0..H {
                if lev[j][i] % 2 == 1 { m[j] |= 1 << i; }
            }
        }
        // rows and Gaussian elimination
        let mut basis: Vec<u32> = Vec::new();
        for s in 0..H as u32 {
            if (f >> s) & 1 == 1 {
                let mut row = 1u32.rotate_left((7 * s) % 32);
                for i in 1..=6u32 {
                    row ^= m[(7 - i) as usize].rotate_left((i * s) % 32);
                }
                let mut r = row;
                for &b in &basis { r = r.min(r ^ b); }
                if r != 0 { basis.push(r); basis.sort_unstable_by(|a, b| b.cmp(a)); }
            }
        }
        let mut t = tgt;
        for &b in &basis { t = t.min(t ^ b); }
        total += 1;
        if t != 0 { killed += 1; } else { println!("NOT KILLED {f:08x}"); }
    }
    eprintln!("j=7 kill at h=32: {killed}/{total}");
}
