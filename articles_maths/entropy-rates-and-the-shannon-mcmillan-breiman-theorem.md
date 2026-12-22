# __Entropy Rates and the Shannon–McMillan–Breiman Theorem__

## Introduction

This article is the entropy chapter of ergodic theory. It defines the Kolmogorov–Sinai entropy of a measure-preserving transformation, proves the Shannon–McMillan–Breiman theorem, and records the classification of Bernoulli shifts by Ornstein and Pesin's formula for smooth systems. The general theory of measure-preserving transformations, the ergodic theorems and the ergodic decomposition remain in *Ergodic Theory*; this article isolates the entropy results for use in information theory, where the entropy rate is the asymptotic number of bits emitted per symbol.

Throughout, $(X,\mathcal{B},\mu,T)$ is an invertible measure-preserving system, $\zeta$ is a finite measurable partition, and logarithms are natural unless base $2$ is stated.

## Entropy Rates

### Kolmogorov–Sinai Entropy

**Definition.** Let $\zeta = \{A_1,\dots,A_k\}$ be a finite partition of $X$. Its **entropy** is $H(\zeta) = -\sum_{\imath}\mu(A_{\imath})\log\mu(A_{\imath})$, and the entropy of $T$ with respect to $\zeta$ is

$$
h_\mu(T,\zeta) = \lim_{n\to\infty}\frac{1}{n}H\!\left(\bigvee_{k=0}^{n-1}T^{-k}\zeta\right),
$$

the limit existing because the sequence is subadditive. The **Kolmogorov–Sinai entropy** is $h_\mu(T) = \sup_\zeta h_\mu(T,\zeta)$, the supremum over finite partitions.

**Theorem (Kolmogorov–Sinai).** If $\zeta$ is a **generator** — that is, the partitions $T^{-k}\zeta$, $k \geq 0$, generate the $\sigma$-algebra $\mathcal{B}$ up to null sets — then $h_\mu(T) = h_\mu(T,\zeta)$.

The entropy is an isomorphism invariant: conjugate systems have the same entropy, so the entropy separates systems that are not isomorphic, and it is the principal computable invariant of ergodic theory. The Kolmogorov–Sinai theorem reduces its computation to a single partition for the standard examples: the binary partition generates the doubling map and gives $\ln 2$; the digit partition generates the Bernoulli shift and gives $H(p)$; the continued fraction partition together with the Gauss measure gives $\pi^2/(6\ln2)$; and a hyperbolic toral automorphism of the two-torus with expanding eigenvalue $\eta$ has entropy $\log|\eta|$ by the Adler–Weiss computation.

### The Shannon–McMillan–Breiman Theorem

**Theorem (Shannon–McMillan–Breiman).** Let $T$ be ergodic and measure-preserving and let $\zeta$ be a finite partition. Then

$$
-\frac{1}{n}\log\mu\bigl(\zeta^{(n)}(x)\bigr) \longrightarrow h_\mu(T,\zeta) \qquad \text{a.e. and in } L^1,
$$

where $\zeta^{(n)} = \bigvee_{k=0}^{n-1}T^{-k}\zeta$ and $\zeta^{(n)}(x)$ is the atom of $\zeta^{(n)}$ containing $x$.

The theorem is the ergodic theorem for the information function, and it is the reason the entropy is the exponential rate of decay of the measure of the atom: the typical atom of the $n$-fold refinement has measure $\exp(-nh_\mu(T,\zeta))$. Its proof applies the martingale convergence theorem of *Martingales* to the conditional information functions — which form a reverse martingale as the conditioning $\sigma$-algebra shrinks — together with the ergodic theorem for the limiting term, and it is the bridge between entropy and the pointwise ergodic theory.

### Bernoulli Shifts and Ornstein's Theorem

**Theorem (Ornstein isomorphism theorem).** Two invertible Bernoulli shifts with probability vectors $p$ and $q$ are isomorphic — there is a measure-preserving invertible map intertwining the two shifts — if and only if $H(p) = H(q)$. More generally, the entropy is a complete invariant for the invertible Bernoulli shifts.

