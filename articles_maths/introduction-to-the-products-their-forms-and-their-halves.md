# __Introduction to the Products, Their Forms and Their Halves__

## Introduction

The complex four-dimensional space of *The Complex Four-Dimensional Space* carries the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and the scalar–vector split $\tilde Q=Q_t e_t+\vec Q$. A **product** on the space is a map $\mathrm{Product}:\mathbb{B}\times\mathbb{B}\to\mathbb{B}$. The four products of this section answer the four choices of conjugation in the two slots. This article writes none of them. It treats their common frame: the decomposition of a product into a scalar part and a vector part, the form that the scalar part defines, and the symmetric and antisymmetric halves that the exchange of the arguments produces.

**The results.** Every product splits as
$$
\mathrm{Product}(\tilde Q_1,\tilde Q_2)=\mathrm{Form}(\tilde Q_1,\tilde Q_2)\,e_t+\mathrm{Vect}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr),
$$
where the form is the scalar part, $\mathrm{Form}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr)$, and the second term lies in the vector subspace. The exchange of the arguments, composed with the coefficientwise conjugation of the value in the sesquilinear case, keeps the class of the product and is an involution. Its two projections give a symmetric half and an antisymmetric half that add back to the product, and the split is unique.

**Where the pieces are owned.** The general theory of the halves is *The Symmetric and Antisymmetric Parts of an Algebra Product* and *The Symmetric and Antisymmetric Parts of a Sesqualgebra Product*; the longer sesquilinear development is *The Conjugate-Symmetric and Anti-Conjugate-Symmetric Parts of a Sesquilinear Product*. The forms of the four products are *Comparison of the Four Products, Their Forms and Their Halves*, and the names and letters are fixed in *Product and Form Conventions*.

## The General Product

### The Space and the Scalar–Vector Split

**The element.** An element is $\tilde Q=Q_t e_t+\vec Q$ with $Q_t\in\mathbb{C}$ and $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, as in *The Complex Four-Dimensional Space*. The scalar line $\mathbb{C}e_t$ and the vector subspace $\mathbb{B}_V=\{Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}$ meet in $0$ and sum to the space:
$$
\mathbb{B}=\mathbb{C}e_t\oplus\mathbb{B}_V .
$$

**The scalar part and the vector part.** The **scalar part** $\mathrm{Sc}$ returns the coefficient of $e_t$, and the **vector part** $\mathrm{Vect}$ returns the remainder. Explicitly, when $\tilde Q=\lambda e_t+\vec v$,
$$
\mathrm{Sc}(\tilde Q)=\lambda,\qquad \mathrm{Vect}(\tilde Q)=\vec v,\qquad \tilde Q=\mathrm{Sc}(\tilde Q)e_t+\mathrm{Vect}(\tilde Q).
$$
Both maps are $\mathbb{C}$-linear, and the split is the one of *The Centre Subspace and the Vector Subspace*.

### The Product and Its Decomposition

**Definition (product).** A **product** on the space is a map $\mathrm{Product}:\mathbb{B}\times\mathbb{B}\to\mathbb{B}$. It is **$\mathbb{C}$-bilinear** when it is $\mathbb{C}$-linear in each argument. It is **sesquilinear** when it is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second. A product need not be associative, commutative or unital.

**The two classes.** The difference between the two classes is the second slot: a scalar pulling out of the second argument pulls out as it stands in the bilinear case and conjugated in the sesquilinear case. Both classes are closed under the exchange and the projections below.

**Proposition (the scalar–vector decomposition).** For every product and all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\mathrm{Product}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr)e_t+\mathrm{Vect}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr).\;}
$$
The decomposition is unique in each value.

*Proof.* The space is the direct sum $\mathbb{C}e_t\oplus\mathbb{B}_V$, so every value has one scalar coordinate and three vector coordinates and splits uniquely into its two components.

### The Form of a Product

