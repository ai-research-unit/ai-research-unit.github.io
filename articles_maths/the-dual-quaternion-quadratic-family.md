# __The Dual-Quaternion Quadratic Family__

## Introduction

The quadratic family $z\mapsto z^2+c$ in the dual quaternion algebra is a skew product over the quaternion quadratic family. This article writes the two components, the derivative cocycle and the escape behaviour, and records the open questions.

## The Family and Its Components

**Definition.** For $c=c_0+\varepsilon c_1\in \mathbb{C}_{\mathrm{dln}}\mathbb{H}$, the **quadratic map** is
$$
f_c(z)=z^2+c,\qquad z=a+\varepsilon b\in \mathbb{C}_{\mathrm{dln}}\mathbb{H}.
$$

**Theorem.** In components $a,b\in\mathbb{H}$, the iteration is
$$
a_{n+1}=a_n^2+c_0,\qquad b_{n+1}=a_nb_n+b_na_n+c_1,
$$
with $a_{n+1}$ independent of $b_n$ and $b_{n+1}$ linear in $b_n$.

*Proof.* Expand $(a+\varepsilon b)^2+c=a^2+\varepsilon(ab+ba)+c_0+\varepsilon c_1$ using $\varepsilon^2=0$.

**Corollary.** The primary component is the quaternion quadratic iteration $a\mapsto a^2+c_0$; the dual component is the linear cocycle
$$
b_{n+1}=D_a(a_n)b_n+c_1,\qquad D_a(a_n)b=a_nb+ba_n,
$$
the derivative of the quaternion square in the direction $b$.

*Proof.* The derivative of $z^2$ at $a$ in the direction $b$ is $ab+ba$.

## Escape and the Absence of a Single Escape Radius

**Proposition.** If the primary orbit $(a_n)$ is bounded, then the dual orbit $(b_n)$ is bounded if and only if the linear cocycle applied to $b_0$ with the forced term $c_1$ is bounded; in particular $b_n$ can grow exponentially while $a_n$ remains bounded.

*Proof.* The recurrence for $b_n$ is linear with coefficients $a_n$; the growth is governed by the product of the operators $D_a(a_n)$ and the forcing $c_1$. If the products grow exponentially, $b_n$ escapes despite bounded $a_n$.

**Corollary.** There is no single escape radius in the dual quaternion norm: a point can have bounded primary part and unbounded dual part, so the Euclidean escape criterion is governed by the cocycle rather than by a spherically symmetric radius.

*Proof.* The Euclidean norm satisfies $\|z\|^2=|a|^2+|b|^2$; the example above gives $|a|$ bounded while $|b|\to\infty$.

## The Connectedness Locus

**Definition.** The **connectedness locus** is the set of $c\in \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ for which the filled Julia set of $f_c$ is connected.

**Proposition.** The projection of the connectedness locus to the $c_0$-plane is contained in the quaternion connectedness locus; the fibres over a fixed $c_0$ are the sets of $c_1$ for which the cocycle has bounded orbits above the bounded primary orbit.

*Proof.* The dual part does not affect the primary orbit; boundedness of the pair implies boundedness of the primary orbit. The fibre condition is the boundedness of the affine cocycle.

**Open questions.** The structure of the fibres over the quaternion connectedness locus, the dependence of the connectedness locus on $c_1$, and the existence of a computable escape criterion adapted to the cocycle remain open; the family is the least developed of the dual-quaternion fractal constructions.

## Summary

The quadratic family is the skew product $a_{n+1}=a_n^2+c_0$, $b_{n+1}=a_nb_n+b_na_n+c_1$; the primary part is the quaternion iteration and the dual part a linear derivative cocycle. The dual part can escape while the primary part stays bounded, so no single escape radius exists; the connectedness locus projects into the quaternion connectedness locus, with fibres controlled by the cocycle.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $f_c(z)=z^2+c$ | Quadratic map |
| $c=c_0+\varepsilon c_1$ | Parameter |
| $z=a+\varepsilon b$ | Orbit |
| $D_a(a)b=ab+ba$ | Derivative cocycle |

## Further Reading

- John Milnor, *Dynamics in One Complex Variable* (Princeton University Press, 2006).
- John Conway and Derek Smith, *On Quaternions and Octonions* (A K Peters, 2003).
