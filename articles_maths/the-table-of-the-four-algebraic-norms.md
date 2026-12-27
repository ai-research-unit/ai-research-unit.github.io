# __The Table of the Four Algebraic Norms__

## Introduction

The biquaternion algebra carries four algebraic norms, the diagonals of its four forms: the plain norm $P$, the quaternionic norm $N$, the Hermitian norm $H$ and the Krein norm $\mathrm{Kr}$. This article is the comparison of the norms: it gathers the four in one table and reads from the table what separates them — the value ring, the Gram matrix, the inertia, the null set, multiplicativity and definiteness. The four individual articles are *The Algebraic Norm of the Plain Bilinear Product*, *The Algebraic Norm of the Quaternionic Bilinear Product*, *The Algebraic Norm of the Plain Sesquilinear Product* and *The Algebraic Norm of the Quaternionic Sesquilinear Product*; the forms are *Comparison of the Four Products, Their Forms and Their Halves*. Their restrictions to the informational sector $\mathbb{B}_\Psi$ and the material sector $\mathbb{B}_\Phi$, and the positive cone on the former, are in [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html).

## The Table of the Four Algebraic Norms

| Full norm name | Reduced name | Letter | Norm | Expression with $\mathrm{Sc}$ | Coordinates | Gram | Inertia over $\mathbb{R}$ | Null set | Values land in |
|---|---|---|---|---|---|---|---|---|---|
| The general plain bilinear algebraic norm | **Plain Norm** | $P$ | $\langle\cdot\rangle$ | $\mathrm{Sc}(\tilde Q^{2})$ | $\sum_\mu \varepsilon_\mu Q_\mu^{2}$ | $\mathrm E$ | $(4,4)$ | the complex cone | $\mathbb{C}$ |
| The general quaternionic bilinear algebraic norm | **Quaternionic Norm** | $N$ | $\langle\cdot\rangle_{\natural}$ | $\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$ | $\sum_\mu Q_\mu^{2}$ | $\mathrm I_4$ | $(4,4)$ | $\mathcal N$, the zero-divisor cone | $\mathbb{C}$ |
| The general plain sesquilinear algebraic norm | **Hermitian Norm** | $H$ | $\langle\cdot\rangle_{*}$ | $\mathrm{Sc}(\tilde Q\tilde Q^{*})$ | $\sum_\mu\lvert Q_\mu\rvert^{2}$ | $\mathrm I_4$ | $(8,0)$ | $\{0\}$ | $\mathbb{R}$ |
| The general quaternionic sesquilinear algebraic norm | **Krein Norm** | $\mathrm{Kr}$ | $\langle\cdot\rangle_{\natural*}$ | $\mathrm{Sc}(\tilde Q^{\natural}\tilde Q^{*})$ | $\sum_\mu\varepsilon_\mu\lvert Q_\mu\rvert^{2}$ | $\mathrm E$ | $(2,6)$ | $\mathcal K$, the Krein cone | $\mathbb{R}$ |

The table separates the four by their letter, the product under $\mathrm{Sc}$, their coordinates, their Gram matrix, the inertia of the realification and the null set. Multiplicativity singles out $N$ and definiteness singles out $H$, so $N$ answers when is the element invertible and $H$ answers what is the distance. The plain and the Krein norms are the two indefinite remainders, one complex and one real, and each is the sign-flipped twin of a working norm: $P$ is $N$ with the sign of the vector part reversed, $\mathrm{Kr}$ is $H$ with the same reversal.

**The null set of the first row.** The complex cone omitted in the first row is the complex cone of *The Algebraic Norm of the Plain Bilinear Product*: a complex cone of complex dimension $3$ and real dimension $6$, smooth off the origin, with link $S^{2}\times S^{3}$, the complex-linear image of the zero-divisor cone $\mathcal N$.

## What the Four Algebraic Norms Separate

**Proposition (no algebraic norm is both definite and multiplicative).** No function $g$ on $\mathbb{B}$ with $g(0)=0$ is both definite — real-valued and non-zero off the origin — and multiplicative.

*Proof.* The algebra has zero divisors, $(e_t+i\vec e_x)(e_t-i\vec e_x)=0$ with $e_t\pm i\vec e_x\neq0$ and $\langle e_t\pm i\vec e_x\rangle_{\natural}=1+i^{2}=0$. A multiplicative function $g$ with $g(0)=0$ would give $g(e_t+i\vec e_x)g(e_t-i\vec e_x)=g(0)=0$, so one of the two values is zero on a non-zero element, against definiteness. The argument uses neither commutativity nor symmetry.

