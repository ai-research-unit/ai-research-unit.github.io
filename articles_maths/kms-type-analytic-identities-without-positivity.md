# __KMS-type Analytic Identities without Positivity__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The KMS condition in the positive-cone theory is an analytic-continuation identity attached to a state: for a state $\omega$ and a flow $\sigma_t$, the function $t\mapsto\omega(a\sigma_t(b))$ continues to a strip of width $\beta$ and exchanges the order of $a$ and $b$ at the upper boundary. Without a positive cone there is no state, but the same *analytic shape* can be stated for a linear functional. This article defines that shape carefully, separates what is automatic from what is imposed, and records what remains and what is lost when positivity is removed. The material sector supplies a genuine example of the analytic shape; it supplies no state, no Gibbs weight, no entropy and no thermal circle.

**Conventions.** $(A,\sigma)$ is a finite-dimensional complex algebra with involution, $A^{\pm}$ its sectors, $\tau$ a linear functional on $A$, and $\varphi,\psi$ linear functionals on $A$ (or on $A^{-}$) not assumed positive or normalized. Let $Z\in A$ and $g_\theta=e^{\theta Z}$ be a congruence one-parameter subgroup. The real congruence is
$$
C_{g_\theta}(b)=g_\theta b\sigma(g_\theta)=e^{\theta Z}b\,e^{\theta\sigma(Z)}.
$$
Because $\theta$ is real, this formula extends to an entire holomorphic family in $z\in\mathbb C$ by
$$
\alpha_z(b)=e^{zZ}b\,e^{z\sigma(Z)}.
$$
For $Z\in A^{-}$ (rotation) this is $\alpha_z(b)=e^{zZ}be^{-zZ}$; for $Z\in A^{+}$ (boost) this is $\alpha_z(b)=e^{zZ}be^{zZ}$. For real $z=\theta$ it is the congruence; for complex $z$ it is a holomorphic map, not a $*$-automorphism.

## What the Positive KMS Condition Uses

In the informational theory, let $\omega$ be a state on a $\mathrm{C}^{*}$-algebra and $\sigma_t$ a strongly continuous one-parameter group of automorphisms. The **KMS condition** at $\beta$ requires that for all $a,b$
$$
F_{a,b}(z)=\omega\bigl(a\sigma_z(b)\bigr)
$$
be analytic in the strip $0<\operatorname{Im}z<\beta$, bounded on its closure, and satisfy
$$
F_{a,b}(t+i\beta)=\omega\bigl(\sigma_t(b)a\bigr).
$$
Three ingredients are used:

1. **positivity and normalization** of $\omega$, which make it a state;
2. **a modular flow** (in the finite-dimensional Gibbs case $\sigma_t=\mathrm{Ad}_{e^{itH}}$) tied to a positive density matrix $\rho_\beta=e^{-\beta H}/Z$;
3. **the trace/cyclicity identity** that converts the shift by $i\beta$ into the reversed order.

The condition is equivalent to thermality in the familiar finite-dimensional setting; the theorem is in [Thermality: The KMS Condition and the Modular Flow](thermality-the-kms-condition-and-the-modular-flow.html). None of the three ingredients is available on the material sector: there is no positive cone, no state, no Gibbs weight and no modular operator of a state.

## The KMS-type Identity for Linear Functionals

**Definition (KMS-type analytic identity).** Let $\alpha_z$ be a holomorphic one-parameter family of linear maps (for example the congruence continuation above), let $\varphi,\psi$ be linear functionals, and let $\chi\in\mathbb C$. The pair $(\varphi,\psi)$ satisfies the **KMS-type analytic identity at $\chi$** for $\alpha$ if for all $a,b$ in the domain
$$
\boxed{\;\varphi\bigl(a\alpha_{t+i\chi}(b)\bigr)=\psi\bigl(\alpha_t(b)a\bigr)\;}
\qquad(t\in\mathbb R),
$$
whenever the two sides exist. When $\psi=\varphi$ this is the direct formal analogue of the KMS boundary condition; when $\varphi\neq\psi$ it is the two-functional version.

**Proposition (analyticity is automatic in finite dimension).** If $A$ is finite-dimensional, then for every $a,b$ the function $z\mapsto\varphi(a\alpha_z(b))$ is entire, because $\alpha_z(b)$ is a finite sum of exponentials of matrices. Hence the only content of the KMS-type identity is the boundary relation at $z=t+i\chi$, not the existence of an analytic continuation.

*Proof.* In a finite-dimensional algebra the exponential $e^{zZ}$ is an entire matrix-valued function of $z$. The product $e^{zZ}b e^{z\sigma(Z)}$ is entire, and applying the linear functional preserves entireness. $\square$

This is a sharp difference from the infinite-dimensional case: there the strip condition is itself restrictive. In finite dimension positivity is needed not to obtain analyticity but to interpret the boundary relation as a state condition and to produce a modular flow.

## What Is Not Claimed

- No $\mathrm{C}^{*}$-algebraic state is assumed; a general linear functional need not be positive or normalized.
- No Gibbs form is forced: no positive cone and no density matrix exist on $A^{-}$.
- No modular operator and no Tomita–Takesaki conjugation are constructed. The word "modular" would be a name for the congruence flow only by analogy; there is no state whose modular group it is.
- No thermal circle is produced. A complex parameter $\chi$ in the identity is not a period unless the flow itself closes, and the hyperbolic flow does not close.
- The parameter $\chi$ has the dimension of the chosen flow parameter (a rapidity for a boost, an angle for a rotation); it is not a temperature.

