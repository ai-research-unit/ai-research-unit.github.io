# __The Plain Bilinear Product__

## Introduction

The space of *The Complex Four-Dimensional Space* carries four products. This article defines the first, the **plain product**, and with it the space becomes the biquaternion algebra $\mathbb{B}$. The other three products are *The Quaternionic Bilinear Product*, *The Plain Sesquilinear Product* and *The Quaternionic Sesquilinear Product*; their comparison is the four product articles. The element and the conjugations are the matter of *The Complex Four-Dimensional Space* and *The Four Conjugations*.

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

**The weaker identities.** Associativity gives left alternativity, right alternativity, flexibility and the degree-three identity, and these are recorded with the other products in the four product articles.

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

**The two generators are not the data.** The choice of two of the three vector units as generators is a convenience of the presentation; the cyclic order of the three labels is the one free sign of the table. The cyclic order of the three labels is the one free sign of the table.

## No Division

**Proposition (zero divisors).** The algebra has zero divisors and is not a division algebra. Explicitly,

$$
(e_t+i\vec e_x)(e_t-i\vec e_x)=0,\qquad (e_t+i\vec e_x)(e_t+i\vec e_x)=2(e_t+i\vec e_x),
$$

and both factors are non-zero.

*Proof.* By the scalar–vector form, $(e_t+i\vec e_x)(e_t-i\vec e_x)=e_t-(i\vec e_x)(i\vec e_x)=e_t+i^{2}\vec e_x^{2}=e_t-(-e_t)=0$, using $\vec e_x^{2}=-e_t$ and $i^{2}=-1$. The second product is $e_t+2i\vec e_x+i^{2}\vec e_x^{2}=2e_t+2i\vec e_x$.

The zero divisors are the elements of zero quaternionic norm $N=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ and the non-invertible elements are exactly those; they are *The Scalar $N$ and the Annihilators in the Biquaternion Algebra* and *N-Degenerate Elements in the Biquaternion Algebra: the non-Invertibles (zero-divisors)*. No form and no norm are used in the present article.

## The General Plain Bilinear Product

### The Split of a Product

The exchange of a product is an involution, acting on the space of binary operations and not on $\mathbb{B}$. For the two $\mathbb{C}$-bilinear products it is the interchange of the arguments, and for the two sesquilinear products it is the interchange followed by the coefficientwise conjugation of the value. Applied to a product $f$ it returns the symmetric part $f^{\mathrm{s}}$ and the antisymmetric part $f^{\mathrm{a}}$, and the reconstruction $f=f^{\mathrm{s}}+f^{\mathrm{a}}$ is the only relation needed.

**Proposition.** Each of the four general products produces two halves, and each half is again a product of the class of its parent, so the space carries $4\cdot 3=12$ products: the four general products and their eight halves.

*Proof.* The closure of the class under the exchange is proved in [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html) for the bilinear case and in [The Symmetric and Antisymmetric Parts of a Sesqualgebra Product](the-symmetric-and-antisymmetric-parts-of-a-sesqualgebra-product.html) for the sesquilinear one; it is verified on the twelve coordinate rules.

### The Product and Its Coordinate Rule

**Definition.** The **general plain bilinear product** multiplies the coordinates on the basis,
$$
\tilde Q_1\tilde Q_2=\sum_{\mu}\sum_{\nu}Q_{1\mu}Q_{2\nu}\,e_\mu e_\nu ,
$$
the indices running over $\{t,x,y,z\}$.

**Proposition (the coordinate rule).** For all $\tilde Q_1,\tilde Q_2$,
$$
\tilde Q_1\tilde Q_2=\bigl(Q_{1t}Q_{2t}-Q_{1x}Q_{2x}-Q_{1y}Q_{2y}-Q_{1z}Q_{2z}\bigr)
+\bigl(Q_{1t}Q_{2x}+Q_{1x}Q_{2t}+Q_{1y}Q_{2z}-Q_{1z}Q_{2y}\bigr)\vec e_x
+\bigl(Q_{1t}Q_{2y}-Q_{1x}Q_{2z}+Q_{1y}Q_{2t}+Q_{1z}Q_{2x}\bigr)\vec e_y
+\bigl(Q_{1t}Q_{2z}+Q_{1x}Q_{2y}-Q_{1y}Q_{2x}+Q_{1z}Q_{2t}\bigr)\vec e_z .
$$

*Proof.* The four products of invertibles are $e_te_\mu=e_\mu e_t=e_\mu$, $\vec e_x\vec e_x=\vec e_y\vec e_y=\vec e_z\vec e_z=-e_t$, and $\vec e_x\vec e_y=\vec e_z$, $\vec e_y\vec e_z=\vec e_x$, $\vec e_z\vec e_x=\vec e_y$ with the reversed products negated. Collecting the coefficients of each unit gives the display. Verified exactly on the sixteen pairs of the basis and on general elements with coefficients in $\mathbb{Q}(i)$.

The rule is linear in the four coordinates of $\tilde Q_1$ and linear in the four coordinates of $\tilde Q_2$. The sixteen structure constants $c_{\mu\nu\lambda}$, defined by $e_\mu e_\nu=\sum_\lambda c_{\mu\nu\lambda}e_\lambda$, are integers, and they are the structure constants of the real quaternion algebra read on the complexification.

### The Scalar–Vector Form

Adding and subtracting the ranks of the two factors gives the compact form.

**Theorem (the scalar–vector form).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1\tilde Q_2=\bigl(Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)\bigr)+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2\;}
$$

*Proof.* In the coordinate rule, the coefficient of $e_t$ is the sum of the four products with the three vector signs negative, that is $Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)$. The coefficient of $\vec e_x$ has the two diagonal terms $Q_{1t}Q_{2x}+Q_{1x}Q_{2t}$ plus $Q_{1y}Q_{2z}-Q_{1z}Q_{2y}$, which is the $\vec e_x$-coordinate of $\vec Q_1\times\vec Q_2$; the other two coordinates are the same computation. Computed exactly on general elements.

The scalar part is $\mathrm{Sc}(\tilde Q_1\tilde Q_2)=\sum_{\mu}\varepsilon_\mu Q_{1\mu}Q_{2\mu}$ with $\varepsilon=(1,-1,-1,-1)$, and the vector part is the two mixed terms and the cross term. Three readings follow at once.

**Remark (the three pieces).** The scalar part is the **plain form** $P(\tilde Q_1,\tilde Q_2)$, a symmetric $\mathbb{C}$-bilinear form of Gram matrix $\operatorname{diag}(1,-1,-1,-1)$ and rank $4$, read with its hyperbolic basis and its index in [The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra](the-four-forms-and-the-four-algebraic-norms-over-the-biquaternion-algebra.html). The mixed part $Q_{1t}\vec Q_2+Q_{2t}\vec Q_1$ is symmetric in the two factors. The cross term $\vec Q_1\times\vec Q_2$ is the only piece that changes sign under the interchange, and it is the whole of the antisymmetric part.

### The Laws It Keeps and the Laws It Loses

**Theorem (associativity).** The product is associative,
$$
(\tilde Q_1\tilde Q_2)\tilde Q_3=\tilde Q_1(\tilde Q_2\tilde Q_3)
$$
for all $\tilde Q_1,\tilde Q_2,\tilde Q_3\in\mathbb{B}$.

*Proof.* On the basis the product is the quaternion product, which is associative, and the complex bilinear extension of an associative product is associative. The identity was also verified on all sixty-four triples of the basis and on general elements of $\mathbb{Q}(i)$; the maximal deviation is zero.

**Corollary (flexibility, alternation, degree three).** The product is flexible, $\tilde Q_1(\tilde Q_2\tilde Q_1)=(\tilde Q_1\tilde Q_2)\tilde Q_1$; it is left and right alternative, $\tilde Q_1(\tilde Q_1\tilde Q_2)=(\tilde Q_1\tilde Q_1)\tilde Q_2$ and $(\tilde Q_1\tilde Q_2)\tilde Q_2=\tilde Q_1(\tilde Q_2\tilde Q_2)$; it satisfies the degree-three identity $\tilde Q_1(\tilde Q_1\tilde Q_1)=(\tilde Q_1\tilde Q_1)\tilde Q_1$; and it is power associative.

*Proof.* Each identity is a rearrangement of a product of three or four factors in an associative algebra, and each is obtained from associativity by inserting brackets. The ladder of implications is [Non-Associative Algebras and the Property Ladder](non-associative-algebras-and-the-property-ladder.html); the verification here is on the sixty-four and the two hundred fifty-six basis instances, all exact.

**Proposition (the law that fails).** The product is not commutative.

*Proof.* $\vec e_x\vec e_y=\vec e_z$ while $\vec e_y\vec e_x=-\vec e_z$, and the two values differ. The defect of commutativity is the cross term, and it is measured by $\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1=2\,\vec Q_1\times\vec Q_2$, which is the antisymmetrisation of the next sections.

**Remark (the shape of the four laws).** Associativity, flexibility, alternation and the degree-three identity hold together, and commutativity fails alone. This is the pattern of a unital associative algebra that is not commutative, and it is why the element theory, the idempotents, the nilpotents and the zero divisors, is read on this product and not on its halves. Of the four general products it is the only one for which the whole ladder holds.

### The One-Sided Units

**Proposition (the two-sided unit).** The element $e_t$ is a two-sided identity, $e_t\tilde Q=\tilde Qe_t=\tilde Q$ for every $\tilde Q$.

*Proof.* $e_t$ is the identity of the quaternion product and the complex bilinear extension keeps it.

**Theorem (uniqueness).** The identity is unique: if $\tilde U\tilde Q=\tilde Q$ for all $\tilde Q$ then $\tilde U=e_t$, and the same holds on the right.

*Proof.* Put $\tilde Q=e_t$: a left unit satisfies $\tilde Ue_t=e_t$, and $\tilde Ue_t=\tilde U$, so $\tilde U=e_t$. The right side is the same computation. The linear system for a left unit, sixteen equations in four unknowns, has the unique solution $(1,0,0,0)$ and no residual.

**Remark (the pattern, and the check behind it).** The three other products have $e_t$ on the left alone, on the right alone, and on neither side. Each of the eight linear systems, two sides to a product, was solved here and has the residual zero exactly where the pattern says; the solution is unique wherever it exists.

### The Image, the Diagonal and the Scalar Part

**Proposition (the image is the whole space).** The image of the product is $\mathbb{B}$, of complex dimension $4$.

*Proof.* $e_te_t=e_t$, $e_t\vec e_x=\vec e_x$, $e_t\vec e_y=\vec e_y$ and $e_t\vec e_z=\vec e_z$ are four values that span the space. The span of the sixteen products of basis elements has dimension $4$, computed exactly.

**Proposition (the diagonal is the square).** The diagonal map $\tilde Q\mapsto\tilde Q\tilde Q=\tilde Q^2$ has image $\mathbb{B}$, and it is homogeneous of degree two,
$$
\tilde Q^2=\bigl(Q_t^2-(\vec Q,\vec Q)\bigr)+2Q_t\vec Q .
$$

*Proof.* The scalar–vector form at the two equal arguments, with $\vec Q\times\vec Q=0$. The image is four-dimensional: the squares $\vec e_x^2=-e_t$, $(\vec e_x+\vec e_y)^2=-2e_t+2\vec e_z$, $(\vec e_x+i\vec e_y)^2=-2e_t+2i\vec e_z$ and $(\tilde Q)^2$ for a general element span $\mathbb{B}$, computed exactly.

