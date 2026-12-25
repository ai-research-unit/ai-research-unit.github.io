
# __Symmetric Pairs of a Lie Algebra__

## Introduction

A **symmetric pair** is a pair $(\mathfrak{g},\mathfrak k)$ consisting of a Lie algebra $\mathfrak{g}$ and the fixed subalgebra $\mathfrak k=\mathfrak{g}^{\mathrm{J}}$ of an involution $\mathrm{J}$; equivalently it is a Lie algebra with a decomposition

$$
\mathfrak{g}=\mathfrak k\oplus\mathfrak p,\qquad
[\mathfrak k,\mathfrak k]\subseteq\mathfrak k,\qquad
[\mathfrak k,\mathfrak p]\subseteq\mathfrak p,\qquad
[\mathfrak p,\mathfrak p]\subseteq\mathfrak k,
$$

where $\mathfrak k$ is the $+1$-eigenspace and $\mathfrak p$ the $-1$-eigenspace of the involution. The quotient $\mathfrak{g}/\mathfrak k$, read through the identification with $\mathfrak p$, is the **infinitesimal symmetric space** of the pair, and its structure is governed by the bracket $[\mathfrak p,\mathfrak p]\subseteq\mathfrak k$, which plays the role of the curvature. This article, the eighth and last entry of the `- * Theory` group of the category, defines symmetric pairs, derives the decomposition and the curvature identity, describes the infinitesimal symmetric space, and states the **classification** of the symmetric pairs of a semisimple Lie algebra by the involutions up to conjugacy, equivalently by the real forms and the Satake and Vogan diagrams. The Cartan involution and the Cartan decomposition are *The Cartan Involution and the Cartan Decomposition*; the real forms are *Real Forms of a Complex Lie Algebra*; the graded structure is *Graded Lie Algebras with an Involution*; the group theory and the global symmetric spaces belong to later Parts and are named only.

The base is a field $K$ of characteristic not two; the Lie algebra is $\mathfrak{g}$ and the involution $\mathrm{J}$; the article uses the eigenspace decomposition and the bracket only, and takes no topological or geometric reading.

## Symmetric Pairs and the Decomposition

**Definition.** A **symmetric pair** is a pair $(\mathfrak{g},\mathfrak k)$ with $\mathfrak{g}$ a Lie algebra and $\mathfrak k$ the fixed subalgebra of an involution $\mathrm{J}$ of $\mathfrak{g}$; a **morphism** of symmetric pairs is a Lie homomorphism carrying one involution to the other, and an **isomorphism** is a bijective morphism.

**Proposition.** A pair $(\mathfrak{g},\mathfrak k)$ is symmetric if and only if there is a direct decomposition $\mathfrak{g}=\mathfrak k\oplus\mathfrak p$ with the three bracket relations displayed above; the involution is then $+1$ on $\mathfrak k$ and $-1$ on $\mathfrak p$, and it is unique for the decomposition.

**Proof.** An involution gives the decomposition by its eigenspaces and the bracket relations by applying $\mathrm{J}$ to the bracket; conversely a decomposition with the bracket relations defines the map which is $+1$ on $\mathfrak k$ and $-1$ on $\mathfrak p$, and the bracket relations are exactly the statement that this map is an automorphism of order two.

**Corollary.** A symmetric pair is the same thing as a Lie algebra with an involution, that is a Lie algebra with a $\mathbb{Z}/2$-grading whose grade involution is an automorphism of the algebra; the pair is the graded object of *Graded Lie Algebras with an Involution* in the $\mathbb{Z}/2$ case.

## The Curvature and the Infinitesimal Symmetric Space

**Definition.** For a symmetric pair $(\mathfrak{g},\mathfrak k)$ with decomposition $\mathfrak{g}=\mathfrak k\oplus\mathfrak p$, the **curvature** is the $\mathfrak k$-valued graded bilinear map on $\mathfrak p$ given by the bracket,

$$
\boxed{\;\mathrm{R}(x,y)=[x,y]\in\mathfrak k\qquad (x,y\in\mathfrak p)\;}.
$$

