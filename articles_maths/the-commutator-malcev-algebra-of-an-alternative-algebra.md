# __The Commutator Malcev Algebra of an Alternative Algebra__

## Introduction

**The commutator algebra of an alternative algebra is a Malcev algebra, not a Lie algebra in general; the associative case is the Lie case, and the octonion commutator algebra is the standard non-Lie example of dimension seven.** The Jacobi identity is exactly the identity that fails when associativity is weakened to alternativity; the Malcev identity takes its place, and the class of Malcev algebras contains the class of Lie algebras as the associative subcase.

This article defines alternative algebras and Malcev algebras, states the theorem of Malcev, computes the failure of the Jacobi identity in the octonions explicitly, and identifies the scope of the construction: the Lie algebras of material sectors are the associative subcase, and the octonionic commutator algebra is a simple Malcev algebra of dimension seven that is not the Lie algebra of any associative algebra.

The material case is [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html); the alternative and Jordan algebras are [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html) and [Alternative and Jordan Algebras](non-associative-algebras-and-the-property-ladder.html); the octonion route to an octet in physics is the physics-owned [The Gluon: An Octet Outside the Biquaternion Algebra](../articles_physics/the-gluon-an-octet-outside-the-biquaternion-algebra.html).

**Conventions.** An algebra $A$ over a field $k$ of characteristic not two is **alternative** when the associator $(x,y,z)=(xy)z-x(yz)$ satisfies $(x,x,y)=0$ and $(y,x,x)=0$ for all $x,y$ (equivalently $(x,y,z)=-(y,x,z)=-(x,z,y)$). The **commutator algebra** of $A$ is the algebra $(A,[\ ,\ ])$ with $[x,y]=xy-yx$; it is anticommutative. The **Jacobiator** is
$$
J(x,y,z)=[x,[y,z]]+[y,[z,x]]+[z,[x,y]],
$$
and the identity $J(x,y,z)=0$ is the Jacobi identity. A **Malcev algebra** is an anticommutative algebra satisfying the Malcev identity
$$
J(x,y,[x,z])=[J(x,y,z),x].
$$

## The Theorem of Malcev

**Theorem (Malcev).** Let $A$ be an alternative algebra. Then the commutator algebra $(A,[\ ,\ ])$ is a Malcev algebra. If $A$ is associative, then $(A,[\ ,\ ])$ is a Lie algebra.

*Proof.* The anticommutativity is immediate. The Malcev identity is a consequence of alternativity: in an alternative algebra the associator is alternating and satisfies the Moufang identities, and expanding $J(x,y,[x,z])-[J(x,y,z),x]$ in associators and applying the alternating relations of the associator reduces every term to a multiple of $(u,u,v)$ or $(v,u,u)$, which vanish. The full expansion is Malcev's original computation; the only identities used are alternativity and linearity, so the identity holds in every alternative algebra. In the associative case every associator vanishes, and the Jacobiator is a linear combination of associators,
$$
J(x,y,z)=-(x,y,z)+(y,z,x)-(z,x,y)+\cdots,
$$
hence zero; this is the standard proof of the Jacobi identity from associativity.

**Remark (the same theorem in the material case).** Every associative algebra is alternative, so every material Lie algebra $(A^{-},[\ ,\ ])$ is a Lie algebra and the Malcev theorem adds nothing there; the point of the theorem is the nonassociative case, where the commutator algebra is Malcev but not Lie. The theorem is the structural reason the material Lie algebras are Lie: the associativity of $A$ is the hypothesis that turns the Malcev identity into the Jacobi identity.

## The Octonion Commutator Algebra

Let $\mathbb O$ be the octonion algebra over $\mathbb R$ with the standard basis $1,e_1,\dots,e_7$ and the multiplication determined by the Fano-plane triples
$$
(1,2,3),\quad(1,4,5),\quad(1,7,6),\quad(2,4,6),\quad(2,5,7),\quad(3,4,7),\quad(3,6,5),
$$
with $e_ie_j=e_k$, $e_je_k=e_i$ and $e_ke_i=e_j$ for each triple $(i,j,k)$ and the reversed products negative. The commutator algebra $\mathbb O^{-}$ has basis $e_1,\dots,e_7$: the unit $1=e_0$ is central and its commutators vanish, and the bracket of two imaginary units is again imaginary.

**Proposition (the Jacobi identity fails).** With the Fano triples above,
$$
J(e_1,e_2,e_4)=-12\,e_7\neq0.
$$
Hence $\mathbb O^{-}$ is not a Lie algebra.

