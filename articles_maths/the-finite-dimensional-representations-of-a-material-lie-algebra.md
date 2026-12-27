# __The Finite-Dimensional Representations of a Material Lie Algebra__

## Introduction

**The finite-dimensional complex representations of the material Lie algebra $\mathfrak u(2)$ are labelled by a spin $j\in\tfrac12\mathbb Z_{\ge0}$ and a central charge $q$; the spin is the highest weight of the derived algebra $\mathfrak su(2)$, the charge is the eigenvalue of the centre, and the two labels are independent for the Lie algebra and locked by the parity condition $q\equiv2j\pmod 2$ for the group $U(2)$.** The tensor product adds the central charges and decomposes the spins by the Clebsch–Gordan rule; branching to the two summands of $\mathfrak u(2)=\mathfrak su(2)\oplus\mathfrak u(1)$ sends $(j,q)$ to the spin-$j$ module with multiplicity one for $\mathfrak su(2)$ and to the scalar charge $q$ with multiplicity $2j+1$ for $\mathfrak u(1)$. The real, complex and quaternionic types are read from the duality $(j,q)^{*}=(j,-q)$ together with the Frobenius–Schur sign of the spin-$j$ representation of $\mathfrak{su}(2)$.

The general highest-weight theory is [Representations of Lie Algebras](representations-of-lie-algebras.html); the algebra is [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html) and [The Material Lie Algebras of the Classical Associative Algebras](the-material-lie-algebras-of-the-classical-associative-algebras.html); the Cartan data are [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html); the Casimir eigenvalue is [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html); the physics reading is [Representation Is a Function of Spin](../articles_physics/representation-is-a-function-of-spin.html) and [The Electroweak Pair in the Biquaternion Framework: The Quotient and the Parity Lock](../articles_physics/the-electroweak-pair-in-the-biquaternion-framework-the-quotient-and-the-parity-lock.html).

**Conventions.** A **representation** of a real Lie algebra $\mathfrak g$ is a Lie algebra homomorphism $\rho:\mathfrak g\to\mathfrak{gl}(V)$ with $V$ a complex vector space; a representation is **unitary** when $V$ carries a Hermitian inner product with $\rho(x)$ skew-Hermitian for every $x\in\mathfrak g$, equivalently $-\rho(x)$ Hermitian for the real directions. The material algebra is $\mathfrak g^{-}=\mathfrak u(2)=\mathbb R(ie_t)\oplus\mathfrak{su}(2)$, and the central generator $ie_t$ acts on an irreducible representation by a scalar written $iq$ in the unitary case (the **central charge**) and by a complex scalar $\lambda$ in the general complex-linear case. The group $U(2)$ is the quotient $(U(1)\times SU(2))/\{\pm(1,I)\}$; its simply connected cover for the Lie algebra is $\mathbb R\times SU(2)$. The biquaternion notation is $\mathbb B_{\Phi}\cong\mathfrak u(2)$ with $ie_t$ the central direction and $e_z$ the Cartan direction of $\mathfrak{su}(2)$.

## The Labels

**Theorem (the classification).** Let $V$ be a finite-dimensional irreducible complex representation of the real Lie algebra $\mathfrak u(2)=\mathfrak u(1)\oplus\mathfrak{su}(2)$. Then there are a spin $j\in\tfrac12\mathbb Z_{\ge0}$ and a complex scalar $\lambda\in\mathbb C$ such that
$$
V\cong V_{j}\otimes\mathbb C_{\lambda},
$$
where $V_j$ is the irreducible spin-$j$ representation of $\mathfrak{su}(2)$ of dimension $2j+1$ and $\mathbb C_{\lambda}$ is the one-dimensional representation of the centre on which $ie_t$ acts by $\lambda$. The representation is unitary exactly when $\lambda=iq$ with $q\in\mathbb R$. As a representation of the group $U(2)$ (or of the simply connected cover $\mathbb R\times SU(2)$ with the integrality of the abelian factor), the label $q$ is real in the cover and integer in $U(2)$, with the parity condition
$$
q\equiv2j\pmod2.
$$

