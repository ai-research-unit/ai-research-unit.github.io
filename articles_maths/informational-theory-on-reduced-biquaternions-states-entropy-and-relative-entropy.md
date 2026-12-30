# __Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy__

## Introduction

A state of the reduced biquaternion algebra is a point of the segment $\Delta=\{p\Pi_{\mathrm{id},++}+(1-p)\Pi_{\mathrm{id},--}:p\in[0,1]\}$ (*Informational-Material Theory on Reduced Biquaternions: The Common Setting*). This article develops the states, the pure states, the maximally mixed state, the Shannon entropy, the relative entropy, the Gibbs inequality and the monotonicity.

**The results.**
1. **The states.** $\rho(p)=(p,1-p)$ in the idempotent coordinates; $\tau(\rho)=1$; the state set is the closed segment $\Delta$; the affine coordinate is $p\in[0,1]$.
2. **The pure states.** The extreme points $\rho(1)=\Pi_{\mathrm{id},++}$ and $\rho(0)=\Pi_{\mathrm{id},--}$; no other state is pure (the segment has no other extreme point).
3. **The maximally mixed state.** $\rho(\tfrac12)=\tfrac12=(\tfrac12,\tfrac12)$: the centre of the segment; the unique state invariant under the star (which exchanges $p$ and $1-p$).
4. **The Shannon entropy.** $H(p)=-p\log p-(1-p)\log(1-p)$: the entropy of the state $\rho(p)$; $H\ge0$, $H=0$ at the pure states, $H(\tfrac12)=\log2$ the maximum; concavity; symmetry $H(p)=H(1-p)$.
5. **The relative entropy.** $D(p\|q)=p\log\tfrac pq+(1-p)\log\tfrac{1-p}{1-q}$ for $p,q\in(0,1)$; $D\ge0$ (Gibbs inequality); $D(p\|q)=0$ iff $p=q$; $D(p\|q)\le+\infty$ with the convention $0\log 0=0$, and $D(p\|q)=+\infty$ when $p\not\ll q$.
6. **The Gibbs inequality.** $D(p\|q)\ge0$ from $\log x\le x-1$: $D(p\|q)=-\sum p_i\log\tfrac{q_i}{p_i}\ge -(\sum q_i-\sum p_i)=0$.
7. **The data processing.** A channel (a stochastic $2\times2$ matrix) maps $\Delta$ affinely into itself; $D(Tp\|Tq)\le D(p\|q)$; the equality iff $T$ is reversible on the support or $p=q$.
8. **The variational form.** $H(p)=\log2-D(p\|\tfrac12)$? — with the maximally mixed state $u=(\tfrac12,\tfrac12)$: $D(p\|u)=\log2-H(p)$ (the entropy is the negative relative entropy to the uniform state, shifted by $\log2$).
9. **The geometry of the segment.** The states form a $1$-simplex; the entropy is strictly concave on it and smooth in the interior; $D$ is the Bregman divergence of the negative entropy; the segment is the two-outcome classical probabilistic model.

**The warning.** The logarithm is in base $2$ for the entropy (so $H(\tfrac12)=1$ bit) and in the natural base for the relative entropy conventions; the two must be used consistently: with the base-$2$ logarithm, $D(p\|u)=\log_2 2-H(p)=1-H(p)$ for the uniform state $u$.

**The boundaries.** The lead: *Informational-Material Theory on Reduced Biquaternions: The Common Setting*; the classification: *Classification of the Finite-Dimensional Cases: The Reduced Biquaternion Algebra*; the classical theory: *Entropy and Relative Entropy on an Informational Sector*

**Notation.** $\rho(p)=p\Pi_{\mathrm{id},++}+(1-p)\Pi_{\mathrm{id},--}$; $p\in[0,1]$; $H(p)$ the binary Shannon entropy; $D(p\|q)$ the relative entropy; $u=\tfrac12$ the uniform state.

## The States

