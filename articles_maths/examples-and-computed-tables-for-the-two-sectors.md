# __Examples and Computed Tables for the Two Sectors__

## Introduction

This article collects explicit elements and computed tables for the general synthesis: the matrix, quaternion, split-quaternion and biquaternion instances. For each element it records the sector, the reduced polynomial, the norm, the discriminant, the forms, whether the element is regular or radial, and where it lies with respect to the cones and the squaring map. The general definitions are [The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html) and [The Spectrum and Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html); the biquaternion conventions are those of [The Biquaternion Sectors as an Instance of the Synthesis](the-biquaternion-sectors-as-an-instance-of-the-synthesis.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ its sectors, $N$ a non-degenerate quadratic form, $H$ positive definite. The reduced trace coefficient is $\tau(x)$ (twice the scalar part in the quaternion and biquaternion conventions, the trace in the matrix convention), the reduced norm coefficient is $\nu(x)$ and $\Delta(x)=\tau(x)^{2}-4\nu(x)$. An element of a quadratic sector is **regular** if $N(x)\ne0$ and **radial** if $\Delta(x)\ne0$ in the degree-two case. The positive cone is $C_+=\{\sum a\sigma(a)\}$.

## Matrix Examples

**$M_2(\mathbb C)$ with the conjugate transpose.** Take
$$
X=\begin{pmatrix}1&i\\-i&1\end{pmatrix}\in\mathrm{Herm}_2(\mathbb C).
$$
Then $X^{2}=2X$, so $X$ is degree two with reduced polynomial $\eta^{2}-2\eta$, $\tau(X)=2$, $\nu(X)=0$, $\Delta(X)=4$, and $N(X)=\operatorname{tr}(X^{2})=\operatorname{tr}(2X)=4$ (the norm $N$ is positive on the Hermitian sector). The eigenvalues are $0$ and $2$, the element is N-regular and radial (distinct roots), and
$$
E=\frac{X}{2}=\frac12\begin{pmatrix}1&i\\-i&1\end{pmatrix}
$$
is a rank-one Hermitian idempotent: $E^{2}=E$, $E^{*}=E$, $\operatorname{tr}E=1$. With the central anti-fixed scalar $\lambda=2i$,
$$
Y=2iE=iX=\begin{pmatrix}i&-1\\1&i\end{pmatrix}\in A^{-}
$$
is skew-Hermitian and satisfies $Y^{2}=2i\,Y$, with reduced polynomial $\eta^{2}-2i\eta$; this is the scaled idempotent of [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html). Here $N(Y)=\operatorname{tr}(Y^{2})=\operatorname{tr}(-4E)=-4$.

**The real algebra $M_n(\mathbb R)$ with the transpose.**
- $n=2$: $X=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\in\mathfrak{so}(2)$ has $X^{2}=-I$, reduced polynomial $\eta^{2}+1$, $\tau=0$, $\nu=1$, $\Delta=-4$, $N(X)=\operatorname{tr}(X^{2})=-2$, $H(X)=\operatorname{tr}(X^{\mathsf T}X)=2$, $P(X)=-H(X)$; the eigenvalues are $\pm i$, and $X$ is N-regular and radial.
- $n=3$: $J=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix}\in\mathfrak{so}(3)$ has $J^{2}=\operatorname{diag}(-1,-1,0)$, eigenvalues $0,\pm i$, characteristic polynomial $\eta(\eta^{2}+1)$ with distinct roots, so $J$ is N-regular and radial; $N(J)=\operatorname{tr}(J^{2})=-2$, $H(J)=\operatorname{tr}(J^{\mathsf T}J)=2$. The non-zero skew matrices of $\mathfrak{so}(3)$ are all N-regular and radial.
- $n=4$: $K=J_{2}\oplus J_{2}$ with $J_{2}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ has eigenvalues $\pm i$ each with multiplicity two, characteristic polynomial $(\eta^{2}+1)^{2}$ with repeated roots, so $\Delta(K)=0$ and $K$ is non-radial; $N(K)=\operatorname{tr}(K^{2})=-4\ne0$, so $K$ is non-zero regular and non-radial. This shows that non-radial non-zero elements occur in the material sector of $M_4(\mathbb R)$.

