"""Recompute every numerical constant quoted in Paper 4 (ASCII output, mpmath 40 digits)."""
from mpmath import mp, mpf, log, findroot, ln
mp.dps = 40
mu = log(3, 2)
phi = lambda x: x * log(x) - (x - 1) * log(x - 1)
dphi = lambda x: log(x / (x - 1))
g, gp = phi(mu), dphi(mu)
print("mu          =", mu)
print("g=phi(mu)   =", g)
print("g'=phi'(mu) =", gp)
print("ln3 - g     =", log(3) - g)
q = 1 - 1 / mu
kl = log(1 / mu) + (mu - 1) * log(q) + mu * log(2)  # KL(P_q || P_1/2) (mean-mu geometric vs 2^-k)
print("KL formula  =", kl, "  equals ln3-g:", abs(kl - (log(3) - g)) < mpf(10) ** -35)

F = lambda c: log(3) / (1 + 2 * c) - phi(mu + 2 * c * mu / (1 + 2 * c))
cstar = findroot(F, mpf("0.0105"))
print("c*          =", cstar)
print("2c*         =", 2 * cstar)
cT = (log(3) - g) / (2 * (g + mu * gp))
print("c_T         =", cT)
print("F(c_T) > 0  :", F(cT) > 0)
print("ln3/g - 1   =", log(3) / g - 1, "(Theorem return (b) threshold 0.0526)")
x0 = findroot(lambda x: phi(x) - log(3), mpf("1.64"))
print("phi(x)=ln3 at x =", x0)
# c* sanity: exponent log2 of c log2 s < 1 until s ~ 2^(1/c*)
print("1/c*        =", 1 / cstar, "(c* log2 s = 1 at s ~ 2^this)")
# Phase 2 vs window-lemma constants for B(d) and Phase 2 Prop 1
print("3 mu^2 ln2 / 2 =", 3 * mu ** 2 * log(2) / 2, "  Phase2 constant 1/(2 ln3) =", 1 / (2 * log(3)))
print("0.2075*alpha (Korec)  alpha=1/mu:", mpf("0.2075") / mu)
