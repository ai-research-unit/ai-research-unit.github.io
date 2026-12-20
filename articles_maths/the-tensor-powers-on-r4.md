# __The Tensor Powers on $\mathbb{R}^{4}$__

## Introduction

The tensor square $\mathbb{R}^{4}\otimes\mathbb{R}^{4}$ has dimension $16$ and splits as the symmetric part of dimension $10$ and the alternating part of dimension $6$; the tensor algebra is the free associative algebra on four generators; and the tensor square of the dual, the alternating tensors and the endomorphisms are all tied by the metric and the Hodge star. This article treats the tensor powers, the symmetric and alternating decomposition, the tensor algebra and $\mathbb{R}^{4}\otimes(\mathbb{R}^{4})^{*}\cong\operatorname{End}(\mathbb{R}^{4})$. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *Tensor Powers and the Free Algebra*.

## The Tensor Square

**Definition.** $\mathbb{R}^{4}\otimes\mathbb{R}^{4}$ is spanned by the symbols $u\otimes v$, bilinear; it has dimension $4\cdot4=16$, with basis $e_{i}\otimes e_{j}$ ($1\le i,j\le4$); an element is a $4\times4$ array of coefficients.

**The transposition and the split.** The swap $\tau(u\otimes v)=v\otimes u$ is an involution of the $16$-dimensional space; its eigenspaces are
$$
\operatorname{Sym}^{2}(\mathbb{R}^{4}),\quad \dim 10,\qquad \Lambda^{2}(\mathbb{R}^{4}),\quad \dim 6,
$$
and $\mathbb{R}^{4}\otimes\mathbb{R}^{4}=\operatorname{Sym}^{2}\oplus\Lambda^{2}$, $16=10+6$. The symmetric tensors are the symmetric $4\times4$ matrices ($\dim\frac{4\cdot5}{2}=10$); the alternating tensors are the skew-symmetric ones ($\dim\frac{4\cdot3}{2}=6$), identified with $\mathfrak{so}(4)$ (*The Dual Pairing and the Adjoint on $\mathbb{R}^{4}$*).

**The alternating part and the Klein quadric.** A decomposable alternating tensor is $u\wedge v$ with $u,v\in\mathbb{R}^{4}$; the Plücker relation is $\omega\wedge\omega=0$ in $\Lambda^{4}\mathbb{R}^{4}$ (a quadratic condition of signature $(3,3)$), and the decomposable $2$-vectors form the affine cone over the Klein quadric in $\mathbb{P}(\Lambda^{2}\mathbb{R}^{4})=\mathbb{P}^{5}$ (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*).

**The identification with the endomorphisms.** $\mathbb{R}^{4}\otimes(\mathbb{R}^{4})^{*}\cong\operatorname{End}(\mathbb{R}^{4})=M_{4}(\mathbb{R})$ via $u\otimes f\mapsto(x\mapsto f(x)u)$, dimension $16$; the symmetric tensors correspond to the symmetric endomorphisms ($\dim 10$) and the alternating ones to $\mathfrak{so}(4)$ ($\dim 6$), once a Euclidean form is fixed.

## The Higher Tensor Powers and the Tensor Algebra

**The powers.** $(\mathbb{R}^{4})^{\otimes p}$ has dimension $4^{p}$; basis $e_{i_{1}}\otimes\dots\otimes e_{i_{p}}$. Functoriality: $T^{\otimes p}$ acts on the $p$-fold power.

**The tensor algebra.** $T(\mathbb{R}^{4})=\bigoplus_{p\ge0}(\mathbb{R}^{4})^{\otimes p}$ with the concatenation product; degree $p$ has dimension $4^{p}$; it is the **free associative unital algebra** on the four generators $e_t,e_x,e_y,e_z$: every linear map $\mathbb{R}^{4}\to A$ into an associative unital algebra $A$ extends uniquely to a unital algebra map $T(\mathbb{R}^{4})\to A$.

**The tensor algebra of the dual.** $T((\mathbb{R}^{4})^{*})$ is the free algebra on the dual basis; the evaluation pairing extends to the pairing between the tensor powers of degree $p$, and the composition of $u\otimes f$ with the identity gives the trace.

**The tensor algebra and the star.** The exterior algebra $\Lambda(\mathbb{R}^{4})$ is the quotient of $T(\mathbb{R}^{4})$ by the relations $x\otimes x=0$; with a metric and a volume form the Hodge star gives an isomorphism $\Lambda^{p}\leftrightarrow\Lambda^{4-p}$ and an operator on $\Lambda^{2}$ whose square is $\pm1$ (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

## The Symmetric and Alternating Quotients

**The symmetric powers.** $\operatorname{Sym}^{p}(\mathbb{R}^{4})$ has dimension $\binom{p+3}{3}$ (the homogeneous polynomials of degree $p$ in four variables), so the symmetric algebra is the polynomial ring $\mathbb{R}[e_t,e_x,e_y,e_z]$.

**The exterior powers.** $\Lambda^{p}\mathbb{R}^{4}$ has dimension $\binom{4}{p}$: $1,4,6,4,1$ for $p=0,1,2,3,4$, and $0$ for $p>4$ (*The Exterior Powers on $\mathbb{R}^{4}$*). The middle part is the $6$-dimensional $\Lambda^{2}$, the degree $3$ part is $4$-dimensional and identified with the dual of $\Lambda^{1}$ by the volume form.

**The degree count.** $\sum_{p}\binom{4}{p}=16=2^{4}=\dim\Lambda(\mathbb{R}^{4})$.

**Summary.** On $\mathbb{R}^{4}$ the tensor square has dimension $16=10+6$ (symmetric plus alternating), the tensor powers have dimensions $4^{p}$, the tensor algebra is the free associative algebra on four generators, $\mathbb{R}^{4}\otimes(\mathbb{R}^{4})^{*}\cong M_{4}(\mathbb{R})$, and the alternating tensors are identified with $\mathfrak{so}(4)$ once a Euclidean form is fixed.
