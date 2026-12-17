# Exact Affine Certificates and Prefix-Based Shrinkage Analysis for the Accelerated Collatz Map

**Author:** Ohene (Saibon LLC / Pamo Capital Partners)  
**Date:** December 2026  
**Status:** Working Paper / Preprint  
**Keywords:** Collatz conjecture, accelerated Collatz map, parity vectors, affine transformations, integer certificates, residue classes, coefficient stopping time, computational number theory.

---

## Abstract

We develop an exact-arithmetic computational framework for studying residue-class contraction under the accelerated Collatz map. Using parity vectors, we represent every fixed-depth iteration as an affine transformation with integer coefficients and construct deterministic shrinkage certificates for residue classes modulo powers of two.

For a parity vector $v \in \{0,1\}^k$ of Hamming weight $w$, we establish the exact representation
$$T^{(k)}(n) = \frac{3^w n + C(v)}{2^k}$$
where the path constant $C(v)$ is computed through an integer recurrence. For every coefficient-contracting residue class satisfying $3^w < 2^k$, we derive an explicit integer threshold $N_0(v)$ such that every integer in that class exceeding the threshold strictly decreases after $k$ accelerated iterations.

We further derive the extremal path constant
$$C_{\max}(k,w) = 2^{k-w}(3^w - 2^w)$$
attained by the parity pattern $0^{k-w}1^w$, and obtain exact expressions for the maximum shrinkage threshold at fixed depth and Hamming weight.

A second component of the framework organizes parity vectors by their **coefficient stopping time** $\tau(v) = \min\{j : 3^{w_j} < 2^j\}$, which is distinct from the **integer descent time** (the first $j$ satisfying $T^{(j)}(n) < n$). This distinguishes fixed-depth expansion from the absence of any contractive prefix and provides a natural finite-tree representation of the remaining exceptional residue classes.

Computational enumerations at depths $K=12, 15, 18$ are reported. At $K=18$, the first-prefix tree covers $254,649$ of $262,144$ residue classes ($97.14\%$) using $1,752$ prefix-free leaf certificates ($145.35\times$ representation compression) with verified global threshold $H_{18} = 24$, leaving an **Exceptional Frontier** of $7,495$ classes ($2.86\%$). Extending the extremal dynamic program through depth $j=100$ yields $H_{100} = \max_{1 \le j \le 100} M(j) = 867$ (attained at $j=65, w=41$), and we prove that the extremal first-prefix witnesses are mechanical words of slope $\log_3 2$ and that $H_K \to \infty$ as $K \to \infty$. These computations are independently reproducible through arbitrary-precision integer arithmetic, a standalone prefix-reconstructing certificate verifier, and complete machine-readable datasets.

The maximum threshold among coefficient-contracting classes at depth 18 is 263. This provides an explicit finite threshold for the corresponding residue classes, while classes lacking a contractive prefix require separate analysis. The framework establishes finite-depth descent for integers satisfying explicit residue-class and threshold conditions. It does not prove the Collatz conjecture. In particular, the remaining exceptional parity sequences and the relationship between coefficient contraction and actual trajectory descent remain open within this approach.

---

## 1. Introduction

### 1.1 The Collatz Conjecture

The Collatz conjecture (1937) asserts that for every positive integer $n$, repeated application of $C(n) = n/2$ (for $n$ even) and $C(n) = 3n+1$ (for $n$ odd) eventually reaches the cycle $\{1, 2, 4\}$. Despite extensive verification up to $2^{71}$ (Bařina, 2025), a general proof remains elusive.

### 1.2 Prior Work

Three foundational results frame the modern theoretical landscape:
- **Terras (1976)** and **Everett (1977)** proved that the set of positive integers with finite stopping time has asymptotic density $1$, establishing the foundational parity-vector correspondence.
- **Tao (2019)** proved that almost all Collatz orbits attain almost bounded values.
- **Rozier & Terracol (2025; rev. 2026)** studied *paradoxical sequences* in the accelerated map—trajectories with $3^w < 2^j$ that nevertheless satisfy $T^{(j)}(n) \ge n$—which are closely related to integers at or below our certificate thresholds ($n \le H(v)$).

### 1.3 Precise Contribution

