# __The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric__

## Introduction

The exterior square $\Lambda^{2}\mathbb{R}^{4}$ of $\mathbb{R}^{4}$ has dimension $6$ and carries the wedge-induced quadratic form of signature $(3,3)$, the Plücker form, which is defined by the volume form alone — no metric and no orientation. The decomposable bivectors form the Grassmannian $\operatorname{Gr}(2,4)$, which is thus the Klein quadric in $\mathbb{P}(\Lambda^{2}\mathbb{R}^{4})\cong\mathbb{P}^{5}$, a smooth quadric of dimension $4$. This article treats $\Lambda^{2}\mathbb{R}^{4}$, the Plücker form, the Klein quadric, the line geometry and the isomorphism $\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3)$. The space is *The n-Dimensional Real Vector Space* at $n=4$; the Grassmannians are *Grassmannians and Stiefel Manifolds*; the metric structure is *The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*.

## The Exterior Square and the Plücker Form

**The space.** $\Lambda^{2}\mathbb{R}^{4}$ has dimension $\binom{4}{2}=6$; a basis is $f_{tx}=e_t\wedge e_x$, $f_{ty}$, $f_{tz}$, $f_{xy}$, $f_{xz}$, $f_{yz}$. For $u,v\in\mathbb{R}^{4}$ the bivector $u\wedge v$ is a $2$-vector; the **decomposable** bivectors are those of the form $u\wedge v$ with $u,v$ independent.

**The Plücker form.** On $\Lambda^{2}\mathbb{R}^{4}$ the wedge product $\Lambda^{2}\times\Lambda^{2}\to\Lambda^{4}\cong\mathbb{R}$ (using the volume form only) is a symmetric bilinear form:
$$
\omega\wedge\eta=Q(\omega,\eta)\,e_t\wedge e_x\wedge e_y\wedge e_z .
$$
In the basis above $Q=e^{tx}\otimes e^{yz}-e^{ty}\otimes e^{xz}+e^{tz}\otimes e^{xy}$ in the dual: the matrix has signature $(3,3)$. Equivalently the quadratic form on $\Lambda^{2}$ is
$$
Q(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy},
$$
the **Plücker form**, the same quadratic form as the Pfaffian of a $2$-form.

**Properties.** The Plücker form is nondegenerate, symmetric, of inertia $(3,3)$; it is invariant under $\mathrm{SL}(4,\mathbb{R})$ acting on $\mathbb{R}^{4}$; for decomposable bivectors, $Q(u\wedge v,w\wedge z)=\det(u,v,w,z)$ and the **Plücker identity**
$$
(u\wedge v)\wedge(u\wedge v)=0\qquad\text{for every decomposable }u\wedge v ,
$$
and in coordinates the Plücker relation for $\omega=u\wedge v$ is
$$
\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy}=0 .
$$

## The Klein Quadric and the Grassmannian

**Theorem (Grassmannian as quadric).** The map
$$
\operatorname{Gr}(2,4)=\{2\text{-planes in }\mathbb{R}^{4}\}\longrightarrow \mathbb{P}(\Lambda^{2}\mathbb{R}^{4})\cong\mathbb{P}^{5},\qquad U\mapsto\mathbb{R}(u\wedge v)
$$
for a basis $(u,v)$ of $U$, is well defined (independent of the basis up to the determinant) and injective, with image the **Klein quadric**
$$
\operatorname{Gr}(2,4)\cong\{[\omega]\in\mathbb{P}^{5}:Q(\omega)=0\}.
$$

*Proof.* The class $[\omega]=[u\wedge v]$ depends only on the plane $U=\operatorname{span}(u,v)$ since a change of basis multiplies $u\wedge v$ by $\det\in\mathbb{R}^{\times}$. The Plücker identity shows that the image lies in the quadric. Conversely a nonzero decomposable bivector determines its support $U=\operatorname{span}(u,v)$; every nonzero isotropic bivector of the Plücker form is decomposable (a standard calculation with the three terms), giving the equality.

**The Klein correspondence.** A line $\ell$ in $\mathbb{P}^{3}=\mathbb{P}(\mathbb{R}^{4})$ is a $2$-plane $U\subset\mathbb{R}^{4}$, hence a point of $\operatorname{Gr}(2,4)$; the Klein quadric is the **space of lines of $\mathbb{P}^{3}$**, of dimension $4$ and degree $2$; two lines are incident exactly when the corresponding points are orthogonal for the Plücker form; in the correspondence the meeting of lines is given by $Q=0$.

**The isomorphism $\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3)$.** The Lie algebra $\mathfrak{so}(4)$ of the rotations of $\mathbb{R}^{4}$ is $6$-dimensional, isomorphic to $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$; the splitting is not intrinsic to the space without the metric, but the isomorphism is the compact real form. On $\Lambda^{2}\cong\mathbb{R}^{6}$ the Plücker form has signature $(3,3)$, so the orthogonal Lie algebra $\mathfrak{so}(3,3)$ is not what appears here; the relevant fact is the **exceptional isomorphism** of the compact form
$$
\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3),
$$
realised by the two self-dual and anti-self-dual $2$-forms once a Euclidean metric and an orientation are chosen (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

**The Hodge split versus the Plücker form.** The Hodge star needs a metric and an orientation and splits $\Lambda^{2}$ into the $+1$ and $-1$ eigenspaces (at $(4,0)$ and $(2,2)$); the Plücker form needs only the volume form and is the metric-independent structure. The two are different: the star is an operator, the Plücker form a quadratic form; at $(4,0)$ the star is an involution with eigenspaces of dimension $3$ and $3$, while $Q$ is a nondegenerate symmetric form of inertia $(3,3)$ on the same $6$-dimensional space, and no metric is needed to define $Q$.

## The Line Geometry and the Pictures

**The Plücker coordinates.** A line in $\mathbb{P}^{3}$ has Plücker coordinates $(p_{tx},p_{ty},p_{tz},p_{xy},p_{xz},p_{yz})$ satisfying the Plücker relation $p_{tx}p_{yz}-p_{ty}p_{xz}+p_{tz}p_{xy}=0$; the six coordinates up to scale with the relation give the line.

**The two families of planes.** A $2$-plane on the Klein quadric corresponds to a pencil of lines of $\mathbb{P}^{3}$ through a fixed point, or to the set of lines in a fixed plane; the two families of $2$-planes on the quadric are isomorphic to the two dual $\mathbb{P}^{3}$'s of points and planes of $\mathbb{P}^{3}$, the spinor geometry (*Twistor Spaces*).

**The conformal reading.** The Klein quadric $\{Q=0\}$ in $\mathbb{P}^{5}$ with $Q$ of signature $(3,3)$ is the compact real form of the complex quadric; the conformal compactification of the split space $\mathbb{R}^{2,2}$ is this quadric, and the complexified counterpart for Minkowski space $\mathbb{R}^{3,1}$ is the complex quadric of the twistor correspondence (*Twistor Spaces*).

**Summary.** $\Lambda^{2}\mathbb{R}^{4}$ has dimension $6$ and carries the Plücker form of signature $(3,3)$, determined by the volume form alone; the decomposable bivectors are the Klein quadric $Q=0$ in $\mathbb{P}^{5}$ and are $\operatorname{Gr}(2,4)$, the space of lines of $\mathbb{P}^{3}$; the isomorphism $\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ is the compact real form, related to the Hodge split of *The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*, which needs a metric and an orientation, while the Plücker form does not.