**Corollary.** $\langle\cdot\rangle_{*}$ is definite and not multiplicative; $\langle\cdot\rangle_{\natural}$ is multiplicative and not definite; and no third algebraic norm of the four repairs the split. The multiplicative one and the definite one are different objects, and that difference is the failure of the biquaternions to be a division algebra.

**Proposition (only $\langle\cdot\rangle_{\natural}$ is multiplicative).** Of the four algebraic norms, $\langle\cdot\rangle_{\natural}$ alone satisfies $\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$.

*Proof.* $\langle\cdot\rangle_{\natural}$ is multiplicative by the determinant in the $2\times2$ matrix model. The other three are not, each refuted by one substitution. For $\langle\cdot\rangle$: $\langle\vec e_x\vec e_y\rangle=\langle\vec e_z\rangle=-1$ while $\langle\vec e_x\rangle\langle\vec e_y\rangle=(-1)(-1)=1$. For $\langle\cdot\rangle_{*}$: with $\tilde Q=\vec e_x+i\vec e_y$ one has $\langle\tilde Q\rangle_{*}=2$, $\tilde Q^{2}=0$ and hence $\langle\tilde Q^{2}\rangle_{*}=0\neq4=\langle\tilde Q\rangle_{*}^{2}$. For $\langle\cdot\rangle_{\natural*}$: with $\tilde Q_2=e_t+\vec e_x$ and $\tilde Q=e_t-\vec e_x$ both norms are zero while $\tilde Q_2\tilde Q=2e_t$ has norm $4$.

## The Four Strata

The two properties cut the four algebraic norms into three non-empty cells and one empty cell:

| | definite | not definite |
|---|---|---|
| **multiplicative** | empty | $\langle\cdot\rangle_{\natural}$ |
| **not multiplicative** | $\langle\cdot\rangle_{*}$ | $\langle\cdot\rangle$ and $\langle\cdot\rangle_{\natural*}$ |

The empty cell is the proposition above. The multiplicative norm is complex-valued and vanishes on the zero-divisor cone; the definite norm is real and is the square of the Euclidean norm; the two remaining norms are the complex quadratic form $P$ and the real indefinite form $\mathrm{Kr}$.

**What the four norms answer.** The quaternionic norm decides regularity: $\tilde Q$ is N-Regular if and only if $N(\tilde Q)\neq0$, and by the theorem of *N-Regular Elements in the Biquaternion Algebra* this holds if and only if $\tilde Q$ is invertible. The Hermitian norm decides the topology and the distance: its square root is the Euclidean norm of $\mathbb{B}\cong\mathbb{R}^{8}$. The plain norm decides nothing: the unit $e_t+\vec e_x$ has norm zero and the zero divisor $e_t+i\vec e_x$ has norm $2$. The Krein norm decides no algebraic property either: its positive region is contained in the invertibles and the zero divisors are contained in $\{\mathrm{Kr}\le0\}$, but the inclusions are not equalities and the null cone carries both units and zero divisors.

## The Qualified Letter Conditions

**Definition (the qualified regular and the qualified degenerate).** A biquaternion is **non-vanishing at a letter** when the value of that letter is non-zero, and **vanishing at a letter** when the value is zero. Unqualified **N-Regular** means the norm condition $\langle\tilde Q\rangle_{\natural}\neq0$ and **N-Null** means $\langle\tilde Q\rangle_{\natural}=0$; a **$P$-regular** one has $P(\tilde Q)\neq0$, and the $H$ and $\mathrm{Kr}$ cases read the same way.

The four conditions are polynomial equations on the eight real coordinates, homogeneous of degree two: two real equations for the complex-valued $P$ and $N$, one for the real-valued $H$ and $\mathrm{Kr}$, and each defines a cone with apex the origin. Written out,

$$
P(\tilde Q)=Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}=0,\qquad
\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=0,
$$
$$
H(\tilde Q)=\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}=0,\qquad
\mathrm{Kr}(\tilde Q)=\lvert Q_t\rvert^{2}-\lvert Q_x\rvert^{2}-\lvert Q_y\rvert^{2}-\lvert Q_z\rvert^{2}=0.
$$

