# __The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$__

## Introduction

On $\mathbb{R}^{3}$ the alternating forms have dimensions $1,3,3,1$ in degrees $0,1,2,3$. The top form is the volume form, and the identification of $\Lambda^{2}(\mathbb{R}^{3})^{*}$ with $\mathbb{R}^{3}$ — which needs a metric and an orientation — gives the **cross product**. This article treats the exterior algebra of $\mathbb{R}^{3}$, the volume form and the determinant, the cross product and its identities, and the reason the cross product is not an algebra product. The space is *The n-Dimensional Real Vector Space* at $n=3$; the forms are *Bilinear Forms*; the two-dimensional case is *The Oriented Area Form and the Cross Product on $\mathbb{R}^{2}$*; the Lie algebra is *The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*.

## The Alternating Forms and the Volume Form

**The dimensions.** $\Lambda^{k}(\mathbb{R}^{3})^{*}$ has dimension $\binom{3}{k}$: $1,3,3,1$. A basis of the $1$-forms is $dx,dy,dz$; of the $2$-forms, $dx\wedge dy$, $dy\wedge dz$, $dz\wedge dx$; of the $3$-forms, the single form
$$
\operatorname{vol}=dx\wedge dy\wedge dz .
$$

**The determinant form.** For $u=(u_1,u_2,u_3)$, $v=(v_1,v_2,v_3)$, $w=(w_1,w_2,w_3)$,
$$
(dx\wedge dy\wedge dz)(u,v,w)=\det(u,v,w),
$$
the determinant of the matrix with columns $u,v,w$. It is alternating, trilinear and nonzero on a basis; the **volume form** is $\operatorname{vol}=\det$ normalised by $\operatorname{vol}(e_x,e_y,e_z)=1$.

**Orientation.** An orientation of $\mathbb{R}^{3}$ is a choice of nonzero element of $\Lambda^{3}(\mathbb{R}^{3})^{*}$ up to positive scalar, equivalently a choice of one component of the set of bases; a basis $(u,v,w)$ is **positively oriented** when $\det(u,v,w)>0$. The standard orientation is the class of $\operatorname{vol}$; a linear map preserves it exactly when $\det>0$. An odd-dimensional space has $\det(-I)=(-1)^{3}=-1$, so $-I$ reverses the orientation.

**The graded ring.** The exterior algebra $\Lambda(\mathbb{R}^{3})^{*}$ is the quotient of the tensor algebra by $u\otimes u=0$ (the antisymmetrisation); the wedge product is graded-commutative, $\alpha\wedge\beta=(-1)^{|\alpha||\beta|}\beta\wedge\alpha$, and graded-associative (*Exterior Powers*). The Hodge star $\star:\Lambda^{k}\to\Lambda^{3-k}$ of a metric and the volume form identifies $\Lambda^{2}\cong\Lambda^{1}\cong\mathbb{R}^{3}$ and $\Lambda^{0}\cong\Lambda^{3}$.

## The Cross Product

**Definition (the Hodge star of the wedge).** Fix the Euclidean metric of $\mathbb{R}^{3}$ and the standard orientation. For $u,v\in\mathbb{R}^{3}$ the **cross product** $u\times v$ is the unique vector satisfying
$$
\langle u\times v,x\rangle=\operatorname{vol}(u,v,x)=\det(u,v,x)\qquad \text{for all }x\in\mathbb{R}^{3}.
$$
Equivalently $u\times v=\star(u\wedge v^{\flat})$ with $\flat$ the metric identification of vectors with covectors; in the standard coordinates,
$$
u\times v=(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1).
$$

**The dependence on the auxiliary data.** The identification $\Lambda^{2}(\mathbb{R}^{3})^{*}\cong\mathbb{R}^{3}$ is **not canonical**: the isomorphism uses the metric (to lower/raise indices) and the orientation (to identify $\Lambda^{2}$ with $\Lambda^{1}$ via the star). Replacing the metric by $c^{2}g$ scales the cross product by $c$; reversing the orientation replaces it by its negative. Without a metric and an orientation, $\mathbb{R}^{3}$ has only the wedge $\Lambda^{1}\times\Lambda^{1}\to\Lambda^{2}$ and the volume form on triples.

