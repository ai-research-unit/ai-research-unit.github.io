# __The Positive Cone of the Informational Sector__

## Introduction

The informational sector $A^{+}$ carries a cone without any further datum: the set $C_+$ of sums of elements $a\sigma(a)$. It is the positive cone of the involutive algebra, and it lies in $A^{+}$. This article is in [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). It defines $C_+$, proves that it is a convex cone, closed under every congruence and every unitary similarity, describes when it is pointed, states the containment of the image of the squaring map of $A^{-}$ in $-C_+$, and lists the cone in the low-dimensional instances. The cone in the common setting, with the forms and the trace, is [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html). The general positive cone of an involutive algebra is [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html); the cone in the biquaternion instance is [The Positive Cone and Its Boundary](the-positive-cone-and-its-boundary.html) of the synthesis series.

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite.

## The Cone and its Elementary Properties

**Definition.** The **positive cone** of $(A,\sigma)$ is
$$
C_+=\Bigl\{\sum_{i=1}^{k}a_i\sigma(a_i):k\ge0,\ a_i\in A\Bigr\}.
$$

**Proposition (location and closure).** Every element of $C_+$ lies in $A^{+}$, and $0,1\in C_+$. The set $C_+$ is closed under addition and under multiplication by non-negative real scalars; it is closed under $C_g$ for every $g\in A^{\times}$ and under $\mathrm{Ad}_u$ for every $u\in U_\sigma$.

*Proof.* For $a\in A$, $\sigma(a\sigma(a))=\sigma(\sigma(a))\sigma(a)=a\sigma(a)$, so $a\sigma(a)\in A^{+}$ and the sum lies in $A^{+}$. The empty sum is $0$, and $1=1\cdot\sigma(1)$ is in $C_+$. Sums and non-negative scalar multiples of sums of such elements are again sums of such elements. For $g\in A^{\times}$,
$$
g\,\bigl(a\sigma(a)\bigr)\,\sigma(g)=(ga)\sigma(ga)\in C_+,
$$
so $C_g(C_+)\subseteq C_+$; the inverse congruence is $C_{g^{-1}}$, so equality holds. The same computation with $g=u$ and $u\sigma(u)=1$ gives $\mathrm{Ad}_u(C_+)=C_+$.

**Proposition (the decomposition of a single product).** Write $a=p+k$ with $p=\tfrac12(a+\sigma a)\in A^{+}$ and $k=\tfrac12(a-\sigma a)\in A^{-}$. Then
$$
a\sigma(a)=(p+k)(p-k)=p^{2}-k^{2}+[k,p],
$$
where $p^{2}\in A^{+}$, $k^{2}\in A^{+}$ and $[k,p]\in A^{+}$. In particular $a\sigma(a)$ is an element of $A^{+}$, and on the two sectors $p\sigma(p)=p^{2}$ and $k\sigma(k)=-k^{2}$.

*Proof.* The expansion is $(p+k)(p-k)=p^{2}-k^{2}+kp-pk=p^{2}-k^{2}+[k,p]$. Since $\sigma$ is an anti-automorphism, $\sigma(p^{2})=p^{2}$, $\sigma(k^{2})=k^{2}$ and $\sigma([k,p])=[k,p]$, so all three terms lie in $A^{+}$. For $p\in A^{+}$, $\sigma(p)=p$ gives $p\sigma(p)=p^{2}$; for $k\in A^{-}$, $\sigma(k)=-k$ gives $k\sigma(k)=-k^{2}$.

**Proposition (the containment of the square of the material sector).** For every $x\in A^{-}$,
$$
x^{2}\in -C_+.
$$
*Proof.* With $a=-x\in A^{-}$ one has $\sigma(a)=-\sigma(x)=x$, so $a\sigma(a)=(-x)x=-x^{2}$, and therefore $x^{2}=-a\sigma(a)\in-C_+$.

**Proposition (the cone and the material sector).** $C_+\cap A^{-}=\{0\}$.

*Proof.* $C_+\subseteq A^{+}$ and $A^{+}\cap A^{-}=\{0\}$.

## Pointedness and the Order

**Definition.** The cone $C_+$ is **pointed** when $C_+\cap(-C_+)=\{0\}$; the algebra $(A,\sigma)$ is **reduced** (for the involution) when $\sum_i a_i\sigma(a_i)=0$ implies $a_i=0$ for every $i$.

