# __The Two Sectors of the Quaternion and Split-Quaternion Algebras__

## Introduction

The quaternion algebra $\mathbb H$ and the split quaternion algebra $M_2(\mathbb R)$ are the two low-dimensional real quadratic instances of the general synthesis. In both the reduced polynomial is quadratic with real coefficients, the material sector is traceless, the discriminant is proportional to the norm, and only two of the four strata are non-empty; in both the sector dimensions differ and there is no exchange. The two instances differ in the sign of the norm and in the positivity of the cone: the quaternion norm is positive definite and the split quaternion norm is indefinite of inertia $(1,2)$, so the split quaternion material sector has non-zero nilpotents and its positive cone is the whole line $\mathbb R I$. This article records the two sectors' data, the forms, the strata, the null cones, the squaring map, the groups and the idempotents in both cases. The single-sector accounts are [The Quaternion Material Sector](the-quaternion-material-sector.html) and [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html).

**Conventions.** For the quaternions $A=\mathbb H$ with quaternion conjugation $\sigma(\tilde q)=\tilde q^{\natural}$; for the split quaternions $A=M_2(\mathbb R)$ with the symplectic involution $\sigma(X)=JX^{\mathsf T}J^{-1}=\operatorname{tr}(X)I-X$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. In both cases $N$ is the algebra norm and $H$ is the positive definite Hilbert–Schmidt form: $H(\tilde q)=|\tilde q|^{2}$ on $\mathbb H$ and $H(X)=\operatorname{tr}(X^{\mathsf T}X)$ on $M_2(\mathbb R)$.

## The Quaternion Algebra

**Sectors.** $A^{+}=\mathbb R$ (the real scalars) and $A^{-}=\operatorname{Im}\mathbb H=\{x:x^{\natural}=-x\}$, of dimensions $1$ and $3$. There is no exchange: $\dim A^{+}\ne\dim A^{-}$, and the centre is $\mathbb R$ with no anti-fixed element at all.

**Forms and norms.** $N(\tilde q)=\tilde q^{\natural}\tilde q=|\tilde q|^{2}$ is positive definite and multiplicative. $H=N$. On the material sector, $N^{-}=H^{-}$ is the Euclidean square, of inertia $(3,0)$; on the informational sector $N^{+}=H^{+}$ is the square on $\mathbb R$, inertia $(1,0)$; the ambient inertia is $(4,0)$. The cyclic functional normalised at the identity is $\tau_{0}=\mathrm{Sc}=\mathrm{Re}$, and $P(x,y)=\mathrm{Sc}(xy)$; the reduced trace coefficient is $2\,\mathrm{Sc}$. On $A^{+}$: $P=H=N$. On $A^{-}$: for $x,y\in\operatorname{Im}\mathbb H$, $xy=-x\cdot y+x\times y$, so $\mathrm{Sc}(xy)=-x\cdot y$ and therefore $P=-H=-N$. With the fundamental symmetry $J_{0}={}^{\natural}$, $\mathrm{Kr}(x,y)=H(x^{\natural},y)$: on $A^{+}$ $\mathrm{Kr}=H=N$, on $A^{-}$ $\mathrm{Kr}=-H=-N$. Thus all four collapse to $\pm H$ on the two sectors, with signs $(+,+)$ for $P$ and $(+,-)$ for $\mathrm{Kr}$.

**Strata and spectrum.** For $x\in\operatorname{Im}\mathbb H$, $x^{2}=-|x|^{2}$, so the reduced polynomial is $\eta^{2}+|x|^{2}$ with $\tau(x)=0$, $\nu(x)=|x|^{2}=N(x)$ and $\Delta(x)=-4N(x)=-4|x|^{2}$. Hence
$$
\Sigma^{-}_{11}=\{x\ne0\},\qquad \Sigma^{-}_{00}=\{0\},\qquad \Sigma^{-}_{10}=\Sigma^{-}_{01}=\varnothing.
$$
The spectrum of a material element is $\pm i|x|\in i\mathbb R$; it is a double root only at $x=0$. The material N-null cone is empty ($N$ positive definite); the informational sector has no non-trivial degree-two elements (it is $\mathbb R$).