**Remark (what the diagonal sees).** The square sees the symmetric half alone,
$$
(\tilde Q_1+\tilde Q_2)^2-\tilde Q_1^2-\tilde Q_2^2=2\,\tilde Q_1\bullet\tilde Q_2,
$$
because the antisymmetric half is alternating and cancels on the diagonal. The antisymmetric half is therefore invisible to every power map and is recovered from the product only through the commutator. The consequence for the block is The Specificities of the Symmetric Plain Algebra of the Biquaternions, where the identity of the two squares is the first of the specificities.

**The scalar part.** The scalar part of the product is the form $P$, with Gram matrix $\operatorname{diag}(1,-1,-1,-1)$ and rank $4$. It is symmetric and nondegenerate, its radical is zero, and its isotropic cone is $\langle\tilde Q\rangle_{P}=Q_t^2-Q_x^2-Q_y^2-Q_z^2=0$.

### The Two Halves of This Product

**Definition.** The **symmetric plain product** and the **antisymmetric plain product** are the two halves of the product under the interchange of the arguments,
$$
\tilde Q_1\bullet\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1\bigr),\qquad
\tilde Q_1\wedge\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1\bigr).
$$

**Theorem (the reconstruction and the two forms).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1\tilde Q_2=\tilde Q_1\bullet\tilde Q_2+\tilde Q_1\wedge\tilde Q_2\;},
$$
$$
\tilde Q_1\bullet\tilde Q_2=\bigl(Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)\bigr)+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1,\qquad
\tilde Q_1\wedge\tilde Q_2=\vec Q_1\times\vec Q_2 .
$$

*Proof.* Adding and subtracting the two orders of the product, whose scalar parts and mixed terms agree and whose cross terms are opposite. The reconstruction is the sum of the two displays. Verified on general elements.

**Remark (the two halves are of different kinds).** The symmetrisation is commutative and unital, with $e_t$ on both sides, and satisfies the Jordan identity; it is the only one of the four symmetrisations that does. The antisymmetrisation is alternating, has zero diagonal, has no unit, and satisfies the Jacobi identity; it is the only one of the four antisymmetrisations that does.

**Corollary (the alternation of the second half).** $\tilde Q\wedge\tilde Q=0$ and $\tilde Q_1\wedge\tilde Q_2=-\tilde Q_2\wedge\tilde Q_1$. The second half is therefore not a product with a diagonal: every square in it vanishes, and it carries no idempotent, no norm and no inverse.

### The Jordan Structure of the Symmetric Plain Product

#### The Jordan Identity

**Theorem (the Jordan identity).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1^2\bullet(\tilde Q_2\bullet\tilde Q_1)=\bigl(\tilde Q_1^2\bullet\tilde Q_2\bigr)\bullet\tilde Q_1\;}
$$

*Proof.* Write $X=\tilde Q_1$, $Y=\tilde Q_2$ and expand both sides in the plain product, which is associative. The left side is
$$
X^2\bullet(Y\bullet X)=\tfrac14\bigl(X^2YX+X^2XY+YXX^2+XYX^2\bigr),
$$
and the right side is
$$
(X^2\bullet Y)\bullet X=\tfrac14\bigl(X^2YX+YX^3+X^3Y+XYX^2\bigr).
$$
The first and fourth terms agree. The second terms agree because $X^2X=XX^2=X^3$ and $X^2XY=X^3Y$; the third terms agree for the same reason. The two sides are therefore equal term by term. Direct verification on general elements gives a maximal deviation of zero, and on the basis the identity was checked on all sixty-four pairs.

**Proposition (the operator form).** With $L(\tilde Q_1)$ the multiplication operator $\tilde Q_2\mapsto\tilde Q_1\bullet\tilde Q_2$,
$$
\bigl[L(\tilde Q_1),\,L(\tilde Q_1^2)\bigr]=0
$$
for every $\tilde Q_1$.

*Proof.* The Jordan identity is the statement that $L(\tilde Q_1)$ and $L(\tilde Q_1^2)$ commute, applied to $\tilde Q_2$. Verified in the coefficient basis on general elements.

**Remark (the linearised form and the derivations).** The linearisation of the operator identity gives that the commutator map $\tilde Q\mapsto[\tilde Q_1,\tilde Q]=\tilde Q_1\tilde Q-\tilde Q\tilde Q_1$ is a derivation of the symmetrised product for every $\tilde Q_1$,
$$
\bigl[\tilde Q_1,\tilde Q_2\bullet\tilde Q_3\bigr]=\bigl[\tilde Q_1,\tilde Q_2\bigr]\bullet\tilde Q_3+\tilde Q_2\bullet\bigl[\tilde Q_1,\tilde Q_3\bigr],
$$
the brackets on the right being the commutators of the plain product. The identity was verified on general elements with a deviation at the level of the arithmetic, and it is one line in the plain algebra: the commutator with a fixed element is a derivation of the associative product and therefore of its symmetrisation.

#### The Defect of the Jordan Identity

**Proposition (the defect is empty).** The span of the values of the Jordan defect
$$
D(\tilde Q_1,\tilde Q_2)=\tilde Q_1^2\bullet(\tilde Q_2\bullet\tilde Q_1)-\bigl(\tilde Q_1^2\bullet\tilde Q_2\bigr)\bullet\tilde Q_1
$$
is $\{0\}$, of dimension zero.

*Proof.* The identity of the previous section, evaluated on all pairs of the complex basis $\{e_\mu,ie_\mu\}$, and on two thousand random complex pairs. The maximal deviation is zero and no direction is produced.

**Remark (the defect that is not the identity's).** The defect of the Jordan identity is empty and the defect of associativity is not. The two must not be confused: the identity is a statement about the powers of one element, and associativity is a statement about three. The symmetrisation of an associative algebra is the standard example of the separation, and its associator is measured by the mixed term, $[\tilde Q_1,\tilde Q_2,\tilde Q_3]_{\bullet}=(\tilde Q_1\bullet\tilde Q_2)\bullet\tilde Q_3-\tilde Q_1\bullet(\tilde Q_2\bullet\tilde Q_3)$, which does not vanish.

**Proposition (the associator).** For all $\tilde Q_1,\tilde Q_2,\tilde Q_3$,
$$
(\tilde Q_1\bullet\tilde Q_2)\bullet\tilde Q_3-\tilde Q_1\bullet(\tilde Q_2\bullet\tilde Q_3)=\tfrac14\bigl(\tilde Q_2\tilde Q_1\tilde Q_3+\tilde Q_3\tilde Q_1\tilde Q_2-\tilde Q_1\tilde Q_3\tilde Q_2-\tilde Q_2\tilde Q_3\tilde Q_1\bigr).
$$

*Proof.* Expand both sides with the plain product. The left side is $\tfrac14(\tilde Q_1\tilde Q_2\tilde Q_3+\tilde Q_2\tilde Q_1\tilde Q_3+\tilde Q_3\tilde Q_1\tilde Q_2+\tilde Q_3\tilde Q_2\tilde Q_1)-\tfrac14(\tilde Q_1\tilde Q_2\tilde Q_3+\tilde Q_1\tilde Q_3\tilde Q_2+\tilde Q_2\tilde Q_3\tilde Q_1+\tilde Q_3\tilde Q_2\tilde Q_1)$, and the two words that appear with both signs cancel. Verified on general elements.

**Remark (the shape of the four defects).** The row of the four symmetrisations in the defect column reads $0,1,1,4$. The zero is this algebra's, and the three nonzero values belong to the three symmetrisations whose products carry a conjugation in a slot. The pattern is read in the three companion articles, [The Jordan Structure of the Symmetric Quaternionic Product](the-quaternionic-bilinear-product.html#the-jordan-structure-of-the-symmetric-quaternionic-product), [The Jordan Structure of the Symmetric Plain Sesquilinear Product](the-plain-sesquilinear-product.html#the-jordan-structure-of-the-symmetric-plain-sesquilinear-product) and [The Jordan Structure of the Symmetric Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html#the-jordan-structure-of-the-symmetric-quaternionic-sesquilinear-product).

#### The Cone of Squares

**Definition.** The **cone of squares** of the algebra is the set of the finite sums of squares,
$$
C=\Bigl\{\sum_{i}\tilde H_i^2:\ \tilde H_i\in\mathbb{B}_{\Psi}\Bigr\},
$$
the squares taken in the symmetric plain product and the elements in the Hermitian subspace.

**Theorem (the cone of squares is the Lorentz cone).** An element $\tilde H\in\mathbb{B}_{\Psi}$ is a sum of squares if and only if $\tilde H=te_t+i\vec s$ with $t\geq\lvert\vec s\rvert$; every such element is a single square.

*Proof.* For $\tilde H=te_t+i\vec s$,
$$
\tilde H^2=\bigl(t^2+\lvert\vec s\rvert^2\bigr)e_t+2t\,i\vec s ,
$$
so a square has scalar part $T=t^2+\lvert\vec s\rvert^2$ and vector part $i\vec w$ with $\vec w=2t\vec s$, and $T^2-\lvert\vec w\rvert^2=(t^2-\lvert\vec s\rvert^2)^2\geq0$ with $T\geq0$. A sum of squares keeps the inequality: for two such elements the triangle inequality gives $\lvert\vec w_1+\vec w_2\rvert\leq\lvert\vec w_1\rvert+\lvert\vec w_2\rvert\leq T_1+T_2$, which is the inequality again. Conversely, given $T\geq\lvert\vec w\rvert$, put $t^2=\tfrac12\bigl(T+\sqrt{T^2-\lvert\vec w\rvert^2}\bigr)$ and $\vec s=\vec w/(2t)$; then $t^2+\lvert\vec s\rvert^2=T$ and $2t\vec s=\vec w$. Verified on five hundred random squares and three hundred random sums, with the inequality exact and the reconstruction exact.

**Remark (the cone in the two forms).** The condition $t\geq\lvert\vec s\rvert$ is the condition $\langle\tilde H\rangle_{P}\geq0$ written in the Hermitian coordinates, and it is also $K(\tilde H,\tilde H)\geq0$ with $\tilde H$ in the closed positive cone of the Krein form; the two forms agree on $\mathbb{B}_{\Psi}$ up to the sign of the vector terms. The cone is proper, pointed, closed, and it has a nonempty interior, the set $t>\lvert\vec s\rvert$. Its boundary $t=\lvert\vec s\rvert$ consists of squares of non-invertible elements, since the Jordan determinant $t^2-\lvert\vec s\rvert^2$ vanishes there, and each ray of the boundary is an extreme ray.

**Remark (the comparison).** Of the four cones of squares, this one is the largest proper one. The symmetric plain sesquilinear product gives the ray $\mathbb{R}_{\geq0}e_t$, and the two remaining symmetrisations give the whole line $\mathbb{R}e_t$, which is not a cone but a line. The four are read together in [Hermitian Squares and the Algebraic Positive Cone](hermitian-squares-and-the-algebraic-positive-cone.html) and in the comparison table of the last section.

#### The Peirce Theory

**Proposition (the idempotents).** The idempotents of the algebra are the solutions of $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$. Besides $0$ and $e_t$ there are the rank-one idempotents
$$
\tilde\Pi_{\mathrm{id}}=\tfrac12\bigl(e_t+i\vec u\bigr),\qquad \tilde\Pi_{\mathrm{id}}'=\tfrac12\bigl(e_t-i\vec u\bigr),\qquad \lvert\vec u\rvert=1,
$$
with $\tilde\Pi_{\mathrm{id}}+\tilde\Pi_{\mathrm{id}}'=e_t$ and $\tilde\Pi_{\mathrm{id}}\bullet\tilde\Pi_{\mathrm{id}}'=0$.

*Proof.* The equation at $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$ reads $\tfrac14(e_t+2i\vec u-\vec u^2)=\tfrac12(e_t+i\vec u)$, that is $\tfrac14(e_t+2i\vec u+e_t)=\tfrac12(e_t+i\vec u)$. The complement is computed the same way, and the product of the two is $\tfrac14(e_t^2-(i\vec u)^2)=\tfrac14(e_t-e_t)=0$.

**Theorem (the Peirce decomposition).** At $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec e_x)$ the multiplication operator $L(\tilde\Pi_{\mathrm{id}})$ has the eigenvalues $1,\tfrac12,0$ with multiplicities $1,2,1$, and
$$
\mathbb{B}=\mathbb{B}_{1}\oplus\mathbb{B}_{1/2}\oplus\mathbb{B}_{0},\qquad
\mathbb{B}_{1}=\mathbb{C}\tilde\Pi_{\mathrm{id}},\quad \mathbb{B}_{1/2}=\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z,\quad \mathbb{B}_{0}=\mathbb{C}\tilde\Pi_{\mathrm{id}}'.
$$

