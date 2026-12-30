# __Quaternion and Reduced-Biquaternion Cryptography__

----> <a href="../articles_physics_simplified/quaternion-and-reduced-biquaternion-cryptography_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Cryptographic schemes built on an algebra need three things of it: a group of invertible elements, an arithmetic for the group law, and an assumption that some problem in the group is hard. The **quaternion algebra over a finite field**, $\mathbb{H}_q = \mathbb{F}_q[i,j]/(i^2=j^2=(ij)^2=-1)$, and the **reduced biquaternion algebra over a finite field**, $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)=\mathbb{F}_q[i,\vec u_{\mathrm r}]/(i^2=\vec u_{\mathrm r}^2=-1,\; i\vec u_{\mathrm r}=\vec u_{\mathrm r}i)$, are the two candidates that the carrier of the physics corpus suggests. Both are four-dimensional over $\mathbb{F}_q$. This article states what they are as finite algebras and what that means for cryptography.

The answer is stated at the outset. Over a finite field the quaternion algebra is **split**: $\mathbb{H}_q\cong M_2(\mathbb{F}_q)$ for every odd $q$, so its invertible elements form $GL_2(\mathbb{F}_q)$, a non-commutative group whose structure is that of two-by-two matrices. The reduced biquaternion algebra is **commutative** and semisimple: it is $\mathbb{F}_q^4$ when $q\equiv1\pmod 4$ and $\mathbb{F}_{q^2}\times\mathbb{F}_{q^2}$ when $q\equiv3\pmod 4$, so its invertible group is abelian and every scheme in it reduces to the discrete logarithm in $\mathbb{F}_q$ or in $\mathbb{F}_{q^2}$. Neither algebra is a division algebra over a finite field; over $\mathbb{R}$ the quaternion algebra is one, which is why the classical quaternion cryptography is a different case from the finite-field one. The arc of the article is the two structure theorems, the protocols that have been proposed in these algebras with their caveats, the arithmetic ledger of the two products, and a worked toy example over $\mathbb{F}_5$ in which every number is kept.

The quaternion algebra and its zero divisors are from *Introduction to the Quaternion Algebra* and *Zero Divisors of the Quaternion Algebra*; the reduced biquaternion algebra, its idempotents and its norm are from *Introduction to the Algebra of the Reduced Biquaternions* and *Norm and Invertibility in the Algebra of the Reduced Biquaternions*. The cryptographic vocabulary — key exchange, discrete logarithm, conjugacy search — is the standard literature and is cited.

## The Quaternion Algebra over a Finite Field

### The Norm and Invertibility

**Definition.** For an odd prime power $q$, the **quaternion algebra over $\mathbb{F}_q$** is

$$
\mathbb{H}_q = \mathbb{F}_q[i,j]\big/\bigl(i^2=j^2=(ij)^2=-1\bigr),
$$

with the basis $1,i,j,k=ij$ over $\mathbb{F}_q$, the central field $\mathbb{F}_q$, and the **norm** $N(x)=x_0^2+x_1^2+x_2^2+x_3^2$ of $x=x_0+x_1i+x_2j+x_3k$.

**Proposition.** $N(xy)=N(x)N(y)$ and $x\,x^* = N(x)$ with $x^*=x_0-x_1i-x_2j-x_3k$; an element $x\neq0$ is invertible exactly when $N(x)\neq0$, and then $x^{-1}=x^*/N(x)$.

*Proof.* The norm is the product of $x$ and its conjugate, $xx^*$; the multiplicativity is $x^*(y)^*=(yx)^*$ and $(xx^*)(yy^*)=xy\,y^*x^*=N(x)N(y)$; the inverse formula is immediate.

**Theorem (the split theorem).** For every odd prime power $q$,

$$
\mathbb{H}_q \cong M_2(\mathbb{F}_q) .
$$

