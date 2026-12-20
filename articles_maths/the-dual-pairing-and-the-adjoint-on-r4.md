# __The Dual Pairing and the Adjoint on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ the dual $(\mathbb{R}^{4})^{*}$ has dimension $4$ and the evaluation pairing is the canonical bilinear map $(\mathbb{R}^{4})^{*}\times\mathbb{R}^{4}\to\mathbb{R}$. Once a nondegenerate form $G$ is fixed (Euclidean $(4,0)$, Lorentzian $(3,1)$, or split $(2,2)$), the adjoint is $T^{*}=G^{-1}T^{\mathsf T}G$, and the skew part of $\operatorname{End}(\mathbb{R}^{4})$ is $\mathfrak{so}(4)$ of dimension $6$. This article treats the dual, the transpose, the adjoint for the three forms, and the identifications of the alternating forms with the skew endomorphisms. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *The Dual Pairing and the Adjoint*.

## The Dual Space and the Pairing

**The dual.** $(\mathbb{R}^{4})^{*}=\operatorname{Hom}_{\mathbb{R}}(\mathbb{R}^{4},\mathbb{R})$ has dimension $4$ with dual basis $e^t,e^x,e^y,e^z$; a functional is $x\mapsto\sum_{i=1}^{4}a_{i}x_{i}$ for a unique $a\in\mathbb{R}^{4}$.

**The pairing and the matrices.** Evaluation is nondegenerate; in coordinates functionals are rows and vectors are columns; a basis change $P$ transforms the dual basis by $(P^{\mathsf T})^{-1}$. The double dual is canonically $\mathbb{R}^{4}$.

**Annihilators.** $\dim U^{\circ}=4-\dim U$: a line annihilates a hyperplane of functionals, a plane annihilates a plane, a hyperplane annihilates a line; the annihilator map reverses inclusions (*The Subspaces of $\mathbb{R}^{4}$*).

**The transpose.** For $T\in\operatorname{End}(\mathbb{R}^{4})$ the transpose $T^{\mathsf T}:(\mathbb{R}^{4})^{*}\to(\mathbb{R}^{4})^{*}$, $f\mapsto f\circ T$, has the transposed matrix; $(ST)^{\mathsf T}=T^{\mathsf T}S^{\mathsf T}$; $T$ and $T^{\mathsf T}$ share the characteristic polynomial and the determinant.

## The Adjoint Relative to a Form

**Definition.** With $G$ the matrix of a nondegenerate symmetric bilinear form $b$, the **adjoint** of $T$ is the unique $T^{*}$ with
$$
b(Tx,y)=b(x,T^{*}y)\quad\text{for all }x,y\in\mathbb{R}^{4},\qquad T^{*}=G^{-1}T^{\mathsf T}G.
$$

**The Euclidean case.** $G=I_{4}$: $T^{*}=T^{\mathsf T}$. The self-adjoint endomorphisms are the symmetric $4\times4$ matrices, a space of dimension $10$; the skew-symmetric ones form $\mathfrak{so}(4)$ of dimension $6$, identified with $\Lambda^{2}\mathbb{R}^{4}$ and isomorphic to $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$; the Euclidean orthogonal group is $\mathrm{O}(4)$ (*The Matrix Groups on $\mathbb{R}^{4}$*). The skew endomorphisms split according to the self-dual and anti-self-dual $2$-forms (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

**The Lorentzian case.** For $G=\operatorname{diag}(-1,1,1,1)$ of inertia $(3,1)$, $T^{*}=G^{-1}T^{\mathsf T}G$; the $G$-skew maps form $\mathfrak{so}(3,1)$ of dimension $6$, isomorphic to $\mathfrak{sl}_{2}(\mathbb{C})$ as a real Lie algebra; the group $T^{*}T=I$ is $\mathrm{O}(3,1)$ (*The Lorentzian Metric on $\mathbb{R}^{3,1}$*).

**The split case.** For $G=\operatorname{diag}(1,1,-1,-1)$ of inertia $(2,2)$, the $G$-skew maps form $\mathfrak{so}(2,2)$ of dimension $6$, isomorphic to $\mathfrak{sl}_{2}(\mathbb{R})\oplus\mathfrak{sl}_{2}(\mathbb{R})$.

**The symmetric and skew decomposition.** Every $T$ decomposes as $T=\tfrac12(T+T^{*})+\tfrac12(T-T^{*})$; for the Euclidean form the dimensions are $10+6=16=\dim\operatorname{End}(\mathbb{R}^{4})$.

**The trace form.** $b$ gives $\flat:\mathbb{R}^{4}\to(\mathbb{R}^{4})^{*}$, $x\mapsto b(x,\cdot)$; the adjoint is $T^{*}=\flat^{-1}T^{\mathsf T}\flat$. The Killing form of $\mathfrak{so}(4)$ is the sum of the Killing forms of the two $\mathfrak{so}(3)$ factors, negative definite; under the identification with $\Lambda^{2}$ it is a negative-definite multiple of the Plücker form restricted to the skew part.

## The Alternating Forms, the Star and the Skew Maps

**The identification with $\Lambda^{2}$.** A $2$-form $\omega$ is an alternating bilinear form on $\mathbb{R}^{4}$, an element of $\Lambda^{2}(\mathbb{R}^{4})^{*}$ of dimension $6$; a skew endomorphism $T$ corresponds to $\omega(x,y)=b(Tx,y)$; with $G=I$ this is the map $T\mapsto T^{\mathsf T}\cdot$ sending the skew matrix to its entries $(t_{ij})$ in the basis $e^{i}\wedge e^{j}$, a linear isomorphism $\mathfrak{so}(4)\cong\Lambda^{2}(\mathbb{R}^{4})^{*}$.

**The Hodge star.** Given a metric and a volume form, the star acts on $\Lambda^{2}(\mathbb{R}^{4})^{*}$ with $\star^{2}=(-1)^{q}$: at $(4,0)$ and $(2,2)$ the eigenvalues are $\pm1$ and $\Lambda^{2}=\Lambda^{2}_{+}\oplus\Lambda^{2}_{-}$ ($3+3$), the self-dual and anti-self-dual $2$-forms; at $(3,1)$ the star has square $-1$ and gives a complex structure on $\Lambda^{2}(\mathbb{R}^{4})^{*}$ (no real split) (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

**The skew maps and the two $\mathfrak{so}(3)$.** At $(4,0)$ the split $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ corresponds to the decomposition of the skew matrices into the self-dual and anti-self-dual parts; the two factors act on the two families of planes (*The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*).

**Summary.** On $\mathbb{R}^{4}$ the dual has dimension $4$ with the evaluation pairing and the annihilator of a plane is a plane; the transpose is the dual map; the adjoint relative to the Euclidean, Lorentzian or split form is $T^{*}=G^{-1}T^{\mathsf T}G$, with self-adjoint space of dimension $10$ and skew part $\mathfrak{so}(4)$ or $\mathfrak{so}(3,1)$ or $\mathfrak{so}(2,2)$ of dimension $6$; the skew endomorphisms are identified with the $2$-forms, and the star splits them into self-dual and anti-self-dual halves at $(4,0)$ and $(2,2)$.