*Proof.* The derived algebra $\mathfrak s=[\mathfrak g^{-},\mathfrak g^{-}]=\mathfrak{su}(2)$ is simple, so any irreducible module restricts to a sum of copies of one irreducible $\mathfrak{su}(2)$-module $V_j$ by complete reducibility and Schur's lemma; the centre acts by a scalar by Schur's lemma and commutes with $\mathfrak s$, so it acts by the same scalar on every copy. Hence $V\cong V_j\otimes\mathbb C_{\lambda}$. Unitarity forces $\lambda$ to be purely imaginary and $V_j$ unitary. For the group statement, a character of $U(1)$ has integer charge $q$ (the parameter $\theta\mapsto e^{iq\theta}$ is single-valued on $\mathbb R/2\pi\mathbb Z$), the spin-$j$ representation of $SU(2)$ has central character $(-1)^{2j}$ on $-I$, and the kernel element $(-1,-I)$ of $U(1)\times SU(2)\to U(2)$ acts by $(-1)^{q}(-1)^{2j}$; the character descends to $U(2)$ exactly when this is $1$, that is $q\equiv2j\pmod2$.

**Corollary (highest weights of $U(2)$).** The irreducible representations of $U(2)$ are labelled by pairs $(a,b)$ of integers with $a\ge b$, by
$$
j=\frac{a-b}{2},\qquad q=a+b,\qquad \dim V_{(a,b)}=a-b+1.
$$
The pair $(a,b)$ is the dominant weight of the diagonal torus: its character is the Schur polynomial $s_{(a,b)}$, which equals the character formula of the next section at $\theta=(\alpha+\beta)/2$ and $\theta_{\mathrm{rot}}=(\alpha-\beta)/2$.

*Proof.* The integer pair $(a,b)$ with $a\ge b$ is the standard parametrisation of the dominant weights of $U(2)$; the spin is $(a-b)/2$, the central charge is $a+b$, and the dimension is $a-b+1$ by the Weyl dimension formula. The parity condition $q\equiv2j\pmod2$ holds automatically because $q=a+b$ and $2j=a-b$ differ by $2b$.

**Remark (the labels of the physics articles).** The physics literature uses the spin $j$ and the hypercharge or electric charge instead of $q$; the two are related by rescaling the central generator. The label $q$ used here is the eigenvalue of $ie_t=iI$, so that the defining representation has $(j,q)=(\tfrac12,1)$, and the parity condition $q\equiv2j\pmod2$ is the parity lock of [The Electroweak Pair in the Biquaternion Framework: The Quotient and the Parity Lock](../articles_physics/the-electroweak-pair-in-the-biquaternion-framework-the-quotient-and-the-parity-lock.html). The physics statement that $\mathrm{U}(2)$ is a quotient of $\mathrm{SU}(2)\times\mathrm{U}(1)$ by $\mathbb Z_2$, and that the quotient produces the parity lock, is the group statement above; the Lie algebra $\mathfrak u(2)$ alone carries no parity lock.

**The Lie algebra without the quotient.** For the real Lie algebra $\mathfrak u(2)$ and its simply connected cover $\mathbb R\times SU(2)$ the spin $j$ and the charge $\lambda$ are independent: any $\lambda\in\mathbb C$ (any $q\in\mathbb R$ in the unitary case) is allowed with any $j$. The condition $q\equiv2j\pmod2$ is a condition on the quotient group $U(2)$, not on the Lie algebra. In particular the half-integer spin representations of $\mathfrak{su}(2)$ are representations of the Lie algebra and of the cover; they extend to a representation of $U(2)$ only after tensoring with a half-integer central charge, and the result is a complex-type representation of $U(2)$.

## Characters and Tensor Products