**The positive semidefinite cone.** In $M_2(\mathbb R)$ the projection $P=\operatorname{diag}(1,0)\in A^{+}$ is a non-trivial symmetric idempotent, $P^{2}=P$, $P$ positive semidefinite, and $P\in C_+$; it is not in $A^{-}$. In $M_2(\mathbb C)$ the idempotent $E$ above is positive semidefinite of rank one.

## Quaternion and Split-Quaternion Examples

**Quaternions $\mathbb H$.** Take $x=\vec e_x\in\operatorname{Im}\mathbb H=A^{-}$. Then $x^{2}=-1\in A^{+}$, reduced polynomial $\eta^{2}+1$, $\tau=0$, $\nu=1$, $\Delta=-4$, $N(x)=1$, $H(x)=1$, $P(x)=\operatorname{Sc}(x^{2})=-1$, $\mathrm{Kr}(x)=-1$. The element is N-regular and radial, the material N-null cone is empty, and the sphere orbit is $|x|=r$. On $A^{+}=\mathbb R$, $N$ and $H$ and $P$ coincide; the only idempotents are $0,1$; the positive cone is $\mathbb R_{\ge0}$.

**Split quaternions $M_2(\mathbb R)$ with the symplectic involution.** Let
$$
E_{\mathrm{nil}}=\begin{pmatrix}0&1\\0&0\end{pmatrix}\in\mathfrak{sl}_2(\mathbb R)=A^{-}.
$$
Then $E_{\mathrm{nil}}^{2}=0$, $\operatorname{tr}E_{\mathrm{nil}}=0$, $\det E_{\mathrm{nil}}=0$, so $E_{\mathrm{nil}}$ is a non-zero nilpotent in the material sector, $N(E_{\mathrm{nil}})=0$, and it lies on the material N-null cone. Take $X=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\in A^{-}$: $X^{2}=-I$, $\det X=1$, $N(X)=1$, $H(X)=2$, $P(X)=\operatorname{tr}(X^{2})=-2$, and $X$ is N-regular and radial. The idempotent $P=\operatorname{diag}(1,0)$ has trace $1$ and is not in $A^{-}$; $A^{+}=\mathbb R I$ has only the idempotents $0,I$. On $A^{-}$ the form $P(X,Y)=\operatorname{tr}(XY)$ has inertia $(2,1)$, while $H$ is positive definite and $N=\det$ has inertia $(1,2)$: the collapse $P=\pm H$ fails here.

## Biquaternion Examples

