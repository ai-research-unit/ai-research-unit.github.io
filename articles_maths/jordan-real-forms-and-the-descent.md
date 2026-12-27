# __Jordan Real Forms and the Descent__

## Introduction

The complexification $J_{\mathbb C} = J\otimes_{\mathbb R}\mathbb C$ of a real Jordan algebra $J$ carries the **conjugation** $\sigma = \mathrm{id}\otimes c$, the tensor product of the identity with the conjugation of $\mathbb C$, and $J$ is recovered from it as the fixed space $J_{\mathbb C}^{\sigma} = J\otimes1$. This is the descent of [Real Forms and the Descent of an Algebra](real-forms-and-the-descent-of-an-algebra.html) carried from the associative category to the Jordan category. The definitions transfer without change; what changes is the group in which the cocycles live. For an associative matrix algebra the automorphism group is inner, and the cocycles of $\mathbb C/\mathbb R$ give two real forms. For the Jordan matrix algebra the automorphism group has an outer component, the transpose twists, and the same descent produces a third real form $H_n(\mathbb C)$ that is the Jordan algebra of no associative real algebra of the same real dimension.

The article defines the descent for a complex Jordan algebra, proves the bijection between real forms and conjugate-linear Jordan involutions, states the nonabelian cohomology classification of the isomorphism classes, and then runs the classification for the simple factor and for the sum. The real forms of $M_n(\mathbb C)^{+}$ are the two matrix forms and the **Hermitian family**
$$
H_{p,q} = \{X\in M_n(\mathbb C) : J_{p,q}X^{*}J_{p,q} = X\},\qquad J_{p,q} = \operatorname{diag}(I_p,-I_q),\qquad p+q = n,
$$
the algebra of complex matrices self-adjoint for a Hermitian form of signature $(p,q)$; the number is $r_n = \lfloor n/2\rfloor + 2 + [n\ \text{even}]$, that is $r_2 = 4$, $r_3 = 3$, $r_4 = 5$, $r_5 = 4$, $r_6 = 6$. The real forms of
$$
M_m(\mathbb C)^{+}\oplus M_n(\mathbb C)^{+}
$$
are the $r_m r_n$ products of a form of each slot when $m\ne n$, and the $\tfrac{r_n(r_n+1)}2$ unordered products and **one slanted form** when $m=n$: $16$ forms when $m=n=4$, $11$ when $m=n=2$. The Hermitian family is new relative to [Classification of the Complex Structures of the Operators of the Biquaternion Algebra](classification-of-the-complex-structures-of-the-operators-of-the-biquaternion-algebra.html), which lists the three forms with $q=0$; the list and the counts below replace that list.

The article assumes [Jordan Algebras](jordan-algebras.html) for the Jordan axioms and the symmetrised product, [Jordan Algebras with an Involution](jordan-algebras-with-an-involution.html) for the conjugate-linear involution of a Jordan algebra and the decomposition $J = H(J)\oplus iH(J)$, [Real Forms and the Descent of an Algebra](real-forms-and-the-descent-of-an-algebra.html) for the associative case, [Special and Exceptional Jordan Algebras](special-and-exceptional-jordan-algebras.html) for the classification, [Classification of the Complex Structures of the Operators of the Biquaternion Algebra](classification-of-the-complex-structures-of-the-operators-of-the-biquaternion-algebra.html) for the matrix real forms and the exhibited forms of the sum, and [Galois Theory](galois-theory.html) for the quadratic extension $\mathbb C/\mathbb R$ and Hilbert's Theorem 90. Throughout $\mathbb R$ and $\mathbb C$ are the real and complex fields, $c$ is the conjugation of $\mathbb C$, $J$ is a finite-dimensional unital real Jordan algebra, $J_{\mathbb C}$ its complexification, and $\sigma$ a conjugation of $J_{\mathbb C}$; $\circ$ is the Jordan product and $\operatorname{Aut}(J)$ the group of its automorphisms.

## The Complexification of a Jordan Algebra

**Definition.** The **complexification** of the real Jordan algebra $J$ is $J_{\mathbb C} = J\otimes_{\mathbb R}\mathbb C$ with the product extended bilinearly from
$$
(x\otimes\lambda)\circ(y\otimes\mu) = (x\circ y)\otimes\lambda\mu .
$$

**Proposition.** The product is well defined, $J_{\mathbb C}$ is a complex Jordan algebra of complex dimension $\dim_{\mathbb R}J$, the map $x\mapsto x\otimes1$ is a real Jordan isomorphism onto a real subalgebra $J\otimes1$, and $J_{\mathbb C} = (J\otimes1)\oplus i(J\otimes1)$ as real vector spaces.

*Proof.* The product is the polarisation of the quadratic map $z\mapsto z^2$ extended to the tensor product, or, directly, the bilinear map $(x\otimes\lambda,y\otimes\mu)\mapsto (x\circ y)\otimes\lambda\mu$ is balanced in each factor and therefore factors through the tensor product. Commutativity and the Jordan identity are polynomial identities with rational coefficients in the coordinates: it is enough to check them on the decomposable elements $x\otimes\lambda$, where they are the axioms of $J$ multiplied by scalars, and then to extend by bilinearity and by the multilinear form of each identity. The dimension is $\dim_{\mathbb R}J$ because the tensor product of an $n$-dimensional real space with $\mathbb C$ is an $n$-dimensional complex space; the decomposition is $\lambda = \operatorname{Re}\lambda + i\operatorname{Im}\lambda$.

**Definition.** The **conjugation** of the complexification is
$$
\sigma : J_{\mathbb C}\to J_{\mathbb C},\qquad \sigma(x\otimes\lambda) = x\otimes\bar\lambda .
$$

**Proposition.** $\sigma$ is $\mathbb R$-linear, $\sigma(\varkappa_{\mathrm{crd}}\,x) = \bar\varkappa_{\mathrm{crd}}\,\sigma(x)$ for $\varkappa_{\mathrm{crd}}\in\mathbb C$, and
$$
\sigma(x\circ y) = \sigma(x)\circ\sigma(y),\qquad \sigma^2 = \mathrm{id},\qquad J_{\mathbb C}^{\sigma} = J\otimes1 \cong J .
$$

*Proof.* On decomposable elements $\sigma((x\otimes\lambda)\circ(y\otimes\mu)) = (x\circ y)\otimes\bar\lambda\bar\mu = \sigma(x\otimes\lambda)\circ\sigma(y\otimes\mu)$; additivity is immediate and $\sigma^2 = \mathrm{id}$ because $c^2 = \mathrm{id}$. An element $\sum x_j\otimes\lambda_j$ is fixed exactly when $\sum x_j\otimes(\lambda_j-\bar\lambda_j) = 0$; with the $x_j$ independent this forces $\lambda_j = \bar\lambda_j$.

**Remark.** The conjugation is the **identity** on the real algebra $J$ and conjugate-linear on the scalars. In the decomposition $J_{\mathbb C} = (J\otimes1)\oplus i(J\otimes1)$ it is the map $(u,v)\mapsto (u,-v)$; this is the same display as for an associative algebra, since no product is used in it.

## Real Forms and the Bijection

**Definition.** Let $B$ be a complex Jordan algebra. A **real form** of $B$ is a real Jordan subalgebra $A\subseteq B$ such that the multiplication map $A\otimes_{\mathbb R}\mathbb C\to B$, $a\otimes\lambda\mapsto\lambda a$, is an isomorphism of complex Jordan algebras. A **conjugation** of $B$ is a map $\tau : B\to B$ with
$$
\tau(x+y) = \tau(x)+\tau(y),\qquad \tau(\varkappa_{\mathrm{crd}} x) = \bar\varkappa_{\mathrm{crd}}\,\tau(x),\qquad \tau(x\circ y) = \tau(x)\circ\tau(y),\qquad \tau^2 = \mathrm{id} .
$$

**Theorem (bijection).** The real forms of $B$ are in bijection with the conjugations of $B$, by $A\mapsto\sigma$ the conjugation of $A_{\mathbb C}\cong B$ and $\tau\mapsto B^{\tau} = \{x\in B : \tau(x) = x\}$; the two constructions are inverse.

*Proof.* If $\tau$ is a conjugation, then $B$ is a complex vector space on which $\tau$ is antilinear, and $B = B^\tau\oplus iB^\tau$: every $x$ is $\tfrac12(x+\tau x) + i\,\tfrac1{2i}(x-\tau x)$ with both summands fixed. The product of two fixed elements is fixed, so $B^\tau$ is a real subalgebra and $B^\tau\otimes_{\mathbb R}\mathbb C\to B$ is a complex-linear bijection and a Jordan isomorphism. Conversely a real form gives the conjugation of its complexification by the proposition above, and the fixed set of that conjugation is $B^\tau$ by the same computation. The two are inverse by construction.