*Proof.* $\mathbb{H}_q$ is a central simple algebra of dimension four over $\mathbb{F}_q$: it has no nontrivial two-sided ideals, and its centre is $\mathbb{F}_q$. By the Wedderburn–Artin theorem it is a matrix algebra over a finite division ring; by Wedderburn's little theorem every finite division ring is a field, so $\mathbb{H}_q\cong M_d(\mathbb{F}_q)$ with $d^2=4$, that is $d=2$. The alternative direct proof exhibits a nonzero zero divisor: if $q\equiv1\pmod4$ the equation $t^2=-1$ has a root $r$ and $(i-r)(i+r)=0$; if $q\equiv3\pmod4$ the norm form in four variables over $\mathbb{F}_q$ is isotropic and $N(x)=0$ has a nonzero solution, which is a zero divisor. A finite-dimensional algebra with a nonzero zero divisor is not a division algebra, and the only non-field possibility of dimension four is $M_2(\mathbb{F}_q)$.

**Corollary (the unit group).** The invertible quaternions are the elements of nonzero norm, and

$$
\mathbb{H}_q^{\ast} \cong GL_2(\mathbb{F}_q),\qquad \lvert\mathbb{H}_q^{\ast}\rvert = (q^2-1)(q^2-q) = q(q-1)^2(q+1),\qquad \lvert\{x\ne0:N(x)=0\}\rvert = q^3+q^2-q-1 .
$$

*Proof.* The unit group of $M_2(\mathbb{F}_q)$ is $GL_2(\mathbb{F}_q)$, of order $(q^2-1)(q^2-q)$; the count of the isotropic vectors follows by subtracting the units and the zero from $q^4$: $q^4-(q^2-1)(q^2-q)-1 = q^3+q^2-q-1 = (q+1)(q^2-1)$.

### The Zero Divisors and the Invertibility Test

**Proposition.** For $x\neq0$ in $\mathbb{H}_q$ the following are equivalent: $x$ is a zero divisor; $x$ is not invertible; $N(x)=0$; $x$ is conjugate (in $\mathbb{H}_q$) to an element of $M_2(\mathbb{F}_q)$ of rank one. The set of the non-units is the isotropic cone $N(x)=0$, of size $(q+1)(q^2-1)$.

*Proof.* The equivalence of the first three is the proposition on the norm; in $M_2(\mathbb{F}_q)$ a nonzero element is a zero divisor exactly when its determinant vanishes, and the determinant is the reduced norm of the matrix algebra, which is the quaternion norm under the isomorphism.

**Remark (the guard).** Every protocol in $\mathbb{H}_q$ must test $N(x)\neq0$ before inverting and must not admit a non-invertible element into a public key; the test is four multiplications and three additions. A zero divisor cancels in the product without being zero, so a scheme that assumes cancellation from $xy=0\Rightarrow x=0$ fails on $\mathbb{H}_q$.

## The Reduced Biquaternion Algebra over a Finite Field

### The Structure

**Definition.** For an odd prime power $q$, the **reduced biquaternion algebra over $\mathbb{F}_q$** is

$$
\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q) = \mathbb{F}_q[i,\vec u_{\mathrm r}]\big/\bigl(i^2=-1,\;\vec u_{\mathrm r}^2=-1,\;i\,\vec u_{\mathrm r}=\vec u_{\mathrm r}\,i\bigr) = \mathbb{F}_q[t]/(t^2+1)\otimes_{\mathbb{F}_q}\mathbb{F}_q[s]/(s^2+1) .
$$

**Theorem (the two cases).** Let $\mathbb{F}_q[t]/(t^2+1)$ be the quadratic algebra of the equation $t^2=-1$. Then

$$
\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q) \cong \begin{cases} \mathbb{F}_q^4 & q\equiv1\pmod4,\\[2pt] \mathbb{F}_{q^2}\times\mathbb{F}_{q^2} & q\equiv3\pmod4 .\end{cases}
$$

