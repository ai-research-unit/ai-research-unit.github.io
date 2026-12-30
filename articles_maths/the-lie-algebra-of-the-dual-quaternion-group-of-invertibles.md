# __The Lie Algebra of the Dual-Quaternion Group of Invertibles__

## Introduction

The group of invertibles $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ of the dual-quaternion algebra is an eight-dimensional Lie group whose Lie algebra is $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ with the commutator bracket. This article identifies the algebra, its decomposition, the bracket and the exponential map.

## The Lie Algebra

**Theorem.** The Lie algebra of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is
$$
\mathfrak{g}=\mathbb{C}_{\mathrm{dln}}\mathbb{H}\quad\text{with bracket}\quad [x,y]=xy-yx.
$$
It has real dimension eight.

*Proof.* $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times=\{x_0+\varepsilon x_1:x_0\neq0\}$ is an open subset of $\mathbb{R}^8$; its tangent space at the identity is $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$. The Lie algebra of the unit group of an associative algebra with the commutator bracket is the algebra itself.

**Proposition (the bracket in components).** For $x=x_0+\varepsilon x_1$ and $y=y_0+\varepsilon y_1$,
$$
[x,y]=[x_0,y_0]+\varepsilon\bigl([x_0,y_1]+[x_1,y_0]\bigr).
$$

*Proof.* Expand $xy-yx$ using $\varepsilon^2=0$.

## The Decomposition

**Proposition.** Write $\mathbb{H}=\mathbb{R}1\oplus\mathfrak{so}(3)$ and $\varepsilon\mathbb{H}=\mathbb{R}\varepsilon\oplus\varepsilon\mathbb{R}^3$; then
$$
\mathfrak{g}\cong\mathfrak{se}(3)\oplus\mathbb{R}^2
$$
as Lie algebras, where $\mathfrak{se}(3)=\mathfrak{so}(3)\ltimes\mathbb{R}^3$ is the Lie algebra of rigid motions and the two central directions are spanned by $1$ and $\varepsilon$.

*Proof.* The vector part of $\mathbb{H}$ acts on the vector part of $\varepsilon\mathbb{H}$ by $[v,\varepsilon w]=\varepsilon[v,w]$, the standard action of $\mathfrak{so}(3)$ on $\mathbb{R}^3$; the scalars $1$ and $\varepsilon$ are central. Hence the semidirect product is $\mathfrak{so}(3)\ltimes\mathbb{R}^3$ plus two central abelian directions.

**Corollary.** The Lie algebra contains $\mathfrak{se}(3)$ as the subalgebra spanned by the vector part of $\mathbb{H}$ and the vector part of $\varepsilon\mathbb{H}$; the remaining directions are the scalar and the dual scalar.

*Proof.* The bracket of two elements of $\mathfrak{so}(3)\ltimes\varepsilon\mathbb{R}^3$ stays in it, and the action is the standard one.

## The Exponential Map

**Proposition.** The exponential map is
$$
\exp(x_0+\varepsilon x_1)=\exp(x_0)+\varepsilon\,\mathrm{d}\exp_{x_0}(x_1),
\qquad
\mathrm{d}\exp_{x_0}(x_1)=\int_0^1 e^{(1-s)x_0}x_1e^{sx_0}\,ds.
$$
It is a local diffeomorphism at $0$ with inverse the logarithm, and it maps a neighbourhood of $0$ onto a neighbourhood of $1$ in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$.

*Proof.* The derivative of the exponential at $0$ is the identity, so the inverse function theorem gives a local inverse; the derivative formula is the Duhamel formula.

**Proposition.** On the subgroup of unit dual quaternions, the exponential maps the subalgebra $\mathfrak{se}(3)$ into $\mathrm{UDQ}$ and is locally surjective; globally the logarithm requires branch choices for the primary part and fails at the cut locus.

*Proof.* The exponential of a rotation-translation generator is a unit dual quaternion because the unit conditions are compatible with the Lie subalgebra; locally the logarithm exists. Globally the primary quaternion has logarithm branches except at the cut locus, and the dual correction is solved by $\mathrm{d}\exp$ where that derivative is invertible.

## Summary

The Lie algebra of the invertibles is $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ with the commutator bracket, eight-dimensional, and decomposes as $\mathfrak{se}(3)\oplus\mathbb{R}^2$ with the two central scalar directions. The exponential is $\exp(x_0)+\varepsilon\,\mathrm{d}\exp_{x_0}(x_1)$ and is a local diffeomorphism; on the unit subgroup it maps $\mathfrak{se}(3)$ locally onto $\mathrm{UDQ}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathfrak{g}=\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ | Lie algebra of the invertibles |
| $[x,y]=xy-yx$ | Commutator bracket |
| $\mathfrak{se}(3)$ | Rigid-motion algebra |
| $\mathrm{d}\exp_{x_0}$ | Derivative of the exponential |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
