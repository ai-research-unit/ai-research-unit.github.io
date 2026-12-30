# __Exponential Weights and the Laplace Half-Plane__

----> <a href="../articles_physics_simplified/exponential-weights-and-the-laplace-half-plane_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The scalar weight
$$
\theta\longmapsto\tau\bigl(e^{-\theta X}\bigr)
$$
is the algebraic shadow of a partition function. For a generator of the congruence Lie algebra and a linear functional $\tau$ with $\tau(1)=1$, this article computes its growth and shows that its Laplace transform converges on a half-plane, not on a KMS strip. The functional is not assumed positive and is not a state; no Gibbs weight or entropy is assumed.

## The Weight from the Eigenvalues

Let $\mu_1,\dots,\mu_m$ be the eigenvalues of a traceless generator $X$ of the congruence Lie algebra, with algebraic multiplicities. Then
$$
\tau\bigl(e^{-\theta X}\bigr)=\sum_{k=1}^{r}p_k(\theta)e^{-\theta\mu_k},
$$
where $p_k$ is a polynomial of degree at most $m_k-1$ arising from the Jordan blocks of $X$. If $X$ is diagonalizable, $p_k$ is constant.

For a $2\times2$ traceless generator with eigenvalues $\pm\mu$, $\mu^{2}=\Delta=-\det X$, the normalized weight has the four biquaternion cases: elliptic oscillations for $\Delta<0$, real exponential growth/decay for $\Delta>0$, a polynomial for $\Delta=0$, and complex exponential with oscillation for non-real $\Delta$. If $\lambda_+$ is the maximal exponential rate of the weight, the weight grows at most like a polynomial times $e^{\lambda_+\theta}$.

## The Laplace Transform and the Half-Plane

The Laplace transform
$$
F(s)=\int_0^\infty e^{-s\theta}\tau\bigl(e^{-\theta X}\bigr)\,d\theta
$$
converges absolutely for $\operatorname{Re}s>\lambda_+$ and defines an analytic function there; it diverges for $\operatorname{Re}s<\lambda_+$. On the line $\operatorname{Re}s=\lambda_+$ convergence depends on polynomial and oscillation factors.

This is a **half-plane**, not a strip. The informational KMS condition uses a strip $0<\operatorname{Im}z<\beta$ of width $\beta$ and a periodic boundary exchange. The material sector has neither a positive cone nor a state; the Laplace variable $s$ is not a modular parameter and the transform is not a partition function of a state.

## The Legendre Transform

The exponential weight has a Legendre transform, the logarithmic growth rate of the weight, in the same way that a Laplace transform of a measure has a rate function. In the material sector this is an analytic transform of a linear functional. It is not a free energy, because no state and no probability normalization are present.

## Boundary

No state, positive cone, Gibbs state or entropy is constructed. The weight $\tau(e^{-\theta X})$ is not a partition function of a state; it is an analytic transform of a linear functional. The half-plane is not a KMS strip and the absence of a strip is structural, not a technical gap.

## Further Reading

- Mathematics source: [Exponential Weights and the Laplace Half-Plane](../articles_maths/exponential-weights-and-the-laplace-half-plane.html).
- [KMS-Type Analytic Identities without Positivity](kms-type-analytic-identities-without-positivity.html).
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html).
