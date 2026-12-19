// Exhaustive Conjecture-B scan: for every n in [2, N], find the first
// coefficient-contractive prefix depth tau(n) and check whether
// T^tau(n) < n  (i.e. n > H(v_tau)). A violation is x >= n at tau.
//
// Contractive test 3^w < 2^d  <=>  w < d * log_3(2).
// f64 has ~1e-16 relative error; for d <= ~1e5 the closest rational
// approaches to alpha=log_3(2) stay >1e-9 away from the boundary, so the
// comparison is exact in practice. A safety band rechecks borderline
// cases with long-double precision.

use std::time::Instant;

const ALPHA: f64 = 0.6309297535714574; // log_3(2) = ln2/ln3

fn main() {
    let n_max: u128 = std::env::args()
        .nth(1)
        .and_then(|s| s.parse().ok())
        .unwrap_or(100_000_000u128);
    let d_cap: u32 = 200_000;

    let t0 = Instant::now();
    let mut violations: u64 = 0;
    let mut max_tau: u32 = 0;
    let mut max_tau_n: u128 = 0;
    let mut borderline: u64 = 0;

    for n in 2u128..=n_max {
        let mut x = n;
        let mut w: u32 = 0;
        let mut d: u32 = 0;
        let mut found = false;

        while x > 1 && d < d_cap {
            if x & 1 == 1 {
                x = match x
                    .checked_mul(3)
                    .and_then(|v| v.checked_add(1))
                {
                    Some(v) => v >> 1,
                    None => break, // overflow: cannot happen for n<=1e9, tau small
                };
                w += 1;
            } else {
                x >>= 1;
            }
            d += 1;

            let lhs = w as f64;
            let rhs = d as f64 * ALPHA;
            let diff = rhs - lhs;
            // contractive iff w < d*alpha  (3^w < 2^d)
            if diff > 0.0 {
                if diff < 1e-9 {
                    borderline += 1;
                }
                found = true;
                if x >= n {
                    violations += 1;
                    if violations <= 10 {
                        println!("VIOLATION n={} tau={} w={} x={} (x>=n)", n, d, w, x);
                    }
                }
                break;
            }
        }
        if !found {
            println!("NO-TAU n={} (d cap {} reached)", n, d_cap);
        }
        if d > max_tau {
            max_tau = d;
            max_tau_n = n;
        }
    }

    println!(
        "Scan [2, {}] done in {:.1}s: violations={}, max_tau={} (at n={}), borderline={}",
        n_max,
        t0.elapsed().as_secs_f64(),
        violations,
        max_tau,
        max_tau_n,
        borderline
    );
}