**The four degenerate sets.** The $P$-degenerate set is the complex cone $\{P=0\}$, of real dimension $6$. The non-invertible set is the zero-divisor cone $\mathcal N$, of real dimension $6$. The $\mathrm{Kr}$-degenerate set is the real cone $\mathcal K$, of real dimension $7$. The $H$-degenerate set is the origin alone: $H$ is a sum of four non-negative terms, so it vanishes only where every coefficient vanishes.

| Letter | degenerate set | $\dim_{\mathbb R}$ | Contains a unit | Equals the non-invertibles |
|---|---|---|---|---|
| $P$ | the complex cone $\{P=0\}$ | $6$ | yes | no |
| $N$ | $\mathcal N$, the origin together with the zero divisors | $6$ | no | **yes** |
| $H$ | $\{0\}$ | $0$ | no | no |
| $\mathrm{Kr}$ | $\mathcal K$, the real cone $\{\mathrm{Kr}=0\}$ | $7$ | yes | no |

**Proposition (only the non-invertible set is the non-invertible set).** The non-invertible biquaternions are the origin and the zero divisors, $\{N=0\}=\{0\}\cup\mathcal Z$, and they alone are the non-invertibles. The $P$-degenerate set and the $\mathrm{Kr}$-degenerate set contain units, and the $H$-degenerate set contains the origin alone; none of the three is the non-invertible set.

*Proof.* The identity $\langle\tilde Q\rangle_{\natural}=\det\mathsf M_2(\tilde Q)$ identifies $\{N=0\}$ with the singular matrices of $M_2(\mathbb{C})$, which are the zero matrix and the zero divisors. The unit $e_t+\vec e_x$ has $P(e_t+\vec e_x)=\mathrm{Kr}(e_t+\vec e_x)=1-1=0$ and $N(e_t+\vec e_x)=1+1=2$, so the $P$ and $\mathrm{Kr}$ sets contain a unit. The $H$ case is the sum of four non-negative terms.

**Remark (the four sets are distinct).** The unit $e_t+\vec e_x$ is $P$-degenerate and $\mathrm{Kr}$-degenerate, not non-invertible; the zero divisor $e_t+i\vec e_x$ is non-invertible and $\mathrm{Kr}$-degenerate, with $P(e_t+i\vec e_x)=1-i^{2}=2$; the zero divisor $\vec e_x+i\vec e_y$ is $P$-degenerate and non-invertible, with $\mathrm{Kr}(\vec e_x+i\vec e_y)=-(1+1)=-2$; and $\sqrt2 e_t+\vec e_x+i\vec e_y$ is $\mathrm{Kr}$-degenerate, with $P=N=2$. The $H$-degenerate set is the origin alone. The four sets are therefore pairwise distinct.

**Remark (the zero element).** The origin is degenerate for all four letters, and it is neither an invertible element nor a zero divisor. A degenerate biquaternion is therefore not the same object as a zero divisor for any letter; the $N$ case is the closest, its set being the origin together with the zero divisors.

**Remark (the existing names).** **N-Regular** and **N-Null** are the $N$-pair of *Introduction to the Four Strata of N-Regularity and Radiality*, the two halves of its partition of $\mathbb{B}$ into $\{N\neq0\}$ and the null cone $\{N=0\}$; by the theorem of *N-Regular Elements in the Biquaternion Algebra*, the first half is the group of invertibles. $\mathrm{Kr}$-regular and $\mathrm{Kr}$-degenerate are the **Krein-regular** and **Krein-degenerate** of *Kr-Regularity and Degeneracy in the Biquaternion Algebra*, whose halves are *The Kr-Regular Stratum* and *The Kr-Degenerate Stratum*. The $P$ and $H$ qualifiers are the same construction on the other two letters, named here to close the four; neither decides invertibility.

**Remark (the unqualified words).** Unqualified **N-Regular** means the norm condition $N(\tilde Q)\neq0$, and **N-Null** means $N(\tilde Q)=0$; it is not read as Radial. Unqualified **Radial** means $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}\neq0$ and **Non-Radial** means $B^{2}=0$, of *The Spectrum of a Biquaternion*. A letter is therefore written whenever one of the other three algebraic norms is meant.

