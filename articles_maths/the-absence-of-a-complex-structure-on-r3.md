# __The Absence of a Complex Structure on $\mathbb{R}^{3}$__

## Introduction

A complex structure on a real vector space $V$ is an endomorphism $J$ with $J^{2}=-I$. Such a $J$ makes $V$ a complex vector space and forces $\dim_{\mathbb{R}}V$ to be even. In particular $\mathbb{R}^{3}$ carries **no** complex structure. This article states and proves the obstruction, gives the two standard proofs (determinant and real eigenvalue) and records the positive companion: $\mathbb{R}^{2}$ and $\mathbb{R}^{4}$ do carry complex structures. The space is *The n-Dimensional Real Vector Space* at $n=3$; the complex structures of the even neighbours are *The Complex Structures on $\mathbb{R}^{2}$* and *The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple*.

## The Obstruction

**Definition.** A **complex structure** on the real vector space $V$ is a linear map $J:V\to V$ with $J^{2}=-I$.

**Proposition (the complex dimension).** If $V$ admits a complex structure $J$, then $V$ is a complex vector space of dimension $\tfrac12\dim_{\mathbb{R}}V$. Hence $\dim_{\mathbb{R}}V$ is even.

*Proof.* Define $(a+bi)\cdot v=av+bJv$ for $a+bi\in\mathbb{C}$ and $v\in V$; the vector space axioms follow from $J^{2}=-I$. Multiplication by $i$ is $J$, an invertible real map; a complex basis $v_1,\dots,v_m$ is a real basis $v_1,Jv_1,\dots,v_m,Jv_m$ of $V$, so $\dim_{\mathbb{R}}V=2m$.

**Theorem.** $\mathbb{R}^{3}$ admits no complex structure.

*Proof (the determinant).* Suppose $J\in\operatorname{End}(\mathbb{R}^{3})$ with $J^{2}=-I$. Taking determinants of $J^{2}=-I_{3}$ gives $(\det J)^{2}=\det(-I_{3})=(-1)^{3}=-1$, impossible in $\mathbb{R}$ since $(\det J)^{2}\ge0$.

*Proof (the real eigenvalue).* The characteristic polynomial of $J$ has degree $3$, odd, with real coefficients, so it has a real root $\lambda$: there is $v\neq0$ with $Jv=\lambda v$. Then $J^{2}v=\lambda^{2}v$, but $J^{2}v=-v$, so $\lambda^{2}=-1$, impossible over $\mathbb{R}$.

**Remark (the odd-dimensional obstruction).** The same argument shows: every real endomorphism of an odd-dimensional real vector space has a real eigenvalue, and the corresponding eigenspace is invariant; in particular no odd-dimensional real vector space admits a complex structure. More generally, a real vector space of dimension $n$ admits a complex structure if and only if $n$ is even.

## The Even-Dimensional Existence

**The existence.** If $n=2m$ is even, the block-diagonal matrix
$$
J_0\oplus\dots\oplus J_0=\operatorname{diag}\bigl(\begin{pmatrix}0&-1\\1&0\end{pmatrix},\dots,\begin{pmatrix}0&-1\\1&0\end{pmatrix}\bigr)
$$
satisfies $J^{2}=-I$: $\mathbb{R}^{2m}$ admits a complex structure.

**$\mathbb{R}^{2}$.** The complex structures form the single orbit $\mathrm{GL}_2(\mathbb{R})/\mathrm{GL}_1(\mathbb{C})$, of dimension $2$ and two components, each a complex line (*The Complex Structures on $\mathbb{R}^{2}$*).

**$\mathbb{R}^{4}$.** The complex structures form the orbit $\mathrm{GL}_4(\mathbb{R})/\mathrm{GL}_2(\mathbb{C})$, of dimension $8$ and two components; a pair of anticommuting complex structures gives a quaternionic structure (*The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple*).

## Consequences for $\mathbb{R}^{3}$

**No complex coordinates.** $\mathbb{R}^{3}$ cannot be written as $\mathbb{C}^{m}$: $\mathbb{C}^{m}$ has real dimension $2m$ and $2m\neq3$. The complex spaces near the R categories are $\mathbb{C}^{1}$ (real dimension $2$, the plane), $\mathbb{C}^{2}$ (real dimension $4$) and $\mathbb{C}^{4}$ (real dimension $8$, *The Space $\mathbb{C}^{4}$*), and the complexification of $\mathbb{R}^{3}$ is $\mathbb{C}^{3}$, of real dimension $6$ (*Extension of Scalars*).

**No invariant splitting.** An odd-dimensional real space has no $J$-invariant splitting into two equal halves: the only decompositions $\mathbb{R}^{3}=U\oplus U'$ that could be swapped by a $J$ would have $\dim U=\dim U'=\tfrac32$, impossible.

**The linear operators.** The endomorphism algebra $\operatorname{End}(\mathbb{R}^{3})\cong M_3(\mathbb{R})$ contains matrices with complex eigenvalues $\pm i$ only in pairs, in a two-dimensional invariant block, and a real eigenvalue in the remaining one-dimensional block: an example is the rotation by $\pi/2$ about an axis, whose matrix has eigenvalues $1,i,-i$. The operator $J$ that would be purely $i,-i$ on the whole space does not exist.

**The spheres and the odd dimension.** An almost complex structure on a manifold is a complex structure on each tangent space, so the dimension must be even. Hence $S^{2}$ (dimension $2$) carries one, given by its area form and the identification $S^{2}\cong\mathbb{CP}^{1}$ (*The Unit Sphere $S^{2}$*), and $S^{3}$ (dimension $3$) carries none (*The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*).

**Summary.** A complex structure on a real vector space forces the real dimension to be even and makes the space a complex vector space of half the dimension; $\mathbb{R}^{3}$ admits none, by $(\det J)^{2}=-1$ or by the real eigenvalue of an odd-degree real polynomial; $\mathbb{R}^{2}$ and $\mathbb{R}^{4}$ do admit them, and the complexification of $\mathbb{R}^{3}$ is $\mathbb{C}^{3}$ of real dimension $6$.
