# __The Quaternion and Split-Quaternion Structures on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ two four-dimensional central simple real algebras are singled out: the Hamilton quaternions $\mathbb{H}$ (a division algebra) and the split quaternions $\mathbb{H}^{\mathrm{spl}}\cong M_{2}(\mathbb{R})$ (with zero divisors). This article states what the two algebras are and cites them to their categories; it proves nothing of their algebra, and the space $\mathbb{R}^{4}$ uses neither product. The space is *The n-Dimensional Real Vector Space* at $n=4$; the algebras are *Quaternions* and *Split-Quaternions*; the matrix algebra is *The Matrix Algebras $M_n(\mathbb{R})$*; the remaining four-dimensional associative algebras are *The Non-Semisimple Four-Dimensional Real Algebras*; the complex structures are *The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple*.

## The Quaternions

**Definition and citation.** The **quaternions** $\mathbb{H}$ are the real algebra with basis $1,i,j,k$ and relations
$$
i^{2}=j^{2}=k^{2}=ijk=-1 .
$$
The algebra is associative, unital and noncommutative; it is a **division algebra**: for $q=a+bi+cj+dk$ the conjugate $\bar q=a-bi-cj-dk$ and the norm $N(q)=q\bar q=a^{2}+b^{2}+c^{2}+d^{2}>0$, and $q^{-1}=\bar q/N(q)$ for $q\neq0$. The structure and the analysis are *Quaternions*; over $\mathbb{C}$ the algebra splits as $\mathbb{H}\otimes\mathbb{C}\cong M_{2}(\mathbb{C})$.

**The structure, cited.** $\mathbb{H}$ is the unique (up to isomorphism) four-dimensional real division algebra; it is a central simple associative algebra over $\mathbb{R}$ (a class of order $2$ in the Brauer group); its group of units is $\mathbb{H}^{\times}=\mathbb{H}\setminus\{0\}$; the unit quaternions are the $3$-sphere $S^{3}=\mathrm{Sp}(1)=\mathrm{SU}(2)$ (*Quaternions*, *The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*). The automorphism group is $\mathrm{SO}(3)$ acting on $\operatorname{Im}\mathbb{H}$.

**The identification with $\mathbb{R}^{4}$.** The map $(a,b,c,d)\mapsto a+bi+cj+dk$ is a linear isomorphism $\mathbb{R}^{4}\to\mathbb{H}$. Left multiplication by a unit quaternion $p\in S^{3}$ is an orthogonal rotation of $\mathbb{R}^{4}$; the conjugation $q\mapsto qpq^{-1}$ is a rotation of the imaginary $\mathbb{R}^{3}$.

## The Split Quaternions

**Definition and citation.** The **split quaternions** are
$$
\mathbb{H}^{\mathrm{spl}}\cong M_{2}(\mathbb{R}),
$$
the algebra of $2\times2$ real matrices with the usual product; a presentation is $\langle 1,i,j,k\rangle$ with $i^{2}=-1$, $j^{2}=k^{2}=+1$, $ij=k=-ji$. It is associative, unital, noncommutative, of dimension $4$, and **not** a division algebra: the rank-one matrices are zero divisors, and $\operatorname{diag}(1,0)$, $\operatorname{diag}(0,1)$ are nonzero idempotents; its group of units is $\mathrm{GL}_{2}(\mathbb{R})$. The structure and the analysis are *Split-Quaternions*; the matrix case is *The Matrix Algebras $M_n(\mathbb{R})$*.

**The structure, cited.** $\mathbb{H}^{\mathrm{spl}}\cong M_{2}(\mathbb{R})$ is a central simple algebra over $\mathbb{R}$, split (isomorphic to a full matrix algebra); the norm is the determinant, of indefinite inertia $(2,2)$; the trace is the matrix trace; the unit group is $\mathrm{GL}_{2}(\mathbb{R})$ with identity component $\mathrm{GL}_{2}^{+}(\mathbb{R})$.

**The contrast with $\mathbb{H}$.** The quaternions are a division algebra (positive definite norm, no zero divisors, Brauer class of order $2$); the split quaternions are split, with zero divisors, indefinite norm and trivial Brauer class; $\mathbb{H}$ and $M_{2}(\mathbb{R})$ are the two central simple real algebras of dimension $4$ up to isomorphism, and every four-dimensional central simple real algebra is isomorphic to one of them.

| algebra | presentation | zero divisors | norm | unit group |
|---|---|---|---|---|
| $\mathbb{H}$ | $i^{2}=j^{2}=k^{2}=-1$ | none | positive definite | $\mathbb{H}^{\times}=\mathbb{H}\setminus\{0\}$ |
| $\mathbb{H}^{\mathrm{spl}}\cong M_{2}(\mathbb{R})$ | $i^{2}=-1$, $j^{2}=k^{2}=1$ | yes | determinant, inertia $(2,2)$ | $\mathrm{GL}_{2}(\mathbb{R})$ |

## What the Space Uses

**Citation only.** Both products are cited, not developed: this article states what the algebras are and where they are treated. The space $\mathbb{R}^{4}$ carries **no** product in *$\mathbb{R}^{4}$ Space*: the linear algebra of the space (complex structures, the quaternionic triple, the alternating forms and the Hodge star) is developed in the other articles of the category and uses neither $\mathbb{H}$ nor $\mathbb{H}^{\mathrm{spl}}$.

**The bridge.** The quaternionic triple of *The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple* is the representation of $\mathbb{H}$ on $\mathbb{R}^{4}$ by left multiplication; the algebra product is the multiplication of $\mathbb{H}$ cited above. The identification is of the space with the algebra as a vector space, not a structure of the space.

**Summary.** The quaternions $\mathbb{H}$ are the four-dimensional associative division algebra with $i^{2}=j^{2}=k^{2}=-1$, positive definite norm, unit group $\mathbb{H}\setminus\{0\}$ and unit sphere $S^{3}$; the split quaternions $\mathbb{H}^{\mathrm{spl}}\cong M_{2}(\mathbb{R})$ are the split four-dimensional central simple algebra with zero divisors, determinant norm of inertia $(2,2)$ and unit group $\mathrm{GL}_{2}(\mathbb{R})$; both are cited to their categories, and $\mathbb{R}^{4}$ carries neither product as a structure.