**The four non-vanishing sets.** The $P$-regular set is the complement of the complex cone, open and dense of real dimension $8$; it is not a group, since $(e_t+i\vec e_x)(e_t-i\vec e_x)=0$ with both factors $P$-regular of value $2$. The N-Regular set (the $N$-set) is the group of invertibles $\mathbb{B}^{\times}$, open and dense and a group. The $H$-regular set is $\mathbb{B}\setminus\{0\}$, open and dense, and not a group, since it contains the zero divisors. The $\mathrm{Kr}$-regular set is the complement of $\mathcal K$, open and dense with exactly two connected components, the positive and the negative regions, and it is not a group; it is the N-regular set of *The Kr-Regular Stratum*.

## The Four Collapse to Two on Real Elements

For elements with real coefficients the coefficientwise conjugation is the identity, so the star becomes the quaternion conjugation and the four functions collapse two-by-two:

$$
\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\langle\tilde Q_1,\tilde Q_2\rangle,\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}.
$$

On the real quaternion subspace the Hermitian norm and the quaternionic norm agree and are the positive definite sum of four squares; the Krein norm and the plain norm agree and are the Lorentz quadratic form $q_t^{2}-q_x^{2}-q_y^{2}-q_z^{2}$ of inertia $(1,3)$. On the whole complex algebra the four are distinct functions: on $\vec e_x$, $i\vec e_x$ and $ie_t$ their value triples are $(-1,1,-1)$ for $P$, $(-1,-1,-1)$ for $N$, $(1,1,1)$ for $H$ and $(-1,-1,1)$ for $\mathrm{Kr}$.

## Commutativity, Multiplicativity and Definiteness

**The precise claim.** The proposition of §*What the Four Algebraic Norms Separate* is the organising fact of the table, and it is often paraphrased as the statement that no form on $\mathbb{B}$ can be both commutative and definite. The paraphrase misplaces the word. Commutativity is a property of a product; a form is symmetric or conjugate-symmetric, and both of the bilinear forms are symmetric here.

**Symmetry is not the failing property.** The scalar part of a product is symmetric,

$$
\mathrm{Sc}(\tilde Q_1\tilde Q_2)=\mathrm{Sc}(\tilde Q_2\tilde Q_1),
$$

because the commutator is purely vector, $[\tilde Q_1,\tilde Q_2]=2\vec Q_1\times\vec Q_2$, and the scalar part kills it. This is why $\langle\cdot,\cdot\rangle$ and $\langle\cdot,\cdot\rangle_{\natural}$ are symmetric and why $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural*}$ are conjugate-symmetric.

**The mechanism is the zero divisors.** Let $g$ be multiplicative and definite, and let $z_\pm=e_t\pm i\vec e_x$. Then $z_+z_-=0$ with $z_\pm\neq0$, so $g(z_+)g(z_-)=g(0)=0$, contradicting definiteness. No commutativity is used. Conversely, in a finite-dimensional associative real algebra without zero divisors, left multiplication is invertible for every nonzero element and the determinant is both definite up to sign and multiplicative; it is the zero divisors that force the split.

**The Hurwitz comparison.** In $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ and $\mathbb{O}$ the norm form is both definite and multiplicative, because there are no zero divisors; the two senses of *norm* coincide. In $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the complexification creates zero divisors, and the quaternionic norm keeps multiplicativity while the Hermitian norm keeps definiteness.

## Matrix Words

| Norm | Block $A=\mathsf M_2(\tilde Q)$ | Pauli $4\times4$, $L=\mathrm I_2\otimes A$ | Axis-free $M=L_{\mathrm{axf}}(\tilde Q)$ |
|---|---|---|---|
| $P$ | $\tfrac12\operatorname{tr}(A^2)$ | $\tfrac14\operatorname{tr}(L^2)$ | $\tfrac14\operatorname{tr}(M^2)$ |
| $N$ | $\det A=\tfrac12\operatorname{tr}(A^{\natural}A)$ | $\tfrac14\operatorname{tr}(L^{\mathsf T}L)$ | $\tfrac14\operatorname{tr}(M^{\mathsf T}M)$ |
| $H$ | $\tfrac12\operatorname{tr}(A^{\dagger}A)$ | $\tfrac14\operatorname{tr}(L^{\dagger}L)$ | $\tfrac14\operatorname{tr}(M^{\dagger}M)$ |
| $\mathrm{Kr}$ | $\tfrac12\operatorname{tr}(A^{\natural}A^{\dagger})$ | $\tfrac14\operatorname{tr}(L^{\mathsf T}L^{\dagger})$ | $\tfrac14\operatorname{tr}(M^{\mathsf T}M^{\dagger})$ |

