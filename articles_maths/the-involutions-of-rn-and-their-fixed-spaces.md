# __The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces__

## Introduction

An involution of $\mathbb{R}^{n}$ is an endomorphism $A$ with $A^{2}=I$. It splits the space into the fixed subspace and the negated subspace, and it is classified by the two dimensions. This article treats the splitting, the classification by the pair $(\dim V_+,\dim V_-)$, the space of involutions of a given type, the orthogonal involutions and the cases $n=2,3,4$. The space itself is *The n-Dimensional Real Vector Space*; the subspaces are *The Subspaces of $\mathbb{R}^{n}$*; the forms are *Bilinear Forms*; the complex structures $J^{2}=-I$ are the companion article *The Complex Structures on $\mathbb{R}^{2}$* and its four-dimensional counterpart.

## The Splitting of an Involution

**Definition.** An endomorphism $A\in\operatorname{End}(\mathbb{R}^{n})$ is an **involution** if $A^{2}=I$. It is then invertible with $A^{-1}=A$, and its minimal polynomial divides $x^{2}-1=(x-1)(x+1)$.

**The eigenspaces.** Put $V_+=\ker(A-I)$ and $V_-=\ker(A+I)$; these are the $+1$ and $-1$ eigenspaces. For $x\in\mathbb{R}^{n}$,
$$
x=\tfrac12(x+Ax)+\tfrac12(x-Ax),\qquad \tfrac12(x+Ax)\in V_+,\quad \tfrac12(x-Ax)\in V_-,
$$
so $\mathbb{R}^{n}=V_+\oplus V_-$ and the decomposition is unique. The fixed space of $A$ is $V_+$, and $V_-$ is the space on which $A$ acts as $-I$.

**The projection.** The map $P=\tfrac12(I+A)$ is the projection onto $V_+$ along $V_-$: it satisfies $P^{2}=P$, $\operatorname{im}P=V_+$, $\ker P=V_-$, and $A=2P-I$. The involutions are in bijection with the idempotents $P$ of $\operatorname{End}(\mathbb{R}^{n})$, and an involution is recovered from the ordered pair of complementary subspaces $(V_+,V_-)$.

**The type.** The **type** of $A$ is the pair $(k,n-k)$ with $k=\dim V_+$. The type determines the rank of $I+A$, which is $k$, and the trace, $\operatorname{tr}A=\dim V_+-\dim V_-=2k-n$. An involution is determined by its fixed space and its negated space, and by neither alone: two involutions with the same $+1$ eigenspace may differ in the choice of the complement.

## Classification and the Space of Involutions

**Theorem (classification).** Two involutions $A,B\in\operatorname{End}(\mathbb{R}^{n})$ are conjugate under $\mathrm{GL}_n(\mathbb{R})$ if and only if they have the same type: there is $P\in\mathrm{GL}_n(\mathbb{R})$ with $PAP^{-1}=B$ exactly when $\dim\ker(A-I)=\dim\ker(B-I)$.

*Proof.* Conjugate maps have conjugate eigenspaces, so the type is invariant. Conversely, for $A$ of type $(k,n-k)$ choose bases of $V_+$ and $V_-$; the union is a basis of $\mathbb{R}^{n}$ in which $A$ is $\operatorname{diag}(I_k,-I_{n-k})$. Two involutions of the same type are therefore both conjugate to this diagonal one.

**The space of involutions of type $(k,n-k)$.** The involutions of type $(k,n-k)$ correspond to the ordered pairs $(V_+,V_-)$ of complementary subspaces of dimensions $k$ and $n-k$. Forgetting $V_-$ maps this set onto $\operatorname{Gr}(k,n)$ with fibre the set of complements of $V_+$, an open dense subset of $\operatorname{Gr}(n-k,n)$ of dimension $k(n-k)$; the total space is the homogeneous space
$$
\mathrm{GL}_n(\mathbb{R})\big/\bigl(\mathrm{GL}_k(\mathbb{R})\times\mathrm{GL}_{n-k}(\mathbb{R})\bigr),
$$
of dimension $2k(n-k)$, and it is connected exactly when $k(n-k)>0$. In particular the only fixed-point-free involution is $-I$, and the only involution with $k=n$ is $I$.

