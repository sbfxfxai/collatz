import math
M = 400                      # 2-adic precision
inv3 = pow(3, -1, 1 << M)    # 2-adic inverse of 3
log2_3 = math.log2(3)
alpha = math.log(2)/math.log(3)  # log_3 2
x = 0
T = 1
terms = []
while True:
    p = math.floor((T-1)*log2_3)
    if p >= M: break
    x = (x - (pow(2, p, 1<<M) * pow(inv3, T, 1<<M))) % (1<<M)
    terms.append(p)
    T += 1
bits = [(x >> i) & 1 for i in range(M)]
print("T : p_t : bit@p_t : gap-to-next")
allones = True
for t in range(1, 60):
    p = math.floor((t-1)*log2_3)
    pn = math.floor(t*log2_3)
    print(t, p, bits[p], pn - p)
    if bits[p] != 1: allones = False
print("all bit@p_t == 1 for t<60:", allones)
print("zeros in first", M, "bits:", bits.count(0))
# Also verify the series formula against direct parity-word construction:
# upper mechanical word v_i = ceil((i+1)a)-ceil(i a); check first bits of x
# reconstruct x mod 2^M from parity word directly via T-iteration congruence
# parity word -> x mod 2^j: x_{j} determined; brute force small check
# build word
w = []
prev = 0
for i in range(1, 80):
    c = math.ceil(i*alpha)
    w.append(c - prev)
    prev = c
print("first 40 mechanical bits:", "".join(map(str,w[:40])))