**Definition (form).** The **form of the product** is the scalar part of its value,
$$
\mathrm{Form}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr).
$$
It is a map $\mathbb{B}\times\mathbb{B}\to\mathbb{C}$. When the product is named $f$, its form is written $\mathrm{Form}_f$.

**Proposition (the form has the linearity of the product).** If the product is $\mathbb{C}$-bilinear, its form is $\mathbb{C}$-bilinear. If the product is sesquilinear, its form is sesquilinear.

*Proof.* The scalar part $\mathrm{Sc}$ is $\mathbb{C}$-linear, and the composition of a linear map with a bilinear or sesquilinear map has the same linearity in each slot. A scalar $\lambda$ pulls out of the second slot as $\lambda$ in the bilinear case and as $\overline{\lambda}$ in the sesquilinear case.

**The scalar part is the form times the identity.** By definition,
$$
\mathrm{Sc}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr)e_t=\mathrm{Form}(\tilde Q_1,\tilde Q_2)\,e_t,
$$
and the product reads
$$
\mathrm{Product}(\tilde Q_1,\tilde Q_2)=\mathrm{Form}(\tilde Q_1,\tilde Q_2)\,e_t+\mathrm{Vect}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr).
$$

**The form is not the product.** The form records one complex number for each pair and the vector part records three. A bilinear product on the space has $4\cdot4\cdot4=64$ complex structure constants, the form uses $4\cdot4=16$ of them, and the vector part uses the remaining $48$. A sesquilinear product has the same counts, since the conjugation in the second slot fixes the dependence on the second argument. The form alone therefore does not determine the product.

**The symmetry of the form.** In the bilinear case the form has two orders, $\mathrm{Form}(\tilde Q_1,\tilde Q_2)$ and $\mathrm{Form}(\tilde Q_2,\tilde Q_1)$; it is symmetric when the two agree and antisymmetric when they differ by a sign. In the sesquilinear case the form is compared through the coefficientwise conjugation: it is conjugate-symmetric when $\mathrm{Form}(\tilde Q_1,\tilde Q_2)=\overline{\mathrm{Form}(\tilde Q_2,\tilde Q_1)}$ and anti-conjugate-symmetric when the two are opposite. The four forms of the section are symmetric or conjugate-symmetric; they are the subject of *Comparison of the Four Products, Their Forms and Their Halves*.

### The Vector Part

**Definition (vector part of a product).** The **vector part of the product** is the value with its scalar coordinate removed,
$$
\mathrm{Vect}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr)=\mathrm{Product}(\tilde Q_1,\tilde Q_2)-\mathrm{Form}(\tilde Q_1,\tilde Q_2)\,e_t .
$$
It is a map $\mathbb{B}\times\mathbb{B}\to\mathbb{B}_V$ of the same linearity class as the product.

**The product is its form and its vector part.** The two displays together reconstruct the product:
$$
\mathrm{Product}(\tilde Q_1,\tilde Q_2)=\mathrm{Form}(\tilde Q_1,\tilde Q_2)\,e_t+\mathrm{Vect}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr).
$$
The scalar part carries the form, and the vector part carries the three vector coordinates. The four product articles write the vector part of each product in coordinates.

## The Exchange and the Two Halves

### The Exchange

**Definition (the exchange).** Let $f$ be a product. Its **exchange** is
$$
\rho(f)(\tilde Q_1,\tilde Q_2)=f(\tilde Q_2,\tilde Q_1)
$$
in the bilinear case, and
$$
\rho(f)(\tilde Q_1,\tilde Q_2)=\overline{f(\tilde Q_2,\tilde Q_1)}
$$
in the sesquilinear case, where the bar is the coefficientwise conjugation of the value.

**The sesquilinear exchange keeps the class.** The bare interchange of the arguments carries a sesquilinear product to a product conjugate-linear in the first slot and linear in the second, of the opposite parity. The conjugation of the value returns the parity, so the exchange is well defined on the class.

