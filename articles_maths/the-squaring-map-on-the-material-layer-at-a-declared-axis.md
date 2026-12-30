# __The Squaring Map on the Material Layer at a Declared Axis__

## Introduction

The squaring map $\tilde Q\mapsto\tilde Q^{2}$ carries the material sector into the Hermitian sector and halves nothing: the norm is multiplicative, $N(\tilde Q^{2})=N(\tilde Q)^{2}$. At a declared axis the material layer $\mathcal M_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$ is carried into the Hermitian plane $\mathcal H_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{e_t,i\vec u_{\mathrm r}\}$ of the same context, and both the image and the fibres can be written exactly.

**Question.** What is the square of an element of the layer, what is the image, what are the fibres, where is the differential singular, and where does the image stand with respect to the state segment?

**Answer.** For $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$,
$$
\tilde Q^{2}=-(a^{2}+b^{2})\,e_t+2ab\,(i\vec u_{\mathrm r})\in\mathcal H_{\vec u_{\mathrm r}},
\qquad N(\tilde Q^{2})=N(\tilde Q)^{2},
$$
the image is the nappe $\{te_t+s(i\vec u_{\mathrm r}):t\le-\lvert s\rvert\}$ of the cone of the Hermitian plane, a fibre is four points in the open nappe, two on its boundary rays and one at the origin, the differential has determinant $4N(\tilde Q)$ on the layer, and the image lies on the side $t\le0$ opposite to the state segment, which sits on $t=\tfrac12$.

## The Square of a Layer Element

**Theorem (the square).** For $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ with $a,b\in\mathbb R$,
$$
\tilde Q^{2}=-(a^{2}+b^{2})\,e_t+2ab\,(i\vec u_{\mathrm r}),
\qquad
\tau(\tilde Q^{2})=-2(a^{2}+b^{2}),
\qquad
N(\tilde Q^{2})=N(\tilde Q)^{2}=(b^{2}-a^{2})^{2}.
$$
*Proof.* $(ie_t)^{2}=-e_t$, $\vec u_{\mathrm r}^{2}=-e_t$, and $(ie_t)\vec u_{\mathrm r}=i\vec u_{\mathrm r}$, so
$$
\tilde Q^{2}=a^{2}(ie_t)^{2}+2ab\,(ie_t)\vec u_{\mathrm r}+b^{2}\vec u_{\mathrm r}^{2}=-(a^{2}+b^{2})e_t+2ab\,i\vec u_{\mathrm r}.
$$
The trace is $2\,\mathrm{Sc}=2\cdot(-(a^{2}+b^{2}))$, and the norm is $(a^{2}+b^{2})^{2}-(2ab)^{2}=(b^{2}-a^{2})^{2}=N(\tilde Q)^{2}$.

**Corollary (in the coordinates of the Hermitian plane).** Writing $y=te_t+s(i\vec u_{\mathrm r})$ with $N(y)=t^{2}-s^{2}$, the squaring map reads
$$
t=-(a^{2}+b^{2}),\qquad s=2ab,\qquad t^{2}-s^{2}=(b^{2}-a^{2})^{2}.
$$
It is homogeneous of degree two and maps the layer into the Hermitian plane of the same context, not into the material sector: the square of a material element of the layer is Hermitian.

**Remark (no square is a state).** $\tau(\tilde Q^{2})\le0$ with equality only at $0$, while a state has trace $1$ and positive cone in $\mathbb B_\Psi$. No square of an element of the layer is a state, nor a positive multiple of one.

## The Image and the Fibres

**Theorem (the image).** The image of $\mathcal M_{\vec u_{\mathrm r}}$ under the squaring map is the closed nappe
$$
\{-(a^{2}+b^{2})e_t+2ab\,(i\vec u_{\mathrm r}):a,b\in\mathbb R\}
=\{\,te_t+s(i\vec u_{\mathrm r}):t\le-\lvert s\rvert\,\}
=\{\,y\in\mathcal H_{\vec u_{\mathrm r}}:t\le0,\ N(y)\ge0\,\},
$$
the intersection of the image cone of the whole material sector with $\mathcal H_{\vec u_{\mathrm r}}$.
*Proof.* The coordinates $(t,s)=(-(a^{2}+b^{2}),2ab)$ satisfy $t\le0$ and $t^{2}-s^{2}=(b^{2}-a^{2})^{2}\ge0$, which is $t\le-\lvert s\rvert$. Conversely for $t\le-\lvert s\rvert$ the number $r^{2}=t^{2}-s^{2}$ is non-negative and $a,b$ are recovered from $(a\pm b)^{2}=-t\pm s$.

