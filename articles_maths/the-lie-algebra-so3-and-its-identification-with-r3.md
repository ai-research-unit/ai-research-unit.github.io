# __The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$__

## Introduction

The Lie algebra $\mathfrak{so}(3)$ of the rotation group is the space of antisymmetric $3\times3$ real matrices with the commutator. The map $v\mapsto[v]_{\times}$ identifies it with $\mathbb{R}^{3}$ endowed with the cross product, and the identification turns the bracket into the cross product. This article treats the identification, the bracket, the Killing form and the relation to the double cover $S^{3}\to\mathrm{SO}(3)$. The space is *The n-Dimensional Real Vector Space* at $n=3$; the cross product is *The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*; the rotation group is *The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*; the quaternions are *Quaternions*.

## Definition and Basis

**Definition.** The Lie algebra $\mathfrak{so}(3)$ is
$$
\mathfrak{so}(3)=\{X\in M_3(\mathbb{R}):X^{\mathsf T}=-X\},
$$
with the commutator $[X,Y]=XY-YX$. It has dimension $3$. It is the Lie algebra of $\mathrm{SO}(3)$: the tangent space at the identity $I$, with $\exp(tX)\in\mathrm{SO}(3)$ for all $t$ and $X\in\mathfrak{so}(3)$.

**The basis.** The standard basis is
$$
L_1=\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix},\quad
L_2=\begin{pmatrix}0&0&1\\0&0&0\\-1&0&0\end{pmatrix},\quad
L_3=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix},
$$
the generators of the rotations about $e_x,e_y,e_z$; they satisfy $[L_1,L_2]=L_3$ cyclically. A general element is
$$
X=\begin{pmatrix}0&-c&b\\ c&0&-a\\ -b&a&0\end{pmatrix},\qquad (a,b,c)\in\mathbb{R}^{3}.
$$

## The Identification with $\mathbb{R}^{3}$

**Definition.** For $v=(a,b,c)\in\mathbb{R}^{3}$ let $[v]_{\times}$ be the antisymmetric matrix defined by
$$
[v]_{\times}x=v\times x\qquad \text{for all }x\in\mathbb{R}^{3}.
$$
Explicitly,
$$
[v]_{\times}=\begin{pmatrix}0&-c&b\\ c&0&-a\\ -b&a&0\end{pmatrix},\qquad
[v]_{\times}=\begin{pmatrix}0&-v_3&v_2\\ v_3&0&-v_1\\ -v_2&v_1&0\end{pmatrix}.
$$
The map $\mathbb{R}^{3}\to\mathfrak{so}(3)$, $v\mapsto[v]_{\times}$, is a linear isomorphism: it is injective (if $v\times x=0$ for all $x$ then $v=0$) and both spaces have dimension $3$.

**Proposition (the bracket is the cross product).** For all $u,v\in\mathbb{R}^{3}$,
$$
\bigl[[u]_{\times},[v]_{\times}\bigr]=[u\times v]_{\times}.
$$

*Proof.* For all $x$, using the antisymmetry and the vector triple product of the cross product,
$$
[[u]_{\times},[v]_{\times}]x=u\times(v\times x)-v\times(u\times x)
=u\times(v\times x)+v\times(x\times u)
=\bigl(u\times(v\times x)+v\times(x\times u)+x\times(u\times v)\bigr)-x\times(u\times v)
=0-(x\times(u\times v))=(u\times v)\times x,
$$
by the Jacobi identity; hence $[[u]_{\times},[v]_{\times}]=[u\times v]_{\times}$.

**Theorem (the isomorphism).** The map $v\mapsto[v]_{\times}$ is an isomorphism of Lie algebras
$$
(\mathbb{R}^{3},\times)\xrightarrow{\ \sim\ }\mathfrak{so}(3),\qquad [v]_{\times}\longleftrightarrow v,
$$
which intertwines the adjoint action of $\mathrm{SO}(3)$ on $\mathfrak{so}(3)$ with the standard action on $\mathbb{R}^{3}$: $R[v]_{\times}R^{-1}=[Rv]_{\times}$ for $R\in\mathrm{SO}(3)$.