**Theorem.** The curvature satisfies, for $x,y,z\in\mathfrak p$,

$$
\boxed{\;\mathrm{R}(x,y)=-\mathrm{R}(y,x),\qquad
\mathrm{R}(x,y)z+\mathrm{R}(y,z)x+\mathrm{R}(z,x)y=0\;} ,
$$

the second identity being the projection to $\mathfrak p$ of the Jacobi identity of $\mathfrak{g}$.

**Proof.** The antisymmetry is that of the bracket; the Jacobi identity $[[x,y],z]+[[y,z],x]+[[z,x],y]=0$ has $[x,y],[y,z],[z,x]\in\mathfrak k$, and since $[\mathfrak k,\mathfrak p]\subseteq\mathfrak p$ the three summands lie in $\mathfrak p$ and their sum is zero.

**Corollary.** The pair $(\mathfrak k,\mathfrak p,\mathrm{R})$ is an **infinitesimal symmetric space**: a Lie algebra $\mathfrak k$ acting on $\mathfrak p$ and a $\mathfrak k$-invariant curvature satisfying the Bianchi identity, obtained from the bracket; the symmetry of the space is the involution, acting as $-1$ on the tangent space $\mathfrak p$.

**Proposition.** The $\mathfrak k$-module $\mathfrak p$ is the tangent module of the infinitesimal symmetric space, and the decomposition is a "symmetric" one in the sense that the involution reverses the tangent directions while preserving $\mathfrak k$; the group analogue, where $(G,K)$ is a pair of Lie groups, gives the symmetric space $G/K$, whose theory belongs to Part II and is named only.

**Proof.** The identification $\mathfrak{g}/\mathfrak k\cong\mathfrak p$ is the linear isomorphism of the previous article, and the action of $\mathfrak k$ is the adjoint one; the statement about the involution is the definitions.

## Classification