With the conventions of the biquaternion synthesis, $\tilde Q=Q_te_t+\vec Q$, $N(\tilde Q)=Q_t^{2}+B^{2}$ with $B^{2}=\vec Q\cdot\vec Q$, $H(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, $P=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, $\mathrm{Kr}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$, and $\tau=2\,\mathrm{Sc}$.

**An informational element.** $\tilde Q=2e_t+i\vec e_z\in\mathbb B_\Psi$ has $\mathrm{Sc}(\tilde Q)=2$, $N(\tilde Q)=4-1=3$, $\tau=4$, and $\Delta=(2\,\mathrm{Sc})^{2}-4N=16-12=4=4|\vec q'|^{2}$ with $\vec q'=\vec e_z$. It is N-regular and radial: $\tilde Q^{2}=5e_t+4i\vec e_z$ and the reduced polynomial $\eta^{2}-4\eta+3$ has roots $1$ and $3$. On $\mathbb B_\Psi$ one has $H(\tilde Q)=P(\tilde Q)=5$ and $\mathrm{Kr}(\tilde Q)=N(\tilde Q)=3$.

**A material N-null element.** $\tilde Q=i e_t+\vec e_z\in\mathbb B_\Phi$ has $q'_{t}=1$, $\vec q=\vec e_z$, $N(\tilde Q)=-1+1=0$, $\tau=2i$, $\Delta=-4$, and $\tilde Q^{2}=-2e_t+2i\vec e_z\in\mathbb B_\Psi$ lies on the informational light cone: $N(\tilde Q^{2})=4-4=0=N(\tilde Q)^{2}$. Its rank-one idempotent is $\tilde Q_{\mathrm{id}}(\vec e_z)=\tfrac12(e_t-i\vec e_z)$ and $\tilde Q=2i\tilde Q_{\mathrm{id}}(\vec e_z)$. The central exchange gives $J(\tilde Q)=i\tilde Q=-e_t+i\vec e_z\in\mathbb B_\Psi$ with $N(J\tilde Q)=-N(\tilde Q)=0$.

**A regular informational element and its exchange.** $\tilde Q=2e_t+i\vec e_z\in\mathbb B_\Psi$ has $N(\tilde Q)=3$, $\Delta=4$, $\tilde Q^{2}=5e_t+4i\vec e_z$. Its exchange $J(\tilde Q)=2i e_t-\vec e_z\in\mathbb B_\Phi$ has $N(J\tilde Q)=-4+1=-3=-N(\tilde Q)$, $\mathrm{Sc}(J\tilde Q)=2i$, $\tau(J\tilde Q)=4i$, and $\Delta(J\tilde Q)=(4i)^{2}-4(-3)=-16+12=-4=-\Delta(\tilde Q)$; indeed $(J\tilde Q)^{2}=-5e_t-4i\vec e_z=-\tilde Q^{2}$. The two inertias: $N$ restricted to $\mathbb B_\Psi$ has inertia $(1,3)$ and to $\mathbb B_\Phi$ has inertia $(3,1)$; $H$ on $\mathbb B_\Phi$ is positive definite.

**A scalar material element.** $\tilde Q=i e_t\in\mathbb B_\Phi$ has $N(\tilde Q)=-1$, $\tau=2i$, $\Delta=(2i)^{2}-4(-1)=-4+4=0$: it is non-radial (double root $i$), on the central scalar line. Its exchange $J(e_t)=i e_t$ has $N(i e_t)=-1=-N(e_t)$; $e_t\in\mathbb B_\Psi$ has $N=1$ and $\Delta=0$.

**A nilpotent outside the sectors.** $\tilde Q=\vec e_x+i\vec e_y\in\mathbb B$ has $Q_t=0$ and $B^{2}=1+i^{2}=0$, so $N(\tilde Q)=0$, and $\tilde Q^{2}=0$; it is a non-zero nilpotent of the full algebra, neither Hermitian nor anti-Hermitian, and a degenerate parameter ($N(\tilde Q)=0$) for the congruence. The non-zero nilpotents of the full algebra have empty fibre under $S$; the zero nilpotent has the whole square-zero cone as fibre, as in [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html).

**A critical point of the squaring map.** At $\tilde Q=\vec e_x\in\mathbb B_\Phi$ (with $q'_{t}=0$, $N(\tilde Q)=1$) the differential $dS_{\tilde Q}(\tilde Q_2)=\tilde Q\tilde Q_2+\tilde Q_2\tilde Q$ kills $\tilde Q_2=\vec e_y$: $\vec e_x\vec e_y+\vec e_y\vec e_x=\vec e_z-\vec e_z=0$. Thus $\tilde Q=\vec e_x$ lies in the vector carrier $\{q'_{t}=0\}$, part of the critical set $\{N=0\}\cup\{q'_{t}=0\}$, even though $N(\tilde Q)\ne0$.

**A point of the critical set on the null cone.** At $\tilde Q=i e_t+\vec e_z$ one has $N(\tilde Q)=0$; the differential drops rank (the critical set contains the null cone), and $S$ maps the two sheets of the material N-null cone two-to-one onto the sheet $q_t<0$ of the informational light cone away from the vertex.

## A Summary Table

| element | algebra / sector | $N$ | $\tau$ | $\Delta$ | class |
| --- | --- | --- | --- | --- | --- |
| $\begin{pmatrix}1&i\\-i&1\end{pmatrix}$ | $M_2(\mathbb C)$, Hermitian | $4$ | $2$ | $4$ | regular, radial; $X^{2}=2X$ |
| $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | $M_2(\mathbb R)$, $\mathfrak{so}(2)$ | $-2$ | $0$ | $-4$ | regular, radial |
| $J\in\mathfrak{so}(3)$ | $M_3(\mathbb R)$, $\mathfrak{so}(3)$ | $-2$ | $0$ | nonzero | regular, radial |
| $K=J_2\oplus J_2$ | $M_4(\mathbb R)$, $\mathfrak{so}(4)$ | $-4$ | $0$ | $0$ | non-radial, regular |
| $\vec e_x$ | $\mathbb H$, $A^{-}$ | $1$ | $0$ | $-4$ | regular, radial |
| $E_{12}$ | $M_2(\mathbb R)$, $A^{-}$ | $0$ | $0$ | $0$ | non-zero nilpotent, null |
| $2e_t+i\vec e_z$ | $\mathbb B$, $\mathbb B_\Psi$ | $3$ | $4$ | $4$ | regular, radial |
| $i e_t+\vec e_z$ | $\mathbb B$, $\mathbb B_\Phi$ | $0$ | $2i$ | $-4$ | N-null, radial, null |
| $i e_t$ | $\mathbb B$, $\mathbb B_\Phi$ | $-1$ | $2i$ | $0$ | regular, non-radial, scalar |
| $e_t$ | $\mathbb B$, $\mathbb B_\Psi$ | $1$ | $2$ | $0$ | regular, non-radial, scalar |
| $\vec e_x+i\vec e_y$ | $\mathbb B$, neither | $0$ | $0$ | $0$ | non-zero nilpotent |

## Summary

The examples show every phenomenon of the general synthesis: a non-trivial idempotent and its anti-fixed scalar multiple in $M_2(\mathbb C)$; N-regular material elements in $\mathfrak{so}(2)$ and $\mathfrak{so}(3)$; a non-radial N-regular material element in $\mathfrak{so}(4)$; a non-zero nilpotent in the split-quaternion material sector; the positive definite quaternion material norm; and in the biquaternion algebra a regular informational element, a material N-null element, a scalar non-radial regular element, a nilpotent outside the sectors and points of the critical set of the squaring map on and off the null cone.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tau$, $\nu$, $\Delta=\tau^{2}-4\nu$ | reduced coefficients and discriminant |
| regular / radial | $N\ne0$ / $\Delta\ne0$ in the degree-two case |
| $\tilde Q_{\mathrm{id}}(\vec n)=\tfrac12(e_t-i\vec n)$ | rank-one Hermitian idempotent |
| $\vec e_x+i\vec e_y$ | non-zero nilpotent of $\mathbb B$ outside the sectors |

## Further Reading

- [The Two Sectors of the Matrix Algebras](the-two-sectors-of-the-matrix-algebras.html). Matrix instances in general.
- [The Two Sectors of the Quaternion and Split-Quaternion Algebras](the-two-sectors-of-the-quaternion-and-split-quaternion-algebras.html). The quaternion and split-quaternion instances.
- [The Biquaternion Sectors as an Instance of the Synthesis](the-biquaternion-sectors-as-an-instance-of-the-synthesis.html). Biquaternion conventions.
- [Examples and Computed Tables for the Two Sectors](synthesis-examples-and-computed-tables.html). The biquaternion examples of the instance series.
- [The Spectrum and Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). Reduced polynomial, discriminant and spectrum.
