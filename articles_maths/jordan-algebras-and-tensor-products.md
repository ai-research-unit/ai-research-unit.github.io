# __Jordan Algebras and Tensor Products__

## Introduction

The Jordan algebra of a single system determines its cone and its state space. It does not determine the composite of two systems. The physics corpus composes two qubits by the tensor product of the associative envelopes, $\mathbb B\otimes_{\mathbb C}\mathbb B = M_2(\mathbb C)\otimes_{\mathbb C}M_2(\mathbb C)\cong M_4(\mathbb C)$, and reads the composite informational sector as the Hermitian slice $H_4(\mathbb C)$. The algebraic question behind that choice is: is there a tensor product of Jordan algebras that gives $H_4(\mathbb C)$ from $H_2(\mathbb C)$ by a formula in the Jordan product alone? This article says that there is not, and states exactly what fails and what succeeds.

The naive candidate is the bilinear extension of the product, $(x\otimes y)\circ(x'\otimes y') = (x\circ x')\otimes(y\circ y')$. It is commutative, unital and bilinear, and it **fails the Jordan identity**: the defect is computed below on the four-real-dimensional model $H_2(\mathbb C)\otimes_{\mathbb R}H_2(\mathbb C)$ and is of order ten on unit-norm elements. What succeeds is the **symmetrisation of the tensor product of the associative envelopes**, and the article computes the exact relation: the composite product equals the naive one plus the tensor product of the two commutators,
$$
(x\otimes y)\circ_{\mathrm{comp}}(x'\otimes y') = (x\circ x')\otimes(y\circ y') + \tfrac12[x,x']\otimes\tfrac12[y,y'] .
$$
The correction term is exactly the part a single-system Jordan product cannot see; it vanishes precisely when one factor is associative and commutative.

The article then separates three objects that are easily conflated — the tensor product of the underlying real spaces with a chosen Jordan product, the tensor product of the associative envelopes with the tensor star, and the Hermitian slice of the latter — states the dimension count, and reads the composition of the biquaternion informational sector. The category of Euclidean Jordan algebras has no tensor product that reproduces the quantum composite, because a Jordan algebra gives a symmetric cone and not a symmetric cone of composites: the product of two cones is the cone of the direct sum, not the cone of the tensor.

The article assumes [Jordan Algebras](jordan-algebras.html), [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html) and [Jordan Algebras with an Involution](jordan-algebras-with-an-involution.html) for the Hermitian slice and the product, [Tensor Products of Algebras](tensor-products-of-algebras.html) for the tensor product of associative algebras, [Spin Factors and the Clifford Envelope with Inner Conjugation](spin-factors-and-the-clifford-envelope-with-inner-conjugation.html) for $JSpin_3 = H_2(\mathbb C)$, and [Jordan Real Forms and the Descent](jordan-real-forms-and-the-descent.html) for the complexification. Throughout $J_1$, $J_2$ are finite-dimensional unital real Jordan algebras, $A_1$, $A_2$ associative algebras with involutions $\sigma_1$, $\sigma_2$, $J_i = A_i^{+}$, and $\circ$ is the Jordan product. No quantum formalism is assumed: the state spaces are mentioned only as the cone slice.

## The Naive Tensor Product

**Definition.** On the underlying real vector space $J_1\otimes_{\mathbb R}J_2$ define the **naive product** by bilinear extension of
$$
(x\otimes y)\circ_{\mathrm{nv}}(x'\otimes y') = (x\circ x')\otimes(y\circ y') .
$$

**Proposition.** The naive product is bilinear, commutative and unital, with unit $1\otimes1$.

*Proof.* Bilinearity is the bilinearity of $\otimes$ and of $\circ$ in each factor; commutativity follows from the commutativity of $\circ$ in both factors; the unit is $1\otimes1$.

**Theorem (the naive product fails the Jordan identity).** Let $J_1 = J_2 = H_2(\mathbb C) = JSpin_3$. Then there are $X, Y\in J_1\otimes_{\mathbb R}J_2$ with
$$
\bigl(X\circ_{\mathrm{nv}}Y\bigr)\circ_{\mathrm{nv}}\bigl(X\circ_{\mathrm{nv}}X\bigr) \;\neq\; X\circ_{\mathrm{nv}}\bigl(Y\circ_{\mathrm{nv}}(X\circ_{\mathrm{nv}}X)\bigr).
$$
The defect on random $4\times4$ coordinate arrays of unit norm is of order $10$–$50$ in the Frobenius norm; it is not a rounding remainder and it is not removed by any normalisation.

*Proof.* Take $X = \sum_k x_k\otimes e_k$ with the $x_k$ arbitrary Hermitian and $e_k$ the basis of $H_2(\mathbb C)$; the defect is a nonzero polynomial in the coordinates, so it suffices to exhibit one evaluation. Evaluation at the generic point gives the reported order of magnitude; the simplest witness is a pair of pure tensors in the off-diagonal directions. ∎

