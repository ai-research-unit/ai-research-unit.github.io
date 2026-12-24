# __The Sector Exchange by a Central Element__

## Introduction

A central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ exchanges the two sectors: multiplication by $j$ sends $A^{-}$ to $A^{+}$ and $A^{+}$ to $A^{-}$. The anti-fixedness is essential: a central $j$ with $j^{2}=-1$ and $\sigma(j)=j$ preserves each sector instead of exchanging them. This article states the exchange, the sign change of the forms, and the biquaternion instance $j=i$.

**Conventions.** $k$ is a field of characteristic not two, $(A,\sigma)$ is an associative $k$-algebra (not assumed finite-dimensional, unital or topological) with an involution. The element $j\in A$ is central, $j^{2}=-1$ and $\sigma(j)=-j$. In a complex $*$-algebra the scalar $i$ of the base field exchanges the sectors without the need of an internal $j$; the internal exchange is the real-algebra device, and complexification supplies such an element $j=i\otimes 1$ from any real algebra with involution.

## The Exchange

**Proposition (the sectors are exchanged).** For every $x\in A$,
$$
\sigma(jx)=-jx\ \text{when}\ \sigma(x)=x,\qquad
\sigma(jx)=jx\ \text{when}\ \sigma(x)=-x.
$$
Hence $jA^{+}\subseteq A^{-}$ and $jA^{-}\subseteq A^{+}$. Since $j^{2}=-1$, $j$ is invertible with $j^{-1}=-j$, so the inclusions are equalities:
$$
jA^{+}=A^{-},\qquad jA^{-}=A^{+}.
$$

*Proof.* Since $j$ is central and $\sigma$ is an anti-automorphism,
$$
\sigma(jx)=\sigma(x)\sigma(j)=-\sigma(x)j=-j\sigma(x).
$$
If $\sigma(x)=x$, this is $-jx$; if $\sigma(x)=-x$, this is $jx$. The equalities follow by applying $j$ again and using $j^{2}=-1$. $\square$

**The necessity of anti-fixedness.** If $j$ is central with $j^{2}=-1$ but $\sigma(j)=j$, then $\sigma(jx)=\sigma(x)j=j\sigma(x)$, so multiplication by $j$ preserves each sector instead of exchanging them: $jA^{-}\subseteq A^{-}$ and $jA^{+}\subseteq A^{+}$. Thus the sign in $\sigma(j)=\pm j$ decides whether $j$ preserves or exchanges the sectors.

## The Complexification

The complexification is the standard device that supplies a central exchange from a real algebra with involution. Let $(A,\sigma)$ be a real algebra with involution and let
$$
A_{\mathbb C}=\mathbb C\otimes_{\mathbb R}A,\qquad
\sigma_{\mathbb C}(z\otimes a)=\bar z\otimes\sigma(a).
$$
Then $\sigma_{\mathbb C}$ is a conjugate-linear anti-automorphism of order two, and $j=i\otimes 1$ is central with $j^{2}=-1$ and $\sigma_{\mathbb C}(j)=-j$. Identifying $A_{\mathbb C}=A\oplus iA$ as a real vector space through $x+iy=1\otimes x+i\otimes y$, one computes
$$
\sigma_{\mathbb C}(x+iy)=\sigma(x)-i\,\sigma(y).
$$

**Proposition (the complexified sectors).** For every real algebra with involution $(A,\sigma)$,
$$
(A_{\mathbb C})^{+}=A^{+}\oplus iA^{-},\qquad
(A_{\mathbb C})^{-}=A^{-}\oplus iA^{+}
$$
as real vector spaces. In particular $\dim_{\mathbb R}(A_{\mathbb C})^{+}=\dim_{\mathbb R}A=\dim_{\mathbb R}(A_{\mathbb C})^{-}$, and left multiplication by $j=i\otimes 1$ exchanges the two sectors.

