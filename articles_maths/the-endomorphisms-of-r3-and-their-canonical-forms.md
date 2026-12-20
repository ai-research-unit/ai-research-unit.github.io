# __The Endomorphisms of $\mathbb{R}^{3}$ and Their Canonical Forms__

## Introduction

The endomorphisms of $\mathbb{R}^{3}$ are the $3\times3$ real matrices ($9$-dimensional). Every such matrix has a real eigenvalue (the characteristic polynomial has odd degree), hence an invariant line; the real canonical forms are a diagonal part, Jordan blocks, and a rotation-dilation block on a plane. The antisymmetric endomorphisms are identified with the vectors of $\mathbb{R}^{3}$ through the cross product. This article treats the spectrum, the invariant lines and planes, the canonical forms, the antisymmetric maps and the groups. The space is *The n-Dimensional Real Vector Space* at $n=3$; the general theory is *Endomorphisms of a Linear Space*; the antisymmetric maps are *The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*.

## The Endomorphisms and the Characteristic Polynomial

**The correspondence.** $\operatorname{End}(\mathbb{R}^{3})=M_{3}(\mathbb{R})$ of dimension $9$; $\mathrm{GL}_{3}(\mathbb{R})$ is open with two components given by the sign of the determinant, and $\mathrm{SL}_{3}(\mathbb{R})$ is connected of dimension $8$.

**The characteristic polynomial.** $\chi_{A}(t)=\det(tI-A)=t^{3}-(\operatorname{tr}A)t^{2}+c_{2}t-\det A$ has odd degree; by the intermediate value theorem it has a real root, so **every endomorphism of $\mathbb{R}^{3}$ has a real eigenvalue** and hence an invariant line. The minimal polynomial divides $\chi_{A}$.

**The two real types.** Either three real roots (with multiplicities), or one real root $\lambda$ and a conjugate pair $a\pm bi$, $b\neq0$.

## The Invariant Lines, Planes and the Canonical Forms

**Three real eigenvalues.** If $\chi_{A}$ has three distinct real roots, $A$ is diagonalisable in an eigenbasis: $A=\operatorname{diag}(\lambda_{1},\lambda_{2},\lambda_{3})$.

**Repeated real eigenvalues.** A repeated root gives a Jordan block: the possibilities are $\lambda I$, $\operatorname{diag}(\lambda,\lambda,\mu)$, $J_{2}(\lambda)\oplus\mu$ and $J_{3}(\lambda)$, with the invariant flags given by the kernels of $(A-\lambda I)^{k}$.

**One real root and a conjugate pair.** The real root $\lambda$ gives an invariant line $L$; the conjugate pair $a\pm bi$ gives an invariant plane $H$ complementary to $L$, on which $A$ is the rotation-dilation block. In a suitable basis
$$
A=\begin{pmatrix}\lambda&0\\ 0&\begin{pmatrix}a&-b\\ b&a\end{pmatrix}\end{pmatrix},
$$
a **rotation-dilation block on a plane and a real scaling on a transverse line**: the canonical form of a real $3\times3$ matrix with one real eigenvalue.

**The canonical forms.** Every $3\times3$ real matrix is similar to a direct sum of blocks: $\lambda$, $J_{k}(\lambda)$ ($k\le3$), and the rotation-dilation block $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ with $b>0$; the blocks are unique up to order.

## The Antisymmetric Endomorphisms and the Cross Product

**The antisymmetric matrices.** $\mathfrak{so}(3)=\{X\in M_{3}(\mathbb{R}):X^{T}=-X\}$ is $3$-dimensional; the map $v\mapsto[v]_{\times}$, $[v]_{\times}w=v\times w$, is a linear isomorphism $\mathbb{R}^{3}\to\mathfrak{so}(3)$, and $[u]_{\times}[v]_{\times}-[v]_{\times}[u]_{\times}=[u\times v]_{\times}$: the commutator is the cross product under the identification (*The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*). The Killing form is $B(X,Y)=-2\operatorname{tr}(XY)$, proportional to the Euclidean inner product.

**The eigenvalues of an antisymmetric map.** A $3\times3$ antisymmetric matrix has the eigenvalues $0$ and $\pm i\alpha$ for some $\alpha\ge0$: the eigenvalue $0$ gives the invariant axis, and the plane orthogonal to it is a rotation-dilation block with $a=0$, the rotation of angle $\alpha$.

**The rotations.** Every element of $\mathrm{SO}(3)$ is a rotation about an axis (the eigenvector of eigenvalue $1$), with an angle (*The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*).

**Summary.** $\operatorname{End}(\mathbb{R}^{3})=M_{3}(\mathbb{R})$ has dimension $9$; every real $3\times3$ matrix has a real eigenvalue and an invariant line; the canonical forms are the diagonal form, the Jordan blocks $J_{2}(\lambda)$, $J_{3}(\lambda)$, and the rotation-dilation block on a plane with a real eigenvalue on a transverse line; the antisymmetric endomorphisms are identified with $\mathbb{R}^{3}$ through $v\mapsto[v]_{\times}$, the bracket is the cross product, and every antisymmetric map has eigenvalues $0,\pm i\alpha$.