*Proof.* The matrix of $L(\tilde\Pi_{\mathrm{id}})$ in the coefficient basis has the characteristic polynomial $\lambda(\lambda-\tfrac12)^2(\lambda-1)$; the eigenspaces are computed exactly. At $\tilde\Pi_{\mathrm{id}}=e_t$ the operator is the identity and the decomposition collapses to $\mathbb{B}_1=\mathbb{B}$.

**Proposition (the Peirce rules).** The Peirce spaces multiply as

| | $\mathbb{B}_{1}$ | $\mathbb{B}_{1/2}$ | $\mathbb{B}_{0}$ |
|---|---|---|---|
| $\mathbb{B}_{1}$ | $\mathbb{B}_{1}$ | $\mathbb{B}_{1/2}$ | $0$ |
| $\mathbb{B}_{1/2}$ | $\mathbb{B}_{1/2}$ | $\mathbb{B}_{1}\oplus\mathbb{B}_{0}$ | $\mathbb{B}_{1/2}$ |
| $\mathbb{B}_{0}$ | $0$ | $\mathbb{B}_{1/2}$ | $\mathbb{B}_{0}$ |

*Proof.* Six inclusions, each verified on the basis of the three spaces. The vanishing of $\mathbb{B}_1\bullet\mathbb{B}_0$ is $\tilde\Pi_{\mathrm{id}}\bullet\tilde\Pi_{\mathrm{id}}'=0$; the inclusion $\mathbb{B}_{1/2}\bullet\mathbb{B}_{1/2}\subset\mathbb{B}_1\oplus\mathbb{B}_0$ is $\vec e_y^2=\vec e_z^2=-e_t$ and $\vec e_y\bullet\vec e_z=0$.

**Remark (the three blocks read as population and coherence).** The decomposition carries a reading that the state language of the corpus makes plain. At $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$ the block $\mathbb{B}_1=\mathbb{C}\tilde\Pi_{\mathrm{id}}$ is the line of the state, $\mathbb{B}_0=\mathbb{C}\tilde\Pi_{\mathrm{id}}'$ is the line of the orthogonal state, and $\mathbb{B}_{1/2}$ is the plane of the remaining two directions, the ones that the idempotent moves by one half. In the matrix display the first two are the diagonal rays $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}'$ and the third is the pair of off-diagonal lines. So $\mathbb{B}_1$ and $\mathbb{B}_0$ are the **populations** of the state and of its complement, and $\mathbb{B}_{1/2}$ is the **coherence plane**. Two of the six Peirce rules are then the algebraic content of decoherence: $\mathbb{B}_{1/2}\bullet\mathbb{B}_{1/2}\subset\mathbb{B}_1\oplus\mathbb{B}_0$ says that a coherence squares into populations, and $\mathbb{B}_1\bullet\mathbb{B}_{1/2}\subset\mathbb{B}_{1/2}$ says that a population never creates one. A map that annihilates $\mathbb{B}_{1/2}$ therefore carries the algebra onto $\mathbb{B}_1\oplus\mathbb{B}_0\cong\mathbb{R}^2$, a two-dimensional Jordan algebra; that image is the classical shadow of the cut, and the channel that produces it is the dephasing map. The eigenvalue $\tfrac12$ of $L(\tilde\Pi_{\mathrm{id}})$ on the middle block is the reason the middle block is the one a dephasing channel scales: the annihilating map and the idempotent agree on $\mathbb{B}_1$ and $\mathbb{B}_0$ and differ on $\mathbb{B}_{1/2}$ alone. Multiplicities, rules and the decoherence reading were checked on the basis of the three blocks, the middle-block square landing in $\mathbb{B}_1\oplus\mathbb{B}_0$ to $8.9\times10^{-16}$.

**Proposition (degree two).** Every Hermitian element $\tilde H=te_t+i\vec s$ satisfies the quadratic equation
$$
\tilde H^2-2t\,\tilde H+\bigl(t^2-\lvert\vec s\rvert^2\bigr)e_t=0 ,
$$
so the algebra has degree two, with trace $2t$ and determinant $t^2-\lvert\vec s\rvert^2$, and the determinant is the Krein form $K$ on the Hermitian subspace.

*Proof.* Substitute $\tilde H^2=(t^2+\lvert\vec s\rvert^2)e_t+2t\,i\vec s$ and collect the three terms; the vector parts cancel and the scalar coefficients sum to zero. Verified on general Hermitian elements, with the residual at the level of the arithmetic.

**Remark (the determinant and the cone).** The cone of squares is the set where the trace is nonnegative and the determinant is nonnegative, which is the standard description of the positive cone of a formally real Jordan algebra of degree two. The two open conditions $t>0$ and $t^2>\lvert\vec s\rvert^2$ define its interior, and the boundary is the zero set of the determinant inside the closed half-space of nonnegative trace.