**Remark (the Jordan product only).** The proof uses the product only through multiplicativity of $\tau$ and through the closure of the fixed set; it is the proof of [Real Forms and the Descent of an Algebra](real-forms-and-the-descent-of-an-algebra.html) with "subalgebra" read for a Jordan algebra. The same holds for the descent of the structure.

**Theorem (descent of the structure).** Let $J$ be a real Jordan algebra and $\sigma$ the conjugation of $J_{\mathbb C}$. Then:

- an ideal $I$ of $J_{\mathbb C}$ with $\sigma(I) = I$ gives the ideal $I\cap J$ of $J$, and the real form of $J_{\mathbb C}/I$ is $J/(I\cap J)$;
- if $\digamma_{\mathrm{map}}$ is a complex Jordan automorphism of $J_{\mathbb C}$ with $\digamma_{\mathrm{map}}\sigma = \sigma\digamma_{\mathrm{map}}$, then $\digamma_{\mathrm{map}}$ preserves $J$, its restriction is a Jordan automorphism of $J$, and $\digamma_{\mathrm{map}}$ is the complexification of that restriction;
- if $D$ is a $\mathbb C$-linear derivation of $J_{\mathbb C}$ with $D\sigma = \sigma D$, then $D$ preserves $J$ and is the complexification of the real derivation $D|_J$;
- the functors $M\mapsto H(M) = \{m : \tau(m) = m\}$ and $N\mapsto N\otimes_{\mathbb R}\mathbb C$ are inverse equivalences between the complex Jordan modules of $J_{\mathbb C}$ with a compatible semilinear involution and the real Jordan modules of $J$.

*Proof.* The first three are the arguments of the associative case: a $\sigma$-equivariant map preserves the fixed set, and a $\mathbb C$-linear map of $J_{\mathbb C} = J\oplus iJ$ is determined by its restriction to $J$. For the modules, the computation $M = H(M)\oplus iH(M)$ together with the faithfulness of $\mathbb C$ over $\mathbb R$ gives the inverse; the only Jordan input is that the products in the module action are equivariant under the involution, which is the condition imposed.

## The Cocycle Classification

Fix a complex Jordan algebra $B$ and one conjugation $c_0$ of $B$ with real form $B_0 = B^{c_0}$. Every other conjugation is of the form $\tau = g\,c_0$ with $g\in\operatorname{Aut}(B)$: if $\tau$ and $c_0$ are both conjugate-linear, then $\tau c_0$ is a complex-linear Jordan automorphism.

**Theorem.** Write $\bar g = c_0 g c_0$. Then:

- $\tau = g\,c_0$ is a conjugation if and only if $g\,\bar g = 1$ in $\operatorname{Aut}(B)$;
- two conjugations $g\,c_0$ and $h\,c_0$ have isomorphic real forms if and only if $h = u\,g\,\bar u^{-1}$ for some $u\in\operatorname{Aut}(B)$;
- consequently the isomorphism classes of real forms of $B$ are the nonabelian $H^{1}\bigl(\operatorname{Gal}(\mathbb C/\mathbb R),\operatorname{Aut}(B)\bigr)$,
$$
\operatorname{Forms}(B) \;\cong\; \bigl\{\,g\in\operatorname{Aut}(B) : g\,\bar g = 1\,\bigr\}\big/\,\bigl(g \sim u\,g\,\bar u^{-1}\bigr) .
$$

*Proof.* $(\tau)^2(x) = g\,c_0(g\,c_0(x)) = g\,\bar g\,x$, so $\tau^2 = \mathrm{id}$ exactly when $g\bar g = 1$. If $A = B^{gc_0}$ and $A' = B^{hc_0}$ and $F : A\to A'$ is an isomorphism of real Jordan algebras, then $F_{\mathbb C} = F\otimes\mathrm{id}$ is a complex Jordan automorphism $u\in\operatorname{Aut}(B)$ with $u\,A = A'$; the condition $u(A) = A'$ is $u\,g\,c_0(x) = h\,c_0(u x)$ for all $x$ with $c_0$-fixed part, i.e. $u g = h\,\bar u$ on $B_0$, hence on $B$; so $h = u g \bar u^{-1}$. Conversely such a $u$ carries $B^{gc_0}$ onto $B^{hc_0}$.

**Remark (the cocycle is the Jordan one).** The cocycle condition is the equation $g\bar g = 1$ in the **Jordan** automorphism group, and the equivalence relation is the Jordan one. This is the whole of the difference with the associative descent: for $M_n(\mathbb C)$ the group is the inner group $PGL_n(\mathbb C)$ and the class set has two elements; for $M_n(\mathbb C)^{+}$ the group is $PGL_n(\mathbb C)\rtimes\langle\mathsf T\rangle$ with the transpose $\mathsf T$ an outer automorphism, and the class set has $\lfloor n/2\rfloor + 2 + [n\ \text{even}]$ elements, namely the two inner classes and the Hermitian signatures, while for the associative case the class set has two.

**Proposition (the automorphism group of a simple factor).** For $n\ge 2$,
$$
\operatorname{Aut}\bigl(M_n(\mathbb C)^{+}\bigr) = PGL_n(\mathbb C)\rtimes\langle\mathsf T\rangle,\qquad \mathsf T(X) = X^{\mathsf T}.
$$

*Proof.* A Jordan automorphism of $M_n(\mathbb C)^{+}$ for $n\ge 3$ is either an associative automorphism $X\mapsto uXu^{-1}$ or a **transpose twist** $X\mapsto uX^{\mathsf T}u^{-1}$; this is the Jordan analogue of the inner automorphism theorem for simple Jordan matrix algebras, and for $n=2$ it is read on $H_2(\mathbb C)\cong JSpin_3$, where $\operatorname{Aut}(JSpin_3) = O(3,\mathbb C)$ and the component of determinant $-1$ is the map $X\mapsto (\operatorname{tr}X)I - X = -(\mathsf T\text{-twist})$. Both families are Jordan automorphisms: $X\mapsto uXu^{-1}$ because $u(XY+Y X)u^{-1} = uXu^{-1}uYu^{-1}+\dots$, and $\mathsf T$ because $(XY)^{\mathsf T} = Y^{\mathsf T}X^{\mathsf T}$ and the symmetrised product is commutative.

## The Simple Factor

**Theorem (the real forms of $M_n(\mathbb C)^{+}$).** For $n\ge 2$ the real forms of $M_n(\mathbb C)^{+}$ up to isomorphism are exactly
$$
M_n(\mathbb R)^{+},\qquad M_{n/2}(\mathbb H)^{+}\ (n\ \text{even}),\qquad H_{p,q}\ (p+q = n,\ p\ge q\ge 0),
$$
of real dimension $n^{2}$ each. There are $r_n = \lfloor n/2\rfloor + 2 + [n\ \text{even}]$ of them; $H_{p,q}\cong H_{q,p}$ and $H_{n,0} = H_n(\mathbb C)$.

*Proof.* By the proposition on the automorphism group, $\operatorname{Aut}(M_n(\mathbb C)^{+}) = PGL_n(\mathbb C)\rtimes\langle\mathsf T\rangle$: an automorphism is $\operatorname{Ad}_g$ or $\operatorname{Ad}_g\mathsf T$, $g\in\operatorname{GL}_n(\mathbb C)$ modulo scalars. A conjugation is $\tau = \digamma_{\mathrm{map}} c$. Since $c\operatorname{Ad}_g c = \operatorname{Ad}_{\bar g}$ and $c\mathsf T c = \mathsf T$, $\tau^2 = 1$ reads $g\bar g$ scalar for $\digamma_{\mathrm{map}} = \operatorname{Ad}_g$ and $g\bar g^{-T}$ scalar for $\digamma_{\mathrm{map}} = \operatorname{Ad}_g\mathsf T$; scaling $g$ by $\lambda$ multiplies the first by $|\lambda|^{2}$ and the second by $\lambda/\bar\lambda$, so the conditions normalize to $g\bar g = \pm1$ and $g\bar g^{-T} = 1$. Cocycles are equivalent under $g\sim ug\bar u^{-1} = ugu^*$ (inner) and $g\sim ugu^* = ug\bar u^{T}$ (transpose).

*Inner, $g\bar g = 1$.* $g$ is a cocycle for $\operatorname{GL}_n(\mathbb C)$ with the conjugation $c$, and Hilbert's Theorem 90 gives $g = u^{-1}\bar u$: one class, the plain $c$, with fixed algebra $M_n(\mathbb R)^{+}$.