**Properties.** Bilinear; antisymmetric, $v\times u=-u\times v$ and $u\times u=0$; orthogonal to $u$ and to $v$; $\lVert u\times v\rVert=\lVert u\rVert\lVert v\rVert|\sin\theta|$ is the area of the parallelogram; $u\times v=0$ if and only if $u,v$ are dependent; the **triple product**
$$
\langle u\times v,w\rangle=\operatorname{vol}(u,v,w)=\det(u,v,w)
$$
is the signed volume of the parallelepiped; the **Lagrange identity** $\lVert u\times v\rVert^{2}=\lVert u\rVert^{2}\lVert v\rVert^{2}-\langle u,v\rangle^{2}$; the **vector triple product** $u\times(v\times w)=\langle u,w\rangle v-\langle u,v\rangle w$; the **Jacobi identity** $u\times(v\times w)+v\times(w\times u)+w\times(u\times v)=0$.

**The uniqueness.** The cross product is the unique alternating bilinear map $\mathbb{R}^{3}\times\mathbb{R}^{3}\to\mathbb{R}^{3}$ that is orthogonal to its two arguments and has norm the parallelogram area; equivalently, the unique $\mathrm{SO}(3)$-equivariant alternating bilinear map with $e_x\times e_y=e_z$.

**The vector calculus.** With a scalar function $f$ and a vector field $F$, the gradient, the curl $\nabla\times F$ and the divergence $\nabla\cdot F$ are the metric-and-orientation versions of $d$, $\star d$ and $\star d\star$; the identities $\operatorname{curl}\operatorname{grad}=0$ and $\operatorname{div}\operatorname{curl}=0$ are $d^{2}=0$. The Stokes and Gauss theorems express the same in the language of forms (*The Differential Forms*).

## The Cross Product Is Not an Algebra Product

**No associate structure.** The cross product is a bilinear map $\mathbb{R}^{3}\times\mathbb{R}^{3}\to\mathbb{R}^{3}$, but it is not associative: $(e_x\times e_y)\times e_y=e_z\times e_y=-e_x$, while $e_x\times(e_y\times e_y)=0$. It has no unit: a unit $e$ would satisfy $e\times u=u$ for all $u$, while $e\times e=0\neq e$. Hence it defines **no unital associative algebra structure** on $\mathbb{R}^{3}$, and no unital algebra structure of any kind.

**The Lie algebra of the bracket.** The cross product is, however, the bracket of a Lie algebra: $(\mathbb{R}^{3},\times)$ is a Lie algebra, the Lie algebra of the rotation group, and $\times$ is the bracket of the antisymmetric matrices under $v\mapsto[v]_{\times}$ (*The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*). A Lie algebra is not an associative algebra; its bracket is antisymmetric instead of commutative, and no unit exists (a unit of a Lie bracket would satisfy $[e,e]=0\neq e$).

**The two- and one-dimensional companions.** In dimension $2$ the alternating map is scalar-valued, the area form (*The Oriented Area Form and the Cross Product on $\mathbb{R}^{2}$*); in dimension $1$ there is no nonzero alternating form. The $7$-dimensional cross product exists on the imaginary octonions and is neither associative nor Lie (*Octonions*), and the $3$-dimensional cross product above is the last dimension with a nondegenerate alternating form of the required kind.

**Summary.** $\Lambda(\mathbb{R}^{3})^{*}$ has dimensions $1,3,3,1$; the top form is the volume form and its values are the determinants; the cross product is the Hodge star of the wedge, defined by a metric and an orientation and **not canonical**; it is alternated, orthogonal to its arguments, with the triple product, the Lagrange identity and the Jacobi identity; it is not an algebra product (not associative, no unit) but it is the Lie bracket of $\mathfrak{so}(3)$ identified with $\mathbb{R}^{3}$.
