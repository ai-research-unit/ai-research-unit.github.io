# __The Jordan Eigenspace Decomposition of the Four Symmetrised Products__

## Introduction

Each of the four products on the biquaternion algebra has a symmetrisation, its symmetric half under the interchange of the arguments. The symmetrisation is commutative; it is a Jordan algebra for one of the four products and not for the other three. For an idempotent $e$ of the symmetrisation the operator $L(e)\tilde X=e\bullet\tilde X$ is diagonalisable, and its eigenspaces are the Jordan spaces $J_\lambda(e)$. Where the product is a Jordan algebra the eigenvalues of $L(e)$ at a rank-one idempotent lie in $\{0,\tfrac12,1\}$ and the three spaces carry the multiplication rules of the Jordan calculus; where they do not, the calculus fails in one of two ways.

This article compares the four cases. The construction of each case is proved in its product article: [The Plain Bilinear Product](the-plain-bilinear-product.html), [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html). The comparison of the four symmetrisations as products — their images, units, defects and cones — is *The Plain Bilinear Product*, §*The Three Companions*. The associative four-corner decomposition of the biquaternion algebra is [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html); it is a different construction, and this article does not use its name.

## The Operator and the Jordan Spaces

**Definition (the four symmetrisations).**
$$
\tilde Q_1\bullet\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1\bigr),\qquad
\tilde Q_1\bullet_{\natural}\tilde Q_2=\tfrac12\bigl(\tilde Q_1^{\natural}\tilde Q_2+\tilde Q_2^{\natural}\tilde Q_1\bigr),
$$
$$
\tilde Q_1\bullet_{*}\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2^{*}+\overline{\tilde Q_2\tilde Q_1^{*}}\bigr),\qquad
\tilde Q_1\bullet_{\natural*}\tilde Q_2=\tfrac12\bigl(\tilde Q_1^{\natural}\tilde Q_2^{*}+\overline{\tilde Q_2^{\natural}\tilde Q_1^{*}}\bigr).
$$

**Definition (multiplication operator and Jordan spaces).** For a symmetrisation $\star$ the **multiplication operator** is $L(\tilde Q_1)\tilde X=\tilde Q_1\star\tilde X$. For an idempotent $e$, the **Jordan space** $J_\lambda(e)$ is the eigenspace of $L(e)$ for the eigenvalue $\lambda$. The **quadratic representation** is $U(\tilde Q_1)=2L(\tilde Q_1)^2-L(\tilde Q_1\star\tilde Q_1)$.

**Proposition (the admissible spectra).** Let $e$ be an idempotent of a commutative product which is a Jordan algebra and let $e'=e_t-e$. Then $L(e)$ has eigenvalues in $\{0,\tfrac12,1\}$, the space splits as
$$
\mathbb{B}=J_1(e)\oplus J_{1/2}(e)\oplus J_0(e),
$$
and the three spaces multiply as
$$
J_1\star J_1\subset J_1,\qquad J_1\star J_{1/2}\subset J_{1/2},\qquad J_1\star J_0=0,\qquad J_{1/2}\star J_{1/2}\subset J_1\oplus J_0 .
$$
At a rank-one idempotent the three spaces have dimensions $1,2,1$; at $e=e_t$ the operator is the identity and the splitting is $\mathbb{B}\oplus0\oplus0$.

*Proof.* The eigenvalue of $L(e)$ on $J_\lambda$ is $\lambda$, and $L(e)^2$ and $L(e)$ satisfy the relation forced by the Jordan identity at a rank-one idempotent: the minimal polynomial of $L(e)$ divides $\lambda(\lambda-\tfrac12)(\lambda-1)$. The product rules are the commutativity of $L(e)$ with the multiplication and $e\star e'=0$. The dimensions are those of the classical Jordan algebra of degree two $H_2(\mathbb{C})$. The statement is the general form of the computation verified in *The Plain Bilinear Product*, §*The Jordan Eigenspace Decomposition of the Symmetrised Product*.

## The Four Cases

### The Plain Bilinear Symmetrisation: the Full Decomposition

The idempotents are $0$, $e_t$ and the rank-one $\tfrac12(e_t\pm i\vec u)$ with $\lvert\vec u\rvert=1$. At $e=\tfrac12(e_t+i\vec e_x)$ the eigenvalues of $L(e)$ are $1,\tfrac12,0$ with multiplicities $1,2,1$ and
$$
\mathbb{B}_1=\mathbb{C}e,\qquad \mathbb{B}_{1/2}=\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z,\qquad \mathbb{B}_0=\mathbb{C}e',
$$
with $e'=\tfrac12(e_t-i\vec e_x)$. The three spaces obey the rules of the Proposition, and the algebra is a Jordan algebra of degree two, with trace $2t$ and determinant $t^2-\lvert\vec s\rvert^2$ on the Hermitian subspace. The middle block carries the population–coherence reading recorded in *The Plain Bilinear Product*: $\mathbb{B}_1$ and $\mathbb{B}_0$ are the populations of the state and of its complement, $\mathbb{B}_{1/2}$ is the coherence plane, and the eigenvalue $\tfrac12$ is the factor that a dephasing channel applies to that plane. At $e=e_t$ the operator is the identity and the splitting collapses to $\mathbb{B}_1=\mathbb{B}$.

### The Quaternionic Bilinear Symmetrisation: the Collapsed Case