**Theorem (the character).** Let $g\in U(2)$ have eigenvalues $e^{i\alpha}$ and $e^{i\beta}$, and put
$$
\theta=\frac{\alpha+\beta}{2},\qquad \theta_{\mathrm{rot}}=\frac{\alpha-\beta}{2}.
$$
The character of the irreducible representation $(j,q)$ is
$$
\chi_{j,q}(g)=e^{iq\theta}\,\frac{\sin((2j+1)\theta_{\mathrm{rot}})}{\sin\theta_{\mathrm{rot}}},
$$
with value $e^{iq\theta}(2j+1)$ at $\theta_{\mathrm{rot}}=0$.

*Proof.* The representation is the tensor product of the defining representation of the central factor and the spin-$j$ representation of $SU(2)$; the trace is the product of the central character $e^{iq\theta}$ and the Weyl character of $SU(2)$ at $\theta_{\mathrm{rot}}$, which is the displayed quotient. The parity condition makes the product single-valued on the eigenvalues: under $\theta_{\mathrm{rot}}\mapsto\theta_{\mathrm{rot}}+\pi$, which accompanies the shift of one eigenvalue by $2\pi$, the quotient changes by $(-1)^{2j}$ and the central character by $(-1)^{q}$, and the product is invariant because $q+2j$ is even.

**Theorem (the tensor product).** For two irreducible representations of $\mathfrak u(2)$ (or of $U(2)$ when both satisfy the parity condition),
$$
(j_1,q_1)\otimes(j_2,q_2)=\bigoplus_{j=|j_1-j_2|}^{j_1+j_2}(j,\,q_1+q_2),
$$
each summand occurring once, with $j$ running in steps of $1$.

*Proof.* The Clebsch–Gordan decomposition of $V_{j_1}\otimes V_{j_2}$ as a representation of $\mathfrak{su}(2)$ is the direct sum of the $V_j$ with multiplicity one; the central factor acts on the tensor product by the product of the two characters, that is by the charge $q_1+q_2$; the summands are non-isomorphic because they have distinct spins. The parity condition is preserved because $q_1+q_2\equiv2j_1+2j_2\equiv2j\pmod2$ for every $j$ in the range.

**Corollary (adjoint and defining representations).** The defining representation is $(j,q)=(\tfrac12,1)$ of dimension $2$. Its dual is $(\tfrac12,-1)$. The adjoint representation of $\mathfrak u(2)$ is
$$
\mathfrak u(2)\cong(0,0)\oplus(1,0),
$$
of dimension $1+3=4$: the scalar summand is the centre and the spin-one summand is $\mathfrak{su}(2)$.

*Proof.* The defining representation is the matrix action of $\mathfrak u(2)$ on $\mathbb C^2$; the dual acts by $-X^{\mathsf T}$, whose central generator $ie_t=iI$ acts by $-i$, hence charge $-1$. The adjoint representation is the action $x\mapsto\operatorname{ad}_x$ on $\mathfrak g^{-}=\mathfrak u(2)$; the centre acts trivially and the semisimple part acts on itself by its adjoint representation, which is the spin-one irreducible of dimension $3$.

## Branching to the Two Summands

**Proposition (branching).** Let $V_{(j,q)}$ be the irreducible $\mathfrak u(2)$-module with labels $(j,q)$.
- Restricted to $\mathfrak{su}(2)$, $V_{(j,q)}$ is the irreducible $V_j$, with the central factor acting by the scalar $iq$; the isotypic decomposition is $(2j+1)$ copies of the one-dimensional trivial module of $\mathfrak{su}(2)$ when the $\mathfrak{su}(2)$-action is forgotten, and a single copy of $V_j$ when the $\mathfrak{su}(2)$-action is retained.
- Restricted to the centre $\mathfrak u(1)=\mathbb R(ie_t)$, $V_{(j,q)}$ is the direct sum of $2j+1$ copies of the one-dimensional character of charge $q$.
- Restricted to $\mathfrak u(1)\oplus\mathfrak h_{\mathfrak{su}(2)}$ (the Cartan of $\mathfrak u(2)$), there is the weight decomposition by $2j+1$ weights $q$ together with the weights of $V_j$, each of multiplicity one.