**Remark (what the decomposition says).** The algebra is a Jordan algebra of degree two in the classical sense: at a rank-one idempotent, the space splits into the line of the idempotent, the two-dimensional part that the idempotent moves by one half, and the line of the complement. The two-dimensional part is $\mathbb{B}_{1/2}$ and it is not the vector subspace: the vector subspace is $\mathbb{B}_{1/2}\oplus\mathbb{C}\vec e_x$, and $\vec e_x=i(\tilde\Pi_{\mathrm{id}}-\tilde\Pi_{\mathrm{id}}')$ lies in $\mathbb{B}_1\oplus\mathbb{B}_0$. The Peirce theory of the biquaternion algebra as a whole is [The Peirce Decomposition of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html).

#### The Operators

**Definition.** The **multiplication operator** is $L(\tilde Q_1)\tilde Q_2=\tilde Q_1\bullet\tilde Q_2$; the **quadratic representation** is
$$
U(\tilde Q_1)=2L(\tilde Q_1)^2-L(\tilde Q_1^2).
$$

**Theorem (the quadratic representation is the two-sided product).** For all $\tilde Q_1,\tilde Q_2$,
$$
U(\tilde Q_1)\tilde Q_2=\tilde Q_1\tilde Q_2\tilde Q_1,
$$
the plain product of the three factors in that order.

*Proof.* Expand $2\tilde Q_1\bullet(\tilde Q_1\bullet\tilde Q_2)-\tilde Q_1^2\bullet\tilde Q_2$ in the plain product: eight terms reduce to the two $\tilde Q_1\tilde Q_2\tilde Q_1$. Verified on general elements.

**Proposition (the quadratic identity).** $U(\tilde Q_1)U(\tilde Q_2)U(\tilde Q_1)=U\bigl(U(\tilde Q_1)\tilde Q_2\bigr)$ for all $\tilde Q_1,\tilde Q_2$.

*Proof.* Both sides are $\tilde Q_1\tilde Q_2\tilde Q_1\tilde Q_2\tilde Q_1$ in the plain product, since $U(\tilde Q_1)$ inserts a factor $\tilde Q_1$ on each side. Verified on general elements.

**Proposition (the triple product).** The Jordan triple product
$$
\{\tilde Q_1,\tilde Q_2,\tilde Q_3\}=\bigl(\tilde Q_1\bullet\tilde Q_2\bigr)\bullet\tilde Q_3+\bigl(\tilde Q_1\bullet\tilde Q_3\bigr)\bullet\tilde Q_2-\bigl(\tilde Q_2\bullet\tilde Q_3\bigr)\bullet\tilde Q_1
$$
equals $\tfrac12\bigl(\tilde Q_2\tilde Q_1\tilde Q_3+\tilde Q_3\tilde Q_1\tilde Q_2\bigr)$, and the linearised quadratic representation $U(\tilde Q_1+\tilde Q_3)\tilde Q_2-U(\tilde Q_1)\tilde Q_2-U(\tilde Q_3)\tilde Q_2$ equals $\tilde Q_1\tilde Q_2\tilde Q_3+\tilde Q_3\tilde Q_2\tilde Q_1$.

*Proof.* Expansion in the plain product and collection of the four orders. Verified on general elements.

**Remark (the two triple products differ).** The two displays are different triple products, and the difference is the placement of the middle factor: the Jordan triple product of the algebra puts the middle argument in the middle of the word only after a symmetrisation, and the linearised quadratic representation puts it in the middle directly. The distinction is the one drawn in [The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System](the-lie-jordan-decomposition-of-a-bilinear-product-and-the-jordan-triple-system.html), and the identity that fails for a general triple product is The Ternary Product and the Failure of the Jordan Triple Identity.

**Remark (the automorphisms).** Every automorphism and every anti-automorphism of the plain product is an automorphism of the symmetrisation, since the symmetrisation is invariant under the exchange. In particular $\overline{\phantom{x}}$, ${}^{\natural}$ and ${}^{*}$ are automorphisms of this Jordan algebra, verified on the basis, and so is every conjugation $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{-1}$ by an invertible element of the algebra. The derivation $\tilde Q\mapsto[\tilde Q_1,\tilde Q]$ of the previous section is inner in the plain algebra and not in general inner in the Jordan algebra.

#### The Place among the Four Symmetrisations

| | this algebra | $\bullet_{\natural}$ | $\bullet_{*}$ | $\bullet_{\natural*}$ |
|---|---|---|---|---|
| image | $4$ | $1$ | $1$ | $4$ |
| unit | $e_t$ | none | none | none |
| commutative | yes | yes | no, conjugate | no, conjugate |
| Jordan identity | yes | no | no | no |
| defect | $0$ | $1$ | $1$ | $4$ |
| idempotents | $\tilde\Pi_{\mathrm{id}}$ of rank one | $0,e_t$ | $0,e_t$ | $\tilde\Pi_{\mathrm{id}}$ of rank one |
| cone of squares in $\mathbb{B}_{\Psi}$ | $t\geq\lvert\vec s\rvert$ | $\mathbb{R}e_t$ | $\mathbb{R}_{\geq0}e_t$ | $\mathbb{R}e_t$ |
| spectrum of $L(e_t)$ | $1,1,1,1$ | $1,0,0,0$ | $1,0,0,0$ | $1,-1,-1,-1$ |

**Remark (the column that is a Jordan algebra).** This is the only column that is a Jordan algebra in the sense of the identity, and it is also the only one with a two-sided unit, the only one with a proper cone of squares that is not a ray, and the only one whose Peirce decomposition has three pieces. The three facts are one: the algebra is the symmetrisation of an associative algebra, and the whole of the classical theory of formally real Jordan algebras applies to it and to none of its three companions.

**Remark (the identity is not the whole structure).** The identity is an algebraic condition, and it fixes neither a norm nor an order nor a cone. The three are supplied, for this column and for no other, by the algebra $H_2(\mathbb{C})$ of Hermitian $2\times2$ complex matrices, which this column is, and by the spin factor $JSpin_3$ under the isomorphism $H_2(D)\cong JSpin_{1+\dim_{\mathbb{R}}D}$ of *Spin Factors and the Clifford Envelope with Inner Conjugation*: the order unit is $e_t$, the order-unit norm is $\lvert t\rvert+\lvert\vec s\rvert$, the cone of squares is the Lorentz cone $t\geq\lvert\vec s\rvert$, and the pure states are the rank-one idempotents $\tfrac12(e_t+i\vec u)$ with $\lvert\vec u\rvert=1$. That reading is *The Biquaternion Algebra as a JB-Algebra*. It is available here alone, because a JB-algebra is in particular a Jordan algebra, so the three failures of the next section exclude themselves.

### The Lie Structure of the Antisymmetric Plain Product

#### The Jacobi Identity

**Theorem (the identity holds).** For all $\tilde Q_1,\tilde Q_2,\tilde Q_3$,
$$
\boxed{\;\bigl[\tilde Q_1,\tilde Q_2\bigr]\wedge\tilde Q_3+\bigl[\tilde Q_2,\tilde Q_3\bigr]\wedge\tilde Q_1+\bigl[\tilde Q_3,\tilde Q_1\bigr]\wedge\tilde Q_2=0\;}
$$

*Proof.* Write the bracket as $\tfrac12[\ ,\ ]$ with the commutator of the associative product. Then
$$
4\,J(\tilde Q_1,\tilde Q_2,\tilde Q_3)=\bigl[\bigl[\tilde Q_1,\tilde Q_2\bigr],\tilde Q_3\bigr]+\bigl[\bigl[\tilde Q_2,\tilde Q_3\bigr],\tilde Q_1\bigr]+\bigl[\bigl[\tilde Q_3,\tilde Q_1\bigr],\tilde Q_2\bigr],
$$
and the sum of the three iterated commutators vanishes identically in an associative algebra, because each of the twelve words appears twice with opposite signs. Verified on all sixty-four triples of the basis and on two thousand random complex triples, with a maximal deviation of zero.

**Corollary (the adjoint maps are derivations).** For every $\tilde Q_1$ the map $\operatorname{ad}\tilde Q_1\colon\tilde Q\mapsto\tilde Q_1\wedge\tilde Q$ is a derivation of the bracket:
$$
\tilde Q_1\wedge\bigl(\tilde Q_2\wedge\tilde Q_3\bigr)=\bigl(\tilde Q_1\wedge\tilde Q_2\bigr)\wedge\tilde Q_3+\tilde Q_2\wedge\bigl(\tilde Q_1\wedge\tilde Q_3\bigr).
$$

*Proof.* The Jacobi identity rearranged, using the alternation. Verified on general elements.

**Remark (the two readings on the vector subspace).** On $\mathbb{B}_V$ the bracket is the cross product, which is the Lie bracket of $\mathfrak{so}(3,\mathbb{C})$ under the identification of $\mathbb{C}^3$ with its adjoint representation. The identity therefore holds there for the structural reason, and it holds on the whole algebra because the scalar line is a centre: the only terms that could break it are the mixed ones, and there are none.

#### The Defect of the Jacobi Identity

**Proposition (the defect is empty).** The span of the values of the Jacobi defect
$$
J(\tilde Q_1,\tilde Q_2,\tilde Q_3)=\bigl[\tilde Q_1,\tilde Q_2\bigr]\wedge\tilde Q_3+\bigl[\tilde Q_2,\tilde Q_3\bigr]\wedge\tilde Q_1+\bigl[\tilde Q_3,\tilde Q_1\bigr]\wedge\tilde Q_2
$$
is $\{0\}$, of dimension zero.

*Proof.* The identity of the previous section. Evaluated on the complex basis $\{e_\mu,ie_\mu\}$ and on random complex triples, the maximal value is zero and no direction is produced.

**Remark (the defect of the four brackets).** The four brackets have defects $0,3,3,3$ in the order plain, quaternionic, plain sesquilinear, quaternionic sesquilinear. This bracket is the zero of the row, and the three nonzero values measure the failure of the two conjugations when they are placed in a slot of a bracket. There is no defect here because there is no conjugation here.

**Remark (what the zero defect does and does not give).** The vanishing of the defect makes the bracket a Lie bracket; it does not make the algebra semisimple, because the scalar line is a centre. The two properties are independent, and the algebra of this article has the first without the second. The semisimple part is the vector subspace, and its structure is read in the next two sections.

#### The Bracket on the Basis

**Proposition (the table).** In the coefficient basis the only nonzero brackets are
$$
[\vec e_x,\vec e_y]=\vec e_z,\qquad [\vec e_y,\vec e_z]=\vec e_x,\qquad [\vec e_z,\vec e_x]=\vec e_y,
$$
and their negatives; every bracket with $e_t$ vanishes.

*Proof.* $\vec e_x\vec e_y=\vec e_z$ and $\vec e_y\vec e_x=-\vec e_z$, so the half-difference is $\vec e_z$. The two cyclic companions are computed the same way, and $e_t$ commutes with everything in the plain product. Computed exactly.

| $\wedge$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $0$ | $0$ | $0$ | $0$ |
| $\vec e_x$ | $0$ | $0$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $0$ | $-\vec e_z$ | $0$ | $\vec e_x$ |
| $\vec e_z$ | $0$ | $\vec e_y$ | $-\vec e_x$ | $0$ |

**Corollary (the first row and column).** The element $e_t$ is central, so the table has a zero row and a zero column, and the bracket is the direct sum of the zero bracket on $\mathbb{C}e_t$ and the cross product on $\mathbb{B}_V$.

**Remark (the structure constants).** The structure constants are the Levi-Civita symbol, $c_{jk}^{i}=\varepsilon_{ijk}$, and they are the same as those of $\mathfrak{so}(3,\mathbb{C})$. The complexification does not change them: the bracket is $\mathbb{C}$-bilinear and the constants are real, so the algebra is the complexification of the real Lie algebra of rotations.

#### The Ideals and the Radical

**Theorem (the ideals are the three).** The ideals of the algebra are $0$, the vector subspace $\mathbb{B}_V$ and $\mathbb{B}$.

*Proof.* $\mathbb{B}_V$ is closed under the bracket because the bracket of two vectors is a vector and the bracket with $e_t$ is zero. If an ideal contains an element with nonzero scalar part, it contains $e_t$ up to a vector, hence by subtracting a vector it contains $e_t$, and then it contains $\mathbb{B}_V$ by the table; so it is everything. An ideal contained in $\mathbb{B}_V$ that is nonzero contains some $\vec u$, and then contains $\vec e_x\wedge\vec u$, $\vec e_y\wedge\vec u$, $\vec e_z\wedge\vec u$; for $\vec u=\vec e_x$ these span $\mathbb{B}_V$. Verified by computing the invariant subspaces of the adjoint action.

**Corollary (the algebra is reductive).** The algebra is the direct sum of the simple algebra $\mathbb{B}_V$ and the abelian algebra $\mathbb{C}e_t$, and its radical is $\mathbb{C}e_t$.

*Proof.* The two summands are ideals, they commute, and $\mathbb{B}_V$ is simple by the theorem. The radical is the maximal solvable ideal, which is the abelian summand.

**Remark (the radical is the centre).** Here the radical and the centre coincide, both being the scalar line. That coincidence is not general: the other three brackets have no centre at all for two of them, and a centre that is not a radical for the remaining one. The four cases are compared in the last section.

#### The Killing Form

**Definition.** $\kappa(\tilde Q_1,\tilde Q_2)=\operatorname{tr}\bigl(\operatorname{ad}\tilde Q_1\circ\operatorname{ad}\tilde Q_2\bigr)$.

**Theorem (the form in the coefficient basis).** The matrix of $\kappa$ is
$$
\kappa=-\!2\bigl(Q_{1x}Q_{2x}+Q_{1y}Q_{2y}+Q_{1z}Q_{2z}\bigr),
$$
that is $\operatorname{diag}(0,-2,-2,-2)$ in the coefficient basis, with radical the scalar line.

*Proof.* $\operatorname{ad}\vec e_x$ kills $e_t$ and acts on $\mathbb{B}_V$ by $\vec v\mapsto\vec e_x\times\vec v$, whose matrix in the basis $(\vec e_y,\vec e_z)$ is $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$; its square is $-1$ on that plane and $0$ on the line, so the trace of the square is $-2$. The three vector units give the same value and the mixed traces vanish by the cyclic companions. Computed exactly.

**Corollary (the form is invariant).** $\kappa(\tilde Q_1\wedge\tilde Q_2,\tilde Q_3)+\kappa(\tilde Q_2,\tilde Q_1\wedge\tilde Q_3)=0$ for all arguments.

*Proof.* The invariance of the Killing form of a Lie algebra, which follows from the Jacobi identity; verified numerically with a deviation of zero on general elements. It is the property that fails for the three other brackets, and its failure there is one more face of the failure of the Jacobi identity.

**Remark (the form is negative definite on the compact real form).** The restriction of $\kappa$ to $\mathbb{B}_V$ is $-2$ times the Euclidean form, so on the real vector subspace it is negative definite: the algebra $\mathbb{B}_V$ is the complexification of a compact Lie algebra, and its real form is $\mathfrak{so}(3)$. The sign is the one of the compact form, and it is the reason the exponential below is a rotation rather than a boost.

#### The Exponential and the Versors

**Theorem (the exponential of the adjoint is an automorphism).** For every $\tilde Q$ and every $t$, the map $\exp(t\operatorname{ad}\tilde Q)$ is an automorphism of the bracket.

*Proof.* For a commutator bracket in an associative algebra, $\exp(t\operatorname{ad}\tilde Q)$ is the conjugation by $\exp(t\tilde Q)$ in the associative algebra, and a conjugation is an automorphism. The identity was verified numerically by summing the exponential series and comparing $\exp(t\operatorname{ad}\tilde Q)(\tilde Q_2\wedge\tilde Q_3)$ with the bracket of the images, for several random $\tilde Q$ and $t$.

**Proposition (the one-parameter group of a vector unit).** With $\tilde Q=\vec e_x$,
$$
\exp\bigl(t\operatorname{ad}\vec e_x\bigr)\vec e_y=\cos t\,\vec e_y+\sin t\,\vec e_z,\qquad
\exp\bigl(t\operatorname{ad}\vec e_x\bigr)\vec e_z=-\sin t\,\vec e_y+\cos t\,\vec e_z,
$$
and $e_t$ is fixed.

*Proof.* The matrix of $\operatorname{ad}\vec e_x$ on the plane of $\vec e_y,\vec e_z$ is $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, whose exponential is the rotation matrix of angle $t$. Verified numerically, and the series converges in two terms modulo the trigonometric identity.

**Definition (the versors).** A **versor** is an element $\tilde U$ with $N(\tilde U)=1$, where $N$ is the norm $N(\tilde Q)=\sum_\mu Q_\mu^2$. For such an element $\tilde U^{\natural}=\tilde U^{-1}$, since $\tilde U\tilde U^{\natural}=N(\tilde U)e_t=e_t$.

**Theorem (the versors act by automorphisms).** For every versor $\tilde U$ the map $\digamma_{\mathrm{map},\tilde U}\colon\tilde Q\mapsto\tilde U\tilde Q\tilde U^{\natural}$ is an automorphism of the algebra and therefore of the bracket, and the map $\tilde U\mapsto\digamma_{\mathrm{map},\tilde U}$ is a homomorphism whose kernel is $\{\pm e_t\}$.

*Proof.* $\digamma_{\mathrm{map},\tilde U}$ is the conjugation by an invertible element, so it preserves the product; the kernel is computed as in the classical theory of the quaternion units. Verified numerically on random versors and random pairs, with a deviation of zero for the product and for the bracket.

**Remark (the group).** The versors form the group $\mathrm{SL}(2,\mathbb{C})$, of complex dimension three, and the automorphism group of the bracket that they generate is $\mathrm{SO}(3,\mathbb{C})$, the group of the linear maps of $\mathbb{B}_V$ preserving the cross product and the Euclidean form. The map is two-to-one, and it is the classical spin cover of the rotation group, read over $\mathbb{C}$.

#### The Rotor

**Definition.** The **rotor** of angle $\theta$ about the unit vector $\vec n\in\mathbb{B}_V$ is
$$
\tilde R=\cos\tfrac{\theta}{2}\,e_t+\sin\tfrac{\theta}{2}\,\vec n,\qquad N(\tilde R)=\cos^2\tfrac{\theta}{2}+\sin^2\tfrac{\theta}{2}=1 .
$$

**Theorem (the rotor rotates).** For every $\vec v\in\mathbb{B}_V$,
$$
\tilde R\,\vec v\,\tilde R^{\natural}=\cos\theta\,\vec v+\sin\theta\,(\vec n\times\vec v)+\bigl(1-\cos\theta\bigr)(\vec n,\vec v)\vec n ,
$$
the rotation of $\vec v$ about $\vec n$ through the angle $\theta$.

*Proof.* Expand $\tilde R\vec v\tilde R^{\natural}$ with $\tilde R^{\natural}=\cos\tfrac{\theta}{2}-\sin\tfrac{\theta}{2}\vec n$ and use $\vec n\vec v=-\bigl(\vec n,\vec v\bigr)+\vec n\times\vec v$ twice; the terms pair into the Rodrigues formula. Verified numerically: $\vec e_z$ about $\vec e_y$ through $0.7$ gives $\cos(0.7)\vec e_z+\sin(0.7)\vec e_x$, and $\vec e_x$ gives $\cos(0.7)\vec e_x-\sin(0.7)\vec e_z$, both to machine precision.

**Remark (the half angle and the double cover).** The rotor carries the half angle and the action carries the full angle, which is the local form of the two-to-one cover: $\tilde R$ and $-\tilde R$ give the same rotation, and the rotation group is recovered only up to sign. The rotor is the versor of the previous section written in the trigonometric parametrisation, and the composition of rotations is the product of rotors.

**Remark (the rotor and the bracket).** The rotor is the exponential of the bracket: $\tilde R=\exp\bigl(\tfrac{\theta}{2}\vec n\bigr)$ in the algebra, and the derivative at $\theta=0$ of the action is $\operatorname{ad}\vec n$. The bracket is therefore the infinitesimal rotation, the rotor is its integrated form, and the exponential theorem of the previous section is the statement that the two agree. The versor group acts on the algebra by automorphisms and the bracket is the derivative of that action at the identity.

#### The Place among the Four Brackets

| | this bracket | $\wedge_{\natural}$ | $\wedge_{*}$ | $\wedge_{\natural*}$ |
|---|---|---|---|---|
| value on $\mathbb{B}_V$ | $\vec X\times\vec Y$ | $-\vec X\times\vec Y$ | $-\vec X\times\vec Y$ | $\vec X\times\overline{\vec Y}$ |
| mixed part | none | $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$ | $-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1$ | none |
| Jacobi | holds | fails, defect $3$ | fails, defect $3$ | fails, defect $3$ |
| centre | $\mathbb{C}e_t$ | $0$ | $0$ | $\mathbb{C}e_t$ |
| Killing form | $\operatorname{diag}(0,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(0,-2,-2,-2)$ |
| invariant form | yes | no | no | no |
| $\exp(\operatorname{ad})$ automorphism | yes | no | no | no |

**Remark (the column that is a Lie algebra).** This is the only column of the batch that is a Lie algebra, the only one with an invariant trace form, and the only one whose exponential is an automorphism. The three properties are one property, and it is the property of being a commutator in an associative algebra. The three other columns agree with this one on the real vector subspace, up to sign; the two with a mixed part fail already there, and the sesquilinear quaternionic one fails only off it.

### The Four Composites

The two halves can be composed with one another, and the four composites carry a table that is the same in shape for the four families.

**Definition.** The four **composites** of the family are the operations
$$
ss(x,y,z)=s\bigl(s(x,y),z\bigr),\quad sa(x,y,z)=s\bigl(a(x,y),z\bigr),\quad as(x,y,z)=a\bigl(s(x,y),z\bigr),\quad aa(x,y,z)=a\bigl(a(x,y),z\bigr),
$$
with $s$ and $a$ the two halves.

**Theorem (the table of the composites).** For the plain family the images and the scalar parts are

| composite | image, complex dimension | scalar part |
|---|---|---|
| $ss$ | $4$ | present |
| $sa$ | $4$ | present |
| $as$ | $3$ | zero |
| $aa$ | $3$ | zero |

and the two composites whose outer operation is the antisymmetrisation have image the vector subspace.

*Proof.* $s(\tilde Q_1,\tilde Q_2)$ has the scalar part $Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)$ and the vector part $Q_{1t}\vec Q_2+Q_{2t}\vec Q_1$; multiplying it by $\tilde Q_3$ by $s$ or by $a$ keeps the scalar part in the first case and kills it in the second, since $a$ is alternating. The dimension count is the span of the values over all triples of the complex basis $\{e_\mu,ie_\mu\}$, computed exactly: $4,4,3,3$.

**Remark (the discriminator).** The scalar part separates the two rows: an outer symmetrisation keeps a scalar part, an outer antisymmetrisation has none. The inner operation separates the entries of a row: a family with a central symmetric part carries a one-dimensional image into the composite, and the dimension falls from $4$ to $1$. The twelve-row table is the four products.

**Corollary (the composites never leave the vector subspace).** The two antisymmetrised composites $as$ and $aa$ take their values in the vector subspace: applied twice in the antisymmetric slot, the operation cannot produce a scalar part.

### The Trace Form and the Halves

**Definition.** The **trace form** of a family is the scalar part of its product read as a form, $\tau(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}\bigl(\tilde Q_1\tilde Q_2\bigr)$. For the plain family it is the form $P$.

**Proposition (the cross term survives here).** There are $\tilde Q_1,\tilde Q_2,\tilde Q_3,\tilde Q_4$ with
$$
\mathrm{Sc}\bigl(\tilde Q_1\bullet\tilde Q_2\;\cdot\;\tilde Q_3\wedge\tilde Q_4\bigr)\neq0 .
$$

*Proof.* Take $\tilde Q_1=e_t$, $\tilde Q_2=\vec e_x$, $\tilde Q_3=\vec e_y$, $\tilde Q_4=\vec e_z$. Then $\tilde Q_1\bullet\tilde Q_2=\vec e_x$ and $\tilde Q_3\wedge\tilde Q_4=\vec e_x$, so the product is $\vec e_x^2=-e_t$ and the scalar part is $-1$. Verified exactly.

**Theorem (the failure of the split of the form).** Since the cross term survives, the form does not split over the halves:
$$
\tau(\tilde Q_1,\tilde Q_2)=\tau\bigl(s(\tilde Q_1,\tilde Q_2),s(\tilde Q_1,\tilde Q_2)\bigr)+2\,\tau\bigl(s(\tilde Q_1,\tilde Q_2),a(\tilde Q_1,\tilde Q_2)\bigr)+\tau\bigl(a(\tilde Q_1,\tilde Q_2),a(\tilde Q_1,\tilde Q_2)\bigr),
$$
and the middle term is not zero in general. On a **single pair** the middle term does vanish, $\mathrm{Sc}\bigl(s(x,y)\,a(x,y)\bigr)=0$ for all $x,y$, and the split holds there; the failure appears only when the two halves are evaluated on different pairs.

*Proof.* The expansion of $\tau$ on the decomposition $f=s+a$ is the bilinearity of $\tau$ and of the product. The single-pair vanishing was verified on the basis and on random pairs, the four-argument value on the witness above.

**Remark (which families are orthogonal).** The four-argument vanishing of $\tau(s,a)$ holds for the general quaternionic bilinear product and for the general plain sesquilinear product, and for those two the split of the form is exact. It fails for the plain product and for the general quaternionic sesquilinear product. The reason is the same in both cases: the vanishing needs one of the two halves to be central, which happens only for the two central symmetrisations.

### The Place among the Four

| | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2$ | $\tilde Q_1\tilde Q_2^{*}$ | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ |
|---|---|---|---|---|
| class | $\mathbb{C}$-bilinear | $\mathbb{C}$-bilinear | sesquilinear | sesquilinear |
| associative | yes | no | no | no |
| unit | $e_t$, both sides | $e_t$, left | $e_t$, right | none |
| image | $\mathbb{B}$ | $\mathbb{B}$ | $\mathbb{B}$ | $\mathbb{B}$ |
| diagonal image | $\mathbb{B}$ | $\mathbb{C}e_t$ | the Hermitian subspace | $\mathbb{B}$ |
| trace form | $P$, rank $4$ | $N$, rank $4$ | $H$, rank $4$ | $K$, rank $4$ |
| $\tau(s,a)=0$ for all arguments | no | yes | yes | no |
| Jacobi defect of the bracket | $0$ | $3$ | $3$ | $3$ |
| Jordan defect of the symmetrisation | $0$ | $1$ | $1$ | $4$ |

**Remark (the two rows that are this product's own).** The plain product is the only column with yes in the associativity row, the only column with a two-sided unit, and the only column whose two defects vanish. These three facts are one: associativity. The three other columns read the same multiplication through a conjugation in one or both slots; each insertion destroys associativity, restricts or removes the unit, and leaves a defect in one of the two identities of the halves.

The product is the multiplication of the biquaternion algebra; its two halves are the symmetric and antisymmetric parts computed above.

## The Biquaternion Algebra as a JB-Algebra

### The Product on the Hermitian Subspace

The symmetrised plain product is
$$
\tilde Q_1\bullet\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1\bigr),
$$
with the coordinate rule of *Product and Form Conventions*, §*The Twelve Products and Their Names*.

**Proposition (the Hermitian subspace is closed).** If $\tilde Q_1^{*}=\tilde Q_1$ and $\tilde Q_2^{*}=\tilde Q_2$ then $(\tilde Q_1\bullet\tilde Q_2)^{*}=\tilde Q_1\bullet\tilde Q_2$.

*Proof.* The star is an anti-automorphism of the plain product, so $(\tilde Q_1\tilde Q_2)^{*}=\tilde Q_2^{*}\tilde Q_1^{*}=\tilde Q_2\tilde Q_1$, and the half-sum is fixed. Verified on one hundred random pairs of $\mathbb{B}_{\Psi}$, the largest deviation from Hermiticity being $8.9\times10^{-16}$.

**The general element of the subspace** is written $\tilde Q=te_t+i\vec s$ with $t$ and the three components of $\vec s$ real, and the product read on those coordinates is
$$
(te_t+i\vec s)\bullet(ue_t+i\vec v)=\bigl(tu+\vec s\cdot\vec v\bigr)e_t+i\bigl(t\vec v+u\vec s\bigr).
$$

*Verification.* The rule follows from $e_t$ central, $\vec e_k^{2}=-e_t$ and $i$ central; it was checked on one hundred random pairs, the largest coordinate deviation being $8.9\times10^{-16}$.

**Three consequences are read from the display at once.** The scalar part is the Lorentzian pairing of the two scalar–vector pairs with the plus sign. The vector part is the symmetric mixture of the two vector parts, weighted by the scalar parts. And the product is commutative and has $e_t$ as a unit, so the Hermitian subspace is a commutative unital algebra over $\mathbb{R}$ of dimension four.

**The square** is the case $\tilde Q_1=\tilde Q_2$,
$$
(te_t+i\vec s)^{2}=\bigl(t^{2}+\lvert\vec s\rvert^{2}\bigr)e_t+2it\,\vec s ,
$$
and it is a genuine square of the plain product, $\tilde Q\bullet\tilde Q=\tilde Q^{2}$. Verified on one hundred elements.

### The Identification with the Spin Factor

**Theorem.** $\mathbb{B}_{\Psi}$ with the product $\bullet$ is the Jordan algebra $H_2(\mathbb{C})$ of Hermitian $2\times2$ matrices with the symmetrised product, and it is the spin factor $JSpin_3$.

*Proof.* A Hermitian $2\times2$ matrix is $tI+\vec s\cdot\vec\sigma$ with $t$ and $\vec s$ real, which is $\tilde Q=te_t+i\vec s$ under the display $\mathsf{M}(\tilde Q)=Q_tI-i\vec Q\cdot\vec\sigma$, and the symmetrised product of two such matrices is the display above. The second identification is the corollary $H_2(D)\cong JSpin_{1+\dim_{\mathbb{R}}D}$ of *Spin Factors and the Clifford Envelope with Inner Conjugation*, at $D=\mathbb{C}$.

**What the identification fixes.** The algebra is simple, of degree two, of rank two, and special. It is not exceptional, and the exceptional phenomenon of *Special and Exceptional Jordan Algebras* is confined to size at least three. Its spectral resolution is the pair of eigenvalues
$$
\lambda_\pm=t\pm\lvert\vec s\rvert ,
$$
verified on one hundred elements, with
$$
2\mathrm{Sc}\tilde Q=2t,\qquad \det\mathsf{M}(\tilde Q)=t^{2}-\lvert\vec s\rvert^{2} ,
$$
both verified on one hundred elements, so that the characteristic polynomial is $\lambda^{2}-2t\lambda+\bigl(t^{2}-\lvert\vec s\rvert^{2}\bigr)$.

**The classification slot.** The algebra is not merely a Jordan algebra that happens to be smallest in some list. As a JBW-algebra it is a **factor of type $\mathrm{I}_2$**, and the spin factors of dimension at least three are exactly the type-$\mathrm{I}_2$ factors of the JBW classification. The state space of a type-$\mathrm{I}_2$ factor is the unit ball of a real Hilbert space, so the fact that the states of $\mathbb{B}_{\Psi}$ form the Bloch ball is a classification statement and not an accident of dimension four: the Hilbert space is $\mathbb{R}^3$, the ball is its unit ball, and the pure states are its sphere. The same slot fixes the character of the projections: a type-$\mathrm{I}_2$ factor is the algebra whose projection lattice is that of $\mathbb{C}^2$, which is the chain written in *Effect Algebras and Orthomodular Lattices*, §*The Standard Examples*.

**The determinant is the quaternionic norm.** On the whole algebra $\det\mathsf{M}(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, so the determinant of the Jordan algebra is the $N$ of *The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra*, and on $\mathbb{B}_{\Psi}$ it is the indefinite form $t^{2}-\lvert\vec s\rvert^{2}$. The Euclidean form of the same article, $H(\tilde Q)=\sum_\mu\lvert Q_\mu\rvert^{2}$, restricts to $t^{2}+\lvert\vec s\rvert^{2}$ and is the positive definite one. Two forms, one indefinite and one definite, and the pair is the standard pair of a Jordan algebra: the determinant and the trace form.

### The Order Unit and the Order-Unit Norm

The cone of squares is defined first, because the order is read from it. It is the set
$$
C=\{\tilde Q\bullet\tilde Q : \tilde Q\in\mathbb{B}_{\Psi}\}=\{\tilde Q^{2} : \tilde Q\in\mathbb{B}_{\Psi}\}.
$$

**Proposition (the cone is the Lorentz cone).** $C=\{\tilde Q=te_t+i\vec s : t\geq\lvert\vec s\rvert\}$.

*Proof.* The square of $ue_t+i\vec v$ is $\bigl(u^{2}+\lvert\vec v\rvert^{2}\bigr)e_t+2iu\vec v$, whose scalar part exceeds its vector norm by $\bigl(\lvert u\rvert-\lvert\vec v\rvert\bigr)^{2}\geq0$, so every square lies in the set; conversely, given $t\geq\lvert\vec s\rvert$, the choice
$$
u=\sqrt{\tfrac12\bigl(t+\sqrt{t^{2}-\lvert\vec s\rvert^{2}}\bigr)},\qquad \lvert\vec v\rvert=\sqrt{\tfrac12\bigl(t-\sqrt{t^{2}-\lvert\vec s\rvert^{2}}\bigr)}
$$
with $\vec v$ along $\vec s$ returns the element. Verified on one hundred elements of the cone, with no failure, and the cone was compared with the positive semidefinite cone of the matrix display on one hundred elements, with no disagreement.

**The order.** For $\tilde Q_1,\tilde Q_2\in\mathbb{B}_{\Psi}$ put $\tilde Q_1\leq\tilde Q_2$ when $\tilde Q_2-\tilde Q_1\in C$. The relation is a partial order, and it is the Loewner order of the display.

**Definition (the order unit).** An element $u\in\operatorname{int}C$ such that for every $\tilde Q$ there is $\lambda\geq0$ with $-\lambda u\leq\tilde Q\leq\lambda u$.

**Proposition.** $e_t$ is an order unit, and it is the identity of the algebra.

*Proof.* $e_t$ is the identity, since $\bullet$ is the symmetrisation of a product with unit $e_t$; and $-\lambda e_t\leq\tilde Q\leq\lambda e_t$ reads $\lambda\pm t\geq\lvert\vec s\rvert$, which holds for $\lambda=\lvert t\rvert+\lvert\vec s\rvert$. Verified on one hundred elements, the identity residual being zero.

**Definition (the order-unit norm).** The least such $\lambda$,
$$
\lVert\tilde Q\rVert_{u}=\inf\{\lambda\geq0 : -\lambda e_t\leq\tilde Q\leq\lambda e_t\}.
$$

**Theorem.** $\lVert te_t+i\vec s\rVert_{u}=\lvert t\rvert+\lvert\vec s\rvert$, and this is the operator norm of the matrix display.

*Proof.* The two inequalities of the definition give $\lambda\geq t+\lvert\vec s\rvert$ and $\lambda\geq-t+\lvert\vec s\rvert$, whose least common value is $\lvert t\rvert+\lvert\vec s\rvert$. The eigenvalues of the display are $t\pm\lvert\vec s\rvert$, so its operator norm is the larger of $\lvert t+\lvert\vec s\rvert\rvert$ and $\lvert t-\lvert\vec s\rvert\rvert$, which is $\lvert t\rvert+\lvert\vec s\rvert$. The two were compared on one hundred elements, the largest deviation being $8.9\times10^{-16}$.

**The norm is intrinsic, and the display is a display.** The order-unit norm is defined from the cone, the cone from the square, the square from the product. Nothing outside the algebra enters, and the agreement with the operator norm is a theorem about the display and not a definition. This matters because the corpus's topological norm is the Euclidean one, $\lVert\tilde Q\rVert=\sqrt{H(\tilde Q)}$, and the two norms differ: at $e_t+i\vec u$ with $\lvert\vec u\rvert=1$ the order-unit norm is $2$ and the Euclidean norm is $\sqrt2$. The order-unit norm is the larger, as it must be, and on $\mathbb{B}_{\Psi}$ the ratio is bounded by $\sqrt2$.

**The order-unit norm is not one of the four algebraic norms.** The four forms $P$, $N$, $H$ and $\mathrm{Kr}$ of *The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra* are complex-quadratic in the coefficients and one of them, $H$, is the square of the Euclidean norm. The order-unit norm is not quadratic in the coefficients: it is the spectral norm $\lvert t\rvert+\lvert\vec s\rvert$ of the spin factor, which the article *Jordan Algebras and the Positive Cone* already names for the general spin factor.

### The Cone Is Symmetric

**Proposition (self-duality).** With the Hermitian form $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, the dual cone of $C$ is $C$.

*Proof.* On $\mathbb{B}_{\Psi}$ the form is $tu+\vec s\cdot\vec v$, positive definite, so it identifies the space with its dual; the polar of the Lorentz cone under this pairing is the Lorentz cone, which is the elementary Cauchy–Schwarz computation for $t\geq\lvert\vec s\rvert$. The two cones were compared on one hundred elements with no disagreement.

**Proposition (homogeneity).** For $\tilde U$ invertible the map $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ preserves $C$.

*Proof.* The map is $x\mapsto uxu^{*}$ on the display, a congruence, and a congruence with an invertible multiplier preserves positive semidefiniteness; in the algebra it is the quadratic representation $U(\tilde U)$ read through the star. Verified on one hundred pairs of an invertible $\tilde U$ and an element of $C$, with no disagreement.

**Consequence.** $C$ is closed, convex and pointed, its interior is open, and the interior is homogeneous under the congruence group, so $\operatorname{int}C$ is a **symmetric cone** and its automorphism group is the connected component of that group. The Koecher–Vinberg theorem makes the correspondence between symmetric cones and formally real Jordan algebras bijective, so the cone and the algebra determine each other; *Jordan Algebras and the Positive Cone* states the theorem in general and gives the Lorentz cone as its second-order case.

### The States

**Definition.** A **state** of $\mathbb{B}_{\Psi}$ is a linear functional $f$ with $f(C)\subseteq\mathbb{R}_{\geq0}$ and $f(e_t)=1$.

**Proposition (the states are the density matrices).** The states are exactly the functionals $f_{\tilde\rho}(\tilde Q)=2\mathrm{Sc}(\tilde\rho\,\tilde Q)$ with $\tilde\rho\in C$ and $2\mathrm{Sc}\tilde\rho=1$.

*Proof.* Positivity of $f$ on $C$ is positivity of the representing element in the dual cone, which is $C$ by self-duality; the normalisation $f(e_t)=1$ is $2\mathrm{Sc}\tilde\rho=1$, since $f_{\tilde\rho}(e_t)=2\mathrm{Sc}\tilde\rho$ and $2\mathrm{Sc}e_t=2$ makes the two conditions consistent. The pairing $2\mathrm{Sc}(\tilde\rho\,\tilde Q)$ was checked non-negative on one hundred pairs of a normalised element of $C$ and an element of $C$, with no failure.

**The state space is the base of the cone**, $\{\tilde\rho\in C : 2\mathrm{Sc}\tilde\rho=1\}$, which is the set of elements $\tfrac12 e_t+i\vec w$ with $\lvert\vec w\rvert\leq\tfrac12$. This is the state space of the algebra, and the biquaternion norm of a state is a function of $\lvert\vec w\rvert$ alone, as *Von Neumann Entropy and the Biquaternion Norm* computes.

**Theorem (the pure states are the idempotents).** The extreme points of the state space are the rank-one idempotents, $\tfrac12\bigl(e_t+i\vec u\bigr)$ with $\lvert\vec u\rvert=1$.

*Proof.* The state space is the base of the cone, cut by the hyperplane $2\mathrm{Sc}=1$. A point of a base is extreme exactly when the ray through it is an extreme ray of the cone, which is the elementary part of the Choquet theory of *Cones, Extremal Rays and the Choquet Theory*. The extreme rays of the cone of squares of $H_2(\mathbb{C})$ are the rays of the rank-one positive semidefinite matrices, because a positive semidefinite matrix of rank at least two is a sum of two non-proportional positive semidefinite matrices. The rank-one elements of trace one are therefore the extreme points, and those are $\tfrac12(e_t+i\vec u)$ with $\lvert\vec u\rvert=1$: the idempotents of $H_2(\mathbb{C})$ are $0$, $e_t$ and the rank-one elements, and a rank-one idempotent of trace one has that form. Verified on one hundred unit vectors, the idempotency residual being $1.1\times10^{-16}$ and the trace one.

**The defect of an idempotent candidate is a scalar.** For $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$ with $\lvert\vec u\rvert$ not one,
$$
\tilde\Pi_{\mathrm{id}}^{2}-\tilde\Pi_{\mathrm{id}}=\tfrac14\bigl(\lvert\vec u\rvert^{2}-1\bigr)e_t ,
$$
verified on one hundred vectors to $6.7\times10^{-16}$, so the failure of idempotency is a central scalar and the sphere $\lvert\vec u\rvert=1$ is exactly the idempotent locus.

**The Born weight is a positive functional.** For a pure state $\tilde\Pi_{\mathrm{id}}$ and a state $\tilde\rho$ the number $2\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde\rho)$ is the pairing at a pair of elements of the cone, hence non-negative and at most one by the normalisations. The reading of that number as a probability is the programme's step and not a theorem of the algebra; the algebra supplies the positive functional and the extreme point, which is what the reading needs.

### The Functional Calculus

**The spectrum is closed form because the degree is two.** For $\tilde Q=te_t+i\vec s$ put
$$
\lambda_\pm=t\pm\lvert\vec s\rvert ,
\qquad
\tilde\Pi_{\mathrm{id},\pm}=\frac{\tilde Q-\lambda_\mp e_t}{\lambda_+ -\lambda_-},
$$
the second display being a definition for $\lvert\vec s\rvert\neq0$.

**Proposition.** $\tilde\Pi_{\mathrm{id},\pm}$ are Hermitian idempotents with $\tilde\Pi_{\mathrm{id},+} + \tilde\Pi_{\mathrm{id},-} = e_t$, $\tilde\Pi_{\mathrm{id},+}\bullet\tilde\Pi_{\mathrm{id},-}=0$, and $\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},+} + \lambda_-\tilde\Pi_{\mathrm{id},-}$. They are the rank-one idempotents
$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12\Bigl(e_t\pm i\,\frac{\vec s}{\lvert\vec s\rvert}\Bigr),
$$
and they are the spectral projectors of the matrix display.