The theorem is the classification of the Bernoulli shifts, and it is the deepest result of the classical theory: entropy, which is only an invariant, is also sufficient to distinguish the Bernoulli systems. The proof uses the **very weak Bernoulli** property and the machinery of joinings; the same methods classify the Kolmogorov automorphisms and the Bernoulli flows. The result is the reason the entropy is the central numeric invariant of ergodic theory, and it is the model for the classification results of smooth ergodic theory.

### Pesin's Formula

**Theorem (Ruelle's inequality and Pesin's formula).** Let $T$ be a $C^{1+\alpha}$ diffeomorphism of a compact smooth manifold preserving an ergodic measure $\mu$. Then Ruelle's inequality holds:

$$
h_\mu(T) \leq \int \sum_{\eta_{\imath}(x) > 0}\eta_{\imath}(x)\,d\mu(x),
$$

where the $\eta_{\imath}(x)$ are the Lyapunov exponents of $T$ at $x$ and the sum is over the positive ones; and if in addition $\mu$ has no zero Lyapunov exponents, then the **Pesin entropy formula**

$$
\boxed{\;h_\mu(T) = \int \sum_{\eta_{\imath}(x) > 0}\eta_{\imath}(x)\,d\mu(x)\;}
$$

holds.

Pesin's formula is the smooth ergodic theorem: the entropy, which is a measure-theoretic invariant, equals the total exponential expansion of the tangent map. It is the reason the entropy of a toral automorphism is $\log|\eta|$ — the single Lyapunov exponent of the hyperbolic matrix — and it is the point of contact of ergodic theory with the hyperbolic dynamics of *Homogeneous Dynamics* and the geodesic flows of *Ergodic Theory of Group Actions*. The theorem is stated here as standard mathematics for the use of the entropy theory, with the citation to Pesin in the Further Reading; the general theory of Lyapunov exponents and the Oseledets theorem are not developed here.


## Summary

The Kolmogorov–Sinai entropy is the supremum over finite partitions of the asymptotic entropy of the refinements; a generator computes it. The Shannon–McMillan–Breiman theorem identifies the entropy with the almost-sure exponential decay rate of the measure of the typical atom. Ornstein's theorem classifies Bernoulli shifts by entropy, and Pesin's formula identifies the entropy of a smooth system with the sum of its positive Lyapunov exponents.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\zeta$ | Finite measurable partition |
| $H(\zeta)$ | Shannon entropy of a partition |
| $h_\mu(T,\zeta)$ | Entropy of $T$ with respect to $\zeta$ |
| $h_\mu(T)$ | Kolmogorov–Sinai entropy |
| $\zeta^{(n)}$ | Join $\bigvee_{k=0}^{n-1}T^{-k}\zeta$ |
| generator | Partition whose translates generate $\mathcal B$ up to null sets |
| SMB | Shannon–McMillan–Breiman theorem |
| Pesin | $h_\mu(T)=\int\sum_{\eta_{\imath}>0}\eta_{\imath}\,d\mu$ |

## Further Reading

- Peter Walters, *An Introduction to Ergodic Theory* (Springer, 1982), for Kolmogorov–Sinai entropy and the Shannon–McMillan–Breiman theorem.
- I. P. Cornfeld, S. V. Fomin and Ya. G. Sinai, *Ergodic Theory* (Springer, 1982), for the entropy theory and Ornstein's theorem.
- Donald S. Ornstein, *Ergodic Theory, Randomness, and Dynamical Systems* (Yale University Press, 1974), for the very weak Bernoulli property.
- Ya. B. Pesin, "Characteristic Lyapunov exponents and smooth ergodic theory", *Russian Mathematical Surveys* 32 (1977), 55–114.
- [Biquaternion Entropy Rates and Tensor Powers](biquaternion-entropy-rates-and-tensor-powers.html). The lift to register states and tensor powers; the classical rate theorem is the diagonal Peirce specialization.
