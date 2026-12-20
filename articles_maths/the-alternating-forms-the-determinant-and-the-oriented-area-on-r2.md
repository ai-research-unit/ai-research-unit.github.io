# __The Alternating Forms, the Determinant and the Oriented Area on $\mathbb{R}^{2}$__

## Introduction

The alternating forms on $\mathbb{R}^{2}$ form the one-dimensional space $\Lambda^{2}(\mathbb{R}^{2})^{*}$; the determinant $(u,v)\mapsto\det(u,v)$ is its basic element, and the determinant of two vectors is the oriented area of the parallelogram they span. This article treats the alternating forms, the determinant, the oriented area and its dependence on the orientation. The space is *The n-Dimensional Real Vector Space* at $n=2$; the general theory is *The Determinant and Alternating Forms* and *Exterior Powers*; the geometry is *The Euclidean Plane*.

## Alternating Forms and the Exterior Square

**The dimension.** For $\mathbb{R}^{2}$ with basis $(e_{1},e_{2})$ the alternating forms are the multiples $c\,e^{1}\wedge e^{2}$, so $\dim\Lambda^{2}(\mathbb{R}^{2})^{*}=\binom{2}{2}=1$; the alternating forms are exactly the multiples $c\,\det$ of the determinant.

**The pairing.** The wedge product of the duals is the multiplication of determinants:
$$
(u^{*}\wedge v^{*})(x,y)=\det(u,v)\bigl(u^{*}(x)v^{*}(y)-u^{*}(y)v^{*}(x)\bigr);
$$
the basis form is $e^{1}\wedge e^{2}=\det$, and a $2$-form is $f=f(e_{1},e_{2})\,e^{1}\wedge e^{2}$.

**The exterior square.** $\Lambda^{2}(\mathbb{R}^{2})$ is one-dimensional with basis $e_{1}\wedge e_{2}$; the determinant is the pairing $\Lambda^{2}\times\Lambda^{2}\to\mathbb{R}$ in which $(e_{1}\wedge e_{2})=(1)$ and $\det$ is the volume form. The choice of a volume form on $\mathbb{R}^{2}$ is the choice of a nonzero multiple of $e_{1}\wedge e_{2}$.

**The dependence on the basis.** For the basis $(e'_{1},e'_{2})=(e_{1},e_{2})P$ the matrix of the form is multiplied by $\det P$: the determinant scales by $\det P$; the determinant of an ordered pair of vectors is basis-independent, its value on the standard basis being $1$.

## The Determinant and the Oriented Area

**The oriented area.** For $u=(u_{1},u_{2})$ and $v=(v_{1},v_{2})$ the determinant
$$
\det(u,v)=u_{1}v_{2}-u_{2}v_{1}
$$
is the **oriented area** of the parallelogram spanned by $(u,v)$: its absolute value is the area, and the sign is positive when $(u,v)$ is a positively oriented basis. The triangle with vertices $0,u,v$ has signed area $\tfrac12\det(u,v)$.

**The properties.** $\det$ is bilinear and alternating ($\det(u,u)=0$, $\det(v,u)=-\det(u,v)$); under a linear map $A\in\operatorname{End}(\mathbb{R}^{2})$ the area scales by $\det A$:
$$
\det(Au,Av)=(\det A)\det(u,v).
$$
This identity is the meaning of the determinant at $n=2$: it is the factor by which $A$ multiplies oriented areas.

**The orientation.** The sign of $\det$ on a basis defines the two orientations of $\mathbb{R}^{2}$; a change of basis of negative determinant reverses the orientation. The area of the parallelogram spanned by a fixed pair of vectors does not depend on the basis; the orientation is what the sign of $\det$ selects.

**The area of a polygon.** For a polygon with successive vertices $p_{1},\dots,p_{m}$ the signed area is
$$
\tfrac12\sum_{i=1}^{m}\det(p_{i},p_{i+1}),\qquad p_{m+1}=p_{1},
$$
the sum of the oriented areas of the triangles with the origin (*Fourier Analysis on Euclidean Spaces*, *Differential Calculus on Normed Spaces*).

**Summary.** $\Lambda^{2}(\mathbb{R}^{2})^{*}$ is one-dimensional, spanned by $\det$; the determinant of two plane vectors is the oriented area of their parallelogram, alternating and bilinear; the determinant of a linear map is the factor by which it multiplies areas; the sign of $\det$ on a basis defines the orientation.