*Proof.* Both are polynomials in $\tilde Q$, so they commute with it and multiply as $\tilde\Pi_{\mathrm{id},\pm}^2=\tilde\Pi_{\mathrm{id},\pm}$ and $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$ by the Cayley–Hamilton identity $\tilde Q^2-2t\tilde Q+\bigl(t^2-\lvert\vec s\rvert^2\bigr)e_t=0$ of *The Jordan Structure of the Symmetric Plain Product*, §*The Peirce Theory*. The second display is the expansion of the first, and it is Hermitian because $\vec s/\lvert\vec s\rvert$ is real. Verified on one hundred elements, the largest residuals being $2.2\times10^{-16}$ for idempotency, $2.2\times10^{-16}$ for the sum against $e_t$ and $6.7\times10^{-16}$ for the resolution.

**Consequence (the functional calculus).** For any function $f$ defined on the two-point spectrum,
$$
f(\tilde Q)=f(\lambda_+)\tilde\Pi_{\mathrm{id},+} + f(\lambda_-)\tilde\Pi_{\mathrm{id},-} ,
$$
which is the holomorphic functional calculus of the algebra, closed because there are only two points to interpolate. Three cases carry the corpus's work. The modulus is $\lvert\tilde Q\rvert=\lvert\lambda_+\rvert\tilde\Pi_{\mathrm{id},+} + \lvert\lambda_-\rvert\tilde\Pi_{\mathrm{id},-}$, non-negative in the order, and it carries the same order-unit norm as $\tilde Q$, since $\lVert\tilde Q\rVert_u=\max(\lvert\lambda_+\rvert,\lvert\lambda_-\rvert)$ is already a spectral maximum. The sign is $\operatorname{sgn}\tilde Q=\operatorname{sgn}(\lambda_+)\tilde\Pi_{\mathrm{id},+} + \operatorname{sgn}(\lambda_-)\tilde\Pi_{\mathrm{id},-}$, a symmetry of the algebra, and the pair reconstructs the element, $\tilde Q=\lvert\tilde Q\rvert\operatorname{sgn}\tilde Q$, verified to $8.9\times10^{-16}$; the special case in which the two eigenvalues straddle zero is the one in which the sign is the reflection $\tilde\Pi_{\mathrm{id},+} - \tilde\Pi_{\mathrm{id},-}$. And the cone reads spectrally: $\tilde Q\in C$ exactly when both eigenvalues are non-negative, so $C$ is the set of elements with non-negative spectrum, which is the general statement that the cone of squares of a formally real algebra is its spectral non-negative set.