*Proof.* The representation is the tensor product $V_j\otimes\mathbb C_q$; restricting a tensor product to one factor gives copies of the other factor. The weight decomposition is the standard weight decomposition of the irreducible $\mathfrak{su}(2)$-module with the central weight $q$ added.

**Remark (branching is not a decomposition into subrepresentations of $U(2)$).** The restriction of the irreducible of $U(2)$ to the subgroup $SU(2)$ is irreducible, but the splitting $\mathfrak u(2)=\mathfrak{su}(2)\oplus\mathfrak u(1)$ is a splitting of the Lie algebra and the restriction of the module to each summand is not a decomposition of the module as a module over the other summand. The two branching statements above are separate restrictions.

## The Real, Complex and Quaternionic Types

**Definition.** Let $V$ be a finite-dimensional irreducible complex representation of a real Lie algebra (or a compact group). The **dual** is the representation $V^{*}$ on the complex conjugate dual space. The representation is of **real type** if it admits a nondegenerate invariant real structure, of **quaternionic type** if it admits a nondegenerate invariant quaternionic structure, and of **complex type** if $V\not\cong V^{*}$. For a compact group the Frobenius–Schur indicator is $1$ (real type), $-1$ (quaternionic type) or $0$ (complex type).

**Theorem (the types of $\mathfrak u(2)$ and $U(2)$).**
1. For the real Lie algebra $\mathfrak u(2)$ with unitary representations labelled by $(j,q)\in\tfrac12\mathbb Z_{\ge0}\times\mathbb R$: the dual is $(j,-q)$; the representation is self-dual exactly when $q=0$; for $q\neq0$ it is of complex type; for $q=0$ it is of real type when $2j$ is even and of quaternionic type when $2j$ is odd.
2. For the group $U(2)$ with labels satisfying $q\equiv2j\pmod2$: the dual is $(j,-q)$; self-duality forces $q=0$ and then $2j$ even, so every self-dual irreducible of $U(2)$ is of real type; the representations with $q\neq0$ are of complex type; no irreducible of $U(2)$ is of quaternionic type.

*Proof.* The dual of the tensor product $V_j\otimes\mathbb C_q$ is $V_j^{*}\otimes\mathbb C_{-q}$; the spin-$j$ representation of $\mathfrak{su}(2)$ is self-dual, and its Frobenius–Schur indicator is $(-1)^{2j}$, real for integer spin and quaternionic for half-integer spin. The indicator is computed on the $(2j)$-th symmetric power of the defining two-dimensional representation, which is of quaternionic type. A complex one-dimensional character of nonzero charge is not isomorphic to its conjugate because the eigenvalues $iq$ and $-iq$ differ; hence complex type for $q\neq0$. For the group $U(2)$ the parity condition gives $q\equiv2j\pmod2$; if $q=0$ then $2j$ is even, so only the real sign occurs; the quaternionic sign $(-1)^{2j}=-1$ would require $2j$ odd and hence $q$ odd, which is not self-dual; hence no quaternionic irreducible of $U(2)$.

**Corollary (the carriers of the physics corpus).** The defining representation $(j,q)=(\tfrac12,1)$ of $U(2)$ is of complex type; it is the spin-half carrier of the fermion row. The adjoint representation $(1,0)$ is of real type and is the vector carrier. The spin-half representation of $\mathfrak{su}(2)$ alone, $(j,q)=(\tfrac12,0)$ of the Lie algebra or of the cover, is of quaternionic type and does not descend to $U(2)$ without the central charge; the physics distinction between the two carriers is the distinction between the complex-type defining representation of $U(2)$ and the quaternionic-type spinor of $\mathfrak{su}(2)$.