1. **Exact affine certificates:** An arbitrary-precision integer framework for verifying trajectory descent through parity-prefix affine representations.
2. **Prefix-tree compression:** A structural classification of residue classes through minimal coefficient-contracting prefixes, with independently verifiable coverage counts through depth 18.
3. **Extremal threshold analysis:** A closed-form mechanical-word characterization of extremal first-prefix witnesses, a proof that $H_K$ is unbounded ($H_K \to \infty$), and exhaustive threshold computation through depth $100$ ($H_{100} = 867$).

---

## 2. Mathematical Preliminaries

### 2.1 The Accelerated Collatz Map

We work with the accelerated map $T(n)$:
$$T(n) = \begin{cases} n/2 & \text{if } n \text{ is even} \\ (3n+1)/2 & \text{if } n \text{ is odd} \end{cases}$$
Consecutive odd steps are valid under $T(n)$, allowing all $2^k$ parity vectors to exist.

### 2.2 Parity Vectors and Bijection

For any $n$ and depth $k$, the parity vector $v \in \{0,1\}^k$ encodes the sequence of steps. The mapping $r \mapsto v(r)$ from $\mathbb{Z}/2^k\mathbb{Z}$ to $\{0,1\}^k$ is a bijection (Terras, 1976; Lagarias, 1985), ensuring every possible parity sequence is realized by exactly one residue class mod $2^k$.

---

## 3. Exact Affine Representation

**Theorem.** *For a fixed parity vector $v \in \{0,1\}^k$ of weight $w$, and for every integer $n$ belonging to the residue class modulo $2^k$ associated with $v$, the composition $T^{(k)}$ is an exact affine map:*
$$T^{(k)}(n) = \frac{3^w \cdot n + C(v)}{2^k}$$
*where $C(v)$ satisfies the recurrence $C_0 = 0, C_{i+1} = 3^{v_i} C_i + v_i \cdot 2^i$.*

*Proof.* By induction on $j$. For $j = 0$, $T^{(0)}(n) = n = (3^0 n + 0)/2^0$, so $w_0 = 0$ and $C_0 = 0$. Suppose $T^{(j)}(n) = (3^{w_j} n + C_j)/2^j$. If $v_j = 0$, then $T^{(j+1)}(n) = T^{(j)}(n)/2 = (3^{w_j} n + C_j)/2^{j+1}$, giving $C_{j+1} = C_j$. If $v_j = 1$, then $T^{(j+1)}(n) = (3 T^{(j)}(n) + 1)/2 = (3^{w_j+1} n + 3 C_j + 2^j)/2^{j+1}$, giving $C_{j+1} = 3 C_j + 2^j$. In both cases, $C_{j+1} = 3^{v_j} C_j + v_j 2^j$. $\square$

---

## 4. Shrinkage Certificates

### 4.1 Threshold Theorem

For a contractive class ($3^w < 2^k$), trajectory descent $T^{(k)}(n) < n$ occurs if and only if:
$$n > \frac{C(v)}{2^k - 3^w}$$
We define the integer shrinkage certificate threshold as $N_0(v) = \lfloor C(v) / (2^k - 3^w) \rfloor$. Since $n$ is an integer, the operational certificate condition is $n \ge N_0(v) + 1$ (equivalently $n > N_0(v)$).

### 4.2 Integer Verification

Verification is performed using exact integer arithmetic, ensuring $B \cdot (2^k - 3^w) > C(v)$ for the global bound $B = N_0^{\max}(k) + 1$ (e.g., $B = 264$ at $k=18$).

---

## 5. Extremal Path Constants

**Theorem.** *For weight $w$, the maximum path constant is attained by $v^* = 0^{k-w} 1^w$:*
$$C_{\max}(k,w) = 2^{k-w}(3^w - 2^w)$$
*Proof.* An odd step at position $i$ contributes $2^i 3^{m_i}$ to $C(v)$, where $m_i$ is the number of odd steps occurring after position $i$. Replacing an adjacent pair `10` at positions $(i, i+1)$ with `01` (with $m$ ones following the pair) changes $C(v)$ by $2^{i+1} 3^m - 2^i 3^m = 2^i 3^m > 0$. Repeatedly applying this swap moves every $1$ to the right, proving that $v^* = 0^{k-w}1^w$ maximizes $C(v)$. The closed form $2^{k-w}(3^w - 2^w)$ then follows from the geometric series $2^{k-w} \sum_{j=0}^{w-1} 2^j 3^{w-1-j} = 2^{k-w}(3^w - 2^w)$. $\square$