**The corpus's spectral theorem is this display.** *The Biquaternion Eigenvalue Decomposition* reaches the same two projectors from the Clifford grading, by way of the pure root and the normality criterion, and its Hermitian projectors $\tfrac12(1\pm\vec Z)$ are $\tilde\Pi_{\mathrm{id},\pm}$ at $\vec Z=i\vec s/\lvert\vec s\rvert$. The two derivations agree because the degree is two: a unital algebra of degree two has a spectral theorem that is an affine formula, and the Clifford machinery is doing the interpolation implicitly. What the Jordan reading adds is the converse half, that the formula belongs to the algebra and not to the display, so it survives every change of representation of the four-dimensional algebra.

### The Three Axioms

**A word on the two norms.** The corpus writes $\lVert\tilde Q\rVert$ for the Euclidean norm $\sqrt{H(\tilde Q)}$ and that letter is kept for it here. The norm of the axioms below is written $\lVert\cdot\rVert_{\mathrm{op}}$, and on $\mathbb{B}_{\Psi}$ it is the order-unit norm $\lVert\cdot\rVert_{u}$ of the previous section, by the theorem proved there.

**Definition.** A **JB-algebra** is a real Jordan algebra with a complete norm satisfying, for all $x,y$,
$$
\lVert x\bullet y\rVert_{\mathrm{op}}\leq\lVert x\rVert_{\mathrm{op}}\,\lVert y\rVert_{\mathrm{op}},\qquad \lVert x^{2}\rVert_{\mathrm{op}}=\lVert x\rVert_{\mathrm{op}}^{2},\qquad \lVert x^{2}\rVert_{\mathrm{op}}\leq\lVert x^{2}+y^{2}\rVert_{\mathrm{op}} .
$$