**Proposition.** The exchange is additive and involutive, $\rho(f+g)=\rho(f)+\rho(g)$ and $\rho(\rho(f))=f$, and it keeps the class of the product. In the sesquilinear case, with the coefficientwise conjugation,
$$
\rho(f)(\lambda\tilde Q_1,\tilde Q_2)=\lambda\,\rho(f)(\tilde Q_1,\tilde Q_2),\qquad
\rho(f)(\tilde Q_1,\lambda\tilde Q_2)=\overline{\lambda}\,\rho(f)(\tilde Q_1,\tilde Q_2).
$$

*Proof.* In the bilinear case both statements are immediate. In the sesquilinear case,
$$
\rho(f)(\lambda\tilde Q_1,\tilde Q_2)=\overline{f(\tilde Q_2,\lambda\tilde Q_1)}=\overline{\overline{\lambda}\,f(\tilde Q_2,\tilde Q_1)}=\lambda\,\rho(f)(\tilde Q_1,\tilde Q_2),
$$
and
$$
\rho(f)(\tilde Q_1,\lambda\tilde Q_2)=\overline{f(\lambda\tilde Q_2,\tilde Q_1)}=\overline{\lambda\,f(\tilde Q_2,\tilde Q_1)}=\overline{\lambda}\,\rho(f)(\tilde Q_1,\tilde Q_2);
$$
the involution is $\rho(\rho(f))(\tilde Q_1,\tilde Q_2)=\overline{\overline{f(\tilde Q_1,\tilde Q_2)}}=f(\tilde Q_1,\tilde Q_2)$.

**The general sesqualgebra.** Over a ring with an involution the coefficientwise conjugation is replaced by a compatible involution $c$ of the module, and the exchange is $f^{c}(\tilde Q_1,\tilde Q_2)=c\bigl(f(\tilde Q_2,\tilde Q_1)\bigr)$. The compatibility and the two parity classes are *The Symmetric and Antisymmetric Parts of a Sesqualgebra Product*.

### The Two Projections

**Definition (the two halves).** For a product $f$ of the class put
$$
f^{\mathrm s}=\tfrac12\bigl(f+\rho(f)\bigr),\qquad f^{\mathrm a}=\tfrac12\bigl(f-\rho(f)\bigr).
$$
The product $f^{\mathrm s}$ is the **symmetric part** or **symmetric half** of $f$, and $f^{\mathrm a}$ is the **antisymmetric part** or **antisymmetric half**. In the sesquilinear case the longer names are **conjugate-symmetric** and **anti-conjugate-symmetric**.

**Proposition (the reconstruction).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;f=f^{\mathrm s}+f^{\mathrm a},\qquad \rho(f^{\mathrm s})=f^{\mathrm s},\qquad \rho(f^{\mathrm a})=-f^{\mathrm a}.\;}
$$
Both halves are products of the same class as $f$.

*Proof.* The sum of the definitions is $f$. The two relations are $\rho(f^{\mathrm s})=\tfrac12(\rho f+f)=f^{\mathrm s}$ and $\rho(f^{\mathrm a})=\tfrac12(\rho f-f)=-f^{\mathrm a}$. Addition and scalar multiplication keep the class, and $\tfrac12\in\mathbb{C}$.

**Theorem (uniqueness of the split).** If $f=g+h$ with $\rho(g)=g$ and $\rho(h)=-h$, then $g=f^{\mathrm s}$ and $h=f^{\mathrm a}$.

*Proof.* Apply $\rho$ to the sum: $\rho(f)=g-h$. Adding the two displays gives $2g=f+\rho(f)$ and subtracting them gives $2h=f-\rho(f)$; the two quotients by $2$ are the halves.

### What the Two Halves Are