## Examples and Failures

**Example (the degenerate central flow).** Let $Z$ be in the kernel of the congruence, for instance $Z=ie_t$ in the biquaternion algebra. Then $\alpha_z$ is the identity on $A^{-}$, so $F_{a,b}(z)=\varphi(ab)$ is constant in $z$. The KMS-type identity at any $\chi$ reduces to
$$
\varphi(ab)=\psi(ba).
$$
For $\varphi=\psi=\tau$ a trace this holds identically. This is a formal example with no content: the flow is trivial and there is no thermal circle. It shows that the identity alone does not imply a state.

**Example (a non-positive Gibbs-like weight).** Let $A=M_n(\mathbb C)$, let $H$ be any matrix, let $\chi\in\mathbb C$ be a parameter and let $R=e^{-\chi H}$ be invertible. Define the linear functional $\varphi(x)=\tau(Rx)$ (normalized or not) and the inner flow $\sigma_t(b)=e^{itH}be^{-itH}$. Then, using cyclicity of the trace and the commutation of $R$ with $e^{itH}$,
$$
\varphi\bigl(a\sigma_{t+i\chi}(b)\bigr)
=\tau\bigl(R\,a\,e^{i(t+i\chi)H}b\,e^{-i(t+i\chi)H}\bigr)
=\tau\bigl(R\,e^{itH}b\,e^{-itH}a\bigr)
=\varphi\bigl(\sigma_t(b)a\bigr).
$$
Thus the boundary identity holds at $\chi$. If $R$ is not positive — for example if $H$ is not self-adjoint or if $\chi$ is not a positive real number — this is not a Gibbs state and not a state at all; it is a linear functional satisfying a formal analytic identity. Positivity of $R$ is exactly what would turn the same computation into the KMS condition of a density matrix.

**Failure for a generic functional.** Conversely, for a generic linear functional $\varphi$ and a generic flow, no single $\chi$ makes the boundary identity hold for all $a,b$. Already on $M_2(\mathbb C)$ with a non-central rotation generator, the two sides have different dependence on $a$ and $b$; the identity imposes a real condition on $\varphi$. The KMS-type identity is therefore neither automatic nor empty.

**The null-cone boundary.** If $\varphi$ is a functional whose support or domain degenerates on the null cone, the continuation of the shifted functional can fail to have a common domain with the unshifted one; the boundary relation is then undefined rather than true. The exact failure mode depends on the functional; what is uniform is that the failure is not repaired by the existence of a positive cone, because there is none on $A^{-}$.

## Relation to Indefinite Modular Theory

There is a separate theory in which positivity is weakened to an indefinite form on a Krein space: the Tomita operator, the $J$-modular operator and the $J$-modular conjugation are constructed under $J$-cyclicity, $J$-separatingness and a self-dual cone. That theory still requires a cone and an indefinite modular pair; it is not the same as a linear functional satisfying a boundary identity. The material sector has no self-dual cone and no positive cone; the Krein replacement is described in [The Indefinite Modular Operator](the-indefinite-modular-operator.html), and it is a different construction from the formal identity of this article.

## Boundary

The title says "without positivity" precisely: an analytic identity on linear functionals, not a thermal state, not an entropy and not a partition function. No positive cone exists on $A^{-}$; no state, Gibbs state or KMS condition in the Tomita–Takesaki sense is defined there. The identity is a formal algebraic condition that can hold or fail; it does not manufacture a thermal circle.

## Summary

For a congruence flow $g_\theta=e^{\theta Z}$, the real congruence $C_{g_\theta}(b)=e^{\theta Z}be^{\theta\sigma(Z)}$ extends to the entire holomorphic family $\alpha_z(b)=e^{zZ}be^{z\sigma(Z)}$. For linear functionals $\varphi,\psi$ one defines the KMS-type analytic identity $\varphi(a\alpha_{t+i\chi}(b))=\psi(\alpha_t(b)a)$. In finite dimension analyticity is automatic; the identity is a boundary condition. It holds trivially for a central flow and trace, and it holds for the non-positive Gibbs-like functional $\varphi(x)=\tau(Rx)$ with $R=e^{-\chi H}$, by cyclicity; for a generic functional it fails. None of these examples supplies a state, a positive cone, a Gibbs weight, an entropy or a thermal circle.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Z$ | generator of the congruence flow $g_\theta=e^{\theta Z}$ |
| $\alpha_z(b)=e^{zZ}be^{z\sigma(Z)}$ | entire holomorphic continuation of the congruence |
| $\varphi,\psi$ | linear functionals, not assumed positive |
| $\chi$ | complex shift parameter of the identity, not a temperature |
| $R=e^{-\chi H}$ | invertible factor of a non-positive Gibbs-like functional |
| $\tau$ | trace functional |

## Further Reading

- [Thermality: The KMS Condition and the Modular Flow](thermality-the-kms-condition-and-the-modular-flow.html). The positive KMS condition and the modular flow.
- [Exponential Weights and the Laplace Half-Plane](exponential-weights-and-the-laplace-half-plane.html). The scalar weight whose Laplace transform replaces the KMS strip.
- [The Indefinite Modular Operator](the-indefinite-modular-operator.html). The Krein-space replacement for positivity.
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html). The obstruction chain from no cone to no circle.
- [Biquaternion Material: The Internal Lie Algebra $\mathfrak{u}(2)$ and Its Periodic Flows](biquaternion-material-internal-lie-algebra-u2-and-its-periodic-flows.html). The biquaternion internal flows to which the identity may be applied.