For any contractive weight $w < k \log_3 2$, the maximum fixed-depth threshold is therefore
$$N_0^{\max}(k, w) = \left\lfloor \frac{C_{\max}(k, w)}{2^k - 3^w} \right\rfloor = \left\lfloor \frac{2^k((3/2)^w - 1)}{2^k - 3^w} \right\rfloor.$$
Because the numerator is strictly increasing in $w$ and the denominator $2^k - 3^w$ is strictly decreasing in $w$, the maximum over all contractive weights occurs at $w_{\max} = \lfloor k \log_3 2 \rfloor$ (yielding $N_0^{\max}(18) = 263$ at $k=18, w_{\max}=11$).

---

## 6. Prefix-Based Classification

### 6.1 Minimal Coefficient-Contracting Prefixes

We define $\tau(v) = \min \{ j : 3^{w_j} < 2^j \}$. This prefix identifies the first point of contraction, corresponding to the **coefficient stopping time** of the residue class. The **First-Prefix Certificate** $H(v)$ uses this minimal depth, yielding much tighter bounds than fixed-depth analysis.

| Quantity | Meaning |
| :--- | :--- |
| Coefficient stopping time $\tau(v)$ | First depth where $3^{w_j} < 2^j$ (depends only on coefficients) |
| Integer descent threshold $H(v)$ | First-prefix threshold guaranteeing actual descent $T^{(\tau)}(n) < n$ for $n > H(v)$ (depends also on $C(v_\tau)$) |

Coefficient contraction alone does not guarantee that a particular integer decreases; the threshold condition $n > H(v)$ is essential.

### 6.2 Theorem: Finite-depth Structural Descent

We formulate a rigorous descent theorem based on the prefix-tree architecture.

**Theorem (Finite-depth Structural Descent).** *Let $K$ be a positive integer, and let $E_K$ be the set of parity vectors in $\{0,1\}^K$ that have no coefficient-contracting prefix of length at most $K$. For every vector $v \notin E_K$, let $\tau(v)$ be its first coefficient-contracting prefix length, and define the certificate threshold $H(v) = \lfloor C(v_\tau) / (2^\tau - 3^{w_\tau}) \rfloor$. Let $H_K = \max_{v \notin E_K} H(v)$. Then for every positive integer $n$:*
$$\boxed{n > H_K, \quad v_K(n) \notin E_K \implies \exists j \in \{1, \ldots, K\} : T^{(j)}(n) < n}$$

*Proof.* By the bijection $r \mapsto v_K(r)$, every $n$ has a unique parity vector $v_K(n)$. If $v_K(n) \notin E_K$, then there exists a minimal prefix $v_\tau$ of length $\tau \le K$ such that $3^{w_\tau} < 2^\tau$. The affine representation gives $T^{(\tau)}(n) = (3^{w_\tau} n + C(v_\tau)) / 2^\tau$. The descent condition $T^{(\tau)}(n) < n$ is equivalent to $n(2^\tau - 3^{w_\tau}) > C(v_\tau)$. Since $n$ is an integer and $n > H_K \ge H(v_\tau) = \lfloor C(v_\tau) / (2^\tau - 3^{w_\tau}) \rfloor$, it follows that $n > C(v_\tau) / (2^\tau - 3^{w_\tau})$. Thus $T^{(\tau)}(n) < n$ for some $\tau \le K$. $\square$

For $K=18$, the verified global threshold is **$H_{18} = 24$**. This establishes a finite-depth structural descent result: $97.14\%$ of residue classes modulo $2^{18}$ ($254,649$ of $262,144$) have a certified descent prefix within $18$ accelerated steps for all $n > 24$ in those classes. It does not establish convergence to $1$, nor does it bound the remaining $7,495$ exceptional classes in $E_{18}$.

**Theorem (Monotonicity of the Global First-Prefix Threshold).** *Let $H_K = \max_{v \text{ minimal contracting},\, |v| \le K} H(v)$ denote the cumulative maximum threshold among all minimal coefficient-contracting parity prefixes of length at most $K$ (as opposed to the exact-depth maximum $M(j)$). Then $H_{K+1} \ge H_K$.*

*Proof.* Every minimal contracting prefix of length at most $K$ remains a minimal contracting prefix when embedded into the parity-vector tree of depth $K+1$. Therefore, the set of certificates considered at depth $K$ is contained in the set considered at depth $K+1$, and taking maxima gives $H_{K+1} \ge H_K$. $\square$