**Proposition.** If $(A,\sigma)$ is reduced, then $C_+$ is pointed. When $C_+$ is pointed, the relation
$$
x\le y\quad\Longleftrightarrow\quad y-x\in C_+
$$
is a partial order on $A^{+}$, compatible with addition and with multiplication by non-negative real scalars; it is invariant under every $C_g$ with $g\in A^{\times}$ and under every $\mathrm{Ad}_u$ with $u\in U_\sigma$.

*Proof.* If $c\in C_+\cap(-C_+)$ then $c=\sum a_i\sigma(a_i)$ and $-c=\sum b_j\sigma(b_j)$; adding, $\sum a_i\sigma(a_i)+\sum b_j\sigma(b_j)=0$, and reducedness (applied to the combined list) gives $a_i=0$ and $b_j=0$, so $c=0$. The order axioms are the cone axioms. The invariance follows from $C_g(C_+)\subseteq C_+$ and $\mathrm{Ad}_u(C_+)\subseteq C_+$ applied to $y-x$ and to the inverse maps.

**The split quaternion example.** In $A=M_2(\mathbb R)$ with the symplectic involution, $A^{+}=\mathbb R I$ and $a\sigma(a)=\det(a)I$. Since $\det$ takes negative values (for example $\operatorname{diag}(1,-1)$ has determinant $-1$), the cone is $C_+=\mathbb R I$, which contains the line and is not pointed; the algebra is not reduced for this involution. In the quaternion algebra $C_+=\mathbb R_{\ge0}$, pointed. In the real and complex matrix algebras and in the biquaternion algebra $C_+$ is the cone of positive semidefinite matrices, pointed.

*Proof.* For $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and $\sigma(X)=JX^{\mathsf T}J^{-1}$, a direct multiplication gives $\sigma\begin{pmatrix}a&b\\c&d\end{pmatrix}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$. The fixed matrices therefore satisfy $b=c=0$ and $a=d$, so $A^{+}=\mathbb R I$. For any $X$, $X\sigma(X)=\det(X)I$; since $\det\operatorname{diag}(t,1)=t$ for every $t\in\mathbb R$, the sums of such products fill $\mathbb R I$. It contains $I$ and $-I$, hence is not pointed. Also $E_{11}\ne0$ satisfies $E_{11}\sigma(E_{11})=0$, so the algebra is not reduced.

**The Jordan structure and the trace.** With the symmetrised product $x\bullet y=\tfrac12(xy+yx)$ the sector $A^{+}$ is a Jordan algebra, and $C_+$ is generated by squares in $A^{+}$: for $a\in A^{+}$ one has $a^{2}=a\sigma(a)\in C_+$, and in a finite-dimensional semisimple complex $*$-algebra conversely every element of $C_+$ is $a^{2}$ with $a\in A^{+}$. A state is a linear functional positive on $C_+$ and equal to $1$ on $1$; for a faithful trace $\tau$ it is $a\mapsto\tau(\rho a)$ with $\rho\in C_+$ and $\tau(\rho)=1$. The cone alone is not a state space and carries no trace-one condition.

*Proof.* The symmetrised product maps $A^{+}\times A^{+}$ into $A^{+}$ by the closure table of [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html); commutativity is immediate and the Jordan identity is the expansion of associativity in $A$. For $a\in A^{+}$ one has $a\sigma(a)=a^{2}$ because $\sigma(a)=a$, so $a^{2}\in C_+$. In a finite-dimensional semisimple complex $*$-algebra $C_+$ is the positive semidefinite cone in each matrix block, and a positive semidefinite matrix is the square of its positive semidefinite square root, which is self-adjoint; this is the case $C_+=\{a^{2}:a\in A^{+}\}$ of [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). For the states, a positive linear functional on $A^{+}$ normalised at $1$ is represented by $\rho\in C_+$ with $\tau(\rho)=1$ when $\tau$ is the faithful matrix trace, as in [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html).

## The Cone in the Instances

**Quaternions.** $A=\mathbb H$, $\sigma$ quaternion conjugation, $A^{+}=\mathbb R$. For $a\in\mathbb H$, $a\sigma(a)=|a|^{2}\in\mathbb R_{\ge0}$, and every non-negative real is obtained with $a$ real; so $C_+=\mathbb R_{\ge0}$, pointed. The order on $A^{+}=\mathbb R$ is the usual order.

**Split quaternions.** $A=M_2(\mathbb R)$ with the symplectic involution, $A^{+}=\mathbb R I$. Since $a\sigma(a)=\det(a)I$ and $\det$ takes every real value, $C_+=\mathbb R I$, not pointed.

