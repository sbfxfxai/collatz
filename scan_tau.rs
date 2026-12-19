// Delay-record curve: for each n in [2, N], compute tau(n) = first
// contractive depth, and record the SMALLEST n achieving each tau.
// min{n : tau(n) = d} = min_{v in P_d} m(v)  (proved in PHASE2.md).
//
// Contractive test: 3^w < 2^j  <=>  w < j*log_3(2) = j*ALPHA (f64,
// same 1e-9 safety margin as scan_n.rs; max tau ~ 550 keeps it exact).

use std::time::Instant;

const ALPHA: f64 = 0.6309297535714574; // log_3(2)

fn main() {
    let n_max: u128 = std::env::args()
        .nth(1)
        .and_then(|s| s.parse().ok())
        .unwrap_or(100_000_000u128);
    let d_cap: usize = 4096;

    // min_n[tau] = smallest n with tau(n) = tau  (u128::MAX = unset)
    let mut min_n = vec![u128::MAX; d_cap];
    let mut cnt = vec![0u64; d_cap];
    let mut max_tau: u32 = 0;

    let t0 = Instant::now();
    for n in 2u128..=n_max {
        let mut x = n;
        let mut w: u32 = 0;
        let mut d: u32 = 0;
        loop {
            if x % 2 == 1 {
                x = (3 * x + 1) / 2;
                w += 1;
            } else {
                x /= 2;
            }
            d += 1;
            if (w as f64) < (d as f64) * ALPHA {
                break; // contractive prefix found
            }
            if d as usize >= d_cap || x <= 1 {
                break;
            }
        }
        if (d as usize) < d_cap && (w as f64) < (d as f64) * ALPHA {
            cnt[d as usize] += 1;
            if n < min_n[d as usize] {
                min_n[d as usize] = n;
            }
            if d > max_tau {
                max_tau = d;
            }
        }
    }

    println!("scan [2, {}] done in {:.1}s, max_tau={}", n_max, t0.elapsed().as_secs_f64(), max_tau);
    println!("tau : min_n : count");
    for d in 1..=max_tau as usize {
        if min_n[d] != u128::MAX {
            println!("{:>4} : {:>15} : {}", d, min_n[d], cnt[d]);
        }
    }
}