*Proof.* An element of $A_{\mathbb C}$ is uniquely $x+iy$ with $x,y\in A$. It is fixed by $\sigma_{\mathbb C}$ exactly when $\sigma(x)=x$ and $\sigma(y)=-y$, that is $x\in A^{+}$ and $y\in A^{-}$; it is anti-fixed exactly when $\sigma(x)=-x$ and $\sigma(y)=y$, that is $x\in A^{-}$ and $y\in A^{+}$. $\square$

Thus the material sector of a real algebra does not disappear under complexification: it becomes the imaginary part of the informational sector, $iA^{-}\subset(A_{\mathbb C})^{+}$, and an equality $\dim A^{+}=\dim A^{-}$ that may fail in $A$ holds in $A_{\mathbb C}$. For the quaternions with quaternion conjugation,
$$
\mathbb H^{+}=\mathbb R,\qquad
\mathbb H^{-}=\operatorname{Im}\mathbb H\cong\mathbb R^{3},
\qquad
(\mathbb C\otimes_{\mathbb R}\mathbb H)^{+}=\mathbb R\oplus i\operatorname{Im}\mathbb H\cong\mathrm{Herm}_2(\mathbb C),
$$
which is the sector identification of [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) and [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html). The two real forms $\mathbb H$ and $M_2(\mathbb R)$ have the same complexification $M_2(\mathbb C)$; the choice of real form changes the real slice and the interpretation, not the complex algebra or the identity $(A_{\mathbb C})^{+}=A^{+}\oplus iA^{-}$.

## The Forms under the Exchange

Assume $N$ is a multiplicative quadratic form on $A$ and $H$ is a positive definite form compatible with $\sigma$. Then
$$
N(jx)=N(j)N(x).
$$
Since $N(j)^{2}=N(j^{2})=N(-1)=(-1)^{2}=1$, the scalar $N(j)$ is $\pm1$, and the sign
$$
\epsilon_j=N(j)\in\{\pm1\}
$$
records whether $N$ is preserved or negated by the exchange. For $H$: because $\sigma(j)=-j$ and $j^{2}=-1$, we have $j\sigma(j)=j(-j)=-j^{2}=1$, so $j$ lies in the unitary subgroup $U_\sigma$ of [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). When $H$ is compatible with $\sigma$, left multiplication by the unitary central element $j$ preserves $H$:
$$
H(jx)=H(x),\qquad x\in A.
$$
Thus the exchange preserves the definite form and either preserves or negates the norm according to $N(j)=\pm1$; it is an isometry for $H$ and a similitude of $N$ with multiplier $N(j)$.

*Proof.* Since $N$ is a quadratic form over $k$, $N(c x)=c^{2}N(x)$ for $c\in k$; with the normalisation $N(1)=1$ this gives $N(-1)=1$. Then
$$
N(j)^{2}=N(j^{2})=N(-1)=1,
$$
so $N(j)\in\{\pm1\}$ and $N(jx)=N(j)N(x)$ is the stated sign. Since $j^{2}=-1$ and $\sigma(j)=-j$, we have $j\sigma(j)=j(-j)=-j^{2}=1$, so $j$ is unitary. Using compatibility of $H$,
$$
H(jx,jy)=H(x,\sigma(j)jy)=H(x,(-j)jy)=H(x,-j^{2}y)=H(x,y),
$$
and in particular $H(jx)=H(x)$ for the quadratic form. $\square$

## The Biquaternion Instance

