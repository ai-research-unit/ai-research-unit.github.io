# __The Dual-Quaternion Exponential and Lie Group Structure__

## Introduction

The unit dual quaternions form a six-dimensional Lie group with Lie algebra $\mathfrak{se}(3)$. This article describes the exponential and logarithm, the Lie algebra, the bracket and the Baker-Campbell-Hausdorff formula, and the domain of surjectivity.

## The Lie Group and Its Lie Algebra

**Proposition.** $\mathrm{UDQ}$ is a Lie group; its Lie algebra at the identity is
$$
\mathfrak{udq}=\{x=x_0+\varepsilon x_1:\operatorname{Sc}(x_0)=0,\ \operatorname{Sc}(x_1)=0\}
=\operatorname{Im}\mathbb{H}\oplus\varepsilon\operatorname{Im}\mathbb{H},
$$
of real dimension six.

*Proof.* Tangent at $1$: $q(t)=1+tx+\cdots$ satisfies $\langle q_0\rangle=1$ and $B(q_0,q_1)=0$ to first order in $t$ exactly when $\operatorname{Sc}(x_0)=0$ and $\operatorname{Sc}(x_1)=0$.

**Proposition.** The Lie algebra is isomorphic to $\mathfrak{se}(3)=\mathfrak{so}(3)\ltimes\mathbb{R}^3$; the primary vector part gives rotations and the dual vector part translations, with the bracket
$$
[(u,v),(u',v')]=(2u\times u',\;2(u\times v'-u'\times v))
$$
under the identification of pure quaternions with $\mathbb{R}^3$ and the quaternion commutator.

*Proof.* The commutator in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ gives $[x,y]=[x_0,y_0]+\varepsilon([x_0,y_1]+[x_1,y_0])$; for pure quaternions $[u,u']=2u\times u'$, giving the displayed bracket. The semidirect product is the standard Lie algebra of rigid motions.

## The Exponential and the Logarithm

**Theorem.** For $x=x_0+\varepsilon x_1$,
$$
\exp(x)=\exp(x_0)+\varepsilon\,\mathrm{d}\exp_{x_0}(x_1),
\qquad
\mathrm{d}\exp_{x_0}(x_1)=\int_0^1 e^{(1-s)x_0}x_1e^{sx_0}\,ds.
$$
The exponential is a local diffeomorphism at $0$ with inverse the logarithm from a neighbourhood of $1$.

*Proof.* The derivative of $\exp$ at $0$ is the identity, so the inverse function theorem gives a local inverse; the formula is the derivative of the exponential in a non-commutative algebra.

**Corollary.** On $\mathfrak{udq}$, the exponential maps a neighbourhood of $0$ onto a neighbourhood of $1$ in $\mathrm{UDQ}$; for a pure rotation $x_0=v$ with $|v|$ small, $\exp(x)$ is the unit dual quaternion of the screw motion with half-angle vector $v$ and translation encoded by $x_1$.

*Proof.* The Lie algebra of the unit group is $\mathfrak{udq}$; the exponential of a Lie-algebra element lies in the group and is locally invertible.

**Proposition (the cut locus).** The exponential is not globally surjective onto $\mathrm{UDQ}$: at a primary part equal to $-1$, the derivative of the exponential in the dual direction has a nontrivial kernel, so arbitrary dual parts are not attained by $\exp$.

*Proof.* At $x_0=\pi u$ with $u$ a pure unit quaternion and $e^{x_0}=-1$, the operator $\mathrm{d}\exp_{x_0}$ is the integral of rotation by $2s\pi$ around $u$; its image is the span of $1$ and $u$, not all of $\mathbb{H}$, so some $x_1$ are not in the image.

## The Baker-Campbell-Hausdorff Formula

**Proposition.** For $x,y$ in a neighbourhood of $0$ of the Lie algebra, the product $\exp x\exp y$ is the exponential of
$$
\log(\exp x\exp y)=x+y+\tfrac12[x,y]+\tfrac1{12}\bigl([x,[x,y]]+[y,[y,x]]\bigr)-\tfrac1{24}[y,[x,[x,y]]]+\cdots,
$$
the series converging for sufficiently small $x,y$.

*Proof.* The BCH formula for an associative algebra with the commutator bracket.

## Summary

The unit dual quaternions form a six-dimensional Lie group with Lie algebra $\mathfrak{udq}\cong\mathfrak{se}(3)$, spanned by pure primary and pure dual quaternions. The exponential is $\exp(x_0)+\varepsilon\,\mathrm{d}\exp_{x_0}(x_1)$ and is a local diffeomorphism; its cut locus obstructs global surjectivity. The BCH formula gives the product in exponential coordinates.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathfrak{udq}=\operatorname{Im}\mathbb{H}\oplus\varepsilon\operatorname{Im}\mathbb{H}$ | Lie algebra, $\dim=6$ |
| $\mathrm{d}\exp_{x_0}$ | Derivative of the exponential |
| $\mathfrak{se}(3)$ | Rigid-motion Lie algebra |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Brian C. Hall, *Lie Groups, Lie Algebras, and Representations* (Springer, 2015), for BCH.
