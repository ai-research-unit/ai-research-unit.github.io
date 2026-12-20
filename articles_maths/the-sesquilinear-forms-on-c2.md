# __The Sesquilinear Forms on $\mathbb{C}^{2}$__

## Introduction

This article treats the sesquilinear forms on $\mathbb C^{2}$: their definition in both conventions, their matrices, the Hermitian and skew-Hermitian cases, the classification of Hermitian forms by signature, the radical, and the correspondence with complex-linear maps under the Hermitian identification. The space is *The Complex Two-Dimensional Space*; the Hermitian form is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$*; the dual is *The Dual of $\mathbb{C}^{2}$ and the Sesquilinear Pairing*. The general theory is *Sesquilinear Forms* and *Hermitian Forms*.

**A sesquilinear form on $\mathbb C^{2}$ is linear in one argument and conjugate-linear in the other; it is represented by a $2\times2$ matrix $M$ via $S(U,V)=U^{\mathsf T}M\bar V$. Its Hermitian part is the matrix $(M+M^{*})/2$, and a Hermitian form on $\mathbb C^{2}$ is determined up to congruence by its signature.**

## Definitions and Matrices

**Sesquilinear forms are linear in the first argument and conjugate-linear in the second; the matrix determines the form and transforms by congruence.**

**Definition.** A form $S:\mathbb C^{2}\times\mathbb C^{2}\to\mathbb C$ is **sesquilinear** (linear in the first argument) when it is linear in $U$ and conjugate-linear in $V$; the opposite convention is conjugate-linear in $U$ and linear in $V$. Every sesquilinear form is
$$
S(U,V)=U^{\mathsf T}M\bar V
$$
for a unique $M\in\mathsf M_{2}(\mathbb C)$.

**Proposition (the matrix and change of basis).** The map $S\mapsto M$ is a complex-linear isomorphism between the sesquilinear forms and $\mathsf M_{2}(\mathbb C)$, of complex dimension $4$; under the change of basis $Q\mapsto BQ$ the transformed matrix is computed as follows: $S(BU,BV)=(BU)^{\mathsf T}M\overline{BV}=U^{\mathsf T}B^{\mathsf T}M\bar B\bar V$, so the new matrix is $B^{\mathsf T}M\bar B$.

*Proof.* Evaluating on the basis pairs determines the entries: $M_{ij}=S(e_{i},e_{j})$. The change-of-basis formula is the displayed computation.

**Proposition (Hermitian and skew-Hermitian).** $S$ is **Hermitian** when $S(V,U)=\overline{S(U,V)}$, equivalently $M^{*}=M$; it is **skew-Hermitian** when $S(V,U)=-S(U,V)$, equivalently $M^{*}=-M$. Every sesquilinear form has a unique decomposition $S=S_{+}+S_{-}$ into a Hermitian and a skew-Hermitian part, with matrices
$$
M_{+}=\frac{M+M^{*}}{2},\qquad M_{-}=\frac{M-M^{*}}{2}.
$$

*Proof.* The conditions on $M$ are read off directly: $S(V,U)=V^{\mathsf T}M\bar U$, and taking the conjugate of $S(U,V)=U^{\mathsf T}M\bar V$ gives $\bar U^{\mathsf T}\bar M V$; symmetry forces $M$ Hermitian. The decomposition is linear algebra: the Hermitian and skew-Hermitian matrices are the $\pm1$ eigenspaces of the involution $M\mapsto M^{*}$ on $\mathsf M_{2}(\mathbb C)$, which has real dimension $8$, with each eigenspace of real dimension $4$.

## Classification and the Radical

**A Hermitian form is classified by its signature; the radical is the set of vectors orthogonal to all others.**

**Definition.** The **radical** of $S$ is $\operatorname{rad}S=\{U:S(U,V)=0\ \forall V\}$; $S$ is **nondegenerate** when $\operatorname{rad}S=\{0\}$.

**Theorem (classification).** A Hermitian form on $\mathbb C^{2}$ is congruent under $\mathrm{GL}_{2}(\mathbb C)$ to
$$
\operatorname{diag}(I_{p},-I_{q},0_{2-p-q}),\qquad p,q\ge0,\ p+q\le2.
$$
The pair $(p,q)$ is the signature, and the radical has complex dimension $2-p-q$; $S$ is nondegenerate iff $p+q=2$ and positive definite iff $(p,q)=(2,0)$.

*Proof.* A Hermitian matrix is diagonalisable by a unitary matrix with real eigenvalues; scaling the eigenvectors reduces the nonzero diagonal entries to $1$ for positive eigenvalues and $-1$ for negative ones, and Sylvester's law of inertia makes $p,q$ invariants. The radical is the kernel of the matrix.

**Remark (the correspondence with operators).** By the Hermitian identification of *The Dual of $\mathbb{C}^{2}$ and the Sesquilinear Pairing*, every sesquilinear form is $S(U,V)=H(LU,V)$ for a unique $L\in\operatorname{End}_{\mathbb C}(\mathbb C^{2})$, and $S$ is Hermitian iff $L=L^{\ast}$; since $H(LU,V)=U^{\mathsf T}L^{\mathsf T}\bar V$, the matrix of $L$ is $M^{\mathsf T}$ in the standard basis.

## Summary

- A sesquilinear form is $S(U,V)=U^{\mathsf T}M\bar V$ for a unique $M\in\mathsf M_{2}(\mathbb C)$; the space has complex dimension $4$.
- $S$ is Hermitian iff $M^{*}=M$; every form splits uniquely into Hermitian and skew-Hermitian parts with matrices $(M\pm M^{*})/2$.
- A Hermitian form is classified by its signature $(p,q)$ with $p+q\le2$; the radical has dimension $2-p-q$.
- Every sesquilinear form is $H(LU,V)$ for a unique operator $L$, and it is Hermitian iff $L=L^{\ast}$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the carrier.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c2.html), for $H$.
- [The Dual of $\mathbb{C}^{2}$ and the Sesquilinear Pairing](the-dual-of-c2-and-the-sesquilinear-pairing.html), for the identification.
- *Sesquilinear Forms*, for the general theory.