Let $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, $\sigma={}^{*}$, and $j=i\,e_t$ (the complex unit $i$ times the identity). Then $j$ is central, $j^{2}=-1$ and $j^{*}=-j$. The sectors are
$$
A^{-}=\mathbb B_\Phi=\{iq'_te_t+\vec q\},\qquad
A^{+}=\mathbb B_\Psi=\{q_te_t+i\vec q'\},
$$
Indeed, for $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$,
$$
j\tilde Q=i\cdot iq'_te_t+i\vec q=-q'_te_t+i\vec q\in\mathbb B_\Psi.
$$
The norm and the definite form satisfy
$$
N(j\tilde Q)=-N(\tilde Q),\qquad H(j\tilde Q)=H(\tilde Q),
$$
because $N(j)=-1$ for the complex unit and $H$ is the Euclidean norm. The exchange is not a real scalar. Since $|N(j)|=1$, the element $j$ lies in $G_N$, and because $j$ is central and unitary its congruence is $C_j(\tilde Q)=j\tilde Qj^{*}=j\tilde Q(-j)=\tilde Q$; left multiplication by $j$ is the sector exchange, while the congruence by $j$ is the identity on both sectors. The two actions are distinct.

*Proof.* Since $i$ is central and $e_t$ is the identity of $\mathbb H$, $j=i e_t$ is central, $j^{2}=i^{2}e_t^{2}=-1$, and $j^{*}=\bar i\,e_t^{*}=-i e_t=-j$. For $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$,
$$
j\tilde Q=(i e_t)(iq'_te_t+\vec q)=-q'_te_t+i\vec q\in\mathbb B_\Psi.
$$
The formulas $N=q_t^{2}-|\vec q'|^{2}$ on $\mathbb B_\Psi$ and $N=-(q'_t)^{2}+|\vec q|^{2}$ on $\mathbb B_\Phi$ give $N(j\tilde Q)=-N(\tilde Q)$; similarly $H=q_t^{2}+|\vec q'|^{2}$ on $\mathbb B_\Psi$ and $H=(q'_t)^{2}+|\vec q|^{2}$ on $\mathbb B_\Phi$ give $H(j\tilde Q)=H(\tilde Q)$. Finally $N(j)=-1$ has modulus $1$, so $j\in G_N$, and
$$
C_j(\tilde Q)=j\tilde Qj^{*}=j\tilde Q(-j)=-j^{2}\tilde Q=\tilde Q,
$$
while $L_j(\tilde Q)=j\tilde Q\ne\tilde Q$ unless $\tilde Q=0$; the two actions are distinct, and $L_j$ is not multiplication by a real scalar since $i\notin\mathbb R$. $\square$

## Summary

A central $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ exchanges the sectors, $jA^{+}=A^{-}$ and $jA^{-}=A^{+}$; centrality with $\sigma(j)=j$ would preserve them. If $N$ is multiplicative, $N(jx)=\epsilon_j N(x)$ with $\epsilon_j=N(j)\in\{\pm1\}$, and a compatible positive definite $H$ is preserved by multiplication by $j$. In the biquaternion instance $j=i$ exchanges $\mathbb B_\Phi$ and $\mathbb B_\Psi$, negates $N$ and preserves $H$. The complexification $A_{\mathbb C}=\mathbb C\otimes_{\mathbb R}A$, with the conjugate-linear involution $\sigma_{\mathbb C}(z\otimes a)=\bar z\otimes\sigma(a)$, supplies the central element $j=i\otimes 1$ and satisfies $(A_{\mathbb C})^{+}=A^{+}\oplus iA^{-}$ and $(A_{\mathbb C})^{-}=A^{-}\oplus iA^{+}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $j$ | central element with $j^{2}=-1$ and $\sigma(j)=-j$ |
| $A_{\mathbb C}$ | complexification $\mathbb C\otimes_{\mathbb R}A$ with $\sigma_{\mathbb C}(z\otimes a)=\bar z\otimes\sigma(a)$ |
| $\epsilon_j=N(j)$ | sign of the norm under $j$ |
| $jA^{\pm}$ | exchanged sectors |

## Further Reading
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The finite-dimensional derivation.

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The sectors.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The unitary subgroup containing $j$.
- [The Four Forms of a Biquaternion Algebra](the-four-forms-and-their-algebraic-norms.html). The forms on $\mathbb B$.
- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The instance.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The dimension-free wing; the scalar exchange in a complex algebra.