**Squaring and idempotents.** $S(x)=x^{2}=-|x|^{2}\in\mathbb R_{\le0}=-C_+$; the image is the ray $\mathbb R_{\le0}$, the critical set is $\{0\}$, and the fibre over $-a$ with $a>0$ is the sphere $|x|=\sqrt a$. The positive cone is $C_+=\mathbb R_{\ge0}$ in $\mathbb R=A^{+}$, pointed. The idempotents of $A^{+}$ are $0$ and $1$; $A^{-}$ has only $0$; there are no non-zero nilpotents and no scaled idempotents.

**Groups.** $U_\sigma=\{\tilde u:\tilde u^{\natural}\tilde u=1\}$ is the group of unit quaternions $\mathrm{Sp}(1)=\mathrm{SU}(2)$; $G_N=\{\tilde u:|\tilde u|=1\}$ is the same group, so $U_\sigma=G_N$. Both act on $A^{-}$ by the rotation $x\mapsto\tilde ux\tilde u^{-1}$, transitively on each sphere $|x|=r$, and trivially on $A^{+}$. The single identity $\mathrm{Sc}(\tilde ux\tilde u^{-1})=\mathrm{Sc}(x)=0$ and $N(\tilde ux\tilde u^{-1})=N(x)$ reduces on $A^{-}$ to the invariance of the radius.

## The Split Quaternion Algebra

**Sectors.** $A^{+}=\mathbb R I$ and $A^{-}=\mathfrak{sl}_2(\mathbb R)=\{X:\operatorname{tr}X=0\}$, of dimensions $1$ and $3$. There is no exchange: the dimensions differ and the centre $\mathbb R$ has no element with square $-1$.

**Forms and norms.** $N(X)=\det X$ is multiplicative and invariant under $\sigma$; on $A^{-}$ it is of inertia $(1,2)$,
$$
N\begin{pmatrix}a&b\\c&-a\end{pmatrix}=-a^{2}-bc.
$$
The ambient form $\det$ on $M_2(\mathbb R)$ has inertia $(2,2)$, the sum $(1,0)+(1,2)$ of the sector inertias. $H(X)=\operatorname{tr}(X^{\mathsf T}X)=2a^{2}+b^{2}+c^{2}$ on $A^{-}$ is positive definite of inertia $(3,0)$ and is $\sigma$-invariant (H-iso); it fails to be compatible with the multiplication in the sense (H-compat) — for example $H(XY,Z)\ne H(Y,\sigma(X)Z)$ in general. The cyclic functional $\tau=\operatorname{tr}$ gives $P(X,Y)=\operatorname{tr}(XY)$, the trace (Killing-type) form of $\mathfrak{sl}_2(\mathbb R)$, of inertia $(2,1)$ and signature $1$; it is not $\pm H$ on $A^{-}$, and it is proportional to the norm, $P=-2N$ (because $X^{2}=-\det(X)I$ on $A^{-}$), so its inertia $(2,1)$ is that of $-N$. On $A^{+}=\mathbb R I$, $P=H$. With $J_{0}=\sigma$, $\mathrm{Kr}=H(\sigma X,Y)$: on $A^{+}$ $\sigma X=X$ so $\mathrm{Kr}=H$; on $A^{-}$ $\sigma X=-X$ so $\mathrm{Kr}=-H$. Thus the collapse $P=\pm H$ and $\mathrm{Kr}=\pm N$ fails on $A^{-}$.

**Strata and spectrum.** For $X\in\mathfrak{sl}_2(\mathbb R)$, the characteristic polynomial is $\eta^{2}+\det X$, so $\tau(X)=0$, $\nu(X)=\det X=N(X)$ and $\Delta(X)=-4\det X=-4N(X)$. Hence N-regularity and radiality coincide:
$$
\Sigma^{-}_{11}=\{X:\det X\ne0\},\qquad
\Sigma^{-}_{00}=\{X:\det X=0\}=\text{the nilpotent cone (including }0\text{)},\qquad
\Sigma^{-}_{10}=\Sigma^{-}_{01}=\varnothing.
$$
The spectrum of a material element is the pair of roots of $\eta^{2}+\det X$: real and opposite when $\det X<0$, purely imaginary and opposite when $\det X>0$, a double root $0$ when $\det X=0$. The material N-null cone is the non-zero nilpotent cone: every non-zero singular trace-zero matrix has square $0$; for example $E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix}$. The informational sector has no degree-two elements.