*Proof.* The polynomial $t^2+1$ is reducible over $\mathbb{F}_q$ exactly when $-1$ is a square in $\mathbb{F}_q$, which is $q\equiv1\pmod4$ (the group $\mathbb{F}_q^*$ is cyclic of even order $q-1$, and $-1$ is the unique element of order two, a square exactly when $4\mid q-1$). In the reducible case $\mathbb{F}_q[t]/(t^2+1)\cong\mathbb{F}_q\times\mathbb{F}_q$, in the irreducible case it is $\mathbb{F}_{q^2}$; the two factors of the tensor product are the same algebra, and the tensor product is the componentwise product.

**Corollary (the unit group).** $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ is commutative and semisimple, with the unit group

$$
\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)^{\ast}\cong \begin{cases} (\mathbb{F}_q^{\ast})^4, & q\equiv1\pmod4,\\[2pt] (\mathbb{F}_{q^2}^{\ast})^2, & q\equiv3\pmod4,\end{cases}
\qquad
\lvert\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)^{\ast}\rvert = \begin{cases} (q-1)^4, & q\equiv1\pmod4,\\[2pt] (q^2-1)^2, & q\equiv3\pmod4.\end{cases}
$$

*Proof.* The unit group of a product of rings is the product of the unit groups; a field's unit group is cyclic, so the unit group is a product of cyclic groups and is abelian in both cases.

**Remark (the idempotent coordinates).** The idempotent coordinates of $\breve Q = Q_t+Q_r\vec u_{\mathrm r}$ are $Q_\pm=Q_t\mp iQ_r$; in the case $q\equiv1\pmod4$, with $r^2=-1$ in $\mathbb{F}_q$, they are the four field elements $Q_t(r)\mp r Q_r(r)$ and $Q_t(-r)\mp (-r)Q_r(-r)$; the element is invertible exactly when all four are nonzero. In the case $q\equiv3\pmod4$ the coordinates lie in $\mathbb{F}_{q^2}$, and the element is invertible exactly when both are nonzero.

**Theorem (the impossibility of a non-abelian scheme).** Every cryptographic construction in $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ that uses only the algebra multiplication and the inversion takes place in an abelian group; it therefore reduces to a scheme in the cyclic group $\mathbb{F}_q^{\ast}$ (or in the two cyclic groups $\mathbb{F}_{q^2}^{\ast}$), and its security is the security of the discrete logarithm in those fields, not of a non-commutative problem.

*Proof.* The unit group is abelian by the corollary; a key-exchange or signature protocol using only multiplication and inversion in an abelian group is a protocol in an abelian group, and the discrete logarithm in a product of cyclic groups reduces by the Chinese remainder theorem to the discrete logarithm in each cyclic factor.

## The Protocols and Their Caveats

### Key Exchange in a Non-Commutative Group

**Definition.** A **non-commutative key exchange** is a protocol on a non-abelian group $G$ in which the public keys are words in non-commuting generators whose common evaluation the parties can compute from their private exponents, and whose recovery from the public data is the **conjugacy search** or the **word problem** of the group. The braid-group protocol of Ko, Lee, Cheon, Han, Kang and Park is the standard example.

**Proposition (the quaternion case).** In $\mathbb{H}_q$ the group is $G=GL_2(\mathbb{F}_q)$ by the split theorem. The conjugate of a public element $g$ by a secret $a$ is the public $aga^{-1}$; the element $a$ is recovered from the pair by solving the linear system $Xa = a'X$ in the four entries of $X$, that is by linear algebra over $\mathbb{F}_q$, and the conjugacy class of a nonscalar element is determined by its characteristic polynomial, i.e. by two numbers $\operatorname{tr}$ and $\det$.

*Proof.* The equation $Xa=a'X$ is a homogeneous linear system in the four entries of $X$; its solution space is the coset of the centralizer of $a$, and a solution of nonzero determinant is found by checking the linear space. For a nonscalar two-by-two matrix over a field the rational canonical form is determined by the characteristic polynomial, so the conjugacy class is determined by the trace and the determinant.

