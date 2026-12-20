# __The Quadrics of $\mathbb{C}^{3}$ and the Segre Embedding__

## Introduction

This article treats the quadrics of $\mathbb{C}^{3}$ by rank and signature, the rank stratification of the bilinear forms on $\mathbb C^{3}$, the smooth conic in $\mathbb{CP}^{2}$ as $\mathbb{CP}^{1}$, and the Segre embedding $\mathbb{CP}^{1}\times\mathbb{CP}^{1}\hookrightarrow\mathbb{CP}^{3}$ together with the Veronese embedding of $\mathbb{CP}^{1}$ into $\mathbb{CP}^{2}$. The space is *The Complex Three-Dimensional Space*; the bilinear forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*; the conic is *The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$*; the tensor square is *The Tensor Square of $\mathbb{C}^{3}$*. The general theory is *Quadrics* and *Segre and Veronese Embeddings*.

**A quadratic form on $\mathbb C^{3}$ is classified by its rank $r$; the smooth conic in $\mathbb{CP}^{2}$ is the projectivisation of a nondegenerate form and is a copy of $\mathbb{CP}^{1}$; the Segre embedding realises $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ as a smooth quadric surface in $\mathbb{CP}^{3}$.**

## Rank Stratification of the Quadrics

**The complex quadratic forms on $\mathbb C^{3}$ form a symmetric square of dimension $6$; over $\mathbb C$ the rank classifies them, and the projectivised rank strata are open in each rank.**

**Definition.** A **quadric** in $\mathbb C^{3}$ is the zero set $Q_{v}=\{x\in\mathbb C^{3}:v(x)=0\}$ of a nonzero quadratic form $v\in\operatorname{Sym}^{2}(\mathbb C^{3})^{\ast}$; in $\mathbb{CP}^{2}$ it is the projective quadric of a nonzero form, of degree $2$ when the form is nondegenerate.

**Proposition (rank stratification).** Over $\mathbb C$ a quadratic form on $\mathbb C^{3}$ is equivalent under $\mathrm{GL}_{3}(\mathbb C)$ to $x_{1}^{2}+x_{2}^{2}+x_{3}^{2}$ (rank $3$), to $x_{1}^{2}+x_{2}^{2}$ (rank $2$), or to $x_{1}^{2}$ (rank $1$). The projective quadric is:
- a smooth conic $\cong\mathbb{CP}^{1}$ for rank $3$;
- a pair of distinct lines through a point for rank $2$;
- a double line for rank $1$.

*Proof.* The classification of symmetric bilinear forms over an algebraically closed field is by rank; the zero sets of the normal forms are as displayed. For rank $3$ the conic is smooth, and a smooth plane conic is a rational curve of degree $2$, hence $\mathbb{CP}^{1}$; the rank-$2$ form factors as $x_{1}^{2}+x_{2}^{2}=(x_{1}+ix_{2})(x_{1}-ix_{2})$, giving two lines.

**Theorem (Segre embedding).** The map
$$
\mathbb{CP}^{1}\times\mathbb{CP}^{1}\longrightarrow\mathbb{CP}^{3},\qquad
([s:t],[u:v])\longmapsto[su:sv:tu:tv]
$$
is a biholomorphism onto the smooth quadric surface
$$
X_{0}X_{3}-X_{1}X_{2}=0
$$
in $\mathbb{CP}^{3}$. In particular $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ is a smooth quadric surface, and its two rulings are the images of the two families of lines.

*Proof.* The map is well defined because the four products are bilinear in $(s,t)$ and $(u,v)$ and do not vanish simultaneously; its image satisfies the displayed relation, and conversely every point with $X_{0}X_{3}=X_{1}X_{2}\neq0$ can be written as displayed. The inverse is regular on the quadric; the two rulings are the images of the two factors.

**Remark (the Veronese embedding).** The tensor square $\operatorname{Sym}^{2}(\mathbb C^{2})$ has dimension $3$ and the Veronese map
$$
\mathbb{CP}^{1}\longrightarrow\mathbb{CP}^{2},\qquad [s:t]\longmapsto[s^{2}:st:t^{2}],
$$
embeds $\mathbb{CP}^{1}$ as the smooth conic $XZ-Y^{2}=0$; this is the dual picture to the Segre embedding and is the source of the identification of the conic in $\mathbb{CP}^{2}$ with $\mathbb{CP}^{1}$.

## Summary

- Nonzero quadratic forms on $\mathbb C^{3}$ have complex rank $1,2,3$; their projective quadrics are a double line, a pair of lines, and a smooth conic $\cong\mathbb{CP}^{1}$.
- The Segre embedding realises $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ as the smooth quadric $X_{0}X_{3}-X_{1}X_{2}=0$ in $\mathbb{CP}^{3}$, with the two rulings from the two factors.
- The Veronese embedding $[s:t]\mapsto[s^{2}:st:t^{2}]$ realises $\mathbb{CP}^{1}$ as a smooth conic in $\mathbb{CP}^{2}$.

## Further Reading

- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c3.html), for the forms.
- [The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$](the-isotropic-cone-of-the-bilinear-form-on-c3.html), for the rank-3 cone.
- [The Tensor Square of $\mathbb{C}^{3}$](the-tensor-square-of-c3.html), for the Veronese source.
- *Quadrics*, for the general theory.
