# __The Sector Exchange by a Central Element__

## Introduction

A central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ exchanges the two sectors: multiplication by $j$ sends $A^{-}$ to $A^{+}$ and $A^{+}$ to $A^{-}$. The anti-fixedness is essential; centrality and $j^{2}=-1$ alone give a one-sided inclusion. This article states the exchange, the sign change of the forms, and the biquaternion instance $j=i$.

**Conventions.** $k$ is a field of characteristic not two, $(A,\sigma)$ is an associative $k$-algebra (not assumed finite-dimensional, unital or topological) with an involution. The element $j\in A$ is central, $j^{2}=-1$ and $\sigma(j)=-j$. In a complex $*$-algebra the scalar $i$ of the base field exchanges the sectors without the need of an internal $j$; the internal exchange is the real-algebra device.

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

## Summary

A central $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ exchanges the sectors, $jA^{+}=A^{-}$ and $jA^{-}=A^{+}$; centrality with $\sigma(j)=j$ would preserve them. If $N$ is multiplicative, $N(jx)=\epsilon_j N(x)$ with $\epsilon_j=N(j)\in\{\pm1\}$, and a compatible positive definite $H$ is preserved by multiplication by $j$. In the biquaternion instance $j=i$ exchanges $\mathbb B_\Phi$ and $\mathbb B_\Psi$, negates $N$ and preserves $H$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $j$ | central element with $j^{2}=-1$ and $\sigma(j)=-j$ |
| $\epsilon_j=N(j)$ | sign of the norm under $j$ |
| $jA^{\pm}$ | exchanged sectors |

## Further Reading
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The finite-dimensional derivation.

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The sectors.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The unitary subgroup containing $j$.
- [The Four Forms of a Biquaternion Algebra](the-four-forms-and-their-algebraic-norms.html). The forms on $\mathbb B$.
- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The instance.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The dimension-free wing; the scalar exchange in a complex algebra.
