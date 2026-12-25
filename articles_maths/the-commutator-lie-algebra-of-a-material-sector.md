# __The Commutator Lie Algebra of a Material Sector__

## Introduction

The material sector $A^{-}$ of an algebra with involution is closed under the commutator and therefore carries a Lie algebra structure over the base field (a real Lie algebra when the base field is $\mathbb R$, or when $A$ is complex and the involution is conjugate-linear). This article records the bracket, the centre, the derived algebra, the ideals, the Killing form and the mixed commutators between the two sectors, and lists the Lie algebras of the standard instances. The closure of the bracket is from [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html); the general Lie-theoretic vocabulary is [Lie Algebras: A General Introduction](lie-algebras-a-general-introduction.html).

**Conventions.** $k$ is a field of characteristic not two, $(A,\sigma)$ is an associative $k$-algebra (not assumed finite-dimensional, unital or topological) with an involution, $A^{-}$ is its material sector, and $[x,y]=xy-yx$ is the commutator. The Lie algebra of $A^{-}$ is written $\mathfrak g^-=(A^{-},[\ ,\ ])$. The adjoint operator is $\operatorname{ad}_x(y)=[x,y]$. The involution is $k$-linear unless stated; if $A$ is complex and $\sigma$ is conjugate-linear, $A^{-}$ is a real subspace and all Lie-theoretic statements are over $\mathbb R$.

## The Bracket and the Centre

**Proposition (Lie algebra).** $A^{-}$ is closed under the commutator and $\mathfrak g^-$ is a $k$-Lie algebra (a real Lie algebra when $k=\mathbb R$, or when $A$ is complex and $\sigma$ is conjugate-linear): the bracket is bilinear and alternating, and the Jacobi identity holds as a consequence of associativity of $A$.

*Proof.* The closure is the inclusion $[A^{-},A^{-}]\subseteq A^{-}$ of the closure table. Bilinearity and alternation are immediate; the Jacobi identity is the usual computation in any associative algebra.

**The tangent Lie algebra of the unitary group.** When $A$ is a $\mathrm{C}^{*}$-algebra (or a real Banach algebra with isometric involution), the unitaries form the group $U(A)=\{u\in A:u^{*}u=uu^{*}=1\}$ and $A^{-}=T_1U(A)$; the Lie algebra of $U(A)$ is $A^{-}$ with the commutator, so $\mathfrak g^-$ is the tangent Lie algebra of the unitary group. This holds in every dimension; the group, its exponential map and the Cayley transform are [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html).

**Proposition (centre).** The centre of $\mathfrak g^-$ is
$$
\mathfrak z(\mathfrak g^-)=\{x\in A^{-}:[x,y]=0\ \text{for all}\ y\in A^{-}\}.
$$
The anti-fixed elements of the associative centre lie in it:
$$
A^{-}\cap Z(A)\subseteq\mathfrak z(\mathfrak g^-).
$$
If $A^{-}$ generates $A$ as an associative algebra, the inclusion is an equality. In general, $A^{-}\cap Z(A)$ is the anti-fixed part of $Z(A)$. For example, for simple $A$ with nontrivial $\sigma$ it is zero when $\sigma$ fixes $Z(A)$ pointwise, and it equals $i\mathbb R e_t$ for $\mathbb B$ with Hermitian conjugation.

*Proof.* The inclusion, the equality under the generation hypothesis and the strictness in the example are proved in [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html), §*The Centre and the Derived Algebra*. The inclusion can be strict even for simple $A$: for $A=M_2(\mathbb R)$ with the transpose, $A^{-}=\mathfrak{so}(2)$ is one-dimensional and abelian, so $\mathfrak z(\mathfrak g^-)=A^{-}$, while $A^{-}\cap Z(A)=\{0\}$; neither simplicity of $A$ nor nontriviality of $\sigma$ forces equality.

**The derived algebra.** The derived algebra is $\mathfrak g^-{}^{(1)}=[A^{-},A^{-}]$, a Lie ideal of $\mathfrak g^-$. It is contained in $A^{-}$ and consists of the commutators. The lower central and derived series of $\mathfrak g^-$ are defined as usual; their termination is the solvability/nilpotency of the material Lie algebra. For $\mathbb H$ the bracket is the cross product on $\mathbb R^3$ and $\mathfrak g^-$ is semisimple; for the matrix algebra $M_n(\mathbb R)$ with transpose the derived algebra of $\mathfrak{so}(n)$ is $\mathfrak{so}(n)$ for $n\ge3$.

