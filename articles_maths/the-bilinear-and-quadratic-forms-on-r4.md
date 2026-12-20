# __The Bilinear and Quadratic Forms on $\mathbb{R}^{4}$__

## Introduction

A bilinear form on $\mathbb{R}^{4}$ is a $4\times4$ matrix ($16$-dimensional), split as $10+6$ into the symmetric forms and the alternating forms. The nondegenerate symmetric forms have the five inertias $(4,0)$, $(3,1)$, $(2,2)$, $(1,3)$, $(0,4)$; the alternating forms are the $2$-forms, on which a metric and a volume form define the Hodge star. This article treats the classification at $n=4$, the quadratic forms, the isotropic cones and the alternating forms. The space is *The n-Dimensional Real Vector Space* at $n=4$; the general theory is *Bilinear Forms* and *Quadratic Forms and Polarisation*; the alternating forms are *The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$* and *The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*.

## Bilinear Forms

**Definition and dimensions.** A bilinear form $b$ on $\mathbb{R}^{4}$ is a $4\times4$ matrix $B=(b(e_{i},e_{j}))$ with $b(x,y)=x^{T}By$; $\dim\operatorname{Bil}(\mathbb{R}^{4})=16$, with the congruence $B\mapsto P^{T}BP$, and
$$
\operatorname{Bil}(\mathbb{R}^{4})=\operatorname{Sym}^{2}(\mathbb{R}^{4})^{*}\oplus\Lambda^{2}(\mathbb{R}^{4})^{*},\qquad 16=10+6.
$$

**The symmetric forms: inertia.** The nondegenerate symmetric forms on $\mathbb{R}^{4}$ are classified by the inertia $(p,q)$, $p+q=4$:
$$
(4,0),\quad (3,1),\quad (2,2),\quad (1,3),\quad (0,4),
$$
with the normal forms $\sum_{i=1}^{p}x_{i}^{2}-\sum_{i=p+1}^{4}x_{i}^{2}$; the degenerate cases have rank $3$, $2$, $1$, $0$. The sign of $\det B$ is $(-1)^{q}$: positive for $q$ even ($(4,0)$, $(2,2)$, $(0,4)$), negative for $q$ odd ($(3,1)$, $(1,3)$). The **Lorentzian** case $(3,1)$ and the **hyperbolic** case $(2,2)$ are the two indefinite types of geometry; see *The Euclidean Metric on $\mathbb{R}^{4}$*, *The Lorentzian Metric on $\mathbb{R}^{3,1}$* and *The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*.

**The isometry groups.** The positive definite form gives $\mathrm{O}(4)$ (dimension $6$) and $\mathrm{SO}(4)$; the form $(3,1)$ gives $\mathrm{O}(3,1)$ and $\mathrm{SO}(3,1)$; the form $(2,2)$ gives $\mathrm{O}(2,2)$ (*Matrix Groups and Classical Groups*).

**The alternating forms: the $2$-forms.** $\Lambda^{2}(\mathbb{R}^{4})^{*}$ is $6$-dimensional; a nonzero $2$-form has rank $2$ or $4$. The wedge square $\omega\wedge\omega\in\Lambda^{4}(\mathbb{R}^{4})^{*}$ is a multiple of the volume form, $\omega\wedge\omega=(\operatorname{Pf}\omega)\,\mathrm{vol}$; the form has rank $4$ exactly when the Pfaffian is nonzero, and rank $2$ when it is zero. The Hodge star, the Pfaffian and the self-dual split are in *The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*.

## Quadratic Forms and the Isotropic Cone

**The quadratic form.** $q(x)=b(x,x)$ for the symmetric part; $\{q=0\}$ is the isotropic cone:
- $(4,0)$, $(0,4)$: the cone is $\{0\}$;
- $(3,1)$: $q=-x_{1}^{2}+x_{2}^{2}+x_{3}^{2}+x_{4}^{2}$; the null cone is the cone over $S^{2}$ (*The Lorentzian Metric on $\mathbb{R}^{3,1}$*);
- $(2,2)$: $q=x_{1}^{2}+x_{2}^{2}-x_{3}^{2}-x_{4}^{2}$; the null cone is the cone over $S^{1}\times S^{1}$;
- the degenerate hyperbolic cases of rank $2$, $1$.

**The projective quadric.** In $\mathbb{RP}^{3}$ the isotropic cone gives a quadric surface: empty (definite), an ellipsoid-like quadric (Lorentzian case), or a doubly ruled quadric (hyperbolic case); the quadrics are in *Quadratic Forms and Polarisation*.

**Summary.** On $\mathbb{R}^{4}$ the bilinear forms split $16=10+6$ into symmetric forms ($10$) and alternating forms ($6$); the symmetric forms are classified by inertia $(4,0)$, $(3,1)$, $(2,2)$, $(1,3)$, $(0,4)$ with the degenerate cases; the quadratic forms have the isotropic cone $\{0\}$ (definite), the null cone over $S^{2}$ ($(3,1)$), the cone over $S^{1}\times S^{1}$ ($(2,2)$), and the degenerate cones.