**Remark (the caveat).** No hardness proof is carried by the algebra: the known quaternion key-exchange proposals assume that the conjugacy search or the word problem in the quaternion group is hard, while the group is $GL_2(\mathbb{F}_q)$, the conjugacy search is linear algebra, and the discrete logarithm in the abelian subgroups is broken in polynomial time by a quantum computer (Shor). **The quaternion algebra supplies a non-commutative group, and the group is a matrix group of order two; it supplies no new hard problem.**

### The Schemes in the Reduced Biquaternion Algebra

**Proposition (the collapse).** A key-exchange or encryption scheme whose group is $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)^{\ast}$ is a scheme in an abelian group: the commutator is trivial, the conjugacy search is the identity, and the shared secret is an element of a product of at most four cyclic groups. If the scheme uses the idempotent coordinates as a parallel decomposition, it is the four (or two) copies of a discrete-logarithm scheme run in parallel, with no security gain and four (or two) times the inversion checks.

*Proof.* The unit group is abelian and the idempotent coordinates are a direct product decomposition; a protocol in a direct product of abelian groups is a tuple of protocols in the factors.

**Remark (the zero-divisor lines).** The zero divisors of $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ are the elements with one of the idempotent coordinates zero; in the real case they are the two punctured idempotent lines of the corpus, and in the finite case the same lines. An element with a zero coordinate is a zero divisor and has no inverse; the test is the non-vanishing of the coordinates listed above. A protocol that divides by such an element fails in the same way as one that divides by a zero in $\mathbb{H}_q$.

## The Arithmetic Ledger

Counts are of multiplications in $\mathbb{F}_q$ (or $\mathbb{F}_{q^2}$ where stated), additions counted separately, for a product of two general elements; the storage is four field elements in both algebras.

| algebra | representation | product | inverse |
|---|---|---|---|
| $\mathbb{H}_q$ | four quaternion coordinates, naive | $16$ mults, $12$ adds | $N$: $4$ mults, $3$ adds; one division |
| $\mathbb{H}_q$ | $M_2(\mathbb{F}_q)$ | $8$ mults, $4$ adds | determinant $2$ mults, $1$ subtract; adjugate; one division |
| $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$, $q\equiv1\pmod4$ | $\mathbb{F}_q^4$, componentwise | $4$ mults | $4$ inversions |
| $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$, $q\equiv3\pmod4$ | $\mathbb{F}_{q^2}^2$, componentwise | $2$ products in $\mathbb{F}_{q^2}$: $6$ mults with Gauss's rule ($8$ naive) | $2$ inversions in $\mathbb{F}_{q^2}$ |

The matrix representation of the quaternion algebra halves the quaternion product and simplifies the inverse; the reduced biquaternion product is the cheapest, at four multiplications in $\mathbb{F}_q$ when the split form is available. **The finite-field quaternion is not cheaper than a two-by-two matrix, because it is one.**

## The Worked Toy Example over $\mathbb{F}_5$

### The Reduced Biquaternion Arithmetic

Over $\mathbb{F}_5$ the equation $t^2=-1$ has the roots $r=2$ and $r=-2=3$, so $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_5)\cong\mathbb{F}_5^4$, and the unit group has $(5-1)^4=256$ elements. Take

$$
\breve Q = 1+2i+3\vec u_{\mathrm r}+4i\vec u_{\mathrm r},\qquad Q_t = 1+2i,\qquad Q_r=3+4i .
$$

The idempotent coordinates at the two roots of $i^2=-1$ are: at $i=2$, $Q_t=1+4=0$ and $Q_r=3+8=11=1$, so $(Q_+,Q_-)=(0-2\cdot1,\;0+2\cdot1)=(3,2)$; at $i=3$, $Q_t=1+6=2$ and $Q_r=3+12=0$, so $(Q_+,Q_-)=(2,2)$. All four coordinates $3,2,2,2$ are nonzero, so $\breve Q$ is invertible; its inverse is

