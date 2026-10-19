// Linear-complexity view: for every hole set T of size 14 in mu_32 (rotation representatives), the power sums p_k = sum_{y in T} y^k mod p
// and the Hankel determinants H_k = det(p_{i+j+1})_{i,j<k}, k = 1..7 (whose vanishing is a jump of the linear-complexity profile of the
// syndrome sequence, i.e. a spurious short recurrence).  Output per k: number of T with H_k = 0, the number of those that are antipodal
// unions (forced for odd k, since p_odd = 0), and |X'|/p.
use std::env;
fn mulm(a: u64, b: u64, p: u64) -> u64 { (a as u128 * b as u128 % p as u128) as u64 }
fn modpow(mut b: u64, mut e: u64, m: u64) -> u64 { let mut r = 1u64; b %= m; while e > 0 { if e & 1 == 1 { r = mulm(r, b, m); } b = mulm(b, b, m); e >>= 1; } r }
fn inv(a: u64, p: u64) -> u64 { modpow(a, p - 2, p) }
fn root32(p: u64) -> u64 { for g in 2..p { let w = modpow(g, (p - 1) / 32, p); if modpow(w, 16, p) == p - 1 { return w; } } 0 }
fn canonical(mask: u32) -> Option<u32> { let mut m = mask; let mut best = mask; let mut period = 32u32;
    for r in 1..32 { m = m.rotate_left(1); if m < best { return None; } if m == best && period == 32 { period = r; } } Some(period) }
fn det_mod(mut a: Vec<Vec<u64>>, p: u64) -> u64 { let n = a.len(); let mut d = 1u64;
    for c in 0..n { let mut piv = n; for r in c..n { if a[r][c] != 0 { piv = r; break; } } if piv == n { return 0; }
        if piv != c { a.swap(piv, c); d = (p - d) % p; } d = mulm(d, a[c][c], p); let iv = inv(a[c][c], p);
        for r in c+1..n { if a[r][c] != 0 { let f = mulm(a[r][c], iv, p); for k in c..n { let s = mulm(f, a[c][k], p); a[r][k] = (a[r][k] + p - s) % p; } } } }
    d }
fn main() {
    let args: Vec<String> = env::args().collect(); let p: u64 = args[1].parse().unwrap();
    let w = root32(p); let pw: Vec<u64> = (0..32).map(|t| modpow(w, t, p)).collect();
    let mut zeros = [0u64; 8]; let mut zeros_anti = [0u64; 8]; let mut total = 0u64;
    let mut mask: u32 = (1u32 << 14) - 1; let limit: u32 = (1u32 << 14) - 1 << 18;
    loop {
        if let Some(period) = canonical(mask) {
            let orbit = period as u64; total += orbit; let anti = mask.rotate_left(16) == mask;
            let mut ps = [0u64; 15];
            for k in 1..15 { let mut s = 0u64; for t in 0..32 { if mask >> t & 1 == 1 { s = (s + modpow(pw[t], k as u64, p)) % p; } } ps[k] = s; }
            for k in 1..8 { let m: Vec<Vec<u64>> = (0..k).map(|i| (0..k).map(|j| ps[i + j + 1]).collect()).collect();
                if det_mod(m, p) == 0 { zeros[k] += orbit; if anti { zeros_anti[k] += orbit; } } }
        }
        if mask >= limit { break; }
        let c = mask & mask.wrapping_neg(); let r = mask + c; mask = (((r ^ mask) >> 2) / c) | r;
    }
    println!("p {} total {} random |X'|/p {:.1}", p, total, (total - 11440) as f64 / p as f64);
    for k in 1..8 { println!("k {} H_k = 0: {} (antipodal unions among them {}) excess {} ", k, zeros[k], zeros_anti[k], zeros[k] as i64 - zeros_anti[k] as i64); }
}