**Matrix algebras.** For $A=M_n(\mathbb C)$ with the conjugate transpose, $a\sigma(a)=aa^{*}$ and $C_+$ is the cone of positive semidefinite Hermitian matrices; it is pointed because $aa^{*}=0$ implies $a=0$ (the trace of $aa^{*}$ is the squared Hilbert–Schmidt norm). For $A=M_n(\mathbb R)$ with the transpose the cone is the cone of positive semidefinite symmetric matrices, likewise pointed.

**Biquaternion.** $A=\mathbb B$, $\sigma={}^{*}$, $A^{+}=\mathbb B_\Psi=\{q_te_t+i\vec q'\}$. In the coordinates $(q_t,\vec q')$,
$$
C_+=\{q_te_t+i\vec q':\ q_t\ge|\vec q'|\},
$$
the Lorentz cone in $\mathbb B_\Psi$; it is pointed because $\tilde Q\tilde Q^{*}=0$ implies $\tilde Q=0$, and it is the image of the positive semidefinite cone of $M_2(\mathbb C)$ under the matrix representation. The squaring map of $\mathbb B_\Phi$ has image in $-C_+$, and in fact its image is $-C_+$ as recorded in [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html) of the instance series. The positive cone is not a state space and carries no trace-one condition; the normalised positive elements belong to the informational instance series and to the physics corpus.

*Proof.* Under $\mathbb B\cong M_2(\mathbb C)$ the sector $\mathbb B_\Psi$ is $\mathrm{Herm}_2(\mathbb C)$. In the coordinates $(q_t,\vec q')$ a Hermitian matrix has the form
$$
\begin{pmatrix}q_t+q'_z&q'_x-iq'_y\\ q'_x+iq'_y&q_t-q'_z\end{pmatrix},
$$
whose trace is $2q_t$ and whose determinant is $q_t^{2}-|\vec q'|^{2}$. A $2\times2$ Hermitian matrix is positive semidefinite exactly when its trace and determinant are non-negative, that is when $q_t\ge0$ and $q_t^{2}\ge|\vec q'|^{2}$, equivalently $q_t\ge|\vec q'|$. This is the Lorentz cone; it is pointed because a Hermitian matrix $Q$ with $Q$ and $-Q$ positive semidefinite has all eigenvalues zero, and $QQ^{*}=Q^{2}=0$ implies $Q=0$.

## Summary

The positive cone is $C_+=\{\sum a_i\sigma(a_i)\}$, contained in $A^{+}$, containing $0$ and $1$, closed under addition, non-negative scaling, every congruence and every unitary similarity. Each product decomposes as $p^{2}-k^{2}+[k,p]$ with $p\in A^{+}$ and $k\in A^{-}$, and $x^{2}\in-C_+$ for every $x\in A^{-}$. If the involution is reduced, the cone is pointed, and then it defines a partial order on $A^{+}$. The symmetrised product makes $A^{+}$ a Jordan algebra, and $C_+$ is generated by its squares; in the finite-dimensional semisimple complex case $C_+=\{a^{2}:a\in A^{+}\}$, and the states are the functionals positive on $C_+$ and normalised at $1$. It is the Lorentz cone in $\mathbb B_\Psi$, the non-negative reals in $\mathbb H$, the line $\mathbb R I$ in the split quaternions, and the positive semidefinite cone in the matrix algebras.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $C_+$ | positive cone $\{\sum a\sigma(a)\}$ |
| $p,k$ | informational and material parts of $a=\tfrac12(a+\sigma a)+\tfrac12(a-\sigma a)$ |
| $x\le y$ | $y-x\in C_+$ when $C_+$ is pointed |
| reduced | $\sum a_i\sigma(a_i)=0\Rightarrow a_i=0$ |

## Further Reading

- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). The cone in the complex involutive setting and its order.
- [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The Jordan structure on $A^{+}$.
- [The Positive Cone and Its Boundary](the-positive-cone-and-its-boundary.html). The cone in the biquaternion instance.
- [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html). The containment $S(A^{-})\subseteq-C_+$.
- [The Two Sectors of the Quaternion and Split-Quaternion Algebras](the-two-sectors-of-the-quaternion-and-split-quaternion-algebras.html). Pointed and non-pointed instances.
- [The Two Sectors of the Matrix Algebras](the-two-sectors-of-the-matrix-algebras.html). The positive semidefinite cone.