$$
\breve Q^{-1} = 4+3i+2\vec u_{\mathrm r}+i\vec u_{\mathrm r},\qquad \breve Q\,\breve Q^{-1} = 1 ,
$$

the second identity checked in the algebra over $\mathbb{F}_5$. The element $\breve Z = 1+2i$ has the coordinates $(0,0)$ at $i=2$ and $(2,2)$ at $i=3$: it is a zero divisor, and the coordinates flag it before any division.

### The Quaternion Arithmetic

In $\mathbb{H}_5$ the norm of $Q=1+2i+3j+4k$ is $1+4+9+16=30\equiv0\pmod5$: it is a zero divisor. There are $24$ nonzero $X\in\mathbb{H}_5$ with $QX=0$, the first being $X=j+3k$; the count of the isotropic vectors including the zero is $145=q^3+q^2-q=125+25-5$, and the units are $625-145=480=(5^2-1)(5^2-5)=\lvert GL_2(\mathbb{F}_5)\rvert$. The isomorphism with $M_2(\mathbb{F}_5)$ is exhibited by

$$
i\longmapsto \begin{pmatrix}2&0\\0&3\end{pmatrix},\qquad j\longmapsto \begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad k=ij\longmapsto\begin{pmatrix}0&2\\2&0\end{pmatrix},
$$

under which $Q$ is the singular matrix $\begin{pmatrix}0&1\\0&2\end{pmatrix}$ of determinant zero, and $1+i$ is the invertible matrix $\begin{pmatrix}3&0\\0&4\end{pmatrix}$ of determinant $2$, equal to its norm $1^2+1^2=2$.

### The Counts

| $q$ | algebra | unit group | order | zero divisors |
|---|---|---|---|---|
| $5$ | $\mathbb{H}_5$ | $GL_2(\mathbb{F}_5)$ | $480$ | $144$ nonzero isotropic |
| $5$ | $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_5)$ | $(\mathbb{F}_5^{\ast})^4$ | $256$ | the elements with a zero idempotent coordinate |
| $7$ | $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_7)$ | $(\mathbb{F}_{49}^{\ast})^2$ | $2304$ | the elements with a zero idempotent coordinate |

For $q=7$ one has $q\equiv3\pmod4$, $t^2+1$ is irreducible, and the unit group is $(\mathbb{F}_{49}^{\ast})^2$ of order $48^2=2304$; it is abelian, as the corollary requires.

## What the Algebra Buys and What It Does Not

**The claims.** The finite-field quaternion algebra supplies a non-commutative group of order $(q^2-1)(q^2-q)$ with the norm test for invertibility and the conjugate formula for the inverse; the reduced biquaternion algebra supplies a commutative semisimple algebra with the idempotent coordinates for the invertibility test and a componentwise product in $\mathbb{F}_q^4$ or $\mathbb{F}_{q^2}^2$. Both are four-dimensional and both arithmetic ledgers are explicit.

**The non-claims.** The quaternion algebra over a finite field is not a division algebra: it is $M_2(\mathbb{F}_q)$, and its zero divisors are the isotropic cone of $(q+1)(q^2-1)$ elements. The reduced biquaternion algebra is never a division algebra over a finite field: it is a product of fields. No hardness is proved for any scheme in either algebra; the discrete logarithm in the abelian factors is broken by Shor's algorithm, the conjugacy search in $GL_2(\mathbb{F}_q)$ is linear algebra, and the quaternion algebra does not create a new hard problem. The classical quaternion cryptography over the reals or over a number field is a different case, where the algebra is a division algebra; the finite-field case of this article is not that case. And the carrier of the protocols is $\mathbb{H}_q$ or $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$, not the biquaternion algebra $\mathbb{B}$ and not the dual quaternion algebra.