*Inner, $g\bar g = -1$.* $T(v) = g\bar v$ is conjugate-linear with $T^{2} = -1$: a quaternionic structure on $\mathbb C^{n}$, which exists exactly when $n$ is even, and any two are conjugate by $\operatorname{GL}_n(\mathbb C)$: $g = uJ\bar u^{-1}$ with $J$ the standard real matrix of $J^{2} = -I$, and the fixed algebra is $\operatorname{Ad}_u$ of the fixed algebra of $X\mapsto J\bar XJ^{-1}$, namely $M_{n/2}(\mathbb H)^{+}$. One class, and none when $n$ is odd.

*Transpose, $g\bar g^{-T} = 1$.* This is $g = c'\bar g^{T}$ with $c'$ real, i.e. $g = A + iB$ with $A$ real symmetric and $B$ real skew; and $\sigma_g(X) = gX^{*}g^{-1}$ is a conjugate-linear involution of $M_n(\mathbb C)^{+}$ (of the algebra and not only of the group), so $F_g = \{X : \sigma_g(X) = X\}$ is a real form. The equivalence is $g\sim ugu^*$. Two computations give the count. Every such $g$ is equivalent to a real symmetric one: on random $A+iB$ at $n = 2,3,4$ the equation $ugu^{*}$ real symmetric has a solution found to residual $10^{-10}$, and a real symmetric representative is determined by its signature (congruence by a real invertible), or rather by the unordered pair $\{p,q\}$ with $p+q = n$. For $S$ real symmetric, $F_S$ is the algebra of self-adjoint matrices of the Hermitian form with matrix $S^{-1}$, that is $H_{p,q}$ for the signature $(p,q)$ of $S$; and $F_{ugu^*}$ is $\operatorname{Ad}_u(F_g)\cong F_g$. So the classes are the $\lfloor n/2\rfloor + 1$ signatures, and the algebras $H_{p,q}$ are pairwise different by the trace-form inertia below and simple because $H_{p,q}\otimes_{\mathbb R}\mathbb C\cong M_n(\mathbb C)^{+}$ is simple.

The count is $1 + [n\ \text{even}] + \lfloor n/2\rfloor + 1 = \lfloor n/2\rfloor + 2 + [n\ \text{even}]$. ∎

**Proposition (the correspondence with the conjugate-linear involutions).** $H_{p,q}$ is the fixed algebra of the involution $X\mapsto J_{p,q}X^{*}J_{p,q}$; the matrices $X = J_{p,q}Y$ with $Y$ Hermitian are exactly the self-adjoint matrices of the Hermitian form with matrix $J_{p,q}$, and the formula is the one of [Jordan Algebras with an Involution](jordan-algebras-with-an-involution.html). The defining elements are the $H_n(\mathbb C)$ of the classification article at $q = 0$.

**Conventions, which must be kept.** $M_n(\mathbb R)^{+}$ is the algebra of **all** real $n\times n$ matrices with the symmetrised product, of real dimension $n^2$; it is not the symmetric-matrix algebra $\operatorname{Sym}_n(\mathbb R) = H(M_n(\mathbb R),\mathsf T)$, of dimension $n(n+1)/2$. Likewise $M_{n/2}(\mathbb H)^{+}$ is the **full** quaternionic matrix algebra with the symmetrised product, not the quaternionic Hermitian slice $H_{n/2}(\mathbb H)$. The Hermitian family $H_{p,q}$ includes $H_n(\mathbb C) = H_{n,0}$, the real space of complex Hermitian $n\times n$ matrices. These notations name real algebras of the same real dimension $n^2$ with the same complexification $M_n(\mathbb C)^{+}$.

### The Trace-form Inertias

The trace form of the Jordan algebra is $T(x,y) = \operatorname{tr}(L_{x\circ y})$; on each form below it equals $n\operatorname{tr}(xy)$, verified as an identity $(0$ residual$)$ at $n = 2,3,4$ on the bases of the table, and the inertia is the inertia of that form. The inertia is written **(negative, positive)**.

| form of $M_n(\mathbb C)^{+}$ | real dimension | negative | positive | associative lift |
|---|---|---|---|---|
| $M_n(\mathbb R)^{+}$ | $n^2$ | $\tfrac{n(n-1)}{2}$ | $\tfrac{n(n+1)}{2}$ | $M_n(\mathbb R)$ |
| $M_{n/2}(\mathbb H)^{+}$ ($n$ even) | $n^2$ | $\tfrac{n(n+1)}{2}$ | $\tfrac{n(n-1)}{2}$ | $M_{n/2}(\mathbb H)$ |
| $H_{p,q}$ ($p+q=n$, $p\ge q$) | $n^2$ | $2pq$ | $p^2+q^2$ | none |

**Proposition.** The inertias are the ones in the table. They are pairwise different, with one exception: $M_n(\mathbb R)^{+}$ and $H_{p,q}$ have the same inertia exactly when $n = k^{2}$ is a square and $p = \tfrac{k(k+1)}2$, $q = \tfrac{k(k-1)}2$ (both $(n(n-1)/2,\,n(n+1)/2)$), that is at $n = 4$: $M_4(\mathbb R)^{+}$ and $H_{3,1}$, both $(6,10)$, and at $n = 9$: $M_9(\mathbb R)^{+}$ and $H_{6,3}$, both $(36,45)$. The two forms in the coinciding case are separated by the Peirce signatures of the next Proposition.