### 6.3 The Extremal First-Prefix Witness

The computational enumeration identifies a unique parity vector attaining the maximum reported first-prefix threshold across depths $K \in \{12, 15, 18\}$:
$$\tilde{v}_8 = 11011010.$$
Its first coefficient-contracting prefix occurs at depth $8$, with Hamming weight $5$. Its exact affine constant is $C(\tilde{v}_8) = 319$, and its contraction denominator is $2^8 - 3^5 = 256 - 243 = 13$, yielding
$$H(\tilde{v}_8) = \left\lfloor \frac{319}{13} \right\rfloor = 24.$$
The associated residue class is $r \equiv 123 \pmod{256}$. Because every extension of this prefix retains the same first-contracting prefix, this witness occurs in every parity-vector space of depth $K \ge 8$. Exhaustive computation shows that $M(j) \le 24$ for all $j \le 26$, with equality only at $j = 8$ (the next largest values are $22$, at $j = 16$ and $24$), and the first depth with $M(j) > 24$ is $j = 27$ ($M(27) = 108$).

### 6.4 Symbolic Dynamics of Extremal Paths

Define the set of minimal first-contracting parity vectors of exact length $j$ by
$$\mathcal{P}_j = \left\{ v \in \{0,1\}^j : 3^{w_i(v)} \ge 2^i \text{ for all } 1 \le i < j,\ \text{and } 3^{w_j(v)} < 2^j \right\},$$
and define the exact-depth extremal threshold
$$M(j) = \max_{v \in \mathcal{P}_j} \left\lfloor \frac{C(v)}{2^j - 3^{w_j(v)}} \right\rfloor.$$

An exact dynamic-programming analysis through depth $j = 100$ agrees with the closed-form Proposition below for all $64$ contracting depths, and the Proposition explains the observed structure.

The major observed threshold spikes through $j = 100$ include:
$$M(8) = 24, \quad M(27) = 108, \quad M(46) = 281, \quad M(65) = 867, \quad M(73) = 169, \quad M(92) = 275.$$
The cumulative global maximum through $K = 100$ is $H_{100} = \max_{1 \le j \le 100} M(j) = 867$, attained at $j = 65, w = 41$ (where $M(j)$ denotes the maximum threshold at exact depth $j$, and $H_K$ denotes the cumulative maximum through depth $K$). The corresponding weight ratios $j/w$ provide rational approximations to $\log_2 3$ from above. Both the affine constant $C(v)$ and the contraction denominator $D(j,w) = 2^j - 3^w$ determine the magnitude of $H(v) = \lfloor C(v)/D(j,w) \rfloor$, with spikes occurring when $D(j,w)$ is small.

**Proposition (Extremal first-prefix witnesses).** *Let $\alpha=\log_3 2$ and $W=\lceil (j-1)\alpha\rceil$. Then $\mathcal{P}_j\neq\emptyset$ iff $3^{W}<2^j$. In that case every $v\in\mathcal{P}_j$ has weight $W$ and last bit $0$; if $p_1<\dots<p_W$ are the (0-indexed) positions of its ones, then $\mathcal{P}_j=\{v:\ p_t\le\lfloor (t-1)\log_2 3\rfloor,\ 1\le t\le W\}$. The constant $C(v)$ is uniquely maximized by $p_t=\lfloor (t-1)\log_2 3\rfloor$, i.e. by $v_j^*=(\lceil i\alpha\rceil-\lceil (i-1)\alpha\rceil)_{1\le i<j}\,\Vert\,0$, the mechanical word of slope $\alpha$. Hence*
$$C(v_j^*)=\sum_{t=0}^{W-1}2^{\lfloor t\log_2 3\rfloor}3^{W-1-t},\qquad M(j)=\left\lfloor \frac{C(v_j^*)}{2^j-3^W}\right\rfloor .$$

