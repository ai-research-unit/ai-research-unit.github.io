# __The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple__

## Introduction

A complex structure on $\mathbb{R}^{4}$ is an endomorphism $J$ with $J^{2}=-I$; the set of such $J$ is a union of two orbits under $\mathrm{GL}_4(\mathbb{R})$. Two anticommuting complex structures $J,K$ determine the third $JK$, and the triple $\{I,J,K,JK\}$ is a **quaternionic structure**: a representation of the quaternions on $\mathbb{R}^{4}$. This article treats the set of complex structures, the quaternionic triple, the quaternionic structure on the space and the identification with $\mathbb{H}$ as a vector space only, citing *Quaternions* for the algebra product. The space is *The n-Dimensional Real Vector Space* at $n=4$; the even-dimensional companion is *The Complex Structures on $\mathbb{R}^{2}$*; the odd-dimensional obstruction is *The Absence of a Complex Structure on $\mathbb{R}^{3}$*.

## The Complex Structures on $\mathbb{R}^{4}$

**Definition.** A **complex structure** on $\mathbb{R}^{4}$ is $J\in\operatorname{End}(\mathbb{R}^{4})$ with $J^{2}=-I$. Such a $J$ makes $\mathbb{R}^{4}$ a complex vector space $\mathbb{C}^{2}$ (of complex dimension $2$), with $(a+bi)\cdot v=av+bJv$.

**The set.** Let $\mathcal{J}_{4}=\{J\in\operatorname{End}(\mathbb{R}^{4}):J^{2}=-I\}$. The group $\mathrm{GL}_4(\mathbb{R})$ acts by conjugation $J\mapsto PJP^{-1}$. The centraliser of $J$ is $\mathrm{GL}_2(\mathbb{C})$ (the complex-linear maps for the complex structure $J$), of dimension $8$; the orbit of $J$ is $\mathrm{GL}_4(\mathbb{R})/\mathrm{GL}_2(\mathbb{C})$, of real dimension $16-8=8$. A complex structure $J$ defines an orientation of $\mathbb{R}^{4}$, the class of a real basis $(v_1,Jv_1,v_2,Jv_2)$; accordingly $\mathcal{J}_{4}$ has **two** $\mathrm{GL}_4(\mathbb{R})$-orbits, each of dimension $8$, the two orientations.

**The orbit theorem.** The group $\mathrm{GL}_4(\mathbb{R})$ acts transitively on each orbit; the two orbits are the complex structures of the two orientations, and an element of $\mathrm{GL}_4(\mathbb{R})$ of negative determinant exchanges them. Thus $\mathcal{J}_{4}\cong\mathrm{GL}_4(\mathbb{R})/\mathrm{GL}_2(\mathbb{C})\times\{\pm1\}$ as a set.

**The relation to $\mathbb{C}^{2}$.** A complex structure $J$ on $\mathbb{R}^{4}$ is the same as a complex vector space structure on $\mathbb{R}^{4}$; the pair $(\mathbb{R}^{4},J)$ is $\mathbb{C}^{2}$ of complex dimension $2$. The space $\mathcal{J}_{4}$ is the space of identifications of $\mathbb{R}^{4}$ with $\mathbb{C}^{2}$ modulo $\mathrm{GL}_2(\mathbb{C})$.

**The complexification.** The complexification of the real space is $\mathbb{C}^{4}$, and the complex structures on $\mathbb{R}^{4}$ are the complex structures on $\mathbb{C}^{4}$ compatible with the real form; the complex space is *The Space $\mathbb{C}^{4}$*.

## The Quaternionic Triple

**Definition.** A **quaternionic structure** on $\mathbb{R}^{4}$ is a pair $(J,K)$ of endomorphisms with
$$
J^{2}=K^{2}=-I,\qquad JK=-KJ,
$$
together with the third $JK$, which satisfies $(JK)^{2}=-I$ and anticommutes with $J$ and $K$; equivalently, it is a representation of the algebra of the quaternions on $\mathbb{R}^{4}$.

**The basis $I,J,K$.** Writing $I$ for the identity operator, the four operators
$$
I,\ J,\ K,\ JK
$$
satisfy the **quaternion relations**
$$
I^{2}=I,\qquad J^{2}=K^{2}=(JK)^{2}=-I,\qquad JK=-KJ,
$$
and the algebra they span is isomorphic to the quaternions $\mathbb{H}$: the map $a+bi+cj+dk\mapsto aI+bJ+cK+dJK$ is an isomorphism of $\mathbb{R}$-algebras onto its image. The algebra $\mathbb{H}$ is cited to *Quaternions*, and no product is developed here.

