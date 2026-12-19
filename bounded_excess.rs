// Bounded-excess survival experiment.
// For each n, iterate the accelerated Collatz map tracking
//   w_j = #odd steps,  S_j = w_j - j*alpha  (excess over barrier)
//   k_j = w_j - ceil(j*alpha)             (integer lift of excess)
// Survival (non-contractive) at depth j  <=>  S_j > 0  <=>  k_j >= 0.
// Bounded-excess survival              <=>  k_j in [0, B].
// We measure, over the survival prefix of each orbit:
//   tau(n)      = first contractive depth (k_j < 0)
//   strip_run   = longest initial run with k_j <= B  (B=8)
//   max_k       = max k_j over j < tau(n)
// If bounded-excess orbits were generic, strip_run ~ tau. If they are
// a thin subset, strip_run << tau typically.

const ALPHA: f64 = 0.6309297535714574; // log_3(2)
const B: i64 = 8;

fn main() {
    let n_max: u64 = std::env::args()
        .nth(1)
        .and_then(|s| s.parse().ok())
        .unwrap_or(1_000_000u64);
    let mut hist_tau: Vec<u64> = vec![0; 2048];
    let mut strip_ge_tau = 0u64;
    let mut tot = 0u64;
    let mut max_strip = 0u32;
    let mut max_strip_n = 0u64;
    let mut examples: Vec<(u64,u32,u32,u64)> = Vec::new(); // n, strip_run, tau, max_k

    for n in 2u64..=n_max {
        let mut x = n as u128;
        let mut w: i64 = 0;
        let mut d: u32 = 0;
        let mut strip_run: u32 = 0;   // consecutive j with 0 <= k_j <= B
        let mut in_strip = true;
        let mut max_k: i64 = 0;
        loop {
            if x % 2 == 1 { x = (3 * x + 1) / 2; w += 1; } else { x /= 2; }
            d += 1;
            let jf = d as f64 * ALPHA;
            let kj = w - jf.ceil() as i64; // k_j = w_j - ceil(j alpha)
            if kj < 0 { break; }          // contractive: tau(n) = d
            if kj > max_k { max_k = kj; }
            if in_strip {
                if kj <= B { strip_run = d; } else { in_strip = false; }
            }
            if d as usize >= 2047 || x <= 1 { break; }
        }
        let tau = d;
        if (tau as usize) < 2048 { hist_tau[tau as usize] += 1; }
        tot += 1;
        if strip_run >= tau { strip_ge_tau += 1; }
        if strip_run > max_strip { max_strip = strip_run; max_strip_n = n; }
        if strip_run >= 30 && examples.len() < 20 {
            examples.push((n, strip_run, tau, max_k as u64));
        }
    }

    println!("n in [2,{}]: {} orbits", n_max, tot);
    println!("strip_run == tau (survived whole prefix in strip): {}", strip_ge_tau);
    println!("max strip_run = {} at n = {}", max_strip, max_strip_n);
    println!("examples (n, strip_run, tau, max_k):");
    for e in examples { println!("  {:?}", e); }
    // distribution of strip_run/tau ratio for tau >= 20
    let mut buckets = [0u64; 6];
    let mut cnt20 = 0u64;
    for n in 2u64..=n_max.min(200_000) {
        // recompute cheaply for stats
        let mut x = n as u128; let mut w: i64 = 0; let mut d: u32 = 0;
        let mut strip_run: u32 = 0; let mut in_strip = true;
        loop {
            if x % 2 == 1 { x = (3*x+1)/2; w += 1; } else { x /= 2; }
            d += 1;
            let kj = w - (d as f64 * ALPHA).ceil() as i64;
            if kj < 0 { break; }
            if in_strip { if kj <= B { strip_run = d; } else { in_strip = false; } }
            if d > 500 { break; }
        }
        if d >= 20 {
            cnt20 += 1;
            let r = strip_run as f64 / d as f64;
            let b = if r < 0.1 {0} else if r < 0.3 {1} else if r < 0.6 {2} else if r < 0.9 {3} else {4};
            buckets[b] += 1;
        }
    }
    println!("tau>=20 sample (n<=200k): ratio buckets [<.1,.3,.6,.9,1]: {:?} of {}", buckets, cnt20);
}