*Proof.* If the last bit of $v\in\mathcal{P}_j$ were $1$, then $3^{w_j}\ge 3\cdot 2^{j-1}>2^j$, contradicting contraction at $j$. So the last bit is $0$ and $W=w_j=w_{j-1}$ satisfies $(j-1)\alpha\le W<j\alpha$; the only integer in $[(j-1)\alpha,\,(j-1)\alpha+1)$ is $\lceil (j-1)\alpha\rceil$. Non-contraction before $j$ means $w_i\ge\lceil i\alpha\rceil$ for $1\le i<j$. Since $w_i\ge t\iff p_t\le i-1$, and the least $i$ with $\lceil i\alpha\rceil\ge t$ is $\lfloor (t-1)\log_2 3\rfloor+1$, these conditions are equivalent to $p_t\le\lfloor (t-1)\log_2 3\rfloor$ for $t\le W$ (which forces $p_W\le j-2$). Finally $C(v)=\sum_{t=1}^{W}2^{p_t}3^{W-t}$ is strictly increasing in each $p_t$, and the tight positions $p_t=\lfloor (t-1)\log_2 3\rfloor$ are strictly increasing because $\log_2 3 > 1$, so the maximum is attained uniquely when every constraint is tight. $\square$

**Corollary 1 (near-nesting).** *Let $W_j := \lceil (j-1)\alpha\rceil$. For $j<j'$ with $\mathcal{P}_j,\mathcal{P}_{j'}\ne\emptyset$, $v_j^*$ and $v_{j'}^*$ agree in positions $0,\dots,j-2$ and differ in position $j-1$ ($0$ versus $1$), so $\mathrm{LCP}=j-1$ exactly, and the terminal extension is the continuation of the same word. (The bit in position $j-1$ of $v_{j'}^*$ is $\lceil j\alpha\rceil-W_j=1$, since $W_j<j\alpha$.)*

**Corollary 2 (spike size).** *Put $\delta=j-W\log_2 3\in(0,1]$. Then $2^j-3^W=3^W(2^\delta-1)\le 3^W\delta$ and, for $W \ge 1$, $C(v_j^*)>W\,3^{W-1}/2$, so $M(j)\ge\lfloor W/(6\delta)\rfloor$ (which also holds trivially at $W=0$).*

**Corollary 3 ($H_K$ is unbounded).** *If $p/q>\log_2 3$ is a convergent (infinitely many exist), then $0<p-q\log_2 3<1/q \le 1$, which gives $(p-1)\alpha < q < p\alpha$ and hence $W_p = \lceil (p-1)\alpha\rceil = q$. Thus $j=p$ has $W=q$ and $\delta<1/q$, so $M(p)>q^2/6-1$, and $H_K\gtrsim 0.066K^2$ for infinitely many $K$.*

### 6.5 Relationship to Coefficient-Stopping-Time Research

The study of parity vectors and the **coefficient stopping time** (the first index $j$ where $3^{w_j} < 2^j$) dates back to Terras (1976) and Everett (1977). Recent work by Rozier & Terracol (2025; rev. 2026) has further explored *paradoxical sequences*—trajectories with $3^w < 2^j$ that nevertheless satisfy $T^{(j)}(n) \ge n$—which are closely related to integers at or below our certificate thresholds ($n \le H(v)$). Our framework differentiates itself from these pure parity-vector results through three key contributions:

1.  **Exact Integer Certificates:** While traditional research focuses on the *existence* of stopping times or their *asymptotic density*, this framework supplements asymptotic stopping-time results with deterministic, machine-verifiable certificates of actual trajectory descent for explicitly specified integers and residue classes.
2.  **Structural Compression via Prefix-Trees:** By organizing certificates into a prefix-closed tree, we achieve a $145.35\times$ representation compression ratio at $K=18$ (a measure of certificate representation size, not general computational speedup), while the exceptional fraction $\lvert E_K\rvert/2^K$—computed via a $(j, w_j)$ dynamic program counting length-$K$ vectors with $3^{w_j} \ge 2^j$ for all $j \le K$—drops from $2.86\%$ ($7,495$) at $K=18$ to $0.332\%$ ($3,734,259,929,440$) at $K=50$ and $0.0239\%$ ($302,560,669,500,543,257,546,172,187$) at $K=100$.
3.  **Extremal Threshold Growth:** The first-prefix threshold $H_K$ is nondecreasing in $K$ ($H_{K+1} \ge H_K$) and is unbounded ($H_K \to \infty$).

By bridging the gap between parity-vector theory and exact integer verification, this work provides a practical computational tool for certifying the descent of large-integer trajectories.

---

## 7. Computational Methodology

We utilize a **Certificate Tree** architecture to scale the analysis:
- **Generator**: Builds a binary tree of parity vectors.
- **Pruning**: Branches are pruned as soon as they become contractive (Certified Leaves).
- **Caching**: The tree avoids redundant computations of shared prefixes.
- **Verifier**: A standalone script verifies the generated JSON certificate datasets.