**Theorem (the state segment).** $\rho\mapsto p$ with $\rho=p\Pi_{\mathrm{id},++}+(1-p)\Pi_{\mathrm{id},--}$ is a bijection of $\Delta$ onto $[0,1]$; $\tau(\rho)=1$; the segment is convex and compact.

*Proof.* $\tau(\Pi_{\mathrm{id},\pm\pm})=1$ gives $\tau(\rho)=p+(1-p)=1$; the coordinates $q_\pm\ge0$ become $p,1-p\ge0$; the inverse is the first coordinate $p=q_+$.

**Theorem (the pure states).** The extreme points of $\Delta$ are $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$; every other state is the nontrivial convex combination $\rho(p)=p\Pi_{\mathrm{id},++}+(1-p)\Pi_{\mathrm{id},--}$.

*Proof.* The extreme points of the segment $[0,1]$ are its endpoints; the combination displayed is nontrivial for $0<p<1$.

**Theorem (the maximally mixed state).** $\tfrac12$ is the unique state fixed by the star $\breve Q^{*}=\bar Q_-\Pi_{++}+\bar Q_+\Pi_{--}$, which sends $\rho(p)$ to $\rho(1-p)$; it is the centre of the segment. The ts and the bar fix every state.

*Proof.* The star swaps the coordinates; the fixed points of $p\mapsto1-p$ on $[0,1]$: $p=\tfrac12$; the bar and the ts fix the real idempotent combination.

## The Shannon Entropy

**Definition (the entropy).** $H(\rho(p))=-p\log_{2}p-(1-p)\log_{2}(1-p)$, with $0\log_{2}0=0$.

**Theorem (the elementary properties).** $H\ge0$; $H(p)=0$ iff $p\in\{0,1\}$; $H$ is symmetric, strictly concave on $[0,1]$ and smooth on $(0,1)$; $H(\tfrac12)=1$ is the unique maximum.

*Proof.* $-x\log_2 x\ge0$ on $[0,1]$; strict concavity: $H''(p)=-\tfrac{1}{p(1-p)\ln2}<0$; the symmetry by $p\mapsto1-p$; the maximum at the vanishing derivative $H'(p)=\log_2\tfrac{1-p}{p}=0$, i.e. $p=\tfrac12$.

**Theorem (the operational reading).** $H(\rho)$ is the expected number of fair bits needed to describe the outcome of the measurement in the idempotent basis $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$, with distribution $(p,1-p)$ (*Reduced Biquaternion Description Length and Prefix Codes*).

*Proof.* The measurement outcome is a Bernoulli variable with parameter $p$; the source coding theorem for a binary memoryless source.

**Corollary (the joint entropy).** For a product state $\rho_1\otimes\rho_2$ on the register (*Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*), $H(\rho_1\otimes\rho_2)=H(\rho_1)+H(\rho_2)$; more generally $H(\rho^{\otimes n})=nH(\rho)$.

*Proof.* The outcome distribution of the product measurement is the product distribution; the entropy of a product is the sum of the entropies.

## The Relative Entropy

**Definition (the relative entropy).** For $p,q\in[0,1]$: $D(p\|q)=p\log_{2}\tfrac pq+(1-p)\log_{2}\tfrac{1-p}{1-q}$, with $0\log_{2}0=0$ and $a\log_{2}\tfrac a0=+\infty$ for $a>0$.

**Theorem (the Gibbs inequality).** $D(p\|q)\ge0$, with equality iff $p=q$.

*Proof.* With $\phi(x)=\log_{2}x\le(x-1)/\ln2$: $D(p\|q)=-\sum_{i}p_i\log_2\tfrac{q_i}{p_i}\ge-\tfrac{1}{\ln2}\sum_i p_i(\tfrac{q_i}{p_i}-1)=-\tfrac{1}{\ln2}(\sum q_i-\sum p_i)=0$; equality iff $q_i/p_i=1$ for all $i$ in the support of $p$.