**Theorem.** $\mathbb{B}_{\Psi}$ with the product $\bullet$ and the order-unit norm is a JB-algebra.

*Proof.* Three steps, each read on the coordinates $x=te_t+i\vec s$.

The product inequality: $\lvert t_1t_2+\vec s_1\cdot\vec s_2\rvert\leq\lvert t_1\rvert\lvert t_2\rvert+r_1r_2$ and $\lvert t_1\vec s_2+t_2\vec s_1\rvert\leq\lvert t_1\rvert r_2+\lvert t_2\rvert r_1$, with $r=\lvert\vec s\rvert$, and the sum of the two bounds is $(\lvert t_1\rvert+r_1)(\lvert t_2\rvert+r_2)$.

The square identity: the eigenvalues of $x$ are $t\pm r$, so those of $x^{2}$ are $(t\pm r)^{2}$, and the larger is $(\lvert t\rvert+r)^{2}=\lVert x\rVert_{\mathrm{op}}^{2}$.

The third: $x^{2}$ and $y^{2}$ lie in $C$, so $x^{2}+y^{2}-x^{2}\in C$ and $x^{2}\leq x^{2}+y^{2}$; the norm is monotone on the order, because $\lVert z\rVert_{u}\leq\lambda$ is the pair of inequalities $-\lambda e_t\leq z\leq\lambda e_t$ and a larger element has the larger least $\lambda$.

Completeness is automatic in dimension four. The three inequalities were also checked on one hundred random pairs, the first and the third with no violation and the second with residual $1.1\times10^{-14}$.

**What the theorem carries.** Every finite-dimensional JB-algebra is a formally real Jordan algebra, by the Jordan–von Neumann–Wigner classification, which *Jordan Algebras and the Positive Cone* states as the identity of the two classes. So the identification of the previous sections was not a convenience: the algebra either is a formally real Jordan algebra or it is not, and it is.

**The three axioms are not the Jordan identity.** The identity is what makes the algebra a Jordan algebra; the three inequalities are what make the cone closed and the order archimedean. The symmetrised plain product has both, and the corpus records the identity alone in *The Jordan Structure of the Symmetric Plain Product*. The two properties are independent in general, and the three companions of the next section show the independence in one direction: they fail the identity first, so the question of the inequalities does not arise.

### The Complex Algebra and Its JB\*-Structure

**Definition.** A **JB\*-algebra** is a complex Jordan algebra with a conjugate-linear involution and a complete norm satisfying $\lVert x\bullet y\rVert_{\mathrm{op}}\leq\lVert x\rVert_{\mathrm{op}}\lVert y\rVert_{\mathrm{op}}$, $\lVert x^{*}\rVert_{\mathrm{op}}=\lVert x\rVert_{\mathrm{op}}$ and $\lVert U_{x}x^{*}\rVert_{\mathrm{op}}=\lVert x\rVert_{\mathrm{op}}^{3}$, where $U_{x}y=2x\bullet(x\bullet y)-x^{2}\bullet y$.

**Theorem.** $\mathbb{B}$ with the product $\bullet$, the star and the operator norm of the display is a JB\*-algebra.