## Summary

The quaternion algebra over a finite field is $\mathbb{H}_q\cong M_2(\mathbb{F}_q)$ for odd $q$, with the norm $N(x)=\sum x_i^2$ deciding invertibility, the inverse $x^*\!/N(x)$, the unit group $GL_2(\mathbb{F}_q)$ of order $(q^2-1)(q^2-q)$, and the isotropic cone of $(q+1)(q^2-1)$ zero divisors. The reduced biquaternion algebra is $\mathbb{F}_q^4$ for $q\equiv1\pmod4$ and $\mathbb{F}_{q^2}\times\mathbb{F}_{q^2}$ for $q\equiv3\pmod4$, with an abelian unit group of order $(q-1)^4$ or $(q^2-1)^2$ and zero divisors exactly on the vanishing idempotent coordinates. Key exchange in $\mathbb{H}_q$ takes place in $GL_2(\mathbb{F}_q)$, where the conjugacy search is a linear system and the conjugacy class is fixed by trace and determinant; key exchange in $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ takes place in an abelian group and reduces to the discrete logarithm in $\mathbb{F}_q$ or $\mathbb{F}_{q^2}$. Over $\mathbb{F}_5$: $\lvert\mathbb{H}_5^{\ast}\rvert=480$, the isotropic vectors number $145$, the element $1+2i+3j+4k$ has norm zero and the zero divisor $j+3k$, the reduced biquaternion $1+2i+3\vec u_{\mathrm r}+4i\vec u_{\mathrm r}$ has the coordinates $(3,2,2,2)$ and the inverse $4+3i+2\vec u_{\mathrm r}+i\vec u_{\mathrm r}$, and the unit group has order $256$; over $\mathbb{F}_7$ the reduced biquaternion unit group has order $2304$ and is abelian.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{H}_q$ | The quaternion algebra over $\mathbb{F}_q$, isomorphic to $M_2(\mathbb{F}_q)$ |
| $N(x)=\sum_i x_i^2$ | The quaternion norm, $xx^*$ |
| $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ | The reduced biquaternion algebra over $\mathbb{F}_q$, commutative |
| $Q_\pm=Q_t\mp iQ_r$ | The idempotent coordinates, the invertibility test |
| $GL_2(\mathbb{F}_q)$ | The unit group of $\mathbb{H}_q$, of order $(q^2-1)(q^2-q)$ |
| $(q-1)^4$ or $(q^2-1)^2$ | The order of the reduced-biquaternion unit group |
| $Xa=a'X$ | The linear system of the conjugacy search |

## Further Reading

- J. H. M. Wedderburn, "On hypercomplex numbers", *Proceedings of the London Mathematical Society* **s2-6** (1908) 77–118. The finite division ring theorem.
- K. H. Ko, S. J. Lee, J. H. Cheon, J. W. Han, J. S. Kang and C. Park, "New public-key cryptosystem using braid groups", *CRYPTO 2000*, LNCS 1880, 166–183. The non-commutative key exchange of the braid group.
- E. Malekian and A. Zakerolhosseini, "A non-commutative cryptosystem based on quaternion algebra", *Designs, Codes and Cryptography* **62** (2012) 171–191. The quaternion key exchange and its parameters.
- P. W. Shor, "Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer", *SIAM Journal on Computing* **26** (1997) 1484–1509. The quantum break of the abelian discrete logarithm.
- D. Kahrobaei, C. Koupparis and V. Shpilrain, "Public key exchange using matrices over group rings", *Groups, Complexity, Cryptology* **5** (2013) 97–115. The matrix-group key exchange and its caveats.
- D. J. Bernstein and T. Lange, "Post-quantum cryptography", *Nature* **549** (2017) 188–194. The status of the non-commutative and lattice alternatives to the abelian discrete logarithm.