**Theorem (the fibres).** For $y=te_t+s(i\vec u_{\mathrm r})$ in the image:
- in the open nappe $t<-\lvert s\rvert$ the fibre is the four points $\{\pm\tilde Q,\pm\tilde Q^{\sigma}\}$, where $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ is one solution and $\tilde Q^{\sigma}=b\,ie_t+a\,\vec u_{\mathrm r}$ is the transpose;
- on a boundary ray $t=-\lvert s\rvert<0$ the fibre is the pair $\{\tilde Q,-\tilde Q\}$ with $\lvert a\rvert=\lvert b\rvert$;
- over $0$ it is the single point $0$.
*Proof.* $\tilde Q^{2}=\tilde Q'^{2}$ reads, in the coordinates, $a^{2}+b^{2}=a'^{2}+b'^{2}$ and $ab=a'b'$. In the variables $u=a+b$, $v=a-b$ the two equations are $u^{2}+v^{2}=u'^{2}+v'^{2}$ and $u^{2}-v^{2}=u'^{2}-v'^{2}$, that is $u'=\varepsilon_1 u$, $v'=\varepsilon_2 v$ with $\varepsilon_1,\varepsilon_2\in\{\pm1\}$. The four sign choices give $(a',b')=(a,b)$, $(-a,-b)$, $(b,a)$, $(-b,-a)$. On the boundary one of $u,v$ vanishes, so the two solutions that differ by its sign coincide and the fibre has two points; at the origin both vanish and the fibre is one point.

**Corollary (the two rays square back to the projectors).** For the future null rays,
$$
(i\tilde\Pi_{\mathrm{id},\pm\pm})^{2}=-\tilde\Pi_{\mathrm{id},\pm\pm},
\qquad
(\pm\tfrac12(ie_t\mp\vec u_{\mathrm r}))^{2}=-\tfrac12(e_t\pm i\vec u_{\mathrm r}),
$$
and the four rays form the boundary of the nappe; the boundary is the pair of projector rays, not the zero set.
*Proof.* Insert $a=\tfrac12$, $b=\mp\tfrac12$: $-(a^{2}+b^{2})=-\tfrac12$ and $2ab=\mp\tfrac12$, giving $-\tfrac12 e_t\mp\tfrac12 i\vec u_{\mathrm r}=-\tfrac12(e_t\pm i\vec u_{\mathrm r})=-\tilde\Pi_{\mathrm{id},\pm\pm}$ (the label of the ray and of the projector agree).

**Remark (the image and the state segment are on opposite sides).** The state segment of the context is the slice $y=\tfrac12(e_t+s\,i\vec u_{\mathrm r})$, $\lvert s\rvert\le1$, that is $t=\tfrac12$, $\lvert s\rvert\le\tfrac12$, in the nappe $t\ge\lvert s\rvert$. The image of the squaring map is the nappe $t\le-\lvert s\rvert$. The two nappes of the cone of $\mathcal H_{\vec u_{\mathrm r}}$ meet only at the vertex: the squaring map of the layer lands in the nappe that contains no state.

**Corollary (level sets and the scale).** The level $N=c$ of the layer is the hyperbola $b^{2}-a^{2}=c$ and is carried onto the level $N=c^{2}$ of the image; the levels $c$ and $-c$ are carried to the same level $c^{2}$. For $c\neq0$ the level set has two components, each mapped bijectively onto the image branch $\{t=-\sqrt{s^{2}+c^{2}}\}$, so the map is two-to-one on it; for $c=0$ the four null rays are carried two-to-one onto the two boundary rays of the nappe.
*Proof.* $N(\tilde Q^{2})=N(\tilde Q)^{2}=c^{2}$. On the level $b=\pm\sqrt{a^{2}+c}$ (or $a=\pm\sqrt{b^{2}-c}$ when $c<0$) and $s=2ab$ is monotone in the free variable on each component, so each component maps onto the branch bijectively; the two components have opposite signs of the free variable and the same image.

