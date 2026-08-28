// R649 -- THE KILL-FRONTIER WALK: locate vertices of the multi-prime kill polytope K_j.
//
// mode "face J P CAP FILE":  for each census member (hex masks, one per line; lines with
//   3 fields use field 2 and require field 1 == 32, field 3 == 0), |S| <= CAP, walk ALL
//   sign words (Gray code over flips, global-flip symmetry halves the space for odd J) and
//   report members where some word makes e_J(U) = 0 in F_P[x]/(x^32+1)  -- i.e. the pure
//   mod-P face FAILS to kill.
// mode "mixed9 FILE": for each j=9 mod-4 survivor, enumerate the affine mod-4 word space
//   and test e_9(U) mod 3 on each word -- the joint mod-12 certificate.
// Build: rustc -O r649_frontier.rs   Summary on stderr; failing members on stdout.
use std::env;
use std::fs;

const H: usize = 32;

fn face(j: usize, p: u8, cap: u32, file: &str) {
    let data = fs::read_to_string(file).unwrap();
    let (mut total, mut skipped, mut notkilled) = (0u64, 0u64, 0u64);
    for line in data.lines() {
        let fs_: Vec<&str> = line.split_whitespace().collect();
        let f = if fs_.len() == 3 {
            if fs_[0] != "32" { continue; }
            if u32::from_str_radix(fs_[2], 16).unwrap() != 0 { continue; }
            u32::from_str_radix(fs_[1], 16).unwrap()
        } else { u32::from_str_radix(fs_[0], 16).unwrap() };
        let n = f.count_ones();
        if n < j as u32 { continue; }
        total += 1;
        if n > cap { skipped += 1; continue; }
        let pts: Vec<u32> = (0..32).filter(|&s| (f >> s) & 1 == 1).collect();
        // digests e_0..e_j over F_p, signed points sigma_s * z^{pts[s]}
        let mut lev = vec![[0u8; H]; j + 1];
        lev[0][0] = 1;
        let addpt = |lev: &mut Vec<[u8; H]>, s: u32, sgn: u8, j: usize, p: u8| {
            for lj in (1..=j).rev() {
                let src = lev[lj - 1];
                for i in 0..H {
                    let v = src[i];
                    if v != 0 {
                        let k = i + s as usize;
                        let (idx, mut val) = if k < H { (k, (sgn as u16 * v as u16) % p as u16) }
                            else { (k - H, (p as u16 - (sgn as u16 * v as u16) % p as u16) % p as u16) };
                        val = (lev[lj][idx] as u16 + val) % p as u16;
                        lev[lj][idx] = val as u8;
                    }
                }
            }
        };
        let rempt = |lev: &mut Vec<[u8; H]>, s: u32, sgn: u8, j: usize, p: u8| {
            // remove: e'_l = e_l - x e'_{l-1}, top-down using NEW lower digests
            for lj in 1..=j {
                let src = lev[lj - 1];  // already updated (new)
                for i in 0..H {
                    let v = src[i];
                    if v != 0 {
                        let k = i + s as usize;
                        let (idx, sub) = if k < H { (k, (sgn as u16 * v as u16) % p as u16) }
                            else { (k - H, (p as u16 - (sgn as u16 * v as u16) % p as u16) % p as u16) };
                        lev[lj][idx] = ((lev[lj][idx] as u16 + p as u16 - sub) % p as u16) as u8;
                    }
                }
            }
        };
        for &s in &pts { addpt(&mut lev, s, 1, j, p); }
        let mut sigma = vec![1u8; pts.len()]; // 1 = +, p-1 = -
        let steps: u64 = 1u64 << (pts.len() - 1); // global flip symmetry (odd j)
        let mut hit = false;
        if lev[j].iter().all(|&v| v == 0) { hit = true; }
        let mut idx: u64 = 0;
        while !hit && idx + 1 < steps {
            idx += 1;
            let b = idx.trailing_zeros() as usize;
            let s = pts[b];
            let old = sigma[b];
            let new = p - old; // negate mod p... (p - old) works since old in {1,p-1}
            rempt(&mut lev, s, old, j, p);
            addpt(&mut lev, s, new % p, j, p);
            sigma[b] = new % p;
            if lev[j].iter().all(|&v| v == 0) { hit = true; }
        }
        if hit { notkilled += 1; println!("{f:08x}"); }
    }
    eprintln!("face j={j} p={p}: members {total} (skipped>{cap}: {skipped}); NOT killed by pure mod-{p}: {notkilled}");
}