**The symmetric half.** It is fixed by the exchange:
$$
f^{\mathrm s}(\tilde Q_1,\tilde Q_2)=f^{\mathrm s}(\tilde Q_2,\tilde Q_1)
$$
in the bilinear case, and
$$
f^{\mathrm s}(\tilde Q_1,\tilde Q_2)=\overline{f^{\mathrm s}(\tilde Q_2,\tilde Q_1)}
$$
in the sesquilinear case. The first is a commutative product and the second a conjugate-commutative one. The antisymmetric half is negated by the exchange:
$$
f^{\mathrm a}(\tilde Q_1,\tilde Q_2)=-f^{\mathrm a}(\tilde Q_2,\tilde Q_1),\qquad
f^{\mathrm a}(\tilde Q_1,\tilde Q_2)=-\overline{f^{\mathrm a}(\tilde Q_2,\tilde Q_1)} .
$$

**The diagonal.** For a bilinear product the antisymmetric half vanishes at equal arguments, $f^{\mathrm a}(\tilde Q,\tilde Q)=0$, and the symmetric half reproduces the square, $f^{\mathrm s}(\tilde Q,\tilde Q)=f(\tilde Q,\tilde Q)$. For a sesquilinear product,
$$
f^{\mathrm s}(\tilde Q,\tilde Q)=\tfrac12\bigl(f(\tilde Q,\tilde Q)+\overline{f(\tilde Q,\tilde Q)}\bigr),\qquad
f^{\mathrm a}(\tilde Q,\tilde Q)=\tfrac12\bigl(f(\tilde Q,\tilde Q)-\overline{f(\tilde Q,\tilde Q)}\bigr);
$$
the second need not vanish, and the two parts are the parts of the value fixed and negated by the coefficientwise conjugation.

**The extreme cases.** A bilinear product is commutative exactly when $f^{\mathrm a}=0$ and anticommutative exactly when $f^{\mathrm s}=0$. In the sesquilinear case the antisymmetric half vanishes exactly when the product is fixed by the exchange and the symmetric half exactly when it is negated.

**The names refer to the exchange alone.** The symmetric half is the part fixed by the exchange and the antisymmetric half the part negated; nothing about the Jordan identity or the Jacobi identity is built into the names. Those identities are further conditions on a product. The symmetric half of an associative product is a Jordan product, and the antisymmetric half of an associative product is a Lie bracket; outside the associative case either can fail. The two identities and their criteria are *The Symmetric and Antisymmetric Parts of an Algebra Product* and *The Symmetric and Antisymmetric Parts of a Sesqualgebra Product*; the definitions of the two algebras and the reading of the identities on the four products are [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html).

### The Form and the Two Halves

**The form splits with the product.** Let $\mathrm{Form}_{f^{\mathrm s}}$ and $\mathrm{Form}_{f^{\mathrm a}}$ be the forms of the two halves. In the bilinear case,
$$
\mathrm{Form}_{f^{\mathrm s}}(\tilde Q_1,\tilde Q_2)=\tfrac12\bigl(\mathrm{Form}_f(\tilde Q_1,\tilde Q_2)+\mathrm{Form}_f(\tilde Q_2,\tilde Q_1)\bigr),
$$
$$
\mathrm{Form}_{f^{\mathrm a}}(\tilde Q_1,\tilde Q_2)=\tfrac12\bigl(\mathrm{Form}_f(\tilde Q_1,\tilde Q_2)-\mathrm{Form}_f(\tilde Q_2,\tilde Q_1)\bigr).
$$
In the sesquilinear case the same formulas hold with $\overline{\mathrm{Form}_f(\tilde Q_2,\tilde Q_1)}$ in the second place.

*Proof.* Apply the $\mathbb{C}$-linear map $\mathrm{Sc}$ to the definitions of $f^{\mathrm s}$ and $f^{\mathrm a}$ and use $\mathrm{Sc}\bigl(\overline{X}\bigr)=\overline{\mathrm{Sc}(X)}$ in the sesquilinear case.

**Consequence.** If the form is fixed by the exchange, the antisymmetric half has zero form, $\mathrm{Form}_{f^{\mathrm a}}=0$, and the symmetric half carries the whole form. The scalar part of a product therefore splits in the same two projections as the product.

## The Four Products of This Section

