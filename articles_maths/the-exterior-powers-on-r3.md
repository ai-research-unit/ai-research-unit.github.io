# __The Exterior Powers on $\mathbb{R}^{3}$__

## Introduction

On $\mathbb{R}^{3}$ the exterior powers have dimensions $1,3,3,1$ in degrees $0,1,2,3$: the exterior algebra has dimension $8$, the degree $2$ part is identified with the vectors through the volume form, and the top part is spanned by $e_x\wedge e_y\wedge e_z$ and gives the determinant as the volume of a parallelepiped. This article treats the exterior square, the exterior algebra, the volume and the cross product. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *Exterior Powers*; the form version is *The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*.

## The Exterior Square

**Definition.** $\Lambda^{2}(\mathbb{R}^{3})$ is the quotient of $\mathbb{R}^{3}\otimes\mathbb{R}^{3}$ by the relations $u\otimes u=0$; equivalently the alternating tensors, $\{w:\tau w=-w\}$, of dimension $\binom{3}{2}=3$. A basis is
$$
e_y\wedge e_z,\quad e_z\wedge e_x,\quad e_x\wedge e_y.
$$

**The wedge.** For $u=(u_{1},u_{2},u_{3})$, $v=(v_{1},v_{2},v_{3})$,
$$
u\wedge v=(u_{2}v_{3}-u_{3}v_{2})\,e_y\wedge e_z+(u_{3}v_{1}-u_{1}v_{3})\,e_z\wedge e_x+(u_{1}v_{2}-u_{2}v_{1})\,e_x\wedge e_y.
$$
The coefficients are the three components of the cross product: under the identification $\Lambda^{2}\mathbb{R}^{3}\cong\mathbb{R}^{3}$ that sends $e_y\wedge e_z\mapsto e_x$, $e_z\wedge e_x\mapsto e_y$, $e_x\wedge e_y\mapsto e_z$, the wedge $u\wedge v$ becomes $u\times v$. In particular $u\wedge v=0$ iff $u,v$ are linearly dependent.

**The isomorphism with the dual and the metric.** The volume form identifies $\Lambda^{2}\mathbb{R}^{3}$ with $(\mathbb{R}^{3})^{*}$ by $u\wedge v\mapsto (u\times v)^{\flat}\cdot$; the Euclidean form then identifies it with $\mathbb{R}^{3}$. So the three-dimensional spaces $\Lambda^{2}\mathbb{R}^{3}$, $(\mathbb{R}^{3})^{*}$, $\mathbb{R}^{3}$ and $\mathfrak{so}(3)$ are all the same after the choices of a metric and an orientation.

**The Plücker relation.** A $2$-vector $\omega\in\Lambda^{2}\mathbb{R}^{3}$ is decomposable, $\omega=u\wedge v$, iff $\omega\wedge\omega=0$ in $\Lambda^{4}\mathbb{R}^{3}=0$: this holds automatically at $n=3$, so every $2$-vector is decomposable; every $2$-form is of rank $2$.

## The Exterior Algebra and the Volume

**The degrees.** $\Lambda^{0}=\mathbb{R}$, $\Lambda^{1}=\mathbb{R}^{3}$, $\Lambda^{2}$ of dimension $3$, $\Lambda^{3}$ of dimension $1$, $\Lambda^{p}=0$ for $p>3$:
$$
\Lambda(\mathbb{R}^{3})=\Lambda^{0}\oplus\Lambda^{1}\oplus\Lambda^{2}\oplus\Lambda^{3},\qquad \dim=1+3+3+1=8=2^{3}.
$$

**The top degree.** $\Lambda^{3}(\mathbb{R}^{3})$ is one-dimensional, spanned by $e_x\wedge e_y\wedge e_z$; for $u,v,w$,
$$
u\wedge v\wedge w=\det(u,v,w)\,e_x\wedge e_y\wedge e_z.
$$
The nonzero scalar $\det(u,v,w)$ is the oriented volume of the parallelepiped; the choice of the generator is the choice of the orientation.

**The volume form and the determinant.** The alternating $3$-forms are the multiples of $\det$ (dimension $1$); for $A\in\operatorname{End}(\mathbb{R}^{3})$, $(Au)\wedge(Av)\wedge(Aw)=(\det A)\,u\wedge v\wedge w$, so the induced map on the top exterior power is the scalar $\det A$: the determinant is the action on $\Lambda^{3}$.

**The wedge with a vector.** For a fixed $x$, the map $y\mapsto x\wedge y$ sends $\mathbb{R}^{3}\to\Lambda^{2}\mathbb{R}^{3}\cong\mathbb{R}^{3}$ and is the skew map $[x]_{\times}$ under the identification (with the sign convention depending on the orientation of the star).

## The Exterior Algebra and the Differential Forms

**The forms.** $(\Lambda^{p}\mathbb{R}^{3})^{*}\cong\Lambda^{p}(\mathbb{R}^{3})^{*}$: the $1$-forms are the functionals (dimension $3$), the $2$-forms are the alternating bilinear forms (dimension $3$, spanned by $dx_{2}\wedge dx_{3}$, $dx_{3}\wedge dx_{1}$, $dx_{1}\wedge dx_{2}$), the $3$-forms are the multiples of $dx_{1}\wedge dx_{2}\wedge dx_{3}$ (the volume form).

**The operators.** On functions on $\mathbb{R}^{3}$, $\operatorname{grad}$, $\operatorname{curl}$ and $\operatorname{div}$ fit into the exterior derivative $d$ of forms: $df=\operatorname{grad}f\cdot dx$; $d(\sum F_{i}dx_{i})=\operatorname{curl}F\cdot$ (as a $2$-form); $d(F_{1}dx_{2}\wedge dx_{3}+\dots)=\operatorname{div}F\,dx_{1}\wedge dx_{2}\wedge dx_{3}$. The identity $d^{2}=0$ gives $\operatorname{curl}\operatorname{grad}=0$ and $\operatorname{div}\operatorname{curl}=0$.

**The Hodge star.** With the Euclidean metric and the orientation the star maps $\Lambda^{p}\leftrightarrow\Lambda^{3-p}$: $\star1=e_x\wedge e_y\wedge e_z$, $\star(e_x)=(e_y\wedge e_z)$ and so on; the cross product is $u\times v=\star(u\wedge v)$ with the convention of the star.

**Summary.** On $\mathbb{R}^{3}$ the exterior algebra has dimension $8$, with dimensions $1,3,3,1$; $\Lambda^{2}$ is identified with $\mathbb{R}^{3}$ and $(\mathbb{R}^{3})^{*}$ through the volume form (giving the cross product), and $\Lambda^{3}$ is one-dimensional and gives the determinant and the volume form.
