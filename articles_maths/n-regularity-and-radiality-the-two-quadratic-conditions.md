# __N-Regularity and Radiality: The Two Quadratic Conditions__

## Introduction

The four strata are defined by two predicates, N-regularity $N(x)\neq0$ and radiality $\Delta(x)\neq0$. This article develops the two predicates as quadratic conditions: their values on scalar multiples, their independence, the discriminant identity in the biquaternion instance, and the examples that show neither implies the other. The definitions themselves are in [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html); the present article assumes them and does not restate the partition. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{-}$ is its material sector, $N$ is the algebra norm (non-degenerate quadratic form), and $p_x$ is the reduced polynomial of $x\in A^{-}$. In the degree-two case $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$ and $\Delta(x)=\tau(x)^{2}-4\nu(x)$.

## Scaling

**Proposition (homogeneity).** For $x\in A^{-}$ and $\lambda\in\mathbb R$, $N(\lambda x)=\lambda^{2}N(x)$ and, in the degree-two case, $\Delta(\lambda x)=\lambda^{2}\Delta(x)$. Hence both $N\neq0$ and $\Delta\neq0$ are invariant under multiplication by $\lambda\neq0$.

*Proof.* The first identity is the quadratic homogeneity of $N$. For the second, $(\lambda x)^{2}-\tau(\lambda x)(\lambda x)+\nu(\lambda x)=0$; the coefficients of the reduced polynomial of $\lambda x$ are $\tau(\lambda x)=\lambda\tau(x)$ and $\nu(\lambda x)=\lambda^{2}\nu(x)$ when the reduced polynomial is obtained by scaling the quadratic relation, so $\Delta(\lambda x)=\lambda^{2}\tau(x)^{2}-4\lambda^{2}\nu(x)=\lambda^{2}\Delta(x)$.

Consequently $\Sigma_{11}$ and $\Sigma_{00}$ are unions of rays through the origin, and $\Sigma_{10},\Sigma_{01}$ are unions of punctured rays. In the biquaternion instance this is the homogeneity of $N$ and $B^{2}$.

## Independence

The two conditions are logically independent: in the biquaternion material sector all four combinations occur. For $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$ one has $N(\tilde Q)=-q'_t{}^2+|\vec q|^{2}$ and $B^{2}(\tilde Q)=|\vec q|^{2}=-\Delta(\tilde Q)/4$.

| representative in $\mathbb B_\Phi$ | $N$ | $B^{2}=-\Delta/4$ | stratum |
| --- | --- | --- | --- |
| $2ie_t+\vec e_x$ | $-4+1=-3\neq0$ | $1\neq0$ | $\Sigma_{11}$ |
| $ie_t$ | $-1\neq0$ | $0$ | $\Sigma_{10}$ |
| $ie_t+\vec e_x$ | $-1+1=0$ | $1\neq0$ | $\Sigma_{01}$ |
| $0$ | $0$ | $0$ | $\Sigma_{00}$ |

Thus the N-regular-radial stratum is the generic open set; the N-regular-non-radial stratum is the non-zero real line $\mathbb R\,ie_t$ (where $\vec q=0$); the N-null-radial stratum is the light cone minus the origin; the N-null-non-radial stratum is $\{0\}$. No implication holds: $N\neq0$ does not force $\Delta\neq0$ (the element $ie_t$), and $\Delta\neq0$ does not force $N\neq0$ (the element $ie_t+\vec e_x$).

In an algebra with a positive definite norm and no non-radial non-zero elements, such as the quaternion material sector, the N-regular-non-radial and N-null-radial strata may be empty; this is a property of the instance, not of the definitions.

## The Discriminant Identity in the Biquaternion Instance

For $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$, the reduced quadratic polynomial is
$$
p_{\tilde Q}(\eta)=\eta^{2}-2\,\mathrm{Sc}(\tilde Q)\eta+N(\tilde Q)=\eta^{2}-2iq'_t\eta-q'_t{}^2+|\vec q|^{2},
$$
and its discriminant is
$$
\Delta(\tilde Q)=(2iq'_t)^{2}-4(-q'_t{}^2+|\vec q|^{2})=-4q'_t{}^2+4q'_t{}^2-4|\vec q|^{2}=-4|\vec q|^{2}=-4B^{2}.
$$
Thus radiality is $\vec q\neq0$, and the non-radial set is the real line $\mathbb R\,ie_t$ (with the origin included). On the full biquaternion algebra the identity reads $\Delta(\tilde Q)=-4B^{2}$ with $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, a complex quadratic form whose zero set is the complex non-radial cone of [The Discriminant and the Non-Radial Cone](the-discriminant-and-the-non-radial-cone.html).

The identity is the biquaternion instance of the general statement that $\Delta$ is the discriminant of the quadratic reduced polynomial; the coefficient $\tau(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$ is complex in this instance because the reduced polynomial is taken over the complex coefficient field of $\mathbb B$, not over $\mathbb R$. The general theory over $\mathbb R$ treats the coefficients as real in the degree-two case; the biquaternion coefficient $\mathrm{Sc}(\tilde Q)$ lies in $\mathbb C$ and is the specific feature of the complexified algebra.

## The Two Quadratic Conditions

N-Regularity is the non-vanishing of a quadratic form $N$: it is a non-degenerate quadric condition with N-null cone $\{N=0\}$. Radiality is the non-vanishing of the discriminant of the reduced polynomial: in the degree-two case it is the discriminant of a quadratic polynomial, hence a quadratic in the coefficients (though not a quadratic form on $A$ in general). The two are not proportional and not functionally related in general. The pair $(N,\Delta)$ is the complete list of quadratic predicates used in the four-strata partition.

## Summary

N-Regularity $N(x)\neq0$ and radiality $\Delta(x)\neq0$ are homogeneous of degree two under real scaling and independent in general. In the biquaternion material sector the four combinations occur: $\Sigma_{11}$ generic, $\Sigma_{10}$ the non-zero real line $\mathbb R ie_t$, $\Sigma_{01}$ the light cone minus the origin, and $\Sigma_{00}=\{0\}$. The identity $\Delta=-4B^{2}$ expresses radiality as the non-vanishing of the vector square; the reduced polynomial is the quadratic polynomial over $\mathbb C$ in that instance. The definitions are those of [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html); this article develops independence, scaling and the discriminant identity.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $N$ | algebra norm on $A$, restricted to $A^{-}$ |
| $\tau,\nu$ | coefficients of the reduced quadratic polynomial |
| $\Delta=\tau^{2}-4\nu$ | discriminant |
| $B^{2}$ | vector square; $\Delta=-4B^{2}$ on $\mathbb B$ |

## Further Reading

- [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html). The definitions and the partition.
- [The Discriminant and the Non-Radial Cone](the-discriminant-and-the-non-radial-cone.html). The non-radial set and the matrix case.
- [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html). The matrix discriminant.
- [Potency Classes and the Four Strata](potency-classes-and-the-four-strata.html). The classification by shapes.
