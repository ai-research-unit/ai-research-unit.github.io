# __Dual-Quaternion Analysis__

## Introduction

A function of a dual quaternion variable is a function on $\mathbb{R}^8$ with compatibility with the algebra. Because the dual part is square-zero, the analytic functions split into a value and a derivative; differentiability in the dual direction is the linearisation of the primary function.

## Functions and Differentiability

**Definition.** A function $f:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is **differentiable** at $q_0$ if there is an $\mathbb{R}$-linear map $Df_{q_0}:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ such that
$$
f(q_0+h)=f(q_0)+Df_{q_0}(h)+o(\|h\|_{\mathbb{R}})
$$
as $h\to0$ in the Euclidean norm of $\mathbb{R}^8$.

**Proposition.** Differentiability in this sense is ordinary Frechet differentiability of the coordinate map $\mathbb{R}^8\to\mathbb{R}^8$; the derivative is a real-linear endomorphism of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$.

*Proof.* The definition is exactly the Frechet definition for the Euclidean norm; the identification of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ with $\mathbb{R}^8$ is an isometry.

**Definition.** The **dual-number derivative** in the dual direction is the value of $Df_{q_0}$ on the radical:
$$
\partial_\varepsilon f(q_0,q_1)=Df_{q_0}(\varepsilon q_1).
$$

**Proposition.** For a differentiable $f$,
$$
f(q_0+\varepsilon q_1)=f(q_0)+\varepsilon\,\partial_\varepsilon f(q_0,q_1)+o(\|\varepsilon q_1\|).
$$

*Proof.* The expansion is the differentiability definition with $h=\varepsilon q_1$; the remainder is $o(\|h\|)$ by definition.

## Analytic Functions

**Definition.** A function $f$ on a domain of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is **analytic** if it is given by a convergent power series with coefficients in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ in a neighbourhood of each point.

**Theorem.** For an analytic function $f$ and $q=q_0+\varepsilon q_1$,
$$
f(q_0+\varepsilon q_1)=f(q_0)+\varepsilon\,\mathrm{d}f_{q_0}(q_1),
$$
where for $f(q)=\sum_{n\ge0}a_nq^n$,
$$
\mathrm{d}f_{q_0}(q_1)=\sum_{n\ge1}a_n\sum_{k=0}^{n-1}q_0^kq_1q_0^{n-1-k}.
$$

*Proof.* Expand $(q_0+\varepsilon q_1)^n=q_0^n+\varepsilon\sum_{k=0}^{n-1}q_0^kq_1q_0^{n-1-k}$ and use $\varepsilon^2=0$; the series converges absolutely in a neighbourhood of the domain of convergence of $f$, so the two parts may be summed separately.

**Corollary.** The primary part of $f(q_0+\varepsilon q_1)$ is $f(q_0)$; the dual part is the derivative $\mathrm{d}f_{q_0}(q_1)$.

*Proof.* The formula above.

## Differentiability in the Dual Direction

**Proposition.** For an analytic $f$, the dual-number derivative is linear in $q_1$:
$$
\partial_\varepsilon f(q_0,\alpha q_1+\beta q_1')=\alpha\,\partial_\varepsilon f(q_0,q_1)+\beta\,\partial_\varepsilon f(q_0,q_1'),\qquad \alpha,\beta\in\mathbb{R}.
$$
It is not $\mathbb{H}$-linear in $q_1$ when $q_0$ is not central, because the formula contains the non-commuting products $q_0^kq_1q_0^{n-1-k}$.

*Proof.* The expansion of the power is linear in $q_1$; the failure of quaternion linearity is the non-commutativity of $q_0$ with $q_1$.

## Summary

Differentiability on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is Frechet differentiability on $\mathbb{R}^8$; for analytic functions $f(q_0+\varepsilon q_1)=f(q_0)+\varepsilon\,\mathrm{d}f_{q_0}(q_1)$ with the derivative sum $\sum a_n\sum q_0^kq_1q_0^{n-1-k}$. The dual-number derivative is real-linear in $q_1$ and generally not quaternion-linear.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Df_{q_0}$ | Frechet derivative |
| $\partial_\varepsilon f(q_0,q_1)$ | Dual-direction derivative |
| $\mathrm{d}f_{q_0}(q_1)$ | Derivative of an analytic function |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