**The orthogonal involutions.** Fix the Euclidean form. An involution with $A^{\mathsf T}=A$ is **orthogonal**, and then $V_-=V_+^{\perp}$ because $A(x)\cdot y=x\cdot A(y)$ gives $V_+\perp V_-$. The orthogonal involutions of type $(k,n-k)$ are therefore parametrised by the single subspace $V_+$, hence by $\operatorname{Gr}(k,n)$; the formula is $A=I-2P_{V_-}=2P_{V_+}-I$, with $P_{V_\pm}$ the orthogonal projections onto $V_\pm$. In the orthogonal group, an orthogonal involution is a reflection when $\dim V_-=1$, a rotation by $\pi$ in the plane $V_-$ when $\dim V_-=2$, and $-I$ when $V_-=\mathbb{R}^{n}$.

## The Low-Dimensional Cases

**$n=2$.** The types are $(2,0)$: the identity $I$, fixed space the plane; $(0,2)$: the negation $-I$, no fixed vector; $(1,1)$: fixed space a line, negated space a complementary line. The orthogonal involutions of type $(1,1)$ are the reflections in a line, $\det=-1$; the general type-$(1,1)$ involution fixes a line and is $-1$ on a complementary (not necessarily orthogonal) line, and the choice of the complementary line makes the set a 2-dimensional space of pairs of distinct lines.

**$n=3$.** The types are $(3,0)$ ($I$), $(0,3)$ ($-I$), $(2,1)$ (fixed plane, negated line), $(1,2)$ (fixed line, negated plane). The orthogonal involution of type $(2,1)$ is the reflection in a plane, $\det=-1$; the orthogonal involution of type $(1,2)$ is the rotation by $\pi$ about a fixed axis, $\det=+1$.

**$n=4$.** The types are $(4,0)$ ($I$), $(0,4)$ ($-I$), $(3,1)$ (fixed hyperplane; the hyperplane reflection, $\det=-1$), $(1,3)$ (fixed line, negated hyperplane; rotation by $\pi$ about the line), $(2,2)$ (two complementary planes, $+1$ on one and $-1$ on the other). The orthogonal ones are parametrised by $\operatorname{Gr}(k,4)$: $\operatorname{Gr}(1,4)=\mathbb{RP}^{3}$ for $(3,1)$, $\operatorname{Gr}(3,4)=\mathbb{RP}^{3}$ for $(1,3)$, and $\operatorname{Gr}(2,4)$ for $(2,2)$. The elements of order two in $\mathrm{O}(4)$ are the orthogonal involutions; in $\mathrm{SO}(4)$ they are $\operatorname{diag}(I,-I)$ on orthogonal 2-planes, the rotations by $\pi$ in a plane, together with $-I$.

**The complex companion.** The equation $J^{2}=-I$ replaces the polynomial $x^{2}-1$ by $x^{2}+1$, which has no real root; a solution makes $\mathbb{R}^{n}$ a complex vector space and exists only for even $n$ (*The Complex Structures on $\mathbb{R}^{2}$*, *The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple*, *The Absence of a Complex Structure on $\mathbb{R}^{3}$*).

## The Involutions and the Other Structures

**The involution and the form.** Relative to a symmetric bilinear form $G$ of inertia $(p,q)$ on $\mathbb{R}^{n}$, a **$G$-orthogonal involution** satisfies $A^{\mathsf T}GA=G$; it splits the form as the orthogonal sum of its restrictions to $V_+$ and $V_-$, of inertias $(p_+,q_+)$ and $(p_-,q_-)$ with $p=p_++p_-$, $q=q_++q_-$. The classification of the orthogonal involutions is then by the two pairs of dimensions, and is the involutive part of the classification of the classical groups (*Bilinear Forms*, *Matrix Groups and Classical Groups*).

**The involution and the determinant.** For an involution, $\det A=(-1)^{\dim V_-}$: each $-1$ on $V_-$ contributes a factor $-1$. Thus $\det A=+1$ exactly when $\dim V_-$ is even.

**The involution and the trace.** $\operatorname{tr}A=\dim V_+-\dim V_-=2\dim V_+-n$; the trace determines the type and the type determines the trace.

**Summary.** An involution is an endomorphism with $A^{2}=I$; it gives a splitting $\mathbb{R}^{n}=V_+\oplus V_-$ of eigenspaces, is classified by $(\dim V_+,\dim V_-)$ under $\mathrm{GL}_n(\mathbb{R})$, is parametrised by complementary pairs $(V_+,V_-)$ of subspaces, and, when orthogonal for the Euclidean form, by the single Grassmannian $\operatorname{Gr}(k,n)$. The cases $n=2,3,4$ have $3,4,5$ types.