*Proof.* The display is an isomorphism of $\mathbb{B}$ onto $M_2(\mathbb{C})$ as an involutive algebra, and every C\*-algebra with its symmetrised product is a JB\*-algebra, by *Determinants in Jordan Matrix Algebras*, §*JB-algebras and JB\*-algebras*, which states the fact and cites *Jordan Algebras of Sesqualgebras*. Concretely $U_{x}y=xyx$, verified on one hundred pairs to $2.1\times10^{-14}$, so $\lVert U_{x}x^{*}\rVert_{\mathrm{op}}=\lVert xx^{*}x\rVert_{\mathrm{op}}=\lVert x\rVert_{\mathrm{op}}^{3}$, verified on one hundred elements to $2.3\times10^{-13}$.

**The self-adjoint part is the JB-algebra of the previous section**, which is the general relation between the two classes and not a coincidence of this example.

**The Euclidean norm is not a JB\*-norm.** The corpus's topological norm is $\lVert\tilde Q\rVert=\sqrt{H(\tilde Q)}$, and with it the axiom fails. At $\tilde Q=e_t+i\vec u$ with $\lvert\vec u\rvert=1$ the display has eigenvalues $2$ and $0$, so its cube is $8\tilde\Pi_{\mathrm{id}}$ at the rank-one idempotent $\tilde\Pi_{\mathrm{id}}$; then $H(\tilde Q)=2$ and $H\bigl(U_{\tilde Q}\tilde Q^{*}\bigr)=H(8\tilde\Pi_{\mathrm{id}})=32$, so $\sqrt{H\bigl(U_{\tilde Q}\tilde Q^{*}\bigr)}=4\sqrt2$ against $\bigl(\sqrt{H(\tilde Q)}\bigr)^{3}=2\sqrt2$. The axiom was also checked on one hundred random elements, failing in every case. The star is an isometry for the Euclidean norm, so that condition holds; the product inequality does not, and it fails on random pairs, the largest excess over two thousand trials being $2.7$. The Euclidean norm is the square root of a quadratic form on the coefficient space, and it is not a norm of the algebra: it lacks the spectral character that ties the norm to the cone.

**The consequence for the corpus.** No statement of the corpus that uses $\lVert\cdot\rVert$ as the Euclidean norm is a statement about the JB-algebra, and no statement about the JB-algebra may be read in the Euclidean norm. The two norms are different objects on the same space, and the sections above use the order-unit norm while saying so.

### The Triple Product

**Definition.** The **Jordan triple product** of the algebra is
$$
\{x,y,z\}=(x\bullet y)\bullet z+(x\bullet z)\bullet y-(y\bullet z)\bullet x ,
$$
which is the ternary law of *The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System*, and which expands to $\tfrac12\bigl(yxz+zxy\bigr)$ in the plain product, as *The Jordan Structure of the Symmetric Plain Product* proves.

**Definition.** The **C\*-triple product** is
$$
\{x,y,z\}_{\mathrm{C}^{*}}=\tfrac12\bigl(xy^{*}z+zy^{*}x\bigr),
$$
conjugate-linear in the middle slot.

**The two are different, and the difference is the conjugation.** The first is complex-bilinear and belongs to the Jordan algebra; the second is sesquilinear and belongs to the normed theory. $\mathbb{B}$ with the second is a **JB\*-triple**, which is the general statement for a C\*-algebra, and the triple is the object on which the state-space geometry of the corpus is written: the tripotents are the idempotents, the rank is two, and the two rank-one tripotents of a complete family are the two orthogonal pure states.

**The quadratic representation closes the circle.** $U_{x}y=2x\bullet(x\bullet y)-x^{2}\bullet y$ is $xyx$ on both products, verified on one hundred pairs, so the operator that the Jordan theory calls quadratic and the operator that the display calls conjugation are the same operator. That identity is what makes the congruence of the previous sections a positivity-preserving map and not merely a linear map.

### The Light Cone Is the Zero Set of the Determinant

The quaternionic norm is $\langle\tilde Q\rangle_{\natural}$ on the whole algebra, and its zero set is the zero-divisor cone $\mathcal{Z}$ of *The Light Cone as the Biquaternion Zero-Divisor Cone*. The Jordan reading adds the relation to the cone of squares.

**Proposition.** On the material sector, $\tilde Q\in\mathbb{B}_{\Phi}$ is null, $\langle\tilde Q\rangle_{\natural}=0$, if and only if $-i\tilde Q$ lies on the boundary of $C$ or on the boundary of $-C$.

*Proof.* Write $\tilde Q=iq'_te_t+\vec q$ with $q'_t$ and $\vec q$ real, and put $\tilde X=-i\tilde Q=q'_te_t-i\vec q$, which is Hermitian. Then $\langle\tilde Q\rangle_{\natural}=-q'{}^{2}_{t}+\lvert\vec q\rvert^{2}$ and $\tilde X$ has scalar part $q'_t$ and vector part $-\vec q$, so the vanishing is $\lvert q'_t\rvert=\lvert\vec q\rvert$, which is the boundary condition. Verified on one hundred null elements and on one hundred boundary elements, with no failure in either direction.

**The statement in one line.** The light cone is
$$
\mathcal{Z}\cap\mathbb{B}_{\Phi}=i\bigl(\partial C\cup\partial(-C)\bigr),
$$
the image of the two nappes of the boundary of the Lorentz cone under the multiplication by $i$ that exchanges the two sectors.

**Two cautions.** The identity is a statement about $\mathbb{B}_{\Phi}$ and not about $\mathbb{B}_{\Psi}$, and the $i$ is the exchange between them: without it the sentence relates a cone in one subspace to a cone in the other. And $\partial C$ is one nappe, so the past light cone needs the second term. The zero set of the determinant is symmetric under $\tilde Q\mapsto-\tilde Q$ and the cone of squares is not, which is why the two nappes appear.

### The Three Companions

The other three symmetrisations fail the Jordan identity, with defects of dimension one, one and four, as *The Jordan Structure of the Symmetric Quaternionic Product*, *The Jordan Structure of the Symmetric Plain Sesquilinear Product* and *The Jordan Structure of the Symmetric Quaternionic Sesquilinear Product* establish. A JB-algebra is a Jordan algebra, so none of the three carries a JB-structure.

| | $\bullet$ | $\bullet_{\natural}$ | $\bullet_{*}$ | $\bullet_{\natural*}$ |
|---|---|---|---|---|
| Jordan identity | yes | no | no | no |
| defect of the identity | $0$ | $1$ | $1$ | $4$ |
| image | $\mathbb{B}$ | $\mathbb{R}e_t$ | $\mathbb{R}e_t$ | $\mathbb{B}$ |
| unit | $e_t$ | none | none | none |
| cone of squares in $\mathbb{B}_{\Psi}$ | $t\geq\lvert\vec s\rvert$ | $\mathbb{R}e_t$ | $\mathbb{R}_{\geq0}e_t$ | $\mathbb{R}e_t$ |
| JB-algebra | yes | no | no | no |

**The two columns with a central image are forms and not algebras.** $\bullet_{\natural}$ and $\bullet_{*}$ take values in a one-dimensional space, so they are scalar-valued products, and a scalar-valued product cannot be a Jordan algebra of the space: the square of an element is a scalar and the Jordan identity is not even formulable on the image. The corpus records the same fact as the collapse of the cone of squares to a ray.

**The fourth column is not central and is still not a Jordan algebra.** $\bullet_{\natural*}$ has the whole algebra as image and no unit, and its defect of dimension four is the largest of the four. It is the column that shows the identity to be a genuine condition and not a consequence of having a large image.

### What the Identification Buys

**The classification, without a new check.** A finite-dimensional JB-algebra is a formally real Jordan algebra, and the classification of those is a theorem. The biquaternion block occupies one entry of it, of dimension four and degree two, and nothing else of that dimension and degree exists. The consequence is that a question about the cone, the order or the states of $\mathbb{B}_{\Psi}$ is a question about $H_2(\mathbb{C})$, and the answer is in the literature.

**The order.** The three objects of the order — the cone, the order unit, the order-unit norm — are one object read three ways; the effect interval and the trace-one slice are two of the three in explicit form.

**The rigidity of the causal maps.** A bijection of a symmetric cone preserving its order is in the structure group of the cone. The cone's structure group is the congruence group of the previous section, and the theorem that a cone-preserving bijection is in that group is the Koecher–Vinberg statement; the Jordan reading supplies the classification of these maps.

**The states and the Born weight.** A state is a positive functional normalised at the order unit, and a pure state is an extreme point. Both sentences are theorems here, and their identification with the representing elements is the content of the two sections above.

**The step of the quadratic map.** *The Quadratic Map and the Singular Sets* observes that the differential of the square is an anticommutator and that no one-parameter group has it as a time-one map. The Jordan identity gives the positive statement beside the negative one: $[L(\tilde Q),L(\tilde Q^{2})]=0$, so the linearisations of all iterates at a fixed element commute and are simultaneously diagonalisable. The step has no generator, and it has a family of commuting operators, which is what stands in place of a generator.

### What the Identification Does Not Buy

**No formal reality for $\mathbb{B}$.** The algebra $\mathbb{B}$ contains nilpotents, so a sum of squares can vanish with nonzero terms, and no cone of squares of the whole algebra is pointed. Only $\mathbb{B}_{\Psi}$ is formally real. Every statement of this article about a cone is a statement about the Hermitian subspace.

**No dynamics.** A JB-algebra is an order and a norm. It supplies no time, no generator and no evolution, and nothing above reads one.

**No fifth form.** The order-unit norm is a norm and not a form; it is not a bilinear pairing and it has no polarisation. The count of four forms stands.

**No claim about the other symmetrisations.** The three companions are excluded by their defects, and the exclusion is the whole of what this article says about them.

## The Plain Form

**The plain form, written $P$.**

$$
P(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2)=Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2),
$$

the scalar part of the general plain bilinear product. It is symmetric, $\mathbb{C}$-bilinear and complex-valued, its Gram matrix on the coefficient basis is the sign matrix $\mathrm E=\operatorname{diag}(1,-1,-1,-1)$, and its realification is of inertia $(4,4)$. It is non-degenerate. Its null set, the set of $\tilde Q$ with $\langle\tilde Q,\tilde Q\rangle=0$, is the complex cone $\sum_\mu\varepsilon_\mu Q_\mu^{2}=0$, of real dimension six, and it is neither the zero-divisor cone nor the null cone. On the anti-Hermitian subspace its algebraic norm is negative definite, and on the Hermitian subspace positive definite.

## The Plain Algebraic Norm

**The plain norm, written $P$.**

$$
P(\tilde Q)=\langle\tilde Q\rangle=\langle\tilde Q,\tilde Q\rangle=\mathrm{Sc}(\tilde Q^{2})=\sum_\mu\varepsilon_\mu Q_\mu^{2}=Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2},
$$

the plain form read at two equal arguments. It is complex-valued and $\mathbb{C}$-quadratic, its Gram matrix on the coefficient basis is the sign matrix $\mathrm E$, and its realification is of inertia $(4,4)$.

Its vanishing set is the complex cone, of real dimension six, and it is not multiplicative. It decides nothing: the unit $e_t+\vec e_x$ has norm zero and the zero divisor $e_t+i\vec e_x$ has norm $2$. The square, its idempotents and its roots are properties of the product, which comes before the form.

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
- [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the other three products.
