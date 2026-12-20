# __The Exterior Powers on $\mathbb{R}^{2}$__

## Introduction

On $\mathbb{R}^{2}$ the exterior powers have dimensions $1,2,1$ in degrees $0,1,2$: the exterior algebra has dimension $4$, the top part is one-dimensional and spanned by $e_{1}\wedge e_{2}$, and the phase is the determinant as an oriented area. This article treats the exterior square, the exterior algebra and its relation to the determinant and the dual. The space is *The Real Vector Space $\mathbb{R}^{2}$*; the general theory is *Exterior Powers*; the form version is *The Alternating Forms, the Determinant and the Oriented Area on $\mathbb{R}^{2}$*.

## The Exterior Square

**Definition.** $\Lambda^{2}(\mathbb{R}^{2})$ is the quotient of $\mathbb{R}^{2}\otimes\mathbb{R}^{2}$ by the relations $u\otimes u=0$; equivalently the alternating tensors of the preceding article, $\{w:\tau w=-w\}$ (*The Tensor Powers on $\mathbb{R}^{2}$*). It has dimension $\binom{2}{2}=1$, with basis $e_{1}\wedge e_{2}$.

**The wedge.** For $u=(u_{1},u_{2}),v=(v_{1},v_{2})$,
$$
u\wedge v=\det(u,v)\,e_{1}\wedge e_{2},\qquad \det(u,v)=u_{1}v_{2}-u_{2}v_{1}.
$$
So $u\wedge v=0$ exactly when $u$ and $v$ are linearly dependent, and $u\wedge u=0$; the map $(u,v)\mapsto u\wedge v$ is bilinear and alternating.

**The top degree.** $\Lambda^{2}(\mathbb{R}^{2})\cong\mathbb{R}$ after the choice of the basis vector $e_{1}\wedge e_{2}$; the choice of its sign is the choice of an **orientation** of the plane: $u\wedge v$ is positive in the ordered basis $(u,v)$ when the orientation is standard, and the oriented area of the parallelogram spanned by $u,v$ is the coordinate of $u\wedge v$.

**The action of endomorphisms.** For $A\in\operatorname{End}(\mathbb{R}^{2})$, the induced map on $\Lambda^{2}$ is the scalar $\det A$: $(Au)\wedge(Av)=(\det A)(u\wedge v)$. This is the definition of the determinant as the action on the top exterior power, and it shows $\det A\neq0$ iff $A$ is invertible.

## The Exterior Algebra

**The degrees.** $\Lambda^{0}\mathbb{R}^{2}=\mathbb{R}$, $\Lambda^{1}\mathbb{R}^{2}=\mathbb{R}^{2}$, $\Lambda^{2}\mathbb{R}^{2}\cong\mathbb{R}$, $\Lambda^{p}\mathbb{R}^{2}=0$ for $p>2$. So
$$
\Lambda(\mathbb{R}^{2})=\Lambda^{0}\oplus\Lambda^{1}\oplus\Lambda^{2}=\mathbb{R}\oplus\mathbb{R}^{2}\oplus\mathbb{R},\qquad \dim=1+2+1=4=2^{2}.
$$

**The product.** The exterior product is given in degrees by $\Lambda^{p}\times\Lambda^{q}\to\Lambda^{p+q}$: $1\cdot w=w$; $u\cdot v=u\wedge v$; a $1$-form times the top class gives $0$ in degree $3>2$. It is associative, graded-commutative ($u\wedge v=-v\wedge u$ for $1$-vectors), and $x^{2}=0$ for every $x\in\Lambda^{1}$.

**The exterior algebra and the dual.** $(\Lambda^{2}(\mathbb{R}^{2}))^{*}\cong\Lambda^{2}(\mathbb{R}^{2})^{*}$ has dimension $1$ and is spanned by $\det$: the alternating $2$-forms are the multiples of the determinant, $c\det$ (*The Alternating Forms, the Determinant and the Oriented Area on $\mathbb{R}^{2}$*). The identification of $\Lambda^{2}$ and $\Lambda^{2*}$ uses the basis $e^{1}\wedge e^{2}$ dual to $e_{1}\wedge e_{2}$.

## The Exterior Algebra and the Other Structures

**The determinant and the area.** Since $\dim\Lambda^{2}=1$, the determinant is the volume form: $\det(u,v)$ is the oriented area of the parallelogram, $|\det(u,v)|$ its area, and the two orientations correspond to the two generators $\pm e_{1}\wedge e_{2}$.

**The rank cases.** For a $2\times2$ matrix $A$: $\operatorname{rank}A=2$ iff $\det A\neq0$ iff $\Lambda^{2}A\neq0$; $\operatorname{rank}A=1$ iff $A=u\otimes f$ for a vector $u$ and a functional $f$, iff $Au$ and $Av$ are dependent for all $u,v$, iff $\Lambda^{2}A=0$.

**The involutions and the determinant.** For an involution $A$, $\det A=(-1)^{\dim V_{-}}$: the identity and $-I$ have $\det=+1$ and preserve the oriented area, while a reflection (type $(1,1)$) has $\det=-1$ and reverses the orientation (*The Involutions of $\mathbb{R}^{2}$*).

**Summary.** On $\mathbb{R}^{2}$ the exterior algebra has dimension $4$, with $\Lambda^{2}$ one-dimensional spanned by $e_{1}\wedge e_{2}$; $u\wedge v=\det(u,v)e_{1}\wedge e_{2}$; the determinant is the action on $\Lambda^{2}$, and the alternating $2$-forms are the multiples of $\det$.