**The slots.** The four products of the section answer the four choices of conjugation in the two slots. The first slot carries the identity or the quaternionic conjugation ${}^{\natural}$, and the second carries the identity or the Hermitian conjugation ${}^{*}$; the two conjugations are two of *The Four Conjugations*. None of the four coordinate rules is written here. The four product articles write them, with their sixteen-entry tables and their scalar–vector displays.

**What each one carries.** Each of the four products is bilinear or sesquilinear, so §*The Form of a Product* gives its form and §*The Exchange and the Two Halves* gives its two halves. The four forms and their comparison are *Comparison of the Four Products, Their Forms and Their Halves*. The names and the letters of the products and the forms are *Product and Form Conventions*.

## Summary

The complex four-dimensional space splits into the scalar line and the vector subspace, $\mathbb{B}=\mathbb{C}e_t\oplus\mathbb{B}_V$. Every product therefore splits its value into a scalar part and a vector part,
$$
\mathrm{Product}(\tilde Q_1,\tilde Q_2)=\mathrm{Form}(\tilde Q_1,\tilde Q_2)e_t+\mathrm{Vect}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr),
$$
where the form $\mathrm{Form}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}\bigl(\mathrm{Product}(\tilde Q_1,\tilde Q_2)\bigr)$ is the scalar part and inherits the linearity of the product. The form carries $16$ of the $64$ complex structure constants of a product and the vector part the other $48$; the form alone does not determine the product.

The exchange $\rho(f)(\tilde Q_1,\tilde Q_2)=f(\tilde Q_2,\tilde Q_1)$ in the bilinear case and $\overline{f(\tilde Q_2,\tilde Q_1)}$ in the sesquilinear case keeps the class and is an involution. Its two projections $f^{\mathrm s}=\tfrac12(f+\rho f)$ and $f^{\mathrm a}=\tfrac12(f-\rho f)$ are the symmetric and antisymmetric halves. They satisfy $f=f^{\mathrm s}+f^{\mathrm a}$, the split is unique, the symmetric half is fixed by the exchange and the antisymmetric half is negated. For a bilinear product the antisymmetric half vanishes on the diagonal; for a sesquilinear product its diagonal is the part of the value negated by the coefficientwise conjugation. The form splits along with the product, and a form fixed by the exchange has a scalar-free antisymmetric half. The four products of the section are the four choices of conjugation in the two slots.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$, $\mathbb{B}_V$ | the complex four-dimensional space; its vector subspace of the three vector units |
| $\mathrm{Sc}$, $\mathrm{Vect}$ | the scalar part, the coefficient of $e_t$; the vector part, the remaining three coordinates |
| $\mathrm{Product}(\tilde Q_1,\tilde Q_2)$ | a product on the space, bilinear or sesquilinear |
| $\mathrm{Form}(\tilde Q_1,\tilde Q_2)$ | the form of the product, its scalar part |
| $\rho(f)$ | the exchange: the interchange of the arguments, with the coefficientwise conjugation of the value in the sesquilinear case |
| $f^{\mathrm s}$, $f^{\mathrm a}$ | the symmetric and antisymmetric halves, $\tfrac12(f+\rho f)$ and $\tfrac12(f-\rho f)$ |

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the basis, the coordinates and the scalar–vector split.
- [The Four Conjugations](the-four-conjugations.html), for ${}^{\natural}$, ${}^{*}$ and the other two.
- [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html), for the bilinear exchange, the halves and their identities.
- [The Symmetric and Antisymmetric Parts of a Sesqualgebra Product](the-symmetric-and-antisymmetric-parts-of-a-sesqualgebra-product.html), for the sesquilinear exchange and its adaptation.
- [The Conjugate-Symmetric and Anti-Conjugate-Symmetric Parts of a Sesquilinear Product](the-conjugate-symmetric-and-anti-conjugate-symmetric-parts-of-a-sesquilinear-product.html), for the long sesquilinear development.
- [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html), for the definitions of the two algebras and the reading of the two identities on the four products.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), for the four forms.
- [Product and Form Conventions](product-and-form-conventions.html), for the names and the letters of the products and the forms.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the four products of this section.
