# __KMS-Type Analytic Identities without Positivity__

----> <a href="../articles_physics_simplified/kms-type-analytic-identities-without-positivity_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The KMS condition in the positive-cone theory is an analytic-continuation identity attached to a state: for a state $\omega$ and a flow $\sigma_t$, the function $t\mapsto\omega(a\sigma_t(b))$ continues to a strip of width $\beta$ and exchanges the order of $a$ and $b$ at the upper boundary. Without a positive cone there is no state, but the same **analytic shape** can be stated for a linear functional. This article defines that shape, separates what is automatic from what is imposed, and records what is lost when positivity is removed.

## The Positive KMS Condition

In the informational theory, let $\omega$ be a state on a $\mathrm{C}^{*}$-algebra and $\sigma_t$ a strongly continuous one-parameter group of automorphisms. The KMS condition at $\beta$ requires that for all $a,b$
$$
F_{a,b}(z)=\omega\bigl(a\sigma_z(b)\bigr)
$$
be analytic in the strip $0<\operatorname{Im}z<\beta$, bounded on its closure, and satisfy
$$
F_{a,b}(t+i\beta)=\omega\bigl(\sigma_t(b)a\bigr).
$$
The condition uses positivity through the state $\omega$; it is the analytic boundary condition of a Gibbs state.

## The KMS-Type Identity for Linear Functionals

Let $\alpha_z$ be a holomorphic one-parameter family of linear maps (for example the holomorphic continuation of a congruence), and let $\varphi,\psi$ be linear functionals not assumed positive or normalized, and $\chi\in\mathbb C$. The pair $(\varphi,\psi)$ satisfies a **KMS-type analytic identity at $\chi$** for $\alpha$ if for all $a,b$
$$
\varphi\bigl(a\alpha_{t+i\chi}(b)\bigr)=\psi\bigl(\alpha_t(b)a\bigr).
$$
In finite dimension, for every $a,b$ the function $z\mapsto\varphi(a\alpha_z(b))$ is entire, because $\alpha_z(b)$ is a finite sum of exponentials of matrices. Hence the only content of the identity is the boundary relation at $z=t+i\chi$, not the existence of an analytic continuation.

## What Is Not Claimed

The KMS-type identity is not a KMS condition: there is no state, no positive cone, no modular operator, no Tomita–Takesaki modular conjugation, no Gibbs weight and no entropy. For a generic linear functional and a generic flow no single $\chi$ makes the boundary identity hold for all $a,b$; the identity is neither automatic nor empty. It is a condition on functionals and a holomorphic congruence, and its boundary relation is imposed.

## Examples and Failures

If $Z$ lies in the kernel of the congruence, for instance $Z=ie_t$ in the biquaternion algebra, then $\alpha_z$ is the identity on $A^{-}$ and $F_{a,b}(z)=\varphi(ab)$ is constant in $z$; the identity reduces to $\varphi(ab)=\psi(ba)$ at every $\chi$. For $A=M_n(\mathbb C)$ with $\varphi(x)=\tau(e^{-\chi H}x)$ and the inner flow $\sigma_t(b)=e^{itH}be^{-itH}$, cyclicity of the trace gives a KMS-type boundary identity with a non-positive Gibbs-like weight $e^{-\chi H}$ when $H$ is not positive. For a generic functional no such $\chi$ exists. On the null cone the shifted functional can fail to share a domain with the unshifted one; the boundary relation is then undefined rather than true.

## Boundary

No state, positive cone, Gibbs state, modular operator or entropy is constructed. The KMS-type identity is a formal analytic relation for linear functionals; it is not the KMS condition of a state and does not produce a thermal circle or a Matsubara ladder.

## Further Reading

- Mathematics source: [KMS-Type Analytic Identities without Positivity](../articles_maths/kms-type-analytic-identities-without-positivity.html).
- [Exponential Weights and the Laplace Half-Plane](exponential-weights-and-the-laplace-half-plane.html).
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html).