**Proposition.** The symmetric pairs of a fixed Lie algebra $\mathfrak{g}$ correspond to the involutions of $\mathfrak{g}$ up to conjugation by automorphisms: two pairs $(\mathfrak{g},\mathfrak k)$ and $(\mathfrak{g},\mathfrak k')$ are isomorphic when the involutions are conjugate, and then $\mathfrak k'$ is the image of $\mathfrak k$.

**Proof.** An isomorphism of the pairs carries the involution to the involution, hence conjugates them; conversely a conjugating automorphism carries the fixed subalgebra to the fixed subalgebra by uniqueness of the involution for the decomposition.

**Theorem (classification).** Let $\mathfrak{g}$ be a complex semisimple Lie algebra. The conjugacy classes of involutions of $\mathfrak{g}$ are classified by the **Satake** and **Vogan diagrams**, which record the action of the involution on a system of simple roots of a stable Cartan subalgebra, equivalently by the real forms of $\mathfrak{g}$; the pair is described by the **rank** of the symmetric pair, the number of black nodes plus the number of pairs of white nodes joined by an arrow.

**Proof.** This is the standard classification of involutions of a complex semisimple Lie algebra, via the restriction to a stable Cartan subalgebra, the induced action on the roots and the associated diagram; it is the same classification as that of the real forms of *Real Forms of a Complex Lie Algebra*, and it is quoted from the theory of *Root Systems and Classification*.

**Corollary.** The symmetric pairs of the complex semisimple $\mathfrak{g}$ are in bijection with the real forms of $\mathfrak{g}$ and with the diagrams; the compact real form corresponds to the involution with all nodes black and the split real form to the involution with all nodes white.

**Proposition (index).** The **index** of a symmetric pair, the difference $\dim\mathfrak k-\dim\mathfrak p$ up to the fixed part of a Cartan subalgebra, is determined by the diagram, and the pair is **irreducible** when the diagram is connected; the index and the rank are the two invariants read off the diagram.

**Proof.** The dimension of $\mathfrak k$ is the number of roots fixed by the involution plus the dimension of the fixed part of the Cartan subalgebra, and the dimension of $\mathfrak p$ is the number of roots moved; both are read off the diagram operations.

## Worked Cases

For $\mathfrak{g}=\mathrm{sl}(2,\mathbb{C})$ the involutions correspond to the two real forms $\mathrm{su}(2)$ and $\mathrm{sl}(2,\mathbb{R})$; the diagrams are the single black node and the single white node, and the pairs are $(\mathrm{sl}(2,\mathbb{C}),\mathrm{su}(2))$ with $\dim\mathfrak k=3$, $\dim\mathfrak p=0$ and $(\mathrm{sl}(2,\mathbb{C}),\mathrm{sl}(2,\mathbb{R}))$ with $\dim\mathfrak k=1$, $\dim\mathfrak p=2$.

For $\mathfrak{g}=\mathrm{sl}(3,\mathbb{C})$ the three involutions correspond to $\mathrm{su}(3)$, $\mathrm{sl}(3,\mathbb{R})$ and $\mathrm{su}(2,1)$; the pairs have $\dim\mathfrak k=8,\dim\mathfrak p=0$; $\dim\mathfrak k=5,\dim\mathfrak p=3$; and $\dim\mathfrak k=4,\dim\mathfrak p=4$ respectively, and the diagrams are those of *Real Forms of a Complex Lie Algebra*.


## Summary

A **symmetric pair** $(\mathfrak{g},\mathfrak k)$ is a Lie algebra with an involution $\mathrm{J}$ and the fixed subalgebra $\mathfrak k=\mathfrak{g}^{\mathrm{J}}$, equivalently a decomposition $\mathfrak{g}=\mathfrak k\oplus\mathfrak p$ with $[\mathfrak k,\mathfrak k]\subseteq\mathfrak k$, $[\mathfrak k,\mathfrak p]\subseteq\mathfrak p$, $[\mathfrak p,\mathfrak p]\subseteq\mathfrak k$; it is the $\mathbb{Z}/2$-graded object whose grade involution is the symmetry. The bracket on $\mathfrak p$ is the **curvature** $\mathrm{R}(x,y)=[x,y]\in\mathfrak k$, antisymmetric and satisfying the Bianchi identity, and $(\mathfrak k,\mathfrak p,\mathrm{R})$ is the **infinitesimal symmetric space** with tangent module $\mathfrak p$ and the involution acting as $-1$ on the tangent directions. Isomorphism classes of symmetric pairs are conjugacy classes of involutions, and over $\mathbb{C}$ they are classified by the Satake and Vogan diagrams, equivalently by the real forms, with the rank and the index read off the diagram; the compact and split real forms correspond to the all-black and all-white diagrams. For $\mathrm{sl}(2,\mathbb{C})$ there are two pairs and for $\mathrm{sl}(3,\mathbb{C})$ three, matching the real forms. The group-level symmetric spaces belong to Part II and are named only; the operator layer belongs to the `- * Operator Theory` group.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathfrak{g}$ | a Lie algebra with an involution |
| $\mathrm{J}$ | the involution |
| $\mathfrak k=\mathfrak{g}^{\mathrm{J}}$ | the fixed subalgebra |
| $\mathfrak p$ | the anti-fixed complement, the tangent module |
| $\mathrm{R}(x,y)=[x,y]$ | the curvature |
| $(\mathfrak k,\mathfrak p,\mathrm{R})$ | the infinitesimal symmetric space |
| Satake diagram | the decorated diagram classifying the involution |

## Further Reading

- Sigurdur Helgason, *Differential Geometry, Lie Groups and Symmetric Spaces*, Graduate Studies in Mathematics 34 (American Mathematical Society, 2001), for symmetric pairs and symmetric spaces.
- Anthony W. Knapp, *Lie Groups Beyond an Introduction*, Progress in Mathematics 140 (Birkhäuser, 2nd ed. 2002), for the classification of involutions and Vogan diagrams.
- Ottmar Loos, *Symmetric Spaces I: General Theory*, Mathematics Lecture Note Series (Benjamin, 1969), for the infinitesimal theory of symmetric spaces.
- Nicolas Bourbaki, *Lie Groups and Lie Algebras*, Chapters 4–6 (Springer, 2002), for involutions, symmetric pairs and the associated graded structures.