**The one collapse.** Only the quaternionic word is a scalar matrix: $A^{\natural}A=N(\tilde Q)\mathrm I_2$ and $L^{\mathsf T}L=M^{\mathsf T}M=N(\tilde Q)\mathrm I_4$. The determinants are $\det A=N(\tilde Q)$ and $\det L=\det M=N(\tilde Q)^2$: the quaternionic norm is the determinant at the element size and the square root of the determinant at the regular size.

**The factor.** A trace word carries the reciprocal of the dimension of its carrier, $\tfrac12$ for the plane and $\tfrac14$ for the algebra; the determinants carry the exponent of their carrier, $1$ at the element size and $2$ at the regular size, because they are normalised at the identity.

## The Four Algebraic Norms on the Remarkable Subspaces

**The diagonal.** The restriction of an algebraic norm to a subspace $U$ is the ambient norm read on the elements of $U$, and it is the diagonal of the restricted form, $\langle\tilde Q\rangle=\digamma_{\mathrm{map}}(\tilde Q,\tilde Q)$. On the four real-type subspaces the form is real and the norm recovers it by polarisation; on the two complex subspaces the norm is complex and the polarisation recovers the bilinear forms but gives only the real part of the sesquilinear ones. The inertias below are the inertias over $\mathbb{R}$ of the real quadratic form obtained by realifying $U$; on the two complex subspaces they are the inertias of the real parts of the complex norms.

The values are these, in the coordinates of each subspace.

| subspace | element | plain | Hermitian | quaternionic | Krein |
|---|---|---|---|---|---|
| $\mathbb{B}_{C}$ | $Ae_t$ | $A^{2}$ | $\lvert A\rvert^{2}$ | $A^{2}$ | $\lvert A\rvert^{2}$ |
| $\mathbb{B}_{V}$ | $\vec P$ | $-\sum_kP_k^{2}$ | $\sum_k\lvert P_k\rvert^{2}$ | $\sum_kP_k^{2}$ | $-\sum_k\lvert P_k\rvert^{2}$ |
| $\mathbb{B}_{H}$ | $h$ | $h_t^{2}-\lvert\vec h\rvert^{2}$ | $\lvert h\rvert^{2}$ | $\lvert h\rvert^{2}$ | $h_t^{2}-\lvert\vec h\rvert^{2}$ |
| $\mathbb{B}_{iH}$ | $ih$ | $-h_t^{2}+\lvert\vec h\rvert^{2}$ | $\lvert h\rvert^{2}$ | $-\lvert h\rvert^{2}$ | $h_t^{2}-\lvert\vec h\rvert^{2}$ |
| $\mathbb{B}_{\Psi}$ | $q_te_t+i\vec q'$ | $q_t^{2}+\lvert\vec q'\rvert^{2}$ | $q_t^{2}+\lvert\vec q'\rvert^{2}$ | $q_t^{2}-\lvert\vec q'\rvert^{2}$ | $q_t^{2}-\lvert\vec q'\rvert^{2}$ |
| $\mathbb{B}_{\Phi}$ | $iq'_te_t+\vec q$ | $-q_t'^{2}-\lvert\vec q\rvert^{2}$ | $q_t'^{2}+\lvert\vec q\rvert^{2}$ | $-q_t'^{2}+\lvert\vec q\rvert^{2}$ | $q_t'^{2}-\lvert\vec q\rvert^{2}$ |

The inertias are these.

| subspace | plain | Hermitian | quaternionic | Krein |
|---|---|---|---|---|
| $\mathbb{B}_{C}$ | $(1,1)$ | $(2,0)$ | $(1,1)$ | $(2,0)$ |
| $\mathbb{B}_{V}$ | $(3,3)$ | $(6,0)$ | $(3,3)$ | $(0,6)$ |
| $\mathbb{B}_{H}$ | $(1,3)$ | $(4,0)$ | $(4,0)$ | $(1,3)$ |
| $\mathbb{B}_{iH}$ | $(3,1)$ | $(4,0)$ | $(0,4)$ | $(1,3)$ |
| $\mathbb{B}_{\Psi}$ | $(4,0)$ | $(4,0)$ | $(1,3)$ | $(1,3)$ |
| $\mathbb{B}_{\Phi}$ | $(0,4)$ | $(4,0)$ | $(3,1)$ | $(1,3)$ |

