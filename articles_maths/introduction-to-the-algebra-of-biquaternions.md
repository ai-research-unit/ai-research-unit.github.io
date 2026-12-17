# __The Plain Product__

## Introduction

The space of *The Complex Four-Dimensional Space* carries four products. This article defines the first, the **plain product**, and with it the space becomes the biquaternion algebra $\mathbb{B}$. The other three products are *The Quaternionic Product*, *The Plain Sesquilinear Product* and *The Quaternionic Sesquilinear Product*; their comparison is *The Relations of the Four Products*. The element and the conjugations are the matter of *The Complex Four-Dimensional Space* and *The Four Conjugations*.

**Definition (the plain product).** It is the $\mathbb{C}$-bilinear product on the space fixed on the basis by

$$
e_t^{2}=e_t,\qquad \vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t,
$$

$$
\vec e_x\vec e_y=\vec e_z,\qquad \vec e_y\vec e_z=\vec e_x,\qquad \vec e_z\vec e_x=\vec e_y,
$$

and the reverse products negated: $\vec e_y\vec e_x=-\vec e_z$, and similarly. On general elements it is extended by bilinearity,

$$
\tilde Q_1\tilde Q_2=\sum_{\mu,\nu\in\{t,x,y,z\}} Q_{1\mu}Q_{2\nu}\,e_\mu e_\nu .
$$

**The sixteen-entry table.**

| $\cdot$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $\vec e_x$ | $\vec e_x$ | $-e_t$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $\vec e_y$ | $-\vec e_z$ | $-e_t$ | $\vec e_x$ |
| $\vec e_z$ | $\vec e_z$ | $\vec e_y$ | $-\vec e_x$ | $-e_t$ |

The table gives the product of a basis element on the left by a basis element on the right. The complex coefficients are scalars and are not affected by the product.

## The Scalar–Vector Form

Write $\tilde Q_1=Q_{1t}e_t+\vec Q_1$ and $\tilde Q_2=Q_{2t}e_t+\vec Q_2$. On the vector subspace introduce the two complex bilinear products

$$
(\vec Q_1,\vec Q_2)=Q_{1x}Q_{2x}+Q_{1y}Q_{2y}+Q_{1z}Q_{2z},
$$

$$
\vec Q_1\times\vec Q_2=(Q_{1y}Q_{2z}-Q_{1z}Q_{2y})\vec e_x+(Q_{1z}Q_{2x}-Q_{1x}Q_{2z})\vec e_y+(Q_{1x}Q_{2y}-Q_{1y}Q_{2x})\vec e_z .
$$

**Proposition (the scalar–vector form).** The plain product is

$$
\boxed{\;\tilde Q_1\tilde Q_2=(Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2))\,e_t+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2\;}.
$$

*Proof.* Expand the product of $Q_{1t}e_t+\vec Q_1$ and $Q_{2t}e_t+\vec Q_2$. The scalar terms give $Q_{1t}Q_{2t}e_t$; the scalar–vector terms give $Q_{1t}\vec Q_2$ and $Q_{2t}\vec Q_1$; the vector–vector term gives $\vec Q_1\vec Q_2=(-(\vec Q_1,\vec Q_2))e_t+\vec Q_1\times\vec Q_2$, since $\vec e_k^{2}=-e_t$ and the cross terms antisymmetrise. The four terms are the formula.

The scalar part and the vector part of the plain product are therefore

$$
\mathrm{Sc}(\tilde Q_1\tilde Q_2)=Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2),\qquad
\mathrm{Vec}(\tilde Q_1\tilde Q_2)=Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2 .
$$

The dot product and the cross product are the two products of the vector parts; the dot is symmetric and the cross is alternating, and both are $\mathbb{C}$-bilinear.

## The Algebra Axioms

**Theorem (the biquaternion algebra).** With the plain product, the space is an associative algebra with unit over $\mathbb{C}$, of complex dimension $4$.