**The triple.** The three complex structures $J,K,JK$ are pairwise anticommuting and each squares to $-I$; they are the **quaternionic triple** of the structure. The quaternionic structure is the representation of $\mathbb{H}$ on $\mathbb{R}^{4}$ by left multiplication, equivalently the identification $\mathbb{R}^{4}\cong\mathbb{H}$ as a left $\mathbb{H}$-module.

**The signs and the choice.** The quaternionic triples on $\mathbb{R}^{4}$ are the images of orthonormal frames in $\mathbb{R}^{3}=\operatorname{Im}\mathbb{H}$: a unit imaginary quaternion $u$ gives the complex structure $L_u$ (left multiplication), and a triple is $(J,K,JK)=(L_i,L_j,L_k)$ up to rotation; the group $\mathrm{SO}(3)$ acts on the triples by conjugation, and the set of triples is $\mathrm{SO}(3)$-homogeneous.

## The Identification with $\mathbb{H}$ as a Space

**The space identification.** Choose $J$ and a $\mathbb{C}$-basis $(v_1,v_2)$ of $(\mathbb{R}^{4},J)$; identify $v_1\leftrightarrow 1$, $v_2\leftrightarrow j$, $Jv_1\leftrightarrow i$, $Jv_2\leftrightarrow k$. Then $\mathbb{R}^{4}$ is identified with $\mathbb{H}$ as a real vector space, and $J$ is the left multiplication by $i$. The choice of a quaternionic structure is the same as an identification $\mathbb{R}^{4}\cong\mathbb{H}$ as an $\mathbb{H}$-module, modulo the automorphisms.

**The product is cited, not used.** The identification with $\mathbb{H}$ gives the multiplication of quaternions on $\mathbb{R}^{4}$, the associative unital algebra structure; it is cited to *Quaternions* and to *The Quaternion and Split-Quaternion Structures on $\mathbb{R}^{4}$* and is **not** part of the space. What the space uses is the linear algebra: the complex structures, the quaternionic triple and the module structure.

**The space $\mathbb{R}^{4}$ is not $\mathbb{H}$.** As a real vector space $\mathbb{R}^{4}$ carries many quaternionic structures (the group $\mathrm{SO}(3)$ of triples, and the $\mathrm{GL}_4(\mathbb{R})$-orbit); the quaternions $\mathbb{H}$ are one particular choice of product, not a structure of the vector space.

## The Geometry

**The Euclidean metric.** With the Euclidean form on $\mathbb{R}^{4}$ and a quaternionic structure $(I,J,K)$, the operators $J,K,JK$ are orthogonal, so the triple is an orthonormal frame of the Lie algebra $\mathfrak{so}(4)$: $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ with the two factors spanned by the self-dual and anti-self-dual complex structures (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*). The set of orthogonal complex structures of unit norm is the union of two spheres $S^{2}$, the two halves $\Lambda^{2}_{\pm}$.

**The hyperkähler structure.** A quaternionic structure $(I,J,K)$ together with a metric for which the three are orthogonal and parallel is a **hyperkähler structure**; on $\mathbb{R}^{4}$ the Euclidean metric is flat and hyperkähler. The holonomy is contained in $\mathrm{Sp}(1)$, the compact group of the quaternionic structure; the complex structures give the three Kähler forms of the hyperkähler structure.

**Summary.** $\mathcal{J}_{4}=\{J:J^{2}=-I\}$ is the space $\mathrm{GL}_4(\mathbb{R})/\mathrm{GL}_2(\mathbb{C})$ of real dimension $8$ with two components (the two orientations); a pair of anticommuting complex structures gives the quaternionic triple $\{I,J,K,JK\}$ satisfying the quaternion relations, hence a representation of $\mathbb{H}$ on $\mathbb{R}^{4}$ and an identification of $\mathbb{R}^{4}$ with $\mathbb{H}$ as a vector space; the product is cited to *Quaternions* and not developed; with the Euclidean metric the triple spans the two $\mathfrak{so}(3)$'s of $\mathfrak{so}(4)$.
