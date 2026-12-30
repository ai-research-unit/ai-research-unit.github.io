# __The Symmetric and Antisymmetric Parts of the Dual-Quaternion Product__

## Introduction

Every product in an associative algebra splits into a symmetric and an antisymmetric part. In the dual quaternion algebra the symmetric part gives a Jordan algebra and the antisymmetric part a Lie algebra; the Lie algebra is the tangent algebra of the group of invertibles and contains the rigid-motion algebra.

## The Splitting

**Definition.** For $p,q\in\mathbb{C}_{\mathrm{dln}}\mathbb{H}$,
$$
p\circ q=\tfrac12(pq+qp),\qquad [p,q]=\tfrac12(pq-qp),
$$
the **symmetric** and **antisymmetric** parts, so that $pq=p\circ q+[p,q]$.

**Proposition.** The symmetric part is commutative and the antisymmetric part is anticommutative; both are bilinear. The primary part of the antisymmetric part is the quaternion commutator:
$$
[p,q]_0=\tfrac12(p_0q_0-q_0p_0).
$$

*Proof.* The formulas are immediate from the definitions and the product rule.

## The Lie Algebra

**Proposition.** The antisymmetric part with the commutator bracket is a Lie algebra, and the Lie algebra of the group of invertibles is isomorphic to $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ with the bracket $[p,q]=pq-qp$.

*Proof.* The commutator of an associative algebra satisfies bilinearity, antisymmetry and the Jacobi identity. The Lie algebra of the unit group of a finite-dimensional real algebra is the algebra with the commutator bracket.

**Proposition (the structure of the Lie algebra).** The Lie algebra is
$$
\mathfrak{g}=\mathbb{H}\oplus\varepsilon\mathbb{H},
\qquad
[(p_0,p_1),(q_0,q_1)]=([p_0,q_0]_{\mathbb{H}},\;[p_0,q_1]_{\mathbb{H}}+[p_1,q_0]_{\mathbb{H}}),
$$
a semidirect product of $\mathfrak{so}(3)\oplus\mathbb{R}$ with the bimodule $\mathbb{H}$.

*Proof.* The bracket is the antisymmetrisation of the product formula; the primary bracket is the quaternion commutator, which is $\mathfrak{so}(3)$ on the vector part and zero on the scalar; the dual part transforms by the adjoint action.

**Corollary.** The vector part of the primary part and the vector part of the dual part generate a Lie algebra containing $\mathfrak{se}(3)$: the rotation algebra $\mathfrak{so}(3)$ and the translation algebra $\mathbb{R}^3$.

## The Jordan Algebra

**Proposition.** The symmetric part with the product $\circ$ is a Jordan algebra: it is commutative and satisfies $(p\circ q)\circ p^2=p\circ(q\circ p^2)$.

*Proof.* The symmetrised product of an associative algebra satisfies the Jordan identity.

## Summary

The product splits into a commutative Jordan part $p\circ q=\tfrac12(pq+qp)$ and an anticommutative Lie part $[p,q]=\tfrac12(pq-qp)$. The Lie algebra is the semidirect product $\mathbb{H}\oplus\varepsilon\mathbb{H}$ with primary bracket the quaternion commutator; its rotation and translation parts give $\mathfrak{se}(3)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $p\circ q$ | Symmetric part |
| $[p,q]$ | Antisymmetric part |
| $\mathfrak{se}(3)$ | Lie algebra of rigid motions |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Nathan Jacobson, *Structure and Representations of Jordan Algebras* (American Mathematical Society, 1968), for the symmetrised product.
