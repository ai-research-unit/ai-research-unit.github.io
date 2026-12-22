# __The Null Cone and the Level Sets of the Norm__

## Introduction

The zero set of the norm $N$ on a material sector is the null cone; the other level sets $N(x)=c$ are the hyperboloids of the indefinite quadratic form. This article describes the level sets and the cone for a non-degenerate quadratic form of signature $(p,q)$, their dimensions, their component counts, their link at the apex and their singular locus. It is the general form of the biquaternion article [The Squaring Map, the Level Sets of $N$ and the Topology of the Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html), with the coordinate geometry replaced by the orthogonal normal form of $N$. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $V=A^{-}$ is the material sector of $(A,\sigma)$, of dimension $m$, and $N$ is a non-degenerate quadratic form on $V$. The null cone is
$$
\mathcal N^{-}=\{x\in V\setminus\{0\}:N(x)=0\}.
$$
If $N$ is degenerate with radical $R$, the statements below apply to the induced non-degenerate form on $V/R$; the cone is $R$ added to the inverse image of the cone of the quotient.

## The Orthogonal Normal Form

By Sylvester's law of inertia, in an orthogonal basis of $V$,
$$
N(x)=\sum_{i=1}^{p}x_i^{2}-\sum_{j=1}^{q}x_j^{2}=|u|^{2}-|v|^{2},
\qquad x=u+v,\quad u\in\mathbb R^p,\ v\in\mathbb R^q,
$$
with $p+q=m$ and $p,q\ge0$. The form is definite when $pq=0$ and indefinite when $p,q>0$. In the definite case $\mathcal N^{-}$ is empty; the case of interest for the non-trivial cone is indefinite. The inertia and the Witt index are [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html).

## The Level Sets

**Proposition (smoothness).** For every $c\neq0$ the level set $N^{-1}(c)$ is a smooth closed hypersurface of $V$ of dimension $m-1$.

*Proof.* The differential of $N$ at $x$ is $dN_x(h)=2b_N(x,h)$. Because $b_N$ is non-degenerate, $dN_x=0$ exactly when $x=0$; but $N(0)=0\neq c$, so $0\notin N^{-1}(c)$ and the gradient never vanishes on the level set. The regular-value theorem gives a smooth hypersurface. $\square$

**Proposition (the hyperboloids).** Assume $p,q>0$.
- For $c>0$, the level set $N^{-1}(c)$ is diffeomorphic to $S^{p-1}\times\mathbb R^q$; it has two components if $p=1$ and is connected if $p\ge2$.
- For $c<0$, the level set $N^{-1}(c)$ is diffeomorphic to $\mathbb R^p\times S^{q-1}$; it has two components if $q=1$ and is connected if $q\ge2$.

*Proof.* Write $c>0$. The equation $|u|^{2}-|v|^{2}=c$ forces $u\neq0$ and gives $|u|=\sqrt{c+|v|^{2}}$. The map $(v,a)\mapsto(\sqrt{c+|v|^{2}}\,a,v)$ is a diffeomorphism $\mathbb R^q\times S^{p-1}\to N^{-1}(c)$. The component count is the component count of $S^{p-1}$. The case $c<0$ is the same with the roles of $u$ and $v$ interchanged. $\square$

In particular, for the Lorentzian signature $(p,q)=(3,1)$ the level $N=-m^{2}<0$ is a two-sheeted hyperboloid, the level $N=s^{2}>0$ is a connected one-sheeted hyperboloid, and the level $N=0$ is the double cone; these are the biquaternion level sets translated into the normal form.

## The Null Cone

**Proposition (the parametrisation of the cone).** Assume $p,q>0$. Then every point of $\mathcal N^{-}$ has $u\neq0$ and $v\neq0$ and can be written uniquely as
$$
(u,v)=(t a,t b),\qquad t>0,\quad a\in S^{p-1},\quad b\in S^{q-1}.
$$
Hence
$$
\mathcal N^{-}\cong S^{p-1}\times S^{q-1}\times\mathbb R_{>0},
$$
and the number of connected components is the number of components of $S^{p-1}\times S^{q-1}$: four if $p=q=1$, two if $\min(p,q)=1$ and $\max(p,q)>1$, and one if $p,q\ge2$.

*Proof.* If $u=0$ then $-|v|^{2}=0$ gives $v=0$, contrary to $x\neq0$; similarly $v\neq0$. Put $t=|u|=|v|>0$, $a=u/t$, $b=v/t$. Conversely any such data gives a null point, so the map is a bijection and a homeomorphism, with analytic inverse off the apex. The component count follows from the connectedness of the spheres. $\square$

Thus the biquaternion cone of signature $(3,1)$ has two components (the future and past sheets), while a form of signature $(2,2)$ has a connected cone minus the apex.

**Singular locus.** In the indefinite case, as an algebraic cone, $\{N=0\}$ is singular at the origin when $m\ge2$: the gradient of $N$ is $2b_N(x,-)$, which vanishes at $x=0$ and only there. The punctured cone is smooth. The link of the cone at the apex is the product $S^{p-1}\times S^{q-1}$, the base of the product parametrisation. The topology of the cone and its complement is [The Topology of the Null Cone](the-topology-of-the-null-cone.html).

## Relation to Regularity

When $N$ is the algebra norm, $\mathcal N^{-}\cup\{0\}$ is exactly the set of non-regular elements of $A^{-}$, so the null cone is the first boundary in the four-strata partition of [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). In the biquaternion material sector $N(\tilde Q)=-q'_t{}^2+|\vec q|^{2}$ has signature $(3,1)$ and the cone is $\{q'_t{}^2=|\vec q|^{2}\}$.

## Summary

For a non-degenerate quadratic form of signature $(p,q)$ on the material sector, the non-zero level sets are smooth hypersurfaces: for $c>0$ they are $S^{p-1}\times\mathbb R^q$ and for $c<0$ they are $\mathbb R^p\times S^{q-1}$. The null cone minus the origin is $S^{p-1}\times S^{q-1}\times\mathbb R_{>0}$, with four, two or one component according as $(p,q)=(1,1)$, $\min(p,q)=1<\max(p,q)$, or $p,q\ge2$. The apex is the only singular point of the cone when $m\ge2$. The cone is the non-regular locus when $N$ is the algebra norm.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $V=A^{-}$ | material sector |
| $N$ | non-degenerate quadratic form of signature $(p,q)$ |
| $\mathcal N^{-}$ | null cone $\{N=0\}\setminus\{0\}$ |
| $N^{-1}(c)$ | level set of $N$ at $c$ |
| $S^{p-1}\times S^{q-1}$ | link of the cone at the apex |

## Further Reading

- [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html). Sylvester inertia and the normal form.
- [The Topology of the Null Cone](the-topology-of-the-null-cone.html). The topology of the cone and its complement.
- [The Squaring Map, the Level Sets of $N$ and the Topology of the Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The biquaternion instance.
- [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). The non-regular locus in the four-strata partition.