**The collapses.** The four norms collapse on every subspace, to two functions or to two pairs of opposites, and the pattern of the collapse is the inertia pattern. On the centre $\langle\cdot\rangle=\langle\cdot\rangle_{\natural}$ and $\langle\cdot\rangle_{*}=\langle\cdot\rangle_{\natural*}$; on the quaternion subspace $\langle\cdot\rangle=\langle\cdot\rangle_{\natural*}$ and $\langle\cdot\rangle_{*}=\langle\cdot\rangle_{\natural}$; on the anti-quaternion subspace $\langle\cdot\rangle=-\langle\cdot\rangle_{\natural*}$ and $\langle\cdot\rangle_{*}=-\langle\cdot\rangle_{\natural}$; on the vector subspace $\langle\cdot\rangle=-\langle\cdot\rangle_{\natural}$ and $\langle\cdot\rangle_{*}=-\langle\cdot\rangle_{\natural*}$; on $\mathbb{B}_{\Psi}$ $\langle\cdot\rangle=\langle\cdot\rangle_{*}$ and $\langle\cdot\rangle_{\natural}=\langle\cdot\rangle_{\natural*}$; on $\mathbb{B}_{\Phi}$ $\langle\cdot\rangle=-\langle\cdot\rangle_{*}$ and $\langle\cdot\rangle_{\natural}=-\langle\cdot\rangle_{\natural*}$. The collapses are not an accident of the coordinates: they are the fixed- and anti-fixed-space conditions of the four conjugations read on the norms. The inertias are the record of the signs, and the definiteness of each norm is the record of the inertias.


## The Null Sets on the Remarkable Subspaces

The null set of each form on each subspace is this.

| subspace | plain | Hermitian | quaternionic | Krein |
|---|---|---|---|---|
| $\mathbb{B}_{C}$ | $\{0\}$ | $\{0\}$ | $\{0\}$ | $\{0\}$ |
| $\mathbb{B}_{V}$ | the complex cone, real dimension $4$ | $\{0\}$ | the complex cone, real dimension $4$ | $\{0\}$ |
| $\mathbb{B}_{H}$ | the null cone, real dimension $3$ | $\{0\}$ | $\{0\}$ | the null cone, real dimension $3$ |
| $\mathbb{B}_{iH}$ | the null cone, real dimension $3$ | $\{0\}$ | $\{0\}$ | the null cone, real dimension $3$ |
| $\mathbb{B}_{\Psi}$ | $\{0\}$ | $\{0\}$ | the null cone, real dimension $3$ | the null cone, real dimension $3$ |
| $\mathbb{B}_{\Phi}$ | $\{0\}$ | $\{0\}$ | the null cone, real dimension $3$ | the null cone, real dimension $3$ |

The rule behind the table is one line: **off the centre a form has a complex null cone on a subspace exactly when the real part of its restriction is indefinite there**, and the inertia table of $\S$*The Four Algebraic Norms* says which are. On the centre the complex zeros are trivial for all four forms even though the real part of the two bilinear forms is indefinite, and it is the real zeros of the real part that form the cone there; the two kinds of zero are separated in $\S$*The Realified Form on the Subspaces*. The count of forms with a complex null cone is none on the centre, two on the vector subspace, the bilinear pair of inertia $(3,3)$, and two on each of the four real-type subspaces: the plain and the Krein forms on the quaternion subspace and on its imaginary translate, the quaternionic and the Krein forms on the two sectors.

Two columns of the table are constant and are the two theorems of *Comparison of the Four Products, Their Forms and Their Halves* and *The Table of the Four Algebraic Norms* read on the remarkable subspaces: **the Hermitian form is definite on all of them**, so its null set is the origin in each, and **it is the only form definite on all of them**, so each of the other three has a cone on some subspace. The collapses pair the columns, and the inertias in the table above are the record of which pairs are definite on which subspace.