---

## 8. Computational Results (Verified)

We have independently verified the structural descent metrics for depths $K=12, 15, 18$ using the **Certificate Tree** architecture. All results match exact integer arithmetic benchmarks.

### 8.1 Residue Class Categorization

Residue classes mod $2^K$ are categorized into three structural types:
1. **Contractive at depth $K$**: Satisfy $3^{w_K} < 2^K$.
2. **Prefix-Contractive (Delayed)**: Satisfy $3^{w_K} > 2^K$ but possess a contractive prefix at some depth $j < K$.
3. **Exceptional Frontier ($E_K$)**: Lack any contractive prefix through depth $K$.

Here **Certified Leaves** counts minimal first-contracting prefixes of length $\le K$, and **Coverage** is $(\text{Contractive} + \text{Delayed}) / 2^K = 1 - \lvert E_K\rvert / 2^K$. The $K=18$ tree is published as `first_prefix_tree_k18.json`; $K=12$ and $K=15$ are reproducible with the same generator.

| Depth $K$ | Contractive at $K$ (Binomial) | Prefix-Contractive (Delayed) | Certified Leaves | Coverage | Exceptional Set $\lvert E_K\rvert$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 12 | 3,302 | 568 | 57 | 94.48% | 226 |
| 15 | 27,824 | 3,649 | 315 | 96.05% | 1,295 |
| 18 | 230,964 | 23,685 | 1,752 | 97.14% | 7,495 |

### 8.2 Verified Shrinkage Thresholds

We distinguish between the maximum threshold for fixed-depth contraction and the global first-prefix bound.

| Depth $K$ | Exact-Depth $N_0^{\max}(K)$ | First-Prefix Global $H_K$ |
| :--- | ---: | ---: |
| 12 | 34 | 24 |
| 15 | 93 | 24 |
| 18 | 263 | 24 |

**Verification Status:** All reported metrics (class counts, frontier sizes, and exact thresholds) have been verified through exhaustive integer simulation and cross-checked against the extremal path constant $C_{\max}(k,w)$. At depths $12$, $15$, and $18$, the first-prefix architecture achieves a global threshold of $24$, substantially below the corresponding fixed-depth thresholds ($34, 93, 263$). Subsequent computational experiments reveal that this bound increases at greater depths, reflecting the Diophantine structure of extremal prefixes.

We also distinguish three separate metrics at $K=18$:
- **Residue-class coverage:** $254,649 / 262,144 \approx 97.14\%$ (denominator: all $2^{18}$ classes).
- **Minimal certificate nodes:** $1,752$ prefix-free leaves.
- **Representation compression ratio:** $254,649 / 1,752 \approx 145.35\times$ (covered classes per certificate node; a measure of representation size, not runtime complexity).

#### Cumulative First-Prefix Maxima ($H_K = \max_{1 \le j \le K} M(j)$)

| Depth $K$ | $H_K$ | Status |
| :--- | ---: | :--- |
| 18 | 24 | Verified finite-depth benchmark |
| 26 | 24 | Computed via dynamic programming |
| 27 | 108 | First spike exceeding $24$ |
| 46 | 281 | Computed via dynamic programming |
| 65 | 867 | Computed via dynamic programming |

### 8.3 Scope of Computational Verification

We distinguish four levels of claims in this work:
- The depth-18 residue-class classification is an exhaustive finite computation.
- The depth-100 extremal threshold calculation is an exhaustive finite computation over the enumerated contracting-prefix states.
- The affine representation, threshold inequality, monotonicity theorem, and extremal first-prefix Proposition with Corollaries 1–3 (Section 6.4, including $H_K \to \infty$) are exact mathematical results.
- $H_K$ is unbounded (Section 6.4); no explicit upper bound on its growth is known.

Consequently, the computational results demonstrate the effectiveness of the certificate architecture and reveal the Diophantine structure of extremal thresholds, but do not establish universal Collatz convergence.

---

## 9. Diophantine Analysis