**The consequences.** The cross product is the bracket of $\mathfrak{so}(3)$; hence it satisfies the Jacobi identity, as it must, and is not associative. The Lie algebra is simple and has no unit; the cross product is not an algebra product (*The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*).

## The Killing Form and the Adjoint Representation

**The Killing form.** The Killing form of $\mathfrak{so}(3)$ is
$$
B(X,Y)=\operatorname{tr}(\operatorname{ad}X\operatorname{ad}Y)=(n-2)\operatorname{tr}(XY)=\operatorname{tr}(XY),
$$
and under the identification
$$
B([u]_{\times},[v]_{\times})=-2\langle u,v\rangle,
$$
where $\langle\ ,\ \rangle$ is the Euclidean inner product. It is negative definite: $\mathfrak{so}(3)$ is a compact semisimple Lie algebra. Equivalently, the opposite of $B$ is the Euclidean form of the space.

**The adjoint representation.** $\operatorname{ad}:\mathfrak{so}(3)\to\operatorname{End}(\mathfrak{so}(3))$, $\operatorname{ad}_X(Y)=[X,Y]$; under the identification, $\operatorname{ad}_{[u]_{\times}}$ corresponds to the cross product operator $v\mapsto u\times v=[u]_{\times}v$. In particular the operator $[u]_{\times}$ on $\mathbb{R}^{3}$ is the rotation by $\pi/2$ about the axis $u$ with scale $\lVert u\rVert$; the adjoint representation of $\mathrm{SO}(3)$ on $\mathfrak{so}(3)$ is the standard representation on $\mathbb{R}^{3}$.

**The exponential.** $\exp([v]_{\times})=e^{[v]_{\times}}$ is the rotation about the axis $v$ by the angle $\lVert v\rVert$: the **Rodrigues formula**
$$
\exp(\theta[v]_{\times})=I+\sin\theta\,[v]_{\times}+(1-\cos\theta)[v]_{\times}^{2},\qquad \lVert v\rVert=1.
$$
In particular the one-parameter subgroups of $\mathrm{SO}(3)$ are the rotations about fixed axes; the exponential is surjective onto $\mathrm{SO}(3)$ (every rotation is a rotation about an axis) and not injective.

## The Double Cover and the Quaternions

**The complexification.** $\mathfrak{so}(3)\otimes_{\mathbb{R}}\mathbb{C}\cong\mathfrak{sl}_2(\mathbb{C})$, the complex simple Lie algebra of dimension $3$; the compact real form is $\mathfrak{so}(3)$ and the split real form is $\mathfrak{sl}_2(\mathbb{R})$. The compact form has Killing form negative definite, the split form has a form of signature $(2,1)$.

**The double cover.** The group $\mathrm{SU}(2)\cong S^{3}$ covers $\mathrm{SO}(3)$ twofold with kernel $\{\pm1\}$, and on Lie algebras $\mathfrak{su}(2)\cong\mathfrak{so}(3)$ (the isomorphism $v\mapsto[v]_{\times}$ with $i$ incorporated). The unit quaternions are $S^{3}=\mathrm{SU}(2)$; the map $q\mapsto$ rotation by $q$ is the universal covering $\mathrm{SU}(2)\to\mathrm{SO}(3)$ of kernel $\pm1$ (*Quaternions*, *The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*).

**The isomorphisms.** $\mathfrak{so}(3)\cong\mathfrak{su}(2)\cong(\mathbb{R}^{3},\times)$ as Lie algebras; the three are the same three-dimensional compact simple Lie algebra, in the matrix, the quaternionic and the vector notation.

**Summary.** $\mathfrak{so}(3)$ is the $3$-dimensional space of antisymmetric matrices with the commutator; the map $v\mapsto[v]_{\times}$ identifies it with $\mathbb{R}^{3}$ so that the bracket is the cross product and the adjoint action is the standard rotation action; the Killing form is $B([u]_{\times},[v]_{\times})=-2\langle u,v\rangle$, negative definite; the exponential is the Rodrigues formula; $\mathfrak{so}(3)\otimes\mathbb{C}\cong\mathfrak{sl}_2(\mathbb{C})$, and the group $\mathrm{SO}(3)$ is covered by the unit quaternions $S^{3}=\mathrm{SU}(2)$.
