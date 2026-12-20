# __The Bilinear and Quadratic Forms on $\mathbb{R}^{3}$__

## Introduction

A bilinear form on $\mathbb{R}^{3}$ is a $3\times3$ matrix ($9$-dimensional); the symmetric forms have dimension $6$ and the alternating forms dimension $3$, the latter identified with the vectors through the volume form and the cross product. The nondegenerate symmetric forms are classified by inertia; the indefinite cases have isotropic cones. This article treats the classification at $n=3$, the quadratic forms and their isotropic cones, and the alternating forms. The space is *The n-Dimensional Real Vector Space* at $n=3$; the general theory is *Bilinear Forms* and *Quadratic Forms and Polarisation*; the alternating forms are *The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*.

## Bilinear Forms

**Definition and dimensions.** A bilinear form $b$ on $\mathbb{R}^{3}$ is a $3\times3$ matrix $B=(b(e_{i},e_{j}))$ with $b(x,y)=x^{T}By$; $\dim\operatorname{Bil}(\mathbb{R}^{3})=9$, with the congruence $B\mapsto P^{T}BP$, and
$$
\operatorname{Bil}(\mathbb{R}^{3})=\operatorname{Sym}^{2}(\mathbb{R}^{3})^{*}\oplus\Lambda^{2}(\mathbb{R}^{3})^{*},\qquad 9=6+3.
$$

**The symmetric forms: inertia.** The nondegenerate symmetric forms on $\mathbb{R}^{3}$ are four up to congruence, classified by the inertia $(p,q)$ with $p+q=3$:
$$
(3,0),\quad (2,1),\quad (1,2),\quad (0,3),
$$
with the normal forms $x_{1}^{2}+x_{2}^{2}+x_{3}^{2}$ (positive definite), $x_{1}^{2}+x_{2}^{2}-x_{3}^{2}$, and their negatives; the degenerate cases have rank $2$, $1$ or $0$. The sign of $\det B$ is $(-1)^{q}$: positive for $q$ even ($(3,0)$, $(1,2)$), negative for $q$ odd ($(2,1)$, $(0,3)$).

**The alternating forms.** $\Lambda^{2}(\mathbb{R}^{3})^{*}$ is $3$-dimensional; with a volume form it is identified with $\mathbb{R}^{3}$ and with the cross product: the form $b_{w}(x,y)=\det(w,x,y)$ is the alternating form of the vector $w$, and its matrix is $[w]_{\times}$, the matrix of the cross product with $w$ (*The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*). Every alternating form is of this type; every nonzero alternating form has rank $2$ and radical the line $\mathbb{R}w$.

**The isometry groups.** The isometry group of the positive definite form is $\mathrm{O}(3)$ (dimension $3$), and of the form $(2,1)$ is $\mathrm{O}(2,1)$; the isometries of $b_{w}$ are the maps $g$ with $(\det g)\,g^{-1}w=w$, a subgroup of $\mathrm{GL}_{3}(\mathbb{R})$ containing $\mathrm{SL}_{3}(\mathbb{R})$. The groups are in *Matrix Groups and Classical Groups*; the metric cases are *The Euclidean Space $\mathbb{R}^{3}$* and *The Lorentzian Space $\mathbb{R}^{2,1}$*.

## Quadratic Forms and the Isotropic Cone

**The quadratic form.** $q(x)=b(x,x)$ for the symmetric part, and the polarisation recovers $b$. The zero set $\{q=0\}$ is the **isotropic cone**:
- the definite cases $(3,0)$, $(0,3)$: the cone is $\{0\}$;
- the indefinite case $(2,1)$: $q=x_{1}^{2}+x_{2}^{2}-x_{3}^{2}$, a cone with two nappes, the null cone of the Lorentzian space (*The Lorentzian Space $\mathbb{R}^{2,1}$*);
- the case $(1,2)$: the negative of the previous one;
- the degenerate hyperbolic case (rank $2$, signature $0$, e.g. $x_{1}^{2}-x_{2}^{2}$): a pair of planes;
- the degenerate case of rank $1$: a plane.

**The hyperbolic plane at $n=3$.** The form $x_{1}^{2}-x_{2}^{2}$ has the two isotropic planes $x_{1}=\pm x_{2}$; it is the hyperbolic plane form on a $2$-plane extended by a radical line.

**The projective quadric.** The isotropic cone modulo scalars is the projective quadric $Q\subset\mathbb{RP}^{2}$: empty for the definite case, a conic for the nondegenerate indefinite case, a pair of lines for the degenerate hyperbolic case.

**Summary.** On $\mathbb{R}^{3}$ the bilinear forms have dimension $9=6+3$: the symmetric forms of dimension $6$, classified by inertia $(3,0)$, $(2,1)$, $(1,2)$, $(0,3)$ with the degenerate cases, and the alternating forms of dimension $3$, identified with the vectors through the volume form and the cross product; the quadratic form has the isotropic cone $\{0\}$ in the definite cases, the null cone in the Lorentzian case $(2,1)$, and a pair of planes in the degenerate hyperbolic case.