*Proof.* Bilinearity is built into the extension rule. The unit is $e_t$: $e_t\tilde Q=\tilde Q$ and $\tilde Qe_t=\tilde Q$ by the first row and the first column of the table. Associativity is checked on triples of basis elements, and it holds because the table is the quaternion table with the complex scalars adjoined: the left and right multiplications of the basis elements satisfy $L_{\tilde Q_1}\circ L_{\tilde Q_2}=L_{\tilde Q_1\tilde Q_2}$, as is verified on the sixteen products; the 64 triples reduce to the quaternion associativity by $\mathbb{C}$-bilinearity. The algebra is not commutative: $\vec e_x\vec e_y=\vec e_z\neq-\vec e_z=\vec e_y\vec e_x$.

**The weaker identities.** Associativity gives left alternativity, right alternativity, flexibility and the degree-three identity, and these are recorded with the other products in *The Relations of the Four Products*.

**Notation.** The plain product is written by juxtaposition, $\tilde Q_1\tilde Q_2$, and $\mathbb{B}$ denotes the space with this product. The other three products of the space each carry a mark: $\tilde Q_1^{\natural}\tilde Q_2$, $\tilde Q_1\tilde Q_2^{*}$ and $\tilde Q_1^{\natural}\tilde Q_2^{*}$.

## The Tensor Product

**Theorem.** The biquaternion algebra is the complexification of the real quaternion algebra,

$$
\mathbb{B}\cong\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H},
$$

as $\mathbb{C}$-algebras, where $\mathbb{H}$ is constructed on the real span of $e_t,\vec e_x,\vec e_y,\vec e_z$ with the same table and real coefficients.

