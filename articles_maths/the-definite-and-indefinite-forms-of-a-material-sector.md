# __The Definite and Indefinite Forms of a Material Sector__

## Introduction

The material sector carries two quadratic forms of different character: the definite form $H^{-}$ and the norm $N^{-}$, which is definite or indefinite according to the signature. This article fixes the sign conventions, writes the opposite forms $P=-H^{-}$ and $-N^{-}$, gives the common sign table, and states what the combinations $H\pm N$ do and do not recover. The general statements use only the two forms; the biquaternion identities are recorded as an instance. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{-}$ is its material sector of dimension $m$, $H$ is positive definite on $A$, and $N$ is a non-degenerate quadratic form. The restrictions are $H^{-}$ and $N^{-}$; they are abbreviated $H$ and $N$ when the sector is clear.

## The Four Forms on the Sector

On $A^{-}$ the two basic forms give four quadratic functions:
$$
H,\qquad P=-H,\qquad N,\qquad -N.
$$
$H$ is positive definite; $P=-H$ is negative definite; $N$ has inertia $(p,q)$ on the non-degenerate part and $-N$ has inertia $(q,p)$. There is no further independent form in the general theory. The forms $P$ and $-N$ are obtained by the sign flip and are not new primitives; the names $P$ (plain form) and the biquaternion Krein form $\mathrm{Kr}$ are used when an algebra carries a second involution that identifies them with a fourth product form. On the biquaternion material sector $P=-H$ and $\mathrm{Kr}=-N$; the general construction is [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html).

## The Sign Table

| form | value on a generic element | inertia | null set |
| --- | --- | --- | --- |
| $H$ | positive definite | $(m,0)$ | $\{0\}$ |
| $P=-H$ | negative definite | $(0,m)$ | $\{0\}$ |
| $N$ | indefinite or definite | $(p,q)$ | null cone $\mathcal N^{-}$ |
| $-N$ | opposite indefinite or definite | $(q,p)$ | same null cone |

In the biquaternion instance the four forms of the full algebra restrict to $\mathbb B_\Phi$ as
$$
H(\tilde Q)=q'_t{}^2+|\vec q|^{2},\quad
P(\tilde Q)=-(q'_t{}^2+|\vec q|^{2}),\quad
N(\tilde Q)=-q'_t{}^2+|\vec q|^{2},\quad
\mathrm{Kr}(\tilde Q)=q'_t{}^2-|\vec q|^{2}=-N(\tilde Q).
$$
Thus the definite pair $(H,P)$ and the indefinite pair $(N,\mathrm{Kr})$ differ by a single sign on the sector. The sign is not an identity on the full algebra: on $\mathbb B_\Psi$ one has $\mathrm{Kr}=N$ and $P=H$, as computed in [The Four Forms and Their Algebraic Norms](the-four-forms-and-their-algebraic-norms.html).

## The Combinations H ± N

The combinations $H+N$ and $H-N$ are quadratic forms on $A^{-}$. If $N$ is a scalar multiple of $H$, say $N=cH$ with $c>0$, then $H+N=(1+c)H$ is positive definite for every $c>0$, while $H-N=(1-c)H$ is positive definite for $c<1$, negative definite for $c>1$, and degenerates at $c=1$. In the indefinite case, $H+N$ and $H-N$ need not have a definite sign and do not in general recover coordinates.

When $H$ and $N$ are simultaneously diagonalisable with respect to the $H$-inner product, in an orthogonal basis in which both are diagonal,
$$
H(x)=\sum x_i^{2},\qquad N(x)=\sum \lambda_i x_i^{2},
$$
one has $H+N=\sum(1+\lambda_i)x_i^{2}$ and $H-N=\sum(1-\lambda_i)x_i^{2}$; the eigenspaces of the $H$-self-adjoint operator $T=H^{-1}N$ are the common diagonal blocks, and the two combinations isolate the signs of $1\pm\lambda_i$ rather than the coordinates themselves. To recover individual coordinates one needs a further splitting of the eigenspaces, which is additional data.

In the biquaternion material sector the forms $H$ and $N$ are already diagonal in the coordinates $(q'_t,\vec q)$:
$$
H+N=2|\vec q|^{2},\qquad H-N=2q'_t{}^2.
$$
Thus $H+N$ recovers the vector part and $H-N$ the scalar part up to the factor $2$ and the square; the square roots give $|\vec q|$ and $|q'_t|$ with their signs lost. This is the coordinate recovery special to that decomposition, not a general identity. The biquaternion formulas are in [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html).

## Definable and Indefinite Cases

- **Positive definite norm.** If $N$ is positive definite on $A^{-}$, then $H$ and $N$ are both positive definite; the null cone is $\{0\}$; every non-zero element is regular; in the quaternion case only $\Sigma_{11}$ and $\Sigma_{00}$ are non-empty.
- **Indefinite norm.** If $N$ has signature $(p,q)$ with $p,q>0$, the null cone is the cone of [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html), and the two level sets have the hyperboloid topology described there.
- **Degenerate restriction.** If $N$ has a non-zero radical on $A^{-}$, replace $A^{-}$ by $A^{-}/\operatorname{rad}(N^{-})$ for the signature statements; the radical is the totally null part and the induced form is non-degenerate.

## Summary

On a material sector the two basic forms produce $H$ (positive definite), $P=-H$ (negative definite), $N$ (inertia $(p,q)$) and $-N$ (inertia $(q,p)$). They are sign companions, not four independent structures. The combinations $H\pm N$ recover the positive and negative directions of $N$ relative to $H$ only when the two forms are simultaneously diagonalisable with additional spectral decomposition; in the biquaternion material sector they give $2|\vec q|^{2}$ and $2q'_t{}^2$. The definite case has null cone $\{0\}$; the indefinite case has the hyperboloid level sets and the cone.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $H$ | positive definite form on $A^{-}$ |
| $P=-H$ | negative definite companion |
| $N$ | norm of inertia $(p,q)$ |
| $H\pm N$ | combinations; diagonal only in special decompositions |

## Further Reading

- [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html). The restrictions and polar forms.
- [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html). Inertia and Sylvester's law.
- [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html). The level sets of $N$.
- [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html). The indefinite companion and its symmetry.