**The ambient cones are cut by the subspaces.** The ambient null sets of *Comparison of the Four Products, Their Forms and Their Halves* are the complex cone of the plain form, the zero-divisor cone of the quaternionic form and the real cone of the Krein form, of real dimensions six, six and seven. The table above is what those cones become on the remarkable subspaces, and the two are different pictures: the ambient cones have real dimension six or seven, and the cones of the table have real dimension four on the vector subspace and real dimension three on the four real-type subspaces, because the equations $\sum_kP_k^{2}=0$ in three complex unknowns and $h_t^{2}=\lvert\vec h\rvert^{2}$ in four real unknowns have those dimensions. A subspace is not a small copy of the ambient space for a cone.


## What the Remarkable Subspaces Separate

The remarkable subspaces separate the four algebraic norms in a way that no single one of them does on the whole algebra. On $\mathbb{B}$ no algebraic norm is both definite and multiplicative, and the Hermitian and the quaternionic norms are two different functions; on the quaternion subspace the two functions become one, and on the anti-quaternion subspace they become opposite, the one subspace being the imaginary translate of the other. The coincidence of the quaternion subspace, and its failure on the other four subspaces, is the content of the real-form caution of *Symmetric and Antisymmetric Decomposition of the Four General Products* read at the two equal arguments and on the remarkable subspaces.

Three facts summarise the separation. **Only the Hermitian norm is definite on every one of the remarkable subspaces**; the plain norm is definite on exactly two, the two sectors, with exchanged signs; the quaternionic norm is definite on exactly two, positive on the quaternion subspace and negative on its imaginary translate; and the Krein norm is definite on exactly two, the centre and the vector subspace, where it is the positive definite form and its negative. The four algebraic norms are thus definite on the whole algebra only for the Hermitian; each of the other three is definite on a proper pair of subspaces, and the remarkable subspaces are the places where the pair is read.

## Summary

The four algebraic norms of the biquaternion algebra are tabulated by name, letter, product, coordinates, Gram matrix, inertia, null set and value ring. Multiplicativity and definiteness are split: only $N$ is multiplicative and only $H$ is definite, while $P$ and $\mathrm{Kr}$ are their respective sign-flipped twins. The table answers the two questions of the algebra: $N$ decides invertibility and $H$ decides distance.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $P$, $N$, $H$, $\mathrm{Kr}$ | the plain, quaternionic, Hermitian and Krein algebraic norms |
| $\langle\cdot\rangle$, $\langle\cdot\rangle_{\natural}$, $\langle\cdot\rangle_{*}$, $\langle\cdot\rangle_{\natural*}$ | the four norm brackets |
| $\sum_\mu\varepsilon_\mu Q_\mu^{2}$, $\sum_\mu Q_\mu^{2}$ | the two complex-valued norms, of inertia $(4,4)$ |
| $\sum_\mu\lvert Q_\mu\rvert^{2}$, $\sum_\mu\varepsilon_\mu\lvert Q_\mu\rvert^{2}$ | the two real-valued norms, of inertia $(8,0)$ and $(2,6)$ |
| the complex cone, $\mathcal N$, $\{0\}$, $\mathcal K$ | the four null sets |
| $S^{2}\times S^{3}$, $S^{1}\times S^{5}$ | the link of the complex cone and of the zero-divisor cone; the link of the Krein cone |

## Further Reading

- [The Algebraic Norm of the Plain Bilinear Product](the-algebraic-norm-of-the-plain-bilinear-product.html), for the plain norm, its complex cone and its properties.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html), for the quaternionic norm, its zero-divisor cone and its multiplicativity.
- [The Algebraic Norm of the Plain Sesquilinear Product](the-algebraic-norm-of-the-plain-sesquilinear-product.html), for the Hermitian norm, its sphere and its definiteness.
- [The Algebraic Norm of the Quaternionic Sesquilinear Product](the-algebraic-norm-of-the-quaternionic-sesquilinear-product.html), for the Krein norm, its cone and its hyperbolic levels.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), for the four forms whose diagonals are these norms.
- [Norm and Unitary Conventions](norm-and-unitary-conventions.html), for the letters and the layer tables.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the invertibles and the zero-divisor cone.
- [Kr-Regularity and Degeneracy in the Biquaternion Algebra](kr-regularity-and-degeneracy-in-the-biquaternion-algebra.html), for the Krein-regular and Krein-degenerate strata.
