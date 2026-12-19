from decimal import Decimal, getcontext
getcontext().prec = 60

log32 = Decimal(2).ln() / Decimal(3).ln()

# Find correct W = floor(d * log32) for each depth
depths = [301994, 17087915, 17389909, 86647551, 276832562,
          363480113, 640312675, 3565023938, 10439860590]

print("d, W=floor(d*log32), delta_d, 0.1381*d/delta, 3d/(4*delta)")
for d in depths:
    dd = Decimal(d)
    prod = dd * log32
    W = int(prod)   # floor
    delta = prod - W
    if delta <= 0:
        print("%14d  W=%d  delta NON-POSITIVE, skip" % (d, W))
        continue
    M_est = Decimal('0.1381') * dd / delta
    analytic = 3 * dd / (4 * delta)
    print("%14d  %14d  %10.4e  %14.4e  %14.4e" % (
        d, W, float(delta), float(M_est), float(analytic)))