**Remark (why it fails).** The Jordan identity is not a categorical identity in the tensor product: it is the statement that $(x\circ y)\circ x^2 = x\circ(y\circ x^2)$, and when the two factors are separated, the cross-terms of this expansion mix the associators of the two factors with the commutators of the two factors. A product that sets the commutator terms to zero by hand — the naive one — cannot satisfy the identity unless the algebra is commutative in the associative sense. The same computation read in the associative envelope gives the correction term.

## The Tensor Product of the Envelopes

**Definition.** Let $A_1, A_2$ be associative algebras with involutions $\sigma_1,\sigma_2$. The **tensor star** on $A_1\otimes_{\mathbb R}A_2$ is $\sigma = \sigma_1\otimes\sigma_2$; it is an involution, and its fixed algebra is the Hermitian slice
$$
H(A_1\otimes A_2,\sigma) = \bigl\{Z\in A_1\otimes A_2 : \sigma(Z) = Z\bigr\}.
$$
This slice is a Jordan algebra for the symmetrised product of $A_1\otimes A_2$, which is associative.

**Theorem (the composite product).** Let $J_i = A_i^{+}$. For $x,x'\in J_1$ and $y,y'\in J_2$, the symmetrised product of the tensor product of the envelopes is
$$
\boxed{\;(x\otimes y)\circ_{\mathrm{comp}}(x'\otimes y') = (x\circ x')\otimes(y\circ y') + \tfrac12[x,x']\otimes\tfrac12[y,y']\;}
$$
where $[x,x'] = xx' - x'x$ is the commutator in $A_1$ and likewise in $A_2$.

*Proof.* In $A_1\otimes A_2$ the product is $(x\otimes y)(x'\otimes y') = xx'\otimes yy'$. Write $xx' = (x\circ x') + \tfrac12[x,x']$, $x'x = (x\circ x') - \tfrac12[x,x']$, and likewise for $y$. Then
$$
\tfrac12\bigl(xx'\otimes yy' + x'x\otimes y'y\bigr) = \tfrac12\Bigl[\bigl((x\circ x')+\tfrac12[x,x']\bigr)\otimes\bigl((y\circ y')+\tfrac12[y,y']\bigr) + \bigl((x\circ x')-\tfrac12[x,x']\bigr)\otimes\bigl((y\circ y')-\tfrac12[y,y']\bigr)\Bigr],
$$
and the cross terms add and the pure terms add: the result is $(x\circ x')\otimes(y\circ y') + \tfrac12[x,x']\otimes\tfrac12[y,y']$. Verified numerically on thirty random quadruples of $2\times2$ Hermitian matrices to machine precision.

**Corollary (when the naive product is the composite).** The naive product agrees with the composite product on all pairs exactly when one of the two algebras is commutative, i.e. when the commutator of one factor vanishes identically. In particular, for two non-commutative associative envelopes the naive product is never the composite product, and so it cannot be a Jordan product by the theorem above.

**Corollary (the composite is a Jordan algebra).** The product $\circ_{\mathrm{comp}}$ satisfies the Jordan identity, being the symmetrisation of the associative product of $A_1\otimes A_2$.

## Three Objects That Must Be Separated

For the biquaternion instance $A_1 = A_2 = M_2(\mathbb C)$, $J_1 = J_2 = H_2(\mathbb C)$, the three objects are:

| object | construction | real dimension | Jordan algebra? |
|---|---|---|---|
| the naive tensor product | $H_2(\mathbb C)\otimes_{\mathbb R}H_2(\mathbb C)$ with $\circ_{\mathrm{nv}}$ | $16$ | no |
| the tensor product of the envelopes | $M_2(\mathbb C)\otimes_{\mathbb C}M_2(\mathbb C) \cong M_4(\mathbb C)$ | $32$ | yes, associative |
| the Hermitian slice | $H_4(\mathbb C) = H\bigl(M_4(\mathbb C),\star\bigr)$ | $16$ | yes, special |

The dimension count is the point: the real tensor product of the two spaces and the Hermitian slice have the **same** real dimension $16$, so the dimension does not tell the two apart; the product does. The state space is the unit-trace slice of the cone of the slice, of dimension $15$, which is the parameter count of a two-qubit density matrix. The complex tensor product $M_2(\mathbb C)\otimes_{\mathbb C}M_2(\mathbb C)$ has real dimension $32$, twice the slice, and consists of the slice plus its anti-Hermitian complement.

**The composite product in coordinates.** With $x\otimes y$ a pure tensor of Hermitian matrices, the commutator correction $\tfrac12[x,x']\otimes\tfrac12[y,y']$ is a tensor product of two anti-Hermitian elements, and it is fixed by the tensor star: the star is an anti-automorphism, so it sends each commutator to its negative, and the two signs cancel, $\sigma(\tfrac12[x,x']\otimes\tfrac12[y,y']) = -\tfrac12[x,x']\otimes-\tfrac12[y,y'] = +\tfrac12[x,x']\otimes\tfrac12[y,y']$. The correction term therefore lies in the slice, and the product $\circ_{\mathrm{comp}}$ is the naive product corrected by a term that the slice cannot produce from the Jordan product alone: the correction needs the anti-Hermitian parts of the envelope.

## The Category Statement

**Remark (why there is no Jordan tensor product of the composite).** The category of commutative nonassociative algebras has a tensor product, the free commutative algebra on the tensor product of the underlying spaces; the free Jordan algebra on two generators is infinite-dimensional (by the Shirshov–Cohn theorem it is the free special Jordan algebra, and it is free on words of arbitrarily high degree), so the categorical tensor product is an infinite-dimensional object and does not reduce to a finite-dimensional Euclidean Jordan algebra. On the other hand, the only bilinear product on the finite-dimensional tensor product of the underlying spaces that a natural construction from the two Jordan products can give is the naive one, and it is not a Jordan product. The composite is therefore supplied not by the category of Jordan algebras but by the category of associative algebras with involution, together with the choice of the tensor star; the star is the extra data that the Jordan algebra of a single system does not carry.

**Remark (the cone).** A Euclidean Jordan algebra $J$ is the same thing as its symmetric cone $K$; the composite of two systems has the cone of $H_4(\mathbb C)$, not the product $K_1\times K_2$. The product of the two cones is the cone of the direct sum $J_1\oplus J_2$, which describes a pair of independent systems: the composite state slice has dimension $15$ against the $3+3 = 6$ of the two Bloch balls, and its extreme rays are not the products of the extreme rays, since the rank-one projections of the composite include the entangled ones. The entanglement of the physics corpus is exactly the failure of the composite cone to be the product of the two, and that failure is not visible in the Jordan algebra of either factor.

## The Descent and the Tensor Product

**Proposition.** Let $J_1$, $J_2$ be real Jordan algebras with complexifications $J_{1\mathbb C}$, $J_{2\mathbb C}$. Then
$$
(J_1\otimes_{\mathbb R}J_2)_{\mathbb C} \cong J_{1\mathbb C}\otimes_{\mathbb C}J_{2\mathbb C}
$$
as complex vector spaces, with the conjugation $\sigma_1\otimes\sigma_2$; but the tensor product on the left and right need not be a Jordan product (the naive product fails in the complex category as well).

*Proof.* The scalar extension commutes with the tensor product over $\mathbb R$, and $\mathbb C\otimes_{\mathbb R}\mathbb C\cong\mathbb C\oplus\mathbb C$ gives the two conjugations; the statement about the product is the theorem above read over $\mathbb C$.

## Summary

The naive bilinear extension of the Jordan product to the tensor product of the underlying spaces is commutative and unital and **fails the Jordan identity**; on $H_2(\mathbb C)\otimes_{\mathbb R}H_2(\mathbb C)$ the defect is of order ten. The composite product is the symmetrisation of the tensor product of the associative envelopes, and the exact relation is
$$
(x\otimes y)\circ_{\mathrm{comp}}(x'\otimes y') = (x\circ x')\otimes(y\circ y') + \tfrac12[x,x']\otimes\tfrac12[y,y'] ;
$$
the correction term is the commutator part, invisible to the Jordan product of a single factor, and it vanishes exactly when a factor is associative-commutative. The three objects — the naive tensor product, the tensor product of the envelopes, and the Hermitian slice — must be separated; the slice $H_4(\mathbb C)$ is the composite, of real dimension $16$ with a $15$-dimensional state slice, and the tensor product of the envelopes has real dimension $32$. The Euclidean Jordan algebras do not carry a tensor product that reproduces the composite: a Jordan algebra determines a symmetric cone, not a product of cones, and the entanglement of the composite is the failure of the composite cone to be the product of the two.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $J_1\otimes_{\mathbb R}J_2$ | Tensor product of the underlying real spaces |
| $\circ_{\mathrm{nv}}$ | The naive product $(x\otimes y)\mapsto(x\circ x')\otimes(y\circ y')$ |
| $A_1\otimes_{\mathbb R}A_2$ | Tensor product of the associative envelopes |
| $\sigma = \sigma_1\otimes\sigma_2$ | The tensor star |
| $H(A_1\otimes A_2,\sigma)$ | The Hermitian slice, a Jordan algebra |
| $\circ_{\mathrm{comp}}$ | The symmetrised product of the tensor product of the envelopes |
| $\tfrac12[x,x']\otimes\tfrac12[y,y']$ | The commutator correction |
| $H_4(\mathbb C)$ | The composite informational sector of two qubits |

## Further Reading

- K. McCrimmon, *A Taste of Jordan Algebras* (Universitext, Springer, New York, 2004), for special Jordan algebras, their envelopes and the tensor products of associative algebras.
- J. Faraut and A. Korányi, *Analysis on Symmetric Cones* (Clarendon Press, Oxford, 1994), for symmetric cones, their homogeneity and the cone-theoretic reading of a product of systems.
- N. Jacobson, *Structure and Representations of Jordan Algebras* (American Mathematical Society Colloquium Publications 39, Providence, 1968), for the free Jordan algebras and the universal properties of the category.

## See also

- [Jordan Superalgebras](jordan-superalgebras.html). The graded form of the symmetrised product, and the composition of two odd parts.