The extremal first-prefix threshold is governed by the interaction between the affine path constant and the contraction denominator. For a first-contracting prefix of depth $j$ and weight $w$, define
$$D(j, w) = 2^j - 3^w, \qquad H(v) = \left\lfloor \frac{C(v)}{D(j, w)} \right\rfloor.$$
When $3^w$ approaches $2^j$ from below, the contraction denominator becomes small, potentially producing large thresholds. The observed extremal spikes at depths $27, 46, 65$ ($M(27) = 108$, $M(46) = 281$, $M(65) = 867$) demonstrate that the first-prefix framework retains these Diophantine effects rather than eliminating them. The rational approximation $65/41$ is a convergent of $\log_2 3$ from above, while $27/17$ and $46/29$ are intermediate fractions. By the Proposition in Section 6.4, the extremal vectors are the mechanical words of slope $\alpha = \log_3 2$ with final bit $0$, and setting $\delta = 1 - \{W \log_2 3\} \in (0,1]$ gives $D = 3^W(2^\delta - 1)$ and $M(j) \ge \lfloor W / (6\delta) \rfloor$.

---

## 10. Limitations and Open Problems

### 10.1 Exceptional Classes

The $7,495$ residue classes in $E_{18}$ lack a contracting prefix within 18 steps. These represent the "Exceptional Frontier."

### 10.2 The Remaining Proof Gap

The finite-depth structural descent theorem establishes actual trajectory descent for integers exceeding the global certificate threshold in residue classes possessing a coefficient-contracting prefix. However, coefficient contraction ($3^{w_j} < 2^j$) alone does not guarantee integer descent. For a prefix of length $j$, the required condition is
$$n(2^j - 3^{w_j}) > C_j.$$
Thus, proving that every parity sequence of a positive integer eventually obtains a coefficient-contracting prefix is insufficient to establish the Collatz conjecture. A complete proof would require showing that every positive integer either:
1. Admits some finite prefix satisfying the actual integer descent inequality; or
2. Belongs to a finite, explicitly verifiable exceptional collection.

The central unresolved problem is therefore the existence of actual descent prefixes for every positive integer, rather than coefficient contraction alone. The present framework provides exact certificates whenever such descent inequalities hold, but does not establish their universal existence. The exceptional frontier $E_K$ identifies parity sequences that have not obtained coefficient contraction through depth $K$; its analysis remains important, but it must be combined with the integer-dependent threshold condition to obtain a complete convergence argument.

### 10.3 Future Direction: Growth Rate of $H_K$

Since $H_K \to \infty$ as $K \to \infty$ via convergents of $\log_2 3$, the central open analytical question for extremal thresholds is determining the exact asymptotic growth rate of $H_K$—in particular, deriving upper bounds on $M(j)$ from Baker-type lower bounds on linear forms in two logarithms $\delta = j - W \log_2 3$ (where $W = \lceil (j-1)\log_3 2 \rceil$, so $\delta \ln 2 = j \ln 2 - W \ln 3$).

### 10.4 Summary of Result Status

| Component | Mathematical Status |
| :--- | :--- |
| Exact Affine Representation | **Proven** (Theorem, Section 3) |
| Integer Descent Certificates | **Proven** (Theorem, Section 6.2) |
| Extremal Mechanical-Word Characterization | **Proven** (Proposition, Section 6.4) |
| Unboundedness of $H_K$ ($H_K \to \infty$) | **Proven** (Section 6.4) |
| Depth-18 Residue Classification | **Exhaustively Verified** (Computation, Section 8.1) |
| Depth-100 Maximum Threshold ($H_{100}=867$) | **Exhaustively Verified** (Computation, Section 6.4 & Appendix C) |
| Exact Asymptotic Growth Rate of $H_K$ | **Open Problem** (Section 10.3) |

---

## Appendix A: Proof Notes

The complete inductive proof of the Exact Affine Representation ($C_{j+1} = 3^{v_j} C_j + v_j 2^j$) is given in Section 3, and the explicit adjacent-swap (`10` $\to$ `01`) proof of $C_{\max}(k,w) = 2^{k-w}(3^w - 2^w)$ is given in Section 5.

## Appendix B: Certificate Format

Each minimal first-prefix certificate record in the JSON dataset uses the following schema:
```json
{
  "parity_prefix": "11011010",
  "depth": 8,
  "weight": 5,
  "constant": 319,
  "denominator": 13,
  "threshold": 24
}
```

## Appendix C: Independent Verification Instructions

**Environment:** Python `3.11.9` (arbitrary-precision integer arithmetic, zero external dependencies). All artifacts are hosted at `https://github.com/sbfxfxai/collatz` (DOI: `10.5281/zenodo.25333382`).