## The Differential

**Proposition (the singular set on the layer).** In the bases $(ie_t,\vec u_{\mathrm r})$ of the layer and $(e_t,i\vec u_{\mathrm r})$ of the Hermitian plane the derivative of the squaring map is
$$
D(\tilde Q^{2})=\begin{pmatrix}-2a&-2b\\ \ 2b&\ \ 2a\end{pmatrix},
\qquad \det D(\tilde Q^{2})=4(b^{2}-a^{2})=4N(\tilde Q),
$$
so the derivative is invertible off the four null rays and has rank one on them.
*Proof.* $D(\tilde Q^{2})[h]=\tilde Qh+h\tilde Q=2\tilde Qh$ by the commutativity of the layer; evaluating on $h=ie_t$ and $h=\vec u_{\mathrm r}$ gives the two columns; the determinant is $4N(\tilde Q)$ and $N$ vanishes exactly on the four rays.

**Remark.** The layer's singular set is the $N$-null cone of the layer alone; the vector carrier of the sector, which is the line $\mathbb R\vec u_{\mathrm r}$ in the layer, is not singular for the restricted map, though it is part of the singular set of the map on the whole sector.

## Summary

- For $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ the square is $-(a^{2}+b^{2})e_t+2ab\,(i\vec u_{\mathrm r})$, in the Hermitian plane of the same context; $\tau(\tilde Q^{2})\le0$ and $N(\tilde Q^{2})=N(\tilde Q)^{2}$.
- The image is the nappe $\{t\le-\lvert s\rvert\}$ of the cone of $\mathcal H_{\vec u_{\mathrm r}}$, the intersection of the sector's image cone with the plane.
- The fibres are four points in the open nappe (the pair $\pm\tilde Q$ and the transposed pair $\pm\tilde Q^{\sigma}$), two on the boundary rays and one at the origin; the two future null rays square to $-\tilde\Pi_{\mathrm{id},\pm\pm}$.
- The image lies in the nappe opposite to the state segment, so no square of a layer element is a state.
- The derivative has determinant $4N(\tilde Q)$: invertible off the four rays, of rank one on them.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal M_{\vec u_{\mathrm r}}$ | the material layer $\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$; $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ |
| $\mathcal H_{\vec u_{\mathrm r}}$ | the Hermitian plane $\operatorname{span}_{\mathbb R}\{e_t,i\vec u_{\mathrm r}\}$; $y=t\,e_t+s\,(i\vec u_{\mathrm r})$ |
| $N$ | the norm; $N=-a^{2}+b^{2}$ on the layer and $N=t^{2}-s^{2}$ on the plane |
| $\tau$ | the trace $2\,\mathrm{Sc}$ |
| $\tilde\Pi_{\mathrm{id},\pm\pm}$ | the projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$; $i\tilde\Pi_{\mathrm{id},\pm\pm}$ are the two null rays |

## Further Reading

- [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html), the squaring map on the whole material sector, with the image cone and the fibres.
- [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html), the comparison of the two cones under the squaring map.
- [The Material Layer at a Declared Axis: The Plane, the Two Rays and the Cartan Subalgebra](the-material-layer-at-a-declared-axis-the-plane-the-two-rays-and-the-cartan-subalgebra.html), the layer and its two rays.
- [The Reduced Material Theory on Biquaternions: A Declared Axis and Its Material Layer](the-reduced-material-theory-on-biquaternions-a-declared-axis-and-its-material-layer.html), the section lead.
- [The Squaring Map, the Level Sets of N and the Topology of the Null Cone in the Material Sector](the-squaring-map-the-level-sets-of-n-and-the-topology-of-the-null-cone-in-the-material-sector.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
