// k-walk analysis for longest-surviving orbits.
// k_j = w_j - ceil(j*alpha); survival prefix has k_j >= 0; death at
// first j with k_j < 0 (that j is tau(n)).
// Delta k_j = v_j - delta_j where delta_j = mechanical skeleton bit.
// We measure: k trajectory shape, increment imbalance, correlation
// between orbit bit v_j and skeleton bit delta_j.

use std::fs;

const ALPHA: f64 = 0.6309297535714574;

fn skeleton_bit(j: usize) -> i64 {
    // delta_j = ceil((j+1)a) - ceil(j a), j 0-indexed step -> bit v_{j+1}? use consistent:
    // word bit at position j (1-indexed step j): delta_j = ceil(j*a)-ceil((j-1)*a)
    ((j as f64) * ALPHA).ceil() as i64 - (((j - 1) as f64) * ALPHA).ceil() as i64
}

struct Stats {
    n: u64, tau: u32,
    k_end: i64, k_min_last10: i64, k_max: i64,
    up_at_d0: i64, dn_at_d1: i64, // increments +1 (v=1,d=0) and -1 (v=0,d=1)
    same: i64, diff: i64,        // v==delta vs v!=delta counts
    k_at_quarters: [i64; 4],
}

fn analyze_full(n: u64, cap: u32) -> Option<Stats> {
    let mut x = n as u128;
    let mut w: i64 = 0;
    let mut ks: Vec<i64> = Vec::with_capacity(1024);
    let mut vs: Vec<i64> = Vec::with_capacity(1024);
    let mut d: u32 = 0;
    loop {
        let odd = x % 2 == 1;
        if odd { x = (3 * x + 1) / 2; w += 1; } else { x /= 2; }
        d += 1;
        vs.push(if odd {1} else {0});
        ks.push(w - (d as f64 * ALPHA).ceil() as i64);
        if ks.last().unwrap() < &0 || d > cap { break; }
    }
    let tau = d;
    if tau < 20 { return None; }
    let kslice = &ks[..ks.len()-1]; // exclude the fatal k<0
    let kmax = *kslice.iter().max().unwrap();
    let last10 = &kslice[kslice.len()*9/10..];
    let kmin_last10 = *last10.iter().min().unwrap();
    let k_end = *kslice.last().unwrap();
    let mut q = [0i64;4];
    for (i,qq) in q.iter_mut().enumerate() {
        *qq = kslice[kslice.len()*(i+1)/4 - 1];
    }
    let (mut up, mut dn, mut same, mut diff) = (0i64,0i64,0i64,0i64);
    for j in 1..vs.len() {
        let dj = skeleton_bit(j);
        let vj = vs[j-1]; // bit at step j (1-indexed)
        if vj == dj { same += 1; } else { diff += 1; }
        if vj == 1 && dj == 0 { up += 1; }
        if vj == 0 && dj == 1 { dn += 1; }
    }
    Some(Stats{n, tau, k_end, k_min_last10:kmin_last10, k_max:kmax, up_at_d0:up, dn_at_d1:dn, same, diff, k_at_quarters:q})
}

fn main() {
    // load record holders from scan file
    let txt = fs::read_to_string("scan_tau_1e11.txt").unwrap();
    let mut recs: Vec<(u32,u64)> = Vec::new();
    for line in txt.lines() {
        let parts: Vec<&str> = line.split(':').map(|s| s.trim()).collect();
        if parts.len() == 3 {
            if let (Ok(t), Ok(n)) = (parts[0].parse::<u32>(), parts[1].parse::<u64>()) {
                if t >= 2 { recs.push((t,n)); }
            }
        }
    }
    recs.sort();
    println!("loaded {} tau records", recs.len());
    // analyze top survivors (tau >= 200) and a sample of mid ones
    let top: Vec<_> = recs.iter().filter(|r| r.0 >= 200).collect();
    println!("tau>=200 records: {}", top.len());
    let mut agg_same=0i64; let mut agg_diff=0i64; let mut agg_up=0i64; let mut agg_dn=0i64;
    let mut kmaxes = Vec::new();
    let mut kend = Vec::new();
    for &(t,n) in &top {
        if let Some(s) = analyze_full(*n, 2000) {
            println!("tau={:4} n={:12} kmax={:3} k_end={:3} k_min_last10%={:3} q={:?} match={}/{} up={}/dn={}",
                s.tau, s.n, s.k_max, s.k_end, s.k_min_last10, s.k_at_quarters,
                s.same, s.same+s.diff, s.up_at_d0, s.dn_at_d1);
            agg_same+=s.same; agg_diff+=s.diff; agg_up+=s.up_at_d0; agg_dn+=s.dn_at_d1;
            kmaxes.push(s.k_max); kend.push(s.k_end);
        }
    }
    println!("AGG tau>=200: v==delta {} vs != {}  (match frac {:.3})", agg_same, agg_diff, agg_same as f64/(agg_same+agg_diff) as f64);
    println!("AGG up(v1,d0)={} dn(v0,d1)={}  net drift pressure={}", agg_up, agg_dn, agg_up-agg_dn);
    // random sample with tau>=60 for comparison
    let mut rsame=0i64; let mut rdiff=0i64; let mut rup=0i64; let mut rdn=0i64; let mut cnt=0;
    let mut seed: u64 = 0x9e3779b97f4a7c15;
    for _ in 0..3000 {
        seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17;
        let n = 2 + seed % 2_000_000_000;
        if let Some(s) = analyze_full(n, 2000) {
            if s.tau >= 60 {
                cnt += 1; rsame+=s.same; rdiff+=s.diff; rup+=s.up_at_d0; rdn+=s.dn_at_d1;
            }
        }
    }
    println!("random tau>=60 (n={}): match frac {:.3}, up={} dn={} net={}", cnt, rsame as f64/(rsame+rdiff).max(1) as f64, rup, rdn, rup-rdn);
}