1. **Depth-18 First-Prefix Tree Verification (`first_prefix_tree_k18.json`):**
   The file `first_prefix_tree_k18.json` stores the `1,752` minimal first-prefix certificates in the Appendix B schema. `certificate_verifier.py` reconstructs each parity prefix, checks minimality, verifies prefix-free coverage, and independently enumerates the binary tree through depth $K$ to verify dataset completeness:
```bash
python certificate_verifier.py first_prefix_tree_k18.json
# Expected: Certificates Verified: 1752, Residue Classes Covered: 254649, Exceptional Frontier Size: 7495, Global First-Prefix Bound H_K: 24
```
   *(Separately, `certificates_k12.json`, `certificates_k15.json`, and `certificates_k18.json` store **exact-depth** residue-class certificates generated and checked by `certificate_chain.py`—run `python certificate_chain.py` for $k=12$ (`3,302` contractive, verification bound $B=35$ corresponding to $N_0^{\max}=34$)—and `max_threshold_witnesses.json` records the unique depth-8 minimal first-prefix witness `11011010` attaining $H=24$ for $K \le 18$.)*

2. **Depth-100 CSV Verification (`extremal_M_1_to_100.csv`):**
```bash
python -c "import csv; rows=list(csv.DictReader(open('extremal_M_1_to_100.csv'))); assert len(rows)==64; print(max(rows, key=lambda r: int(r['M_j'])))"
# Expected: {'j': '65', 'w': '41', 'M_j': '867', 'H_j': '867', 'denom': '420491770248316829'}
```

3. **Depth-65 Witness Reconstruction:**
   Reconstruct `w = 41`, `C = 364625035073295549935`, `D = 2**65 - 3**41 = 420491770248316829`, and `H = C // D = 867` directly from the parity sequence, checking prefix minimality ($3^{w_i} \ge 2^i$ for $1 \le i < 65$). This depth-100 maximum is an exhaustive computational result, not a proof of a uniform bound for arbitrary depth.

**Verification Layers:** We distinguish three independent checks: (1) verifying the mathematical formulas analytically (Sections 3–6), (2) reconstructing the published computational results from scratch (Steps 1–3 below), and (3) verifying that the published files match their SHA-256 hashes (which establishes artifact identity, not mathematical correctness).

**Artifact SHA-256 Hashes:**
- `certificate_chain.py`: `e721c53e171c77ad7ee64feef051537795c652e4aaeafab94cbf90c2dc8f48f1`
- `certificate_verifier.py`: `8532660221c8d1c7e5b5a90530651dbeb487e5ee9566462c7629a1a2bfb1dc4d`
- `first_prefix_tree_k18.json`: `2ad7eb0a2555d3d8a176095dae3a67d1ef28b6bbe72b5affb1d8b03659d27868`
- `certificates_k12.json`: `fabd01b066a85f8a2091707ac44dfde1f899f71e029a91b3543264589741a254`
- `certificates_k15.json`: `32ef4d585cf0e8edef68637e2de7d96e3f190021da1efe689baa60d198b80928`
- `certificates_k18.json`: `b5f786e9c7e07cb18e13dc86ba7840891af49127d30c142dbf004f77bb1358ad`
- `extremal_M_1_to_100.csv`: `2c6c5430131e37c3a823605595a6e5b18036a50dda620c5c243fe5c360f3d0f1`
- `max_threshold_witnesses.json`: `6dcab4a8a3e50de1bbf7a915330c9c84445dc7ded240d24159b9d77f50c3c803`

---

## References

- Bařina, D. (2025). Improved verification limit for the convergence of the Collatz conjecture. *Journal of Supercomputing*, 81, article 810.
- Everett, C. J. (1977). Iteration of the number-theoretic function $f(2n) = n, f(2n+1) = (3n+2)$. *Advances in Mathematics*, 25(1), 42–45.
- Lagarias, J. C. (1985). The $3x+1$ problem and its generalizations. *American Mathematical Monthly*, 92(7), 497–510.
- Rozier, O., & Terracol, C. (2025; rev. 2026). Paradoxical behavior in Collatz sequences. arXiv:2502.00948v4.
- Tao, T. (2019). Almost all orbits of the Collatz map attain almost bounded values. *Forum of Mathematics, Pi*, 10 (2022), e12 (arXiv:1909.03562).
- Terras, R. (1976). A stopping time problem on the positive integers. *Acta Arithmetica*, 30(3), 241–252.
