// R638 -- THE COMPLETE CENSUS AT CONDUCTOR 32 (and 16), by Gray-code walk.
//
// Enumerates ALL 2^h supports S of Z/h (h = 16, 32) and records every S whose
// e3(S) mod 2 lies in the top-2 socle space of F2[x]/(x^h+1) = F2[w]/w^h:
//     v(e3(S)) >= h-2,  i.e.  e3 in {0, w^{h-2}, w^{h-1}, w^{h-2}+w^{h-1}}.
// e3 = 0 is the Boolean-phase collision set; the other three targets are the
// decorated node problems induced one level down by a complete sibling
// (R638 note, sec. decorated tower).
//
// Incremental updates under toggling element u (Gray code):
//   add u:    e3 ^= rot(e2,u); e2 ^= rot(f,u); f ^= 1<<u     (old values)
//   remove u: f ^= 1<<u; e2 ^= rot(f,u); e3 ^= rot(e2,u)     (new values)
// since adjoining u contributes x^u*e2(S) to e3 and x^u*f_S to e2.
//
// Masks are coefficient vectors of F2[x]/(x^h+1); w^{h-1} = all-ones,
// w^{h-2} = even positions (Lucas).  Output: one line per hit,
// "h fmask e3mask" in hex, to stdout; summary to stderr.
//
// Build: rustc -O r638_census32.rs   Run: ./r638_census32 > hits.txt

use std::sync::Mutex;
use std::thread;

fn scratch(f: u32, h: u32, rot: fn(u32, u32) -> u32) -> (u32, u32) {
    // e2, e3 from scratch for support mask f
    let (mut e2, mut e3, mut g) = (0u32, 0u32, 0u32);
    let mut fp = 0u32; // running indicator of elements already inserted
    for u in 0..h {
        if (f >> u) & 1 == 1 {
            e3 ^= rot(e2, u);
            e2 ^= rot(fp, u);
            fp ^= 1 << u;
        }
    }
    g = fp; debug_assert_eq!(g, f & if h == 32 { !0 } else { (1 << h) - 1 });
    let _ = g;
    (e2, e3)
}

fn run(h: u32) -> Vec<(u32, u32)> {
    let rot: fn(u32, u32) -> u32 = if h == 32 {
        |a, u| a.rotate_left(u)
    } else {
        |a, u| ((a << u) | (a >> (16 - u))) & 0xFFFF
    };
    let top1: u32 = if h == 32 { 0xFFFF_FFFF } else { 0xFFFF }; // w^{h-1}
    let top2: u32 = if h == 32 { 0x5555_5555 } else { 0x5555 }; // w^{h-2}
    let total: u64 = 1u64 << h;
    let nchunks: u64 = if h == 32 { 1024 } else { 4 };
    let per: u64 = total / nchunks;
    let hits = Mutex::new(Vec::<(u32, u32)>::new());
    let nthreads = 8u64;
    thread::scope(|sc| {
        for t in 0..nthreads {
            let hits = &hits;
            sc.spawn(move || {
                let mut local = Vec::new();
                let mut c = t;
                while c < nchunks {
                    let i0 = c * per;
                    let mut f = (i0 ^ (i0 >> 1)) as u32; // gray(i0)
                    let (mut e2, mut e3) = scratch(f, h, rot);
                    for j in 0..per {
                        if e3 == 0 || e3 == top1 || e3 == top2 || e3 == top1 ^ top2 {
                            local.push((f, e3));
                        }
                        let idx = i0 + j + 1;
                        if idx == total { break; }
                        let u = idx.trailing_zeros();
                        if (f >> u) & 1 == 0 {
                            e3 ^= rot(e2, u); e2 ^= rot(f, u); f ^= 1 << u;
                        } else {
                            f ^= 1 << u; e2 ^= rot(f, u); e3 ^= rot(e2, u);
                        }
                    }
                    c += nthreads;
                }
                hits.lock().unwrap().extend(local);
            });
        }
    });
    hits.into_inner().unwrap()
}

fn main() {
    for h in [16u32, 32] {
        let mut v = run(h);
        v.sort(); v.dedup();
        let ncoll = v.iter().filter(|(f, e)| *e == 0 && f.count_ones() >= 3).count();
        eprintln!("h={h}: socle-2 hits={} exact collisions(|S|>=3)={}", v.len(), ncoll);
        for (f, e) in &v {
            println!("{h} {f:08x} {e:08x}");
        }
    }
}
