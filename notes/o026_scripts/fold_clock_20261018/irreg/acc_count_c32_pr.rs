// Exact accident counts of the horizon minor e_3 e_2 - e_4 e_1 (line (x^20,x^18), rung 2) at conductor 32,
// over ALL C(32,14) = 471 435 600 hole sets, for a list of split primes p = 1 mod 32, one prime ideal each
// (a fixed primitive 32nd root omega).  Rotation x -> cx multiplies the minor by a unit, so accidents are
// rotation-invariant: enumerate rotation-canonical masks only and add the orbit size.
// POWER-RESIDUE VARIANT: tallies the class of D(T) mod p in F_p^x / (F_p^x)^16 (index of D^{(p-1)/16} in <omega^2>, omega of order 32),
// class 16 = zero.  Rotation T -> T+c multiplies D by omega^{5c}, which shifts the class by 5c(p-1)/32 mod 16; with p = 1 mod 512
// the shift vanishes and the class is a rotation invariant, so the tally is an orbit-level test (orbit sizes 32 or 16).  Output per prime: p, omega, counts of the 17 classes.
use std::env;
fn modpow(mut b: u64, mut e: u64, m: u64) -> u64 { let mut r = 1u64; b %= m; while e > 0 { if e & 1 == 1 { r = (r as u128 * b as u128 % m as u128) as u64; } b = (b as u128 * b as u128 % m as u128) as u64; e >>= 1; } r }
fn is_prime(n: u64) -> bool { if n < 2 { return false; } let mut d = 2u64; while d * d <= n { if n % d == 0 { return false; } d += 1; } true }
fn root32(p: u64) -> u64 { for g in 2..p { let w = modpow(g, (p - 1) / 32, p); if modpow(w, 16, p) == p - 1 { return w; } } 0 }
fn canonical(mask: u32) -> Option<u32> { // smallest rotation; return orbit size if mask is the smallest, else None
    let mut m = mask; let mut best = mask; let mut period = 32u32;
    for r in 1..32 { m = m.rotate_left(1); if m < best { return None; } if m == best && period == 32 { period = r; } }
    Some(period)
}
fn main() {
    let args: Vec<String> = env::args().collect();
    let lo: u64 = args[1].parse().unwrap(); let hi: u64 = args[2].parse().unwrap(); let maxp: usize = args[3].parse().unwrap(); let step: u64 = if args.len() > 4 { args[4].parse().unwrap() } else { 32 };
    let mut primes = Vec::new(); let mut p = lo - lo % step + 1; if p < lo { p += step; }
    while p < hi && primes.len() < maxp { if is_prime(p) { primes.push(p); } p += step; }
    let np = primes.len();
    let omegas: Vec<u64> = primes.iter().map(|&p| root32(p)).collect();
    let pw: Vec<Vec<u64>> = (0..np).map(|i| (0..32).map(|t| modpow(omegas[i], t, primes[i])).collect()).collect();
    let mut counts = vec![[0u64; 17]; np];
    let mut total: u64 = 0;
    // enumerate all 14-subsets of 32 as masks via Gosper's hack
    let mut mask: u32 = (1u32 << 14) - 1;
    let limit: u32 = (1u32 << 14) - 1 << 18;
    loop {
        if let Some(period) = canonical(mask) {
            let orbit = period as u64; total += orbit;
            let mut pts = [0usize; 14]; let mut k = 0; for t in 0..32 { if mask >> t & 1 == 1 { pts[k] = t; k += 1; } }
            for i in 0..np {
                let p = primes[i]; let pwi = &pw[i];
                // e_0..e_4 of {omega^t}: product of (1 + omega^t z) truncated at z^4
                let mut e = [1u64, 0, 0, 0, 0];
                for &t in pts.iter() { let x = pwi[t]; for j in (1..5).rev() { e[j] = (e[j] + (e[j-1] as u128 * x as u128 % p as u128) as u64) % p; } }
                let d = ((e[3] as u128 * e[2] as u128 % p as u128 + p as u128 - e[4] as u128 * e[1] as u128 % p as u128) % p as u128) as u64;
                if d == 0 { counts[i][16] += orbit; } else { let c = modpow(d, (p - 1) / 16, p); let mut k = 0; let w2 = pwi[2]; let mut x = 1u64; while x != c { x = (x as u128 * w2 as u128 % p as u128) as u64; k += 1; } counts[i][k] += orbit; }
            }
        }
        if mask >= limit { break; }
        let c = mask & mask.wrapping_neg(); let r = mask + c; mask = (((r ^ mask) >> 2) / c) | r;
    }
    eprintln!("configurations enumerated: {}", total);
    for i in 0..np { print!("{} {}", primes[i], omegas[i]); for k in 0..17 { print!(" {}", counts[i][k]); } println!(); }
}