*Proof.* From the triples $(1,2,3)$ and $(2,4,6)$ one gets $[e_1,e_2]=2e_3$ and $[e_2,e_4]=2e_6$. From $(1,7,6)$ one gets $e_6e_1=e_7$ and $e_1e_6=-e_7$, so $[e_1,e_6]=-2e_7$ and $[e_1,[e_2,e_4]]=2[e_1,e_6]=-4e_7$. From $(1,4,5)$ and $(2,5,7)$ one gets $[e_4,e_1]=-2e_5$, $[e_2,e_5]=2e_7$, so $[e_2,[e_4,e_1]]=-2[e_2,e_5]=-4e_7$. From $(3,4,7)$ and $(3,6,5)$? the triple $(3,4,7)$ gives $e_3e_4=e_7$, $e_4e_3=-e_7$, so $[e_4,e_3]=-2e_7$ and $[e_4,[e_1,e_2]]=2[e_4,e_3]=-4e_7$. The three terms sum to $-12e_7$.

**Remark (the Malcev identity holds).** The algebra $\mathbb O^{-}$ is not Lie but is Malcev, by the theorem of Malcev applied to the alternative algebra $\mathbb O$. The Jacobiator is not zero but is a derivation in each of the appropriate variables in the Malcev sense: $J(x,y,[x,z])=[J(x,y,z),x]$. The seven-dimensional algebra $\mathbb O^{-}$ is simple as a Malcev algebra.

**Remark (the scope of the octonion route).** The octonion commutator algebra has dimension $7$ and is not a Lie algebra; it cannot serve as a Lie algebra of dimension $8$ or as the adjoint representation of a compact Lie group. In the physics corpus the octonion route to an octet is the route by a Malcev algebra, not by a Lie algebra, and the obstruction is the Jacobi identity computed above; the physics discussion of the route and its price is [The Gluon: An Octet Outside the Biquaternion Algebra](../articles_physics/the-gluon-an-octet-outside-the-biquaternion-algebra.html), §*The Octonion Route and the Price of Non-Associativity*. The biquaternion algebra is associative and its material sector is the Lie algebra $\mathbb B_{\Phi}\cong\mathfrak u(2)$; the octonions are alternative but not associative and their commutator sector is Malcev but not Lie.

## Malcev Algebras and Lie Algebras

**Proposition (the classes).** Every Lie algebra is a Malcev algebra. The inclusion is proper: the octonion commutator algebra is Malcev and not Lie. Every alternative algebra has a Malcev commutator algebra, and every associative algebra has a Lie commutator algebra.

*Proof.* For a Lie algebra the bracket is anticommutative and the Jacobiator vanishes, so the Malcev identity reduces to $0=0$. The octonion example gives an anticommutative algebra that is Malcev and not Lie. The last two statements are the theorem of Malcev and the associative case.

**Remark (the question of representability).** Not every Malcev algebra is the commutator algebra of an alternative algebra; the construction from alternative algebras is a source of Malcev algebras, not a classification. In particular the Malcev identity is the algebraic condition that survives the weakening of associativity, and the passage from Lie to Malcev is the passage from the associative to the alternative hypothesis in the algebraic structure of the bracket. The material sector is on the associative side; no Malcev structure arises there.

**Remark (the two halves of the alternative case).** For an alternative algebra $A$ the symmetrised product $\tfrac12(xy+yx)$ is a Jordan algebra, and the commutator is a Malcev algebra; the two structures are the two halves of the identity $xy=\tfrac12(xy+yx)+\tfrac12(xy-yx)$. In the associative case the two halves are the Jordan structure on $A^{+}$ and the Lie structure on $A^{-}$ of [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html); in the alternative case the antisymmetric half is Malcev and the symmetric half is Jordan.

## Summary

An alternative algebra is an algebra whose associator is alternating; its commutator algebra is anticommutative and satisfies the Malcev identity $J(x,y,[x,z])=[J(x,y,z),x]$, by Malcev's theorem. The associative algebras are alternative, so every material Lie algebra is a Lie algebra; the octonions are alternative and nonassociative, and their commutator algebra is a simple Malcev algebra of dimension $7$ that is not a Lie algebra. The failure of the Jacobi identity is explicit: with the standard Fano basis of the octonions, $J(e_1,e_2,e_4)=-12e_7\neq0$. The octonion route to an octet in the physics corpus is a Malcev route, not a Lie one; the biquaternion material sector is on the associative side.

## Summary of Notation

| symbol | meaning |
|---|---|
| $(x,y,z)=(xy)z-x(yz)$ | associator |
| $[x,y]=xy-yx$ | commutator |
| $J(x,y,z)=[x,[y,z]]+[y,[z,x]]+[z,[x,y]]$ | Jacobiator |
| $J(x,y,[x,z])=[J(x,y,z),x]$ | Malcev identity |
| $\mathbb O^{-}$ | commutator algebra of the octonions |
| $e_1,\dots,e_7$ | imaginary octonion basis |

## Further Reading

- [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html). The associative case.
- [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html). The two halves of $xy$ in the associative case.
- [Alternative and Jordan Algebras](non-associative-algebras-and-the-property-ladder.html). Alternative algebras, the associator and the Jordan product.
- [The Gluon: An Octet Outside the Biquaternion Algebra](../articles_physics/the-gluon-an-octet-outside-the-biquaternion-algebra.html). The octonion route and its obstruction.
- [Structure of Lie Algebras](structure-of-lie-algebras.html). The Lie axioms and the Jacobi identity.