## The Casimir Eigenvalue in These Labels

**Proposition.** With the form $B_{H}=-\tfrac12\operatorname{tr}(XY)$ of [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html), the Casimir of $\mathfrak u(2)$ acts on $V_{(j,q)}$ by
$$
-4j(j+1)-q^{2},
$$
and with the form $-\operatorname{tr}(XY)$ by $-2j(j+1)-q^{2}/2$.

*Proof.* This is the computation of [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html), §*The Casimir of $\mathfrak u(2)$*: the semisimple part contributes $-4j(j+1)$ and the centre contributes $-q^{2}$ for $B_{H}$.

**Remark (the sign and the character).** The eigenvalue is independent of the choice of basis and depends on the choice of invariant form; the physical normalisation of the Casimir is a choice of form on $\mathfrak{su}(2)$ and of the central generator. The character and the tensor product do not depend on the choice of form.

## Summary

The finite-dimensional complex irreducible representations of $\mathfrak u(2)$ are $V_{(j,q)}=V_j\otimes\mathbb C_q$ with $j\in\tfrac12\mathbb Z_{\ge0}$, $q\in\mathbb R$ in the unitary case and $q\in\mathbb C$ in the complex-linear case; for the group $U(2)$ the charge is an integer with the parity condition $q\equiv2j\pmod2$, while the Lie algebra has no parity condition. The highest weights of $U(2)$ are the pairs $(a,b)$ with $a\ge b$, with $j=(a-b)/2$, $q=a+b$ and dimension $a-b+1$. The character is $e^{iq\theta}\sin((2j+1)\theta_{\mathrm{rot}})/\sin\theta_{\mathrm{rot}}$; the tensor product is $(j_1,q_1)\otimes(j_2,q_2)=\oplus_{j=|j_1-j_2|}^{j_1+j_2}(j,q_1+q_2)$; the adjoint is $(0,0)\oplus(1,0)$; branching to $\mathfrak{su}(2)$ gives $V_j$ and to $\mathfrak u(1)$ gives $2j+1$ copies of charge $q$. The dual is $(j,-q)$; for $\mathfrak u(2)$ the self-dual representations are real type for integer spin and quaternionic type for half-integer spin, and the nonzero-charge ones are complex type; for $U(2)$ the parity condition removes the quaternionic self-dual case, leaving real type for $q=0$ and complex type for $q\neq0$. The Casimir acts by $-4j(j+1)-q^{2}$ for $B_H$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $(j,q)$ | spin and central charge of an irreducible representation |
| $V_j$ | irreducible spin-$j$ representation of $\mathfrak{su}(2)$ |
| $\mathbb C_\lambda$ | one-dimensional central representation with $ie_t$ acting by $\lambda$ |
| $(a,b)$ | highest weight of $U(2)$ with $a\ge b$ |
| $\chi_{j,q}$ | character |
| $q\equiv2j\pmod2$ | parity condition for a representation of $U(2)$ |
| $\widetilde{U(2)}=\mathbb R\times SU(2)$ | simply connected cover |

## Further Reading

- [Representations of Lie Algebras](representations-of-lie-algebras.html). Highest weights, the Weyl character formula and the Casimir.
- [Root Systems](root-systems-and-classification.html). The root system $A_1$ and its weight lattice.
- [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html). The decomposition $\mathfrak u(2)=\mathfrak{su}(2)\oplus\mathfrak u(1)$.
- [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html). The Casimir eigenvalue in the labels $(j,q)$.
- [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html). The Cartan and roots of $\mathfrak u(2)$.
- [Representation Is a Function of Spin](../articles_physics/representation-is-a-function-of-spin.html). The physics carrier table.
- [The Electroweak Pair in the Biquaternion Framework: The Quotient and the Parity Lock](../articles_physics/the-electroweak-pair-in-the-biquaternion-framework-the-quotient-and-the-parity-lock.html). The quotient $U(2)$ and the parity lock.
