# __The Exterior Powers on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ the exterior powers have dimensions $1,4,6,4,1$ in degrees $0,1,2,3,4$: the exterior algebra has dimension $16$, the degree $2$ part is six-dimensional and carries the Plücker form and the star split, and the top part is one-dimensional and gives the determinant as the $4$-dimensional volume. This article treats the exterior square, the degrees and the Hodge star, the volume and the determinant. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *Exterior Powers*; the form versions are *The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric* and *The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*.

## The Exterior Square

**Definition.** $\Lambda^{2}(\mathbb{R}^{4})$ is the quotient of $\mathbb{R}^{4}\otimes\mathbb{R}^{4}$ by $u\otimes u=0$; equivalently the alternating tensors $\{w:\tau w=-w\}$, of dimension $\binom{4}{2}=6$. A basis is $e_{i}\wedge e_{j}$ for $i<j$:
$$
e_t\wedge e_x,\ e_t\wedge e_y,\ e_t\wedge e_z,\ e_x\wedge e_y,\ e_x\wedge e_z,\ e_y\wedge e_z.
$$

**The wedge.** For $u,v\in\mathbb{R}^{4}$ the coordinate expansion is
$$
u\wedge v=\sum_{i<j}(u_{i}v_{j}-u_{j}v_{i})\,e_{i}\wedge e_{j},
$$
bilinear and alternating; $u\wedge v=0$ iff $u,v$ are linearly dependent.

**Decomposability and the Plücker relation.** A $2$-vector $\omega\in\Lambda^{2}\mathbb{R}^{4}$ is decomposable iff $\omega\wedge\omega=0$. Since $\Lambda^{4}\mathbb{R}^{4}$ is one-dimensional, $\omega\wedge\omega$ is a quadratic form on $\Lambda^{2}$: the **Plücker form**, of signature $(3,3)$ in the basis above; the decomposable elements are its null cone, and the projective decomposable elements form the Klein quadric in $\mathbb{P}^{5}$ (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*). At $n=4$ not every $2$-vector is decomposable: this is the new phenomenon absent at $n=3$.

**The star and the split.** Given a metric of inertia $(p,q)$ and a volume form, the Hodge star on $\Lambda^{2}(\mathbb{R}^{4})^{*}$ has square $(-1)^{q}$: at $(4,0)$ and $(2,2)$ it splits the $6$-dimensional space into $\Lambda^{2}_{+}\oplus\Lambda^{2}_{-}$ of dimensions $3+3$; at $(3,1)$ its square is $-1$ and it is a complex structure (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

## The Exterior Algebra and the Hodge Star

**The degrees.** $\Lambda^{0}=\mathbb{R}$, $\Lambda^{1}=\mathbb{R}^{4}$, $\Lambda^{2}$ of dimension $6$, $\Lambda^{3}$ of dimension $4$, $\Lambda^{4}$ of dimension $1$, and $\Lambda^{p}=0$ for $p>4$:
$$
\Lambda(\mathbb{R}^{4})=\Lambda^{0}\oplus\Lambda^{1}\oplus\Lambda^{2}\oplus\Lambda^{3}\oplus\Lambda^{4},\qquad \dim=1+4+6+4+1=16=2^{4}.
$$

**The Hodge star.** With the Euclidean metric and the standard orientation, $\star$ maps $\Lambda^{p}$ to $\Lambda^{4-p}$: $\star1$ is the volume form; $\star(e_t)=e_x\wedge e_y\wedge e_z$ and cyclically; $\star$ on $\Lambda^{2}$ maps $e_t\wedge e_x\mapsto e_y\wedge e_z$ cyclically with the sign making $\star^{2}=+1$ (Euclidean); hence $\Lambda^{2}=\Lambda^{2}_{+}\oplus\Lambda^{2}_{-}$ with $\Lambda^{2}_{\pm}=\{\omega:\star\omega=\pm\omega\}$, each of dimension $3$, and $\Lambda^{3}\cong\Lambda^{1}$, so $\Lambda^{3}$ is identified with the dual (the metric and the volume form give the identification).

**The top degree and the determinant.** $\Lambda^{4}(\mathbb{R}^{4})$ is one-dimensional, spanned by $e_t\wedge e_x\wedge e_y\wedge e_z$; for $u,v,w,z$,
$$
u\wedge v\wedge w\wedge z=\det(u,v,w,z)\,e_t\wedge e_x\wedge e_y\wedge e_z.
$$
The determinant is the action on $\Lambda^{4}$: for $A\in\operatorname{End}(\mathbb{R}^{4})$, $(Au)\wedge(Av)\wedge(Aw)\wedge(Az)=(\det A)\,u\wedge v\wedge w\wedge z$. The choice of the generator is the orientation, and the volume of the parallelepiped is $|\det(u,v,w,z)|$.

**The Poisson duality.** The wedge pairing $\Lambda^{p}\times\Lambda^{4-p}\to\Lambda^{4}\cong\mathbb{R}$ is nondegenerate for every $p$: $\dim\Lambda^{p}=\dim\Lambda^{4-p}$ ($1,4,6,4,1$), and the Hodge star provides the explicit isomorphism; in particular $\Lambda^{3}\cong(\Lambda^{1})^{*}$ and $\Lambda^{2}\cong(\Lambda^{2})^{*}$ through the volume form.

## The Exterior Algebra and the Forms

**The forms.** $(\Lambda^{p}\mathbb{R}^{4})^{*}\cong\Lambda^{p}(\mathbb{R}^{4})^{*}$: the $1$-forms have dimension $4$, the $2$-forms $6$ (the alternating bilinear forms, identified with $\mathfrak{so}(4)$ after a Euclidean form), the $3$-forms $4$, the $4$-forms $1$ (the volume form). At $(3,1)$ the star on $2$-forms is a complex structure; at $(2,2)$ the $2$-forms split into two real $3$-dimensional parts (*The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*).

**The differential operators.** On $\mathbb{R}^{4}$ the exterior derivative $d:\Omega^{p}\to\Omega^{p+1}$ satisfies $d^{2}=0$, giving the complex $\Omega^{0}\to\Omega^{1}\to\Omega^{2}\to\Omega^{3}\to\Omega^{4}$; with the metric, $\delta=\pm\star d\star$ and the Hodge Laplacian $\Delta=d\delta+\delta d$ act on each degree. The divergence, gradient and curl of $\mathbb{R}^{3}$ have $4$-dimensional analogues in $d$ and $\delta$ (*Differential Calculus on $\mathbb{R}^{4}$*).

**Summary.** On $\mathbb{R}^{4}$ the exterior algebra has dimension $16$, with dimensions $1,4,6,4,1$; $\Lambda^{2}$ is six-dimensional and carries the Plücker form of signature $(3,3)$ and the split into self-dual and anti-self-dual halves at $(4,0)$ and $(2,2)$, with the star square $-1$ at $(3,1)$; $\Lambda^{4}$ is one-dimensional and gives the determinant and the volume form.
