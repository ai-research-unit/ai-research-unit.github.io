# __The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ the alternating forms have dimensions $1,4,6,4,1$; the middle degree $\Lambda^{2}(\mathbb{R}^{4})^{*}$ is six-dimensional. Given a metric and an orientation, the Hodge star acts on the $2$-forms with square $+1$ for the inertias $(4,0)$ and $(2,2)$, splitting $\Lambda^{2}$ into the two three-dimensional halves of the self-dual and anti-self-dual forms; for the Lorentzian inertia $(3,1)$ the square is $-1$ and there is no real split. This article treats $\Lambda^{2}(\mathbb{R}^{4})^{*}$, the Hodge star, the self-dual split, the Pfaffian and the dependence on the metric and the orientation. The space is *The n-Dimensional Real Vector Space* at $n=4$; the forms are *Bilinear Forms*; the two- and three-dimensional cases are *The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*; the metric-independent structure is *The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*; the geometry is *The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*.

## The Alternating Forms

**The dimensions.** $\dim\Lambda^{k}(\mathbb{R}^{4})^{*}=\binom{4}{k}$: $1,4,6,4,1$. In the standard coordinates a basis of $\Lambda^{2}$ is $e^t\wedge e^x$, $e^t\wedge e^y$, $e^t\wedge e^z$, $e^x\wedge e^y$, $e^x\wedge e^z$, $e^y\wedge e^z$; the volume form is $\operatorname{vol}=e^t\wedge e^x\wedge e^y\wedge e^z=dt\wedge dx\wedge dy\wedge dz$, and $\Lambda^{3}$ has basis the contractions of $\operatorname{vol}$.

**The pairing on $\Lambda^{2}$.** The wedge product of two $2$-forms is a $4$-form, so $\Lambda^{2}$ is a vector space of dimension $6$ with a symmetric bilinear form
$$
\omega\wedge\eta=\bigl(\omega,\eta\bigr)\operatorname{vol},
$$
it is symmetric and nondegenerate; the Hodge star below is the operator defined from this pairing together with the metric and the volume form.

## The Hodge Star

**Definition.** Let $g$ be a nondegenerate symmetric bilinear form on $\mathbb{R}^{4}$ (inertia $(p,q)$, $p+q=4$) and $\operatorname{vol}$ a volume form (an orientation and the volume normalisation of $g$). The **Hodge star** $\star:\Lambda^{k}\to\Lambda^{4-k}$ is defined by
$$
\alpha\wedge\star\beta=g(\alpha,\beta)\operatorname{vol},\qquad \alpha,\beta\in\Lambda^{k},
$$
where $g$ is extended to $\Lambda^{k}$.

**The square.** On $\Lambda^{2}$ the square of the star is
$$
\star^{2}=(-1)^{k(n-k)+q}=(-1)^{4+q}=(-1)^{q}\quad\text{on }\Lambda^{2}\ (\text{for }n=4,\ k=2,\ \text{inertia }(p,q)).
$$
Thus $\star^{2}=+1$ for $q$ even — in particular for the Euclidean $(4,0)$ and for the split $(2,2)$ — and $\star^{2}=-1$ for the Lorentzian $(3,1)$.

**The involution at $(4,0)$.** For the Euclidean metric $\star^{2}=+1$ on $\Lambda^{2}$, so $\star$ is an involution and $\Lambda^{2}$ splits as the direct sum of its eigenspaces
$$
\Lambda^{2}=\Lambda^{2}_{+}\oplus\Lambda^{2}_{-},\qquad \star\alpha=\pm\alpha,\qquad \dim\Lambda^{2}_{\pm}=3,
$$
the **self-dual** and **anti-self-dual** $2$-forms. In the standard basis
$$
\alpha^{+}=e^t\wedge e^x+e^y\wedge e^z,\quad e^t\wedge e^y+e^z\wedge e^x,\quad e^t\wedge e^z+e^x\wedge e^y
$$
are self-dual and the forms with the corresponding minus signs are anti-self-dual.

**Why three and three.** The form $(\omega,\eta)=\omega\wedge\eta/\operatorname{vol}$ is symmetric nondegenerate on $\Lambda^{2}$ (dimension $6$) and the eigenspaces of the involution $\star$ are the two halves, each of dimension $3$; the split is the decomposition of the $6$-dimensional space into two $3$-dimensional subspaces, the $\mathrm{SO}(4)$-invariant decomposition.

**The exceptional isomorphism.** $\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3)$: the two factors act on the two halves $\Lambda^{2}_{\pm}$ by the standard three-dimensional representations, and the self-dual split is the geometric image of this isomorphism (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*).

## The Lorentzian and Split Cases

**At $(3,1)$.** For the Lorentzian metric $\star^{2}=-1$, so the star is a complex structure on $\Lambda^{2}$ and there is **no real** splitting into self-dual and anti-self-dual forms; the complexified $\Lambda^{2}\otimes\mathbb{C}$ splits into the $\pm i$-eigenspaces of the star, complex-dimensional $3$ each. This is the Hodge star of the Lorentzian metric of *The Euclidean and Lorentzian Metrics on $\mathbb{R}^{4}$*.

**At $(2,2)$.** For the split metric of inertia $(2,2)$ the star has $\star^{2}=+1$ and the real split exists again; the two halves are the self-dual and anti-self-dual forms of the split signature, and the geometry is *The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*.

**The dependence on the auxiliary data.** The Hodge star depends on the metric $g$ and the volume form; the decomposition into $\Lambda^{2}_{\pm}$ depends on the conformal class of the metric (the star is invariant under the conformal rescaling of the metric in dimension $4$, when the volume form is rescaled accordingly: $\star$ is conformally invariant on $2$-forms in the middle dimension), and on the orientation. Reversing the orientation replaces $\star$ by $-\star$ and exchanges $\Lambda^{2}_{+}$ and $\Lambda^{2}_{-}$.

## The Pfaffian

**Definition.** For a $2$-form $\omega\in\Lambda^{2}(\mathbb{R}^{4})^{*}$,
$$
\omega\wedge\omega=\operatorname{Pf}(\omega)\operatorname{vol},\qquad \operatorname{Pf}(\omega)\in\mathbb{R},
$$
the **Pfaffian**; in a basis $\omega=\sum_{i<j}\omega_{ij}e^{i}\wedge e^{j}$, $\operatorname{Pf}(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy}$.

**The properties.** The Pfaffian is a quadratic form on $\Lambda^{2}$ of inertia $(3,3)$; it is the invariant of the $2$-form under $\mathrm{SL}(4,\mathbb{R})$ and is independent of the metric and the orientation; it is the square root of the determinant of the antisymmetric matrix of $\omega$: $\det(\omega_{ij})=\operatorname{Pf}(\omega)^{2}$. The split of $\Lambda^{2}$ of the previous paragraphs is the metric-and-orientation split; the Pfaffian is the metric-independent structure (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*).

**Summary.** $\Lambda(\mathbb{R}^{4})^{*}$ has dimensions $1,4,6,4,1$; the Hodge star of a metric and a volume form acts on $\Lambda^{2}$ with square $+1$ for the inertias $(4,0)$ and $(2,2)$ and $-1$ for $(3,1)$; at $(4,0)$ it gives the split $\Lambda^{2}=\Lambda^{2}_{+}\oplus\Lambda^{2}_{-}$ into the self-dual and anti-self-dual $2$-forms of dimension $3$ each, the image of $\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3)$; at $(3,1)$ there is no real split; the Pfaffian $\omega\wedge\omega=\operatorname{Pf}(\omega)\operatorname{vol}$ is the metric-independent quadratic form of inertia $(3,3)$.