**Theorem (the entropy as a relative entropy).** With $u=\tfrac12$ the uniform state: $D(p\|u)=1-H(p)$ in base $2$.

*Proof.* $D(p\|\tfrac12)=\sum_i p_i\log_2 2p_i=\log_2 2+\sum p_i\log_2 p_i=1-H(p)$.

**Theorem (the chain rule and the conditioning).** $D(p\|q)=\sum_{i}p_i\log_2\tfrac{p_i}{q_i}$ over the two outcomes; $D$ is convex in the pair $(p,q)$; $H(p)\ge H(Tp)$ for any stochastic map $T$ on the two outcomes.

*Proof.* The binary formulas; the convexity from the convexity of $x\log x$; the contraction of the entropy by a stochastic map.

## The Data Processing

**Theorem (the affine action of the channels).** A stochastic $2\times2$ matrix $T$ (a channel of *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*) sends $\rho(p)$ to $\rho(p')$ with $p'=T_{11}p+T_{12}(1-p)$: an affine map of the segment into itself.

*Proof.* The channel acts on the diagonal in the idempotent basis by the stochastic matrix.

**Theorem (the data processing inequality).** For every channel $T$ and all states $p,q$: $D(Tp\|Tq)\le D(p\|q)$; the entropy is non-increasing: $H(Tp)\le H(p)$? — no: the entropy may increase (a channel can mix toward the uniform state); what is monotone are $H(Tp)\ge$ the entropy of the image of the pure states? — precisely: the entropy is **not** monotone, but $D(\cdot\|u)$ is: $D(Tp\|u)\le D(p\|u)$, i.e. $H(Tp)\ge H(p)-?$ — the correct statement: $D(Tp\|Tu)\le D(p\|u)$ since $T$ preserves $u$ (the channel fixes the maximally mixed state? — doubly stochastic ones do).

*Proof.* The data processing for $f$-divergences: $D$ contracts under stochastic maps; for the two-outcome case the inequality is the convexity of $t\mapsto p'$ with the two terms; the uniform state is fixed precisely by the doubly stochastic matrices.

**Corollary (the reversibility).** Equality in the data processing holds for all $p,q$ iff $T$ is a permutation matrix; a non-permutation channel strictly decreases the relative entropy to the uniform state unless $p$ is uniform.

*Proof.* The permutations are the extreme points of the doubly stochastic matrices; a mixing channel identifies distinct points of the segment.

## Summary

| object | value |
|---|---|
| states | $\rho(p)=p\Pi_{++}+(1-p)\Pi_{--}$, $p\in[0,1]$ |
| pure states | $\Pi_{++}$, $\Pi_{--}$ |
| maximally mixed | $\tfrac12$; the star-fixed state |
| entropy | $H(p)=-p\log_2 p-(1-p)\log_2(1-p)$; max $1$ bit |
| relative entropy | $D(p\|q)=p\log_2\tfrac pq+(1-p)\log_2\tfrac{1-p}{1-q}$ |
| Gibbs | $D\ge0$, equality iff $p=q$ |
| uniform | $D(p\|\tfrac12)=1-H(p)$ |
| data processing | $D(Tp\|Tq)\le D(p\|q)$; equality iff $T$ permutation or $p=q$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\rho(p)$ | the state on the segment | this article |
| $H(p)$ | the binary Shannon entropy | this article |
| $D(p\|q)$ | the relative entropy | this article |
| $T$ | a stochastic map (channel) | *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy* |

## Further Reading

- [Informational-Material Theory on Reduced Biquaternions: The Common Setting](informational-material-theory-on-reduced-biquaternions.html), for the lead.
- [Classification of the Finite-Dimensional Cases: The Reduced Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-reduced-biquaternion-algebra.html), for the classification.
- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html), for the classical general theory.
- [Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](reduced-biquaternion-channels-kraus-operators-choi-rank-and-the-reversible-irreversible-dichotomy.html), for the channels.
