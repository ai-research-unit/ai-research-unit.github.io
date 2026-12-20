# __The Quadrics of $\mathbb{C}^{2}$ and the Segre Embedding__

## Introduction

This article treats the quadrics of $\mathbb C^{2}$ by rank, the classification of the bilinear forms on $\mathbb C^{2}$, the Segre embedding $\mathbb{CP}^{1}\times\mathbb{CP}^{1}\hookrightarrow\mathbb{CP}^{3}$, and the Veronese embedding of $\mathbb{CP}^{1}$ into $\mathbb{CP}^{2}$. The space is *The Complex Two-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$*; the projective line is *The Complex Projective Space $\mathbb{CP}^{1}$*; the tensor square is *The Tensor Square of $\mathbb{C}^{2}$*. The general theory is *Quadrics* and *Segre and Veronese Embeddings*.

**A quadratic form on $\mathbb C^{2}$ has rank $0,1$ or $2$; the projective quadric is a double line for rank $1$ and a pair of points for rank $2$. The Segre embedding realises $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ as a smooth quadric surface in $\mathbb{CP}^{3}$; the Veronese embedding realises $\mathbb{CP}^{1}$ as a smooth conic in $\mathbb{CP}^{2}$.**

## Quadrics and the Rank Stratification

**Over $\mathbb C$, a quadratic form on $\mathbb C^{2}$ is classified by its rank.**

**Definition.** A **quadric** in $\mathbb C^{2}$ is the zero set of a nonzero quadratic form $v\in\operatorname{Sym}^{2}(\mathbb C^{2})^{\ast}$; a **projective quadric** in $\mathbb{CP}^{1}$ is the zero set of a nonzero binary quadratic form.

**Proposition (rank stratification).** Over $\mathbb C$ every nonzero quadratic form on $\mathbb C^{2}$ is equivalent under $\mathrm{GL}_{2}(\mathbb C)$ to $x_{1}^{2}+x_{2}^{2}$ (rank $2$) or to $x_{1}^{2}$ (rank $1$). The zero set is respectively a pair of distinct lines through the origin and a double line; in $\mathbb{CP}^{1}$ the projective quadric is a pair of distinct points (rank $2$) or a double point (rank $1$), and every pair of points in $\mathbb{CP}^{1}$ arises this way.

*Proof.* Over an algebraically closed field symmetric bilinear forms are classified by rank; in rank $2$ the form factors as $(x_{1}+ix_{2})(x_{1}-ix_{2})$, giving two lines, and in rank $1$ it is a square. The projective zero set of a product of two distinct linear forms is the two corresponding points of $\mathbb{CP}^{1}$.

## The Segre Embedding

**The Segre embedding $\mathbb{CP}^{1}\times\mathbb{CP}^{1}\hookrightarrow\mathbb{CP}^{3}$ is a biholomorphism onto a smooth quadric surface with two rulings.**

**Theorem (Segre embedding).** The map
$$
\mathbb{CP}^{1}\times\mathbb{CP}^{1}\longrightarrow\mathbb{CP}^{3},\qquad
([s:t],[u:v])\longmapsto[su:sv:tu:tv]
$$
is a biholomorphism onto the smooth quadric surface
$$
X_{0}X_{3}-X_{1}X_{2}=0
$$
in $\mathbb{CP}^{3}$. The images of the two factors are the two rulings by lines.

*Proof.* The map is well defined because the four products are bilinear and not all zero; its image satisfies the displayed relation. Conversely every point with $X_{0}X_{3}=X_{1}X_{2}\neq0$ is of the displayed form, and the inverse is regular on the quadric; restricting one factor gives the two families of lines.

## The Veronese Embedding

**The Veronese map embeds $\mathbb{CP}^{1}$ as a smooth conic in $\mathbb{CP}^{2}$.**

**Theorem (Veronese embedding).** The map
$$
\mathbb{CP}^{1}\longrightarrow\mathbb{CP}^{2},\qquad [s:t]\longmapsto[s^{2}:st:t^{2}]
$$
is a biholomorphism onto the smooth conic $XZ-Y^{2}=0$ in $\mathbb{CP}^{2}$.

*Proof.* The three coordinates are the coefficients of the three monomials of degree $2$ and do not vanish simultaneously for $(s,t)\neq0$; the image satisfies $XZ=Y^{2}$ and the inverse is regular on the conic, with $[s:t]$ recovered from $[X:Y:Z]$ by $[X:Y]$ or $[Y:Z]$.

## Summary

- Nonzero quadratic forms on $\mathbb C^{2}$ have rank $1$ or $2$; the projective quadric in $\mathbb{CP}^{1}$ is a double point or a pair of points.
- The Segre embedding realises $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ as the smooth quadric $X_{0}X_{3}-X_{1}X_{2}=0$ in $\mathbb{CP}^{3}$.
- The Veronese embedding realises $\mathbb{CP}^{1}$ as the smooth conic $XZ-Y^{2}=0$ in $\mathbb{CP}^{2}$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the carrier.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c2.html), for the bilinear forms.
- [The Tensor Square of $\mathbb{C}^{2}$](the-tensor-square-of-c2.html), for the tensor source.
- *Quadrics*, for the general theory.