**Squaring and idempotents.** $S(X)=X^{2}=-\det(X)I$, so the image is the line $\mathbb R I$ (since $\det$ is indefinite), $S$ has rank $1$ at $X\ne0$, the critical set is $\{0\}$, and the fibre over $cI$ is $\{X\in\mathfrak{sl}_2(\mathbb R):\det X=-c\}$, a hyperboloid when $c\ne0$ and the nilpotent cone when $c=0$. The positive cone is $C_+=\mathbb R I$: for every $a\in M_2(\mathbb R)$ one has $a\sigma(a)=\det(a)I$ and $\det$ is onto $\mathbb R$; the cone is not pointed. There are no non-zero idempotents in $A^{-}$: an idempotent of $M_2(\mathbb R)$ has trace its rank ($0,1,2$) and a trace-zero idempotent would have rank $0$, hence be $0$; the idempotents of $A^{+}=\mathbb R I$ are $0$ and $I$.

**Groups.** $u\sigma(u)=\det(u)I$, so $U_\sigma=\mathrm{SL}_2(\mathbb R)$; $G_N=\{g:|\det g|=1\}=\mathrm{SL}_2^{\pm}(2,\mathbb R)$ contains $U_\sigma$ with index $2$. The unitary similarity is conjugation, with image $\mathrm{SO}^{+}(1,2)\subset\mathrm{O}(1,2)$ acting on the level sets of $\det$; the full congruence group adds the orientation-reversing part and its orbits are the full level sets of $\det$.

## Summary

For the quaternions: sectors $\mathbb R$ and $\operatorname{Im}\mathbb H$; $N=|\tilde q|^{2}$ positive definite, $H=N$; $P=H$ on $A^{+}$, $P=-H$ on $A^{-}$; $\mathrm{Kr}=\pm H$; $\tau=0$ on $A^{-}$ and $\Delta=-4N$; only $\Sigma^{-}_{11}$ and $\Sigma^{-}_{00}$ non-empty; the material N-null cone is empty; $S$ maps to $\mathbb R_{\le0}$ with sphere fibres; the cone is $\mathbb R_{\ge0}$; $U_\sigma=G_N=\mathrm{Sp}(1)$; no exchange. For the split quaternions: sectors $\mathbb R I$ and $\mathfrak{sl}_2(\mathbb R)$; $N=\det$ of inertia $(1,2)$, ambient $(2,2)$; $H$ positive definite and $\sigma$-invariant but not compatible; $P=\operatorname{tr}(XY)$ of inertia $(2,1)$, not $\pm H$; $\Delta=-4N$; the material N-null cone is the non-zero nilpotent cone; $S$ has image $\mathbb R I$ and level-set fibres; $C_+=\mathbb R I$ is not pointed; $U_\sigma=\mathrm{SL}_2(\mathbb R)\subsetneq G_N$; no exchange.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb H$, $\sigma(Q)=Q^{\natural}$ | quaternion algebra with conjugation |
| $M_2(\mathbb R)$, $\sigma(X)=JX^{\mathsf T}J^{-1}$ | split quaternion algebra with symplectic involution |
| $N=|\cdot|^{2}$ / $N=\det$ | the two algebra norms |
| $\tau=2\,\mathrm{Sc}$ / $\tau=\operatorname{tr}$ | the reduced trace coefficients |
| $P=\mathrm{Sc}(xy)$ / $P=\operatorname{tr}(XY)$ | the plain companion |

## Further Reading

- [The Quaternion Material Sector](the-quaternion-material-sector.html). The single-sector account.
- [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html). The single-sector account.
- [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html). The general collapse conditions.
- [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html). The inertia computations.
- [The Orbits of the Two Actions on the Two Sectors](the-orbits-of-the-two-actions-on-the-two-sectors.html). The orbit descriptions.
- [Synthesis on Biquaternions: The Two Sectors, Comparison and Relations](the-two-sectors-and-informational-material-relations-on-biquaternions.html). The complexified counterpart.
