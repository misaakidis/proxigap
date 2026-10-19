// Exact accident counts of the horizon minor e_3 e_2 - e_4 e_1 at conductor 32 at DEGREE-TWO primes:
// p = 17 mod 32, residue field F_{p^2} = F_p[s]/(s^2 - n) containing mu_32; the prime ideal of Z[zeta_32] has norm p^2.
// Frobenius (decomposition group) acts on hole sets by t -> 17 t mod 32 (adds 16 to odd positions); a configuration counts as
// Frobenius-fixed when some rotation of it is fixed (the minor of a rotation is a unit times the minor).
// Output per prime: p, total accidents, exact zeros (antipodal unions), Frobenius-fixed non-exact accidents, other accidents,
// number of Frobenius-fixed non-exact configurations, |X|.
use std::env;
fn mulm(a: u64, b: u64, p: u64) -> u64 { (a as u128 * b as u128 % p as u128) as u64 }
fn modpow(mut b: u64, mut e: u64, m: u64) -> u64 { let mut r = 1u64; b %= m; while e > 0 { if e & 1 == 1 { r = mulm(r, b, m); } b = mulm(b, b, m); e >>= 1; } r }
fn is_prime(n: u64) -> bool { if n < 2 { return false; } let mut d = 2u64; while d * d <= n { if n % d == 0 { return false; } d += 1; } true }
#[derive(Clone, Copy)] struct F2 { a: u64, b: u64 }
fn f2mul(x: F2, y: F2, p: u64, n: u64) -> F2 { F2 { a: (mulm(x.a, y.a, p) + mulm(mulm(x.b, y.b, p), n, p)) % p, b: (mulm(x.a, y.b, p) + mulm(x.b, y.a, p)) % p } }
fn f2add(x: F2, y: F2, p: u64) -> F2 { F2 { a: (x.a + y.a) % p, b: (x.b + y.b) % p } }
fn f2pow(mut x: F2, mut e: u64, p: u64, n: u64) -> F2 { let mut r = F2 { a: 1, b: 0 }; while e > 0 { if e & 1 == 1 { r = f2mul(r, x, p, n); } x = f2mul(x, x, p, n); e >>= 1; } r }
fn nonres(p: u64) -> u64 { for n in 2..p { if modpow(n, (p - 1) / 2, p) == p - 1 { return n; } } 0 }
fn root32(p: u64, n: u64) -> F2 { let q = p * p; for a in 1..p { let x = F2 { a, b: 1 }; let w = f2pow(x, (q - 1) / 32, p, n); let w16 = f2pow(w, 16, p, n); if w16.a == p - 1 && w16.b == 0 { return w; } } F2 { a: 0, b: 0 } }
fn canonical(mask: u32) -> Option<u32> { let mut m = mask; let mut best = mask; let mut period = 32u32;
    for r in 1..32 { m = m.rotate_left(1); if m < best { return None; } if m == best && period == 32 { period = r; } } Some(period) }
fn frob17(mask: u32) -> u32 { let mut r = 0u32; for t in 0..32 { if mask >> t & 1 == 1 { r |= 1 << ((17 * t) % 32); } } r }
// rotation by an odd c does not commute with Frobenius, but D(T+c) is a unit times D(T): classify by ORBITS having a Frobenius-fixed member
fn orbit_has_fixed(mask: u32) -> bool { let mut m = mask; for _ in 0..32 { if frob17(m) == m { return true; } m = m.rotate_left(1); } false }
fn main() {
    let args: Vec<String> = env::args().collect();
    let lo: u64 = args[1].parse().unwrap(); let hi: u64 = args[2].parse().unwrap(); let maxp: usize = args[3].parse().unwrap(); let dump = args.len() > 4;
    let mut primes = Vec::new(); let mut p = lo - lo % 32 + 17; if p < lo { p += 32; }
    while p < hi && primes.len() < maxp { if is_prime(p) { primes.push(p); } p += 32; }
    let np = primes.len();
    let ns: Vec<u64> = primes.iter().map(|&p| nonres(p)).collect();
    let omegas: Vec<F2> = (0..np).map(|i| root32(primes[i], ns[i])).collect();
    let pw: Vec<Vec<F2>> = (0..np).map(|i| (0..32).map(|t| f2pow(omegas[i], t, primes[i], ns[i])).collect()).collect();
    let mut tot = vec![0u64; np]; let mut fixed_acc = vec![0u64; np]; let mut other = vec![0u64; np];
    let mut exact: u64 = 0; let mut fixed_cfg: u64 = 0; let mut total: u64 = 0;
    let mut mask: u32 = (1u32 << 14) - 1; let limit: u32 = (1u32 << 14) - 1 << 18;
    loop {
        if let Some(period) = canonical(mask) {
            let orbit = period as u64; total += orbit;
            let is_exact = mask.rotate_left(16) == mask; let is_fixed = orbit_has_fixed(mask);
            if is_exact { exact += orbit; } else if is_fixed { fixed_cfg += orbit; }
            let mut pts = [0usize; 14]; let mut k = 0; for t in 0..32 { if mask >> t & 1 == 1 { pts[k] = t; k += 1; } }
            for i in 0..np {
                let p = primes[i]; let n = ns[i]; let pwi = &pw[i];
                let mut e = [F2 { a: 1, b: 0 }, F2 { a: 0, b: 0 }, F2 { a: 0, b: 0 }, F2 { a: 0, b: 0 }, F2 { a: 0, b: 0 }];
                for &t in pts.iter() { let x = pwi[t]; for j in (1..5).rev() { e[j] = f2add(e[j], f2mul(e[j - 1], x, p, n), p); } }
                let m1 = f2mul(e[3], e[2], p, n); let m2 = f2mul(e[4], e[1], p, n);
                if m1.a == m2.a && m1.b == m2.b { tot[i] += orbit; if !is_exact { if is_fixed { fixed_acc[i] += orbit; } else { other[i] += orbit; if dump { println!("M {} {:032b} {}", p, mask, orbit); } } } }
            }
        }
        if mask >= limit { break; }
        let c = mask & mask.wrapping_neg(); let r = mask + c; mask = (((r ^ mask) >> 2) / c) | r;
    }
    eprintln!("configurations {} exact {} frobenius-fixed non-exact {}", total, exact, fixed_cfg);
    for i in 0..np { println!("{} {} {} {} {} {} {}", primes[i], tot[i], exact, fixed_acc[i], other[i], fixed_cfg, total); }
}
