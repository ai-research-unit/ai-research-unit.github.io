# __Exponential Weights and the Laplace Half-Plane (simplified)__

----> <a href="../articles_physics/exponential-weights-and-the-laplace-half-plane.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The weight $\theta\mapsto\tau(e^{-\theta X})$ for a traceless congruence generator and a linear functional $\tau$ with $\tau(1)=1$ is not a partition function. Its Laplace transform converges on a half-plane, not on a KMS strip; no state, positive cone, Gibbs weight or entropy is assumed.

## The Load-Bearing Ideas

### 1. The weight is a sum of exponentials

For eigenvalues $\mu_k$ of $X$,
$$
\tau(e^{-\theta X})=\sum_k p_k(\theta)e^{-\theta\mu_k},
$$
with $p_k$ from the Jordan blocks. The maximal exponential rate is $\lambda_+$.

### 2. Half-plane, not strip

$$
F(s)=\int_0^\infty e^{-s\theta}\tau(e^{-\theta X})\,d\theta
$$
converges absolutely for $\operatorname{Re}s>\lambda_+$ and diverges for $\operatorname{Re}s<\lambda_+$. A KMS strip is a bounded horizontal strip tied to a state and a periodic boundary relation; the material transform has neither.

### 3. No free energy

The Legendre transform of the weight is a rate function of a linear functional, not a free energy: no probability normalization, no state and no entropy are present.

## Boundary

No state, positive cone, Gibbs state or entropy is constructed; the Laplace variable is not a modular parameter.
