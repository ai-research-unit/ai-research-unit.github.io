# __The Endomorphisms of $\mathbb{R}^{4}$ and Their Canonical Forms__

## Introduction

The endomorphisms of $\mathbb{R}^{4}$ are the $4\times4$ real matrices ($16$-dimensional). The characteristic polynomial has degree $4$: its real roots give invariant lines and its non-real pairs give invariant planes with a rotation-dilation block; there is no real eigenvalue in general. The antisymmetric endomorphisms form $\mathfrak{so}(4)$ of dimension $6$. This article treats the spectrum, the invariant subspaces, the canonical forms, the antisymmetric maps and the groups. The space is *The n-Dimensional Real Vector Space* at $n=4$; the general theory is *Endomorphisms of a Linear Space*; the groups are *Matrix Groups and Classical Groups*.

## The Endomorphisms and the Characteristic Polynomial

**The correspondence.** $\operatorname{End}(\mathbb{R}^{4})=M_{4}(\mathbb{R})$ of dimension $16$; $\mathrm{GL}_{4}(\mathbb{R})$ is open dense, with two components given by the sign of the determinant; $\mathrm{SL}_{4}(\mathbb{R})$ is connected of dimension $15$.

**The characteristic polynomial.** $\chi_{A}(t)=\det(tI-A)=t^{4}-(\operatorname{tr}A)t^{3}+c_{2}t^{2}-c_{3}t+\det A$; it has $0$, $2$ or $4$ real roots (counted with multiplicity), the remaining ones in conjugate pairs. A real root gives a real eigenline; a conjugate pair gives an invariant plane, on which $A$ is a rotation-dilation block.

**The minimal polynomial.** The minimal polynomial divides $\chi_{A}$; the canonical form is encoded by the elementary divisors $(t-\lambda)^{k}$ and $(t^{2}-2at+(a^{2}+b^{2}))^{k}$.

## The Invariant Lines and Planes and the Canonical Forms

**Four real eigenvalues.** If $\chi_{A}$ has four real roots, $A$ is similar to a direct sum of the scalar blocks $\lambda$ and the Jordan blocks $J_{k}(\lambda)$, $k\le4$.

**Two real roots and a conjugate pair.** A real pair $\lambda,\mu$ and a conjugate pair $a\pm bi$ give a decomposition into two real lines and an invariant plane; the plane carries the rotation-dilation block $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ ($b>0$), and
$$
A=\operatorname{diag}\bigl(\lambda,\mu,\begin{pmatrix}a&-b\\ b&a\end{pmatrix}\bigr)
$$
up to the Jordan blocks at the real eigenvalues.

**Two conjugate pairs.** If $\chi_{A}$ has no real root, the space splits into two invariant planes (if the pairs are distinct), each with a rotation-dilation block; if the pairs coincide, there are the possibilities of two rotation-dilation blocks with the same $a,b$ or a single indecomposable $4\times4$ block mixing them.

**The canonical forms.** Every $4\times4$ real matrix is similar to a direct sum of: the scalar blocks $\lambda$; the Jordan blocks $J_{k}(\lambda)$ ($k\le4$); the rotation-dilation blocks $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ ($b>0$); and the mixed blocks on a conjugate pair. The blocks are unique up to order.

## The Antisymmetric Endomorphisms and the Groups

**The antisymmetric matrices.** $\mathfrak{so}(4)=\{X\in M_{4}(\mathbb{R}):X^{T}=-X\}$ is $6$-dimensional, the same dimension as $\Lambda^{2}(\mathbb{R}^{4})^{*}$; the identification with the $2$-forms uses the Euclidean metric and gives the decomposition $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ through the self-dual and anti-self-dual halves (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*). The Killing form is $B(X,Y)=2\operatorname{tr}(XY)$, nondegenerate.

**The eigenvalues of an antisymmetric map.** A real antisymmetric matrix has purely imaginary eigenvalues, in pairs $\pm i\alpha$; the kernel is the fixed space of the corresponding rotation. The rotations of $\mathbb{R}^{4}$ are the elements of $\mathrm{SO}(4)$, which factor as a pair of rotations in the two self-dual and anti-self-dual $3$-spaces; a rotation is isoclinic when the two angles are equal (*The Euclidean Metric on $\mathbb{R}^{4}$*).

**The classical groups at $n=4$.** $\mathrm{GL}_{4}(\mathbb{R})$ (open, two components), $\mathrm{SL}_{4}(\mathbb{R})$ (connected, dimension $15$), $\mathrm{O}(4)$ and $\mathrm{SO}(4)$ (dimension $6$), $\mathrm{O}(3,1)$ and $\mathrm{SO}(3,1)$ (dimension $6$), $\mathrm{O}(2,2)$ (*Matrix Groups and Classical Groups*).

**Summary.** $\operatorname{End}(\mathbb{R}^{4})=M_{4}(\mathbb{R})$ has dimension $16$; the characteristic polynomial of degree $4$ has $0$, $2$ or $4$ real roots; a real root gives an invariant line, a conjugate pair an invariant plane with a rotation-dilation block; the canonical forms are the direct sums of scalar blocks, Jordan blocks, rotation-dilation blocks and their mixed blocks; the antisymmetric endomorphisms form $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ of dimension $6$, with purely imaginary eigenvalues and the rotations of $\mathrm{SO}(4)$.