fn mixed9(file: &str) {
    let data = fs::read_to_string(file).unwrap();
    let j = 9usize;
    let (mut total, mut alive) = (0u64, 0u64);
    for line in data.lines() {
        let f = u32::from_str_radix(line.trim(), 16).unwrap();
        total += 1;
        let pts: Vec<u32> = (0..32).filter(|&s| (f >> s) & 1 == 1).collect();
        let n = pts.len();
        // mod-4 digests
        let mut lev = [[0i32; H]; 10];
        lev[0][0] = 1;
        for &s in &pts {
            for lj in (1..=j).rev() {
                let src = lev[lj - 1];
                for i in 0..H {
                    let v = src[i];
                    if v != 0 {
                        let k = i + s as usize;
                        if k < H { lev[lj][k] = (lev[lj][k] + v).rem_euclid(4); }
                        else { lev[lj][k - H] = (lev[lj][k - H] - v).rem_euclid(4); }
                    }
                }
            }
        }
        let mut tgt: u32 = 0;
        let mut m = [0u32; 10];
        m[0] = 1;
        for lj in 1..=j {
            for i in 0..H {
                if lev[lj][i] % 2 == 1 { m[lj] |= 1 << i; }
            }
        }
        for i in 0..H {
            if (lev[j][i] / 2) % 2 == 1 { tgt |= 1 << i; }
        }
        // rows
        let mut rows = Vec::new();
        for &s in &pts {
            let mut row = 0u32;
            for k in 1..=j as u32 {
                row ^= m[j - k as usize].rotate_left((k * s) % 32);
            }
            rows.push(row);
        }
        // solve
        let mut piv: Vec<(u32, u32)> = Vec::new();
        for i in 0..n {
            let (mut v, mut g) = (rows[i], 1u32 << i);
            for &(pv, pg) in &piv {
                if (v ^ pv) < v { v ^= pv; g ^= pg; }
            }
            if v != 0 { piv.push((v, g)); piv.sort_unstable_by(|a, b| b.0.cmp(&a.0)); }
        }
        let (mut t, mut part) = (tgt, 0u32);
        for &(pv, pg) in &piv {
            if (t ^ pv) < t { t ^= pv; part ^= pg; }
        }
        assert!(t == 0);
        let mut kb: Vec<u32> = Vec::new();
        for i in 0..n {
            let (mut v, mut g) = (rows[i], 1u32 << i);
            for &(pv, pg) in &piv {
                if (v ^ pv) < v { v ^= pv; g ^= pg; }
            }
            if v == 0 && g != 0 {
                let mut gg = g;
                for &b in &kb { gg = gg.min(gg ^ b); }
                if gg != 0 { kb.push(gg); kb.sort_unstable_by(|a, b| b.cmp(a)); }
            }
        }
        let dim = kb.len();
        // for each word in the affine space: e9 mod 3 from scratch
        let mut found = false;
        for msk in 0..(1u64 << dim) {
            let mut eps = part;
            let mut mm = msk;
            let mut i = 0;
            while mm != 0 {
                if mm & 1 == 1 { eps ^= kb[i]; }
                mm >>= 1; i += 1;
            }
            let mut l3 = [[0u8; H]; 10];
            l3[0][0] = 1;
            for (bi, &s) in pts.iter().enumerate() {
                let sgn: u8 = if (eps >> bi) & 1 == 1 { 2 } else { 1 };
                for lj in (1..=j).rev() {
                    let src = l3[lj - 1];
                    for i2 in 0..H {
                        let v = src[i2];
                        if v != 0 {
                            let k = i2 + s as usize;
                            let (idx, val) = if k < H { (k, (sgn as u16 * v as u16) % 3) }
                                else { (k - H, (3 - (sgn as u16 * v as u16) % 3) % 3) };
                            l3[lj][idx] = ((l3[lj][idx] as u16 + val) % 3) as u8;
                        }
                    }
                }
            }
            if l3[j].iter().all(|&v| v == 0) { found = true; break; }
        }
        if found { alive += 1; println!("{f:08x}"); }
    }
    eprintln!("mixed9 (mod 12 = mod-4 words tested mod 3): members {total}; alive mod 12: {alive}");
}

fn main() {
    let a: Vec<String> = env::args().collect();
    match a[1].as_str() {
        "face" => face(a[2].parse().unwrap(), a[3].parse().unwrap(), a[4].parse().unwrap(), &a[5]),
        "mixed9" => mixed9(&a[2]),
        _ => panic!(),
    }
}