The idempotents are $0$ and $e_t$. At $e_t$ the operator $L(e_t)\tilde X=\langle e_t,\tilde X\rangle_{\natural}e_t$ has eigenvalues $1,0,0,0$, with
$$
\mathbb{B}_1=\mathbb{C}e_t,\qquad \mathbb{B}_0=\mathbb{B}_V=\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z .
$$
The first two rules hold and the third fails: $\mathbb{B}_0\bullet_{\natural}\mathbb{B}_0\subset\mathbb{B}_1$ and not $\subset\mathbb{B}_0$, since $\vec e_x\bullet_{\natural}\vec e_x=e_t$. The failed rule is the failure of the Jordan identity, and the defect is one-dimensional. The image of the symmetrisation is the line $\mathbb{C}e_t$ and the product is scalar-valued.

### The Plain Sesquilinear Symmetrisation: the Same Collapsed Case

The idempotents are $0$ and $e_t$; the image is the line $\mathbb{C}e_t$, now by the positive definite form $H$. At $e_t$ the operator has eigenvalues $1,0,0,0$, with the same two spaces and the same failed rule, $\mathbb{B}_0\bullet_{*}\mathbb{B}_0\subset\mathbb{B}_1$, since $\vec e_x\bullet_{*}\vec e_x=e_t$. The defect is again one-dimensional; the two central products differ in the sign inside the defect and in the definiteness of the form, not in the pattern of the spaces.

### The Quaternionic Sesquilinear Symmetrisation: No Decomposition

The idempotents are $0$ and $e_t$. At $e_t$ the operator is the Hermitian involution, $L(e_t)\tilde X=\tilde X^{*}$, with eigenvalues $1$ and $-1$ of multiplicities $1$ and $3$. Since $-1\notin\{0,\tfrac12,1\}$, no splitting into Jordan spaces exists. The eigenspace splitting
$$
\mathbb{B}=\mathbb{B}_{+1}\oplus\mathbb{B}_{-1},\qquad \mathbb{B}_{+1}=\mathbb{C}e_t,\quad \mathbb{B}_{-1}=\mathbb{B}_V,
$$
is the stand-in, and it is not a Jordan decomposition: $\vec e_x\bullet_{\natural*}\vec e_x=-e_t$ leaves $\mathbb{B}_{-1}$. The defect is four-dimensional, the image of the symmetrisation is the whole algebra, and there is no unit.

## The Comparison

| | $\bullet$ | $\bullet_{\natural}$ | $\bullet_{*}$ | $\bullet_{\natural*}$ |
|---|---|---|---|---|
| idempotents | $0$, $e_t$, $\tfrac12(e_t\pm i\vec u)$ | $0$, $e_t$ | $0$, $e_t$ | $0$, $e_t$ |
| eigenvalues of $L(e_t)$ | $1,\tfrac12,\tfrac12,0$ | $1,0,0,0$ | $1,0,0,0$ | $1,-1,-1,-1$ |
| splitting at a rank-one idempotent | $1+2+1$ | none | none | none |
| splitting at $e_t$ | $\mathbb{B}$ | $\mathbb{C}e_t\oplus\mathbb{B}_V$ | $\mathbb{C}e_t\oplus\mathbb{B}_V$ | $\mathbb{C}e_t\oplus\mathbb{B}_V$ |
| rule that fails | none | $J_0\star J_0\subset J_0$ | $J_0\star J_0\subset J_0$ | no splitting exists |
| defect | $0$ | $1$ | $1$ | $4$ |

**Corollary (one Jordan algebra among the four).** Only the plain bilinear symmetrisation has the full decomposition and the three rules; the two central symmetrisations collapse to a two-piece splitting with a failed rule, and the quaternionic sesquilinear symmetrisation has no splitting at all. The identity and defect table, with the images, units and cones, is *The Plain Bilinear Product*, §*The Three Companions*.

**Remark (the Jordan spaces are not the Peirce corners).** The spaces of this article are the eigenspaces of $L(e)$ in a commutative symmetrisation. The four-corner spaces $\mathbb{B}_{st}=\tilde\Pi_s\mathbb{B}\tilde\Pi_t$ of the associative algebra are built from two idempotents by left and right multiplication and are owned by [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html). The two constructions agree in no case: the plain symmetrisation has three spaces of dimensions $1,2,1$ on a complex algebra, the four-corner decomposition has four lines.

## Summary

| object | value |
|---|---|
| symmetrisation with a Jordan algebra | $\bullet$ alone |
| full splitting | $1+2+1$ at a rank-one idempotent of $\bullet$ |
| collapsed splitting | $\bullet_{\natural}$ and $\bullet_{*}$ at $e_t$, one failed rule, defect $1$ each |
| no splitting | $\bullet_{\natural*}$ at $e_t$, eigenvalues $1,-1,-1,-1$, defect $4$ |
| reading of the middle block | populations and coherence plane, in *The Plain Bilinear Product* |

## Further Reading

- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the full decomposition, the population–coherence reading and the three-companions table.
- [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), for the collapsed case and its defect.
- [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html), for the second collapsed case.
- [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the case with no decomposition.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the associative four-corner construction.
- [The Jordan Structure of the Symmetric Plain Product of the Quaternions](the-jordan-structure-of-the-symmetric-plain-product-of-the-quaternions.html), for the real mirror of the plain case.