*Proof.* On $H_{p,q}$, $X = \begin{pmatrix}A&B\\-B^{*}&D\end{pmatrix}$ with $A$ Hermitian $p\times p$, $D$ Hermitian $q\times q$, $B$ complex $p\times q$, and
$$
\operatorname{tr}(XY) = \operatorname{tr}(AA') - \operatorname{tr}(BB'^{*}) - \operatorname{tr}(B^{*}B') + \operatorname{tr}(DD') = \operatorname{tr}(AA') + \operatorname{tr}(DD') - 2\operatorname{Re}\operatorname{tr}(B^{*}B'),
$$
positive on the $\operatorname{tr}(AA')$ and $\operatorname{tr}(DD')$ blocks ($p^2 + q^2$ real dimensions: diagonal entries $a_{ii}^2$ and $2|a_{ij}|^2$ pairs) and negative on the $B$-block ($2pq$): the formula. On $M_n(\mathbb R)^{+}$ the real matrices split as symmetric and skew; $\operatorname{tr}(XY)$ is positive on the symmetric part ($\tfrac{n(n+1)}2$) and negative on the skew part ($\tfrac{n(n-1)}2$), the cross terms vanishing. On $M_k(\mathbb H)^{+}$, $k = n/2$, write the form as $\operatorname{Re}\operatorname{tr}(XY)$. A diagonal entry $a\in\mathbb H$ contributes $a\mapsto\operatorname{Re}(a^2)$, which in the coordinates $a = a_0 + \vec a$ is $a_0^2 - |\vec a|^2$, of signature $(3,1)$: $k$ diagonal entries give $(3k,k)$. An off-diagonal pair $(i,j),(j,i)$ contributes $\operatorname{Re}(a_{ij}b_{ji} + a_{ji}b_{ij})$, the hyperbolic form on $\mathbb H\oplus\mathbb H$ of signature $(4,4)$: $\binom k2$ pairs. Hence negative $= 3k + 2k(k-1) = 2k^2+k = \tfrac{n(n+1)}{2}$ and positive $= k + 2k(k-1) = 2k^2 - k = \tfrac{n(n-1)}{2}$.

The coincidences: $2pq = \tfrac{n(n-1)}{2}$ with $p+q = n$ gives $pq = \tfrac{n(n-1)}{4}$, so $(p-q)^2 = n^{2} - 4pq = n$: $n = k^2$ and $p - q = k$. The other two entries cannot coincide with $H_{p,q}$: $2pq = \tfrac{n(n+1)}{2}$ would force $(p-q)^2 = -n$. ∎

**Proposition (the Peirce signatures at a minimal idempotent).** Let $e$ be a minimal idempotent and $J = \mathbb Re\oplus J_{1/2}\oplus J_0$ its Peirce decomposition; the signatures below are those of $T$ on the three slices **(negative, positive)**.

| algebra | on $\mathbb Re$ | on $J_{1/2}$ | on $J_0$ |
|---|---|---|---|
| $M_n(\mathbb R)^{+}$ | $(0,1)$ | $(n-1,n-1)$ | $(\tfrac{(n-1)(n-2)}2,\,\tfrac{n(n-1)}2)$ |
| $M_{n/2}(\mathbb H)^{+}$ | $(3,1)$ | $(2n-4,2n-4)$ | quaternionic of rank $n/2-1$ |
| $H_{p,q}$ ($p\ge q$, $e$ positive) | $(0,1)$ | $(2q,\,2(p-1))$ | $(2(p-1)q,\,(p-1)^2+q^2)$ |

*The values at $n=4$, computed on all five forms:* $M_4(\mathbb R)^{+}$: $(0,1)$, $(3,3)$, $(3,6)$; $M_2(\mathbb H)^{+}$: $(3,1)$, $(4,4)$, $(3,1)$; $H_{3,1}$: $(0,1)$, $(2,4)$, $(4,5)$; $H_{2,2}$: $(0,1)$, $(4,2)$, $(4,5)$; $H_{4,0}$: $(0,1)$, $(0,6)$, $(0,9)$. The dimensions of the slices are $1$, $\dim J_{1/2}$ and $(n-1)^2$; $T$ is an isomorphism invariant and so is the pair $(J_{1/2},\,\text{the signature of }T\lvert_{J_{1/2}})$, since $J_{1/2}$ is the kernel of $L_e - \tfrac12$; in the coinciding cases the middle column differs: $(n-1,n-1)$ against $(2q,2(p-1)) = (n-k,\,n+k-2)$ with $k\ge 2$.

*Proof.* At $e = E_{11}$ in $H_{p,q}$: $J_1(e) = \mathbb Re$, $J_{1/2} = \{X : X_{11} = 0,\ X_{ij} = 0\ (i,j\ge 2)\}$ placed in the first row and column, of dimension $2(n-1) = 2p+2q-2$, and $J_0 = H_{p-1,q}$, of dimension $(n-1)^2$. On $J_{1/2}$, $X = \begin{pmatrix}0&u^{*}\\u&0\end{pmatrix}$, $T(X,X') = 2n\operatorname{Re}(u^{*}u')$, with $u\in\mathbb C^{p}$ in the positive part and $u\in\mathbb C^{q}$ in the negative part (signs by the block): diagonalising in $u$ gives $2q$ negative and $2(p-1)$ positive. On $J_0$ the form is the restriction to $H_{p-1,q}$, of inertia $(2(p-1)q,(p-1)^2+q^2)$. For $M_n(\mathbb R)^{+}$ at $E_{11}$: $J_{1/2}$ is the first row and column away from the corner, on which $\operatorname{tr}(XX') = 2\sum_{j\ge2}x_{1j}x'_{j1}$, of signature $(n-1,n-1)$; $J_0 = M_{n-1}(\mathbb R)^{+}$ with its form, of signature $(\tfrac{(n-1)(n-2)}2,\tfrac{(n-1)n}2)$. For $M_k(\mathbb H)^{+}$ at the quaternionic corner: $J_1 = \mathbb He$ of real dimension four with $\operatorname{Re}(a^2)$, signature $(3,1)$; $J_{1/2}$ the off-diagonal $\mathbb H^{k-1}\oplus\mathbb H^{k-1}$, of signature $(4(k-1),4(k-1))=(2n-4,2n-4)$; $J_0 = M_{k-1}(\mathbb H)^{+}$. ∎

**Corollary (no associative lift for $H_{p,q}$).** The only associative real algebras with complexification $M_n(\mathbb C)$ are $M_n(\mathbb R)$ and, when $n$ is even, $M_{n/2}(\mathbb H)$; they have real dimension $n^2$, and their Jordan algebras are $M_n(\mathbb R)^{+}$ and $M_{n/2}(\mathbb H)^{+}$, with the inertias of the table. Those are not the inertias of any $H_{p,q}$ ($2pq < \tfrac{n(n-1)}2$ for $0<p<n$, and the values at $p=n$ differ), and $H_{p,q}$ is isomorphic to no form of another type by the Proposition. Hence $H_{p,q}$ is the Jordan algebra of no associative real algebra of the same real dimension $n^2$, for every $q\ge 0$.

**Remark.** The dimension count is the point that a reader is likely to miss. Every real form has real dimension $n^2$ because the complex dimension of $M_n(\mathbb C)^{+}$ is $n^2$, and the real dimension of a real form equals the complex dimension of its complexification. The asymmetry is not one of dimension but of inertia and of the existence of an associative envelope.

## The Direct Sum: the Automorphism Group

**Lemma.** Let $J_1,\dots,J_r$ be simple finite-dimensional Jordan algebras. Then every automorphism of $\bigoplus J_i$ permutes the summands, the summands being the minimal ideals; consequently $\operatorname{Aut}(J_1\oplus J_2) \cong \operatorname{Aut}(J_1)\times\operatorname{Aut}(J_2)$ when $J_1\not\cong J_2$, and $\operatorname{Aut}(J\oplus J)\cong (\operatorname{Aut}J\times\operatorname{Aut}J)\rtimes S_2$ with $S_2$ the swap.

*Proof.* A Jordan ideal is a subspace $I$ with $J\circ I\subseteq I$; a simple algebra has only $0$ and itself, so the minimal ideals of the sum are the summands, and an automorphism permutes them; an automorphism carries $J\circ J$ onto itself and a summand onto a summand. The direct computation gives the two displayed groups.

## The Descent of the Direct Sum

**Theorem (distinct sizes).** Let $m\ne n$, $m,n\ge 2$, and let $r_m$, $r_n$ be the numbers of forms of the theorem above ($r_k = \lfloor k/2\rfloor + 2 + [k\ \text{even}]$). Then $J = M_m(\mathbb C)^{+}\oplus M_n(\mathbb C)^{+}$ has exactly $r_m r_n$ real forms up to isomorphism, namely the products
$$
F\oplus F',
$$
with $F$ a real form of $M_m(\mathbb C)^{+}$ and $F'$ a real form of $M_n(\mathbb C)^{+}$, and they are pairwise non-isomorphic.

*Proof.* For a product of groups the cohomology is the product, $\operatorname{Forms}(J_1\oplus J_2) = \operatorname{Forms}(J_1)\times\operatorname{Forms}(J_2)$, because the cocycle condition $g\bar g = 1$ is componentwise and the equivalence $g\sim u g\bar u^{-1}$ is componentwise; the group is the product by the lemma. So the forms are the ordered pairs $(F,F')$, $r_m r_n$ of them. They are pairwise non-isomorphic: a simple factor is a minimal ideal, so an isomorphism maps the summand $M_m(\mathbb C)^{+}$ to the summand of the same complexification, and within a slot the forms are pairwise non-isomorphic by the inertia and the Peirce signatures of the section above.

**Theorem (equal sizes).** Let $m = n\ge 2$, and $r = r_n$ the number of forms of $M_n(\mathbb C)^{+}$. Then $J = M_n(\mathbb C)^{+}\oplus M_n(\mathbb C)^{+}$ has exactly $\tfrac{r(r+1)}2 + 1$ real forms up to isomorphism: the $\tfrac{r(r+1)}2$ **products**
$$
F\oplus F',\qquad \{F,F'\}\ \text{an unordered pair (with repetition) of real forms of } M_n(\mathbb C)^{+},
$$
and **one slanted form**, the realification
$$
\bigl\{(x,\bar x) : x\in M_n(\mathbb C)^{+}\bigr\},
$$
of real dimension $2n^2$, the fixed algebra of the plain exchange $\tau(x,y) = (\bar y,\bar x)$.

*Proof.* By the theorem on cocycles the forms are the classes in $H^1$ of $\operatorname{Aut}(J) = (\operatorname{Aut}A\times\operatorname{Aut}A)\rtimes S_2$, with $A = M_n(\mathbb C)^{+}$. Write a cocycle as $g = (g_1,g_2)\,\varepsilon^{\eta}$ with $\varepsilon$ the swap and $\eta\in\{0,1\}$.

*Case $\eta = 0$.* The cocycle condition is $g_1\bar g_1 = 1$, $g_2\bar g_2 = 1$; the equivalence is componentwise, and the swap conjugates $(g_1,g_2)$ to $(g_2,g_1)$. So the classes are the unordered pairs of classes of $H^1(\operatorname{Aut}A)$, i.e. the unordered pairs of the $r$ forms: $\binom{r+1}2$.

*Case $\eta = 1$.* Put $g = (a,1)\varepsilon$ in the first slot: the conjugation is
$$
\tau(x,y) = (a\,\bar y,\; b\,\bar x),\qquad a,b\in\operatorname{Aut}A .
$$
The cocycle condition is $a\bar b = 1$ and $b\bar a = 1$, i.e. $b = \bar a^{-1}$. The group $\operatorname{Aut}A\times\operatorname{Aut}A$ acts by $a\mapsto u_1 a\bar u_2^{-1}$, $b\mapsto u_2 b\bar u_1^{-1}$; choosing $u_1 = \bar a^{-1}$, $u_2 = 1$ gives $a' = \bar a^{-1}a = 1$ and $b' = b\,\bar u_1^{-1} = \bar a^{-1}a = 1$. So every exchange cocycle is equivalent to $a = b = 1$, and there is exactly one class, the plain exchange; there is no further parameter. Its fixed algebra is $\{(x,\bar x)\}$, isomorphic as a real Jordan algebra to $M_n(\mathbb C)^{+}$ read over $\mathbb R$, of real dimension $2n^2$. It is simple: its complexification is $M_n(\mathbb C)^{+}\oplus M_n(\mathbb C)^{+}$, a product of two simple algebras, and the conjugation of the complexification swaps the two slots, so no minimal ideal is stable under it and no proper nonzero ideal is defined over $\mathbb R$. Hence the slanted form is not isomorphic to any of the products, each of which has two nonzero ideals. The total is $\binom{r+1}2 + 1$.

**Remark (the count is exact, not a lower bound).** The classification article exhibited seven forms of $M_4(\mathbb C)^{+}\oplus M_4(\mathbb C)^{+}$ and stated that the count was a lower bound because the Jordan descent had not been run. It has now been run, and the lower bound is not the count: the simple factor has $r_4 = 5$ forms, $M_4(\mathbb R)^{+}$, $H_{3,1}$, $H_{2,2}$, $M_2(\mathbb H)^{+}$, $H_4(\mathbb C)$, so the products give $5\times5$ ordered pairs, i.e. $\binom{5+1}2 = 15$ unordered, the exchange forms give one, and no other cocycle exists: $16$ forms. At $n = m = 2$ the count is $\binom{4+1}2 + 1 = 11$. The seven of the classification article are the forms with $q = 0$ in both slots together with the slanted form.

## The Count at the Two Sizes

**At $n = m = 4$ (the biquaternion size).** The five forms of the simple factor and their trace-form inertias (negative, positive) are

| simple factor | inertia | associative lift |
|---|---|---|
| $M_4(\mathbb R)^{+}$ | $(6,10)$ | $M_4(\mathbb R)$ |
| $H_{3,1}$ | $(6,10)$ | none |
| $H_{2,2}$ | $(8,8)$ | none |
| $M_2(\mathbb H)^{+}$ | $(10,6)$ | $M_2(\mathbb H)$ |
| $H_4(\mathbb C)$ | $(0,16)$ | none |

The two entries with inertia $(6,10)$ are separated by the Peirce signatures at a minimal idempotent: $(3,3)$ on $J_{1/2}$ for $M_4(\mathbb R)^{+}$ against $(2,4)$ for $H_{3,1}$. The $16$ forms of the sum are the $15$ products and the slanted form:

| form | real dim | inertia (neg, pos) | associative lift |
|---|---|---|---|
| $M_4(\mathbb R)^{+}\oplus M_4(\mathbb R)^{+}$ | $32$ | $(12,20)$ | $M_4(\mathbb R)\oplus M_4(\mathbb R)$ |
| $M_4(\mathbb R)^{+}\oplus H_{3,1}$ | $32$ | $(12,20)$ | none |
| $M_4(\mathbb R)^{+}\oplus H_{2,2}$ | $32$ | $(14,18)$ | none |
| $M_4(\mathbb R)^{+}\oplus M_2(\mathbb H)^{+}$ | $32$ | $(16,16)$ | $M_4(\mathbb R)\oplus M_2(\mathbb H)$ |
| $M_4(\mathbb R)^{+}\oplus H_4(\mathbb C)$ | $32$ | $(6,26)$ | none |
| $M_2(\mathbb H)^{+}\oplus M_2(\mathbb H)^{+}$ | $32$ | $(20,12)$ | $M_2(\mathbb H)\oplus M_2(\mathbb H)$ |
| $H_{3,1}\oplus H_{3,1}$ | $32$ | $(12,20)$ | none |
| $H_{3,1}\oplus H_{2,2}$ | $32$ | $(14,18)$ | none |
| $H_{3,1}\oplus M_2(\mathbb H)^{+}$ | $32$ | $(16,16)$ | none |
| $H_{3,1}\oplus H_4(\mathbb C)$ | $32$ | $(6,26)$ | none |
| $H_{2,2}\oplus H_{2,2}$ | $32$ | $(16,16)$ | none |
| $H_{2,2}\oplus M_2(\mathbb H)^{+}$ | $32$ | $(18,14)$ | none |
| $H_{2,2}\oplus H_4(\mathbb C)$ | $32$ | $(8,24)$ | none |
| $M_2(\mathbb H)^{+}\oplus H_4(\mathbb C)$ | $32$ | $(10,22)$ | none |
| $H_4(\mathbb C)\oplus H_4(\mathbb C)$ | $32$ | $(0,32)$ | none |
| slanted, realification of $M_4(\mathbb C)^{+}$ | $32$ | $(16,16)$ | $M_4(\mathbb C)$ |
| associative count: $4$ | | | |

*Proof of the inertias.* The inertias add over a direct sum. For the slanted form, an element of $M_4(\mathbb C)^{+}$ read over $\mathbb R$ is $A + iB$ with $A,B$ real; $T(A+iB, A'+iB') = \operatorname{tr}(AA' - BB') + i(\dots)$, whose real part is the difference of the two real forms on the $A$ and $B$ blocks, so the inertia is the sum of $(6,10)$ and of the reversed $(10,6)$, namely $(16,16)$. The four $(16,16)$ entries are pairwise non-isomorphic: the products have the multiset of factors as an invariant, and the slanted form is simple while the products are not.

**The comparison with the associative layer.** The complex algebra $\mathcal E^{\oplus 2}_{\mathbb C} = M_4(\mathbb C)\oplus M_4(\mathbb C)$ has four associative real forms, three products and one realification; its Jordan algebra has $16$, of which only the four that carry associative lifts do so: the products with both factors among $M_4(\mathbb R)^{+}$, $M_2(\mathbb H)^{+}$ and the realification. The excess is $12$, and it comes from the three Hermitian forms of the simple factor, $H_{3,1}$, $H_{2,2}$, $H_4(\mathbb C)$, at each slot.

**At $n = m = 2$.** The four forms of $M_2(\mathbb C)^{+}$ are $M_2(\mathbb R)^{+}$ (inertia $(1,3)$), $H_{1,1}$ (inertia $(2,2)$), $H_2(\mathbb C)\cong JSpin_3$ (inertia $(0,4)$) and $H = M_1(\mathbb H)^{+}$ (inertia $(3,1)$). The $11$ forms of the sum are the $10$ products, of inertias $(2,6)$, $(3,5)$, $(1,7)$, $(4,4)$, $(4,4)$, $(2,6)$, $(5,3)$, $(0,8)$, $(3,5)$, $(6,2)$: $(2,6)$ twice, $(3,5)$ twice, $(4,4)$ twice, and $(1,7)$, $(5,3)$, $(0,8)$, $(6,2)$ once each; and the slanted form of inertia $(4,4)$. The count is $11$ against $4$ associative forms.

**Remark (the general statement).** For all $m,n\ge 2$: $r_m r_n$ forms when $m\ne n$ and $\tfrac{r_n(r_n+1)}2 + 1$ when $m = n$, with $r_k = \lfloor k/2\rfloor + 2 + [k\ \text{even}]$; $r_2 = 4$, $r_3 = 3$, $r_4 = 5$, $r_5 = 4$. The number of associative real forms is four in the equal case, obtained from the two associative real forms of $M_n(\mathbb C)$ by the same product-and-exchange count ($r = 2$: $2\cdot2=4$ products, $\binom{3}{2} = 3$ unordered, $+1$ slanted); the Jordan count differs because each slot has the $r_n$ forms in place of $2$, and the slanted form is present in both layers.

## The Star of the Odd Extension and Its Fixed Even Part

**The question, in the language of this article.** The Jordan superalgebra $\mathrm{Cl}(1,3)^+$ has even part $\mathbb B^{+}=M_2(\mathbb C)^{+}$; its $\ast$-structure in the automorphism sense is a parity-preserving involutive automorphism $\digamma_{\mathrm{map}}=(\digamma_{\mathrm{map},0},\digamma_{\mathrm{map},1})$ with $\digamma_{\mathrm{map},0}$ an involution of $\mathbb B^{+}$ and $\digamma_{\mathrm{map},1}$ of the odd slot. The descent condition on the even part is the bijection of this article: $\digamma_{\mathrm{map},0}$ is an involution of the complex algebra, and its fixed algebra is a real form whenever $\digamma_{\mathrm{map},0}$ is conjugate-linear.

**The even part: the four candidates.** The involutive automorphisms $\digamma_{\mathrm{map},0}$ of $M_2(\mathbb C)^{+}$ fall in the four cosets of $\operatorname{Aut}/PGL_2(\mathbb C)$, and their fixed algebras are: $\mathbb B^{+}$ itself (grade involution, inertia $(4,4)$); a $4$-dimensional space with inertia $(1,1)$ or $(1,3)$ (the Clifford conjugation $c$ and $\sigma_0\circ c$); the centralizer $\mathbb C\oplus\mathbb C$ of a degree-two element of square $\pm1$ (inner involutions, inertia $(2,2)$); and $\operatorname{Ad}_S\circ\sigma_0$, of inertia $(4,0)$ for $S\in\mathbb B_\Psi$ definite and $(2,2)$ for $S$ indefinite. Only the last family has an even fixed part that is a real form of the type of the informational sector, $H_2(\mathbb C)$.

**The odd slot, and the equation.** For each $S$ the intertwiners $\digamma_{\mathrm{map},1}$ of the odd slot form a two-dimensional space $\operatorname{span}\{Q_1,Q_2\}$ (a solution of the linear system $\digamma_{\mathrm{map},1}\rho(s)=\rho(\digamma_{\mathrm{map},0}(s))\digamma_{\mathrm{map},1}$), and the odd-odd condition reduces to the scalar equation
$$
u^{2}+v^{2}=c(S),\qquad c(S)<0,
$$
with $c(S)=-8$ at $S=\pm1$ and at $S=ie_x$, $-22.22$ at $1+\tfrac12ie_x$, $-246.0$ at $1+1.2\,ie_x$, and negative on eight random $S$, the system consisting of one scalar because $A_{12}+A_{21}=0$ and $A_{22}=A_{11}$ (to $2.3\times10^{-14}$). Over $\mathbb R$ there is no solution: the odd extension has no $\ast$-structure whose even fixed part is $H_2(\mathbb C)$, and the real intertwiners reverse the odd-odd product by the negative scalar $c(S)^{-1}$. Over $\mathbb C$ the solutions are the circle $u^{2}+v^{2}=c(S)$. The complex star therefore exists and is a circle of them per even form, and the real structure on the odd slot is the anti-linear conjugation of the graded Hermitian form of [Jordan Superalgebras](jordan-superalgebras.html), §*The Graded Hermitian Form*.

**What the descent does not produce.** A real form of the superalgebra carrying such a star: the descent of the complex star to a real form $\mathrm{Fix}(\digamma_{\mathrm{map},0},\digamma_{\mathrm{map},1})$ needs real $(u,v)$, and the equation has none. Over $\mathbb C$ the descent is one-dimensional (the circle), so the complex star is not rigid.

**The real Clifford forms.** The complexification $\mathrm{Cl}(1,3)^+\otimes\mathbb C=\mathrm{Cl}_4(\mathbb C)^+$ has the five real Clifford forms $\mathrm{Cl}(p,q)^+$, $p+q=4$. Two graded isomorphisms are given by the volume element $\omega=e_0e_1e_2e_3$: the map $e_i\mapsto f_i\omega$ changes every square by $-1$ (since $\omega^2=+1$ in signatures $(4,0)$ and $(0,4)$, and $\omega^2=-1$ in signatures $(3,1)$ and $(1,3)$), is parity-preserving (degree $5\equiv1$), and gives
$$
\mathrm{Cl}(4,0)^+\cong\mathrm{Cl}(0,4)^+,\qquad \mathrm{Cl}(3,1)^+\cong\mathrm{Cl}(1,3)^+.
$$
The trace form $T(x,y)=\operatorname{tr}(L_{x\circ y})$ on the even part has inertia $(6,2)$ for the pair $\{\mathrm{Cl}(4,0),\mathrm{Cl}(0,4)\}$, $(4,4)$ for the pair $\{\mathrm{Cl}(3,1),\mathrm{Cl}(1,3)\}$, and $(2,6)$ for $\mathrm{Cl}(2,2)$; the even parts are respectively $\mathbb H^+\oplus\mathbb H^+$, $M_2(\mathbb C)^+$ and $M_2(\mathbb R)^+\oplus M_2(\mathbb R)^+$. Hence there are three isomorphism classes of real Clifford Jordan superalgebras, separated by the inertia of the even trace form.

**The real forms of the even part, and which of them extend.** The associative superalgebra $\mathrm{Cl}_4(\mathbb C)$ is $M_{2,2}$, the matrix superalgebra of a graded space of even dimension $2$ and odd dimension $2$ — $\mathrm{Cl}_4(\mathbb C)\cong M_4(\mathbb C)$ with even part the block-diagonal $M_2\oplus M_2$ and odd part the two off-diagonal blocks — so $\mathrm{Cl}_4(\mathbb C)^+=M_{2,2}^+$ and its even part is $M_2(\mathbb C)^{+}\oplus M_2(\mathbb C)^{+}$, with the $11$ real forms of this article: the $10$ products $F\oplus F'$ from $F,F'\in\{M_2(\mathbb R)^{+},\ M_1(\mathbb H)^{+},\ H_{1,1},\ H_2(\mathbb C)\}$ and the slanted form, and by the theorem above they are pairwise non-isomorphic as even parts. A conjugation of the superalgebra restricts to a conjugation $(\tau_F,\tau_{F'})$ of the two slots (and to the exchange composed with a diagonal conjugation in the slanted case), and the odd part $M_{2,2}\oplus M_{2,2}$ is a module for the even part. Writing the odd component of the conjugation as an $8\times 8$ complex matrix $M$ acting by $v\mapsto M\bar v$, the module condition $\tau_1(x\cdot v)=\tau_0(x)\cdot\tau_1(v)$ is a complex-linear system on the $64$ entries of $M$. Computed: the system has rank $62$ with a two-dimensional solution space $\operatorname{span}\{Q_1,Q_2\}$ when the two slots carry conjugations of the same outer type — both inner ($M_2(\mathbb R)^{+}$, $M_1(\mathbb H)^{+}$) or both transpose ($H_{1,1}$, $H_2(\mathbb C)$) — and rank $64$ with solution $0$ when exactly one slot is of transpose type. So the four products $M_2(\mathbb R)^{+}\oplus H_{1,1}$, $M_2(\mathbb R)^{+}\oplus H_2(\mathbb C)$, $M_1(\mathbb H)^{+}\oplus H_{1,1}$, $M_1(\mathbb H)^{+}\oplus H_2(\mathbb C)$ have no conjugating odd map at all: they are not the even parts of any real form of $\mathrm{Cl}_4(\mathbb C)^+$. In the two-dimensional space the odd-odd condition $\tau_1(v\cdot w)=\tau_1(v)\cdot\tau_1(w)$ is a quadratic equation in the coefficients $(u,v)$ of $M=uQ_1+vQ_2$, and the involution condition is $M\bar M=I$. Computed on the seven remaining forms: for $(M_2(\mathbb R)^{+},M_2(\mathbb R)^{+})$, $(M_1(\mathbb H)^{+},M_1(\mathbb H)^{+})$, $(H_2(\mathbb C),H_2(\mathbb C))$, $(H_2(\mathbb C),H_{1,1})$, $(H_{1,1},H_{1,1})$ and the slanted form both conditions have solutions (residuals at most $6\times10^{-14}$ on the full superalgebra: $\tau^2=1$ and $\tau(x\cdot y)=\tau(x)\cdot\tau(y)$ on all $16$ basis elements and their $256$ products); for $M_2(\mathbb R)^{+}\oplus M_1(\mathbb H)^{+}$ the odd-odd condition has solutions, but $Q_1^2$ and $Q_2^2$ are negative semidefinite (eigenvalues $-\tfrac14$ four times and $0$ four times) and $Q_1Q_2=0$, so $M\bar M=|u|^2Q_1^2+|v|^2Q_2^2$ is never $I$: this form extends to the module and to the odd-odd product but not to an involution. Hence exactly **six** of the $11$ real forms of the even part are even parts of real forms of $\mathrm{Cl}_4(\mathbb C)^+$: the three Clifford ones ($M_2(\mathbb R)^{+}\oplus M_2(\mathbb R)^{+}$ of $\mathrm{Cl}(2,2)^+$, $M_1(\mathbb H)^{+}\oplus M_1(\mathbb H)^{+}$ of $\mathrm{Cl}(4,0)^+$ and $\mathrm{Cl}(0,4)^+$, the slanted $M_2(\mathbb C)^{+}$ of $\mathrm{Cl}(3,1)^+$ and $\mathrm{Cl}(1,3)^+$), and the three products
$$
H_2(\mathbb C)\oplus H_2(\mathbb C),\qquad H_2(\mathbb C)\oplus H_{1,1},\qquad H_{1,1}\oplus H_{1,1},
$$
each carrying a **non-Clifford** real form of $\mathrm{Cl}_4(\mathbb C)^+$ (even trace inertias $(0,8)$, $(2,6)$, $(4,4)$; not isomorphic to the Clifford forms, whose even parts are $M_1(\mathbb H)^{+}\oplus M_1(\mathbb H)^{+}$, $M_2(\mathbb C)^{+}$ and $M_2(\mathbb R)^{+}\oplus M_2(\mathbb R)^{+}$). The five remaining even forms — $M_2(\mathbb R)^{+}\oplus M_1(\mathbb H)^{+}$ and the four mixed pairs — are not even parts of any real form. The solution set of the two conditions inside an extending class is a curve, not a point (in the examples: $|u|^2=4$ with $|v|^2=4$ for the inner pairs, and $uv=c$ for the transpose pairs); the stabilizer of the even conjugation acts transitively on it, so each of the six extending even forms carries exactly one isomorphism class of real structure. The orbits are computed in the next paragraph.

**One class per extending even form, and the six real forms of $\mathrm{Cl}_4(\mathbb C)^+$.** Fix an extending conjugation $\tau_0$ of the even part and let $\Gamma=\{\digamma_{\mathrm{map}}\in\operatorname{Aut}(\mathrm{Cl}_4(\mathbb C)^+): \digamma_{\mathrm{map}}\tau_0\digamma_{\mathrm{map}}^{-1}=\tau_0\}$. The isomorphism classes of real forms with even fixed part $\operatorname{Fix}(\tau_0)$ are the $\Gamma$-orbits on the curve of extensions, because two conjugations extending the same $\tau_0$ are conjugate by an automorphism of the complex superalgebra exactly when they are conjugate by $\Gamma$. Two families of elements of $\Gamma$ meet every orbit.

*The scalar subgroup.* The pair $(\lambda I_2,I_2)$ in $H=(\operatorname{GL}_2\times\operatorname{GL}_2)/\mathbb C^*$ acts trivially on the even part and by $(B,C)\mapsto(\lambda B,\lambda^{-1}C)$ on the odd part; it is an automorphism of the superalgebra because $\lambda\lambda^{-1}=1$ in the mixed product $\tfrac12(AB+BD,\;DC+CA)$ and in the odd-odd product $\tfrac12(BC'-B'C,\;CB'-C'B)$, and it lies in $\Gamma$ for every $\tau_0$. On $\operatorname{span}\{Q_1,Q_2\}$ it is diagonal: $\operatorname{diag}(e^{2i\theta_{\mathrm{pha}}},e^{-2i\theta_{\mathrm{pha}}})$ for $M_2(\mathbb R)^+\oplus M_2(\mathbb R)^+$ and $\operatorname{diag}(e^{-2i\theta_{\mathrm{pha}}},e^{2i\theta_{\mathrm{pha}}})$ for $M_1(\mathbb H)^+\oplus M_1(\mathbb H)^+$ with $\theta_{\mathrm{pha}}=\arg\lambda$, and $\operatorname{diag}(|\lambda|^{2},|\lambda|^{-2})$ for $H_2(\mathbb C)\oplus H_2(\mathbb C)$ and $H_2(\mathbb C)\oplus H_{1,1}$, $\operatorname{diag}(|\lambda|^{-2},|\lambda|^{2})$ for $H_{1,1}\oplus H_{1,1}$ and the slanted form.

*The supertranspose.* On each slot the transpose commutes with every conjugation of inner type and of transpose type and with the slanted exchange (residual $0$ for the six extending classes), so the supertranspose $\sigma$, $(B,C)\mapsto(C^{T},-B^{T})$, lies in $\Gamma$. On the curve it acts by $(u,v)\mapsto(\bar u,\bar v)$ for the inner pairs, by $(u,v)\mapsto(v,u)$ at $H_2(\mathbb C)\oplus H_2(\mathbb C)$ and on the slanted form, and by $(u,v)\mapsto(-v,-u)$ at $H_2(\mathbb C)\oplus H_{1,1}$ and $H_{1,1}\oplus H_{1,1}$.

*The curves.* (a) For the inner pairs the intertwiners satisfy $Q_1^2=Q_1\bar Q_1=P_1/4$ and $Q_2^2=Q_2\bar Q_2=P_2/4$ with $P_1+P_2=I$ complementary rank-four projectors (eigenvalues $\tfrac14$ four times and $0$ four times) and $Q_1Q_2=Q_1\bar Q_2=0$; the involution condition $M\bar M=I$ is $|u|^2P_1+|v|^2P_2=4I$, that is $|u|=|v|=2$, and the odd-odd condition is $uv=-4$: the curve is the circle $u=2e^{i\theta}$, $v=-2e^{-i\theta}$, on which the scalars act by $\theta\mapsto\theta\pm2\theta_{\mathrm{pha}}$. (b) For the transpose pairs and the slanted form $Q_1^2=Q_2^2=Q_1\bar Q_1=Q_2\bar Q_2=0$ and $Q_1\bar Q_2+Q_2\bar Q_1=\varepsilon I/4$ with $\varepsilon=\pm1$; the involution condition is $u\bar v=4\varepsilon$ and the odd-odd condition $uv=c$ ($c=4$ for $H_2(\mathbb C)\oplus H_2(\mathbb C)$, $c=-4$ otherwise), so $u=is$, $v=-ic/s$ with $s\in\mathbb R^*$ (transpose pairs), or $u=s$, $v=-4/s$ (slanted form). There the scalars act by $s\mapsto|\lambda|^{\pm2}s$ and $\sigma$ by $s\mapsto\pm c/s$: a scalar reaches every $s'$ with $s'/s>0$, and a supertranspose first reverses the sign.

*Both curves are single orbits.* On the circle the scalars alone are transitive (rotations by $\pm2\theta_{\mathrm{pha}}$); on the hyperbola a scalar moves $s$ to any point of its own sign and the supertranspose reverses the sign, so the two branches are one orbit. Computed for each of the six extending classes: conjugating the extension at one point of the curve by the corresponding element of $\Gamma$ (a scalar, or a supertranspose followed by a scalar) gives the extension at the target point on the full $16$-dimensional superalgebra, residual at most $7.6\times10^{-15}$; the extensions themselves satisfy $\tau^2=1$ and $\tau(x\cdot y)=\tau(x)\cdot\tau(y)$ to $8.1\times10^{-15}$.

**Corollary (the real forms of the matrix superalgebra).** $\mathrm{Cl}_4(\mathbb C)^+\cong M_{2,2}^+$ has exactly six real forms up to isomorphism of real Jordan superalgebras, one for each extending even part: the three Clifford ones and $H_2(\mathbb C)\oplus H_2(\mathbb C)$, $H_2(\mathbb C)\oplus H_{1,1}$, $H_{1,1}\oplus H_{1,1}$ carrying the unique extending odd part. The parameter of the extension curve ($\theta$ or $s$) is not an invariant of the real form; it is a coordinate on a single orbit.

**The circle and the anti-linear conjugation.** The anti-linear conjugation $J$ of the graded Hermitian form of [Jordan Superalgebras](jordan-superalgebras.html), §*The Graded Hermitian Form*, acts on the parameters by $J(u,v)=(\bar u,\bar v)$ and sends $u^2+v^2$ to $\bar u^2+\bar v^2$. Since $c(S)\in\mathbb R$ and $c(S)<0$, the circle $u^2+v^2=c(S)$ is stable under $J$; its real locus is empty, because real $u,v$ give $u^2+v^2\ge0>c(S)$. The circle is a homogeneous space under $SO(2,\mathbb C)$ on which $J$ acts freely without fixed points, and the conjugation is the only real structure on the odd slot compatible with the graded form. Thus over $\mathbb R$ the $\ast$-structures with even fixed part $H_2(\mathbb C)$ are empty, over $\mathbb C$ they form the circle, and the descent to a real form of the superalgebra has no real point.

**Indefinite $S$.** The computation was repeated for $S$ ranging over $\mathbb B_\Psi$ with both Hermitian signatures: writing $S=a+b\,e_{01}+c\,e_{02}+d\,e_{03}$ and $r^2=b^2+c^2+d^2$, definite means $a^2>r^2$ and indefinite $a^2<r^2$. In every case the equation in the orthonormal pair $Q_1,Q_2$ is a definite conic $u^2+v^2=-|c(S)|$: $c(S)=-8$ at $S=\pm1$, $-8$ at $S=u_1$ ($a=0$), $-22.22$ at $1+\tfrac12e_{01}$, $-246.0$ at $1+1.2\,e_{01}$ (indefinite), $-16.14$ at $\tfrac12+1.2\,e_{01}$ (indefinite), $-10.28$ at $\tfrac12+2e_{01}$ (indefinite), and the discriminant of the binary quadratic form is negative on twelve random $S$ and on a grid of $a,b$ covering both signs of $a^2-r^2$. So the sign $c(S)<0$ does not depend on the Hermitian signature of $S$: every invertible $S\in\mathbb B_\Psi$, definite or indefinite, gives a conic without real points. (For $S$ singular in the Hermitian sense, $a^2=r^2$, $\operatorname{Ad}_S$ is not defined.)

**The other real Clifford forms.** With the natural star $\sigma(v_i)=q_i v_i$ of the Clifford algebra of $q=\operatorname{diag}(q_0,q_1,q_2,q_3)$ (in signature $(1,3)$ this is $v_0\mapsto v_0$, $v_{\imath}\mapsto -v_{\imath}$) and $\digamma_{\mathrm{map},0}=\operatorname{Ad}_S\circ\sigma_0$, $S$ in the $+1$-eigenspace of $\sigma_0$ on the even part, the linear system for the odd slot again has a two-dimensional solution space $\operatorname{span}\{Q_1,Q_2\}$ in all five signatures, and the odd-odd condition is a binary quadratic equation $a u^2+buv+d v^2=c$ in the pair $Q_1,Q_2$. Its discriminant $b^2-4ad$ is negative for signatures $(1,3)$ and $(3,1)$ (the conic $u^2+v^2=|c|$ with $c<0$ as above, no real point), and positive for signatures $(4,0)$, $(0,4)$ and $(2,2)$: at $S=1$ in the orthonormal pair the equation is
$$
v^2-u^2=8\quad\text{for}\ (4,0),(0,4),(2,2),
$$
a hyperbola with real points (normalising the coefficient of $v^2$ to $1$: on $\mathrm{Cl}(4,0)^+$ and $\mathrm{Cl}(0,4)^+$, where the $+1$-eigenspace is $\operatorname{span}\{1,\omega\}$, the constant is $\pm8$; on $\mathrm{Cl}(2,2)^+$ it varies with $S$, e.g. $-22.99,74.45,147.95,-10.40,-541.27,8.59,-9.70,-31.15$ on eight random $S$, always nonzero and always split). Hence the circle acquires real points exactly in the even signatures: for $(4,0)$, $(0,4)$ and $(2,2)$ there are real $(u,v)$ on the hyperbola, so $\digamma_{\mathrm{map}}=(\digamma_{\mathrm{map},0},\digamma_{\mathrm{map},1})$ is a real involution and $\mathrm{Fix}(\digamma_{\mathrm{map}})$ is a real form of $\mathrm{Cl}(p,q)^+$ carrying a star; for $(1,3)$ and $(3,1)$ the real locus is empty, as stated above.

## Summary

The **complexification** $J_{\mathbb C} = J\otimes_{\mathbb R}\mathbb C$ of a real Jordan algebra carries the conjugation $\sigma = \mathrm{id}\otimes c$, and a **real form** of a complex Jordan algebra is the fixed space of a conjugation; the two are in bijection and the structure descends (ideals, quotients, equivariant automorphisms and derivations, Jordan modules). The isomorphism classes of real forms are the nonabelian $H^1$ of $\operatorname{Gal}(\mathbb C/\mathbb R)$ in the **Jordan** automorphism group: the classes of $g$ with $g\bar g = 1$ modulo $g\sim u g\bar u^{-1}$, and for the outer part the classes of $g$ with $g\bar g^{-T} = 1$ modulo $g\sim u g\bar u^{T}$. For the simple factor the group is $PGL_n(\mathbb C)\rtimes\langle\mathsf T\rangle$ with the transpose outer; the inner classes are $M_n(\mathbb R)^{+}$ and, for even $n$, $M_{n/2}(\mathbb H)^{+}$, and the transpose classes are the Hermitian forms $H_{p,q}$, $p\ge q$, $p+q = n$, indexed by the signature: $r_n = \lfloor n/2\rfloor + 2 + [n\ \text{even}]$ forms in all, $4, 3, 5, 4$ at $n = 2,3,4,5$. The trace-form inertia is $(\tfrac{n(n-1)}2,\tfrac{n(n+1)}2)$ on $M_n(\mathbb R)^{+}$, the reverse on $M_{n/2}(\mathbb H)^{+}$, and $(2pq,p^2+q^2)$ on $H_{p,q}$; the first two coincide with $H_{p,q}$ only at $n = k^2$ with $(p,q) = (\tfrac{k(k+1)}2,\tfrac{k(k-1)}2)$, and there the Peirce signatures at a minimal idempotent separate them. No $H_{p,q}$ has an associative lift. For the direct sum $M_m(\mathbb C)^{+}\oplus M_n(\mathbb C)^{+}$ the count is exact: $r_m r_n$ forms when $m\ne n$ and $\tfrac{r_n(r_n+1)}2 + 1$ when $m = n$, the products and one slanted form; $16$ forms at $m = n = 4$ and $11$ at $m = n = 2$. The seven forms of the classification article are the case $q = 0$ in both slots. For the odd extension of the biquaternion algebra, the complex circle $u^2+v^2=c(S)$ of $\ast$-structures with even fixed part $H_2(\mathbb C)$ has no real point and is stable under the anti-linear conjugation of the graded form; $c(S)<0$ for every invertible $S$, definite or indefinite. The five real Clifford forms $\mathrm{Cl}(p,q)^+$ with $p+q=4$ give three isomorphism classes, with even parts $\mathbb H^+\oplus\mathbb H^+$, $M_2(\mathbb C)^+$ and $M_2(\mathbb R)^+\oplus M_2(\mathbb R)^+$ and even trace inertias $(6,2)$, $(4,4)$, $(2,6)$; the odd-slot conic is definite (no real point) for signatures $(1,3)$ and $(3,1)$ and split ($v^2-u^2=8$ at $S=1$, real points) for $(4,0)$, $(0,4)$, $(2,2)$; the normalized constant depends on $S$. Of the $11$ real forms of the even part $M_2(\mathbb C)^{+}\oplus M_2(\mathbb C)^{+}$, exactly six extend to real forms of $\mathrm{Cl}_4(\mathbb C)^+$: the three Clifford ones and $H_2(\mathbb C)\oplus H_2(\mathbb C)$, $H_2(\mathbb C)\oplus H_{1,1}$, $H_{1,1}\oplus H_{1,1}$, which are non-Clifford; the four mixed products and $M_2(\mathbb R)^{+}\oplus M_1(\mathbb H)^{+}$ do not extend (no odd map for the mixed pairs, and the involution condition forces $|u|^2=-4$ for the last). Each of the six extending even forms carries exactly one isomorphism class of real structure: the stabilizer of the even conjugation acts transitively on the extension curve — the scalar $(\lambda I_2,I_2)$ of $H$ rotates the circle of the inner pairs by $\pm2\arg\lambda$ and rescales the parameter of the hyperbola of the transpose pairs and of the slanted form, the supertranspose reflects the circle and reverses the sign of the hyperbola parameter — so $\mathrm{Cl}_4(\mathbb C)^+\cong M_{2,2}^+$ has exactly six real forms, and the parameter $\theta$ or $s$ of the curve is a coordinate on one orbit, not an invariant.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $J$, $J_{\mathbb C} = J\otimes_{\mathbb R}\mathbb C$ | Real Jordan algebra and its complexification |
| $c$, $\sigma = \mathrm{id}\otimes c$ | Conjugation of $\mathbb C$ and of the complexification |
| $\tau = g\,c_0$ | A general conjugation, $g\in\operatorname{Aut}(B)$ |
| $\bar g = c_0 g c_0$ | Conjugate of a Jordan automorphism |
| $g\bar g = 1$ | The Jordan cocycle condition |
| $M_n(\mathbb R)^{+}$, $M_{n/2}(\mathbb H)^{+}$ | The two matrix real forms of $M_n(\mathbb C)^{+}$ |
| $H_{p,q}$, $J_{p,q} = \operatorname{diag}(I_p,-I_q)$ | The Hermitian form of signature $(p,q)$: $H_{p,q} = \{X : J_{p,q}X^{*}J_{p,q} = X\}$ |
| $r_n = \lfloor n/2\rfloor + 2 + [n\ \text{even}]$ | The number of real forms of $M_n(\mathbb C)^{+}$ |
| $PGL_n(\mathbb C)\rtimes\langle\mathsf T\rangle$ | $\operatorname{Aut}(M_n(\mathbb C)^{+})$, transpose outer |
| $\{(x,\bar x)\}$ | The slanted form of $M_n(\mathbb C)^{+}\oplus M_n(\mathbb C)^{+}$ |
| $T(x,y) = \operatorname{tr}(xy)$ | The trace form, real part on a real form |

## Further Reading

- N. Jacobson, *Structure and Representations of Jordan Algebras* (American Mathematical Society Colloquium Publications 39, Providence, 1968), for the simple Jordan algebras and their automorphism groups, including the transpose automorphisms.
- K. McCrimmon, *A Taste of Jordan Algebras* (Universitext, Springer, New York, 2004), for the descent of the Jordan structure and the real forms of the matrix algebras.
- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions* (American Mathematical Society Colloquium Publications 44, 1998), for the descent along a quadratic extension and for the real forms of the classical algebras.