*Proof.* Define $\Phi(\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\to\mathbb{B})$ by $\Phi(\lambda\otimes\tilde q)=\lambda\tilde q$, with $\lambda\in\mathbb{C}$ and $\tilde q$ in the real span. The map is $\mathbb{C}$-bilinear in the two arguments, hence well defined; it is a $\mathbb{C}$-algebra homomorphism because $\lambda$ is central and the multiplication on the real span is the restriction of the plain product. It is surjective, since $Q_\mu e_\mu=(q_\mu+iq'_\mu)\otimes e_\mu+\ldots$ gives every element, and it is injective because the four elements $1\otimes e_\mu$ are a $\mathbb{C}$-basis of the tensor product and map to the basis $e_\mu$.

The theorem is the content of the phrase *complex scalar extension*: the algebra $\mathbb{B}$ has the same table as $\mathbb{H}$ and the coefficients are complex. The construction names no axis: the three vector units enter alike, and the scalar imaginary $i$ enters as a coefficient, not as a vector unit. The construction and its uniqueness are *The Axis-Free Construction of the Biquaternion Algebra*.

## The Centre, the Structure Map and Simplicity

**Proposition (the centre).** The centre of $\mathbb{B}$ is the scalar line $\mathbb{C}e_t$.

*Proof.* An element commutes with $e_t$ always. It commutes with $\vec e_x,\vec e_y,\vec e_z$ exactly when its vector part is zero: for a pure vector $\vec X$, $\vec e_x\vec X-\vec X\vec e_x=2\vec e_x\times\vec X$, which is zero for all three $\vec e_x$ only when $\vec X=0$. Hence the centre is $\mathbb{C}e_t$.

**The structure map.** The map $\eta:\mathbb{C}\to\mathbb{B}$, $\eta(\lambda)=\lambda e_t$, is a ring homomorphism with image the centre; the scalar imaginary is $\eta(i)=ie_t$, written $i$ in the algebra. The commutant of $\mathbb{B}$ in its endomorphisms is the centre, and the $\mathbb{C}$-scalars act by multiplication by $\eta(\lambda)$.

**Central simplicity.** The algebra $\mathbb{B}$ is central simple over $\mathbb{C}$: its centre is $\mathbb{C}e_t$ and it has no proper non-zero two-sided ideal. A non-zero two-sided ideal contains an element $\tilde Q$; multiplying by $\tilde Q^{\natural}$ and using $\tilde Q\tilde Q^{\natural}=Ne_t$ gives either $N\neq0$, hence $e_t$ is in the ideal, or $N=0$ on a non-zero element, and then the annihilator computation of *The Scalar $N$ and the Annihilators in the Biquaternion Algebra* still gives a non-zero central element in the ideal. The algebra is the complex algebra $\mathsf{M}_2(\mathbb{C})$, by *$M_2(\mathbb{C})$ Pauli Representation*.

## Generators and the Presentation

**Theorem (the presentation).** The algebra is generated by two elements satisfying the quaternion relations; writing $x=\vec e_x$ and $y=\vec e_y$, the algebra is the complex algebra on generators $x,y$ with

$$
x^{2}=y^{2}=-1,\qquad xy=-yx,\qquad z=xy ,
$$

which gives $z^{2}=-1$ and the cyclic products of the table. Every element is a $\mathbb{C}$-linear combination of $1,x,y,xy$.

*Proof.* The four elements $e_t,\vec e_x,\vec e_y,\vec e_x\vec e_y$ are a basis by the table, the relations hold by the table, and the algebra is four-dimensional, so the presented algebra maps isomorphically onto $\mathbb{B}$.

**The two generators are not the data.** The choice of two of the three vector units as generators is a convenience of the presentation; the construction of *The Axis-Free Construction of the Biquaternion Algebra* starts from the four units and no axis is named. The cyclic order of the three labels is the one free sign of the table.

## No Division

**Proposition (zero divisors).** The algebra has zero divisors and is not a division algebra. Explicitly,

$$
(e_t+i\vec e_x)(e_t-i\vec e_x)=0,\qquad (e_t+i\vec e_x)(e_t+i\vec e_x)=2(e_t+i\vec e_x),
$$

and both factors are non-zero.

*Proof.* By the scalar–vector form, $(e_t+i\vec e_x)(e_t-i\vec e_x)=e_t-(i\vec e_x)(i\vec e_x)=e_t+i^{2}\vec e_x^{2}=e_t-(-e_t)=0$, using $\vec e_x^{2}=-e_t$ and $i^{2}=-1$. The second product is $e_t+2i\vec e_x+i^{2}\vec e_x^{2}=2e_t+2i\vec e_x$.

The zero divisors are the elements of zero quaternionic norm $N=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ and the non-invertible elements are exactly those; they are *The Scalar $N$ and the Annihilators in the Biquaternion Algebra* and *N-Degenerate Elements in the Biquaternion Algebra*. No form and no norm are used in the present article.

## Summary

- The plain product is $\mathbb{C}$-bilinear, fixed on the basis by $e_t^{2}=e_t$, $\vec e_k^{2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclic, with the full table above.
- It makes the complex four-dimensional space the associative unital $\mathbb{C}$-algebra $\mathbb{B}$, with scalar–vector form $(Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2))e_t+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2$.
- $\mathbb{B}\cong\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ as $\mathbb{C}$-algebras; the three vector units enter alike and no axis is named.
- The centre is $\mathbb{C}e_t$, the algebra is central simple, and it is $\mathsf{M}_2(\mathbb{C})$.
- Two generators $x,y$ with $x^{2}=y^{2}=-1$, $xy=-yx$ present the algebra.
- The algebra has zero divisors: $(e_t+i\vec e_x)(e_t-i\vec e_x)=0$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q_1\tilde Q_2$ | the plain product |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the basis and the units of the algebra |
| $(\vec Q_1,\vec Q_2)$ | the complex bilinear inner product |
| $\vec Q_1\times\vec Q_2$ | the complex bilinear cross product |
| $\mathbb{B}$ | the biquaternion algebra, the space with the plain product |
| $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the tensor product, isomorphic to $\mathbb{B}$ |

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the basis on which the product is defined.
- [The Axis-Free Construction of the Biquaternion Algebra](the-axis-free-construction-of-the-biquaternion-algebra.html), for the construction from four units and the ten statements, and the associativity proof.
- [The Quaternionic Product](the-quaternionic-product.html), [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the other three products.
- [The Relations of the Four Products](the-four-general-products-and-their-relations-over-the-biquaternion-algebra.html), for the comparison of the four.
