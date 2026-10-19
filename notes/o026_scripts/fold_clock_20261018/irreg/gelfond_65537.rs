// Gelfond at the Fermat prime: integers n < 2^32 of binary weight 14 (= hole sets of size 14 of the polygon <2> in F_65537),
// counted by residue class n mod 65537 (= first moment p_1(T) = sum of 2^j over T).  Output: min, max, mean of class counts, chi-square.
fn main() {
    let p: u64 = 65537; let mut cnt = vec![0u64; p as usize];
    let mut m: u64 = (1u64 << 14) - 1; let limit: u64 = ((1u64 << 14) - 1) << 18;
    loop { cnt[(m % p) as usize] += 1; if m >= limit { break; } let c = m & m.wrapping_neg(); let r = m + c; m = (((r ^ m) >> 2) / c) | r; }
    let tot: u64 = cnt.iter().sum(); let mean = tot as f64 / p as f64;
    let mn = *cnt.iter().min().unwrap(); let mx = *cnt.iter().max().unwrap();
    let chi: f64 = cnt.iter().map(|&c| (c as f64 - mean).powi(2) / mean).sum();
    println!("total {} classes {} mean {:.2} min {} max {} chi2/dof {:.3} max|dev|/sqrt(mean) {:.2}", tot, p, mean, mn, mx, chi / (p as f64 - 1.0), ((mx as f64 - mean).max(mean - mn as f64)) / mean.sqrt());
}