**Ideals.** An ideal of $\mathfrak g^-$ is a subspace $\mathfrak i\subseteq A^{-}$ with $[A^{-},\mathfrak i]\subseteq\mathfrak i$. Since $A^{-}$ is not in general an associative subalgebra, an associative two-sided ideal of $A$ contained in $A^{-}$ is a Lie ideal, but not conversely. The classification of the ideals is the classification of the Lie algebra; no general claim is made here.

## Mixed Commutators and the Adjoint Action

By the closure table, $[A^{+},A^{-}]\subseteq A^{+}$ and $[A^{-},A^{-}]\subseteq A^{-}$. Thus for $a\in A^{+}$ and $x\in A^{-}$ the commutator $[a,x]=ax-xa$ lies in $A^{+}$, not in $A^{-}$: the informational sector does not act on $A^{-}$ by commutators. The inner action on $\mathfrak g^-$ is by $A^{-}$ itself:
$$
\operatorname{ad}_x(y)=[x,y],\qquad x,y\in A^{-},
$$
and these are derivations of $\mathfrak g^-$. For $x\in A^{-}$ one also has $[x,A^{+}]\subseteq A^{+}$, so $A^{-}$ acts by commutators on $A^{+}$ as well. In the biquaternion instance $A^{-}\cong\mathfrak u(2)$ acts by inner derivations, and the central $\mathfrak u(1)$ summand acts trivially because it lies in the centre.

## The Killing Form

Assume in this section that $A$ is finite-dimensional, so that $\operatorname{ad}_x$ acts on a finite-dimensional space and the operator trace is defined. The **Killing form** of $\mathfrak g^-$ is
$$
K(x,y)=\operatorname{tr}(\operatorname{ad}_x\circ\operatorname{ad}_y),\qquad x,y\in A^{-}.
$$
It is a symmetric invariant bilinear form: $K([x,y],z)=K(x,[y,z])$ for all $x,y,z\in A^{-}$. Over $k=\mathbb R$, for a semisimple real Lie algebra it is non-degenerate by Cartan's criterion; its signature is an invariant of the real form. No operator trace is available in infinite dimension, and the dimension-free wing uses no Killing form. The Killing form is not one of the two quadratic forms $N$ and $H$ of Material Theory; it is a derived Lie-theoretic form, and the general series does not identify it with $N$ unless an instance has a specific identity.

| material Lie algebra | $\dim$ | structure |
|---|---:|---|
| $\mathbb H$ with conjugation | 3 | $\mathfrak{su}(2)\cong\mathfrak{so}(3)$ |
| $\mathbb H_{\mathrm{spl}}$ with split involution | 3 | $\mathfrak{sl}_2(\mathbb R)\cong\mathfrak{so}(2,1)$ |
| $M_n(\mathbb R)$ with transpose | $n(n-1)/2$ | $\mathfrak{so}(n)$ |
| $M_n(\mathbb C)$ with conjugate transpose | $n^{2}$ | $\mathfrak{u}(n)$ |
| $\mathbb B$ with Hermitian conjugation | 4 | $\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)$ |

## Summary

The material sector $A^{-}$ is a Lie algebra over $k$ (a real Lie algebra when $k=\mathbb R$, or when $\sigma$ is conjugate-linear) for the commutator, called the commutator Lie algebra or material Lie algebra. Its centre is $\{x\in A^{-}:[x,A^{-}]=0\}$, which contains $A^{-}\cap Z(A)$ and equals it when $A^{-}$ generates $A$; its derived algebra is $[A^{-},A^{-}]$; its ideals are the Lie ideals of the bracket. The material sector acts on itself by inner derivations $\operatorname{ad}_x(y)=[x,y]$ and on $A^{+}$ by commutators; mixed commutators satisfy $[A^{+},A^{-}]\subseteq A^{+}$. In finite dimension the Killing form is the invariant bilinear form $K(x,y)=\operatorname{tr}(\operatorname{ad}_x\operatorname{ad}_y)$. The instances are $\mathfrak{su}(2)$, $\mathfrak{sl}_2(\mathbb R)$, $\mathfrak{so}(n)$, $\mathfrak{u}(n)$ and $\mathfrak{u}(2)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathfrak g^-$ | Lie algebra $(A^{-},[\ ,\ ])$ |
| $\operatorname{ad}_x$ | $y\mapsto[x,y]$ |
| $\mathfrak z(\mathfrak g^-)$ | Lie centre |
| $\mathfrak g^-{}^{(1)}$ | derived algebra $[A^{-},A^{-}]$ |
| $K$ | Killing form |

## Further Reading
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The finite-dimensional derivation.

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The decomposition and the bracket closure.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The dimension-free wing.
- [Lie Algebras: A General Introduction](lie-algebras-a-general-introduction.html). Lie algebras, ideals, solvability and semisimplicity.
- [The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html). The adjoint action, its orbits, the weights and the carriers.
